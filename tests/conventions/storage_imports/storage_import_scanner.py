from __future__ import annotations

import ast
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Set, Tuple

import yaml

from tests.conventions.helpers import (
    SHARED_MODELS_PACKAGE,
    STARTUP_JOB_FILE,
    STORAGE_IMPORTERS_FILE,
    STORAGE_LIBRARY,
    STORAGE_LIBRARY_PACKAGE,
    backend_source_files,
    service_folders,
)


class StorageImportScanner:
    """Find the imports of the storage library that D601 and its ``importers.yaml`` do not allow.

    Attributes:
        LAYERS (Tuple[str, ...]): The sub-packages of the library that belong to one schema.
        FIRST_PARTY_PREFIX (str): The prefix of every package of the workspace.
        root (Path): The root of the tree.
    """

    LAYERS: ClassVar[Tuple[str, ...]] = ("tables", "adapters")
    FIRST_PARTY_PREFIX: ClassVar[str] = "erp_"

    def __init__(self, root: Path) -> None:
        """Keep the root of the tree to read.

        Args:
            root (Path): The root of the tree.
        """
        self.root = root

    ####################################################################################################################
    # Internal Helpers Methods
    ####################################################################################################################

    def _imports(self, path: Path) -> List[Tuple[int, str]]:
        """Return the absolute imports of a file.

        Args:
            path (Path): The file.

        Returns:
            List[Tuple[int, str]]: The line and the dotted module of each import.
        """
        found: List[Tuple[int, str]] = []
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if isinstance(node, ast.Import):
                found += [(node.lineno, alias.name) for alias in node.names]
            elif isinstance(node, ast.ImportFrom) and node.module and not node.level:
                found.append((node.lineno, node.module))
                found += [(node.lineno, f"{node.module}.{alias.name}") for alias in node.names]
        return found

    def _schema(self, module: str) -> Optional[str]:
        """Return the schema that a dotted module of the library belongs to.

        Args:
            module (str): The dotted module.

        Returns:
            Optional[str]: The schema, or ``None`` when the module is in no schema folder.
        """
        parts = module.split(".")
        if len(parts) >= 3 and parts[0] == STORAGE_LIBRARY_PACKAGE and parts[1] in self.LAYERS and parts[2] != "base":
            return parts[2]
        return None

    def _importers(self) -> Dict[str, List[str]]:
        """Read ``importers.yaml``.

        Returns:
            Dict[str, List[str]]: The packages of each schema, empty when the file is missing.
        """
        path = self.root / STORAGE_IMPORTERS_FILE
        loaded = yaml.safe_load(path.read_text(encoding="utf-8")) if path.is_file() else None
        return {str(schema): [str(item) for item in items] for schema, items in (loaded or {}).items()}

    def _line_of(self, schema: str) -> int:
        """Return the line of a schema in ``importers.yaml``.

        Args:
            schema (str): The schema.

        Returns:
            int: The line, or 1 when the file does not have it.
        """
        path = self.root / STORAGE_IMPORTERS_FILE
        lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
        return next((number for number, text in enumerate(lines, 1) if text.startswith(f"{schema}:")), 1)

    def _package_findings(self, listed: Dict[str, List[str]]) -> List[str]:
        """Return the findings about the schemas that the packages import, and about ``importers.yaml``.

        Args:
            listed (Dict[str, List[str]]): The content of ``importers.yaml``.

        Returns:
            List[str]: The findings.
        """
        found: List[str] = []
        used: Set[Tuple[str, str]] = set()
        for path in backend_source_files(self.root):
            relative = path.relative_to(self.root)
            package = relative.parts[relative.parts.index("src") + 1]
            if not package.startswith(self.FIRST_PARTY_PREFIX) or package == STORAGE_LIBRARY_PACKAGE:
                continue
            for line, module in self._imports(path):
                schema = self._schema(module)
                if schema is None:
                    continue
                used.add((package, schema))
                if package not in listed.get(schema, []):
                    found.append(
                        f"{relative.as_posix()}:{line}: {package} imports {schema} but importers.yaml omits it."
                    )
        file = STORAGE_IMPORTERS_FILE
        if not (self.root / file).is_file():
            return [f"{file}:1: importers.yaml is missing.", *found]
        found += [
            f"{file}:{self._line_of(schema)}: {package} is listed under {schema} but imports nothing of it."
            for schema, packages in listed.items()
            for package in packages
            if (package, schema) not in used
        ]
        return found

    def _service_findings(self) -> List[str]:
        """Return the imports of the library by a service outside ``storage/`` and the startup job.

        Returns:
            List[str]: The findings.
        """
        found: List[str] = []
        for folder in service_folders(self.root):
            for package in sorted((folder / "src").glob("*/")):
                for path in sorted(package.rglob("*.py")):
                    inside = path.relative_to(package)
                    if inside.parts[0] == "storage" or inside.as_posix() == STARTUP_JOB_FILE:
                        continue
                    found += [
                        f"{path.relative_to(self.root).as_posix()}:{line}: a service imports {STORAGE_LIBRARY_PACKAGE} "
                        f"outside storage/ and {STARTUP_JOB_FILE}."
                        for line, module in self._imports(path)
                        if module.split(".")[0] == STORAGE_LIBRARY_PACKAGE
                    ]
        return found

    def _library_findings(self) -> List[str]:
        """Return the imports of the library that reach a service or any package but the models.

        Returns:
            List[str]: The findings.
        """
        found: List[str] = []
        folder = self.root / STORAGE_LIBRARY / "src"
        for path in sorted(folder.rglob("*.py")) if folder.is_dir() else []:
            found += [
                f"{path.relative_to(self.root).as_posix()}:{line}: the library imports {module.split('.')[0]}, "
                f"and only {SHARED_MODELS_PACKAGE} is allowed."
                for line, module in self._imports(path)
                if module.startswith(self.FIRST_PARTY_PREFIX) and module.split(".")[0] != SHARED_MODELS_PACKAGE
            ]
        return found

    ####################################################################################################################
    # Publicly Exposed Methods
    ####################################################################################################################

    def findings(self) -> List[str]:
        """Return the imports that D601 does not allow.

        Returns:
            List[str]: The findings, as ``<path>:<line>: <reason>``, sorted.
        """
        found = self._package_findings(self._importers()) + self._service_findings() + self._library_findings()
        return sorted(set(found))
