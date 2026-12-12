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
from common_storage_lib.tables.devops.request.notice.webhook import RequestWebhookTable
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.enums import RequestState
from erp_models.records.request.webhook.enums import WebhookEvent
from erp_models.records.request.webhook.webhook import RequestWebhook


class RequestWebhookAdapter(TableAdapter[RequestWebhook, RequestWebhookTable]):
    """The adapter of the webhook call about a request."""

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
    def table(self) -> Type[RequestWebhookTable]:
        """Give the table class of the rows.

        Returns:
            Type[RequestWebhookTable]: The table class.
        """
        return RequestWebhookTable

    def to_rows(self, model: RequestWebhook) -> List[TableBase]:
        """Give the row of the model, and no other row.

        Args:
            model (RequestWebhook): The model.

        Returns:
            List[TableBase]: The one row.
        """
        self.logger.info("Start giving the rows of one webhook call about a request.")
        row = RequestWebhookTable(
            ticket_number=model.request,
            company_id=model.company.value,
            event=model.event.value,
            status=model.status.value,
            release=model.release,
            reason=model.reason,
            occurred_at=model.occurred_at,
        )
        rows: List[TableBase] = [row]
        return rows

    def to_model(self, rows: List[TableBase]) -> RequestWebhook:
        """Build the model back from its row.

        Args:
            rows (List[TableBase]): The one row of the table.

        Returns:
            RequestWebhook: The model.

        Raises:
            SEAdapterRowsError: If the rows are not exactly one row of the table, or do not build a valid model.
        """
        self.logger.info("Start building one webhook call about a request from %d rows.", len(rows))
        row = rows[0] if len(rows) == 1 else None
        if not isinstance(row, RequestWebhookTable):
            self.logger.error("Expected one row of the table RequestWebhookTable, got %d rows.", len(rows))
            raise SEAdapterRowsError("Expected one row of the table RequestWebhookTable.")
        try:
            model = RequestWebhook(
                event=WebhookEvent(row.event),
                request=row.ticket_number,
                company=CompanyId(value=row.company_id),
                status=RequestState(row.status),
                release=row.release,
                reason=row.reason,
                occurred_at=row.occurred_at,
            )
        except (ValidationError, ValueError) as error:
            self.logger.error("Cannot build one webhook call about a request: %s.", type(error).__name__)
            raise SEAdapterRowsError("Cannot build one webhook call about a request from its row.") from error
        self.logger.debug("Built one webhook call about a request.")
        return model
