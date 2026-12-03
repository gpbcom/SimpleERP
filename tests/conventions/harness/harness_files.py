from __future__ import annotations

import tomllib
from pathlib import Path
from typing import ClassVar, Dict, List, Set, Tuple

from tests.conventions.helpers import SKIPPED_FOLDERS


class HarnessFiles:
    """The Python files of the harness in one repository tree, and the backlog of those not converted yet (TKT-33).

    A harness file is a command file, kept at the path that workflows, skills, hooks and agents call, or a file of the
    harness packages: ``erp_harness`` in ``.claude/scripts/`` and ``erp_ci`` in ``.github/scripts/``. The backlog is
    the harness files listed in ``[tool.ruff.lint.per-file-ignores]`` of the tree's ``pyproject.toml``, and nothing
    else: the convention rules skip exactly those, but for the docstring rules, and every other harness file is judged
    like the packages' code.

    Attributes:
        GLOBS (Tuple[str, ...]): Where the harness's Python files are.
        SCRIPT_FOLDERS (Dict[str, str]): For each owner (``.claude``, ``.github``), the folder its command files put on
            ``sys.path``.
        PACKAGES (Dict[str, str]): For each owner, the name of its package, inside its script folder.
        MANIFEST (str): The file that holds the backlog.
        root (Path): The repository tree read.
    """

    GLOBS: ClassVar[Tuple[str, ...]] = (
        ".claude/scripts/**/*.py",
        ".claude/hooks/**/*.py",
        ".claude/skills/*/scripts/*.py",
        ".github/scripts/**/*.py",
    )
    SCRIPT_FOLDERS: ClassVar[Dict[str, str]] = {".claude": ".claude/scripts", ".github": ".github/scripts"}
    PACKAGES: ClassVar[Dict[str, str]] = {".claude": "erp_harness", ".github": "erp_ci"}
    MANIFEST: ClassVar[str] = "pyproject.toml"

    def __init__(self, root: Path) -> None:
        self.root = root

    ############################
    # Internal Helpers Methods #
    ############################

    def _ignores(self) -> Dict[str, List[str]]:
        """Return the ruff per-file ignores of the tree's ``pyproject.toml``, empty when it has none."""
        manifest = self.root / self.MANIFEST
        if not manifest.is_file():
            return {}
        lint = tomllib.loads(manifest.read_text(encoding="utf-8")).get("tool", {}).get("ruff", {}).get("lint", {})
        ignores = lint.get("per-file-ignores", {})
        return {str(key): list(value) for key, value in ignores.items()} if isinstance(ignores, dict) else {}

    def _relative(self, path: Path) -> str:
        return path.relative_to(self.root).as_posix()

    ############################
    # Publicly Exposed Methods #
    ############################

    def all_files(self) -> List[Path]:
        """Return every harness Python file of the tree, converted or not."""
        found: Set[Path] = set()
        for pattern in self.GLOBS:
            for path in self.root.glob(pattern):
                if path.is_file() and not SKIPPED_FOLDERS & set(path.relative_to(self.root).parts[:-1]):
                    found.add(path)
        return sorted(found)

    def backlog(self) -> Dict[str, List[str]]:
        """Return each harness entry of the per-file ignores, with its ignores: the files not converted yet."""
        return {key: value for key, value in self._ignores().items() if key.split("/")[0] in self.SCRIPT_FOLDERS}

    def converted(self) -> List[Path]:
        """Return every harness file that is not in the backlog: the files the convention rules judge."""
        backlog = set(self.backlog())
        return [path for path in self.all_files() if self._relative(path) not in backlog]

    def stale_backlog(self) -> List[str]:
        """Return each backlog entry that names no command file of the tree: a removed file, a glob, a package file."""
        commands = {self._relative(path) for path in self.all_files() if self.is_command_file(path)}
        return sorted(entry for entry in self.backlog() if entry not in commands)

    def uneven_backlog(self) -> List[str]:
        """Return each backlog entry whose ignores differ from the first entry of the same owner."""
        first: Dict[str, List[str]] = {}
        uneven: List[str] = []
        for entry, ignores in sorted(self.backlog().items()):
            owner = entry.split("/")[0]
            first.setdefault(owner, ignores)
            if sorted(ignores) != sorted(first[owner]):
                uneven.append(f"{entry} ignores {ignores}, not {first[owner]}")
        return uneven

    def owner(self, path: Path) -> str:
        """Return the folder that owns a harness file: ``.claude`` or ``.github``."""
        return path.relative_to(self.root).parts[0]

    def script_folder(self, path: Path) -> Path:
        """Return the folder that a harness file's command files put on ``sys.path``."""
        return self.root / self.SCRIPT_FOLDERS[self.owner(path)]

    def package(self, path: Path) -> str:
        """Return the name of the package of a harness file's owner."""
        return self.PACKAGES[self.owner(path)]

    def is_package_file(self, path: Path) -> bool:
        return (self.script_folder(path) / self.package(path)) in path.parents

    def is_command_file(self, path: Path) -> bool:
        return not self.is_package_file(path)
