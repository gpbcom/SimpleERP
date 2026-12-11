from __future__ import annotations

# Standard library imports
from typing import Dict

# Third-party imports
from pydantic import JsonValue
from sqlalchemy import CheckConstraint, ForeignKey, Integer, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

# First-party imports
from erp_devops.storage.tables.base import TableBase


class MaskedCopyEventTable(TableBase):
    """One masked event.

    Attributes:
        run_id (str): The run of the copy, deleted with it.
        position (int): The place of the event.
        content (Dict[str, JsonValue]): The masked event, an object.
    """

    __tablename__ = "masked_copy_event"
    __table_args__ = (
        CheckConstraint(
            "position >= 0",
            name="masked_copy_event_position_check",
        ),
        CheckConstraint(
            "jsonb_typeof(content) = 'object'",
            name="masked_copy_event_content_check",
        ),
        {"schema": "devops"},
    )

    run_id: Mapped[str] = mapped_column(
        Text, ForeignKey("devops.masked_copy.run_id", ondelete="CASCADE"), primary_key=True
    )
    position: Mapped[int] = mapped_column(Integer, primary_key=True)
    content: Mapped[Dict[str, JsonValue]] = mapped_column(JSONB, nullable=False)
