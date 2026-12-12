from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import List, Optional, Type

# Third-party imports
from pydantic import ValidationError

# First-party imports
from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.base.table import TableAdapter
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.devops.request.feedback.comment import RequestCommentTable
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.comment import RequestComment


class RequestCommentAdapter(TableAdapter[RequestComment, RequestCommentTable]):
    """The adapter of the comment on a request."""

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Initialise the adapter.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger)

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    def table(self) -> Type[RequestCommentTable]:
        """Give the table class of the rows.

        Returns:
            Type[RequestCommentTable]: The table class.
        """
        return RequestCommentTable

    def to_rows(self, model: RequestComment) -> List[TableBase]:
        """Give the row of the model, and no other row.

        Args:
            model (RequestComment): The model.

        Returns:
            List[TableBase]: The one row.
        """
        self.logger.info("Start giving the rows of one comment on a request.")
        row = RequestCommentTable(
            ticket_number=model.request,
            company_id=model.company.value,
            text=model.text,
            created_at=model.created_at,
        )
        rows: List[TableBase] = [row]
        return rows

    def to_model(self, rows: List[TableBase]) -> RequestComment:
        """Build the model back from its row.

        Args:
            rows (List[TableBase]): The one row of the table.

        Returns:
            RequestComment: The model.

        Raises:
            SEAdapterRowsError: If the rows are not exactly one row of the table, or do not build a valid model.
        """
        self.logger.info("Start building one comment on a request from %d rows.", len(rows))
        row = rows[0] if len(rows) == 1 else None
        if not isinstance(row, RequestCommentTable):
            self.logger.error("Expected one row of the table RequestCommentTable, got %d rows.", len(rows))
            raise SEAdapterRowsError("Expected one row of the table RequestCommentTable.")
        try:
            model = RequestComment(
                request=row.ticket_number,
                company=CompanyId(value=row.company_id),
                text=row.text,
                created_at=row.created_at,
            )
        except (ValidationError, ValueError) as error:
            self.logger.error("Cannot build one comment on a request: %s.", type(error).__name__)
            raise SEAdapterRowsError("Cannot build one comment on a request from its row.") from error
        self.logger.debug("Built one comment on a request.")
        return model
