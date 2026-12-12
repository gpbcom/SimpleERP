from __future__ import annotations

# Standard library imports
from datetime import datetime
from uuid import UUID

# Third-party imports
from sqlalchemy import DateTime, Text, Uuid, text
from sqlalchemy.orm import Mapped, mapped_column


class EntryColumns:
    """The columns of an entry: its key, its company, and when and by whom it was added.

    Attributes:
        id (UUID): The key, a version 7 UUID given by the database.
        company_id (str): The company, as ``CompanyId`` writes it.
        created_at (datetime): When the entry was added.
        created_by (UUID): Who added the entry.
    """

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True, server_default=text("uuidv7()"))
    company_id: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    created_by: Mapped[UUID] = mapped_column(Uuid, nullable=False)
