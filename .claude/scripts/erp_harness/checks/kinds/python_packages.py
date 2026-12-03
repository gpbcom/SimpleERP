from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional, Tuple

# First-party imports
from erp_harness.checks.trees.clean_trees import CleanTrees
from erp_harness.layout.backend_layout import BackendLayout


class PythonPackages:
    """The Python packages of the layout (D438, D576): their source and test folders, and how pytest runs them.

    Attributes:
        SHARED_PREFIXES (Tuple[str, ...]): The folders of the code every package depends on.
        SHARED_FILES (Tuple[str, ...]): The workspace files every package depends on.
        ASSERTIONS_IN_FULL (Tuple[str, ...]): The pytest options that print every failed assertion in full.
        trees (CleanTrees): Names the clean trees and the temporary folders of pytest beside them.
        logger (Logger): Logger instance.

    Notes:
        - A change to code every package depends on runs the tests of every package, as CI does.
        - The packages are found by ``BackendLayout``, so a service is found at ``backend/services/<service>/`` and at
          ``backend/<service>/`` alike while the services move (D576).
    """

    SHARED_PREFIXES: ClassVar[Tuple[str, ...]] = ("backend/models/", "backend/shared/")
    SHARED_FILES: ClassVar[Tuple[str, ...]] = ("pyproject.toml", "uv.lock")
    ASSERTIONS_IN_FULL: ClassVar[Tuple[str, ...]] = ("-o", "verbosity_assertions=2")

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

    def package_folders(self, root: Path) -> List[str]:
        """Return the folder of every Python package of a tree, each with its own ``tests/`` beside its ``src/``.

        Args:
            root (Path): The tree.

        Returns:
            List[str]: The folders relative to the root, sorted.
        """
        return BackendLayout(root).package_folders()

    def source_folders(self, root: Path) -> List[str]:
        """Return the source folder of every Python package of a tree, the folders mypy checks.

        Args:
            root (Path): The tree.

        Returns:
            List[str]: The ``<package>/src`` folders that exist, sorted.
        """
        return [f"{folder}/src" for folder in self.package_folders(root) if (root / folder / "src").is_dir()]

    def package_of(self, name: str) -> Optional[str]:
        """Return the folder of the Python package (D438, D576) a changed file belongs to.

        Args:
            name (str): The changed file, from the root of the repository.

        Returns:
            Optional[str]: The package folder, or None outside every package.

        Notes:
            The path is read as text, so that a file of a package not on disk yet still names its package.
        """
        return BackendLayout(Path()).package_of(name)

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
            packages = set(self.package_folders(root))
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
            - **pytest prints every assertion in full** (``ASSERTIONS_IN_FULL``, L-45), while ``-q`` keeps the progress
              short: under ``-q`` it cut the middle out of a convention test's list of offenders, so only the first and
              the last reached the fixers, one round after another (T1.40).
            - In a clean tree, pytest keeps its temporary files beside it (``pytest_temp``), never in
              ``/tmp/pytest-of-<user>``, so that they go with the tree; beside it rather than inside, so that no scan
              of the tree finds the files a test writes there (TKT-27). pytest makes its ``--basetemp`` folder but not
              the folders above it, so the folder beside the tree is made here.
        """
        command = ["uv", "run", "--all-packages", "pytest", folder, "-q", "-n", "2", *self.ASSERTIONS_IN_FULL]
        if root.name.startswith(self.trees.TREE_PREFIX):
            self.trees.pytest_temp(root).mkdir(parents=True, exist_ok=True)
            command += ["--basetemp", str(self.trees.pytest_temp(root) / folder.replace("/", "-"))]
        self.logger.debug("The pytest command of %s has %d words.", folder, len(command))
        return command
