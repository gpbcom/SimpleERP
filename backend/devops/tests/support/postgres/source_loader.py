from __future__ import annotations

import json
from pathlib import Path
from typing import List

import sqlalchemy

from tests.support.postgres.postgres_server import PostgresServer


class SourceLoader:
    """Load the JSON files of the fixtures into ``source.company_source`` with the loader's user."""

    def __init__(self, server: PostgresServer, database: str) -> None:
        """Keep the server and the database that the sources are loaded into.

        Args:
            server (PostgresServer): The server of the test.
            database (str): The name of the database.
        """
        self.server = server
        self.database = database

    def load(self, files: List[Path]) -> None:
        """Add one row per file, keyed by the ``company_id`` the document holds.

        Args:
            files (List[Path]): The JSON files of the fixtures.
        """
        engine = self.server.loader_engine(self.database)
        try:
            with engine.begin() as connection:
                for path in files:
                    text = path.read_text(encoding="utf-8")
                    connection.execute(
                        sqlalchemy.text(
                            "INSERT INTO source.company_source (company_id, document) "
                            "VALUES (:company_id, CAST(:document AS jsonb))"
                        ),
                        {"company_id": json.loads(text)["company_id"], "document": text},
                    )
        finally:
            engine.dispose()
