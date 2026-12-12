from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import List, Optional

# Third-party imports
from pydantic import ValidationError
from sqlalchemy import select

# First-party imports
from common_storage_lib.adapters.base.exceptions import SEAdapterError
from common_storage_lib.adapters.source.copy.company_source.company_source import CompanySourceAdapter
from common_storage_lib.tables.source.copy.company_source.company_source import CompanySourceTable
from common_storage_lib.tables.source.copy.company_source.value import CompanySourceValueTable
from erp_devops.storage.bases.database import Database
from erp_devops.storage.bases.sql import SqlRepository
from erp_devops.storage.copy.exceptions import SECompanySourceNotFoundError, SECompanySourceUnreadableError
from erp_models.base.no_payload import NoPayload
from erp_models.ids.company_id import CompanyId
from erp_models.records.copy.company.exceptions import SEInvalidCompanySourceException
from erp_models.records.copy.company.source import CompanySource


class CompanySourceRepository(SqlRepository[CompanySource, CompanyId, NoPayload, NoPayload, NoPayload]):
    """Read the live data of a company, the source of its masked copy (D442, BR-F25-04).

    Attributes:
        database (Database): The open database the statements run on.
        logger (Logger): Logger instance.

    Notes:
        - The entity is the company source: the document of one company, a row of ``source.company_source``.
        - ``read`` gives it back by company id, from the value rows of its document, and
          raises when the company has no row.
        - ``create``, ``update``, ``delete`` and ``list`` raise ``SEOperationNotSupportedError``: the hosting side
          loads this data with the loader user, and the service only reads it.
        - **No value of a company is ever logged**, only that a read happened.
    """

    def __init__(self, database: Database, logger: Optional[Logger] = None) -> None:
        """Initialise the repository.

        Args:
            database (Database): The open database the statements run on.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(database, logger)

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: NoPayload) -> CompanySource:
        """Refuse: the live data is read-only.

        Args:
            payload (NoPayload): Nothing.

        Returns:
            CompanySource: Never returned, the call always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start creating a company source.")
        raise self._unsupported("create")

    async def read(self, key: Optional[CompanyId] = None) -> Optional[CompanySource]:
        """Read the live data of a company.

        Args:
            key (Optional[CompanyId]): The company, ``None`` reads nothing.

        Returns:
            Optional[CompanySource]: The company's data, ``None`` when no key is given, otherwise never ``None``.

        Raises:
            SECompanySourceNotFoundError: When the company has no row.
            SECompanySourceUnreadableError: When the document is not a valid company source.

        Notes:
            - Rows of one parent: the value rows of the one company's document.
        """
        self.logger.info("Start reading the live data of a company.")
        if key is None:
            self.logger.debug("No company asked for, nothing to read.")
            return None
        companies = await self._records(
            CompanySourceTable, select(CompanySourceTable).where(CompanySourceTable.company_id == key.value).limit(1)
        )
        if not companies:
            self.logger.error("No source for the company asked for.")
            raise SECompanySourceNotFoundError(f"No source for company {key.value!r}.")
        values = await self._records(
            CompanySourceValueTable,
            select(CompanySourceValueTable).where(CompanySourceValueTable.company_id == key.value),
        )
        try:
            source = CompanySourceAdapter(key).to_model(list(values))
        except (SEAdapterError, ValidationError, SEInvalidCompanySourceException) as error:
            self.logger.error("Cannot read the source of a company: %s.", type(error).__name__)
            raise SECompanySourceUnreadableError(f"Cannot read the source of company {key.value!r}.") from error
        self.logger.debug("Read the live data of a company.")
        return source

    async def update(self, key: CompanyId, change: NoPayload) -> CompanySource:
        """Refuse: the live data is read-only.

        Args:
            key (CompanyId): The company.
            change (NoPayload): Nothing.

        Returns:
            CompanySource: Never returned, the call always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start updating the live data of a company.")
        raise self._unsupported("update")

    async def delete(self, key: CompanyId) -> None:
        """Refuse: the live data is read-only.

        Args:
            key (CompanyId): The company.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start deleting the live data of a company.")
        raise self._unsupported("delete")

    async def list(self, query: Optional[NoPayload] = None) -> List[CompanySource]:
        """Refuse: the companies are not listed.

        Args:
            query (Optional[NoPayload]): Nothing.

        Returns:
            List[CompanySource]: Never returned, the call always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start listing the company sources.")
        raise self._unsupported("list")
