from __future__ import annotations

import pytest

from common_storage_lib.database.database import Database
from common_storage_lib.database.exceptions import SEDatabaseSettingsError
from erp_models.configuration.platform.database import DatabaseConfig
from tests.database.server.database_server import DatabaseServer


class TestDatabaseSyncEngine:
    """The tests of ``Database.sync_engine``, which builds the engine of the migrator."""

    @pytest.mark.parametrize(
        "url",
        ["postgresql://owner:hunter2@localhost:5432/devops", "postgresql+psycopg://owner:hunter2@localhost/devops"],
    )
    def test_a_postgresql_url_gives_a_psycopg_engine(self, url: str) -> None:
        """Check that a PostgreSQL URL, with or without the driver, gives an engine on the psycopg 3 driver.

        Args:
            url (str): The URL to give.
        """
        engine = Database.sync_engine(url, "AUTOCOMMIT")
        try:
            assert engine.url.drivername == Database.DRIVER
        finally:
            engine.dispose()

    def test_the_engine_checks_a_connection_before_it_lends_it(self) -> None:
        """Check that the pooled engine pings each connection before it lends it."""
        engine = Database.sync_engine("postgresql://owner:hunter2@localhost/devops", "AUTOCOMMIT")
        try:
            assert engine.pool._pre_ping is True
        finally:
            engine.dispose()

    def test_the_engine_hides_the_parameters_of_its_statements(self) -> None:
        """Check that the engine hides the parameters of the statements in its errors."""
        engine = Database.sync_engine("postgresql://owner:hunter2@localhost/devops", "AUTOCOMMIT")
        try:
            assert engine.hide_parameters is True
        finally:
            engine.dispose()

    def test_the_engine_does_not_prepare_the_statements(
        self, database_server: DatabaseServer, database_config: DatabaseConfig
    ) -> None:
        """Check that a connection of the engine is made with ``prepare_threshold`` at ``None``, as a pooler needs.

        Args:
            database_server (DatabaseServer): The server that holds the database.
            database_config (DatabaseConfig): The database of the test.
        """
        url = database_server.url(database_server.OWNER_USER, database_server.owner_password, database_config.name)
        engine = Database.sync_engine(url.render_as_string(hide_password=False), "AUTOCOMMIT")
        try:
            with engine.connect() as connection:
                assert connection.connection.dbapi_connection.prepare_threshold is None
        finally:
            engine.dispose()

    def test_the_isolation_level_is_the_one_given(self) -> None:
        """Check that the engine is built with the isolation level that the caller asks."""
        engine = Database.sync_engine("postgresql://owner:hunter2@localhost/devops", "AUTOCOMMIT")
        try:
            assert engine.dialect._on_connect_isolation_level == "AUTOCOMMIT"
        finally:
            engine.dispose()

    @pytest.mark.parametrize(
        "url",
        [
            "not a url with hunter2",
            "postgresql://owner:hunter2@localhost:notaport/devops",
            "sqlite:///hunter2.db",
            "mysql://owner:hunter2@localhost/devops",
            "",
        ],
    )
    def test_a_malformed_or_non_postgresql_url_is_refused_without_quoting_it(self, url: str) -> None:
        """Check that a bad URL raises ``SEDatabaseSettingsError`` whose message does not hold the URL or its secret.

        Args:
            url (str): The bad URL to give.
        """
        with pytest.raises(SEDatabaseSettingsError) as raised:
            Database.sync_engine(url, "AUTOCOMMIT")
        assert "hunter2" not in str(raised.value)
        assert not url or url not in str(raised.value)
