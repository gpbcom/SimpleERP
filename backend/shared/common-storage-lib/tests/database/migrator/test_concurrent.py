from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from typing import List

import sqlalchemy

from common_storage_lib.database.migrator import Migrator


class TestMigratorConcurrent:
    """The tests of two migrators running at once on the same empty database."""

    def apply(self, engine: sqlalchemy.Engine, migrator: Migrator) -> List[str]:
        """Run the migrator on a connection of the engine and commit.

        Args:
            engine (sqlalchemy.Engine): The engine of the database to migrate.
            migrator (Migrator): The migrator under test.

        Returns:
            List[str]: The revisions the migrator applied.
        """
        with engine.connect() as connection:
            applied = migrator.migrate(connection)
            connection.commit()
        return applied

    def test_two_migrations_at_once_apply_the_revisions_once(
        self, blank_engine: sqlalchemy.Engine, migrator: Migrator
    ) -> None:
        """Check that of two migrations run at once, exactly one applies revisions and the other applies none.

        Args:
            blank_engine (sqlalchemy.Engine): The engine of the empty database.
            migrator (Migrator): The migrator under test.
        """
        with ThreadPoolExecutor(max_workers=2) as pool:
            results = list(pool.map(lambda _: self.apply(blank_engine, migrator), range(2)))
        assert sorted(len(applied) > 0 for applied in results) == [False, True]

    def test_two_migrations_at_once_leave_the_tables_of_the_two_schemas(
        self, blank_engine: sqlalchemy.Engine, migrator: Migrator
    ) -> None:
        """Check that two migrations run at once leave at least the 31 tables of the two schemas.

        Args:
            blank_engine (sqlalchemy.Engine): The engine of the empty database.
            migrator (Migrator): The migrator under test.
        """
        with ThreadPoolExecutor(max_workers=2) as pool:
            list(pool.map(lambda _: self.apply(blank_engine, migrator), range(2)))
        with blank_engine.connect() as connection:
            tables = connection.exec_driver_sql(
                "SELECT count(*) FROM information_schema.tables "
                "WHERE table_schema IN ('devops', 'source') AND table_name <> 'alembic_version'"
            ).scalar_one()
        assert tables >= 31
