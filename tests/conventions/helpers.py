from __future__ import annotations

import tomllib
from pathlib import Path
from typing import Dict, FrozenSet, List, Optional, Tuple

ROOT = Path(__file__).resolve().parents[2]
BACKEND_FOLDER = "backend"
# The folders of ``backend/`` that are never a service: the shared models and the shared libraries.
BACKEND_NON_SERVICE_FOLDERS: FrozenSet[str] = frozenset({"models", "shared"})
SERVICE_MARKER = "Dockerfile"
# The folder of every Python package but the services, as globs: the shared models, the shared libraries, the plugins
# and the plugin SDK. Each holds one package, ``src/<package>/``, beside its ``tests/``.
PACKAGE_GLOBS: Tuple[str, ...] = ("backend/models", "backend/shared/*", "plugins/*", "sdk")
# The paths the folder limit covers, as globs a path is matched against without reading the disk (the harness's
# ``folder_counts.py`` loads them): the source and the test folders of every package. ``backend/*/src`` also matches
# ``backend/models/src``, which is covered anyway. The rules that read the disk find the packages with
# ``package_folders`` instead.
SOURCE_GLOBS: Tuple[str, ...] = (
    "backend/models/src",
    "backend/shared/*/src",
    "backend/*/src",
    "plugins/*/src",
    "sdk/src",
)
TEST_GLOBS: Tuple[str, ...] = (
    "tests",
    "backend/models/tests",
    "backend/shared/*/tests",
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
# The functions whose signature Python or a third-party base forces to name ``object`` or ``Any`` (D577), by name: the
# rule of ``Any`` and ``object`` annotations lets these signatures be. Only what cannot be written otherwise is listed.
FORCED_ANNOTATIONS: FrozenSet[str] = frozenset(
    {
        "__eq__",  # Python's data model: ``object.__eq__(self, other: object)``.
        "__ne__",  # Python's data model: ``object.__ne__(self, other: object)``.
        "__repr_args__",  # Pydantic's ``BaseModel.__repr_args__`` yields ``(Optional[str], object)`` pairs.
        "log_message",  # ``http.server.BaseHTTPRequestHandler.log_message(self, format, *args: Any)``.
    }
)
# The files named after an entity whose own name ends in ``_service``, ``_repository``, ``_store``, ``_response`` or
# ``_request`` (D579): each path, relative to the root in posix form, with the entity's class name. The rules that name
# an entity file after its layer leave them alone.
ENTITY_NAMED_FILES: Dict[str, str] = {
    "backend/models/src/erp_models/records/request/intake/bug_or_feature_request.py": "BugOrFeatureRequest",  # noqa: E501
    "backend/models/tests/records/request/intake/test_bug_or_feature_request.py": "BugOrFeatureRequest",
    "backend/models/src/erp_models/schema/responses/request/request/public.py": "PublicRequest",  # noqa: E501
    "backend/models/tests/schema/responses/request/request/test_public.py": "PublicRequest",  # noqa: E501
    "backend/models/src/erp_models/testing/stand_in/request.py": "StandInRequest",
    "backend/models/tests/testing/stand_in/test_request.py": "StandInRequest",
}
# The folders below a layer that are about no entity, each with the reason (D580): the entity-folder rule leaves their
# files alone, and fails on a path here that names no folder. Each path is relative to the root, in posix form. The
# ``tests/`` folders mirror their ``src/`` ones. Only what D580 names is listed; a kind folder of ``erp_models`` is
# listed only when the owner says so.
NO_ENTITY_FOLDERS: Dict[str, str] = {
    "backend/models/src/erp_models/base": "The base classes of the models are about no entity.",
    "backend/models/tests/base": "The tests of the base classes of the models are about no entity.",
    "backend/models/src/erp_models/exceptions/errors": "The error families span entities, each by its domain.",
    "backend/models/tests/exceptions/errors": "The tests of the error families are about no entity.",
    "backend/shared/lifecycle/src/erp_lifecycle/runnables": "The runnable base classes are about no entity.",
    "backend/shared/lifecycle/tests/runnables": "The tests of the runnable base classes are about no entity.",
    "backend/devops/src/erp_devops/service/bases": "The bases of the services are about no entity.",
    "backend/devops/tests/service/bases": "The tests of the bases of the services are about no entity.",
    "backend/devops/src/erp_devops/storage/bases": "The bases of the repositories are about no entity.",
    "backend/devops/tests/storage/bases": "The tests of the bases of the repositories are about no entity.",
    "backend/devops/src/erp_devops/service/runnables": "The runnables of the service are about no entity.",
    "backend/devops/tests/service/runnables": "The tests of the runnables of the service are about no entity.",
    "backend/devops/src/erp_devops/service/jobs": "The jobs of the service are about no entity.",
    "backend/devops/src/erp_devops/service/factories": "The concrete factories are about no entity.",
    "backend/devops/tests/service/jobs": "The tests of the jobs are about no entity.",
    "backend/devops/tests/service/factories": "The tests of the concrete factories are about no entity.",
    "backend/shared/outbox/src/erp_outbox/service/factories": "The concrete factories are about no entity.",
    "backend/shared/outbox/tests/service/factories": "The tests of the concrete factories are about no entity.",
    "backend/devops/src/erp_devops/api/exception_handlers": "The exception handlers answer for every entity.",
    "backend/devops/src/erp_devops/api/ai": "The AI protocols serve every entity.",
    "backend/devops/tests/api/ai": "The tests of the AI protocols are about no entity.",
    "backend/devops/src/erp_devops/api/middlewares": "The middlewares run for every entity.",
    "backend/devops/tests/api/middlewares": "The tests of the middlewares are about no entity.",
    "backend/devops/src/erp_devops/api/error_handlers": "The error handlers answer for every entity.",
    "backend/shared/context/src/erp_context/api/middlewares": "The middlewares run for every entity.",
    "backend/shared/context/tests/api/middlewares": "The tests of the middlewares are about no entity.",
    "backend/shared/context/src/erp_context/api/exception_handlers": "The exception handlers answer for every entity.",
    "backend/shared/context/tests/api/exception_handlers": "The tests of the exception handlers are about no entity.",
    "backend/devops/tests/api/exception_handlers": "The tests of the exception handlers are about no entity.",
    "backend/platform/src/erp_platform/api/exception_handlers": "The exception handlers answer for every entity.",
    "backend/platform/tests/api/exception_handlers": "The tests of the exception handlers are about no entity.",
    "backend/shared/testing/src/erp_testing": "The test support is about no entity.",
    "backend/devops/src/erp_devops/service/exceptions": "The service error families span entities, each by its domain.",
    "backend/devops/tests/service/exceptions": "The tests of the service error families are about no entity.",
    "backend/devops/src/erp_devops/storage/exceptions": "The storage error families span entities, each by its domain.",
    **{
        f"backend/shared/common-storage-lib/{kind}/{folder}": reason
        for kind, library in (("src/common_storage_lib", "library"), ("tests", "tests of the library"))
        for folder, reason in (
            ("database", f"The engine and the sessions of the {library} are about no entity."),
            ("columns", f"The column types of the {library} are about no entity."),
            ("tables/base", f"The table bases of the {library} are about no entity."),
            ("adapters/base", f"The adapter bases of the {library} are about no entity."),
        )
    },
}
# The names an Alembic revision holds at module level, and the folder that alone may hold them (D596).
# The library revisions are in ``common_storage_lib/migrations/<schema>/versions``: ``*`` is any schema (D601).
MIGRATION_VERSIONS_PARTS: Tuple[str, ...] = ("migrations", "*", "versions")
# The storage library (D601): the one place that declares the tables, the engine and the migrations.
STORAGE_LIBRARY: str = "backend/shared/common-storage-lib"
STORAGE_LIBRARY_PACKAGE: str = "common_storage_lib"
# The file that lists, by schema, the packages that import the tables and the adapters of that schema.
STORAGE_IMPORTERS_FILE: str = "backend/shared/common-storage-lib/importers.yaml"
# The one file of a service, relative to its package, that may import the library outside ``storage/``.
STARTUP_JOB_FILE: str = "service/jobs/database_job.py"
REVISION_VARIABLES: FrozenSet[str] = frozenset({"revision", "down_revision", "branch_labels", "depends_on"})
REVISION_FUNCTIONS: FrozenSet[str] = frozenset({"upgrade", "downgrade"})

# The folders grouped by domain (D582), each relative to the root in posix form, with the names its direct sub-folders
# may have: the entity-folder rules judge the entries below an area by their domain, not by D580. The ``tests/``
# folders mirror their ``src/`` ones. The scanners fail on an area that names no folder and on a sub-folder not listed.
DOMAIN_AREAS: Dict[str, FrozenSet[str]] = {
    **{
        area: frozenset(
            {
                "github",
                "request",
                "agent",
                "spend",
                "copy",
                "platform",
                "bases",
                "factories",
                "jobs",
                "runnables",
                "exceptions",
            }
        )
        for area in ("backend/devops/src/erp_devops/service", "backend/devops/tests/service")
    },
    **{
        area: frozenset({"github", "request", "agent", "spend", "copy", "platform", "bases", "exceptions"})
        for area in ("backend/devops/src/erp_devops/storage", "backend/devops/tests/storage")
    },
    **{
        f"backend/shared/common-storage-lib/{kind}/{layer}/{schema}": frozenset(domains)
        for kind in ("src/common_storage_lib", "tests")
        for layer in ("tables", "adapters")
        for schema, domains in (
            ("devops", ("agent", "copy", "github", "platform", "request", "spend")),
            ("source", ("copy",)),
        )
    },
    **{
        area: frozenset({"github", "request", "agent", "spend", "copy", "platform"})
        for area in ("backend/devops/src/erp_devops/api/v1", "backend/devops/tests/api/v1")
    },
    **{
        area: frozenset({"github", "request", "agent", "spend", "copy", "platform"})
        for area in ("backend/models/src/erp_models/records", "backend/models/tests/records")
    },
    **{
        area: frozenset({"assistant", "github", "request", "agent", "spend", "copy", "platform"})
        for area in ("backend/models/src/erp_models/schema/requests", "backend/models/tests/schema/requests")
    },
    **{
        area: frozenset({"github", "request", "agent", "spend", "copy", "platform"})
        for area in ("backend/models/src/erp_models/schema/responses", "backend/models/tests/schema/responses")
    },
    **{
        area: frozenset(
            {
                "github",
                "request",
                "agent",
                "spend",
                "copy",
                "platform",
                "exceptions",
                "section",
            }
        )
        for area in ("backend/models/src/erp_models/configuration", "backend/models/tests/configuration")
    },
    **{
        area: frozenset({"assistant", "request", "copy", "country", "refusal", "exceptions", "yaml_catalog"})
        for area in ("backend/models/src/erp_models/catalogs", "backend/models/tests/catalogs")
    },
}
# Each layer, and the layers it may import. A layer may always import itself.
ALLOWED_IMPORTS: Dict[str, FrozenSet[str]] = {
    "api": frozenset({"api", "service", "models", "utils"}),
    "service": frozenset({"service", "storage", "models", "utils"}),
    "storage": frozenset({"storage", "models", "utils"}),
    "models": frozenset({"models"}),
    "utils": frozenset({"utils", "models"}),
}
# The layers of a service (D581): its Pydantic models are in ``erp_models``, so it has no ``models/`` layer.
SERVICE_LAYERS: Tuple[str, ...] = ("api", "service", "storage")
# The names a class has when it is a Pydantic model: ``BaseModel`` and ``RootModel``.
PYDANTIC_BASES: FrozenSet[str] = frozenset({"BaseModel", "RootModel"})
# Names a third-party protocol owns, which may start with an underscore.
THIRD_PARTY_ATTRIBUTES: FrozenSet[str] = frozenset({"__table_args__", "__tablename__"})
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
    """Return the folder of every service of a tree, sorted.

    Args:
        root (Path): The root of the tree.

    Returns:
        List[Path]: The folder of each service, sorted.

    Notes:
        - A service is a folder of ``backend/`` that holds a ``Dockerfile`` (D576).
        - ``models``, ``shared``, hidden folders and ``_`` folders are never a service.
    """
    backend = root / BACKEND_FOLDER
    if not backend.is_dir():
        return []
    return sorted(
        folder
        for folder in backend.iterdir()
        if folder.is_dir()
        and not folder.name.startswith((".", "_"))
        and folder.name not in BACKEND_NON_SERVICE_FOLDERS
        and (folder / SERVICE_MARKER).is_file()
    )


def is_migration_versions_folder(parts: Tuple[str, ...]) -> bool:
    """Tell whether folder names are ``migrations/<schema>/versions``, the ``*`` of the pattern being any one name.

    Args:
        parts (Tuple[str, ...]): The folder names, from the package folder down to the file's folder.

    Returns:
        bool: ``True`` when they match ``MIGRATION_VERSIONS_PARTS``.
    """
    return len(parts) == len(MIGRATION_VERSIONS_PARTS) and all(
        want in ("*", part) for want, part in zip(MIGRATION_VERSIONS_PARTS, parts, strict=True)
    )


def service_source_folders(root: Path) -> List[Path]:
    """Return the ``src/`` folder of every service of a tree that has one.

    Args:
        root (Path): The root of the tree.

    Returns:
        List[Path]: The ``src/`` folder of each service that has one.
    """
    return [source for folder in service_folders(root) if (source := folder / "src").is_dir()]


def is_storage_internals(parts: Tuple[str, ...]) -> bool:
    """Tell whether a path, given by its parts, is in an ``internals`` folder of a ``storage`` layer (D602).

    Args:
        parts (Tuple[str, ...]): The parts of a path, from a folder at or above the ``storage`` layer.

    Returns:
        bool: True when an ``internals`` folder is below a ``storage`` folder, whatever its depth, so the folder and
            every folder and file below it are about no entity and no domain.
    """
    folders = parts[:-1] if parts and "." in parts[-1] else parts
    return "storage" in folders and "internals" in folders[folders.index("storage") + 1 :]


def backend_source_files(root: Path) -> List[Path]:
    """Return every Python file of the ``src/`` folders of ``backend/`` in a tree, sorted.

    Args:
        root (Path): The root of the tree.

    Returns:
        List[Path]: The files, without the folders of ``SKIPPED_FOLDERS``.
    """
    backend = root / BACKEND_FOLDER
    if not backend.is_dir():
        return []
    return sorted(
        path
        for path in backend.rglob("*.py")
        if "src" in path.relative_to(backend).parts[:-1] and not SKIPPED_FOLDERS & set(path.relative_to(root).parts)
    )


def write_tree(root: Path, files: Dict[str, str]) -> None:
    """Write small files into a tree, creating their folders.

    Args:
        root (Path): The root of the tree.
        files (Dict[str, str]): The text of each file, by its path relative to the root.
    """
    for name, text in files.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")


def package_folders(root: Path) -> List[Path]:
    """Return the folder of every Python package of a tree.

    Args:
        root (Path): The root of the tree.

    Returns:
        List[Path]: The folder of each package, sorted: the shared models, libraries, services, plugins and SDK.
    """
    others = [folder for pattern in PACKAGE_GLOBS for folder in root.glob(pattern) if folder.is_dir()]
    return sorted({*others, *service_folders(root)})


def source_folders(root: Path) -> List[Path]:
    """Return the ``src/`` folder of every Python package of a tree.

    Args:
        root (Path): The root of the tree.

    Returns:
        List[Path]: The ``src/`` folder of each package that has one.
    """
    return [source for folder in package_folders(root) if (source := folder / "src").is_dir()]


def package_test_folders(root: Path) -> List[Path]:
    """Return the repository's ``tests/`` and the ``tests/`` folder of every Python package of a tree.

    Args:
        root (Path): The root of the tree.

    Returns:
        List[Path]: The ``tests/`` folders that exist, sorted.
    """
    folders = [root / "tests", *(folder / "tests" for folder in package_folders(root))]
    return sorted(folder for folder in folders if folder.is_dir())


def distribution_name(package_folder: Path) -> Optional[str]:
    """Return the distribution name in a package folder's ``pyproject.toml``.

    Args:
        package_folder (Path): The folder of the package.

    Returns:
        Optional[str]: The distribution name, or ``None`` when the folder has no manifest or the manifest names none.
    """
    manifest = package_folder / "pyproject.toml"
    if not manifest.is_file():
        return None
    with manifest.open("rb") as handle:
        project = tomllib.load(handle).get("project", {})
    name = project.get("name") if isinstance(project, dict) else None
    return str(name) if name else None
