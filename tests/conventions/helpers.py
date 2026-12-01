from __future__ import annotations

import tomllib
from pathlib import Path
from typing import Dict, FrozenSet, List, Optional, Tuple

ROOT = Path(__file__).resolve().parents[2]
# The two layouts of the services, both read while the moves of D576 are under way (T1.37 to T1.44): the D438 one,
# every folder of ``backend/services/``, and the D576 one, a folder of ``backend/`` that holds a ``Dockerfile``.
SERVICES_FOLDER = "backend/services"
BACKEND_FOLDER = "backend"
# The folders of ``backend/`` that are never a service: the shared models, the shared libraries and the D438 services.
BACKEND_NON_SERVICE_FOLDERS: FrozenSet[str] = frozenset({"models", "shared", "services"})
SERVICE_MARKER = "Dockerfile"
# The folder of every Python package but the services, as globs: the shared models, the shared libraries, the plugins
# and the plugin SDK. Each holds one package, ``src/<package>/``, beside its ``tests/``.
PACKAGE_GLOBS: Tuple[str, ...] = ("backend/models", "backend/shared/*", "plugins/*", "sdk")
# The paths the folder limit covers, as globs a path is matched against without reading the disk (the harness's
# ``folder_counts.py`` loads them): the source and the test folders of every package, the services of both layouts
# included. ``backend/*/src`` also matches ``backend/models/src``, which is covered anyway. The rules that read the
# disk find the packages with ``package_folders`` instead.
SOURCE_GLOBS: Tuple[str, ...] = (
    "backend/models/src",
    "backend/shared/*/src",
    "backend/services/*/src",
    "backend/*/src",
    "plugins/*/src",
    "sdk/src",
)
TEST_GLOBS: Tuple[str, ...] = (
    "tests",
    "backend/models/tests",
    "backend/shared/*/tests",
    "backend/services/*/tests",
    "backend/*/tests",
    "plugins/*/tests",
    "sdk/tests",
)
# The shared models package: every file of it is in the ``models`` layer.
SHARED_MODELS_SOURCE = "backend/models/src"
# The source folders of the shared libraries: they import the shared models and each other, never a service.
SHARED_LIBRARY_SOURCE_GLOB = "backend/shared/*/src"
# The source folders of the plugins and of the plugin SDK: they reach SimpleERP through the shared models only.
PLUGIN_AND_SDK_SOURCE_GLOBS: Tuple[str, ...] = ("plugins/*/src", "sdk/src")
# The name of the shared models package, which every package may import.
SHARED_MODELS_PACKAGE = "erp_models"
# The workspace packages, by distribution name, not converted to the layout of D576 yet (``enums.py``, exceptions
# grouped per model, every model in ``erp_models``, one ``<Entity>Service`` and ``<Entity>Repository`` per entity): the
# rules T1.38 to T1.43 add skip them. Each ticket that converts a package removes its name, and T1.44 removes the list.
LAYOUT_PENDING: FrozenSet[str] = frozenset(
    {
        "erp-config",
        "erp-context",
        "erp-country-rules",
        "erp-lifecycle",
        "erp-logging",
        "erp-metering",
        "erp-models",
        "erp-outbox",
        "erp-testing",
        "platform",
    }
)
# The workspace packages, by distribution name, that the rules of T1.38 (``enums.py`` and exceptions grouped per model)
# still skip. It is empty since T1.41: every open package is converted. T1.44 removes the list.
SHAPES_PENDING: FrozenSet[str] = frozenset()
# The packages the entity-layer and shared-name rules of T1.39 skip: every package of ``LAYOUT_PENDING``, and
# ``devops``, whose ``enums.py`` and grouped exceptions are done (T1.38) but whose services and repositories are
# converted by T1.40, which removes its name. T1.44 removes the list.
ENTITY_LAYERS_PENDING: FrozenSet[str] = LAYOUT_PENDING | frozenset({"devops"})
# Each layer, and the layers it may import. A layer may always import itself.
ALLOWED_IMPORTS: Dict[str, FrozenSet[str]] = {
    "api": frozenset({"api", "service", "models"}),
    "service": frozenset({"service", "storage", "models"}),
    "storage": frozenset({"storage", "models"}),
    "models": frozenset({"models"}),
}
# The closed services, by distribution name (D388): they keep their own ``models/`` layer. Every other service is open.
CLOSED_SERVICES: FrozenSet[str] = frozenset({"devops"})
# The layers of an open service (D576): its Pydantic models are in ``erp_models``, so it has no ``models/`` layer.
OPEN_SERVICE_LAYERS: Tuple[str, ...] = ("api", "service", "storage")
# The names a class has when it is a Pydantic model: ``BaseModel`` and ``RootModel``.
PYDANTIC_BASES: FrozenSet[str] = frozenset({"BaseModel", "RootModel"})
# Names a third-party protocol owns, which may start with an underscore.
THIRD_PARTY_ATTRIBUTES: FrozenSet[str] = frozenset()
RUNNABLE_BASES = {"Runnable", "AsyncRunnable", "Command"}
# The exception to "nothing at module level" in a service's ``api`` layer (AGENT.md, "File shape"): a router module
# holds ``router = APIRouter(...)`` and the endpoints it decorates, and ``api/dependencies.py`` the provider functions.
ROUTER_NAME = "router"
ROUTER_CLASS = "APIRouter"
DEPENDENCIES_FILE = "dependencies.py"
# The two method banners of a class (AGENT.md, "File shape"); async methods follow the sync ones within each.
METHOD_BANNERS: Tuple[str, ...] = ("Internal Helpers Methods", "Publicly Exposed Methods")
# Every npm package of the front ends is named in this scope (AGENT.md, "Front ends").
FRONTEND_FOLDER = "frontend"
NPM_SCOPE = "@simpleerp"
FOLDER_LIMIT = 5
FOLDER_LIMIT_IGNORES = {"__init__.py", "conftest.py"}
# Folders that hold installed, generated or copied code, never read by a rule that scans the whole repository: the
# virtual environments, the npm packages, git's own folder, the agents' worktrees and the tools' caches.
SKIPPED_FOLDERS: FrozenSet[str] = frozenset(
    {
        ".git",
        ".venv",
        "node_modules",
        "worktrees",
        "__pycache__",
        ".mypy_cache",
        ".ruff_cache",
        ".pytest_cache",
        "graphify-out",
        "dist",
        "build",
    }
)


