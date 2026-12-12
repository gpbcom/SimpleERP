from __future__ import annotations

# Standard library imports
from datetime import datetime
from typing import Optional
from uuid import UUID

# Third-party imports
from sqlalchemy import CheckConstraint, DateTime, Index, Integer, Text, Uuid, text
from sqlalchemy.orm import Mapped, mapped_column

# First-party imports
from common_storage_lib.tables.base.table import TableBase


class AuditEntryTable(TableBase):
    """One line of the audit trail.

    Attributes:
        entry_id (UUID): The entry.
        at (datetime): When it happened.
        kind (str): The kind of entry.
        decision (str): Whether it was allowed.
        repository (Optional[str]): The repository, as owner/name.
        request_number (Optional[int]): The request.
        run_id (Optional[str]): The run.
        subject (Optional[str]): The subject.
        actor (Optional[str]): Who acted.
        __tablename__ (str): The name of the table, without its schema.
        __table_args__ (tuple): The constraints, the indexes and the schema of the table.
    """

    __tablename__ = "audit_entry"
    __table_args__ = (
        CheckConstraint(
            "kind IN ('run-recorded', 'read', 'write', 'right-changed', 'right-refused')", name="audit_entry_kind_check"
        ),
        CheckConstraint("decision IN ('allowed', 'refused')", name="audit_entry_decision_check"),
        CheckConstraint(
            "char_length(repository) BETWEEN 1 AND 256 AND repository ~ '^[^/[:space:]]+/[^/[:space:]]+$'",
            name="audit_entry_repository_check",
        ),
        CheckConstraint("request_number >= 1", name="audit_entry_request_number_check"),
        CheckConstraint(
            "char_length(run_id) BETWEEN 1 AND 128 AND run_id !~ '[[:space:]]'", name="audit_entry_run_id_check"
        ),
        CheckConstraint("char_length(subject) BETWEEN 1 AND 512", name="audit_entry_subject_check"),
        CheckConstraint("actor IN ('maintainer', 'hosting-engineer')", name="audit_entry_actor_check"),
        Index("audit_entry_at_idx", "at", "entry_id"),
        Index("audit_entry_kind_idx", "kind", "at", "entry_id"),
        Index(
            "audit_entry_request_idx",
            "request_number",
            "at",
            "entry_id",
            postgresql_where=text("request_number IS NOT NULL"),
        ),
        Index("audit_entry_run_idx", "run_id", "at", "entry_id", postgresql_where=text("run_id IS NOT NULL")),
        {"schema": "devops"},
    )

    entry_id: Mapped[UUID] = mapped_column(Uuid, primary_key=True, nullable=False, server_default=text("uuidv7()"))
    at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    kind: Mapped[str] = mapped_column(Text, nullable=False)
    decision: Mapped[str] = mapped_column(Text, nullable=False, server_default=text("'allowed'"))
    repository: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    request_number: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    run_id: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    subject: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    actor: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
