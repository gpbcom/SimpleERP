from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, FrozenSet, List, Optional, Set, Tuple


class ChangeDiscovery:
    """The folders of a repository that CI can check, found from the files it holds (layout D438).

    Attributes:
        SERVICES (str): The folder of the back-end services.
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
        A folder that does not exist yet is never listed, so every list is empty on a repository with no service and
        no front end.
    """

    SERVICES: ClassVar[str] = "backend/services"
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
        """List the folders directly under ``parent`` that hold ``marker``, skipping hidden and ``_`` folders."""
        folder = self.root / parent
        if not folder.is_dir():
            return []
        return sorted(
            f"{parent}/{child.name}"
            for child in folder.iterdir()
            if child.is_dir() and not child.name.startswith((".", "_")) and (child / marker).is_file()
        )

    ############################
    # Publicly Exposed Methods #
    ############################

    def services(self) -> List[str]:
        """List the ``backend/services/<service>`` folders holding a ``pyproject.toml``."""
        return self._children(self.SERVICES, "pyproject.toml")

    def packages(self) -> List[str]:
        """List the shared Python package folders holding a ``pyproject.toml``."""
        found = [folder for folder in self.PACKAGE_FOLDERS if (self.root / folder / "pyproject.toml").is_file()]
        for group in self.PACKAGE_GROUPS:
            found += self._children(group, "pyproject.toml")
        return sorted(found)

    def frontends(self, marker: str) -> List[str]:
        """List the front-end project folders (apps, portals and packages) holding ``marker``."""
        apps = [
            folder
            for folder in self._children(self.FRONTEND, marker)
            if folder.split("/", 1)[1] not in self.FRONTEND_GROUPS
        ]
        return sorted(apps + self._children(self.PORTALS, marker) + self._children(self.FRONTEND_PACKAGES, marker))

    def terraform(self) -> List[str]:
        """List the ``infra/terraform`` folders, at any depth, holding a ``*.tf`` file directly."""
        base = self.root / self.TERRAFORM
        if not base.is_dir():
            return []
        found: Set[str] = set()
        for file in base.rglob("*.tf"):
            parts = file.relative_to(base).parts[:-1]
            skipped = any(part.startswith((".", "_")) or part in self.TERRAFORM_SKIPPED for part in parts)
            if file.is_file() and not skipped:
                found.add(file.parent.relative_to(self.root).as_posix())
        return sorted(found)

    def images(self) -> List[str]:
        """List the service and front-end folders holding a ``Dockerfile`` (shared packages build no image)."""
        frontends = [folder for folder in self.frontends("Dockerfile") if not folder.startswith(self.FRONTEND_PACKAGES)]
        return sorted(self._children(self.SERVICES, "Dockerfile") + frontends)

    def helm_exists(self) -> bool:
        """Tell whether the umbrella chart ``infra/helm/Chart.yaml`` exists."""
        return (self.root / self.HELM / "Chart.yaml").is_file()

    def image_name(self, folder: str) -> str:
        """Return the image name of a folder: its own name, ``portal-<name>`` for a portal.

        Notes:
            **Two folders never share an image name**: ``IMAGE_NAMES`` renames the console of the hosted edition,
            whose name is also its service's, as both are built, scanned and pushed under their name.
        """
        if folder in self.IMAGE_NAMES:
            return self.IMAGE_NAMES[folder]
        name = folder.rsplit("/", 1)[-1]
        return f"{self.PORTAL_IMAGE_PREFIX}{name}" if folder.startswith(f"{self.PORTALS}/") else name
