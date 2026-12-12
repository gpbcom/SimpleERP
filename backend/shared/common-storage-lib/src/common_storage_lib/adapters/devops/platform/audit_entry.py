from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import List, Optional, Type
from uuid import UUID

# First-party imports
from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.base.table import TableAdapter
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.devops.platform.audit_entry import AuditEntryTable
from erp_models.ids.record_id import RecordId
from erp_models.records.platform.audit.entry import AuditEntry
from erp_models.records.platform.audit.enums import ActorRole, AuditDecision, AuditKind


class AuditEntryAdapter(TableAdapter[AuditEntry, AuditEntryTable]):
    """The adapter of the audit entry."""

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
    def table(self) -> Type[AuditEntryTable]:
        """Give the table class of the audit entry row.

        Returns:
            Type[AuditEntryTable]: The table class.
        """
        return AuditEntryTable

    def to_rows(self, model: AuditEntry) -> List[TableBase]:
        """Give the row of one audit entry.

        Args:
            model (AuditEntry): The model.

        Returns:
            List[TableBase]: The row, alone.
        """
        self.logger.info("Start giving the row of a audit entry.")
        row = AuditEntryTable(
            entry_id=UUID(hex=model.entry_id.value),
            at=model.at,
            kind=model.kind.value,
            decision=model.decision.value,
            repository=model.repository,
            request_number=model.request,
            run_id=model.run_id.value if model.run_id is not None else None,
            subject=model.subject,
            actor=model.actor.value if model.actor is not None else None,
        )
        rows: List[TableBase] = [row]
        return rows

    def to_model(self, rows: List[TableBase]) -> AuditEntry:
        """Build a audit entry back from its row.

        Args:
            rows (List[TableBase]): The row, alone.

        Returns:
            AuditEntry: The model.

        Raises:
            SEAdapterRowsError: If there is not exactly one row, or it belongs to another table.
        """
        self.logger.info("Start building a audit entry from %d rows.", len(rows))
        if len(rows) != 1 or not isinstance(rows[0], AuditEntryTable):
            self.logger.error("Expected one audit entry row, got %d rows.", len(rows))
            raise SEAdapterRowsError("Expected one audit entry row.")
        row = rows[0]
        return AuditEntry(
            entry_id=RecordId(value=row.entry_id.hex),
            at=row.at,
            kind=AuditKind(row.kind),
            decision=AuditDecision(row.decision),
            repository=row.repository,
            request=row.request_number,
            run_id=RecordId(value=row.run_id) if row.run_id is not None else None,
            subject=row.subject,
            actor=ActorRole(row.actor) if row.actor is not None else None,
        )
