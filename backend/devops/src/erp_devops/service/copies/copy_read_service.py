from __future__ import annotations

# Standard library imports
from datetime import UTC, datetime
from logging import Logger, getLogger
from typing import NoReturn, Optional

# Third-party imports
from pydantic import JsonValue

# First-party imports
from erp_devops.models.copies.copy_read import CopyRead
from erp_devops.models.copies.enums import CopyState, CopyTool, ReadOutcome
from erp_devops.models.copies.masked_copy import MaskedCopy
from erp_devops.service.copies.exceptions import SECopyNotFoundError, SECopyReadRefusedError
from erp_devops.service.masking.masker import Masker
from erp_devops.storage.copy.copy_repository import CopyRepository


class CopyReadService:
    """Serve an agent the reads of the masked copy of its run, and nothing else (BR-F25-04, REQ-T09-07, D442).

    Attributes:
        copies (CopyRepository): Where the copies are read and where every read, served or refused, is recorded.
        masker (Masker): The masking applied again to every answer.
        logger (Logger): Logger instance.

    Notes:
        - **Only the five tools of ``CopyTool`` are served, all of them reads.**
        - **A run without a copy, a copy not ready, another company and an unknown page are refused.**
        - Every read is audited, with no value read, and every answer is masked again on its way out.
        - **No value is ever logged**, only the run, the tool and the reason of a refusal.
    """

    def __init__(
        self,
        copies: CopyRepository,
        masker: Masker,
        logger: Optional[Logger] = None,
    ) -> None:
        """Initialise the service.

        Args:
            copies (CopyRepository): Where the copies are read and the reads are recorded.
            masker (Masker): The masking applied to every answer.
            logger (Optional[Logger]): Logger instance.
        """
        self.copies = copies
        self.masker = masker
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def record(self, run_id: str, tool: str, company_id: str, outcome: ReadOutcome, reason: Optional[str]) -> None:
        """Audit one read.

        Args:
            run_id (str): The run that reads.
            tool (str): The tool called.
            company_id (str): The company asked for.
            outcome (ReadOutcome): Whether the read is served or refused.
            reason (Optional[str]): Why it is refused.
        """
        self.copies.append_read(
            CopyRead(
                run_id=run_id,
                company_id=company_id,
                tool=tool,
                outcome=outcome,
                read_at=datetime.now(UTC),
                reason=reason,
            )
        )

    def refuse(self, run_id: str, tool: str, company_id: str, reason: str) -> NoReturn:
        """Audit a refused read, then raise.

        Args:
            run_id (str): The run that reads.
            tool (str): The tool called.
            company_id (str): The company asked for.
            reason (str): Why it is refused, with no value in it.

        Raises:
            SECopyReadRefusedError: Always.
        """
        self.record(run_id, tool, company_id, ReadOutcome.REFUSED, reason)
        self.logger.warning("Refused the read of run %s with tool %s. %s", run_id, tool, reason)
        self.logger.error("Refused the read of run %s.", run_id)
        raise SECopyReadRefusedError(
            f"Refused read of run {run_id!r} with tool {tool!r}. "  # noqa: E501
            f"{reason}"
        )

    def answer(self, copy: MaskedCopy, tool: CopyTool, page: Optional[str]) -> Optional[JsonValue]:
        """Build the answer of a tool, before it is masked again.

        Args:
            copy (MaskedCopy): The copy read.
            tool (CopyTool): The tool called.
            page (Optional[str]): The record kind to browse.

        Returns:
            Optional[JsonValue]: The answer, or ``None`` when the page is not a record kind of the copy.
        """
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

    ############################
    # Publicly Exposed Methods #
    ############################

    def read(self, run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue:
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
            self.refuse(run_id, tool, company_id, "The tool is not a read tool of the copy.")
        copy = self.copies.saved_copy(run_id)
        if copy is None:
            self.refuse(run_id, tool, company_id, "The run has no copy.")
        if copy.state is not CopyState.READY:
            self.refuse(run_id, tool, company_id, f"The copy is {copy.state.value}.")
        if copy.company_id != company_id:
            self.refuse(run_id, tool, company_id, "The company is not the one of the run.")
        content = self.answer(copy, called, page)
        if content is None:
            self.refuse(run_id, tool, company_id, "The page is not a record kind of the copy.")
        masked = self.masker.mask_value(copy.country, content)
        self.record(run_id, tool, company_id, ReadOutcome.SERVED, None)
        self.logger.info("Served the read of run %s with tool %s.", run_id, tool)
        return masked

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
