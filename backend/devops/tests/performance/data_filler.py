from __future__ import annotations

from typing import ClassVar, Dict, Tuple, Union

import psycopg


class DataFiller:
    """Fill the tables of the devops database with 100,000 rows each, as the owner user, then analyse them.

    Attributes:
        ROWS (int): The rows of each big table.
        STATEMENTS (Tuple[str, ...]): The inserts, in the order the foreign keys allow.
        connection (Dict[str, Union[str, int]]): The arguments that open the owner's connection.
    """

    ROWS: ClassVar[int] = 100_000
    STATEMENTS: ClassVar[Tuple[str, ...]] = (
        "INSERT INTO devops.user_ticket (number, github_id, title, status, reason, release, "
        "status_changed_at) SELECT i, 1000000 + i, 'Ticket ' || i, "
        "(ARRAY['received','studied','planned','shipped','declined'])[1 + i % 5], "
        "CASE WHEN i % 5 = 4 THEN 'Out of scope.' END, "
        "CASE WHEN i % 5 = 2 THEN '3.' || (i % 10) || '.0' END, now() - make_interval(secs => i) "
        "FROM generate_series(1, 100000) AS i",
        "INSERT INTO devops.request (submission_id, company_id, reporter, kind, text, route, feature_number, "
        "ticket_number, filed, created_at, changed_at) "
        "SELECT 'sub-' || i, 'C' || (i % 1000), 'Ada', (ARRAY['bug','feature'])[1 + i % 2], 'The total is wrong.', "
        "'public-issue', CASE WHEN i % 7 = 0 THEN 1 + i % 500 END, i, i % 10 <> 0, "
        "now() - make_interval(secs => i), now() - make_interval(secs => i) FROM generate_series(1, 100000) AS i",
        "INSERT INTO devops.request_notice (ticket_number, company_id, channel, kind, status, text, created_at) "
        "SELECT i, 'C' || (i % 1000), (ARRAY['app','email'])[1 + i % 2], 'status-changed', 'received', 'Changed.', "
        "now() - make_interval(secs => i) FROM generate_series(1, 100000) AS i",
        "INSERT INTO devops.request_webhook (ticket_number, company_id, event, status, occurred_at) "
        "SELECT i, 'C' || (i % 1000), 'request-status-changed', 'received', now() - make_interval(secs => i) "
        "FROM generate_series(1, 100000) AS i",
        "INSERT INTO devops.request_comment (ticket_number, company_id, text, created_at) "
        "SELECT i, 'C' || (i % 1000), 'A comment.', now() - make_interval(secs => i) "
        "FROM generate_series(1, 100000) AS i",
        "INSERT INTO devops.request_vote (ticket_number, company_id, state, voted_at) "
        "SELECT i, 'C' || (i % 1000), 'counted', now() - make_interval(secs => i) "
        "FROM generate_series(1, 100000) AS i",
        "INSERT INTO devops.agent_run (run_id, repository, request_number, workflow, started_at, ended_at, turns, "
        "input_tokens, output_tokens, cost_usd) "
        "SELECT 'run-' || i, 'gpbcom/SimpleERP', 1 + i % 20000, 'bug', now() - make_interval(mins => i), "
        "now() - make_interval(mins => i) + interval '1 minute', 3, 1000, 500, 0.25 "
        "FROM generate_series(1, 100000) AS i",
        "INSERT INTO devops.agent_run_request (request_number, last_started_at) "
        "SELECT i, now() - make_interval(mins => i) FROM generate_series(1, 20000) AS i",
        "INSERT INTO devops.audit_entry (at, kind, repository, request_number, run_id, subject, actor) "
        "SELECT now() - make_interval(secs => i), "
        "(ARRAY['run-recorded','read','write','right-changed','right-refused'])[1 + i % 5], "
        "'gpbcom/SimpleERP', 1 + i % 20000, 'run-' || i, 'subject', "
        "CASE WHEN i % 5 >= 3 THEN 'maintainer' END FROM generate_series(1, 100000) AS i",
        "INSERT INTO devops.request_budget (request_number, amount_eur, set_by, set_at) "
        "SELECT i, 10.00, 'maintainer', now() - make_interval(secs => i) FROM generate_series(1, 100000) AS i",
        "INSERT INTO devops.budget_notice (request_number, kind, threshold_pct, amount_eur, spent_eur, raised_at, "
        "recipients) SELECT i, 'warning', 80, 10.00, 8.00, now() - make_interval(secs => i), 'maintainers' "
        "FROM generate_series(1, 100000) AS i",
        "INSERT INTO devops.masked_copy (run_id, company_id, country, state, record_types, refreshed_at) "
        "VALUES ('copy-run', 'C1', 'FR', 'ready', ARRAY['invoice','customer','product','payment'], now())",
        "INSERT INTO devops.masked_copy_record (run_id, record_type, position) "
        "SELECT 'copy-run', (ARRAY['invoice','customer','product','payment'])[1 + i % 4], i / 4 "
        "FROM generate_series(0, 99999) AS i",
        "INSERT INTO devops.masked_copy_record_value (run_id, record_type, position, path, kind, number_value) "
        "SELECT 'copy-run', (ARRAY['invoice','customer','product','payment'])[1 + i % 4], i / 4, '/n', 'number', i "
        "FROM generate_series(0, 99999) AS i",
        "INSERT INTO devops.masked_copy_log (run_id, position, line) "
        "SELECT 'copy-run', i, 'line ' || i FROM generate_series(1, 100000) AS i",
        "INSERT INTO devops.masked_copy_event (run_id, position) "
        "SELECT 'copy-run', i FROM generate_series(0, 99999) AS i",
        "INSERT INTO devops.masked_copy_event_value (run_id, position, path, kind, number_value) "
        "SELECT 'copy-run', i, '/n', 'number', i FROM generate_series(0, 99999) AS i",
        "INSERT INTO devops.masked_copy_metric (run_id, name, value) "
        "SELECT 'copy-run', 'metric-' || i, i FROM generate_series(1, 100000) AS i",
        "INSERT INTO devops.copy_read (run_id, company_id, tool, outcome, read_at) "
        "SELECT 'copy-run', 'C1', 'copy_browse', 'served', now() - make_interval(secs => i) "
        "FROM generate_series(1, 100000) AS i",
    )

    def __init__(self, connection: Dict[str, Union[str, int]]) -> None:
        """Keep the arguments that open the owner's connection.

        Args:
            connection (Dict[str, Union[str, int]]): The arguments of ``psycopg.connect`` for the owner user.
        """
        self.connection = connection

    def fill(self) -> None:
        """Insert the rows of every table, then analyse the tables with ``VACUUM (ANALYZE)``."""
        with psycopg.connect(**self.connection, autocommit=True) as link:
            for statement in self.STATEMENTS:
                link.execute(statement)
            link.execute("VACUUM (ANALYZE)")
