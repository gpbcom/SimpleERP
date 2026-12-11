from __future__ import annotations

# Standard library imports
import ast
from pathlib import Path
from typing import ClassVar, Iterator, List, Optional, Set

# First-party imports
from tests.conventions.helpers import service_folders


class EndpointRepositoryScanner:
    """Scan the ``api/`` layer of the services for the use of a repository.

    Attributes:
        SUFFIX (str): The end of a repository class name and of a repository attribute.
        LAYER (str): The folder of the storage layer, in a module path.
        root (Path): The repository root.

    Notes:
        - Only the storage layer of the service itself is refused as an import: a shared library names a folder
          ``storage`` too, as ``erp_context`` does for the context of a request, and ``api/app.py`` builds it.
        - A repository is refused wherever it comes from.
    """

    SUFFIX: ClassVar[str] = "repository"
    LAYER: ClassVar[str] = "storage"

    def __init__(self, root: Path) -> None:
        """Create the scanner of the endpoints of a repository.

        Args:
            root (Path): The repository root.
        """
        self.root = root

    ####################################################################################################################
    # Internal Helpers Methods
    ####################################################################################################################

    def _api_files(self) -> Iterator[Path]:
        """Yield the Python files of the ``api/`` layer of every service.

        Yields:
            Path: Each file, in sorted order.
        """
        for service in service_folders(self.root):
            source = service / "src"
            if not source.is_dir():
                continue
            for package in sorted(item for item in source.iterdir() if item.is_dir()):
                if (package / "api").is_dir():
                    yield from sorted((package / "api").rglob("*.py"))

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

    def _is_storage(self, module: str, path: Path) -> bool:
        """Tell whether a module is in the storage layer of the service of a file.

        Args:
            module (str): The dotted name of the module.
            path (Path): The file that imports it, in the ``api/`` layer of its package.

        Returns:
            bool: ``True`` for the storage layer of the same package.
        """
        parts = module.split(".")
        return parts[0] in path.parts and parts[1:2] == [self.LAYER]

    def _reason(self, node: ast.AST, path: Path) -> Optional[str]:
        """Give the reason a node reaches a repository.

        Args:
            node (ast.AST): Any node.
            path (Path): The file that holds it.

        Returns:
            Optional[str]: The reason, or ``None`` for a node that does not.
        """
        if isinstance(node, ast.ImportFrom) and node.module and self._is_storage(node.module, path):
            return f"imports {node.module}, the storage layer"
        if isinstance(node, ast.Import):
            for alias in node.names:
                if self._is_storage(alias.name, path):
                    return f"imports {alias.name}, the storage layer"
        if isinstance(node, ast.Attribute) and node.attr.lower().endswith(self.SUFFIX):
            return f"reads the {node.attr} of a service"
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id.lower().endswith(self.SUFFIX)
        ):
            return f"builds {node.func.id}"
        return None

    ####################################################################################################################
    # Publicly Exposed Methods
    ####################################################################################################################

    def repository_calls(self) -> List[str]:
        """List the imports of the storage layer and the uses of a repository in the API.

        Returns:
            List[str]: One ``<path>:<line> <reason>`` entry per finding, sorted.
        """
        found: Set[str] = set()
        for path in self._api_files():
            tree = self._parse(path)
            if tree is None:
                continue
            name = path.relative_to(self.root).as_posix()
            for node in ast.walk(tree):
                reason = self._reason(node, path.relative_to(self.root))
                if reason is not None:
                    found.add(f"{name}:{getattr(node, 'lineno', 0)} {reason}")
        return sorted(found)
