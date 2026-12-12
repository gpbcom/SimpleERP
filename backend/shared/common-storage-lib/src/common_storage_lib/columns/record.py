from __future__ import annotations

# Standard library imports
from datetime import datetime
from uuid import UUID

# Third-party imports
from sqlalchemy import DateTime, Integer, Text, Uuid, text
from sqlalchemy.orm import Mapped, mapped_column


class RecordColumns:
    """The columns every record, document and setting of a company database has, before its own.

    Attributes:
        id (UUID): The key, a version 7 UUID given by the database.
        company_id (str): The company, as ``CompanyId`` writes it.
        created_at (datetime): When the row was created.
        created_by (UUID): Who created the row.
        changed_at (datetime): When the row last changed.
        changed_by (UUID): Who last changed the row.
        version (int): Goes up at each change, so that a change made on an old version is refused.
    """

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True, server_default=text("uuidv7()"))
    company_id: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    created_by: Mapped[UUID] = mapped_column(Uuid, nullable=False)
    changed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    changed_by: Mapped[UUID] = mapped_column(Uuid, nullable=False)
    version: Mapped[int] = mapped_column(Integer, nullable=False)
