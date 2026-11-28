from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import ClassVar, FrozenSet, List, Optional, Set, Tuple

# First-party imports
from erp_ci.changes.change_discovery import ChangeDiscovery
from erp_ci.changes.models.change_selection import ChangeSelection


class ChangeSelector:
    """Select what CI checks from the paths a push or a pull request changes (layout D438).

    Attributes:
        SERVICE_OPENAPI (str): The committed OpenAPI document of a service.
        SHARED_PREFIXES (Tuple[str, ...]): The folders whose change selects everything that exists.
        SHARED_FILES (FrozenSet[str]): The files whose change selects everything that exists.
        REPOSITORY_PREFIXES (Tuple[str, ...]): The folders whose change makes the repository tests run.
        discovery (ChangeDiscovery): The folders CI can check.
        logger (Logger): Logger instance.

    Notes:
        - A shared path (the root lock files and manifests, ``backend/models/``, ``backend/shared/``,
          ``compose.e2e.yaml``, ``.dockerignore``, ``.github/scripts/`` and the reusable workflows) selects everything
          that exists, so that a change to the CI itself is checked by all of it.
        - A changed OpenAPI document of a service selects, besides the service and its image, every front-end project
          and image, so that the api-client's stale check runs on a regenerated document.
        - A changed path under ``bruno/<name>/`` selects ``backend/services/<name>`` when that service exists.
        - Any changed path under ``infra/terraform/`` selects every Terraform folder, because the modules are shared.
    """

    SERVICE_OPENAPI: ClassVar[str] = "openapi.json"
    SHARED_PREFIXES: ClassVar[Tuple[str, ...]] = ("backend/models/", "backend/shared/", ".github/scripts/")
    SHARED_FILES: ClassVar[FrozenSet[str]] = frozenset(
        {
            "uv.lock",
            "pyproject.toml",
            ".python-version",
            "pnpm-lock.yaml",
            "package.json",
            "pnpm-workspace.yaml",
            "compose.e2e.yaml",
            ".dockerignore",
            ".github/workflows/ci.yml",
            ".github/workflows/python.yml",
            ".github/workflows/typescript.yml",
            ".github/workflows/images.yml",
            ".github/workflows/terraform.yml",
            ".github/workflows/helm.yml",
        }
    )
    REPOSITORY_PREFIXES: ClassVar[Tuple[str, ...]] = ("tests/", ".claude/", ".githooks/", ".github/")

    def __init__(self, discovery: ChangeDiscovery, logger: Optional[Logger] = None) -> None:
        """Create the selector of one repository.

        Args:
            discovery (ChangeDiscovery): The folders CI can check.
            logger (Optional[Logger]): Logger instance.
        """
        self.discovery = discovery
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _owner(self, path: str, folders: List[str]) -> Optional[str]:
        """Return the folder of ``folders`` that holds ``path``, if any."""
        return next((folder for folder in folders if path.startswith(f"{folder}/")), None)

    def _is_shared(self, path: str) -> bool:
        """Tell whether a changed path selects everything that exists."""
        return path in self.SHARED_FILES or path.startswith(self.SHARED_PREFIXES)

    def _is_service_openapi(self, path: str) -> bool:
        """Tell whether a changed path is the committed OpenAPI document of a service."""
        parts = path.split("/")
        return (
            len(parts) == 4 and f"{parts[0]}/{parts[1]}" == self.discovery.SERVICES and parts[3] == self.SERVICE_OPENAPI
        )

    ############################
    # Publicly Exposed Methods #
    ############################

    def select(self, paths: List[str], everything: bool) -> ChangeSelection:
        """Select what CI checks for the changed paths.

        Args:
            paths (List[str]): The changed paths, relative to the root of the repository.
            everything (bool): Whether everything that exists is selected whatever the paths are.

        Returns:
            ChangeSelection: The folders to check, each list sorted.
        """
        discovery = self.discovery
        all_services = discovery.services()
        all_packages = discovery.packages()
        all_typescript = discovery.frontends("package.json")
        all_images = discovery.images()
        all_terraform = discovery.terraform()
        helm_exists = discovery.helm_exists()
        frontend_images = [folder for folder in all_images if folder.startswith(f"{discovery.FRONTEND}/")]

        services: Set[str] = set()
        packages: Set[str] = set()
        typescript: Set[str] = set()
        images: Set[str] = set()
        terraform: Set[str] = set()
        repository = False
        helm = False
        for path in [] if everything else paths:
            if self._is_shared(path):
                everything = True
                continue
            if path.startswith(f"{discovery.TERRAFORM}/"):
                terraform |= set(all_terraform)
            if helm_exists and path.startswith(f"{discovery.HELM}/"):
                helm = True
                repository = True
            if path.startswith(f"{discovery.FRONTEND_PACKAGES}/") or self._is_service_openapi(path):
                typescript |= set(all_typescript)
                images |= set(frontend_images)
            if path.startswith(f"{discovery.BRUNO}/"):
                repository = True
                collection = f"{discovery.SERVICES}/{path.split('/')[1]}" if path.count("/") >= 2 else None
                if collection in all_services:
                    services.add(collection)
            for selected, folders in (
                (services, all_services),
                (packages, all_packages),
                (typescript, all_typescript),
                (images, all_images),
            ):
                folder = self._owner(path, folders)
                if folder:
                    selected.add(folder)
            repository = repository or path.startswith((*self.REPOSITORY_PREFIXES, f"{discovery.TERRAFORM}/"))
        if everything:
            services, packages = set(all_services), set(all_packages)
            typescript, images = set(all_typescript), set(all_images)
            terraform = set(all_terraform)
            repository = True
            helm = helm_exists
        self.logger.debug("Selected %d services and %d images.", len(services), len(images))
        return ChangeSelection(
            sorted(services),
            sorted(packages),
            sorted(typescript),
            repository,
            sorted(images),
            sorted(terraform),
            helm,
        )
