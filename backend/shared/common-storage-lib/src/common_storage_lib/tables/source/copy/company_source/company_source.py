from __future__ import annotations

# Standard library imports
from datetime import datetime
from typing import Optional

# Third-party imports
from sqlalchemy import CheckConstraint, DateTime, Text, text
from sqlalchemy.orm import Mapped, mapped_column

# First-party imports
from common_storage_lib.tables.base.table import TableBase


class CompanySourceTable(TableBase):
    """The identity of the data of one hosted company, as the hosting side loads it, in the schema ``source``.

    Attributes:
        company_id (str): The company.
        country (Optional[str]): The country, which the adapter derives from the document, when it is text.
        loaded_at (datetime): When the loader wrote the row.

    Notes:
        - The document is the rows of ``CompanySourceValueTable``, and the sectors those of the sector table.
    """

    __tablename__ = "company_source"
    __table_args__ = (
        CheckConstraint(
            "char_length(company_id) BETWEEN 1 AND 128",
            name="company_source_company_id_check",
        ),
        {"schema": "source"},
    )

    company_id: Mapped[str] = mapped_column(Text, primary_key=True)
    country: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    loaded_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=text("now()"))
