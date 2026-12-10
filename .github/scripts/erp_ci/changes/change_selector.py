from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import PurePosixPath
from typing import ClassVar, Dict, FrozenSet, List, Optional, Set, Tuple

# First-party imports
from erp_ci.changes.change_discovery import ChangeDiscovery
from erp_ci.changes.models.change_selection import ChangeSelection
from erp_ci.models.model_importers import ModelImporters


class ChangeSelector:
    """Select what CI checks from the paths a push or a pull request changes (layout D576).

    Attributes:
        SERVICE_OPENAPI (str): The committed OpenAPI document of a service.
        MODELS_PREFIX (str): The folder of the models library.
        MODELS_SOURCE_PREFIX (str): The folder of the modules of ``erp_models``.
        MODELS_TESTS_PREFIX (str): The tests of the models library, which mirror its modules.
        BROAD_MODULES (Tuple[str, ...]): The modules every package imports, whose change selects everything.
        BROAD_PREFIXES (Tuple[str, ...]): The folders of ``erp_models`` every package imports.
        BASE_EXCEPTIONS (str): The top-level folder of ``erp_models`` whose own files every package imports.
        PYTHON_PREFIXES (Tuple[str, ...]): The folders whose Python files may change an import of ``erp_models``.
        SHARED_PREFIXES (Tuple[str, ...]): The folders whose change selects everything that exists.
        SHARED_FILES (FrozenSet[str]): The files whose change selects everything that exists.
        REPOSITORY_PREFIXES (Tuple[str, ...]): The folders whose change makes the repository tests run.
        ENTITY_PAGES (str): The pattern of the entity pages, whose change makes the repository tests run.
        FRONTEND_MIRRORS (Dict[str, str]): The back-end catalogues a front-end project's tests read, with that project.
        GRAPH_FOLDER (str): The folder of a README's code graph, which the ``graphs`` job checks.
        discovery (ChangeDiscovery): The folders CI can check.
        importers (ModelImporters): The packages that import each module of ``erp_models``, read from the tree.
        model_importers (Optional[Dict[str, List[str]]]): The importers of each module, read once when needed.
        logger (Logger): Logger instance.

    Notes:
        - A shared path (the root lock files and manifests, ``backend/shared/``, ``compose.e2e.yaml``,
          ``.dockerignore``, ``.github/scripts/`` and the reusable workflows) selects everything that exists, so that
          a change to the CI itself is checked by all of it.
        - **A changed module of ``erp_models`` selects its importers only** (D576, Q3b): ``backend/models``, the
          packages that import the module (``ModelImporters``, run on the tree checked, so that a new import counts at
          once), then every package that depends on one of those in its ``pyproject.toml``, and the images of the
          services selected. A test of ``backend/models/tests/`` selects as the module it mirrors does.
        - Every other path under ``backend/models/`` selects everything, as before: a module every package imports
          (``BROAD_MODULES``, ``BROAD_PREFIXES``, the files of the top-level ``exceptions/``), a module the tree no
          longer holds, a test that mirrors no module, the manifest, the catalogues and ``importers.yaml`` itself.
        - **A stale ``importers.yaml`` runs the repository tests**: a changed Python file of a package may add or remove
          an import of ``erp_models``, and the check of the map (``tests/ci/models/test_model_importers.py``) runs
          with the repository tests, which such a change would not select otherwise.
        - A changed OpenAPI document of a service selects, besides the service and its image, every front-end project
          and image, so that the api-client's stale check runs on a regenerated document.
        - A changed path under ``bruno/<name>/`` selects the service ``<name>`` when it exists, in either layout.
        - Any changed path under ``infra/terraform/`` selects every Terraform folder, because the modules are shared.
        - **A changed page of the data model, or of an entity, runs the repository tests**: ``tests/conventions/``
          checks that each entity has its table (D596), and no other page of ``docs/`` selects anything.
        - **A changed path under ``qa/`` runs the repository tests only**: the QA fleet is a separate uv project that
          ``qa-ci.yml`` checks (D-16 of ``qa/docs/SIMPLEERP-QA-FLEET.md``), but ``tests/conventions/`` and the README
          check read its files too, so a change there must not break them unseen.
        - **A back-end catalogue a front-end project mirrors selects that project** (``FRONTEND_MIRRORS``), when it
          exists: ``frontend/packages/i18n``'s tests read the error and refusal codes of the back end and hold the
          front-end catalogue to exactly them, so a code added to ``backend/platform/conf/catalogs/error-codes.yaml``,
          which selects only its service otherwise, would fail them on the next front-end change instead (T1.39).
        - **Playwright runs only when a front-end image is built** (``e2e``, TKT-6): a change to a front end, to a
          shared front-end package or to a service's committed OpenAPI document, the API every screen calls, or a
          shared path, which selects everything (``compose.e2e.yaml``, ``.github/scripts/playwright.sh``). A back-end
          change that leaves the API as it was builds and scans its image without the 15 to 27 minutes of
          Playwright, and ``ci.yml`` still runs Playwright on every push to ``develop`` and ``master``.
        - **A redrawn code graph selects nothing** (``GRAPH_FOLDER``, TKT-29): ``.graphify/`` is in no image and no
          test reads it, and the ``graphs`` job of ``ci.yml`` redraws and compares it whatever this selects. A graph
          redrawn under ``frontend/`` built the console's image and ran 30 minutes of Playwright for nothing (L-58).
    """

    SERVICE_OPENAPI: ClassVar[str] = "openapi.json"
    MODELS_PREFIX: ClassVar[str] = "backend/models/"
    MODELS_SOURCE_PREFIX: ClassVar[str] = "backend/models/src/erp_models/"
    MODELS_TESTS_PREFIX: ClassVar[str] = "backend/models/tests/"
    BROAD_MODULES: ClassVar[Tuple[str, ...]] = ("__init__.py", "catalogs/yaml_catalog.py")
    BROAD_PREFIXES: ClassVar[Tuple[str, ...]] = ("base/", "catalogs/exceptions/")
    BASE_EXCEPTIONS: ClassVar[str] = "exceptions"
    PYTHON_PREFIXES: ClassVar[Tuple[str, ...]] = ("backend/", "plugins/", "sdk/")
    SHARED_PREFIXES: ClassVar[Tuple[str, ...]] = ("backend/shared/", ".github/scripts/")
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
    REPOSITORY_PREFIXES: ClassVar[Tuple[str, ...]] = (
        "tests/",
        ".claude/",
        ".githooks/",
        ".github/",
        "qa/",
        "docs/specs/03-technical/data-model/",
    )
    ENTITY_PAGES: ClassVar[str] = "docs/specs/*/*/data/*.md"
    FRONTEND_MIRRORS: ClassVar[Dict[str, str]] = {
        "backend/models/conf/catalogs/error-codes.yaml": "frontend/packages/i18n",
        "backend/platform/conf/catalogs/error-codes.yaml": "frontend/packages/i18n",
        "backend/shared/context/conf/catalogs/refusal-codes.yaml": "frontend/packages/i18n",
    }
    GRAPH_FOLDER: ClassVar[str] = ".graphify"

    def __init__(
        self,
        discovery: ChangeDiscovery,
        importers: Optional[ModelImporters] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the selector of one repository.

        Args:
            discovery (ChangeDiscovery): The folders CI can check.
            importers (Optional[ModelImporters]): The importers of the models. Defaults to a scanner of the same tree.
            logger (Optional[Logger]): Logger instance.
        """
        self.discovery = discovery
        self.importers = importers if importers else ModelImporters(discovery)
        self.model_importers: Optional[Dict[str, List[str]]] = None
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _owner(self, path: str, folders: List[str]) -> Optional[str]:
        """Return the folder of ``folders`` that holds ``path``, if any.

        Args:
            path (str): A changed path, relative to the root of the repository.
            folders (List[str]): The folders to look in.

        Returns:
            Optional[str]: The owning folder, or None.
        """
        return next((folder for folder in folders if path.startswith(f"{folder}/")), None)

    def _is_shared(self, path: str) -> bool:
        """Tell whether a changed path selects everything that exists.

        Args:
            path (str): A changed path, relative to the root of the repository.

        Returns:
            bool: Whether the path selects everything.
        """
        return path in self.SHARED_FILES or path.startswith(self.SHARED_PREFIXES)

    def _is_graph(self, path: str) -> bool:
        """Tell whether a changed path is a file of a README's code graph, which no job but ``graphs`` needs.

        Args:
            path (str): A changed path, relative to the root of the repository.

        Returns:
            bool: Whether the path is under a ``.graphify/`` folder.
        """
        return self.GRAPH_FOLDER in path.split("/")[:-1]

    def _is_service_openapi(self, path: str) -> bool:
        """Tell whether a changed path is the committed OpenAPI document of a service, in either layout.

        Args:
            path (str): A changed path, relative to the root of the repository.

        Returns:
            bool: Whether it is such a document.
        """
        return self.discovery.is_service_path(path, self.SERVICE_OPENAPI)

    def _is_broad(self, module: str) -> bool:
        """Tell whether a module of ``erp_models`` is one every package imports.

        Args:
            module (str): A module of ``erp_models``, as a relative path.

        Returns:
            bool: Whether every package imports it.
        """
        self.logger.debug("Judging whether %s is broad.", module)
        parts = module.split("/")
        return (
            module in self.BROAD_MODULES
            or module.startswith(self.BROAD_PREFIXES)
            or (len(parts) == 2 and parts[0] == self.BASE_EXCEPTIONS)
        )

    def _stale_importers(self, paths: List[str]) -> bool:
        """Tell whether a changed Python file of a package leaves ``importers.yaml`` out of step with the imports.

        Args:
            paths (List[str]): The changed paths, relative to the root of the repository.

        Returns:
            bool: Whether ``importers.yaml`` is stale.
        """
        self.logger.debug("Looking for stale importers in %d paths.", len(paths))
        python = any(path.endswith(".py") and path.startswith(self.PYTHON_PREFIXES) for path in paths)
        return python and not self.importers.is_fresh()

    def _model_module(self, path: str, modules: Set[str]) -> Optional[str]:
        """Return the module of ``erp_models`` a changed path is, or the one its test mirrors, if the tree holds it.

        Args:
            path (str): A changed path, relative to the root of the repository.
            modules (Set[str]): The modules of ``erp_models``, as relative paths.

        Returns:
            Optional[str]: The module, or None.

        Notes:
            ``tests/<dir>/test_<name>.py`` mirrors ``<dir>/<name>.py``; a test in a folder named after a module,
            ``tests/<dir>/<name>/...``, mirrors ``<dir>/<name>.py``.
        """
        self.logger.debug("Looking for the model module of %s.", path)
        if path.startswith(self.MODELS_SOURCE_PREFIX):
            module = path.removeprefix(self.MODELS_SOURCE_PREFIX)
            return module if module in modules else None
        if not path.startswith(self.MODELS_TESTS_PREFIX):
            return None
        parts = path.removeprefix(self.MODELS_TESTS_PREFIX).split("/")
        name = parts[-1]
        if name.startswith("test_") and name.endswith(".py"):
            mirrored = "/".join([*parts[:-1], name.removeprefix("test_")])
            if mirrored in modules:
                return mirrored
        for depth in range(len(parts) - 1, 0, -1):
            folder = "/".join(parts[:depth]) + ".py"
            if folder in modules:
                return folder
        return None

    def _model_selection(self, path: str) -> Optional[Set[str]]:
        """Return the package folders a changed path under ``backend/models/`` selects, None for everything.

        Args:
            path (str): A changed path under ``backend/models/``.

        Returns:
            Optional[Set[str]]: ``backend/models``, the folders of the module's importers and of every package that
            depends on them; None when the path selects everything.
        """
        if self.model_importers is None:
            self.model_importers = self.importers.importers()
        module = self._model_module(path, set(self.model_importers))
        if module is None or self._is_broad(module):
            self.logger.debug("%s selects everything.", path)
            return None
        packages = self.discovery.workspace_packages()
        names = set(self.model_importers[module])
        grown = True
        while grown:
            dependents = {package.name for package in packages if package.dependencies & names}
            grown = not dependents <= names
            names |= dependents
        folders = {package.folder for package in packages if package.name in names}
        self.logger.debug("%s selects %d importing packages.", module, len(folders))
        return folders | {self.MODELS_PREFIX.rstrip("/")}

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
        graphs = [path for path in paths if self._is_graph(path)]
        if graphs:
            self.logger.debug("%d graph files left to the graphs job.", len(graphs))
        for path in [] if everything else [path for path in paths if path not in graphs]:
            mirror = self.FRONTEND_MIRRORS.get(path)
            if mirror and mirror in all_typescript:
                typescript.add(mirror)
            if self._is_shared(path):
                everything = True
                continue
            if path.startswith(self.MODELS_PREFIX):
                chosen = self._model_selection(path)
                if chosen is None:
                    everything = True
                    continue
                services |= chosen & set(all_services)
                packages |= chosen & set(all_packages)
                images |= chosen & set(all_images)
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
                collection = discovery.service_named(path.split("/")[1]) if path.count("/") >= 2 else None
                if collection:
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
            repository = repository or PurePosixPath(path).match(self.ENTITY_PAGES)
        if not everything and not repository and self._stale_importers(paths):
            self.logger.info("%s does not match the imports: the repository tests run.", ModelImporters.FILE)
            repository = True
        if everything:
            services, packages = set(all_services), set(all_packages)
            typescript, images = set(all_typescript), set(all_images)
            terraform = set(all_terraform)
            repository = True
            helm = helm_exists
        e2e = any(folder in frontend_images for folder in images)
        self.logger.debug("Selected %d services and %d images, Playwright %s.", len(services), len(images), e2e)
        return ChangeSelection(
            sorted(services),
            sorted(packages),
            sorted(typescript),
            repository,
            sorted(images),
            sorted(terraform),
            helm,
            e2e,
        )
