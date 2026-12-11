from __future__ import annotations

from tests.conventions.helpers import ROOT
from tests.conventions.sql_queries.sql_query_scanner import SqlQueryScanner


class TestSqlQueries:
    """The tests that the repositories of the repository tree keep to the SQL rules of D596 and D593."""

    def test_no_repository_writes_sql_text(self) -> None:
        """Check that the scanner finds no SQL text in any repository."""
        assert SqlQueryScanner(ROOT).sql_texts() == []

    def test_every_list_of_rows_a_repository_returns_is_bounded(self) -> None:
        """Check that the scanner finds no repository method that returns an unbounded list of rows."""
        assert SqlQueryScanner(ROOT).lists_without_limit() == []

    def test_no_repository_reads_the_tables_of_another_service(self) -> None:
        """Check that the scanner finds no import of another service's tables and no table built in a repository."""
        assert SqlQueryScanner(ROOT).tables_of_other_services() == []
