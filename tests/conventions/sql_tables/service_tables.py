from __future__ import annotations

import pkgutil
from importlib import import_module
from pathlib import Path
from typing import ClassVar, List

from sqlalchemy import MetaData

from tests.conventions.helpers import service_source_folders


class ServiceTables:
    """Read the SQLAlchemy tables of the services of one repository tree.

    Attributes:
        root (Path): The root of the tree.
    """

    TABLES: ClassVar[str] = "storage.tables"
    BASE: ClassVar[str] = "storage.tables.base"

    def __init__(self, root: Path) -> None:
        """Keep the root of the tree to read.

        Args:
            root (Path): The root of the tree.
        """
        self.root = root

    ####################################################################################################################
    # Publicly Exposed Methods
    ####################################################################################################################

    def services(self) -> List[str]:
        """List the packages of the services that have a ``storage/tables`` folder.

        Returns:
            List[str]: The packages, sorted.
        """
        return sorted(
            package.name
            for source in service_source_folders(self.root)
            for package in source.iterdir()
            if package.is_dir() and (package / "storage" / "tables").is_dir()
        )

    def metadata(self, package: str) -> MetaData:
        """Import every module below ``<package>.storage.tables`` and return the metadata of its ``TableBase``.

        Args:
            package (str): The package of the service, such as ``erp_devops``.

        Returns:
            MetaData: The metadata that holds every table the modules declare.
        """
        tables = import_module(f"{package}.{self.TABLES}")
        for module in pkgutil.walk_packages(tables.__path__, prefix=f"{tables.__name__}."):
            import_module(module.name)
        base = import_module(f"{package}.{self.BASE}")
        metadata: MetaData = base.TableBase.metadata
        return metadata
