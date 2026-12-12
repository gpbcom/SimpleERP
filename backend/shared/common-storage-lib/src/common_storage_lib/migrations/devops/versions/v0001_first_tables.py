"""Create the two schemas, the 35 tables of the DevOps database and the rights of the service and loader users."""

from __future__ import annotations

import logging

import sqlalchemy as sa
from alembic import context, op
from sqlalchemy.dialects import postgresql

revision = "v0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    """Create the schemas, the tables, their indexes and the rights of the two users."""
    logger = logging.getLogger(__name__)
    logger.info("Start creating the schemas devops and source, their tables and the rights of the two users.")
    quote = op.get_bind().dialect.identifier_preparer.quote
    service = quote(context.config.attributes["service_user"])
    loader = quote(context.config.attributes["loader_user"])
    value_kind_check = "kind IN ('boolean', 'date', 'empty-list', 'empty-object', 'null', 'number', 'text')"
    value_value_check = (
        "(kind = 'text' AND text_value IS NOT NULL AND number_value IS NULL"
        " AND boolean_value IS NULL AND date_value IS NULL)"
        " OR (kind = 'number' AND number_value IS NOT NULL AND text_value IS NULL"
        " AND boolean_value IS NULL AND date_value IS NULL)"
        " OR (kind = 'boolean' AND boolean_value IS NOT NULL AND text_value IS NULL"
        " AND number_value IS NULL AND date_value IS NULL)"
        " OR (kind = 'date' AND date_value IS NOT NULL AND text_value IS NULL"
        " AND number_value IS NULL AND boolean_value IS NULL)"
        " OR (kind IN ('null', 'empty-list', 'empty-object')"
        " AND text_value IS NULL AND number_value IS NULL AND boolean_value IS NULL AND date_value IS NULL)"
    )
    op.execute("CREATE SCHEMA IF NOT EXISTS devops")
    op.execute("CREATE SCHEMA IF NOT EXISTS source")
    op.create_table(
        "agent_right",
        sa.Column("repository", sa.Text(), nullable=False),
        sa.Column("permission", sa.Text(), nullable=False),
        sa.Column("granted", sa.Boolean(), nullable=False),
        sa.Column("changed_by", sa.Text(), nullable=False),
        sa.Column("changed_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("repository", "permission"),
        sa.CheckConstraint(
            "char_length(repository) BETWEEN 1 AND 256 AND repository ~ '^[^/[:space:]]+/[^/[:space:]]+$'",
            name="agent_right_repository_check",
        ),
        sa.CheckConstraint(
            "permission IN ('contents', 'deploy', 'issues', 'masked-copy-read', 'merge', 'pull_requests', "
            "'remove-approval-label', 'set-ready')",
            name="agent_right_permission_check",
        ),
        sa.CheckConstraint("changed_by IN ('maintainer', 'hosting-engineer')", name="agent_right_changed_by_check"),
        schema="devops",
    )
    op.create_table(
        "agent_run",
        sa.Column("run_id", sa.Text(), nullable=False),
        sa.Column("repository", sa.Text(), nullable=False),
        sa.Column("request_number", sa.Integer(), nullable=False),
        sa.Column("workflow", sa.Text(), nullable=False),
        sa.Column("customer_ref", sa.Text(), nullable=True),
        sa.Column("started_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("ended_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("turns", sa.Integer(), nullable=False),
        sa.Column("input_tokens", sa.BigInteger(), nullable=False),
        sa.Column("output_tokens", sa.BigInteger(), nullable=False),
        sa.Column("cost_usd", sa.Numeric(), nullable=False),
        sa.Column("requested_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("user_ticket_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("released_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("approved_first_time", sa.Boolean(), nullable=True),
        sa.Column("first_candidate_passed", sa.Boolean(), nullable=True),
        sa.Column("revision", sa.Boolean(), nullable=True),
        sa.Column("candidates_rejected", sa.Integer(), nullable=False, server_default=sa.text("0")),
        sa.Column("spec_checks_run", sa.Integer(), nullable=False, server_default=sa.text("0")),
        sa.Column("spec_checks_passed", sa.Integer(), nullable=False, server_default=sa.text("0")),
        sa.Column("work_kind", sa.Text(), nullable=True),
        sa.Column("recorded_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.text("now()")),
        sa.PrimaryKeyConstraint("run_id"),
        sa.CheckConstraint("input_tokens >= 0", name="agent_run_input_tokens_check"),
        sa.CheckConstraint(
            "char_length(workflow) BETWEEN 1 AND 128 AND workflow !~ '[[:space:]]'", name="agent_run_workflow_check"
        ),
        sa.CheckConstraint("candidates_rejected >= 0", name="agent_run_candidates_rejected_check"),
        sa.CheckConstraint("ended_at >= started_at", name="agent_run_ended_at_check"),
        sa.CheckConstraint(
            "char_length(repository) BETWEEN 1 AND 256 AND repository ~ '^[^/[:space:]]+/[^/[:space:]]+$'",
            name="agent_run_repository_check",
        ),
        sa.CheckConstraint("work_kind IN ('bug', 'feature')", name="agent_run_work_kind_check"),
        sa.CheckConstraint("cost_usd >= 0", name="agent_run_cost_usd_check"),
        sa.CheckConstraint("output_tokens >= 0", name="agent_run_output_tokens_check"),
        sa.CheckConstraint(
            "char_length(customer_ref) BETWEEN 1 AND 128 AND customer_ref !~ '[[:space:]]'",
            name="agent_run_customer_ref_check",
        ),
        sa.CheckConstraint("turns >= 0", name="agent_run_turns_check"),
        sa.CheckConstraint(
            "spec_checks_passed BETWEEN 0 AND spec_checks_run", name="agent_run_spec_checks_passed_check"
        ),
        sa.CheckConstraint("spec_checks_run >= 0", name="agent_run_spec_checks_run_check"),
        sa.CheckConstraint("run_id ~ '^[A-Za-z0-9._:-]{1,128}$'", name="agent_run_run_id_check"),
        sa.CheckConstraint("request_number >= 1", name="agent_run_request_number_check"),
        schema="devops",
    )
    op.create_index("agent_run_request_idx", "agent_run", ["request_number", "recorded_at", "run_id"], schema="devops")
    op.create_index("agent_run_started_at_idx", "agent_run", ["started_at"], schema="devops")
    op.create_table(
        "agent_run_request",
        sa.Column("request_number", sa.Integer(), nullable=False),
        sa.Column("last_started_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("request_number"),
        sa.CheckConstraint("request_number >= 1", name="agent_run_request_request_number_check"),
        schema="devops",
    )
    op.create_index(
        "agent_run_request_last_idx", "agent_run_request", ["last_started_at", "request_number"], schema="devops"
    )
    op.create_table(
        "audit_entry",
        sa.Column("entry_id", sa.Uuid(), nullable=False, server_default=sa.text("uuidv7()")),
        sa.Column("at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("kind", sa.Text(), nullable=False),
        sa.Column("decision", sa.Text(), nullable=False, server_default=sa.text("'allowed'")),
        sa.Column("repository", sa.Text(), nullable=True),
        sa.Column("request_number", sa.Integer(), nullable=True),
        sa.Column("run_id", sa.Text(), nullable=True),
        sa.Column("subject", sa.Text(), nullable=True),
        sa.Column("actor", sa.Text(), nullable=True),
        sa.PrimaryKeyConstraint("entry_id"),
        sa.CheckConstraint("decision IN ('allowed', 'refused')", name="audit_entry_decision_check"),
        sa.CheckConstraint(
            "char_length(run_id) BETWEEN 1 AND 128 AND run_id !~ '[[:space:]]'", name="audit_entry_run_id_check"
        ),
        sa.CheckConstraint(
            "char_length(repository) BETWEEN 1 AND 256 AND repository ~ '^[^/[:space:]]+/[^/[:space:]]+$'",
            name="audit_entry_repository_check",
        ),
        sa.CheckConstraint("char_length(subject) BETWEEN 1 AND 512", name="audit_entry_subject_check"),
        sa.CheckConstraint("request_number >= 1", name="audit_entry_request_number_check"),
        sa.CheckConstraint(
            "kind IN ('run-recorded', 'read', 'write', 'right-changed', 'right-refused')", name="audit_entry_kind_check"
        ),
        sa.CheckConstraint("actor IN ('maintainer', 'hosting-engineer')", name="audit_entry_actor_check"),
        schema="devops",
    )
    op.create_index("audit_entry_at_idx", "audit_entry", ["at", "entry_id"], schema="devops")
    op.create_index("audit_entry_kind_idx", "audit_entry", ["kind", "at", "entry_id"], schema="devops")
    op.create_index(
        "audit_entry_request_idx",
        "audit_entry",
        ["request_number", "at", "entry_id"],
        postgresql_where=sa.text("request_number IS NOT NULL"),
        schema="devops",
    )
    op.create_index(
        "audit_entry_run_idx",
        "audit_entry",
        ["run_id", "at", "entry_id"],
        postgresql_where=sa.text("run_id IS NOT NULL"),
        schema="devops",
    )
    op.create_table(
        "copy_read",
        sa.Column("id", sa.Uuid(), nullable=False, server_default=sa.text("uuidv7()")),
        sa.Column("run_id", sa.Text(), nullable=False),
        sa.Column("company_id", sa.Text(), nullable=False),
        sa.Column("tool", sa.Text(), nullable=False),
        sa.Column("outcome", sa.Text(), nullable=False),
        sa.Column("read_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("reason", sa.Text(), nullable=True),
        sa.PrimaryKeyConstraint("id"),
        sa.CheckConstraint("char_length(tool) >= 1", name="copy_read_tool_check"),
        sa.CheckConstraint("char_length(run_id) BETWEEN 1 AND 512", name="copy_read_run_id_check"),
        sa.CheckConstraint("outcome IN ('refused', 'served')", name="copy_read_outcome_check"),
        sa.CheckConstraint("char_length(company_id) BETWEEN 1 AND 128", name="copy_read_company_id_check"),
        sa.CheckConstraint("char_length(reason) >= 1", name="copy_read_reason_check"),
        schema="devops",
    )
    op.create_index("copy_read_company_id_idx", "copy_read", ["company_id", "read_at", "id"], schema="devops")
    op.create_index("copy_read_run_id_idx", "copy_read", ["run_id", "read_at", "id"], schema="devops")
    op.create_table(
        "masked_copy",
        sa.Column("run_id", sa.Text(), nullable=False),
        sa.Column("company_id", sa.Text(), nullable=False),
        sa.Column("country", sa.Text(), nullable=False),
        sa.Column("state", sa.Text(), nullable=False),
        sa.Column("record_types", postgresql.ARRAY(sa.Text()), nullable=False, server_default=sa.text("'{}'")),
        sa.Column("refreshed_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("run_id"),
        sa.CheckConstraint("char_length(run_id) BETWEEN 1 AND 128", name="masked_copy_run_id_check"),
        sa.CheckConstraint(
            "state IN ('failed', 'held-for-person', 'ready', 'refreshing')", name="masked_copy_state_check"
        ),
        sa.CheckConstraint("char_length(company_id) BETWEEN 1 AND 128", name="masked_copy_company_id_check"),
        sa.CheckConstraint(
            "array_position(record_types, NULL) IS NULL AND array_position(record_types, '') IS NULL",
            name="masked_copy_record_types_check",
        ),
        sa.CheckConstraint("country ~ '^[A-Z]{2}$'", name="masked_copy_country_check"),
        schema="devops",
    )
    op.create_index("masked_copy_company_id_idx", "masked_copy", ["company_id"], schema="devops")
    op.create_table(
        "request_budget",
        sa.Column("request_number", sa.Integer(), nullable=False),
        sa.Column("amount_eur", sa.Numeric(12, 2), nullable=False),
        sa.Column("set_by", sa.Text(), nullable=False),
        sa.Column("set_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("request_number"),
        sa.CheckConstraint(
            "char_length(set_by) BETWEEN 1 AND 128 AND set_by !~ '[[:space:]]'", name="request_budget_set_by_check"
        ),
        sa.CheckConstraint("request_number >= 1", name="request_budget_request_number_check"),
        sa.CheckConstraint("amount_eur >= 0.01", name="request_budget_amount_eur_check"),
        schema="devops",
    )
    op.create_table(
        "user_ticket",
        sa.Column("number", sa.Integer(), nullable=False),
        sa.Column("github_id", sa.BigInteger(), nullable=False),
        sa.Column("title", sa.Text(), nullable=True),
        sa.Column("status", sa.Text(), nullable=False, server_default=sa.text("'received'")),
        sa.Column("release", sa.Text(), nullable=True),
        sa.Column("reason", sa.Text(), nullable=True),
        sa.Column("status_changed_at", sa.DateTime(timezone=True), nullable=True),
        sa.PrimaryKeyConstraint("number", name="user_ticket_pkey"),
        sa.CheckConstraint("char_length(reason) BETWEEN 1 AND 500", name="user_ticket_reason_check"),
        sa.CheckConstraint(
            "status IN ('received', 'studied', 'planned', 'shipped', 'declined')", name="user_ticket_status_check"
        ),
        sa.CheckConstraint("number >= 1", name="user_ticket_number_check"),
        sa.CheckConstraint("release ~ '^[0-9]+[.][0-9]+[.][0-9]+$'", name="user_ticket_release_check"),
        sa.CheckConstraint("char_length(title) BETWEEN 1 AND 200", name="user_ticket_title_check"),
        sa.UniqueConstraint("github_id", name="user_ticket_github_id_key"),
        schema="devops",
    )
    op.create_index(
        "ix_user_ticket_release_planned",
        "user_ticket",
        ["release"],
        postgresql_where=sa.text("status = 'planned'"),
        schema="devops",
    )
    op.create_index(
        "ix_user_ticket_status_status_changed_at_number",
        "user_ticket",
        ["status", sa.text("status_changed_at DESC"), "number"],
        schema="devops",
    )
    op.create_table(
        "vulnerability_case",
        sa.Column("advisory", sa.Text(), nullable=False),
        sa.Column("state", sa.Text(), nullable=False),
        sa.Column("severity", sa.Text(), nullable=False),
        sa.Column("exploited", sa.Boolean(), nullable=False, server_default=sa.text("false")),
        sa.Column("reported_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("confirmed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("exploited_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("early_warning_sent_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("notification_sent_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("final_report_sent_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("fix_released_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("disclosed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("closed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("fix", sa.Text(), nullable=True),
        sa.Column("failing_test", sa.Text(), nullable=True),
        sa.Column("changed_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("changed_by", sa.Text(), nullable=False),
        sa.PrimaryKeyConstraint("advisory"),
        sa.CheckConstraint(
            "state IN ('reported', 'confirmed', 'fixed', 'disclosed', 'closed')", name="vulnerability_case_state_check"
        ),
        sa.CheckConstraint("char_length(changed_by) >= 1", name="vulnerability_case_changed_by_check"),
        sa.CheckConstraint(
            "severity IN ('critical', 'high', 'medium', 'low')", name="vulnerability_case_severity_check"
        ),
        sa.CheckConstraint("fix ~ '^[0-9]+[.][0-9]+[.][0-9]+$'", name="vulnerability_case_fix_check"),
        sa.CheckConstraint("char_length(failing_test) >= 1", name="vulnerability_case_failing_test_check"),
        schema="devops",
    )
    op.create_table(
        "company_source",
        sa.Column("company_id", sa.Text(), nullable=False),
        sa.Column("country", sa.Text(), nullable=True),
        sa.Column("loaded_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.text("now()")),
        sa.PrimaryKeyConstraint("company_id"),
        sa.CheckConstraint("char_length(company_id) BETWEEN 1 AND 128", name="company_source_company_id_check"),
        schema="source",
    )
    op.create_table(
        "company_source_value",
        sa.Column("company_id", sa.Text(), nullable=False),
        sa.Column("path", sa.Text(), nullable=False),
        sa.Column("kind", sa.Text(), nullable=False),
        sa.Column("text_value", sa.Text(), nullable=True),
        sa.Column("number_value", sa.Numeric(), nullable=True),
        sa.Column("boolean_value", sa.Boolean(), nullable=True),
        sa.Column("date_value", sa.DateTime(timezone=True), nullable=True),
        sa.PrimaryKeyConstraint("company_id", "path"),
        sa.CheckConstraint(value_kind_check, name="company_source_value_kind_check"),
        sa.CheckConstraint(value_value_check, name="company_source_value_value_check"),
        sa.ForeignKeyConstraint(["company_id"], ["source.company_source.company_id"], ondelete="CASCADE"),
        schema="source",
    )
    op.create_table(
        "company_source_sector",
        sa.Column("company_id", sa.Text(), nullable=False),
        sa.Column("sector", sa.Text(), nullable=False),
        sa.PrimaryKeyConstraint("company_id", "sector"),
        sa.CheckConstraint("char_length(sector) >= 1", name="company_source_sector_sector_check"),
        sa.ForeignKeyConstraint(["company_id"], ["source.company_source.company_id"], ondelete="CASCADE"),
        schema="source",
    )
    op.create_table(
        "agent_run_read",
        sa.Column("run_id", sa.Text(), nullable=False),
        sa.Column("position", sa.Integer(), nullable=False),
        sa.Column("target", sa.Text(), nullable=False),
        sa.Column("reference", sa.Text(), nullable=False),
        sa.Column("customer_ref", sa.Text(), nullable=True),
        sa.PrimaryKeyConstraint("run_id", "position"),
        sa.CheckConstraint("target IN ('masked-copy', 'repository', 'specs')", name="agent_run_read_target_check"),
        sa.CheckConstraint(
            "char_length(reference) BETWEEN 1 AND 512 AND reference !~ '[[:space:]]'",
            name="agent_run_read_reference_check",
        ),
        sa.CheckConstraint("position >= 0", name="agent_run_read_position_check"),
        sa.CheckConstraint(
            "char_length(customer_ref) BETWEEN 1 AND 128 AND customer_ref !~ '[[:space:]]'",
            name="agent_run_read_customer_ref_check",
        ),
        sa.ForeignKeyConstraint(["run_id"], ["devops.agent_run.run_id"]),
        schema="devops",
    )
    op.create_table(
        "agent_run_write",
        sa.Column("run_id", sa.Text(), nullable=False),
        sa.Column("position", sa.Integer(), nullable=False),
        sa.Column("kind", sa.Text(), nullable=False),
        sa.Column("reference", sa.Text(), nullable=False),
        sa.PrimaryKeyConstraint("run_id", "position"),
        sa.CheckConstraint("position >= 0", name="agent_run_write_position_check"),
        sa.CheckConstraint(
            "char_length(reference) BETWEEN 1 AND 512 AND reference !~ '[[:space:]]'",
            name="agent_run_write_reference_check",
        ),
        sa.CheckConstraint("kind IN ('branch', 'comment', 'issue', 'pull-request')", name="agent_run_write_kind_check"),
        sa.ForeignKeyConstraint(["run_id"], ["devops.agent_run.run_id"]),
        schema="devops",
    )
    op.create_table(
        "budget_notice",
        sa.Column("request_number", sa.Integer(), nullable=False),
        sa.Column("kind", sa.Text(), nullable=False),
        sa.Column("threshold_pct", sa.SmallInteger(), nullable=False),
        sa.Column("amount_eur", sa.Numeric(12, 2), nullable=False),
        sa.Column("spent_eur", sa.Numeric(12, 2), nullable=False),
        sa.Column("raised_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("recipients", sa.Text(), nullable=False),
        sa.PrimaryKeyConstraint("request_number", "kind", "threshold_pct", "amount_eur"),
        sa.CheckConstraint("kind IN ('reached', 'warning')", name="budget_notice_kind_check"),
        sa.CheckConstraint("spent_eur >= 0", name="budget_notice_spent_eur_check"),
        sa.CheckConstraint("threshold_pct BETWEEN 1 AND 100", name="budget_notice_threshold_pct_check"),
        sa.CheckConstraint("char_length(recipients) >= 1", name="budget_notice_recipients_check"),
        sa.CheckConstraint("amount_eur >= 0.01", name="budget_notice_amount_eur_check"),
        sa.ForeignKeyConstraint(["request_number"], ["devops.request_budget.request_number"]),
        schema="devops",
    )
    op.create_index(
        "budget_notice_raised_at_idx",
        "budget_notice",
        ["raised_at", "request_number", "kind", "threshold_pct", "amount_eur"],
        schema="devops",
    )
    op.create_table(
        "masked_copy_event",
        sa.Column("run_id", sa.Text(), nullable=False),
        sa.Column("position", sa.Integer(), nullable=False),
        sa.PrimaryKeyConstraint("run_id", "position"),
        sa.CheckConstraint("position >= 0", name="masked_copy_event_position_check"),
        sa.ForeignKeyConstraint(["run_id"], ["devops.masked_copy.run_id"], ondelete="CASCADE"),
        schema="devops",
    )
    op.create_table(
        "masked_copy_event_value",
        sa.Column("run_id", sa.Text(), nullable=False),
        sa.Column("position", sa.Integer(), nullable=False),
        sa.Column("path", sa.Text(), nullable=False),
        sa.Column("kind", sa.Text(), nullable=False),
        sa.Column("text_value", sa.Text(), nullable=True),
        sa.Column("number_value", sa.Numeric(), nullable=True),
        sa.Column("boolean_value", sa.Boolean(), nullable=True),
        sa.Column("date_value", sa.DateTime(timezone=True), nullable=True),
        sa.PrimaryKeyConstraint("run_id", "position", "path"),
        sa.CheckConstraint(value_kind_check, name="masked_copy_event_value_kind_check"),
        sa.CheckConstraint(value_value_check, name="masked_copy_event_value_value_check"),
        sa.ForeignKeyConstraint(
            ["run_id", "position"],
            ["devops.masked_copy_event.run_id", "devops.masked_copy_event.position"],
            ondelete="CASCADE",
        ),
        schema="devops",
    )
    op.create_table(
        "masked_copy_log",
        sa.Column("run_id", sa.Text(), nullable=False),
        sa.Column("position", sa.Integer(), nullable=False),
        sa.Column("line", sa.Text(), nullable=False),
        sa.PrimaryKeyConstraint("run_id", "position"),
        sa.CheckConstraint("position >= 0", name="masked_copy_log_position_check"),
        sa.ForeignKeyConstraint(["run_id"], ["devops.masked_copy.run_id"], ondelete="CASCADE"),
        schema="devops",
    )
    op.create_table(
        "masked_copy_metric",
        sa.Column("run_id", sa.Text(), nullable=False),
        sa.Column("name", sa.Text(), nullable=False),
        sa.Column("value", sa.Double(), nullable=False),
        sa.PrimaryKeyConstraint("run_id", "name"),
        sa.CheckConstraint("char_length(name) >= 1", name="masked_copy_metric_name_check"),
        sa.ForeignKeyConstraint(["run_id"], ["devops.masked_copy.run_id"], ondelete="CASCADE"),
        schema="devops",
    )
    op.create_table(
        "masked_copy_record",
        sa.Column("run_id", sa.Text(), nullable=False),
        sa.Column("record_type", sa.Text(), nullable=False),
        sa.Column("position", sa.Integer(), nullable=False),
        sa.PrimaryKeyConstraint("run_id", "record_type", "position"),
        sa.CheckConstraint("char_length(record_type) >= 1", name="masked_copy_record_record_type_check"),
        sa.CheckConstraint("position >= 0", name="masked_copy_record_position_check"),
        sa.ForeignKeyConstraint(["run_id"], ["devops.masked_copy.run_id"], ondelete="CASCADE"),
        schema="devops",
    )
    op.create_table(
        "masked_copy_record_value",
        sa.Column("run_id", sa.Text(), nullable=False),
        sa.Column("record_type", sa.Text(), nullable=False),
        sa.Column("position", sa.Integer(), nullable=False),
        sa.Column("path", sa.Text(), nullable=False),
        sa.Column("kind", sa.Text(), nullable=False),
        sa.Column("text_value", sa.Text(), nullable=True),
        sa.Column("number_value", sa.Numeric(), nullable=True),
        sa.Column("boolean_value", sa.Boolean(), nullable=True),
        sa.Column("date_value", sa.DateTime(timezone=True), nullable=True),
        sa.PrimaryKeyConstraint("run_id", "record_type", "position", "path"),
        sa.CheckConstraint(value_kind_check, name="masked_copy_record_value_kind_check"),
        sa.CheckConstraint(value_value_check, name="masked_copy_record_value_value_check"),
        sa.ForeignKeyConstraint(
            ["run_id", "record_type", "position"],
            [
                "devops.masked_copy_record.run_id",
                "devops.masked_copy_record.record_type",
                "devops.masked_copy_record.position",
            ],
            ondelete="CASCADE",
        ),
        schema="devops",
    )
    op.create_table(
        "request",
        sa.Column("submission_id", sa.Text(), nullable=False),
        sa.Column("company_id", sa.Text(), nullable=False),
        sa.Column("reporter", sa.Text(), nullable=False),
        sa.Column("kind", sa.Text(), nullable=False),
        sa.Column("text", sa.Text(), nullable=False),
        sa.Column("examples", postgresql.ARRAY(sa.Text()), nullable=False, server_default=sa.text("'{}'")),
        sa.Column("security", sa.Boolean(), nullable=False, server_default=sa.text("false")),
        sa.Column("company_sectors", postgresql.ARRAY(sa.Text()), nullable=False, server_default=sa.text("'{}'")),
        sa.Column("route", sa.Text(), nullable=False),
        sa.Column("feature_number", sa.Integer(), nullable=True),
        sa.Column("ticket_number", sa.Integer(), nullable=True),
        sa.Column("advisory_id", sa.Text(), nullable=True),
        sa.Column("filed", sa.Boolean(), nullable=False, server_default=sa.text("false")),
        sa.Column("linked_to_feature", sa.Boolean(), nullable=False, server_default=sa.text("false")),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.text("now()")),
        sa.Column("changed_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.text("now()")),
        sa.PrimaryKeyConstraint("submission_id", name="request_pkey"),
        sa.CheckConstraint("kind IN ('bug', 'feature')", name="request_kind_check"),
        sa.CheckConstraint("route IN ('public-issue', 'private-advisory', 'person')", name="request_route_check"),
        sa.CheckConstraint("submission_id ~ '^[A-Za-z0-9-]{1,64}$'", name="request_submission_id_check"),
        sa.CheckConstraint("char_length(text) >= 1", name="request_text_check"),
        sa.CheckConstraint("char_length(advisory_id) >= 1", name="request_advisory_id_check"),
        sa.CheckConstraint("feature_number >= 1", name="request_feature_number_check"),
        sa.CheckConstraint("char_length(reporter) >= 1", name="request_reporter_check"),
        sa.CheckConstraint(
            "array_position(company_sectors, NULL) IS NULL "
            "AND array_to_string(company_sectors, ',') ~ '^(SC[0-9]{2}(,SC[0-9]{2})*)?$'",
            name="request_company_sectors_check",
        ),
        sa.CheckConstraint("char_length(company_id) BETWEEN 1 AND 128", name="request_company_id_check"),
        sa.ForeignKeyConstraint(
            ["ticket_number"], ["devops.user_ticket.number"], name="request_ticket_number_fkey", ondelete="CASCADE"
        ),
        schema="devops",
    )
    op.create_index("ix_request_changed_at_submission_id", "request", ["changed_at", "submission_id"], schema="devops")
    op.create_index(
        "ix_request_company_id_changed_at_submission_id",
        "request",
        ["company_id", "changed_at", "submission_id"],
        schema="devops",
    )
    op.create_index(
        "ix_request_feature_number",
        "request",
        ["feature_number"],
        postgresql_where=sa.text("feature_number is not null"),
        schema="devops",
    )
    op.create_index(
        "ix_request_submission_id_not_filed",
        "request",
        ["submission_id"],
        postgresql_where=sa.text("not filed"),
        schema="devops",
    )
    op.create_index("ix_request_ticket_number_company_id", "request", ["ticket_number", "company_id"], schema="devops")
    op.create_table(
        "request_budget_history",
        sa.Column("id", sa.Uuid(), nullable=False, server_default=sa.text("uuidv7()")),
        sa.Column("request_number", sa.Integer(), nullable=False),
        sa.Column("amount_eur", sa.Numeric(12, 2), nullable=False),
        sa.Column("set_by", sa.Text(), nullable=False),
        sa.Column("set_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.CheckConstraint("amount_eur >= 0.01", name="request_budget_history_amount_eur_check"),
        sa.CheckConstraint(
            "char_length(set_by) BETWEEN 1 AND 128 AND set_by !~ '[[:space:]]'",
            name="request_budget_history_set_by_check",
        ),
        sa.ForeignKeyConstraint(["request_number"], ["devops.request_budget.request_number"]),
        schema="devops",
    )
    op.create_index(
        "request_budget_history_idx", "request_budget_history", ["request_number", "set_at", "id"], schema="devops"
    )
    op.create_table(
        "request_comment",
        sa.Column("id", sa.Uuid(), nullable=False, server_default=sa.text("uuidv7()")),
        sa.Column("ticket_number", sa.Integer(), nullable=False),
        sa.Column("company_id", sa.Text(), nullable=False),
        sa.Column("text", sa.Text(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("id", name="request_comment_pkey"),
        sa.CheckConstraint("char_length(company_id) BETWEEN 1 AND 128", name="request_comment_company_id_check"),
        sa.CheckConstraint("char_length(text) BETWEEN 1 AND 2000", name="request_comment_text_check"),
        sa.ForeignKeyConstraint(
            ["ticket_number"],
            ["devops.user_ticket.number"],
            name="request_comment_ticket_number_fkey",
            ondelete="CASCADE",
        ),
        schema="devops",
    )
    op.create_index("ix_request_comment_company_id", "request_comment", ["company_id"], schema="devops")
    op.create_index(
        "ix_request_comment_ticket_number_company_id_created_at",
        "request_comment",
        ["ticket_number", "company_id", "created_at"],
        schema="devops",
    )
    op.create_table(
        "request_notice",
        sa.Column("id", sa.Uuid(), nullable=False, server_default=sa.text("uuidv7()")),
        sa.Column("ticket_number", sa.Integer(), nullable=False),
        sa.Column("company_id", sa.Text(), nullable=False),
        sa.Column("reporter", sa.Text(), nullable=True),
        sa.Column("channel", sa.Text(), nullable=False),
        sa.Column("kind", sa.Text(), nullable=False),
        sa.Column("status", sa.Text(), nullable=False),
        sa.Column("release", sa.Text(), nullable=True),
        sa.Column("reason", sa.Text(), nullable=True),
        sa.Column("text", sa.Text(), nullable=False),
        sa.Column("ai_disclosed", sa.Boolean(), nullable=False, server_default=sa.text("true")),
        sa.Column("factory_link", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("id", name="request_notice_pkey"),
        sa.CheckConstraint("char_length(text) BETWEEN 1 AND 2000", name="request_notice_text_check"),
        sa.CheckConstraint("channel IN ('app', 'email')", name="request_notice_channel_check"),
        sa.CheckConstraint("release ~ '^[0-9]+[.][0-9]+[.][0-9]+$'", name="request_notice_release_check"),
        sa.CheckConstraint("char_length(company_id) BETWEEN 1 AND 128", name="request_notice_company_id_check"),
        sa.CheckConstraint("char_length(factory_link) >= 1", name="request_notice_factory_link_check"),
        sa.CheckConstraint(
            "kind IN ('factory-offer', 'shipped', 'status-changed', 'studied-again')", name="request_notice_kind_check"
        ),
        sa.CheckConstraint("char_length(reason) BETWEEN 1 AND 500", name="request_notice_reason_check"),
        sa.CheckConstraint("char_length(reporter) >= 1", name="request_notice_reporter_check"),
        sa.CheckConstraint(
            "status IN ('received', 'studied', 'planned', 'shipped', 'declined')", name="request_notice_status_check"
        ),
        sa.ForeignKeyConstraint(
            ["ticket_number"],
            ["devops.user_ticket.number"],
            name="request_notice_ticket_number_fkey",
            ondelete="CASCADE",
        ),
        schema="devops",
    )
    op.create_index(
        "ix_request_notice_company_id_channel_created_at_id",
        "request_notice",
        ["company_id", "channel", "created_at", "id"],
        schema="devops",
    )
    op.create_index(
        "ix_request_notice_ticket_number_company_id_kind_created_at",
        "request_notice",
        ["ticket_number", "company_id", "kind", "created_at"],
        schema="devops",
    )
    op.create_table(
        "request_offer_choice",
        sa.Column("ticket_number", sa.Integer(), nullable=False),
        sa.Column("company_id", sa.Text(), nullable=False),
        sa.Column("choice", sa.Text(), nullable=False),
        sa.Column("chosen_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("ticket_number", "company_id", name="request_offer_choice_pkey"),
        sa.CheckConstraint("char_length(company_id) BETWEEN 1 AND 128", name="request_offer_choice_company_id_check"),
        sa.CheckConstraint("choice IN ('accepted', 'declined')", name="request_offer_choice_choice_check"),
        sa.ForeignKeyConstraint(
            ["ticket_number"],
            ["devops.user_ticket.number"],
            name="request_offer_choice_ticket_number_fkey",
            ondelete="CASCADE",
        ),
        schema="devops",
    )
    op.create_index("ix_request_offer_choice_company_id", "request_offer_choice", ["company_id"], schema="devops")
    op.create_table(
        "request_rating",
        sa.Column("ticket_number", sa.Integer(), nullable=False),
        sa.Column("company_id", sa.Text(), nullable=False),
        sa.Column("rating", sa.SmallInteger(), nullable=False),
        sa.Column("rated_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("ticket_number", "company_id", name="request_rating_pkey"),
        sa.CheckConstraint("rating BETWEEN 1 AND 5", name="request_rating_rating_check"),
        sa.CheckConstraint("char_length(company_id) BETWEEN 1 AND 128", name="request_rating_company_id_check"),
        sa.ForeignKeyConstraint(
            ["ticket_number"],
            ["devops.user_ticket.number"],
            name="request_rating_ticket_number_fkey",
            ondelete="CASCADE",
        ),
        schema="devops",
    )
    op.create_index("ix_request_rating_company_id", "request_rating", ["company_id"], schema="devops")
    op.create_table(
        "request_vote",
        sa.Column("ticket_number", sa.Integer(), nullable=False),
        sa.Column("company_id", sa.Text(), nullable=False),
        sa.Column("state", sa.Text(), nullable=False),
        sa.Column("voted_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("ticket_number", "company_id", name="request_vote_pkey"),
        sa.CheckConstraint("state IN ('counted', 'withdrawn')", name="request_vote_state_check"),
        sa.CheckConstraint("char_length(company_id) BETWEEN 1 AND 128", name="request_vote_company_id_check"),
        sa.ForeignKeyConstraint(
            ["ticket_number"], ["devops.user_ticket.number"], name="request_vote_ticket_number_fkey", ondelete="CASCADE"
        ),
        schema="devops",
    )
    op.create_index(
        "ix_request_vote_company_id_voted_at_ticket_number",
        "request_vote",
        ["company_id", "voted_at", "ticket_number"],
        schema="devops",
    )
    op.create_index(
        "ix_request_vote_ticket_number_voted_at_counted",
        "request_vote",
        ["ticket_number", "voted_at"],
        postgresql_where=sa.text("state = 'counted'"),
        schema="devops",
    )
    op.create_table(
        "request_webhook",
        sa.Column("id", sa.Uuid(), nullable=False, server_default=sa.text("uuidv7()")),
        sa.Column("ticket_number", sa.Integer(), nullable=False),
        sa.Column("company_id", sa.Text(), nullable=False),
        sa.Column("event", sa.Text(), nullable=False),
        sa.Column("status", sa.Text(), nullable=False),
        sa.Column("release", sa.Text(), nullable=True),
        sa.Column("reason", sa.Text(), nullable=True),
        sa.Column("occurred_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("id", name="request_webhook_pkey"),
        sa.CheckConstraint("char_length(reason) BETWEEN 1 AND 500", name="request_webhook_reason_check"),
        sa.CheckConstraint(
            "status IN ('received', 'studied', 'planned', 'shipped', 'declined')", name="request_webhook_status_check"
        ),
        sa.CheckConstraint("char_length(company_id) BETWEEN 1 AND 128", name="request_webhook_company_id_check"),
        sa.CheckConstraint("release ~ '^[0-9]+[.][0-9]+[.][0-9]+$'", name="request_webhook_release_check"),
        sa.CheckConstraint("event IN ('request-status-changed')", name="request_webhook_event_check"),
        sa.ForeignKeyConstraint(
            ["ticket_number"],
            ["devops.user_ticket.number"],
            name="request_webhook_ticket_number_fkey",
            ondelete="CASCADE",
        ),
        schema="devops",
    )
    op.create_index("ix_request_webhook_company_id", "request_webhook", ["company_id"], schema="devops")
    op.create_index(
        "ix_request_webhook_ticket_number_occurred_at",
        "request_webhook",
        ["ticket_number", "occurred_at"],
        schema="devops",
    )
    op.create_table(
        "user_ticket_history",
        sa.Column("id", sa.Uuid(), nullable=False, server_default=sa.text("uuidv7()")),
        sa.Column("ticket_number", sa.Integer(), nullable=False),
        sa.Column("status", sa.Text(), nullable=False),
        sa.Column("release", sa.Text(), nullable=True),
        sa.Column("reason", sa.Text(), nullable=True),
        sa.Column("title", sa.Text(), nullable=True),
        sa.Column("changed_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("id", name="user_ticket_history_pkey"),
        sa.CheckConstraint("char_length(reason) BETWEEN 1 AND 500", name="user_ticket_history_reason_check"),
        sa.CheckConstraint("char_length(title) BETWEEN 1 AND 200", name="user_ticket_history_title_check"),
        sa.CheckConstraint("release ~ '^[0-9]+[.][0-9]+[.][0-9]+$'", name="user_ticket_history_release_check"),
        sa.CheckConstraint(
            "status IN ('received', 'studied', 'planned', 'shipped', 'declined')",
            name="user_ticket_history_status_check",
        ),
        sa.ForeignKeyConstraint(
            ["ticket_number"],
            ["devops.user_ticket.number"],
            name="user_ticket_history_ticket_number_fkey",
            ondelete="CASCADE",
        ),
        schema="devops",
    )
    op.create_index(
        "ix_user_ticket_history_ticket_number_changed_at",
        "user_ticket_history",
        ["ticket_number", "changed_at"],
        schema="devops",
    )
    op.create_table(
        "vulnerability_case_history",
        sa.Column("id", sa.Uuid(), nullable=False, server_default=sa.text("uuidv7()")),
        sa.Column("advisory", sa.Text(), nullable=False),
        sa.Column("state", sa.Text(), nullable=False),
        sa.Column("severity", sa.Text(), nullable=False),
        sa.Column("exploited", sa.Boolean(), nullable=False, server_default=sa.text("false")),
        sa.Column("reported_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("confirmed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("exploited_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("early_warning_sent_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("notification_sent_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("final_report_sent_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("fix_released_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("disclosed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("closed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("fix", sa.Text(), nullable=True),
        sa.Column("failing_test", sa.Text(), nullable=True),
        sa.Column("changed_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("changed_by", sa.Text(), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.CheckConstraint("char_length(failing_test) >= 1", name="vulnerability_case_history_failing_test_check"),
        sa.CheckConstraint(
            "severity IN ('critical', 'high', 'medium', 'low')", name="vulnerability_case_history_severity_check"
        ),
        sa.CheckConstraint(
            "state IN ('reported', 'confirmed', 'fixed', 'disclosed', 'closed')",
            name="vulnerability_case_history_state_check",
        ),
        sa.CheckConstraint("char_length(changed_by) >= 1", name="vulnerability_case_history_changed_by_check"),
        sa.CheckConstraint("fix ~ '^[0-9]+[.][0-9]+[.][0-9]+$'", name="vulnerability_case_history_fix_check"),
        sa.ForeignKeyConstraint(["advisory"], ["devops.vulnerability_case.advisory"]),
        schema="devops",
    )
    op.create_index(
        "vulnerability_case_history_idx", "vulnerability_case_history", ["advisory", "changed_at"], schema="devops"
    )
    op.create_table(
        "vulnerability_notice",
        sa.Column("id", sa.Uuid(), nullable=False, server_default=sa.text("uuidv7()")),
        sa.Column("advisory", sa.Text(), nullable=False),
        sa.Column("kind", sa.Text(), nullable=False),
        sa.Column("audience", sa.Text(), nullable=False),
        sa.Column("deadline", sa.Text(), nullable=True),
        sa.Column("due_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.CheckConstraint(
            "deadline IN ('disclosure', 'early-warning', 'final-report', 'notification')",
            name="vulnerability_notice_deadline_check",
        ),
        sa.CheckConstraint("(due_at IS NULL) = (deadline IS NULL)", name="vulnerability_notice_due_at_check"),
        sa.CheckConstraint("audience IN ('maintainers', 'reporter')", name="vulnerability_notice_audience_check"),
        sa.CheckConstraint(
            "kind IN ('closed', 'deadline-near', 'disclosed', 'fixed')", name="vulnerability_notice_kind_check"
        ),
        sa.ForeignKeyConstraint(["advisory"], ["devops.vulnerability_case.advisory"]),
        schema="devops",
    )
    op.create_index(
        "vulnerability_notice_advisory_idx", "vulnerability_notice", ["advisory", "created_at"], schema="devops"
    )
    op.create_index(
        "vulnerability_notice_deadline_key",
        "vulnerability_notice",
        ["advisory", "deadline"],
        unique=True,
        postgresql_where=sa.text("kind = 'deadline-near'"),
        schema="devops",
    )
    op.create_table(
        "request_screenshot",
        sa.Column("submission_id", sa.Text(), nullable=False),
        sa.Column("png", sa.LargeBinary(), nullable=False),
        sa.PrimaryKeyConstraint("submission_id", name="request_screenshot_pkey"),
        sa.CheckConstraint("octet_length(png) <= 5242880", name="request_screenshot_png_check"),
        sa.ForeignKeyConstraint(
            ["submission_id"],
            ["devops.request.submission_id"],
            name="request_screenshot_submission_id_fkey",
            ondelete="CASCADE",
        ),
        schema="devops",
    )
    op.execute("ALTER TABLE devops.request_screenshot ALTER COLUMN png SET STORAGE EXTERNAL")
    op.create_table(
        "request_vote_history",
        sa.Column("id", sa.Uuid(), nullable=False, server_default=sa.text("uuidv7()")),
        sa.Column("ticket_number", sa.Integer(), nullable=False),
        sa.Column("company_id", sa.Text(), nullable=False),
        sa.Column("state", sa.Text(), nullable=False),
        sa.Column("voted_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("id", name="request_vote_history_pkey"),
        sa.CheckConstraint("state IN ('counted', 'withdrawn')", name="request_vote_history_state_check"),
        sa.CheckConstraint("char_length(company_id) BETWEEN 1 AND 128", name="request_vote_history_company_id_check"),
        sa.ForeignKeyConstraint(
            ["ticket_number", "company_id"],
            ["devops.request_vote.ticket_number", "devops.request_vote.company_id"],
            name="request_vote_history_ticket_number_company_id_fkey",
            ondelete="CASCADE",
        ),
        schema="devops",
    )
    op.create_index(
        "ix_request_vote_history_ticket_number_company_id_voted_at",
        "request_vote_history",
        ["ticket_number", "company_id", "voted_at"],
        schema="devops",
    )
    op.create_table(
        "request_screenshot_region",
        sa.Column("submission_id", sa.Text(), nullable=False),
        sa.Column("position", sa.SmallInteger(), nullable=False),
        sa.Column("x_px", sa.Integer(), nullable=False),
        sa.Column("y_px", sa.Integer(), nullable=False),
        sa.Column("width_px", sa.Integer(), nullable=False),
        sa.Column("height_px", sa.Integer(), nullable=False),
        sa.PrimaryKeyConstraint("submission_id", "position", name="request_screenshot_region_pkey"),
        sa.CheckConstraint("position >= 0", name="request_screenshot_region_position_check"),
        sa.CheckConstraint("width_px >= 1", name="request_screenshot_region_width_px_check"),
        sa.CheckConstraint("x_px >= 0", name="request_screenshot_region_x_px_check"),
        sa.CheckConstraint("height_px >= 1", name="request_screenshot_region_height_px_check"),
        sa.CheckConstraint("y_px >= 0", name="request_screenshot_region_y_px_check"),
        sa.ForeignKeyConstraint(
            ["submission_id"],
            ["devops.request_screenshot.submission_id"],
            name="request_screenshot_region_submission_id_fkey",
            ondelete="CASCADE",
        ),
        schema="devops",
    )
    op.execute(f"GRANT USAGE ON SCHEMA devops TO {service}")
    op.execute(f"GRANT USAGE ON SCHEMA source TO {service}, {loader}")
    op.execute(f"GRANT SELECT, INSERT, UPDATE ON devops.agent_right TO {service}")
    op.execute(f"GRANT SELECT, INSERT ON devops.agent_run TO {service}")
    op.execute(f"GRANT SELECT, INSERT ON devops.agent_run_read TO {service}")
    op.execute(f"GRANT SELECT, INSERT, UPDATE ON devops.agent_run_request TO {service}")
    op.execute(f"GRANT SELECT, INSERT ON devops.agent_run_write TO {service}")
    op.execute(f"GRANT SELECT, INSERT ON devops.audit_entry TO {service}")
    op.execute(f"GRANT SELECT, INSERT ON devops.budget_notice TO {service}")
    op.execute(f"GRANT SELECT, INSERT ON devops.copy_read TO {service}")
    op.execute(f"GRANT SELECT, INSERT, UPDATE, DELETE ON devops.masked_copy TO {service}")
    op.execute(f"GRANT SELECT, INSERT, DELETE ON devops.masked_copy_event TO {service}")
    op.execute(f"GRANT SELECT, INSERT, DELETE ON devops.masked_copy_log TO {service}")
    op.execute(f"GRANT SELECT, INSERT, DELETE ON devops.masked_copy_metric TO {service}")
    op.execute(f"GRANT SELECT, INSERT, DELETE ON devops.masked_copy_event_value TO {service}")
    op.execute(f"GRANT SELECT, INSERT, DELETE ON devops.masked_copy_record TO {service}")
    op.execute(f"GRANT SELECT, INSERT, DELETE ON devops.masked_copy_record_value TO {service}")
    op.execute(f"GRANT SELECT, INSERT, UPDATE, DELETE ON devops.request TO {service}")
    op.execute(f"GRANT SELECT, INSERT, UPDATE ON devops.request_budget TO {service}")
    op.execute(f"GRANT SELECT, INSERT ON devops.request_budget_history TO {service}")
    op.execute(f"GRANT SELECT, INSERT, DELETE ON devops.request_comment TO {service}")
    op.execute(f"GRANT SELECT, INSERT, DELETE ON devops.request_notice TO {service}")
    op.execute(f"GRANT SELECT, INSERT, DELETE ON devops.request_offer_choice TO {service}")
    op.execute(f"GRANT SELECT, INSERT, UPDATE, DELETE ON devops.request_rating TO {service}")
    op.execute(f"GRANT SELECT, INSERT, DELETE ON devops.request_screenshot TO {service}")
    op.execute(f"GRANT SELECT, INSERT, DELETE ON devops.request_screenshot_region TO {service}")
    op.execute(f"GRANT SELECT, INSERT, UPDATE, DELETE ON devops.request_vote TO {service}")
    op.execute(f"GRANT SELECT, INSERT ON devops.request_vote_history TO {service}")
    op.execute(f"GRANT SELECT, INSERT, DELETE ON devops.request_webhook TO {service}")
    op.execute(f"GRANT SELECT, INSERT, UPDATE, DELETE ON devops.user_ticket TO {service}")
    op.execute(f"GRANT SELECT, INSERT ON devops.user_ticket_history TO {service}")
    op.execute(f"GRANT SELECT, INSERT, UPDATE ON devops.vulnerability_case TO {service}")
    op.execute(f"GRANT SELECT, INSERT ON devops.vulnerability_case_history TO {service}")
    op.execute(f"GRANT SELECT, INSERT ON devops.vulnerability_notice TO {service}")
    op.execute(f"GRANT SELECT ON source.company_source TO {service}")
    op.execute(f"GRANT SELECT, INSERT, UPDATE, DELETE ON source.company_source TO {loader}")
    op.execute(f"GRANT SELECT ON source.company_source_value TO {service}")
    op.execute(f"GRANT SELECT, INSERT, UPDATE, DELETE ON source.company_source_value TO {loader}")
    op.execute(f"GRANT SELECT ON source.company_source_sector TO {service}")
    op.execute(f"GRANT SELECT, INSERT, UPDATE, DELETE ON source.company_source_sector TO {loader}")


def downgrade() -> None:
    """Drop the tables and the schema ``source``, which this revision created."""
    logger = logging.getLogger(__name__)
    logger.info("Start dropping the tables and the schema source.")
    op.drop_table("request_screenshot_region", schema="devops")
    op.drop_table("request_vote_history", schema="devops")
    op.drop_table("request_screenshot", schema="devops")
    op.drop_table("vulnerability_notice", schema="devops")
    op.drop_table("vulnerability_case_history", schema="devops")
    op.drop_table("user_ticket_history", schema="devops")
    op.drop_table("request_webhook", schema="devops")
    op.drop_table("request_vote", schema="devops")
    op.drop_table("request_rating", schema="devops")
    op.drop_table("request_offer_choice", schema="devops")
    op.drop_table("request_notice", schema="devops")
    op.drop_table("request_comment", schema="devops")
    op.drop_table("request_budget_history", schema="devops")
    op.drop_table("request", schema="devops")
    op.drop_table("masked_copy_record_value", schema="devops")
    op.drop_table("masked_copy_record", schema="devops")
    op.drop_table("masked_copy_metric", schema="devops")
    op.drop_table("masked_copy_log", schema="devops")
    op.drop_table("masked_copy_event_value", schema="devops")
    op.drop_table("masked_copy_event", schema="devops")
    op.drop_table("budget_notice", schema="devops")
    op.drop_table("agent_run_write", schema="devops")
    op.drop_table("agent_run_read", schema="devops")
    op.drop_table("company_source_sector", schema="source")
    op.drop_table("company_source_value", schema="source")
    op.drop_table("company_source", schema="source")
    op.drop_table("vulnerability_case", schema="devops")
    op.drop_table("user_ticket", schema="devops")
    op.drop_table("request_budget", schema="devops")
    op.drop_table("masked_copy", schema="devops")
    op.drop_table("copy_read", schema="devops")
    op.drop_table("audit_entry", schema="devops")
    op.drop_table("agent_run_request", schema="devops")
    op.drop_table("agent_run", schema="devops")
    op.drop_table("agent_right", schema="devops")
    op.execute("DROP SCHEMA IF EXISTS source")
