from __future__ import annotations

# Standard library imports
import os
from logging import Logger, getLogger
from typing import ClassVar, List, Optional, Tuple

# First-party imports
from erp_harness.checks.kinds.code_check import CodeCheck
from erp_harness.checks.kinds.python_packages import PythonPackages
from erp_harness.checks.ticket_checks import TicketChecks


class PythonChecks(CodeCheck):
    """The checks of the Python project files a ticket changed: ruff, mypy and pytest, as ``AGENT.md`` and CI run them.

    Attributes:
        PROJECT_PREFIXES (Tuple[str, ...]): The folders of the project code, the layout of decision D438.
        HARNESS_PREFIXES (Tuple[str, ...]): The folders of the harness and CI Python, which CI's ``repository`` job
            lints and tests with ``tests/``.
        packages (PythonPackages): The Python packages, their test folders and the pytest command.
        logger (Logger): Logger instance.

    Notes:
        Each source folder is a module root, as CI's ``check_python_project.sh`` gives each project (``MYPYPATH``):
        with ``explicit_package_bases`` and no ``mypy_path``, mypy would also name a library's file after its path
        from the root (``backend.shared.<lib>.src.erp_<lib>``) and refuse it as found twice (TKT-6).

        A change to the harness or CI Python (``.claude/``, ``.github/scripts/``) gets what CI's ``repository`` job
        runs for it: ``ruff check`` and ``ruff format --check`` on the changed files and ``pytest tests``. CI runs no
        mypy there, so a change that touches no project code gets none, and no package's own tests (TKT-6, TKT-33).
    """

    PROJECT_PREFIXES: ClassVar[Tuple[str, ...]] = (
        "backend/",
        "frontend/",
        "plugins/",
        "sdk/",
        "infra/",
        "packs/",
        "tests/",
    )
    HARNESS_PREFIXES: ClassVar[Tuple[str, ...]] = (".claude/", ".github/scripts/")

    def __init__(self, packages: Optional[PythonPackages] = None, logger: Optional[Logger] = None) -> None:
        """Create the Python checks.

        Args:
            packages (Optional[PythonPackages]): The Python packages. Defaults to new ones.
            logger (Optional[Logger]): Logger instance.
        """
        self.packages = packages if packages else PythonPackages()
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def apply(self, checks: TicketChecks, changed: List[str]) -> None:
        """Run ruff, mypy and pytest on the Python project files the ticket changed.

        Args:
            checks (TicketChecks): The checks of the ticket.
            changed (List[str]): The files the ticket changed.
        """
        root = checks.root
        files = [
            f
            for f in changed
            if f.endswith(".py") and f.startswith(self.PROJECT_PREFIXES + self.HARNESS_PREFIXES) and (root / f).exists()
        ]
        if not files:
            checks.skip("python", "no Python project file changed")
            return
        checks.check("ruff check", ["uv", "run", "ruff", "check", *files], files[0])
        checks.check("ruff format", ["uv", "run", "ruff", "format", "--check", *files], files[0])
        if all(f.startswith(self.HARNESS_PREFIXES) for f in files):
            checks.skip("mypy", "not run, CI runs no mypy on the harness and CI scripts")
        else:
            globs = self.packages.MYPY_SOURCE_GLOBS
            sources = sorted(str(p.relative_to(root)) for pattern in globs for p in root.glob(pattern))
            if sources:
                checks.check(
                    "mypy",
                    ["uv", "run", "--all-packages", "mypy", *sources],
                    sources[0],
                    env={"MYPYPATH": os.pathsep.join(sources)},
                )
            else:
                checks.skip("mypy", f"not run, no source folder in the tree ({', '.join(globs)})")
        folders = self.packages.test_folders(changed, root)
        if not folders:
            checks.skip("pytest", "no test folder in the tree")
        for folder in folders:
            name = "pytest" if folder == "tests" else f"pytest {folder.removesuffix('/tests')}"
            checks.check(name, self.packages.pytest_command(folder, root), folder)
        self.logger.debug("Checked %d Python files.", len(files))
