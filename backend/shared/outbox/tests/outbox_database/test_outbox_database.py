from __future__ import annotations

from typing import Set

import sqlalchemy

from backend.shared.outbox.tests.outbox_database.outbox_database import OutboxDatabase
from backend.shared.outbox.tests.statement_recorder.statement_recorder import StatementRecorder
from erp_lifecycle.runnables.runnable import Runnable


class TestOutboxDatabase:
    """The tests of ``OutboxDatabase``, the PostgreSQL server of the outbox tests, and of the statement recorder."""

    def schemas(self, database: OutboxDatabase) -> Set[str]:
        """List the schemas of a database.

        Args:
            database (OutboxDatabase): The running database.

        Returns:
            Set[str]: The names of its schemas.
        """
        engine = sqlalchemy.create_engine(database.url)
        try:
            with engine.connect() as connection:
                return {
                    row[0] for row in connection.exec_driver_sql("select schema_name from information_schema.schemata")
                }
        finally:
            engine.dispose()

    def test_the_database_is_a_runnable(self) -> None:
        """Check that the database is a ``Runnable``, so it follows the initialise, run and close lifecycle."""
        assert issubclass(OutboxDatabase, Runnable)

    def test_the_server_answers_select_one(self, outbox_database: OutboxDatabase) -> None:
        """Check that the server accepts a connection on its URL and answers a query, so it is really started.

        Args:
            outbox_database (OutboxDatabase): The running database.
        """
        engine = sqlalchemy.create_engine(outbox_database.url)
        try:
            with engine.connect() as connection:
                assert connection.execute(sqlalchemy.text("select 1")).scalar_one() == 1
        finally:
            engine.dispose()

    def test_two_schemas_have_two_names(self, outbox_database: OutboxDatabase) -> None:
        """Check that two created schemas have different names and both exist, so that tests never share a schema.

        Args:
            outbox_database (OutboxDatabase): The running database.
        """
        first = outbox_database.create_schema()
        second = outbox_database.create_schema()
        try:
            assert first != second
            assert {first, second} <= self.schemas(outbox_database)
        finally:
            outbox_database.drop_schema(first)
            outbox_database.drop_schema(second)

    def test_a_dropped_schema_is_gone(self, outbox_database: OutboxDatabase) -> None:
        """Check that a dropped schema no longer exists, so that a test leaves nothing behind.

        Args:
            outbox_database (OutboxDatabase): The running database.
        """
        name = outbox_database.create_schema()
        outbox_database.drop_schema(name)
        assert name not in self.schemas(outbox_database)

    def test_closing_twice_is_safe(self) -> None:
        """Check that closing a database twice raises nothing and leaves its URL empty."""
        database = OutboxDatabase()
        database.initialize()
        database.close()
        database.close()
        assert database.url == ""

    def test_closing_before_initialize_is_safe(self) -> None:
        """Check that closing a database that was never started raises nothing."""
        OutboxDatabase().close()

    def test_the_recorder_keeps_the_statements_until_detach(self, outbox_database: OutboxDatabase) -> None:
        """Check that the recorder keeps the statements of its engine, explains one, and records nothing once detached.

        Args:
            outbox_database (OutboxDatabase): The running database.
        """
        engine = sqlalchemy.create_engine(outbox_database.url)
        recorder = StatementRecorder()
        try:
            recorder.attach(engine)
            with engine.connect() as connection:
                connection.execute(sqlalchemy.text("select 1"))
                connection.execute(sqlalchemy.text("select :value"), {"value": 2})
            assert recorder.statements == ["select 1", "select %(value)s"]
            with engine.connect() as connection:
                assert "Result" in recorder.explain(connection, 0)
            recorder.statements.clear()
            recorder.detach()
            with engine.connect() as connection:
                connection.execute(sqlalchemy.text("select 3"))
            assert recorder.statements == []
        finally:
            engine.dispose()
