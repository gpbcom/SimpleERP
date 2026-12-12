from __future__ import annotations

import re
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Set, Tuple

from pydantic import JsonValue
from sqlalchemy import (
    CheckConstraint,
    Column,
    ForeignKeyConstraint,
    Index,
    MetaData,
    PrimaryKeyConstraint,
    Table,
    UniqueConstraint,
)
from sqlalchemy.dialects import postgresql
from sqlalchemy.sql.elements import ColumnElement, TextClause, UnaryExpression
from sqlalchemy.sql.operators import desc_op

from tests.conventions.data_model.data_model_scanner import DataModelScanner
from tests.conventions.data_model.database_table import DatabaseTable


class SqlTableScanner:
    """Compare the SQLAlchemy tables of a service with the page of its database (D596).

    Attributes:
        MODEL (str): The folder of the data model, relative to the root.
        RULES (re.Pattern[str]): The words of a ``Rule`` cell that are a constraint, in the order they are met.
        LIKES (Dict[str, str]): The regular expression of each sample after ``like``.
        COMPUTED (Dict[str, str]): The operator that reads each computed column out of its document.
        STORAGE (re.Pattern[str]): The statement that stores a column uncompressed.
        CAST (re.Pattern[str]): A type cast of a default or of a condition.
        VALUE_COLUMNS (Set[str]): The columns that make a table one typed value row of a free-form document.
        root (Path): The root of the tree.
    """

    MODEL: ClassVar[str] = "docs/specs/03-technical/data-model"
    RULES: ClassVar[re.Pattern[str]] = re.compile(
        r"(?P<each_like>each like `(?P<each_sample>[^`]+)`)"
        r"|(?P<each_empty>each not empty)"
        r"|(?P<symbols>(?P<sa>\d+) to (?P<sb>\d+) letters, digits, `\.`, `_`, `:` or `-`)"
        r"|(?P<hyphens>(?P<ha>\d+) to (?P<hb>\d+) letters, digits or hyphens)"
        r"|(?P<chars>(?P<ca>\d[\d,]*) to (?P<cb>\d[\d,]*) characters)"
        r"|(?P<between>(?P<ba>\d+) to (?P<bb>\d+))"
        r"|(?P<from_zero>from 0 to `(?P<zero_to>[^`]+)`)"
        r"|(?P<more>(?P<more_n>\d[\d.]*) or more)"
        r"|(?P<not_before>not before `(?P<before>[^`]+)`)"
        r"|(?P<not_empty>not empty)"
        r"|(?P<no_space>no space)"
        r"|(?P<one_of>one of (?P<values>(?:`[^`]*`(?:, | or )?)+))"
        r"|(?P<object>an object)"
        r"|(?P<size>(?P<mib>\d+) MiB at most)"
        r"|(?P<like>like `(?P<sample>[^`]+)`)"
        r"|(?P<capitals>two capital letters)"
        r"|(?P<set_with>set with `(?P<other>[^`]+)`)"
    )
    LIKES: ClassVar[Dict[str, str]] = {
        "3.4.0": "^[0-9]+[.][0-9]+[.][0-9]+$",
        "owner/name": "^[^/[:space:]]+/[^/[:space:]]+$",
    }
    COMPUTED: ClassVar[Dict[str, str]] = {"country": "->>", "sectors": "->"}
    STORAGE: ClassVar[re.Pattern[str]] = re.compile(r"ALTER COLUMN (\w+) SET STORAGE EXTERNAL", re.IGNORECASE)
    CAST: ClassVar[re.Pattern[str]] = re.compile(r"::[a-z ]+(\[\])?")
    VALUE_COLUMNS: ClassVar[Set[str]] = {"path", "kind", "text_value", "number_value", "boolean_value", "date_value"}

    def __init__(self, root: Path) -> None:
        """Keep the root of the repository whose pages are read.

        Args:
            root (Path): The repository root.
        """
        self.root = root

    ####################################################################################################################
    # Internal Helpers Methods
    ####################################################################################################################

    def _squeeze(self, text: str) -> str:
        """Collapse the white space of a SQL text.

        Args:
            text (str): The SQL text.

        Returns:
            str: The text on one line, with single spaces.
        """
        return re.sub(r"\s+", " ", text).strip()

    def _condition(self, text: str) -> str:
        """Normalise a condition or a default, to compare two writings of it.

        Args:
            text (str): The SQL text.

        Returns:
            str: The text in lower case, without casts, outer parentheses or extra spaces.
        """
        squeezed = self.CAST.sub("", self._squeeze(text)).lower()
        while squeezed.startswith("(") and squeezed.endswith(")") and squeezed.count("(") == squeezed.count(")"):
            squeezed = squeezed[1:-1].strip()
        return squeezed

    def _type_of(self, written: str) -> str:
        """Normalise a type, as the page or the dialect writes it.

        Args:
            written (str): The type.

        Returns:
            str: The type in lower case, without spaces, ``timestamptz`` for a time stamp with a time zone.
        """
        squeezed = written.lower().replace(" ", "")
        return "timestamptz" if squeezed == "timestampwithtimezone" else squeezed

    def _rule_sql(self, column: str, rule: str) -> str:
        """Write the constraint that a ``Rule`` cell asks for.

        Args:
            column (str): The column.
            rule (str): The cell, as written.

        Returns:
            str: The rules joined by ``AND`` in the order of the page, empty when the cell is no constraint.
        """
        parts = [self._one_rule(column, found) for found in self.RULES.finditer(rule.split(": ")[0])]
        return " AND ".join(part for part in parts if part)

    def _one_rule(self, c: str, found: re.Match[str]) -> str:
        """Write the SQL of one rule.

        Args:
            c (str): The column.
            found (re.Match[str]): The words of the rule.

        Returns:
            str: The SQL.
        """
        text = {key: value or "" for key, value in found.groupdict().items()}
        match found.lastgroup:
            case "more":
                return f"{c} >= {text['more_n']}"
            case "between":
                return f"{c} BETWEEN {text['ba']} AND {text['bb']}"
            case "chars":
                return f"char_length({c}) BETWEEN {text['ca'].replace(',', '')} AND {text['cb'].replace(',', '')}"
            case "from_zero":
                return f"{c} BETWEEN 0 AND {text['zero_to']}"
            case "not_before":
                return f"{c} >= {text['before']}"
            case "not_empty":
                return f"char_length({c}) >= 1"
            case "no_space":
                return f"{c} !~ '[[:space:]]'"
            case "one_of":
                values = re.findall(r"`([^`]*)`", text["values"])
                return f"{c} IN ({', '.join(repr(value) for value in values)})"
            case "object":
                return f"jsonb_typeof({c}) = 'object'"
            case "size":
                return f"octet_length({c}) <= {int(text['mib']) * 1048576}"
            case "like":
                return f"{c} ~ '{self.LIKES.get(text['sample'], '?')}'"
            case "capitals":
                return f"{c} ~ '^[A-Z]{{2}}$'"
            case "set_with":
                return f"({c} IS NULL) = ({text['other']} IS NULL)"
            case "symbols":
                return f"{c} ~ '^[A-Za-z0-9._:-]{{{text['sa']},{text['sb']}}}$'"
            case "hyphens":
                return f"{c} ~ '^[A-Za-z0-9-]{{{text['ha']},{text['hb']}}}$'"
            case "each_empty":
                return f"array_position({c}, NULL) IS NULL AND array_position({c}, '') IS NULL"
            case "each_like":
                letters, digits = re.findall(r"([A-Za-z]+)(\d+)", text["each_sample"])[0]
                one = f"{letters}[0-9]{{{len(digits)}}}"
                return f"array_position({c}, NULL) IS NULL AND array_to_string({c}, ',') ~ '^({one}(,{one})*)?$'"
            case _:
                return ""

    def _expected_checks(self, table: DatabaseTable) -> Dict[str, str]:
        """Write the constraints a table's page asks for.

        Args:
            table (DatabaseTable): The table of the page.

        Returns:
            Dict[str, str]: The SQL of each constraint, by its name ``<table>_<column>_check``.
        """
        short = table.name.split(".")[1]
        checks = {f"{short}_{column}_check": self._rule_sql(column, rule) for column, rule in table.rules.items()}
        return {name: sql for name, sql in checks.items() if sql}

    def _expected_default(self, rule: str) -> Optional[str]:
        """Read the default value a ``Rule`` cell gives.

        Args:
            rule (str): The cell, as written.

        Returns:
            Optional[str]: The default as SQL, ``None`` when the cell gives none.
        """
        found = re.search(r"default `([^`]*)`", rule)
        if not found:
            return None
        value = found.group(1)
        plain = re.fullmatch(r"-?\d+(\.\d+)?|true|false|[a-z0-9_]+\(\)", value)
        return value if plain else f"'{value}'"

    def _default_of(self, column: Column[JsonValue]) -> Optional[str]:
        """Read the server default of a column.

        Args:
            column (Column[JsonValue]): The column.

        Returns:
            Optional[str]: The default as SQL, ``None`` when it has none.
        """
        argument = getattr(column.server_default, "arg", None)
        if argument is None:
            return None
        return str(argument.text) if isinstance(argument, TextClause) else str(argument)

    def _stored_uncompressed(self, table: Table) -> Set[str]:
        """List the columns that a table's after-create statements store uncompressed.

        Args:
            table (Table): The table.

        Returns:
            Set[str]: The names of the columns.
        """
        statements = [str(getattr(listener, "statement", "")) for listener in table.dispatch.after_create]
        return {name for statement in statements for name in self.STORAGE.findall(statement)}

    def _where_of(self, index: Index) -> str:
        """Read the condition of an index.

        Args:
            index (Index): The index.

        Returns:
            str: The normalised condition, empty when the index has none.
        """
        where = index.dialect_options["postgresql"]["where"]
        if where is None:
            return ""
        compiled = where.compile(dialect=postgresql.dialect(), compile_kwargs={"literal_binds": True})
        return self._condition(str(compiled))

    def _expected_keys(self, table: DatabaseTable) -> Set[Tuple[str, ...]]:
        """Describe the keys and indexes of a table's page, in the form of ``_code_keys``.

        Args:
            table (DatabaseTable): The table of the page.

        Returns:
            Set[Tuple[str, ...]]: One tuple per key: its kind, its condition or target, and its columns.
        """
        keys: Set[Tuple[str, ...]] = set()
        for (described, _, _), cell in zip(table.keys, table.cells, strict=True):
            columns = [
                name + (" desc" if order else "") for name, order in re.findall(r"`([^`]+)`( descending)?", cell)
            ]
            where = self._condition("".join(re.findall(r"where `([^`]+)`", described)))
            if described.startswith("primary key"):
                keys.add(("primary key", "", *columns))
            elif described.startswith("foreign key"):
                target = re.findall(r"`([^`]+)`", described)[0]
                action = "CASCADE" if "deleted with it" in described else ""
                keys.add(("foreign key", f"{target} {action}".strip(), *columns))
            elif described.startswith("unique"):
                keys.add(("unique", where, *columns))
            else:
                keys.add(("index", where, *columns))
        return keys

    def _code_keys(self, table: Table) -> Set[Tuple[str, ...]]:
        """Describe the keys and indexes of a table of the code.

        Args:
            table (Table): The table.

        Returns:
            Set[Tuple[str, ...]]: One tuple per key, in the form of ``_expected_keys``.
        """
        keys: Set[Tuple[str, ...]] = set()
        for constraint in table.constraints:
            names = [column.name for column in getattr(constraint, "columns", [])]
            if isinstance(constraint, PrimaryKeyConstraint):
                keys.add(("primary key", "", *names))
            elif isinstance(constraint, UniqueConstraint):
                keys.add(("unique", "", *names))
            elif isinstance(constraint, ForeignKeyConstraint):
                action = constraint.ondelete or ""
                keys.add(("foreign key", f"{constraint.referred_table.fullname} {action}".strip(), *names))
        for index in table.indexes:
            names = [self._index_column(expression) for expression in index.expressions]
            keys.add(("unique" if index.unique else "index", self._where_of(index), *names))
        return keys

    def _index_column(self, expression: ColumnElement[JsonValue]) -> str:
        """Name one column of an index, followed by ``desc`` when it is read in descending order.

        Args:
            expression (ColumnElement[JsonValue]): The expression the index holds.

        Returns:
            str: The name of the column.
        """
        if isinstance(expression, UnaryExpression) and expression.modifier is desc_op:
            return f"{getattr(expression.element, 'name', str(expression.element))} desc"
        return str(getattr(expression, "name", expression))

    def _column_differences(self, page: DatabaseTable, table: Table) -> List[str]:
        """Compare the columns of one table with its page.

        Args:
            page (DatabaseTable): The table of the page.
            table (Table): The table of the code.

        Returns:
            List[str]: One message per difference.
        """
        found: List[str] = []
        name = table.fullname
        found += [
            f"{name}.{column}: the page has it and the code does not"
            for column in page.columns
            if column not in table.c
        ]
        found += [
            f"{name}.{column}: the code has it and the page does not"
            for column in table.c.keys()  # noqa: SIM118
            if column not in page.columns
        ]
        stored = self._stored_uncompressed(table)
        for column, written in page.columns.items():
            if column not in table.c:
                continue
            code = table.c[column]
            rule = page.rules.get(column, "")
            built = self._type_of(code.type.compile(dialect=postgresql.dialect()))
            if built != self._type_of(written):
                found.append(f"{name}.{column}: the type is {built}, the page says {written}")
            if code.nullable != (page.empty.get(column) == "yes"):
                found.append(f"{name}.{column}: the emptiness is not the page's")
            expected, actual = self._expected_default(rule), self._default_of(code)
            if (expected is None) != (actual is None) or (
                expected is not None and actual is not None and self._condition(expected) != self._condition(actual)
            ):
                found.append(f"{name}.{column}: the default is {actual}, the page says {expected}")
            found += self._computed_differences(name, column, rule, code)
            if ("stored uncompressed" in rule) != (column in stored):
                found.append(f"{name}.{column}: the storage is not the page's")
        return found

    def _computed_differences(self, table: str, column: str, rule: str, code: Column[JsonValue]) -> List[str]:
        """Compare a column's generated expression with its page.

        Args:
            table (str): The table, with its schema.
            column (str): The column.
            rule (str): The ``Rule`` cell, as written.
            code (Column[JsonValue]): The column of the code.

        Returns:
            List[str]: One message when they differ.
        """
        source = re.search(r"computed from `([^`]+)` and stored", rule)
        computed = code.computed
        if not source:
            return [f"{table}.{column}: computed in the code, not on the page"] if computed is not None else []
        expected = f"{source.group(1)} {self.COMPUTED.get(column, '?')} '{column}'"
        if computed is None or not computed.persisted or self._condition(str(computed.sqltext)) != expected:
            return [f"{table}.{column}: not computed from {source.group(1)} and stored, as the page says"]
        return []

    def _check_differences(self, page: DatabaseTable, table: Table) -> List[str]:
        """Compare the check constraints of one table with its page.

        Args:
            page (DatabaseTable): The table of the page.
            table (Table): The table of the code.

        Returns:
            List[str]: One message per difference.

        Notes:
            - A table built from ``ValueColumns`` also holds its ``<table>_value_check`` constraint, which the page
              does not list: the column of the kind is set and the others are not.
        """
        expected = self._expected_checks(page)
        actual = {
            str(constraint.name): self._squeeze(str(constraint.sqltext))
            for constraint in table.constraints
            if isinstance(constraint, CheckConstraint)
        }
        if set(table.c.keys()) >= self.VALUE_COLUMNS:
            actual.pop(f"{table.name}_value_check", None)
        found = [f"{table.fullname}: the check {name} is missing" for name in sorted(set(expected) - set(actual))]
        found += [
            f"{table.fullname}: the check {name} is not on the page" for name in sorted(set(actual) - set(expected))
        ]
        found += [
            f"{table.fullname}: the check {name} is {actual[name]!r}, the page says {expected[name]!r}"
            for name in sorted(set(expected) & set(actual))
            if self._squeeze(expected[name]) != actual[name]
        ]
        return found

    ####################################################################################################################
    # Publicly Exposed Methods
    ####################################################################################################################

    def differences(self, metadata: MetaData, page: str) -> List[str]:
        """Find what the tables of the code do not say that one page of the data model says.

        Args:
            metadata (MetaData): The tables of a service.
            page (str): The file name of the page, in the data model folder.

        Returns:
            List[str]: One message per difference, empty when they are equal. The tables of a ticket none of whose
                tables is in the code are left out.
        """
        tables = {
            name: table
            for name, table in DataModelScanner(self.root).tables().items()
            if table.page.endswith(f"/{page}")
        }
        built = {table.built_by for name, table in tables.items() if name in metadata.tables}
        found: List[str] = []
        for name, described in sorted(tables.items()):
            if described.built_by not in built:
                continue
            if name not in metadata.tables:
                found.append(f"{name}: the page has it and the code does not")
                continue
            table = metadata.tables[name]
            found += self._column_differences(described, table)
            found += self._check_differences(described, table)
            expected, actual = self._expected_keys(described), self._code_keys(table)
            found += [f"{name}: the page has the key {key} and the code does not" for key in sorted(expected - actual)]
            found += [f"{name}: the code has the key {key} and the page does not" for key in sorted(actual - expected)]
        found += [
            f"{name}: the code has it and the page does not" for name in sorted(set(metadata.tables) - set(tables))
        ]
        return found
