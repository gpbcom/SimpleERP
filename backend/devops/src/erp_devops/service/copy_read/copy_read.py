from __future__ import annotations

# Standard library imports
from datetime import UTC, datetime
from logging import Logger, getLogger
from typing import NoReturn, Optional

# Third-party imports
from pydantic import JsonValue

# First-party imports
from erp_devops.entities.services.base import BaseService
from erp_devops.models.copies.copy_read import CopyRead
from erp_devops.models.copies.enums import CopyState, CopyTool, ReadOutcome
from erp_devops.models.list_pages.list_page import ListPage
from erp_devops.models.masked_copies.masked_copy import MaskedCopy
from erp_devops.models.no_payloads.no_payload import NoPayload
from erp_devops.service.copy.exceptions.copy_errors import SECopyNotFoundError, SECopyReadRefusedError
from erp_devops.service.masker.masker import Masker
from erp_devops.storage.copy.copy import CopyRepository
from erp_devops.storage.copy_read.copy_read import CopyReadRepository


class CopyReadService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload]):
    """Serve an agent the reads of the masked copy of its run, and nothing else (BR-F25-04, REQ-T09-07, D442).

    Attributes:
        copies (CopyRepository): Where the copies are read.
        reads (CopyReadRepository): Where every read, served or refused, is recorded.
        masker (Masker): The masking applied again to every answer.
        logger (Logger): Logger instance.

    Notes:
        - The commands are ``get``, which serves and audits a read, and ``copy_of``. ``get`` takes the run, the tool,
          the company and the page, so its signature overrides the base one with ``# type: ignore[override]``.
        - ``create``, ``update``, ``delete`` and ``list`` raise ``SEOperationNotSupportedError``: the reads are audited
          by ``get`` itself.
        - **Only the five tools of ``CopyTool`` are served, all of them reads.**
        - **A run without a copy, a copy not ready, another company and an unknown page are refused.**
        - Every read is audited, with no value read, and every answer is masked again on its way out.
        - **No value is ever logged**, only the run, the tool and the reason of a refusal.
    """

    def __init__(
        self,
        copies: CopyRepository,
        reads: CopyReadRepository,
        masker: Masker,
        logger: Optional[Logger] = None,
    ) -> None:
        """Initialise the service.

        Args:
            copies (CopyRepository): Where the copies are read.
            reads (CopyReadRepository): Where the reads are recorded.
            masker (Masker): The masking applied to every answer.
            logger (Optional[Logger]): Logger instance.
        """
        self.copies = copies
        self.reads = reads
        self.masker = masker
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _answer(self, copy: MaskedCopy, tool: CopyTool, page: Optional[str]) -> Optional[JsonValue]:
        """Build the answer of a tool, before it is masked again.

        Args:
            copy (MaskedCopy): The copy read.
            tool (CopyTool): The tool called.
            page (Optional[str]): The record kind to browse.

        Returns:
            Optional[JsonValue]: The answer, or ``None`` when the page is not a record kind of the copy.
        """
        self.logger.debug("Building the answer of tool %s.", tool.value)
        match tool:
            case CopyTool.COPY_STATUS:
                return {
                    "run_id": copy.run_id,
                    "company_id": copy.company_id,
                    "state": copy.state.value,
                    "refreshed_at": copy.refreshed_at.isoformat(),
                }
            case CopyTool.COPY_LOGS:
                return list(copy.logs)
            case CopyTool.COPY_EVENTS:
                return list(copy.events)
            case CopyTool.COPY_METRICS:
                return dict(copy.metrics)
            case CopyTool.COPY_BROWSE:
                if page is None:
                    return [kind for kind in sorted(copy.records)]
                if page not in copy.records:
                    return None
                return list(copy.records[page])
        return None

    async def _record(
        self, run_id: str, tool: str, company_id: str, outcome: ReadOutcome, reason: Optional[str]
    ) -> None:
        """Audit one read.

        Args:
            run_id (str): The run that reads.
            tool (str): The tool called.
            company_id (str): The company asked for.
            outcome (ReadOutcome): Whether the read is served or refused.
            reason (Optional[str]): Why it is refused.
        """
        await self.reads.create(
            CopyRead(
                run_id=run_id,
                company_id=company_id,
                tool=tool,
                outcome=outcome,
                read_at=datetime.now(UTC),
                reason=reason,
            )
        )

    async def _refuse(self, run_id: str, tool: str, company_id: str, reason: str) -> NoReturn:
        """Audit a refused read, then raise.

        Args:
            run_id (str): The run that reads.
            tool (str): The tool called.
            company_id (str): The company asked for.
            reason (str): Why it is refused, with no value in it.

        Raises:
            SECopyReadRefusedError: Always.
        """
        await self._record(run_id, tool, company_id, ReadOutcome.REFUSED, reason)
        self.logger.warning("Refused the read of run %s with tool %s. %s", run_id, tool, reason)
        self.logger.error("Refused the read of run %s.", run_id)
        raise SECopyReadRefusedError(
            f"Refused read of run {run_id!r} with tool {tool!r}. "  # noqa: E501
            f"{reason}"
        )

    ############################
    # Publicly Exposed Methods #
    ############################

    async def get(  # type: ignore[override]
        self, run_id: str, tool: str, company_id: str, page: Optional[str] = None
    ) -> JsonValue:
        """Serve one read of the copy of a run, and audit it.

        Args:
            run_id (str): The run that reads.
            tool (str): The tool called.
            company_id (str): The company the agent asks for.
            page (Optional[str]): The record kind to browse, for ``copy_browse``.

        Returns:
            JsonValue: The answer, masked again.

        Raises:
            SECopyReadRefusedError: When the tool is not a read tool, the run has no copy, the copy is not ready, the
                company is not the one of the run, or the page is not a record kind of the copy.
        """
        try:
            called = CopyTool(tool)
        except ValueError:
            await self._refuse(run_id, tool, company_id, "The tool is not a read tool of the copy.")
        copy = await self.copies.read(run_id)
        if copy is None:
            await self._refuse(run_id, tool, company_id, "The run has no copy.")
        if copy.state is not CopyState.READY:
            await self._refuse(run_id, tool, company_id, f"The copy is {copy.state.value}.")
        if copy.company_id != company_id:
            await self._refuse(run_id, tool, company_id, "The company is not the one of the run.")
        content = self._answer(copy, called, page)
        if content is None:
            await self._refuse(run_id, tool, company_id, "The page is not a record kind of the copy.")
        masked = self.masker.mask_value(copy.country, content)
        await self._record(run_id, tool, company_id, ReadOutcome.SERVED, None)
        self.logger.info("Served the read of run %s with tool %s.", run_id, tool)
        return masked

    async def create(self, payload: NoPayload) -> JsonValue:
        """Refuse the creation of a read: ``get`` audits each one.

        Args:
            payload (NoPayload): Nothing.

        Returns:
            JsonValue: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("create")

    async def update(self, key: str, change: NoPayload) -> JsonValue:
        """Refuse the change of a read: the audit is append-only.

        Args:
            key (str): The run identifier.
            change (NoPayload): Nothing.

        Returns:
            JsonValue: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("update")

    async def delete(self, key: str) -> None:
        """Refuse the deletion of a read: the audit is append-only.

        Args:
            key (str): The run identifier.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("delete")

    async def list(self, query: NoPayload) -> ListPage:  # type: ignore[override]
        """Refuse the listing of reads: the audit is read apart.

        Args:
            query (NoPayload): Nothing.

        Returns:
            ListPage: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("list")

    async def copy_of(self, run_id: str) -> MaskedCopy:
        """Return the copy of a run.

        Args:
            run_id (str): The run.

        Returns:
            MaskedCopy: The copy saved for the run.

        Raises:
            SECopyNotFoundError: When the run has no copy.
        """
        copy = await self.copies.read(run_id)
        if copy is None:
            self.logger.error("Run %s has no copy.", run_id)
            raise SECopyNotFoundError(
                f"Not found: the copy of run {run_id!r}. "  # noqa: E501
                "The run never refreshed one."
            )
        self.logger.debug("Found the copy of run %s.", run_id)
        return copy
