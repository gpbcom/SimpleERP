from __future__ import annotations

# Standard library imports
from datetime import datetime
from typing import List, Optional

# Third-party imports
from sqlalchemy import (
    Boolean,
    CheckConstraint,
    DateTime,
    ForeignKeyConstraint,
    Index,
    Integer,
    PrimaryKeyConstraint,
    Text,
)
from sqlalchemy import text as sql_text
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.orm import Mapped, mapped_column

# First-party imports
from common_storage_lib.tables.base.table import TableBase


class RequestTable(TableBase):
    """One submission of a customer and how far it is filed.

    Attributes:
        __tablename__ (str): The table ``request`` of the schema ``devops``.
        __table_args__ (tuple): The keys, the checks and the indexes of the table, and its schema.
        submission_id (str): The identifier the sender gave.
        company_id (str): The company.
        reporter (str): The reporter, personal data.
        kind (str): Whether it is a bug or a feature.
        text (str): The text of the submission, which may hold personal data.
        examples (List[str]): The examples that come with the text.
        security (bool): Whether it is a security matter.
        company_sectors (List[str]): The sectors of the company, like ``SC01``.
        route (str): Where the submission goes.
        feature_number (int): The number of the USER feature.
        ticket_number (int): The number of the USER ticket.
        advisory_id (str): The private advisory.
        filed (bool): Whether the submission is filed.
        linked_to_feature (bool): Whether the ticket is a sub-issue of the feature.
        created_at (datetime): When the submission was made.
        changed_at (datetime): When the submission last changed.
    """

    __tablename__ = "request"
    __table_args__ = (
        PrimaryKeyConstraint("submission_id", name="request_pkey"),
        ForeignKeyConstraint(
            ["ticket_number"], ["devops.user_ticket.number"], name="request_ticket_number_fkey", ondelete="CASCADE"
        ),
        CheckConstraint("submission_id ~ '^[A-Za-z0-9-]{1,64}$'", name="request_submission_id_check"),
        CheckConstraint("char_length(company_id) BETWEEN 1 AND 128", name="request_company_id_check"),
        CheckConstraint("char_length(reporter) >= 1", name="request_reporter_check"),
        CheckConstraint("kind IN ('bug', 'feature')", name="request_kind_check"),
        CheckConstraint("char_length(text) >= 1", name="request_text_check"),
        CheckConstraint(
            "array_position(company_sectors, NULL) IS NULL "
            "AND array_to_string(company_sectors, ',') ~ '^(SC[0-9]{2}(,SC[0-9]{2})*)?$'",
            name="request_company_sectors_check",
        ),
        CheckConstraint("route IN ('public-issue', 'private-advisory', 'person')", name="request_route_check"),
        CheckConstraint("feature_number >= 1", name="request_feature_number_check"),
        CheckConstraint("char_length(advisory_id) >= 1", name="request_advisory_id_check"),
        Index("ix_request_ticket_number_company_id", "ticket_number", "company_id"),
        Index("ix_request_company_id_changed_at_submission_id", "company_id", "changed_at", "submission_id"),
        Index("ix_request_changed_at_submission_id", "changed_at", "submission_id"),
        Index("ix_request_submission_id_not_filed", "submission_id", postgresql_where=sql_text("not filed")),
        Index("ix_request_feature_number", "feature_number", postgresql_where=sql_text("feature_number is not null")),
        {"schema": "devops"},
    )

    submission_id: Mapped[str] = mapped_column(Text, primary_key=True)
    company_id: Mapped[str] = mapped_column(Text)
    reporter: Mapped[str] = mapped_column(Text)
    kind: Mapped[str] = mapped_column(Text)
    text: Mapped[str] = mapped_column(Text)
    examples: Mapped[List[str]] = mapped_column(ARRAY(Text), server_default=sql_text("'{}'"))
    security: Mapped[bool] = mapped_column(Boolean, server_default=sql_text("false"))
    company_sectors: Mapped[List[str]] = mapped_column(ARRAY(Text), server_default=sql_text("'{}'"))
    route: Mapped[str] = mapped_column(Text)
    feature_number: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    ticket_number: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    advisory_id: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    filed: Mapped[bool] = mapped_column(Boolean, server_default=sql_text("false"))
    linked_to_feature: Mapped[bool] = mapped_column(Boolean, server_default=sql_text("false"))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=sql_text("now()"))
    changed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=sql_text("now()"))
