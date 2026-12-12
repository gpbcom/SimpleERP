from __future__ import annotations

from typing import Dict, List, Type

from pydantic import JsonValue
from sqlalchemy import CheckConstraint, UniqueConstraint
from sqlalchemy.dialects import postgresql

from common_storage_lib.tables.base.table import TableBase


class TableShape:
    """Read the declaration of a table from ``TableBase.metadata``, without a database."""

    def read(self, table: Type[TableBase]) -> Dict[str, JsonValue]:
        """Describe one table.

        Args:
            table (Type[TableBase]): The table class.

        Returns:
            Dict[str, JsonValue]: Its ``name``, its ``schema``, its ``columns`` (type, then ``NOT NULL`` when the
            column is not nullable), its ``primary_key``, its ``foreign_keys`` (columns, target and ``ON DELETE``
            action), its ``checks`` (name to condition), its ``uniques`` (name to columns) and its ``indexes``
            (name to columns).
        """
        declared = table.__table__
        dialect = postgresql.dialect()
        columns: Dict[str, JsonValue] = {
            column.name: column.type.compile(dialect=dialect) + ("" if column.nullable else " NOT NULL")
            for column in declared.columns
        }
        foreign_keys: List[JsonValue] = sorted(
            f"({','.join(column.name for column in key.columns)}) -> "
            f"{key.referred_table.fullname}({','.join(element.column.name for element in key.elements)}) "
            f"ON DELETE {key.ondelete}"
            for key in declared.foreign_key_constraints
        )
        checks: Dict[str, JsonValue] = {
            str(constraint.name): " ".join(str(constraint.sqltext).split())
            for constraint in declared.constraints
            if isinstance(constraint, CheckConstraint)
        }
        uniques: Dict[str, JsonValue] = {
            str(constraint.name): [column.name for column in constraint.columns]
            for constraint in declared.constraints
            if isinstance(constraint, UniqueConstraint)
        }
        indexes: Dict[str, JsonValue] = {
            str(index.name): [column.name for column in index.columns] for index in declared.indexes
        }
        return {
            "name": declared.name,
            "schema": declared.schema,
            "columns": columns,
            "primary_key": [column.name for column in declared.primary_key.columns],
            "foreign_keys": foreign_keys,
            "checks": checks,
            "uniques": uniques,
            "indexes": indexes,
        }
