from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict, List

import pytest

from tests.conventions.sql_queries.sql_query_scanner import SqlQueryScanner


class TestSqlQueryScanner:
    """The tests of the scanner that finds forbidden queries in the repositories, on small trees written for each case.

    Attributes:
        PACKAGE (str): The package folder of the demo service.
        REPOSITORY (str): The path of the repository file of the demo service.
    """

    PACKAGE: ClassVar[str] = "backend/demo/src/erp_demo"
    REPOSITORY: ClassVar[str] = f"{PACKAGE}/storage/orders/order.py"

    def write(self, root: Path, files: Dict[str, str]) -> Path:
        """Write the files of a demo tree, with the marks of a root and of a service, below a folder.

        Args:
            root (Path): The folder that receives the tree.
            files (Dict[str, str]): The text of each file, by path below the root.

        Returns:
            Path: The root, once the files are written.
        """
        base = {"pyproject.toml": "[tool.ruff]\n", "backend/demo/Dockerfile": "FROM scratch\n"}
        for name, text in {**base, **files}.items():
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text(text, encoding="utf-8")
        return root

    def repository(self, body: str) -> str:
        """Build the source of a repository class whose body is the given methods.

        Args:
            body (str): The methods, written without the indent of the class.

        Returns:
            str: The source of a file that holds ``OrderRepository``.
        """
        return (
            "from __future__ import annotations\n\n"
            "from typing import List\n\n"
            "from sqlalchemy import select, text\n\n\n"
            "class OrderRepository(SqlRepository):\n" + "".join(f"    {line}\n" for line in body.splitlines())
        )

    def places(self, found: List[str]) -> List[str]:
        """Keep the place of each finding, which is the text before its first space.

        Args:
            found (List[str]): The findings of the scanner.

        Returns:
            List[str]: The ``<path>:<line>`` of each finding.
        """
        return [item.split(" ", 1)[0] for item in found]

    def lines_method(self, note: str, query: str) -> str:
        """Build a method that lists lines, documented with a note about its unbounded list.

        Args:
            note (str): The line of the ``Notes`` section.
            query (str): The SQLAlchemy query that the method runs.

        Returns:
            str: The source of the method.
        """
        return (
            "def list_lines(self) -> List[LineRecord]:\n"
            '    """List lines.\n'
            "\n"
            "    Notes:\n"
            f"        - {note}\n"
            '    """\n'
            f"    return self.session.execute({query}).scalars().all()"
        )

    @pytest.mark.parametrize(
        "call",
        [
            "text('select 1')",
            "literal_column('1')",
            "self.session.exec_driver_sql('select 1')",
            "self.session.execute('select 1')",
        ],
    )
    def test_a_sql_text_in_a_repository_is_reported(self, tmp_path: Path, call: str) -> None:
        """Check that each call that sends SQL text is reported, at the line of the call.

        Args:
            tmp_path (Path): The temporary folder that holds the tree under test.
            call (str): The call that is written in the repository.
        """
        source = self.repository(f"def read(self) -> int:\n    return {call}")
        root = self.write(tmp_path, {self.REPOSITORY: source})
        assert self.places(SqlQueryScanner(root).sql_texts()) == [f"{self.REPOSITORY}:10"]

    def test_a_statement_built_with_the_expression_language_passes(self, tmp_path: Path) -> None:
        """Check that a statement built with ``select`` is not reported as SQL text.
        Args:
            tmp_path (Path): The temporary folder that holds the tree under test.
        """
        source = self.repository("def read(self) -> int:\n    return self.session.execute(select(1))")
        root = self.write(tmp_path, {self.REPOSITORY: source})
        assert SqlQueryScanner(root).sql_texts() == []

    @pytest.mark.parametrize("folder", ["tables", "migrations"])
    def test_a_sql_text_in_tables_or_migrations_passes(self, tmp_path: Path, folder: str) -> None:
        """Check that SQL text in the tables folder and in the migrations folder is not reported.

        Args:
            tmp_path (Path): The temporary folder that holds the tree under test.
            folder (str): The sub-folder of the storage layer that holds the text.
        """
        source = "from sqlalchemy import text\n\nx = text('select 1')\n"
        root = self.write(tmp_path, {f"{self.PACKAGE}/storage/{folder}/first.py": source})
        assert SqlQueryScanner(root).sql_texts() == []

    def test_a_list_of_rows_without_limit_is_reported(self, tmp_path: Path) -> None:
        """Check that a method that returns every selected row, with no limit, is reported in the repository file.
        Args:
            tmp_path (Path): The temporary folder that holds the tree under test.
        """
        source = self.repository(
            "def list_all(self) -> List[OrderRecord]:\n"
            "    return self.session.execute(select(OrderTable)).scalars().all()"
        )
        root = self.write(tmp_path, {self.REPOSITORY: source})
        found = self.places(SqlQueryScanner(root).lists_without_limit())
        assert len(found) == 1
        assert found[0].startswith(f"{self.REPOSITORY}:")

    def test_a_list_of_rows_with_limit_passes(self, tmp_path: Path) -> None:
        """Check that a method whose query has a ``limit`` is not reported.
        Args:
            tmp_path (Path): The temporary folder that holds the tree under test.
        """
        source = self.repository(
            "def list_all(self) -> List[OrderRecord]:\n"
            "    return self.session.execute(select(OrderTable).limit(50)).scalars().all()"
        )
        root = self.write(tmp_path, {self.REPOSITORY: source})
        assert SqlQueryScanner(root).lists_without_limit() == []

    def test_a_limit_in_a_private_helper_the_method_calls_passes(self, tmp_path: Path) -> None:
        """Check that a ``limit`` that a private helper applies counts for the public method that calls it.
        Args:
            tmp_path (Path): The temporary folder that holds the tree under test.
        """
        source = self.repository(
            "def _page(self) -> List[OrderRecord]:\n"
            "    return self.session.execute(select(OrderTable).limit(50)).scalars().all()\n"
            "\n"
            "def list_all(self) -> List[OrderRecord]:\n"
            "    return self._page()"
        )
        root = self.write(tmp_path, {self.REPOSITORY: source})
        assert SqlQueryScanner(root).lists_without_limit() == []

    @pytest.mark.parametrize(
        ("note", "query"),
        [
            ("Rows of one parent: the order.", "select(LineTable).where(LineTable.order_id == 1)"),
            ("Rows of the keys given: the ids.", "select(LineTable).where(LineTable.id.in_(ids))"),
            ("Aggregated rows: the month.", "select(LineTable.month).group_by(LineTable.month)"),
        ],
    )
    def test_a_documented_unbounded_list_passes(self, tmp_path: Path, note: str, query: str) -> None:
        """Check that a list that its notes document, with the matching ``where`` or ``group_by``, is not reported.

        Args:
            tmp_path (Path): The temporary folder that holds the tree under test.
            note (str): The line of the ``Notes`` section that documents the list.
            query (str): The SQLAlchemy query that the method runs.
        """
        source = self.repository(self.lines_method(note, query))
        root = self.write(tmp_path, {self.REPOSITORY: source})
        assert SqlQueryScanner(root).lists_without_limit() == []

    @pytest.mark.parametrize(
        ("note", "query"),
        [
            ("Rows of one parent: the order.", "select(LineTable)"),
            ("Rows of the keys given: the ids.", "select(LineTable)"),
            ("Aggregated rows: the month.", "select(LineTable.month)"),
        ],
    )
    def test_a_documented_list_without_its_where_or_group_by_is_reported(
        self, tmp_path: Path, note: str, query: str
    ) -> None:
        """Check that a documented list whose query lacks the ``where`` or ``group_by`` that its note names is reported.

        Args:
            tmp_path (Path): The temporary folder that holds the tree under test.
            note (str): The line of the ``Notes`` section that documents the list.
            query (str): The SQLAlchemy query that the method runs.
        """
        source = self.repository(self.lines_method(note, query))
        root = self.write(tmp_path, {self.REPOSITORY: source})
        found = self.places(SqlQueryScanner(root).lists_without_limit())
        assert len(found) == 1
        assert found[0].startswith(f"{self.REPOSITORY}:")

    def test_a_list_that_comes_from_the_argument_passes(self, tmp_path: Path) -> None:
        """Check that a method that returns the list it was given, and selects no row, is not reported.
        Args:
            tmp_path (Path): The temporary folder that holds the tree under test.
        """
        source = self.repository(
            "def insert_many(self, records: List[OrderRecord]) -> List[OrderRecord]:\n"
            "    self.session.add_all(records)\n"
            "    return records"
        )
        root = self.write(tmp_path, {self.REPOSITORY: source})
        assert SqlQueryScanner(root).lists_without_limit() == []

    def test_an_import_of_the_tables_of_another_service_is_reported(self, tmp_path: Path) -> None:
        """Check that an import from the tables of another service is reported at its line.
        Args:
            tmp_path (Path): The temporary folder that holds the tree under test.
        """
        source = "from erp_other.storage.tables.invoice import InvoiceTable\n"
        root = self.write(tmp_path, {self.REPOSITORY: source})
        assert self.places(SqlQueryScanner(root).tables_of_other_services()) == [f"{self.REPOSITORY}:1"]

    def test_an_import_of_its_own_tables_passes(self, tmp_path: Path) -> None:
        """Check that an import from the tables of the same service is not reported.
        Args:
            tmp_path (Path): The temporary folder that holds the tree under test.
        """
        source = "from erp_demo.storage.tables.order import OrderTable\n"
        root = self.write(tmp_path, {self.REPOSITORY: source})
        assert SqlQueryScanner(root).tables_of_other_services() == []

    def test_a_table_built_in_a_repository_is_reported(self, tmp_path: Path) -> None:
        """Check that a ``Table`` built in a repository method is reported at its line.
        Args:
            tmp_path (Path): The temporary folder that holds the tree under test.
        """
        source = self.repository("def read(self) -> int:\n    return Table('orders', metadata)")
        root = self.write(tmp_path, {self.REPOSITORY: source})
        assert self.places(SqlQueryScanner(root).tables_of_other_services()) == [f"{self.REPOSITORY}:10"]

    def test_a_table_built_in_the_tables_folder_passes(self, tmp_path: Path) -> None:
        """Check that a ``Table`` built in the tables folder is not reported.
        Args:
            tmp_path (Path): The temporary folder that holds the tree under test.
        """
        source = "orders = Table('orders', metadata)\n"
        root = self.write(tmp_path, {f"{self.PACKAGE}/storage/tables/order.py": source})
        assert SqlQueryScanner(root).tables_of_other_services() == []

    def test_a_tree_without_a_service_is_clean(self, tmp_path: Path) -> None:
        """Check that a folder that holds no service gives no SQL text.
        Args:
            tmp_path (Path): The temporary folder that holds the tree under test.
        """
        assert SqlQueryScanner(tmp_path).sql_texts() == []