def service_folders(root: Path) -> List[Path]:
    """Return the folder of every service of a tree, in either layout, sorted.

    A service is any folder of ``backend/services/`` (D438), or a folder of ``backend/`` that holds a ``Dockerfile``
    (D576), but ``models``, ``shared`` and ``services``, hidden folders and ``_`` folders.
    """
    found = [folder for folder in root.glob(f"{SERVICES_FOLDER}/*") if folder.is_dir()]
    backend = root / BACKEND_FOLDER
    if backend.is_dir():
        found += [
            folder
            for folder in backend.iterdir()
            if folder.is_dir()
            and not folder.name.startswith((".", "_"))
            and folder.name not in BACKEND_NON_SERVICE_FOLDERS
            and (folder / SERVICE_MARKER).is_file()
        ]
    return sorted(found)


def service_source_folders(root: Path) -> List[Path]:
    """Return the ``src/`` folder of every service of a tree that has one, in either layout."""
    return [source for folder in service_folders(root) if (source := folder / "src").is_dir()]


def package_folders(root: Path) -> List[Path]:
    """Return the folder of every Python package of a tree: the shared models, libraries, services, plugins and SDK."""
    others = [folder for pattern in PACKAGE_GLOBS for folder in root.glob(pattern) if folder.is_dir()]
    return sorted({*others, *service_folders(root)})


def source_folders(root: Path) -> List[Path]:
    """Return the ``src/`` folder of every Python package of a tree."""
    return [source for folder in package_folders(root) if (source := folder / "src").is_dir()]


def package_test_folders(root: Path) -> List[Path]:
    """Return the repository's ``tests/`` and the ``tests/`` folder of every Python package of a tree."""
    folders = [root / "tests", *(folder / "tests" for folder in package_folders(root))]
    return sorted(folder for folder in folders if folder.is_dir())


def distribution_name(package_folder: Path) -> Optional[str]:
    """Return the distribution name in a package folder's ``pyproject.toml``, or None when it names none."""
    manifest = package_folder / "pyproject.toml"
    if not manifest.is_file():
        return None
    with manifest.open("rb") as handle:
        project = tomllib.load(handle).get("project", {})
    name = project.get("name") if isinstance(project, dict) else None
    return str(name) if name else None


def layout_pending(package_folder: Path) -> bool:
    """Tell whether a package folder is not converted to the layout of D576 yet: its name is in ``LAYOUT_PENDING``."""
    return distribution_name(package_folder) in LAYOUT_PENDING


def shapes_pending(package_folder: Path) -> bool:
    """Tell whether a package folder still escapes the rules of T1.38: its name is in ``SHAPES_PENDING``."""
    return distribution_name(package_folder) in SHAPES_PENDING


def layout_converted(package_folder: Path) -> bool:
    """Tell whether the rules of T1.38 judge a package folder: it has a name not in ``SHAPES_PENDING``."""
    name = distribution_name(package_folder)
    return name is not None and name not in SHAPES_PENDING


def closed_service(package_folder: Path) -> bool:
    """Tell whether a package folder is a closed service (D388): its distribution name is in ``CLOSED_SERVICES``."""
    return distribution_name(package_folder) in CLOSED_SERVICES
