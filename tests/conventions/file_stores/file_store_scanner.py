from __future__ import annotations

# Standard library imports
import ast
from pathlib import Path
from typing import ClassVar, Iterator, List, Optional, Set, Tuple

# Third-party imports
import yaml

# First-party imports
from tests.conventions.helpers import service_folders


class FileStoreScanner:
    """Scan the storage and service layers and the configuration for files used as a database.

    Attributes:
        LAYERS (Tuple[str, ...]): The layers scanned.
        MODULES (Tuple[str, ...]): The embedded databases that are never imported.
        SUFFIXES (Tuple[str, ...]): The suffixes of a path that is a data file.
        WRITE_MODES (str): The characters that make an open mode write.
        LOGS_FOLDER (str): The folder the logs are written to, which is no data.
        WRITERS (Tuple[str, ...]): The methods that write a file at once.
        DATA_FOLDER (str): The folder that holds no configured path.
        root (Path): The repository root.
    """

    LAYERS: ClassVar[Tuple[str, ...]] = ("storage", "service")
    MODULES: ClassVar[Tuple[str, ...]] = ("sqlite3", "aiosqlite")
    SUFFIXES: ClassVar[Tuple[str, ...]] = (".jsonl", ".sqlite", ".db")
    WRITE_MODES: ClassVar[str] = "wax+"
    LOGS_FOLDER: ClassVar[str] = "logs/"
    WRITERS: ClassVar[Tuple[str, ...]] = ("write_text", "write_bytes")
    DATA_FOLDER: ClassVar[str] = "data/"

    def __init__(self, root: Path) -> None:
        """Keep the repository root to scan.

        Args:
            root (Path): The repository root.
        """
        self.root = root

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

    def _layer_files(self) -> Iterator[Path]:
        """Yield the Python files of the scanned layers of every service.

        Yields:
            Path: Each file, in sorted order.
        """
        for service in service_folders(self.root):
            source = service / "src"
            if not source.is_dir():
                continue
            for package in sorted(item for item in source.iterdir() if item.is_dir()):
                for layer in self.LAYERS:
                    if (package / layer).is_dir():
                        yield from sorted((package / layer).rglob("*.py"))

    def _parse(self, path: Path) -> Optional[ast.Module]:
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

    def _text(self, node: Optional[ast.AST]) -> Optional[str]:
        """Return the value of a string literal.

        Args:
            node (Optional[ast.AST]): Any node.

        Returns:
            Optional[str]: The text, or ``None`` when the node is no string literal.
        """
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            return node.value
        return None

    def _reason(self, node: ast.AST) -> Optional[str]:
        """Give the reason a node makes a file a store.

        Args:
            node (ast.AST): Any node.

        Returns:
            Optional[str]: The reason, or ``None`` for a node that does not.
        """
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in self.MODULES:
                    return f"imports {alias.name}"
        if isinstance(node, ast.ImportFrom) and node.module and node.module.split(".")[0] in self.MODULES:
            return f"imports {node.module}"
        value = self._text(node)
        if value is not None and value.endswith(self.SUFFIXES):
            return f"names the data file {value!r}"
        if not isinstance(node, ast.Call):
            return None
        if isinstance(node.func, ast.Attribute) and node.func.attr in self.WRITERS:
            return f"calls {node.func.attr}()"
        return self._open_reason(node)

    def _open_reason(self, node: ast.Call) -> Optional[str]:
        """Give the reason an ``open()`` call writes a file that is not a log.

        Args:
            node (ast.Call): The call.

        Returns:
            Optional[str]: The reason, or ``None`` when the call is no ``open`` or does not write.
        """
        mode_index = 1
        if isinstance(node.func, ast.Attribute) and node.func.attr == "open":
            mode_index = 0
        elif not (isinstance(node.func, ast.Name) and node.func.id == "open"):
            return None
        mode: Optional[str] = None
        if len(node.args) > mode_index:
            mode = self._text(node.args[mode_index])
        for keyword in node.keywords:
            if keyword.arg == "mode":
                mode = self._text(keyword.value)
        target = self._text(node.args[0]) if mode_index == 1 and node.args else None
        if mode is None or not any(character in self.WRITE_MODES for character in mode):
            return None
        if target is not None and target.startswith(self.LOGS_FOLDER):
            return None
        return f"opens a file in mode {mode!r}"

    def _marked(self, node: yaml.Node, found: Set[Tuple[int, str]]) -> None:
        """Collect the scalars of a YAML node that are paths below ``data/``.

        Args:
            node (yaml.Node): The node, any depth.
            found (Set[Tuple[int, str]]): The line and value of each path, completed in place.
        """
        if isinstance(node, yaml.MappingNode):
            for _, value in node.value:
                self._marked(value, found)
        elif isinstance(node, yaml.SequenceNode):
            for item in node.value:
                self._marked(item, found)
        elif isinstance(node, yaml.ScalarNode):
            text = str(node.value).strip()
            while text.startswith("./"):
                text = text[2:]
            if text.startswith(self.DATA_FOLDER):
                found.add((node.start_mark.line + 1, str(node.value)))

    ####################################################################################################################
    # Publicly Exposed Methods
    ####################################################################################################################

    def file_stores(self) -> List[str]:
        """List the file stores of the storage and service layers.

        Returns:
            List[str]: One ``<path>:<line> <reason>`` entry per finding, sorted.
        """
        found: Set[str] = set()
        for path in self._layer_files():
            tree = self._parse(path)
            if tree is None:
                continue
            for node in ast.walk(tree):
                reason = self._reason(node)
                if reason is not None:
                    found.add(f"{self._relative(path)}:{getattr(node, 'lineno', 0)} {reason}")
        return sorted(found)

    def configured_paths(self) -> List[str]:
        """List the values of ``conf/app.yaml`` that are paths below ``data/``.

        Returns:
            List[str]: One ``<path>:<line> <reason>`` entry per value, sorted.
        """
        found: List[str] = []
        for service in service_folders(self.root):
            path = service / "conf" / "app.yaml"
            if not path.is_file():
                continue
            try:
                root_node = yaml.compose(path.read_text(encoding="utf-8"))
            except (OSError, yaml.YAMLError, ValueError):
                continue
            if root_node is None:
                continue
            marks: Set[Tuple[int, str]] = set()
            self._marked(root_node, marks)
            for line, value in sorted(marks):
                found.append(f"{self._relative(path)}:{line} configures the path {value!r} below data/")
        return sorted(found)
