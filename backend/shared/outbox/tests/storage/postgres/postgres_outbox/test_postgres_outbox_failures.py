from __future__ import annotations

import logging

import pytest
from sqlalchemy import Connection

from backend.shared.outbox.tests.outbox_database.outbox_database import OutboxDatabase
from backend.shared.outbox.tests.storage.postgres.helpers import (
    an_envelope,
    closed_port,
    count_values,
    error_texts,
)
from erp_models.exceptions.errors import SEOutboxStoreError
from erp_outbox.storage.postgres.postgres_outbox import PostgresOutboxStore


class TestPostgresOutboxFailures:
    """The tests of the failures of the store, and of what its errors and logs never show.

    Attributes:
        PASSWORD (str): A fake password that must appear nowhere in an error or a log.
        PAYLOAD (str): A fake payload value that must appear nowhere in an error or a log.
    """

    PASSWORD = "s3cret-pass-k03"
    PAYLOAD = "payload-secret-k03"

    def test_an_unreachable_server_is_refused(self, schema: str) -> None:
        """Check that connecting to a server that does not answer raises the store error, so that callers can handle it.

        Args:
            schema (str): The schema of the test.
        """
        url = f"postgresql+psycopg://erp_test:{self.PASSWORD}@127.0.0.1:{closed_port()}/erp_test"
        unreachable = PostgresOutboxStore(url, schema)
        try:
            with pytest.raises(SEOutboxStoreError):
                unreachable.connect()
        finally:
            unreachable.close()

    @pytest.mark.parametrize("url", ["not a url", "postgresql+psycopg://host:notaport/erp_test", ""])
    def test_a_malformed_url_is_refused(self, url: str, schema: str) -> None:
        """Check that a malformed or empty URL is refused when the store is built, so that a bad setting fails at once.

        Args:
            url (str): The malformed URL.
            schema (str): The schema of the test.
        """
        with pytest.raises(SEOutboxStoreError):
            PostgresOutboxStore(url, schema)

    def test_a_schema_that_does_not_exist_is_refused(self, outbox_database: OutboxDatabase) -> None:
        """Check that creating the table in a missing schema is refused, since a service owns and creates its schema.

        Args:
            outbox_database (OutboxDatabase): The test database.
        """
        missing = PostgresOutboxStore(outbox_database.url, "schema_that_does_not_exist_k03")
        caller = missing.connect()
        try:
            with pytest.raises(SEOutboxStoreError):
                missing.create_table(caller)
        finally:
            missing.disconnect(caller)
            missing.close()

    def test_a_duplicate_event_id_is_refused(self, store: PostgresOutboxStore, connection: Connection) -> None:
        """Check that writing the same event twice raises the store error, so that an event is never recorded twice.

        Args:
            store (PostgresOutboxStore): The store of the test, on its own schema.
            connection (Connection): The caller's connection, with the ``customers`` and outbox tables created.
        """
        envelope = an_envelope()
        store.add(connection, envelope)
        with pytest.raises(SEOutboxStoreError):
            store.add(connection, envelope)

    def test_a_refused_duplicate_leaves_the_value_rows_of_the_first_event_alone(
        self, store: PostgresOutboxStore, connection: Connection, schema: str
    ) -> None:
        """Check that a refused duplicate adds no value row, and keeps those of the event written first.

        Args:
            store (PostgresOutboxStore): The store of the test, on its own schema.
            connection (Connection): The caller's connection, with the ``customers`` and outbox tables created.
            schema (str): The schema of the test.
        """
        envelope = an_envelope(payload={"a": 1, "b": []})
        store.add(connection, envelope)
        store.commit(connection)
        with pytest.raises(SEOutboxStoreError):
            store.add(connection, envelope)
        connection.rollback()
        assert count_values(connection, schema) == 2

    def test_a_refused_duplicate_leaks_no_payload_in_the_logs_nor_in_the_errors(
        self, store: PostgresOutboxStore, connection: Connection, caplog: pytest.LogCaptureFixture
    ) -> None:
        """Check that a refused duplicate shows its payload in no error and no log, since it may hold personal data.

        Args:
            store (PostgresOutboxStore): The store of the test, on its own schema.
            connection (Connection): The caller's connection, with the ``customers`` and outbox tables created.
            caplog (pytest.LogCaptureFixture): The captured log records.
        """
        envelope = an_envelope(payload={"secret": self.PAYLOAD})
        store.add(connection, envelope)
        caplog.set_level(logging.DEBUG)
        with pytest.raises(SEOutboxStoreError) as refused:
            store.add(connection, envelope)
        everything = "\n".join(error_texts(refused.value) + [record.getMessage() for record in caplog.records])
        assert self.PAYLOAD not in everything

    def test_an_unreachable_server_leaks_no_password_in_the_logs_nor_in_the_errors(
        self, schema: str, caplog: pytest.LogCaptureFixture
    ) -> None:
        """Check that a failed connection shows the URL password in no error and no log, so that secrets stay secret.

        Args:
            schema (str): The schema of the test.
            caplog (pytest.LogCaptureFixture): The captured log records.
        """
        url = f"postgresql+psycopg://erp_test:{self.PASSWORD}@127.0.0.1:{closed_port()}/erp_test"
        unreachable = PostgresOutboxStore(url, schema)
        caplog.set_level(logging.DEBUG)
        try:
            with pytest.raises(SEOutboxStoreError) as refused:
                unreachable.connect()
        finally:
            unreachable.close()
        everything = "\n".join(error_texts(refused.value) + [record.getMessage() for record in caplog.records])
        assert self.PASSWORD not in everything

    @pytest.mark.parametrize(
        "url",
        [
            f"postgresql+psycopg://erp_test:{PASSWORD}@host:notaport/erp_test",
            f"postgresql+psycopg://erp_test:p@ss:{PASSWORD}@host/erp_test",
        ],
    )
    def test_a_malformed_url_leaks_no_password_in_the_logs_nor_in_the_errors(
        self, url: str, schema: str, caplog: pytest.LogCaptureFixture
    ) -> None:
        """Check that a refused URL shows its password in no error and no log, so that secrets stay secret.

        Args:
            url (str): The malformed URL, with a wrong port or with a password whose ``@`` and ``:`` are not escaped.
            schema (str): The schema of the test.
            caplog (pytest.LogCaptureFixture): The captured log records.
        """
        caplog.set_level(logging.DEBUG)
        with pytest.raises(SEOutboxStoreError) as refused:
            PostgresOutboxStore(url, schema)
        everything = "\n".join(error_texts(refused.value) + [record.getMessage() for record in caplog.records])
        assert self.PASSWORD not in everything
