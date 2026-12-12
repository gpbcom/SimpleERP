from __future__ import annotations

# Standard library imports
from datetime import UTC, datetime
from logging import Logger, getLogger
from typing import NoReturn, Optional

# Third-party imports
from pydantic import JsonValue

# First-party imports
from erp_devops.service.bases.base import BaseService
from erp_devops.service.copy.exceptions import SECopyNotFoundError, SECopyReadRefusedError
from erp_devops.service.copy.masker import Masker
from erp_devops.service.factories.copy_refresh_job import CopyRefreshJobFactory
from erp_devops.service.platform.utils.guard import HealthDataGuard
from erp_devops.storage.bases.database import Database
from erp_devops.storage.copy.company_source import CompanySourceRepository
from erp_devops.storage.copy.copy import CopyRepository
from erp_devops.storage.copy.internals.enums import CopyRecord
from erp_models.base.no_payload import NoPayload
from erp_models.catalogs.copy.masking.catalog import MaskingCatalog
from erp_models.configuration.copy.copies import CopiesConfig
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.paging.list_page import ListPage
from erp_models.records.copy.enums import CopyTool, ReadOutcome
from erp_models.records.copy.masked import MaskedCopy
from erp_models.records.copy.read import CopyRead
from erp_models.schema.responses.copy.enums import CopyState


