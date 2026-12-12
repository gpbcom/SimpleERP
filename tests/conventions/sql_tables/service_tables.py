from __future__ import annotations

import pkgutil
from importlib import import_module
from pathlib import Path
from typing import ClassVar, Dict, List

import yaml
from sqlalchemy import MetaData, Table, event

from tests.conventions.helpers import STORAGE_IMPORTERS_FILE, STORAGE_LIBRARY_PACKAGE


class ServiceTables:
    """Read the SQLAlchemy tables of ``common-storage-lib``, schema by schema.

    Attributes:
        TABLES (str): The package of the tables, below the library package.
        BASE (str): The module of the ``TableBase``, below the library package.
        DATABASES (Dict[str, List[str]]): The schemas that the migrations of each database create.
        root (Path): The root of the tree.
    """

    TABLES: ClassVar[str] = "tables"
    BASE: ClassVar[str] = "tables.base.table"
    DATABASES: ClassVar[Dict[str, List[str]]] = {"devops": ["devops", "source"]}

    def __init__(self, root: Path) -> None:
        """Keep the root of the tree to read.

        Args:
            root (Path): The root of the tree.
        """
        self.root = root

    ####################################################################################################################
    # Internal Helpers Methods
    ####################################################################################################################

    def _copy(self, table: Table, metadata: MetaData) -> None:
        """Copy one table into a metadata, with its after-create statements, which ``to_metadata`` drops.

        Args:
            table (Table): The table to copy.
            metadata (MetaData): The metadata that receives the copy.
        """
        copied = table.to_metadata(metadata)
        for listener in table.dispatch.after_create:
            event.listen(copied, "after_create", listener)

    ####################################################################################################################
    # Publicly Exposed Methods
    ####################################################################################################################

    def schemas(self) -> List[str]:
        """List the schemas that the importers file of the library names.

        Returns:
            List[str]: The schemas, sorted.
        """
        text = (self.root / STORAGE_IMPORTERS_FILE).read_text(encoding="utf-8")
        return sorted(yaml.safe_load(text) or {})

    def database_schemas(self, database: str) -> List[str]:
        """List the schemas that the migrations of one database create.

        Args:
            database (str): The database, such as ``devops``.

        Returns:
            List[str]: The schemas, such as ``["devops", "source"]``.
        """
        return list(self.DATABASES[database])

    def metadata(self, schema: str) -> MetaData:
        """Import every module of ``common_storage_lib.tables.<schema>`` and copy the tables of that schema only.

        Args:
            schema (str): The schema, such as ``devops``.

        Returns:
            MetaData: A new metadata that holds a copy of each ``TableBase`` table of the schema.
        """
        tables = import_module(f"{STORAGE_LIBRARY_PACKAGE}.{self.TABLES}.{schema}")
        for module in pkgutil.walk_packages(tables.__path__, prefix=f"{tables.__name__}."):
            import_module(module.name)
        base = import_module(f"{STORAGE_LIBRARY_PACKAGE}.{self.BASE}")
        copy = MetaData()
        for table in base.TableBase.metadata.tables.values():
            if table.schema == schema:
                self._copy(table, copy)
        return copy

    def database_metadata(self, database: str) -> MetaData:
        """Copy the tables of every schema that one database's migrations create into one metadata.

        Args:
            database (str): The database, such as ``devops``.

        Returns:
            MetaData: A new metadata that holds the tables of all its schemas.
        """
        copy = MetaData()
        for schema in self.database_schemas(database):
            for table in self.metadata(schema).tables.values():
                self._copy(table, copy)
        return copy
