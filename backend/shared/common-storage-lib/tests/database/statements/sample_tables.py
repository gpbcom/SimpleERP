from __future__ import annotations

from typing import ClassVar, List, Type

import sqlalchemy

from common_storage_lib.tables.base.table import TableBase


class SampleTables:
    """Two throw-away table classes of the library's base, ``author`` and ``book``, in their own ``sample`` schema.

    Attributes:
        SCHEMA (str): The schema of the two tables, which no migration creates.
        author (Type[TableBase]): The table class of the authors: a generated ``id``, a ``name`` and a ``created_at``
            that the server fills.
        book (Type[TableBase]): The table class of the books: a generated ``id``, an ``author_id`` and a ``title``.

    Notes:
        - The classes are built once, in a function, and their tables are removed from the metadata of the library by
          ``forget``, so that no other test sees them in ``TableBase.metadata``.
    """

    SCHEMA: ClassVar[str] = "sample"

    def __init__(self) -> None:
        """Build the two table classes and add their tables to the metadata of the library."""
        self.author: Type[TableBase] = type(
            "SampleAuthor",
            (TableBase,),
            {
                "__tablename__": "sample_author",
                "__table_args__": {"schema": self.SCHEMA},
                "id": sqlalchemy.Column(sqlalchemy.Integer, sqlalchemy.Identity(), primary_key=True),
                "name": sqlalchemy.Column(sqlalchemy.Text, nullable=False),
                "created_at": sqlalchemy.Column(
                    sqlalchemy.DateTime(timezone=True), nullable=True, server_default=sqlalchemy.func.now()
                ),
            },
        )
        self.book: Type[TableBase] = type(
            "SampleBook",
            (TableBase,),
            {
                "__tablename__": "sample_book",
                "__table_args__": {"schema": self.SCHEMA},
                "id": sqlalchemy.Column(sqlalchemy.Integer, sqlalchemy.Identity(), primary_key=True),
                "author_id": sqlalchemy.Column(sqlalchemy.Integer, nullable=False),
                "title": sqlalchemy.Column(sqlalchemy.Text, nullable=False),
            },
        )

    def tables(self) -> List[sqlalchemy.Table]:
        """Give the two tables, in the order they are created.

        Returns:
            List[sqlalchemy.Table]: The author table, then the book table.
        """
        return [self.author.__table__, self.book.__table__]  # type: ignore[list-item]

    def create(self, engine: sqlalchemy.Engine, service_user: str) -> None:
        """Create the schema and the two tables as the owner, and let the service user read and write them.

        Args:
            engine (sqlalchemy.Engine): The engine of the owner on the database of the test.
            service_user (str): The user the service runs its queries as.
        """
        with engine.begin() as connection:
            connection.exec_driver_sql(f'CREATE SCHEMA "{self.SCHEMA}"')
            for table in self.tables():
                table.create(connection)
            connection.exec_driver_sql(f'GRANT USAGE ON SCHEMA "{self.SCHEMA}" TO "{service_user}"')
            connection.exec_driver_sql(
                f'GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA "{self.SCHEMA}" TO "{service_user}"'
            )
            connection.exec_driver_sql(f'GRANT USAGE ON ALL SEQUENCES IN SCHEMA "{self.SCHEMA}" TO "{service_user}"')

    def forget(self) -> None:
        """Remove the two tables from the metadata of the library."""
        for table in self.tables():
            TableBase.metadata.remove(table)
