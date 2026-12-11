"""Finds the underscores that D583 forbids in values, keys and file names."""

from __future__ import annotations

# Standard library imports
import ast
import json
import re
from pathlib import Path
from typing import ClassVar, Dict, Iterator, List, Optional, Set, Tuple, Union

# Third-party imports
import yaml

# First-party imports
from tests.conventions.helpers import SKIPPED_FOLDERS


class KebabCaseScanner:
    """Scan the back end and the devops front end for snake case that D583 forbids.

    Attributes:
        AREAS (Tuple[str, ...]): The folders scanned, relative to the root.
        MESSAGE_CATALOGS (Tuple[str, ...]): The folders of the message catalogues (JSON).
        CATALOG_FOLDER (str): The name of the folders of the YAML catalogues.
        MODELS_SOURCE (str): The folder of the models whose field names stay snake case.
        MESSAGE_KEY (re.Pattern[str]): The shape of a dotted message key.
        VALUE_EXCEPTIONS (Dict[str, str]): The values whose spelling another system fixes, with that system.
        FILE_EXCEPTIONS (Dict[str, str]): The file names whose spelling another system fixes, with that system.
        root (Path): The repository root.
        value_exceptions (Dict[str, str]): The value exceptions in force.
        file_exceptions (Dict[str, str]): The file name exceptions in force.
    """

    AREAS: ClassVar[Tuple[str, ...]] = ("backend", "frontend/devops")
    MESSAGE_CATALOGS: ClassVar[Tuple[str, ...]] = (
        "frontend/devops/src/locales",
        "frontend/packages/i18n/src/catalogues",
        "frontend/packages/i18n/src/catalogs",
    )
    CATALOG_FOLDER: ClassVar[str] = "conf/catalogs"
    MODELS_SOURCE: ClassVar[str] = "backend/models/src"
    MESSAGE_KEY: ClassVar[re.Pattern[str]] = re.compile(r"[A-Za-z0-9_-]+(?:\.[A-Za-z0-9_-]+)+")
    VALUE_EXCEPTIONS: ClassVar[Dict[str, str]] = {
        "pull_requests": "A GitHub App permission, in GitHub's spelling.",
        "copy_status": "A tool of the copy MCP server, addressed as mcp__<server>__<tool>.",
        "copy_logs": "A tool of the copy MCP server, addressed as mcp__<server>__<tool>.",
        "copy_events": "A tool of the copy MCP server, addressed as mcp__<server>__<tool>.",
        "copy_metrics": "A tool of the copy MCP server, addressed as mcp__<server>__<tool>.",
        "copy_browse": "A tool of the copy MCP server, addressed as mcp__<server>__<tool>.",
    }
    FILE_EXCEPTIONS: ClassVar[Dict[str, str]] = {
        "GRAPH_REPORT.md": "graphify writes its report under this name.",
        "_helpers.tpl": "Helm does not render a template whose name starts with an underscore.",
    }

    def __init__(
        self,
        root: Path,
        value_exceptions: Optional[Dict[str, str]] = None,
        file_exceptions: Optional[Dict[str, str]] = None,
    ) -> None:
        self.root = root
        self.value_exceptions = dict(self.VALUE_EXCEPTIONS) if value_exceptions is None else value_exceptions
        self.file_exceptions = dict(self.FILE_EXCEPTIONS) if file_exceptions is None else file_exceptions

    ####################################################################################################################
    # Internal Helpers Methods
    ####################################################################################################################

    def _relative(self, path: Path) -> str:
        """Return a path relative to the root, in posix form.

        Args:
            path (Path): A path below the root.

        Returns:
            str: The relative path.
        """
        return path.relative_to(self.root).as_posix()

    def _files(self, folders: Tuple[str, ...], suffix: str = "") -> Iterator[Path]:
        """Yield the files below some folders, skipping ``SKIPPED_FOLDERS``.

        Args:
            folders (Tuple[str, ...]): The folders, relative to the root.
            suffix (str): The suffix the files must have, or an empty string for every file.

        Yields:
            Path: Each file, in sorted order.
        """
        for folder in folders:
            base = self.root / folder
            if not base.is_dir():
                continue
            for path in sorted(base.rglob("*")):
                parts = path.relative_to(self.root).parts
                if SKIPPED_FOLDERS.intersection(parts) or not path.is_file():
                    continue
                if path.name.endswith(suffix):
                    yield path

    def _parse_python(self, path: Path) -> Optional[ast.Module]:
        """Parse one Python file.

        Args:
            path (Path): The file.

        Returns:
            Optional[ast.Module]: The syntax tree, or ``None`` when the file cannot be read or parsed.
        """
        try:
            return ast.parse(path.read_text(encoding="utf-8"))
        except (OSError, SyntaxError, ValueError):
            return None

    def _is_str_enum(self, node: ast.ClassDef) -> bool:
        """Tell whether a class has a base named ``StrEnum``.

        Args:
            node (ast.ClassDef): The class.

        Returns:
            bool: ``True`` for a ``StrEnum``.
        """
        for base in node.bases:
            if isinstance(base, ast.Name) and base.id == "StrEnum":
                return True
            if isinstance(base, ast.Attribute) and base.attr == "StrEnum":
                return True
        return False

    def _field_names(self) -> Set[str]:
        """Collect the names annotated in the class bodies of the models.

        Returns:
            Set[str]: The field names.
        """
        names: Set[str] = set()
        for path in self._files((self.MODELS_SOURCE,), ".py"):
            tree = self._parse_python(path)
            if tree is None:
                continue
            for node in ast.walk(tree):
                if not isinstance(node, ast.ClassDef):
                    continue
                for statement in node.body:
                    if isinstance(statement, ast.AnnAssign) and isinstance(statement.target, ast.Name):
                        names.add(statement.target.id)
        return names

    def _yaml_entries(
        self, data: Union[Dict[str, str], List[str], str, int, float, bool, None]
    ) -> Iterator[Tuple[str, str]]:
        """Yield each mapping key and each string value of a parsed document.

        Args:
            data (Union[Dict[str, str], List[str], str, int, float, bool, None]): The parsed YAML, any depth.

        Yields:
            Tuple[str, str]: ``("key", name)`` or ``("value", text)``.
        """
        if isinstance(data, dict):
            for key, item in data.items():
                if isinstance(key, str):
                    yield "key", key
                yield from self._yaml_entries(item)
        elif isinstance(data, list):
            for item in data:
                yield from self._yaml_entries(item)
        elif isinstance(data, str):
            yield "value", data

    def _json_keys(
        self, data: Union[Dict[str, str], List[str], str, int, float, bool, None], prefix: str
    ) -> Iterator[str]:
        """Yield the dotted path of each key that holds an underscore.

        Args:
            data (Union[Dict[str, str], List[str], str, int, float, bool, None]): The parsed JSON, any depth.
            prefix (str): The dotted path of the parent keys.

        Yields:
            str: The dotted path of a snake case key.
        """
        if isinstance(data, dict):
            for key, item in data.items():
                path = f"{prefix}.{key}" if prefix else str(key)
                if "_" in str(key):
                    yield path
                yield from self._json_keys(item, path)
        elif isinstance(data, list):
            for item in data:
                yield from self._json_keys(item, prefix)

    ####################################################################################################################
    # Publicly Exposed Methods
    ####################################################################################################################

    def snake_enum_values(self) -> List[str]:
        """List the ``StrEnum`` members whose value holds an underscore.

        Returns:
            List[str]: One ``<path>:<line> <Class>.<MEMBER> = '<value>'`` entry per member, sorted.
        """
        found: List[str] = []
        for path in self._files(self.AREAS, ".py"):
            tree = self._parse_python(path)
            if tree is None:
                continue
            for node in ast.walk(tree):
                if not isinstance(node, ast.ClassDef) or not self._is_str_enum(node):
                    continue
                for statement in node.body:
                    if not isinstance(statement, ast.Assign) or not isinstance(statement.value, ast.Constant):
                        continue
                    value = statement.value.value
                    if not isinstance(value, str) or "_" not in value or value in self.value_exceptions:
                        continue
                    for target in statement.targets:
                        if isinstance(target, ast.Name):
                            line = f"{self._relative(path)}:{statement.lineno} {node.name}.{target.id} = '{value}'"
                            found.append(line)
        return sorted(found)

    def snake_catalog_entries(self) -> List[str]:
        """List the keys and values of the YAML catalogues that hold an underscore.

        Returns:
            List[str]: One entry per snake case key or value, sorted.
        """
        fields = self._field_names()
        found: List[str] = []
        for path in self._files(self.AREAS, ".yaml"):
            if self.CATALOG_FOLDER not in path.relative_to(self.root).parent.as_posix():
                continue
            try:
                data = yaml.safe_load(path.read_text(encoding="utf-8"))
            except (OSError, yaml.YAMLError, ValueError):
                continue
            name = self._relative(path)
            for kind, text in self._yaml_entries(data):
                if "_" not in text:
                    continue
                if kind == "key" and text not in fields:
                    found.append(f"{name}: key '{text}'")
                elif kind == "value" and self.MESSAGE_KEY.fullmatch(text) and text not in self.value_exceptions:
                    found.append(f"{name}: value '{text}'")
        return sorted(found)

    def snake_message_keys(self) -> List[str]:
        """List the keys of the JSON message catalogues that hold an underscore.

        Returns:
            List[str]: One ``<path>: key '<dotted path>'`` entry per key, sorted.
        """
        found: List[str] = []
        for path in self._files(self.MESSAGE_CATALOGS, ".json"):
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                continue
            for key in self._json_keys(data, ""):
                found.append(f"{self._relative(path)}: key '{key}'")
        return sorted(found)

    def snake_file_names(self) -> List[str]:
        """List the files, other than Python ones, whose name holds an underscore.

        Returns:
            List[str]: One ``<path>: file name holds an underscore`` entry per file, sorted.
        """
        found: List[str] = []
        for path in self._files(self.AREAS):
            if path.suffix == ".py" or "_" not in path.name or path.name in self.file_exceptions:
                continue
            found.append(f"{self._relative(path)}: file name holds an underscore")
        return sorted(found)
