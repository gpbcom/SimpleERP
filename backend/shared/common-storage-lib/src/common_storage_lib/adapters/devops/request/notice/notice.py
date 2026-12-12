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
from common_storage_lib.tables.devops.request.notice.notice import RequestNoticeTable
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.enums import RequestState
from erp_models.records.request.notice.enums import NoticeChannel, NoticeKind
from erp_models.records.request.notice.notice import RequestNotice


class RequestNoticeAdapter(TableAdapter[RequestNotice, RequestNoticeTable]):
    """The adapter of the notice sent about a request."""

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
    def table(self) -> Type[RequestNoticeTable]:
        """Give the table class of the rows.

        Returns:
            Type[RequestNoticeTable]: The table class.
        """
        return RequestNoticeTable

    def to_rows(self, model: RequestNotice) -> List[TableBase]:
        """Give the row of the model, and no other row.

        Args:
            model (RequestNotice): The model.

        Returns:
            List[TableBase]: The one row.
        """
        self.logger.info("Start giving the rows of one notice sent about a request.")
        row = RequestNoticeTable(
            ticket_number=model.request,
            company_id=model.company.value,
            reporter=model.reporter,
            channel=model.channel.value,
            kind=model.kind.value,
            status=model.status.value,
            release=model.release,
            reason=model.reason,
            text=model.text,
            ai_disclosed=model.ai_disclosed,
            factory_link=model.factory_link,
            created_at=model.created_at,
        )
        rows: List[TableBase] = [row]
        return rows

    def to_model(self, rows: List[TableBase]) -> RequestNotice:
        """Build the model back from its row.

        Args:
            rows (List[TableBase]): The one row of the table.

        Returns:
            RequestNotice: The model.

        Raises:
            SEAdapterRowsError: If the rows are not exactly one row of the table, or do not build a valid model.
        """
        self.logger.info("Start building one notice sent about a request from %d rows.", len(rows))
        row = rows[0] if len(rows) == 1 else None
        if not isinstance(row, RequestNoticeTable):
            self.logger.error("Expected one row of the table RequestNoticeTable, got %d rows.", len(rows))
            raise SEAdapterRowsError("Expected one row of the table RequestNoticeTable.")
        try:
            model = RequestNotice(
                request=row.ticket_number,
                company=CompanyId(value=row.company_id),
                reporter=row.reporter,
                channel=NoticeChannel(row.channel),
                kind=NoticeKind(row.kind),
                status=RequestState(row.status),
                release=row.release,
                reason=row.reason,
                text=row.text,
                ai_disclosed=row.ai_disclosed,
                factory_link=row.factory_link,
                created_at=row.created_at,
            )
        except (ValidationError, ValueError) as error:
            self.logger.error("Cannot build one notice sent about a request: %s.", type(error).__name__)
            raise SEAdapterRowsError("Cannot build one notice sent about a request from its row.") from error
        self.logger.debug("Built one notice sent about a request.")
        return model