class CopyService(BaseService[JsonValue, RecordId, NoPayload, NoPayload, NoPayload]):
    """Serve an agent the reads of the masked copy of its run, and build the job that refreshes it (BR-F25-04, D442).

    Attributes:
        config (CopiesConfig): Where the masking catalogue and the health-data files are.
        database (Database): The open database the repositories read and write.
        copies (CopyRepository): Where the copies are read.
        sources (CompanySourceRepository): The reader of the live data.
        masker (Masker): The masking applied again to every answer.
        guard (HealthDataGuard): The health-data check.
        logger (Logger): Logger instance.

    Notes:
        - The commands are ``get``, ``copy_of`` and ``refresh_factory``, which builds the factory of the job that
          refreshes the copy of a company for a run. The job stays a runnable, built by its factory.
        - **The masking catalogue is loaded once, when the service is built.**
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
        config: CopiesConfig,
        database: Database,
        copy_repository: Optional[CopyRepository] = None,
        company_source_repository: Optional[CompanySourceRepository] = None,
        masker: Optional[Masker] = None,
        guard: Optional[HealthDataGuard] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Initialise the service.

        Args:
            config (CopiesConfig): The configuration of the copies.
            database (Database): The open database the default repositories read and write.
            copy_repository (Optional[CopyRepository]): Where the copies are read and every read is recorded.
                By default, one on the database.
            company_source_repository (Optional[CompanySourceRepository]): The reader of the live data. By default,
                one on the database.
            masker (Optional[Masker]): The masking applied to every answer. By default, one on the masking catalogue
                of the configuration.
            guard (Optional[HealthDataGuard]): The health-data check. By default, one on the sectors and the
                certification file of the configuration.
            logger (Optional[Logger]): Logger instance.
        """
        self.config = config
        self.database = database
        self.logger = logger if logger else getLogger(__name__)
        self.copies = copy_repository if copy_repository else CopyRepository(database)
        self.sources = company_source_repository if company_source_repository else CompanySourceRepository(database)
        self.masker = masker if masker else Masker(MaskingCatalog.load(config.masking_catalog_path))
        self.guard = guard if guard else HealthDataGuard(config.health_data_sectors, config.hds_certified_path)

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
                self.logger.info("Answering the status of the copy.")
                return {
                    "run_id": copy.run_id.value,
                    "company_id": copy.company_id.value,
                    "state": copy.state.value,
                    "refreshed_at": copy.refreshed_at.isoformat(),
                }
            case CopyTool.COPY_LOGS:
                self.logger.info("Answering the logs of the copy.")
                return list(copy.logs)
            case CopyTool.COPY_EVENTS:
                self.logger.info("Answering the events of the copy.")
                return list(copy.events)
            case CopyTool.COPY_METRICS:
                self.logger.info("Answering the metrics of the copy.")
                return dict(copy.metrics)
            case CopyTool.COPY_BROWSE:
                self.logger.info("Answering the browse of the copy.")
                if page is None:
                    return [kind for kind in sorted(copy.records)]
                if page not in copy.records:
                    return None
                return list(copy.records[page])
        return None

    async def _record(
        self, run_id: RecordId, tool: str, company_id: CompanyId, outcome: ReadOutcome, reason: Optional[str]
    ) -> None:
        """Audit one read.

        Args:
            run_id (RecordId): The run that reads.
            tool (str): The tool called.
            company_id (CompanyId): The company asked for.
            outcome (ReadOutcome): Whether the read is served or refused.
            reason (Optional[str]): Why it is refused.
        """
        await self.copies.create(
            CopyRead(
                run_id=run_id,
                company_id=company_id,
                tool=tool,
                outcome=outcome,
                read_at=datetime.now(UTC),
                reason=reason,
            )
        )

    async def _refuse(self, run_id: RecordId, tool: str, company_id: CompanyId, reason: str) -> NoReturn:
        """Audit a refused read, then raise.

        Args:
            run_id (RecordId): The run that reads.
            tool (str): The tool called.
            company_id (CompanyId): The company asked for.
            reason (str): Why it is refused, with no value in it.

        Raises:
            SECopyReadRefusedError: Always.
        """
        await self._record(run_id, tool, company_id, ReadOutcome.REFUSED, reason)
        self.logger.warning("Refused the read of run %s with tool %s. %s", run_id, tool, reason)
        self.logger.error("Refused the read of run %s.", run_id)
        raise SECopyReadRefusedError(
            f"Refused read of run {run_id.value!r} with tool {tool!r}. "  # noqa: E501
            f"{reason}"
        )

    ############################
    # Publicly Exposed Methods #
    ############################

    def refresh_factory(self, run_id: RecordId, company_id: CompanyId) -> CopyRefreshJobFactory:
        """Build the factory of the job that refreshes the copy of a company for a run.

        Args:
            run_id (RecordId): The run the copy serves.
            company_id (CompanyId): The company to copy.

        Returns:
            CopyRefreshJobFactory: The factory.
        """
        self.logger.info("Start building the refresh factory of run %s.", run_id.value)
        self.logger.debug("Building the refresh factory of run %s.", run_id)
        return CopyRefreshJobFactory(
            run_id=run_id,
            company_id=company_id,
            copies=self.copies,
            sources=self.sources,
            guard=self.guard,
            masker=self.masker,
        )

    async def get(  # type: ignore[override]
        self, run_id: RecordId, tool: str, company_id: CompanyId, page: Optional[str] = None
    ) -> JsonValue:
        """Serve one read of the copy of a run, and audit it.

        Args:
            run_id (RecordId): The run that reads.
            tool (str): The tool called.
            company_id (CompanyId): The company the agent asks for.
            page (Optional[str]): The record kind to browse, for ``copy_browse``.

        Returns:
            JsonValue: The answer, masked again.

        Raises:
            SECopyReadRefusedError: When the tool is not a read tool, the run has no copy, the copy is not ready, the
                company is not the one of the run, or the page is not a record kind of the copy.
        """
        self.logger.info("Start serving the read of run %s with tool %s.", run_id.value, tool)
        try:
            called = CopyTool(tool)
        except ValueError:
            await self._refuse(run_id, tool, company_id, "The tool is not a read tool of the copy.")
        copy = await self.copies.read(record=CopyRecord.PART, run_id=run_id, tool=called, page=page)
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
        self.logger.info("Start creating a read.")
        raise self._unsupported("create")

    async def update(self, key: RecordId, change: NoPayload) -> JsonValue:
        """Refuse the change of a read: the audit is append-only.

        Args:
            key (RecordId): The run identifier.
            change (NoPayload): Nothing.

        Returns:
            JsonValue: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start updating the read of run %s.", key.value)
        raise self._unsupported("update")

    async def delete(self, key: RecordId) -> None:
        """Refuse the deletion of a read: the audit is append-only.

        Args:
            key (RecordId): The run identifier.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start deleting the read of run %s.", key.value)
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
        self.logger.info("Start listing the reads.")
        raise self._unsupported("list")

    async def copy_of(self, run_id: RecordId) -> MaskedCopy:
        """Return the copy of a run.

        Args:
            run_id (RecordId): The run.

        Returns:
            MaskedCopy: The copy saved for the run.

        Raises:
            SECopyNotFoundError: When the run has no copy.
        """
        self.logger.info("Start returning the copy of run %s.", run_id.value)
        copy = await self.copies.read(run_id)
        if copy is None:
            self.logger.error("Run %s has no copy.", run_id)
            raise SECopyNotFoundError(
                f"Not found: the copy of run {run_id.value!r}. "  # noqa: E501
                "The run never refreshed one."
            )
        self.logger.debug("Found the copy of run %s.", run_id)
        return copy
