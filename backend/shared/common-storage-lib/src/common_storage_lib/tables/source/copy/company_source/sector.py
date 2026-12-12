from __future__ import annotations

# Third-party imports
from sqlalchemy import CheckConstraint, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column

# First-party imports
from common_storage_lib.tables.base.table import TableBase


class CompanySourceSectorTable(TableBase):
    """One sector of a hosted company.

    Attributes:
        company_id (str): The company, whose rows are deleted with it.
        sector (str): The sector, at least one character.
    """

    __tablename__ = "company_source_sector"
    __table_args__ = (
        CheckConstraint("char_length(sector) >= 1", name="company_source_sector_sector_check"),
        {"schema": "source"},
    )

    company_id: Mapped[str] = mapped_column(
        Text, ForeignKey("source.company_source.company_id", ondelete="CASCADE"), primary_key=True
    )
    sector: Mapped[str] = mapped_column(Text, primary_key=True)
