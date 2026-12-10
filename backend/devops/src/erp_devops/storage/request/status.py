from __future__ import annotations

# Standard library imports
import asyncio
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Tuple

# Third-party imports
from pydantic import ValidationError

# First-party imports
from erp_devops.storage.bases.base import BaseRepository
from erp_devops.storage.bases.json_lines import JsonLinesRepository
from erp_devops.storage.request.exceptions import (
    SERequestCommentRecordUnreadableError,
    SERequestNoticeRecordUnreadableError,
    SERequestOfferChoiceRecordUnreadableError,
    SERequestRatingRecordUnreadableError,
    SERequestStatusRecordUnreadableError,
    SERequestWebhookRecordUnreadableError,
)
from erp_models.base.no_payload import NoPayload
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.comment import RequestComment
from erp_models.records.request.exceptions import (
    SEInvalidRequestCommentException,
    SEInvalidRequestRatingException,
    SEInvalidRequestStatusException,
)
from erp_models.records.request.notice.enums import NoticeChannel
from erp_models.records.request.notice.exceptions import SEInvalidRequestNoticeException
from erp_models.records.request.notice.notice import RequestNotice
from erp_models.records.request.offer.choice import RequestOfferChoice
from erp_models.records.request.offer.exceptions import SEInvalidRequestOfferChoiceException
from erp_models.records.request.rating import RequestRating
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
        comments_path (Path): The append-only file holding one line per customer comment.
        ratings_path (Path): The append-only file holding one line per rating.
        offer_choices_path (Path): The append-only file holding one line per offer choice.
        COMMENTS_FILE (str): The default name of the comments file, beside the statuses file.
        RATINGS_FILE (str): The default name of the ratings file, beside the statuses file.
        OFFER_CHOICES_FILE (str): The default name of the offer choices file, beside the statuses file.
        logger (Logger): Logger instance.

    Notes:
        - The entity is the request status: its key is its request number, ``read`` gives the last change and
          ``list`` every change, so every change stays audited.
        - **Commands:** ``create``, ``read``, ``list`` and ``list_latest`` of the statuses, ``create_notice`` and
          ``list_notices`` of the notices, ``create_webhook`` and ``list_webhooks`` of the webhooks,
          ``create_comment`` and ``list_comments`` of the comments, ``create_rating`` and ``read_rating`` of the
          ratings, ``create_offer_choice`` and ``read_offer_choice`` of the offer choices.
        - A comments, ratings or offer choices path left ``None`` is a file beside the statuses file.
        - A rating is read as the last line of a company, an offer choice as its first line.
        - **Unsupported:** ``update`` and ``delete`` raise ``SEOperationNotSupportedError``.
        - A line that does not validate stops the read with ``SERequestStatusRecordUnreadableError``,
          ``SERequestNoticeRecordUnreadableError`` or ``SERequestWebhookRecordUnreadableError``,
          ``SERequestCommentRecordUnreadableError``,
          ``SERequestRatingRecordUnreadableError`` or ``SERequestOfferChoiceRecordUnreadableError``.
        - The blocking file work runs through ``asyncio.to_thread``.
        - **A line's content is never logged, only request numbers and counts.**
    """

    COMMENTS_FILE: ClassVar[str] = "request-comments.jsonl"
    RATINGS_FILE: ClassVar[str] = "request-ratings.jsonl"
    OFFER_CHOICES_FILE: ClassVar[str] = "request-offer-choices.jsonl"

    def __init__(
        self,
        statuses_path: Path,
        notices_path: Path,
        webhooks_path: Path,
        comments_path: Optional[Path] = None,
        ratings_path: Optional[Path] = None,
        offer_choices_path: Optional[Path] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Initialise the repository.

        Args:
            statuses_path (Path): The append-only file the status changes are stored in.
            notices_path (Path): The append-only file the notices are stored in.
            webhooks_path (Path): The append-only file the webhooks are stored in.
            comments_path (Optional[Path]): The comments file, beside the statuses file when ``None``.
            ratings_path (Optional[Path]): The ratings file, beside the statuses file when ``None``.
            offer_choices_path (Optional[Path]): The offer choices file, beside the statuses file when ``None``.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(statuses_path, logger)
        self.logger = logger if logger else getLogger(__name__)
        self.notices_path = notices_path
        self.webhooks_path = webhooks_path
        self.comments_path = comments_path if comments_path else statuses_path.with_name(self.COMMENTS_FILE)
        self.ratings_path = ratings_path if ratings_path else statuses_path.with_name(self.RATINGS_FILE)
        self.offer_choices_path = (
            offer_choices_path if offer_choices_path else statuses_path.with_name(self.OFFER_CHOICES_FILE)
        )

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

    def _parse_comment(self, line: str) -> RequestComment:
        """Read one stored line as a comment.

        Args:
            line (str): The stored line.

        Returns:
            RequestComment: The record.

        Raises:
            SERequestCommentRecordUnreadableError: If the line is not valid.
        """
        try:
            return RequestComment.model_validate_json(line)
        except (ValidationError, SEInvalidRequestCommentException) as error:
            self.logger.error("Cannot read a comment line: %s.", type(error).__name__)
            raise SERequestCommentRecordUnreadableError("Cannot read a comment line.") from error

    def _parse_rating(self, line: str) -> RequestRating:
        """Read one stored line as a rating.

        Args:
            line (str): The stored line.

        Returns:
            RequestRating: The record.

        Raises:
            SERequestRatingRecordUnreadableError: If the line is not valid.
        """
        try:
            return RequestRating.model_validate_json(line)
        except (ValidationError, SEInvalidRequestRatingException) as error:
            self.logger.error("Cannot read a rating line: %s.", type(error).__name__)
            raise SERequestRatingRecordUnreadableError("Cannot read a rating line.") from error

    def _parse_offer_choice(self, line: str) -> RequestOfferChoice:
        """Read one stored line as an offer choice.

        Args:
            line (str): The stored line.

        Returns:
            RequestOfferChoice: The record.

        Raises:
            SERequestOfferChoiceRecordUnreadableError: If the line is not valid.
        """
        try:
            return RequestOfferChoice.model_validate_json(line)
        except (ValidationError, SEInvalidRequestOfferChoiceException) as error:
            self.logger.error("Cannot read a offer choice line: %s.", type(error).__name__)
            raise SERequestOfferChoiceRecordUnreadableError("Cannot read a offer choice line.") from error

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

    async def _all_comments(self) -> List[RequestComment]:
        """Read every stored comment, off the event loop.

        Returns:
            List[RequestComment]: The records, in stored order.

        Raises:
            SERequestCommentRecordUnreadableError: If a line is not valid.
            SEJsonLinesFileUnreadableError: If the file cannot be read.
        """
        self.logger.debug("Reading every stored request comment.")
        lines = await asyncio.to_thread(self._read_lines, self.comments_path)
        return [self._parse_comment(line) for line in lines]

    async def _all_ratings(self) -> List[RequestRating]:
        """Read every stored rating, off the event loop.

        Returns:
            List[RequestRating]: The records, in stored order.

        Raises:
            SERequestRatingRecordUnreadableError: If a line is not valid.
            SEJsonLinesFileUnreadableError: If the file cannot be read.
        """
        self.logger.debug("Reading every stored request rating.")
        lines = await asyncio.to_thread(self._read_lines, self.ratings_path)
        return [self._parse_rating(line) for line in lines]

    async def _all_offer_choices(self) -> List[RequestOfferChoice]:
        """Read every stored offer choice, off the event loop.

        Returns:
            List[RequestOfferChoice]: The records, in stored order.

        Raises:
            SERequestOfferChoiceRecordUnreadableError: If a line is not valid.
            SEJsonLinesFileUnreadableError: If the file cannot be read.
        """
        self.logger.debug("Reading every stored request offer choice.")
        lines = await asyncio.to_thread(self._read_lines, self.offer_choices_path)
        return [self._parse_offer_choice(line) for line in lines]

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
        self.logger.info("Start appending a status change for request %d.", payload.request)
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
        self.logger.info("Start reading the last status of request %d.", key)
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
        self.logger.info("Start updating the status of request %d.", key)
        raise self._unsupported("update")

    async def delete(self, key: int) -> None:
        """Refuse the deletion of a status: the changes stay for the audit.

        Args:
            key (int): The request number.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start deleting the status of request %d.", key)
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
        self.logger.info("Start listing the status changes of request %d.", query)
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
        self.logger.info("Start listing the latest status of each request.")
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
        self.logger.info("Start appending a notice for request %d.", payload.request)
        await asyncio.to_thread(self._append, payload.model_dump_json(), self.notices_path)
        self.logger.info("Appended a %s notice for request %d.", payload.kind.value, payload.request)
        return payload

    async def list_notices(self, company: CompanyId, channel: NoticeChannel) -> List[RequestNotice]:
        """List the notices of one company on one channel, newest first.

        Args:
            company (CompanyId): The company.
            channel (NoticeChannel): The channel.

        Returns:
            List[RequestNotice]: The notices, empty when there are none.

        Raises:
            SERequestNoticeRecordUnreadableError: If a stored line is not a valid notice.
        """
        self.logger.info("Start listing the notices of one company on the %s channel.", channel.value)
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
        self.logger.info("Start appending a webhook for request %d.", payload.request)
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
        self.logger.info("Start listing the webhooks of request %d.", request)
        webhooks = [webhook for webhook in await self._all_webhooks() if webhook.request == request]
        webhooks.sort(key=self._occurred_at)
        self.logger.debug("Found %d webhooks for request %d.", len(webhooks), request)
        return webhooks

    async def create_comment(self, payload: RequestComment) -> RequestComment:
        """Append one comment.

        Args:
            payload (RequestComment): The record to keep.

        Returns:
            RequestComment: The record kept.

        Raises:
            SEJsonLinesFileUnwritableError: If the line cannot be written.
        """
        self.logger.info("Start appending a comment for request %d.", payload.request)
        await asyncio.to_thread(self._append, payload.model_dump_json(), self.comments_path)
        self.logger.info("Appended a comment for request %d.", payload.request)
        return payload

    async def list_comments(self, request: int, company: CompanyId) -> List[RequestComment]:
        """List the comments of one company on one request, oldest first.

        Args:
            request (int): The request number.
            company (CompanyId): The company.

        Returns:
            List[RequestComment]: The comments, empty when there are none.

        Raises:
            SERequestCommentRecordUnreadableError: If a stored line is not a valid comment.
        """
        self.logger.info("Start listing the comments of request %d.", request)
        comments = [
            comment
            for comment in await self._all_comments()
            if comment.request == request and comment.company == company
        ]
        self.logger.debug("Found %d comments for request %d.", len(comments), request)
        return comments

    async def create_rating(self, payload: RequestRating) -> RequestRating:
        """Append one rating.

        Args:
            payload (RequestRating): The record to keep.

        Returns:
            RequestRating: The record kept.

        Raises:
            SEJsonLinesFileUnwritableError: If the line cannot be written.
        """
        self.logger.info("Start appending a rating for request %d.", payload.request)
        await asyncio.to_thread(self._append, payload.model_dump_json(), self.ratings_path)
        self.logger.info("Appended a rating for request %d.", payload.request)
        return payload

    async def read_rating(self, request: int, company: CompanyId) -> Optional[RequestRating]:
        """Find the last rating of one company on one request.

        Args:
            request (int): The request number.
            company (CompanyId): The company.

        Returns:
            Optional[RequestRating]: The last rating, or ``None`` when there is none.

        Raises:
            SERequestRatingRecordUnreadableError: If a stored line is not a valid rating.
        """
        self.logger.info("Start reading the rating of request %d.", request)
        found: Optional[RequestRating] = None
        for rating in await self._all_ratings():
            if rating.request == request and rating.company == company:
                found = rating
        if found is None:
            self.logger.debug("No rating for request %d.", request)
        return found

    async def create_offer_choice(self, payload: RequestOfferChoice) -> RequestOfferChoice:
        """Append one offer choice.

        Args:
            payload (RequestOfferChoice): The record to keep.

        Returns:
            RequestOfferChoice: The record kept.

        Raises:
            SEJsonLinesFileUnwritableError: If the line cannot be written.
        """
        self.logger.info("Start appending an offer choice for request %d.", payload.request)
        await asyncio.to_thread(self._append, payload.model_dump_json(), self.offer_choices_path)
        self.logger.info("Appended a offer choice for request %d.", payload.request)
        return payload

    async def read_offer_choice(self, request: int, company: CompanyId) -> Optional[RequestOfferChoice]:
        """Find the first offer choice of one company on one request.

        Args:
            request (int): The request number.
            company (CompanyId): The company.

        Returns:
            Optional[RequestOfferChoice]: The first choice, or ``None`` when there is none.

        Raises:
            SERequestOfferChoiceRecordUnreadableError: If a stored line is not a valid offer choice.
        """
        self.logger.info("Start reading the offer choice of request %d.", request)
        for choice in await self._all_offer_choices():
            if choice.request == request and choice.company == company:
                return choice
        self.logger.debug("No offer choice for request %d.", request)
        return None
