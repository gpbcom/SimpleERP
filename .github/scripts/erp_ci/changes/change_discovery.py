from __future__ import annotations

# Standard library imports
import re
import tomllib
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, FrozenSet, List, Optional, Set, Tuple

# First-party imports
from erp_ci.changes.models.workspace_package import WorkspacePackage


class ChangeDiscovery:
    """The folders of a repository that CI can check, found from the files it holds (layout D576).

    Attributes:
        BACKEND (str): The folder of the back end, whose services sit directly in it.
        BACKEND_LIBRARIES (FrozenSet[str]): The folders of ``backend/`` that are no service.
        SERVICE_MARKER (str): The file that makes a folder of ``backend/`` a service.
        MANIFEST (str): The manifest of a Python package.
        REQUIREMENT_NAME (re.Pattern[str]): The distribution name at the start of a requirement.
        FRONTEND (str): The folder of the front ends.
        TERRAFORM (str): The folder of the Terraform modules.
        HELM (str): The folder of the umbrella Helm chart.
        BRUNO (str): The folder of the Bruno collections.
        PORTALS (str): The folder of the customer and supplier portals.
        FRONTEND_PACKAGES (str): The folder of the shared TypeScript packages.
        TERRAFORM_SKIPPED (FrozenSet[str]): The folder names under ``infra/terraform/`` that hold no module.
        PACKAGE_GROUPS (Tuple[str, ...]): The folders whose children are shared Python packages.
        PACKAGE_FOLDERS (Tuple[str, ...]): The shared Python packages that are folders themselves.
        FRONTEND_GROUPS (FrozenSet[str]): The folders of ``frontend/`` that group projects and are none themselves.
        PORTAL_IMAGE_PREFIX (str): What an image name of a portal starts with.
        IMAGE_NAMES (Dict[str, str]): The image name of a folder whose own name another image already takes.
        root (Path): The root of the repository read.
        logger (Logger): Logger instance.

    Notes:
        - A folder that does not exist yet is never listed, so every list is empty on a repository with no service and
          no front end.
        - **Only the layout D576 is read**: a service is a ``backend/<name>/`` folder holding a ``Dockerfile`` and a
          ``pyproject.toml``, ``backend/models`` and ``backend/shared`` left out.
    """

    BACKEND: ClassVar[str] = "backend"
    BACKEND_LIBRARIES: ClassVar[FrozenSet[str]] = frozenset({"models", "shared"})
    SERVICE_MARKER: ClassVar[str] = "Dockerfile"
    MANIFEST: ClassVar[str] = "pyproject.toml"
    REQUIREMENT_NAME: ClassVar[re.Pattern[str]] = re.compile(r"\s*([A-Za-z0-9][A-Za-z0-9._-]*)")
    FRONTEND: ClassVar[str] = "frontend"
    TERRAFORM: ClassVar[str] = "infra/terraform"
    HELM: ClassVar[str] = "infra/helm"
    BRUNO: ClassVar[str] = "bruno"
    PORTALS: ClassVar[str] = "frontend/portals"
    FRONTEND_PACKAGES: ClassVar[str] = "frontend/packages"
    TERRAFORM_SKIPPED: ClassVar[FrozenSet[str]] = frozenset({"tests"})
    PACKAGE_GROUPS: ClassVar[Tuple[str, ...]] = ("backend/shared", "plugins")
    PACKAGE_FOLDERS: ClassVar[Tuple[str, ...]] = ("backend/models", "sdk")
    FRONTEND_GROUPS: ClassVar[FrozenSet[str]] = frozenset({"portals", "packages"})
    PORTAL_IMAGE_PREFIX: ClassVar[str] = "portal-"
    IMAGE_NAMES: ClassVar[Dict[str, str]] = {"frontend/devops": "devops-console"}

    def __init__(self, root: Path, logger: Optional[Logger] = None) -> None:
        """Create the discovery of one repository.

        Args:
            root (Path): The root of the repository.
            logger (Optional[Logger]): Logger instance.
        """
        self.root = root
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _children(self, parent: str, marker: str) -> List[str]:
        """List the folders directly under ``parent`` that hold ``marker``, skipping hidden and ``_`` folders.

        Args:
            parent (str): The folder, relative to the root of the repository.
            marker (str): The file name each child folder must hold.

        Returns:
            List[str]: The folders, sorted, relative to the root.
        """
        self.logger.debug("Listing the folders of %s holding %s.", parent, marker)
        folder = self.root / parent
        if not folder.is_dir():
            self.logger.debug("%s is no folder.", parent)
            return []
        return sorted(
            f"{parent}/{child.name}"
            for child in folder.iterdir()
            if child.is_dir() and not child.name.startswith((".", "_")) and (child / marker).is_file()
        )

    def _backend_services(self, marker: str) -> List[str]:
        """List the ``backend/<service>`` folders holding a ``Dockerfile`` and ``marker``.

        Args:
            marker (str): The file name each service folder must hold besides its ``Dockerfile``.

        Returns:
            List[str]: The service folders.
        """
        return [
            folder
            for folder in self._children(self.BACKEND, self.SERVICE_MARKER)
            if folder.split("/", 1)[1] not in self.BACKEND_LIBRARIES and (self.root / folder / marker).is_file()
        ]

    def _normalised(self, name: str) -> str:
        """Return a distribution name lower case, with ``-`` for ``_`` and ``.``.

        Args:
            name (str): A distribution name.

        Returns:
            str: The normalised name.
        """
        return re.sub(r"[-_.]+", "-", name).lower()

    def _package(self, folder: str) -> Optional[WorkspacePackage]:
        """Read one package's name and dependencies from its ``pyproject.toml``, None when it names no project.

        Args:
            folder (str): The package folder, relative to the root of the repository.

        Returns:
            Optional[WorkspacePackage]: The package, or None.
        """
        try:
            with (self.root / folder / self.MANIFEST).open("rb") as handle:
                project = tomllib.load(handle).get("project", {})
        except (OSError, tomllib.TOMLDecodeError) as error:
            self.logger.warning(
                "The manifest of %s cannot be read (%s). "  # noqa: E501
                "It is left out of the workspace.",
                folder,
                type(error).__name__,
            )
            return None
        name = project.get("name") if isinstance(project, dict) else None
        if not isinstance(name, str) or not name.strip():
            return None
        listed = project.get("dependencies", [])
        requirements = [item for item in listed if isinstance(item, str)] if isinstance(listed, list) else []
        names = {
            self._normalised(match.group(1)) for item in requirements if (match := self.REQUIREMENT_NAME.match(item))
        }
        return WorkspacePackage(folder, self._normalised(name.strip()), frozenset(names))

    ############################
    # Publicly Exposed Methods #
    ############################

    def services(self) -> List[str]:
        """List the service folders holding a ``Dockerfile`` and a ``pyproject.toml``.

        Returns:
            List[str]: The service folders, sorted.
        """
        return sorted(self._backend_services(self.MANIFEST))

    def service_named(self, name: str) -> Optional[str]:
        """Return the folder of the service called ``name``, if it exists.

        Args:
            name (str): The name of the service folder.

        Returns:
            Optional[str]: ``backend/<name>``, or None when no service has that name.
        """
        return next((folder for folder in self.services() if folder.rsplit("/", 1)[-1] == name), None)

    def is_service_path(self, path: str, name: str) -> bool:
        """Tell whether ``path`` is the file ``name`` at the top of a service folder.

        Args:
            path (str): A path relative to the root of the repository.
            name (str): A file name, such as ``openapi.json``.

        Returns:
            bool: True for ``backend/<service>/<name>``.

        Notes:
            The path is judged by its shape alone, so that a document of a service removed by the change still counts.
        """
        self.logger.debug("Judging the shape of %s.", path)
        parts = path.split("/")
        if parts[-1] != name or parts[0] != self.BACKEND:
            return False
        return len(parts) == 3 and parts[1] not in self.BACKEND_LIBRARIES and not parts[1].startswith((".", "_"))

    def workspace_packages(self) -> List[WorkspacePackage]:
        """Return every Python package of the workspace, services included, with its name and dependencies.

        Returns:
            List[WorkspacePackage]: The packages that name a project, sorted by folder.
        """
        self.logger.debug("Reading the packages of the workspace.")
        found = [self._package(folder) for folder in sorted(self.services() + self.packages())]
        return [package for package in found if package is not None]

    def packages(self) -> List[str]:
        """List the shared Python package folders holding a ``pyproject.toml``.

        Returns:
            List[str]: The package folders, sorted.
        """
        self.logger.debug("Listing the shared Python packages.")
        found = [folder for folder in self.PACKAGE_FOLDERS if (self.root / folder / "pyproject.toml").is_file()]
        for group in self.PACKAGE_GROUPS:
            found += self._children(group, "pyproject.toml")
        return sorted(found)

    def frontends(self, marker: str) -> List[str]:
        """List the front-end project folders (apps, portals and packages) holding ``marker``.

        Args:
            marker (str): The file name each project folder must hold.

        Returns:
            List[str]: The folders, sorted.
        """
        self.logger.debug("Listing the front ends holding %s.", marker)
        apps = [
            folder
            for folder in self._children(self.FRONTEND, marker)
            if folder.split("/", 1)[1] not in self.FRONTEND_GROUPS
        ]
        return sorted(apps + self._children(self.PORTALS, marker) + self._children(self.FRONTEND_PACKAGES, marker))

    def terraform(self) -> List[str]:
        """List the ``infra/terraform`` folders, at any depth, holding a ``*.tf`` file directly.

        Returns:
            List[str]: The folders, sorted.
        """
        self.logger.debug("Listing the Terraform folders.")
        base = self.root / self.TERRAFORM
        if not base.is_dir():
            self.logger.debug("There is no Terraform folder.")
            return []
        found: Set[str] = set()
        for file in base.rglob("*.tf"):
            parts = file.relative_to(base).parts[:-1]
            skipped = any(part.startswith((".", "_")) or part in self.TERRAFORM_SKIPPED for part in parts)
            if file.is_file() and not skipped:
                found.add(file.parent.relative_to(self.root).as_posix())
        return sorted(found)

    def images(self) -> List[str]:
        """List the service and front-end folders holding a ``Dockerfile`` (packages build no image).

        Returns:
            List[str]: The folders, sorted.
        """
        self.logger.debug("Listing the folders that build an image.")
        frontends = [folder for folder in self.frontends("Dockerfile") if not folder.startswith(self.FRONTEND_PACKAGES)]
        return sorted(self._backend_services(self.SERVICE_MARKER) + frontends)

    def helm_exists(self) -> bool:
        """Tell whether the umbrella chart ``infra/helm/Chart.yaml`` exists.

        Returns:
            bool: Whether the chart exists.
        """
        return (self.root / self.HELM / "Chart.yaml").is_file()

    def image_name(self, folder: str) -> str:
        """Return the image name of a folder: its own name, ``portal-<name>`` for a portal.

        Args:
            folder (str): A service or front-end folder, relative to the root of the repository.

        Returns:
            str: The image name.

        Notes:
            **Two folders never share an image name**: ``IMAGE_NAMES`` renames the console of the hosted edition,
            whose name is also its service's, as both are built, scanned and pushed under their name.
        """
        self.logger.debug("Naming the image of %s.", folder)
        if folder in self.IMAGE_NAMES:
            return self.IMAGE_NAMES[folder]
        name = folder.rsplit("/", 1)[-1]
        return f"{self.PORTAL_IMAGE_PREFIX}{name}" if folder.startswith(f"{self.PORTALS}/") else name
