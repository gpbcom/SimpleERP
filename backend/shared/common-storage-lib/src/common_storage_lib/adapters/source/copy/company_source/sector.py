from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import ClassVar, Dict, List, Optional, Type

# Third-party imports
from pydantic import JsonValue

# First-party imports
from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.base.table import TableAdapter
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.source.copy.company_source.company_source import CompanySourceTable
from common_storage_lib.tables.source.copy.company_source.sector import CompanySourceSectorTable
from erp_models.ids.company_id import CompanyId
from erp_models.records.copy.company.source import CompanySource


class CompanySourceSectorAdapter(TableAdapter[CompanySource, CompanySourceSectorTable]):
    """The adapter of the sectors of a company, one row per distinct sector of the document.

    Attributes:
        KEY (ClassVar[str]): The key of the document that lists the sectors.
        company_id (CompanyId): The company, which its model lacks.

    Notes:
        - Only the non-empty texts of the list become rows: the table refuses an empty sector.
    """

    KEY: ClassVar[str] = "sectors"

    def __init__(self, company_id: CompanyId, logger: Optional[Logger] = None) -> None:
        """Initialise the adapter.

        Args:
            company_id (CompanyId): The company of the sectors.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger)
        self.company_id = company_id

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    def table(self) -> Type[CompanySourceSectorTable]:
        """Give the table class of the sector rows.

        Returns:
            Type[CompanySourceSectorTable]: The table class.
        """
        return CompanySourceSectorTable

    def to_rows(self, model: CompanySource) -> List[TableBase]:
        """Give one row per distinct text of the ``sectors`` list of the document.

        Args:
            model (CompanySource): The document of the company.

        Returns:
            List[TableBase]: The sector rows, in the order of first appearance. None when ``sectors`` is not a list.
        """
        self.logger.info("Start giving the sector rows.")
        sectors: JsonValue = model.root.get(self.KEY)
        names: List[str] = []
        if isinstance(sectors, list):
            names = list(dict.fromkeys(item for item in sectors if isinstance(item, str) and item))
        rows: List[TableBase] = [
            CompanySourceSectorTable(company_id=self.company_id.value, sector=name) for name in names
        ]
        return rows

    def to_model(self, rows: List[TableBase]) -> CompanySource:
        """Build a document with only its sectors filled, from the company row and the sector rows.

        Args:
            rows (List[TableBase]): The company row and the sector rows. Other rows are left out.

        Returns:
            CompanySource: The document, with a sorted ``sectors`` list, or empty when there is no sector row.

        Raises:
            SEAdapterRowsError: If the company row is missing, or there is more than one.
        """
        self.logger.info("Start building the sectors from %d rows.", len(rows))
        companies = [row for row in rows if isinstance(row, CompanySourceTable)]
        if len(companies) != 1:
            self.logger.error("Expected one company row, got %d.", len(companies))
            raise SEAdapterRowsError(f"Expected one company row, got {len(companies)}.")
        names = sorted(row.sector for row in rows if isinstance(row, CompanySourceSectorTable))
        document: Dict[str, JsonValue] = {self.KEY: list(names)} if names else {}
        return CompanySource(root=document)
