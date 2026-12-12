from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import List, Optional, Type

# First-party imports
from common_storage_lib.adapters.base.document import DocumentAdapter
from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.source.copy.company_source.company_source import CompanySourceTable
from common_storage_lib.tables.source.copy.company_source.value import CompanySourceValueTable
from erp_models.ids.company_id import CompanyId
from erp_models.records.copy.company.source import CompanySource


class CompanySourceValueAdapter(DocumentAdapter[CompanySource, CompanySourceValueTable]):
    """The adapter of the document of a company, one value row per leaf.

    Attributes:
        company_id (CompanyId): The company, which its model lacks.

    Notes:
        - **A document is never logged.**
    """

    def __init__(self, company_id: CompanyId, logger: Optional[Logger] = None) -> None:
        """Initialise the adapter.

        Args:
            company_id (CompanyId): The company of the document.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger)
        self.company_id = company_id

    ############################
    # Internal Helpers Methods #
    ############################

    def _row(self, parent: TableBase, path: str) -> CompanySourceValueTable:
        """Give a new value row with the company of the parent row and this path.

        Args:
            parent (TableBase): The company row.
            path (str): The path of the value.

        Returns:
            CompanySourceValueTable: The new row.

        Raises:
            SEAdapterRowsError: If the parent is not a company row.

        Notes:
            - Runs for every event: the outcome is logged by ``to_values``.
        """
        if not isinstance(parent, CompanySourceTable):
            self.logger.error("The parent of a value row is a %s, not a company row.", type(parent).__name__)
            raise SEAdapterRowsError("The parent of a value row is not a company row.")
        return CompanySourceValueTable(company_id=parent.company_id, path=path)

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    def table(self) -> Type[CompanySourceValueTable]:
        """Give the table class of the value rows.

        Returns:
            Type[CompanySourceValueTable]: The table class.
        """
        return CompanySourceValueTable

    def to_rows(self, model: CompanySource) -> List[TableBase]:
        """Give the value rows of the whole document, and no other row.

        Args:
            model (CompanySource): The document of the company.

        Returns:
            List[TableBase]: The value rows.
        """
        self.logger.info("Start giving the value rows.")
        parent = CompanySourceTable(company_id=self.company_id.value)
        rows: List[TableBase] = list(self.to_values(parent, model.root))
        return rows

    def to_model(self, rows: List[TableBase]) -> CompanySource:
        """Build the document of a company from its value rows alone.

        Args:
            rows (List[TableBase]): The value rows, in any order. Other rows are left out.

        Returns:
            CompanySource: The document.

        Raises:
            SEAdapterRowsError: If there is no value row, or the rows do not make an object.
        """
        self.logger.info("Start building the document from %d rows.", len(rows))
        document = self.to_document([row for row in rows if isinstance(row, CompanySourceValueTable)])
        if not isinstance(document, dict):
            self.logger.error("The value rows do not make an object.")
            raise SEAdapterRowsError("The value rows do not make an object.")
        return CompanySource(root=document)
