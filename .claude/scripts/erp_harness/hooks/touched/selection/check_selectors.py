from __future__ import annotations

# Standard library imports
import re
from logging import Logger, getLogger
from pathlib import Path, PurePosixPath
from typing import ClassVar, Dict, List, Optional, Set, Tuple

# First-party imports
from erp_harness.checks.check_tools import CheckTools
from erp_harness.hooks.touched.worker_changes import WorkerChanges
from erp_harness.layout.ci_selection import CiSelection
from erp_harness.models.json_types import JsonTypes


class CheckSelectors:
    """The selectors of the catalogue's rules: the folders and projects a worker's change calls checks for (TKT-13).

    Attributes:
        PNPM_WORKSPACE_FILES (Tuple[str, ...]): The files of the pnpm workspace.
        HARNESS_PREFIXES (Tuple[str, ...]): The folders of the harness's Python, judged by ``tests/conventions``.
        REPOSITORY_TESTS (str): The repository's test folder, never run whole by the hook.
        CONVENTIONS (str): The tests of the rules of ``AGENT.md``, run when package or harness code changed.
        TEST_MODULE (re.Pattern[str]): A test module, run by itself; any other test file loads its folder.
        notes (List[str]): The notes for the person, in the order they arise: the hook prints them on stderr.
        ci (CiSelection): CI's selection of the changed parts, from ``detect_changes.py`` of the tree checked.
        logger (Logger): Logger instance.

    Notes:
        - ``python-tests``: the tests of the change's own parts, never the whole ``tests/`` (2026-12-01): each changed
          package's own ``tests/``, the folder of each changed repository test, and ``tests/conventions`` when package
          or harness code changed. The hook ran CI's selection before, the whole repository suite for any file under
          ``.claude/``, ``tests/`` or ``.github/`` and every package's tests for a shared change, in up to 8 worktrees
          at once; the verifier's ``checks.py`` still runs that full selection, once, as the gate (TKT-6).
        - ``frontends``: the front-end projects ``detect_changes.py`` selects (a shared package selects every front
          end).
        - ``pnpm-workspace``: a change to a front end or to the workspace files, once the pnpm workspace exists.
        - ``test-roots``: the test files the task wrote, grouped by the folder pytest runs them from.
    """

    PNPM_WORKSPACE_FILES: ClassVar[Tuple[str, ...]] = ("package.json", "pnpm-workspace.yaml", "pnpm-lock.yaml")
    HARNESS_PREFIXES: ClassVar[Tuple[str, ...]] = (".claude/", ".github/scripts/")
    REPOSITORY_TESTS: ClassVar[str] = "tests"
    CONVENTIONS: ClassVar[str] = "tests/conventions"
    TEST_MODULE: ClassVar[re.Pattern[str]] = re.compile(r"(^|/)test_[^/]*\.py$|_test\.py$")

    def __init__(self, notes: List[str], ci: Optional[CiSelection] = None, logger: Optional[Logger] = None) -> None:
        """Create the selectors.

        Args:
            notes (List[str]): The notes for the person, shared with the other parts of the hook.
            ci (Optional[CiSelection]): CI's selection of the changed parts. Defaults to a new one.
            logger (Optional[Logger]): Logger instance.
        """
        self.notes = notes
        self.ci = ci if ci else CiSelection()
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _detect_changes(self, root: Path, files: List[str]) -> JsonTypes.Object:
        """Return what CI selects for these files, from ``detect_changes.py`` of the tree checked.

        Args:
            root (Path): The tree checked.
            files (List[str]): The worker's files.

        Returns:
            JsonTypes.Object: Each key CI's selection prints, with its JSON value, or nothing.
        """
        selected = self.ci.select(root, files)
        if self.ci.failure:
            self.logger.debug("%s did not run.", self.ci.DETECT_CHANGES)
            self.notes.append(f"note: {self.ci.DETECT_CHANGES} did not run ({self.ci.failure}).")
        return selected

    def _package_folder(self, name: str, checks: Optional[CheckTools]) -> Optional[str]:
        """Return the Python package folder (D438) of a file, through the verifier's ``package_of``.

        Args:
            name (str): The file.
            checks (Optional[CheckTools]): The parts of the verifier's checks, when given.

        Returns:
            Optional[str]: The package folder, or ``None``.
        """
        return checks.packages.package_of(name) if checks is not None else None

    def _python_tests(self, root: Path, files: List[str], checks: Optional[CheckTools]) -> List[str]:
        """Return the test folders of the change's own parts, each run on its own, never the whole ``tests/``.

        Args:
            root (Path): The worktree.
            files (List[str]): The worker's files.
            checks (Optional[CheckTools]): The parts of the verifier's checks, when given.

        Returns:
            List[str]: The test folders, sorted, none inside another.
        """
        folders: Set[str] = set()
        conventions = False
        for name in files:
            if not name.endswith(".py"):
                continue
            package = self._package_folder(name, checks)
            if package:
                conventions = True
                if (root / package / "tests").is_dir():
                    folders.add(f"{package}/tests")
            elif name.startswith(self.HARNESS_PREFIXES):
                conventions = True
            elif name.startswith(f"{self.REPOSITORY_TESTS}/"):
                folder = str(PurePosixPath(name).parent)
                if folder != self.REPOSITORY_TESTS and (root / folder).is_dir():
                    folders.add(folder)
        if conventions and (root / self.CONVENTIONS).is_dir():
            folders.add(self.CONVENTIONS)
        found = sorted(folder for folder in folders if not any(folder.startswith(f"{other}/") for other in folders))
        self.logger.debug("Selected %d Python test folders for %d files.", len(found), len(files))
        return found

    def _test_roots(self, files: List[str], checks: Optional[CheckTools]) -> Dict[Tuple[str, ...], List[str]]:
        """Group the Python test files the task wrote by the folder pytest runs them from.

        Args:
            files (List[str]): The worker's files.
            checks (Optional[CheckTools]): The parts of the verifier's checks, when given.

        Returns:
            Dict[Tuple[str, ...], List[str]]: For each folder, its test modules; a helper loads its folder.
        """
        groups: Dict[Tuple[str, ...], List[str]] = {}
        for name in files:
            if not name.endswith(".py") or not WorkerChanges.TESTS_PATTERN.search(name):
                continue
            package = self._package_folder(name, checks)
            folder = f"{package}/tests" if package and name.startswith(f"{package}/tests/") else "tests"
            member = name if self.TEST_MODULE.search(name) else str(Path(name).parent)
            members = groups.setdefault((folder,), [])
            if member not in members:
                members.append(member)
        self.logger.debug("Grouped the test files of the task in %d folders.", len(groups))
        return groups

    ############################
    # Publicly Exposed Methods #
    ############################

    def select(
        self, kind: str, root: Path, files: List[str], checks: Optional[CheckTools]
    ) -> Dict[Tuple[str, ...], List[str]]:
        """Return the groups a selector picks, each with the files it covers.

        Args:
            kind (str): The selector: ``python-tests``, ``frontends``, ``pnpm-workspace`` or ``test-roots``.
            root (Path): The tree checked.
            files (List[str]): The worker's files.
            checks (Optional[CheckTools]): The parts of the verifier's checks, when given.

        Returns:
            Dict[Tuple[str, ...], List[str]]: For each group, its captured values and its files; nothing for an
            unknown selector.
        """
        self.logger.debug("Selecting with the selector %s.", kind)
        if kind == "python-tests":
            return {(folder,): [] for folder in self._python_tests(root, files, checks)}
        if kind == "frontends":
            value = self._detect_changes(root, files).get(self.ci.TYPESCRIPT)
            return {(str(folder),): [] for folder in value} if isinstance(value, list) else {}
        if kind == "pnpm-workspace":
            touched = any(name.startswith("frontend/") or name in self.PNPM_WORKSPACE_FILES for name in files)
            return {(): []} if touched else {}
        if kind == "test-roots":
            return self._test_roots(files, checks)
        return {}
