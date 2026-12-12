from __future__ import annotations

# Standard library imports
from datetime import datetime
from typing import List

# Third-party imports
from sqlalchemy import CheckConstraint, DateTime, Index, Text, text
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.orm import Mapped, mapped_column

# First-party imports
from common_storage_lib.tables.base.table import TableBase


class MaskedCopyTable(TableBase):
    """The masked copy of a company made for one run.

    Attributes:
        run_id (str): The run the copy was made for.
        company_id (str): The company that was copied.
        country (str): The country of the company, two capital letters.
        state (str): One of failed, held-for-person, ready, refreshing.
        record_types (List[str]): The types of the records, kept even without a record.
        refreshed_at (datetime): When the copy was last refreshed.
    """

    __tablename__ = "masked_copy"
    __table_args__ = (
        CheckConstraint(
            "char_length(run_id) BETWEEN 1 AND 128",
            name="masked_copy_run_id_check",
        ),
        CheckConstraint(
            "char_length(company_id) BETWEEN 1 AND 128",
            name="masked_copy_company_id_check",
        ),
        CheckConstraint(
            "country ~ '^[A-Z]{2}$'",
            name="masked_copy_country_check",
        ),
        CheckConstraint(
            "state IN ('failed', 'held-for-person', 'ready', 'refreshing')",
            name="masked_copy_state_check",
        ),
        CheckConstraint(
            "array_position(record_types, NULL) IS NULL AND array_position(record_types, '') IS NULL",
            name="masked_copy_record_types_check",
        ),
        Index("masked_copy_company_id_idx", "company_id"),
        {"schema": "devops"},
    )

    run_id: Mapped[str] = mapped_column(Text, primary_key=True)
    company_id: Mapped[str] = mapped_column(Text, nullable=False)
    country: Mapped[str] = mapped_column(Text, nullable=False)
    state: Mapped[str] = mapped_column(Text, nullable=False)
    record_types: Mapped[List[str]] = mapped_column(ARRAY(Text), nullable=False, server_default=text("'{}'"))
    refreshed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
