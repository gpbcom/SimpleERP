from __future__ import annotations

# Standard library imports
import json
import re
import subprocess
import sys
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Set, Tuple

# First-party imports
from erp_harness.checks.check_tools import CheckTools
from erp_harness.hooks.touched.worker_changes import WorkerChanges


class CheckSelectors:
    """The selectors of the catalogue's rules: the folders and projects a worker's change calls checks for (TKT-13).

    Attributes:
        DETECT_CHANGES (str): CI's selection of the changed parts, relative to the tree checked.
        TIMEOUT_S (int): How long CI's selection may run.
        PROJECT_PREFIXES (Tuple[str, ...]): The folders of project code, whose Python files select tests.
        PNPM_WORKSPACE_FILES (Tuple[str, ...]): The files of the pnpm workspace.
        TEST_MODULE (re.Pattern[str]): A test module, run by itself; any other test file loads its folder.
        notes (List[str]): The notes for the person, in the order they arise: the hook prints them on stderr.
        logger (Logger): Logger instance.

    Notes:
        - ``python-tests``: the test folders the change selects, as the verifier (``checks.py``: ``tests/`` and each
          changed package's ``tests/``, every package for a shared change) and CI (``detect_changes.py``: the
          repository tests, the services and packages) select them.
        - ``frontends``: the front-end projects ``detect_changes.py`` selects (a shared package selects every front
          end).
        - ``pnpm-workspace``: a change to a front end or to the workspace files, once the pnpm workspace exists.
        - ``test-roots``: the test files the task wrote, grouped by the folder pytest runs them from.
    """

    DETECT_CHANGES: ClassVar[str] = ".github/scripts/changes/detect_changes.py"
    TIMEOUT_S: ClassVar[int] = 600
    PROJECT_PREFIXES: ClassVar[Tuple[str, ...]] = (
        "backend/",
        "frontend/",
        "plugins/",
        "sdk/",
        "infra/",
        "packs/",
        "tests/",
    )
    PNPM_WORKSPACE_FILES: ClassVar[Tuple[str, ...]] = ("package.json", "pnpm-workspace.yaml", "pnpm-lock.yaml")
    TEST_MODULE: ClassVar[re.Pattern[str]] = re.compile(r"(^|/)test_[^/]*\.py$|_test\.py$")

    def __init__(self, notes: List[str], logger: Optional[Logger] = None) -> None:
        """Create the selectors.

        Args:
            notes (List[str]): The notes for the person, shared with the other parts of the hook.
            logger (Optional[Logger]): Logger instance.
        """
        self.notes = notes
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _detect_changes(self, root: Path, files: List[str]) -> Dict[str, object]:
        """Return what CI selects for these files, from ``detect_changes.py`` of the tree checked.

        Args:
            root (Path): The tree checked.
            files (List[str]): The worker's files.

        Returns:
            Dict[str, object]: Each key CI's selection prints, with its JSON value, or nothing.
        """
        script = root / self.DETECT_CHANGES
        if not script.is_file() or not files:
            return {}
        try:
            result = subprocess.run(
                [sys.executable, str(script), "--root", str(root)],
                cwd=root,
                input="\n".join(files),
                capture_output=True,
                text=True,
                timeout=self.TIMEOUT_S,
                check=False,
            )
        except (OSError, subprocess.TimeoutExpired) as error:
            self.logger.info("%s did not run (%s).", self.DETECT_CHANGES, type(error).__name__)
            self.notes.append(f"note: {self.DETECT_CHANGES} did not run ({type(error).__name__}).")
            return {}
        selected: Dict[str, object] = {}
        for line in result.stdout.splitlines() if result.returncode == 0 else []:
            key, _, value = line.partition("=")
            try:
                selected[key] = json.loads(value)
            except json.JSONDecodeError:
                continue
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
        """Return the test folders the verifier and CI would run for these files, each run on its own.

        Args:
            root (Path): The tree checked.
            files (List[str]): The worker's files.
            checks (Optional[CheckTools]): The parts of the verifier's checks, when given.

        Returns:
            List[str]: The test folders, sorted.
        """
        folders: Set[str] = set()
        python = any(name.endswith(".py") and name.startswith(self.PROJECT_PREFIXES) for name in files)
        if python and checks is not None:
            folders.update(checks.packages.test_folders(files, root))
        selected = self._detect_changes(root, files)
        if selected.get("repository") is True and (root / "tests").is_dir():
            folders.add("tests")
        for key in ("services", "packages"):
            value = selected.get(key)
            for folder in value if isinstance(value, list) else []:
                if (root / str(folder) / "tests").is_dir():
                    folders.add(f"{folder}/tests")
        return sorted(folders)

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
        if kind == "python-tests":
            return {(folder,): [] for folder in self._python_tests(root, files, checks)}
        if kind == "frontends":
            value = self._detect_changes(root, files).get("typescript")
            return {(str(folder),): [] for folder in value} if isinstance(value, list) else {}
        if kind == "pnpm-workspace":
            touched = any(name.startswith("frontend/") or name in self.PNPM_WORKSPACE_FILES for name in files)
            return {(): []} if touched else {}
        if kind == "test-roots":
            return self._test_roots(files, checks)
        return {}
