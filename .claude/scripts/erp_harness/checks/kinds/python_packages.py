from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional, Tuple

# First-party imports
from erp_harness.checks.trees.clean_trees import CleanTrees


class PythonPackages:
    """The Python packages of the layout (D438): their source folders, their test folders and how pytest runs them.

    Attributes:
        MYPY_SOURCE_GLOBS (Tuple[str, ...]): The source folders of the Python packages: the shared models, the shared
            libraries, the services, the plugins and the plugin SDK.
        PACKAGE_GLOBS (Tuple[str, ...]): The folders of the Python packages, each with its own ``tests/`` beside its
            ``src/``.
        SHARED_PREFIXES (Tuple[str, ...]): The folders of the code every package depends on.
        SHARED_FILES (Tuple[str, ...]): The workspace files every package depends on.
        trees (CleanTrees): Names the clean trees and the temporary folders of pytest beside them.
        logger (Logger): Logger instance.

    Notes:
        A change to code every package depends on runs the tests of every package, as CI does.
    """

    MYPY_SOURCE_GLOBS: ClassVar[Tuple[str, ...]] = (
        "backend/models/src",
        "backend/shared/*/src",
        "backend/services/*/src",
        "plugins/*/src",
        "sdk/src",
    )
    PACKAGE_GLOBS: ClassVar[Tuple[str, ...]] = (
        "backend/models",
        "backend/shared/*",
        "backend/services/*",
        "plugins/*",
        "sdk",
    )
    SHARED_PREFIXES: ClassVar[Tuple[str, ...]] = ("backend/models/", "backend/shared/")
    SHARED_FILES: ClassVar[Tuple[str, ...]] = ("pyproject.toml", "uv.lock")

    def __init__(self, trees: Optional[CleanTrees] = None, logger: Optional[Logger] = None) -> None:
        """Create the packages.

        Args:
            trees (Optional[CleanTrees]): Names the clean trees. Defaults to new ones.
            logger (Optional[Logger]): Logger instance.
        """
        self.trees = trees if trees else CleanTrees()
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def package_of(self, name: str) -> Optional[str]:
        """Return the folder of the Python package (D438) a changed file belongs to.

        Args:
            name (str): The changed file, from the root of the repository.

        Returns:
            Optional[str]: The package folder, or None outside every package.
        """
        for pattern in self.PACKAGE_GLOBS:
            depth = pattern.count("/") + 1
            parts = name.split("/")
            if len(parts) > depth and Path("/".join(parts[:depth])).match(pattern):
                return "/".join(parts[:depth])
        return None

    def test_folders(self, changed: List[str], root: Path) -> List[str]:
        """Return the test folders pytest runs, one at a time: ``tests/``, then each changed package's own ``tests/``.

        Args:
            changed (List[str]): The files the ticket changed.
            root (Path): The tree the checks run in.

        Returns:
            List[str]: The test folders, ``tests`` first.

        Notes:
            A change to the shared models, a shared library, the workspace's ``pyproject.toml`` or ``uv.lock`` reaches
            every package, so it runs the tests of every package.
        """
        shared = any(name.startswith(self.SHARED_PREFIXES) or name in self.SHARED_FILES for name in changed)
        if shared:
            packages = {str(path.relative_to(root)) for pattern in self.PACKAGE_GLOBS for path in root.glob(pattern)}
        else:
            packages = {package for package in (self.package_of(name) for name in changed) if package}
        folders = ["tests"] if (root / "tests").is_dir() else []
        found = folders + sorted(f"{package}/tests" for package in packages if (root / package / "tests").is_dir())
        self.logger.debug("%d test folders for %d changed files.", len(found), len(changed))
        return found

    def pytest_command(self, folder: str, root: Path) -> List[str]:
        """Return the pytest command of a test folder.

        Args:
            folder (str): The test folder.
            root (Path): The tree the checks run in.

        Returns:
            List[str]: The command.

        Notes:
            In a clean tree, pytest keeps its temporary files beside it (``pytest_temp``), never in
            ``/tmp/pytest-of-<user>``, so that they go with the tree; beside it rather than inside, so that no scan of
            the tree finds the files a test writes there (TKT-27). pytest makes its ``--basetemp`` folder but not the
            folders above it, so the folder beside the tree is made here.
        """
        command = ["uv", "run", "--all-packages", "pytest", folder, "-q", "-n", "2"]
        if root.name.startswith(self.trees.TREE_PREFIX):
            self.trees.pytest_temp(root).mkdir(parents=True, exist_ok=True)
            command += ["--basetemp", str(self.trees.pytest_temp(root) / folder.replace("/", "-"))]
        return command
