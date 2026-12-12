from __future__ import annotations

# Standard library imports
from datetime import datetime
from decimal import Decimal
from typing import Optional

# Third-party imports
from sqlalchemy import BigInteger, Boolean, CheckConstraint, DateTime, Index, Integer, Numeric, Text, text
from sqlalchemy.orm import Mapped, mapped_column

# First-party imports
from common_storage_lib.tables.base.table import TableBase


class AgentRunTable(TableBase):
    """One run of the agents, with what it cost.

    Attributes:
        run_id (str): The run.
        repository (str): The repository, as owner/name.
        request_number (int): The request.
        workflow (str): The workflow that ran.
        customer_ref (Optional[str]): The customer reference.
        started_at (datetime): When the run started.
        ended_at (datetime): When the run ended.
        turns (int): The number of turns.
        input_tokens (int): The input tokens.
        output_tokens (int): The output tokens.
        cost_usd (Decimal): The cost in US dollars, every decimal kept.
        requested_at (Optional[datetime]): When the work was requested.
        user_ticket_at (Optional[datetime]): When the user ticket was made.
        released_at (Optional[datetime]): When the work was released.
        approved_first_time (Optional[bool]): Whether the work was approved at the first review.
        first_candidate_passed (Optional[bool]): Whether the first candidate passed.
        revision (Optional[bool]): Whether the run was a revision.
        candidates_rejected (int): The candidates rejected.
        spec_checks_run (int): The specification checks run.
        spec_checks_passed (int): The specification checks passed.
        work_kind (Optional[str]): The kind of work.
        recorded_at (datetime): When the run was recorded.
        __tablename__ (str): The name of the table, without its schema.
        __table_args__ (tuple): The constraints, the indexes and the schema of the table.
    """

    __tablename__ = "agent_run"
    __table_args__ = (
        CheckConstraint("run_id ~ '^[A-Za-z0-9._:-]{1,128}$'", name="agent_run_run_id_check"),
        CheckConstraint(
            "char_length(repository) BETWEEN 1 AND 256 AND repository ~ '^[^/[:space:]]+/[^/[:space:]]+$'",
            name="agent_run_repository_check",
        ),
        CheckConstraint("request_number >= 1", name="agent_run_request_number_check"),
        CheckConstraint(
            "char_length(workflow) BETWEEN 1 AND 128 AND workflow !~ '[[:space:]]'", name="agent_run_workflow_check"
        ),
        CheckConstraint(
            "char_length(customer_ref) BETWEEN 1 AND 128 AND customer_ref !~ '[[:space:]]'",
            name="agent_run_customer_ref_check",
        ),
        CheckConstraint("ended_at >= started_at", name="agent_run_ended_at_check"),
        CheckConstraint("turns >= 0", name="agent_run_turns_check"),
        CheckConstraint("input_tokens >= 0", name="agent_run_input_tokens_check"),
        CheckConstraint("output_tokens >= 0", name="agent_run_output_tokens_check"),
        CheckConstraint("cost_usd >= 0", name="agent_run_cost_usd_check"),
        CheckConstraint("candidates_rejected >= 0", name="agent_run_candidates_rejected_check"),
        CheckConstraint("spec_checks_run >= 0", name="agent_run_spec_checks_run_check"),
        CheckConstraint("spec_checks_passed BETWEEN 0 AND spec_checks_run", name="agent_run_spec_checks_passed_check"),
        CheckConstraint("work_kind IN ('bug', 'feature')", name="agent_run_work_kind_check"),
        Index("agent_run_request_idx", "request_number", "recorded_at", "run_id"),
        Index("agent_run_started_at_idx", "started_at"),
        {"schema": "devops"},
    )

    run_id: Mapped[str] = mapped_column(Text, primary_key=True, nullable=False)
    repository: Mapped[str] = mapped_column(Text, nullable=False)
    request_number: Mapped[int] = mapped_column(Integer, nullable=False)
    workflow: Mapped[str] = mapped_column(Text, nullable=False)
    customer_ref: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    started_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    ended_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    turns: Mapped[int] = mapped_column(Integer, nullable=False)
    input_tokens: Mapped[int] = mapped_column(BigInteger, nullable=False)
    output_tokens: Mapped[int] = mapped_column(BigInteger, nullable=False)
    cost_usd: Mapped[Decimal] = mapped_column(Numeric, nullable=False)
    requested_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    user_ticket_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    released_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    approved_first_time: Mapped[Optional[bool]] = mapped_column(Boolean, nullable=True)
    first_candidate_passed: Mapped[Optional[bool]] = mapped_column(Boolean, nullable=True)
    revision: Mapped[Optional[bool]] = mapped_column(Boolean, nullable=True)
    candidates_rejected: Mapped[int] = mapped_column(Integer, nullable=False, server_default=text("0"))
    spec_checks_run: Mapped[int] = mapped_column(Integer, nullable=False, server_default=text("0"))
    spec_checks_passed: Mapped[int] = mapped_column(Integer, nullable=False, server_default=text("0"))
    work_kind: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    recorded_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=text("now()"))
