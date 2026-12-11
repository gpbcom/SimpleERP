from __future__ import annotations

# Standard library imports
from datetime import datetime
from typing import Dict, Optional

# Third-party imports
from pydantic import JsonValue
from sqlalchemy import CheckConstraint, Computed, DateTime, Text, text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

# First-party imports
from erp_devops.storage.tables.base import TableBase


class CompanySourceTable(TableBase):
    """The data of one hosted company, as the hosting side loads it, in the schema ``source``.

    Attributes:
        company_id (str): The company.
        document (Dict[str, JsonValue]): The data of the company, an object.
        country (Optional[str]): The country, computed from the document and stored.
        sectors (Optional[JsonValue]): The sectors, computed from the document and stored.
        loaded_at (datetime): When the loader wrote the row.
    """

    __tablename__ = "company_source"
    __table_args__ = (
        CheckConstraint(
            "char_length(company_id) BETWEEN 1 AND 128",
            name="company_source_company_id_check",
        ),
        CheckConstraint(
            "jsonb_typeof(document) = 'object'",
            name="company_source_document_check",
        ),
        {"schema": "source"},
    )

    company_id: Mapped[str] = mapped_column(Text, primary_key=True)
    document: Mapped[Dict[str, JsonValue]] = mapped_column(JSONB, nullable=False)
    country: Mapped[Optional[str]] = mapped_column(Text, Computed("document ->> 'country'", persisted=True))
    sectors: Mapped[Optional[JsonValue]] = mapped_column(JSONB, Computed("document -> 'sectors'", persisted=True))
    loaded_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=text("now()"))
