from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import ClassVar, List, Optional, Type

# Third-party imports
from pydantic import JsonValue

# First-party imports
from common_storage_lib.adapters.base.table import TableAdapter
from common_storage_lib.adapters.source.copy.company_source.sector import CompanySourceSectorAdapter
from common_storage_lib.adapters.source.copy.company_source.value import CompanySourceValueAdapter
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.source.copy.company_source.company_source import CompanySourceTable
from erp_models.ids.company_id import CompanyId
from erp_models.records.copy.company.source import CompanySource


class CompanySourceAdapter(TableAdapter[CompanySource, CompanySourceTable]):
    """The aggregate adapter of the data of a hosted company, which composes its value and sector adapters.

    Attributes:
        COUNTRY_KEY (ClassVar[str]): The key of the document that holds the country.
        company_id (CompanyId): The company, which its model lacks.
        values (CompanySourceValueAdapter): The adapter of the document.
        sectors (CompanySourceSectorAdapter): The adapter of the sectors.
    """

    COUNTRY_KEY: ClassVar[str] = "country"

    def __init__(self, company_id: CompanyId, logger: Optional[Logger] = None) -> None:
        """Initialise the adapter and the adapters of its parts.

        Args:
            company_id (CompanyId): The company of the document.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger)
        self.company_id = company_id
        self.values = CompanySourceValueAdapter(company_id=company_id)
        self.sectors = CompanySourceSectorAdapter(company_id=company_id)

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    def table(self) -> Type[CompanySourceTable]:
        """Give the table class of the company row.

        Returns:
            Type[CompanySourceTable]: The table class.
        """
        return CompanySourceTable

    def to_rows(self, model: CompanySource) -> List[TableBase]:
        """Give the company row, then the value rows of the document, then the sector rows.

        Args:
            model (CompanySource): The document of the company.

        Returns:
            List[TableBase]: The rows, each parent before its children.

        Notes:
            - The country of the row is the document's ``country`` when that is a text, else ``None``.
            - The load date is given by the database.
        """
        self.logger.info("Start giving the rows.")
        country: JsonValue = model.root.get(self.COUNTRY_KEY)
        company = CompanySourceTable(
            company_id=self.company_id.value,
            country=country if isinstance(country, str) else None,
        )
        rows: List[TableBase] = [company, *self.values.to_rows(model), *self.sectors.to_rows(model)]
        return rows

    def to_model(self, rows: List[TableBase]) -> CompanySource:
        """Build the document back from the value rows alone, the company and sector rows being derived from it.

        Args:
            rows (List[TableBase]): The rows, in any order.

        Returns:
            CompanySource: The document.

        Raises:
            SEAdapterRowsError: If there is no value row, or the rows do not make an object.
        """
        self.logger.info("Start building the document from %d rows.", len(rows))
        return self.values.to_model(rows)
