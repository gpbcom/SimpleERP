from __future__ import annotations

# Standard library imports
import tomllib
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, FrozenSet, List, Optional, Tuple


class BackendLayout:
    """Where the back end's services and Python packages are, in the layout D438 and in the layout D576 alike.

    Attributes:
        BACKEND (str): The folder of the back end.
        SERVICES (str): The folder of the services in the layout D438, ``backend/services/<service>/``.
        LIBRARY_FOLDERS (FrozenSet[str]): The folders of ``backend/`` that are no service in either layout.
        SERVICE_MARKER (str): The file that makes a folder of ``backend/`` a service in the layout D576.
        MANIFEST (str): The manifest of a Python package.
        PACKAGE_GLOBS (Tuple[str, ...]): The Python package folders that are no service: the shared models, the shared
            libraries, the plugins and the plugin SDK.
        SERVICE_AREA (str): The regular expression of a service folder in a text, in either layout.
        root (Path): The tree read.
        logger (Logger): Logger instance.

    Notes:
        - **A service is ``backend/services/<name>/`` or ``backend/<name>/`` holding a ``Dockerfile``**, ``models``,
          ``shared`` and ``services`` left out (D576): both layouts hold while the services move (T1.37 to T1.44), so
          that no harness change is needed when they do.
        - The text methods (``is_service_folder``, ``service_of``) read a path alone, for the areas a ticket or a plan
          names before the folder exists; the disk methods read the tree.
        - The class is silent, because it runs for every path a command reads.
    """

    BACKEND: ClassVar[str] = "backend"
    SERVICES: ClassVar[str] = "backend/services"
    LIBRARY_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({"models", "shared", "services"})
    SERVICE_MARKER: ClassVar[str] = "Dockerfile"
    MANIFEST: ClassVar[str] = "pyproject.toml"
    PACKAGE_GLOBS: ClassVar[Tuple[str, ...]] = ("backend/models", "backend/shared/*", "plugins/*", "sdk")
    SERVICE_AREA: ClassVar[str] = (
        r"backend/services/[\w-]+|backend/(?!(?:models|shared|services)(?![\w-]))[\w-]+(?!\.\w)"
    )

    def __init__(self, root: Path, logger: Optional[Logger] = None) -> None:
        """Create the reading of one tree.

        Args:
            root (Path): The root of the tree.
            logger (Optional[Logger]): Logger instance.
        """
        self.root = root
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _visible(self, name: str) -> bool:
        """Tell whether a folder name is neither hidden nor a ``_`` template."""
        return bool(name) and not name.startswith((".", "_"))

    ############################
    # Publicly Exposed Methods #
    ############################

    def is_service_folder(self, folder: str) -> bool:
        """Tell whether a folder, read as text, is a service folder of either layout.

        Args:
            folder (str): The folder, relative to the root.

        Returns:
            bool: True for ``backend/services/<name>`` and for ``backend/<name>`` that is no library folder.
        """
        parts = folder.strip("/").split("/")
        if len(parts) == 3 and "/".join(parts[:2]) == self.SERVICES:
            return self._visible(parts[2]) and "." not in parts[2]
        return (
            len(parts) == 2
            and parts[0] == self.BACKEND
            and parts[1] not in self.LIBRARY_FOLDERS
            and self._visible(parts[1])
            and "." not in parts[1]
        )

    def service_of(self, path: str) -> Optional[str]:
        """Return the service folder a path, read as text, sits in, in either layout.

        Args:
            path (str): A file or a folder, relative to the root.

        Returns:
            Optional[str]: ``backend/services/<name>`` or ``backend/<name>``, or None outside every service.
        """
        parts = path.strip("/").split("/")
        for depth in (3, 2):
            folder = "/".join(parts[:depth])
            if len(parts) >= depth and self.is_service_folder(folder):
                return folder
        return None

    def service_folders(self) -> List[str]:
        """Return the service folders of the tree, in either layout.

        Returns:
            List[str]: The folders relative to the root, sorted.

        Notes:
            Every visible folder of ``backend/services/`` counts, as the glob ``backend/services/*`` did; a folder of
            ``backend/`` counts only when it holds a ``Dockerfile``.
        """
        found: List[str] = []
        services = self.root / self.SERVICES
        if services.is_dir():
            found += [f"{self.SERVICES}/{p.name}" for p in services.iterdir() if p.is_dir() and self._visible(p.name)]
        backend = self.root / self.BACKEND
        if backend.is_dir():
            found += [
                f"{self.BACKEND}/{p.name}"
                for p in backend.iterdir()
                if p.is_dir()
                and self.is_service_folder(f"{self.BACKEND}/{p.name}")
                and (p / self.SERVICE_MARKER).is_file()
            ]
        return sorted(found)

    def package_folders(self) -> List[str]:
        """Return every Python package folder of the tree: the shared models, the libraries, the services, the plugins.

        Returns:
            List[str]: The folders relative to the root, sorted.
        """
        found = {p.relative_to(self.root).as_posix() for pattern in self.PACKAGE_GLOBS for p in self.root.glob(pattern)}
        return sorted({folder for folder in found if (self.root / folder).is_dir()} | set(self.service_folders()))

    def package_of(self, path: str) -> Optional[str]:
        """Return the Python package folder a path, read as text, belongs to, in either layout.

        Args:
            path (str): A file, relative to the root.

        Returns:
            Optional[str]: The package folder, or None outside every package.
        """
        parts = path.split("/")
        for pattern in self.PACKAGE_GLOBS:
            depth = pattern.count("/") + 1
            if len(parts) > depth and Path("/".join(parts[:depth])).match(pattern):
                return "/".join(parts[:depth])
        service = self.service_of(path)
        return service if service and len(parts) > service.count("/") + 1 else None

    def distributions(self) -> Dict[str, str]:
        """Return the folder of each workspace distribution, by its normalised name.

        Returns:
            Dict[str, str]: ``erp-context`` to ``backend/shared/context``, ``platform`` to its service folder.

        Notes:
            A package without a readable manifest, or whose manifest names no project, is left out.
        """
        found: Dict[str, str] = {}
        for folder in self.package_folders():
            manifest = self.root / folder / self.MANIFEST
            if not manifest.is_file():
                continue
            try:
                with manifest.open("rb") as handle:
                    project = tomllib.load(handle).get("project", {})
            except (OSError, tomllib.TOMLDecodeError):
                self.logger.debug("The manifest of %s cannot be read.", folder)
                continue
            name = str(project.get("name", "")).strip().lower().replace("_", "-")
            if name:
                found[name] = folder
        return found
