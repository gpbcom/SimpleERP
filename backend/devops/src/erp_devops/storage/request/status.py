from __future__ import annotations

# Standard library imports
import asyncio
from logging import Logger
from pathlib import Path
from typing import Dict, List, Optional, Tuple

# Third-party imports
from pydantic import ValidationError

# First-party imports
from erp_devops.storage.bases.base import BaseRepository
from erp_devops.storage.bases.json_lines import JsonLinesRepository
from erp_devops.storage.request.exceptions import (
    SERequestNoticeRecordUnreadableError,
    SERequestStatusRecordUnreadableError,
    SERequestWebhookRecordUnreadableError,
)
from erp_models.base.no_payload import NoPayload
from erp_models.records.request.exceptions import SEInvalidRequestStatusException
from erp_models.records.request.notice.enums import NoticeChannel
from erp_models.records.request.notice.exceptions import SEInvalidRequestNoticeException
from erp_models.records.request.notice.notice import RequestNotice
from erp_models.records.request.status import RequestStatus
from erp_models.records.request.webhook.exceptions import SEInvalidRequestWebhookException
from erp_models.records.request.webhook.webhook import RequestWebhook


class RequestStatusRepository(
    JsonLinesRepository[RequestStatus, int, RequestStatus, NoPayload, int],
    BaseRepository[RequestStatus, int, RequestStatus, NoPayload, int],
):
    """Keep every status change of each request, the notices and the webhooks raised by them (E-F25-09).

    Attributes:
        path (Path): The append-only file holding one line per status change.
        notices_path (Path): The append-only file holding one line per notice.
        webhooks_path (Path): The append-only file holding one line per webhook.
        logger (Logger): Logger instance.

    Notes:
        - The entity is the request status: its key is its request number, ``read`` gives the last change and
          ``list`` every change, so every change stays audited.
        - **Commands:** ``create``, ``read``, ``list`` and ``list_latest`` of the statuses, ``create_notice`` and
          ``list_notices`` of the notices, ``create_webhook`` and ``list_webhooks`` of the webhooks.
        - **Unsupported:** ``update`` and ``delete`` raise ``SEOperationNotSupportedError``.
        - A line that does not validate stops the read with ``SERequestStatusRecordUnreadableError``,
          ``SERequestNoticeRecordUnreadableError`` or ``SERequestWebhookRecordUnreadableError``.
        - The blocking file work runs through ``asyncio.to_thread``.
        - **A line's content is never logged, only request numbers and counts.**
    """

    def __init__(
        self, statuses_path: Path, notices_path: Path, webhooks_path: Path, logger: Optional[Logger] = None
    ) -> None:
        """Initialise the repository.

        Args:
            statuses_path (Path): The append-only file the status changes are stored in.
            notices_path (Path): The append-only file the notices are stored in.
            webhooks_path (Path): The append-only file the webhooks are stored in.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(statuses_path, logger)
        self.notices_path = notices_path
        self.webhooks_path = webhooks_path

    ############################
    # Internal Helpers Methods #
    ############################

    def _parse_status(self, line: str) -> RequestStatus:
        """Read one stored line as a status change.

        Args:
            line (str): The stored line.

        Returns:
            RequestStatus: The status change.

        Raises:
            SERequestStatusRecordUnreadableError: If the line is not a valid status.
        """
        try:
            return RequestStatus.model_validate_json(line)
        except (ValidationError, SEInvalidRequestStatusException) as error:
            self.logger.error("Cannot read a status line: %s.", type(error).__name__)
            raise SERequestStatusRecordUnreadableError("Cannot read a status line.") from error

    def _parse_notice(self, line: str) -> RequestNotice:
        """Read one stored line as a notice.

        Args:
            line (str): The stored line.

        Returns:
            RequestNotice: The notice.

        Raises:
            SERequestNoticeRecordUnreadableError: If the line is not a valid notice.
        """
        try:
            return RequestNotice.model_validate_json(line)
        except (ValidationError, SEInvalidRequestNoticeException) as error:
            self.logger.error("Cannot read a notice line: %s.", type(error).__name__)
            raise SERequestNoticeRecordUnreadableError("Cannot read a notice line.") from error

    def _parse_webhook(self, line: str) -> RequestWebhook:
        """Read one stored line as a webhook.

        Args:
            line (str): The stored line.

        Returns:
            RequestWebhook: The webhook.

        Raises:
            SERequestWebhookRecordUnreadableError: If the line is not a valid webhook.
        """
        try:
            return RequestWebhook.model_validate_json(line)
        except (ValidationError, SEInvalidRequestWebhookException) as error:
            self.logger.error("Cannot read a webhook line: %s.", type(error).__name__)
            raise SERequestWebhookRecordUnreadableError("Cannot read a webhook line.") from error

    def _latest_order(self, status: RequestStatus) -> Tuple[float, int]:
        """Give the sort key of a latest status: the most recently changed first, then the request number.

        Args:
            status (RequestStatus): The status.

        Returns:
            Tuple[float, int]: The negated change time, then the request number.
        """
        return (-status.changed_at.timestamp(), status.request)

    def _newest_first(self, stored: Tuple[int, RequestNotice]) -> Tuple[float, int]:
        """Give the sort key of a stored notice, so the newest comes first when reversed.

        Args:
            stored (Tuple[int, RequestNotice]): Its stored position and the notice.

        Returns:
            Tuple[float, int]: When it was created, then its position, which breaks a tie.
        """
        return (stored[1].created_at.timestamp(), stored[0])

    def _occurred_at(self, webhook: RequestWebhook) -> float:
        """Give the sort key of a webhook.

        Args:
            webhook (RequestWebhook): The webhook.

        Returns:
            float: When it occurred.
        """
        return webhook.occurred_at.timestamp()

    async def _all_statuses(self) -> List[RequestStatus]:
        """Read every stored status change, off the event loop.

        Returns:
            List[RequestStatus]: The changes, in stored order.

        Raises:
            SERequestStatusRecordUnreadableError: If a line is not a valid status.
            SEJsonLinesFileUnreadableError: If the file cannot be read.
        """
        self.logger.debug("Reading every stored request status.")
        lines = await asyncio.to_thread(self._read_lines)
        return [self._parse_status(line) for line in lines]

    async def _all_notices(self) -> List[RequestNotice]:
        """Read every stored notice, off the event loop.

        Returns:
            List[RequestNotice]: The notices, in stored order.

        Raises:
            SERequestNoticeRecordUnreadableError: If a line is not a valid notice.
            SEJsonLinesFileUnreadableError: If the file cannot be read.
        """
        self.logger.debug("Reading every stored request notice.")
        lines = await asyncio.to_thread(self._read_lines, self.notices_path)
        return [self._parse_notice(line) for line in lines]

    async def _all_webhooks(self) -> List[RequestWebhook]:
        """Read every stored webhook, off the event loop.

        Returns:
            List[RequestWebhook]: The webhooks, in stored order.

        Raises:
            SERequestWebhookRecordUnreadableError: If a line is not a valid webhook.
            SEJsonLinesFileUnreadableError: If the file cannot be read.
        """
        self.logger.debug("Reading every stored request webhook.")
        lines = await asyncio.to_thread(self._read_lines, self.webhooks_path)
        return [self._parse_webhook(line) for line in lines]

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: RequestStatus) -> RequestStatus:
        """Append one status change.

        Args:
            payload (RequestStatus): The change to keep.

        Returns:
            RequestStatus: The change kept.

        Raises:
            SEJsonLinesFileUnwritableError: If the line cannot be written.
        """
        self.logger.debug("Appending a status change for request %d.", payload.request)
        await asyncio.to_thread(self._append, payload.model_dump_json())
        self.logger.info("Appended a status change for request %d.", payload.request)
        return payload

    async def read(self, key: int) -> Optional[RequestStatus]:
        """Find the last status change of a request.

        Args:
            key (int): The request number.

        Returns:
            Optional[RequestStatus]: The last change, or ``None`` when there is none.

        Raises:
            SERequestStatusRecordUnreadableError: If a stored line is not a valid status.
        """
        changes = await self.list(key)
        if not changes:
            self.logger.debug("No status for request %d.", key)
            return None
        return changes[-1]

    async def update(self, key: int, change: NoPayload) -> RequestStatus:
        """Refuse the change of a status: a new change is appended instead.

        Args:
            key (int): The request number.
            change (NoPayload): Nothing.

        Returns:
            RequestStatus: Never returned, the call always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("update")

    async def delete(self, key: int) -> None:
        """Refuse the deletion of a status: the changes stay for the audit.

        Args:
            key (int): The request number.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("delete")

    async def list(self, query: int) -> List[RequestStatus]:
        """List the status changes of one request, oldest first.

        Args:
            query (int): The request number.

        Returns:
            List[RequestStatus]: The changes, empty when there are none.

        Raises:
            SERequestStatusRecordUnreadableError: If a stored line is not a valid status.
        """
        changes = [status for status in await self._all_statuses() if status.request == query]
        self.logger.debug("Found %d status changes for request %d.", len(changes), query)
        return changes

    async def list_latest(self) -> List[RequestStatus]:
        """List the last change of each request, the most recently changed first.

        Returns:
            List[RequestStatus]: One change per request, ordered by change time descending, then request number.

        Raises:
            SERequestStatusRecordUnreadableError: If a stored line is not a valid status.
        """
        latest: Dict[int, RequestStatus] = {}
        for status in await self._all_statuses():
            latest[status.request] = status
        ordered = sorted(latest.values(), key=self._latest_order)
        self.logger.debug("Found the latest status of %d requests.", len(ordered))
        return ordered

    async def create_notice(self, payload: RequestNotice) -> RequestNotice:
        """Append one notice.

        Args:
            payload (RequestNotice): The notice to keep.

        Returns:
            RequestNotice: The notice kept.

        Raises:
            SEJsonLinesFileUnwritableError: If the line cannot be written.
        """
        self.logger.debug("Appending a notice for request %d.", payload.request)
        await asyncio.to_thread(self._append, payload.model_dump_json(), self.notices_path)
        self.logger.info("Appended a %s notice for request %d.", payload.kind.value, payload.request)
        return payload

    async def list_notices(self, company: str, channel: NoticeChannel) -> List[RequestNotice]:
        """List the notices of one company on one channel, newest first.

        Args:
            company (str): The company.
            channel (NoticeChannel): The channel.

        Returns:
            List[RequestNotice]: The notices, empty when there are none.

        Raises:
            SERequestNoticeRecordUnreadableError: If a stored line is not a valid notice.
        """
        stored = [
            item
            for item in enumerate(await self._all_notices())
            if item[1].company == company and item[1].channel == channel
        ]
        stored.sort(key=self._newest_first, reverse=True)
        self.logger.debug("Found %d notices on the %s channel.", len(stored), channel.value)
        return [notice for _, notice in stored]

    async def create_webhook(self, payload: RequestWebhook) -> RequestWebhook:
        """Append one webhook.

        Args:
            payload (RequestWebhook): The webhook to keep.

        Returns:
            RequestWebhook: The webhook kept.

        Raises:
            SEJsonLinesFileUnwritableError: If the line cannot be written.
        """
        self.logger.debug("Appending a webhook for request %d.", payload.request)
        await asyncio.to_thread(self._append, payload.model_dump_json(), self.webhooks_path)
        self.logger.info("Appended a webhook for request %d.", payload.request)
        return payload

    async def list_webhooks(self, request: int) -> List[RequestWebhook]:
        """List the webhooks of one request, oldest first.

        Args:
            request (int): The request number.

        Returns:
            List[RequestWebhook]: The webhooks, empty when there are none.

        Raises:
            SERequestWebhookRecordUnreadableError: If a stored line is not a valid webhook.
        """
        webhooks = [webhook for webhook in await self._all_webhooks() if webhook.request == request]
        webhooks.sort(key=self._occurred_at)
        self.logger.debug("Found %d webhooks for request %d.", len(webhooks), request)
        return webhooks
