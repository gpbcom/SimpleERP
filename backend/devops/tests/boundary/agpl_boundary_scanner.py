from __future__ import annotations

import ast
import hashlib
import os
import re
import tomllib
from pathlib import Path
from typing import ClassVar, Dict, FrozenSet, List, Optional, Set

from pydantic import JsonValue


class AgplBoundaryScanner:
    """Find what a closed service copies from, or links to, the AGPL sources.

    Attributes:
        EXTENSIONS (FrozenSet[str]): Suffixes of the code and configuration files that are read.
        DOCKERFILE_PREFIX (str): Prefix of the file names read as Dockerfiles.
        EXCLUDED_DIRS (FrozenSet[str]): Folder names that are never read.
        EXCLUDED_FILES (FrozenSet[str]): File names that are never read (lock files).
        ALLOWED_PACKAGES (FrozenSet[str]): Top-level packages the closed service may import.
        ALLOWED_PROJECTS (FrozenSet[str]): Canonical project names the closed service may depend on.
        MIN_FILE_LINES (int): Fewest normalised lines for a whole-file copy to count.
        WINDOW_LINES (int): Consecutive normalised lines that make a partial copy.
        DEPENDENCY_NAME (re.Pattern[str]): Reads the project name at the start of a requirement.
        closed_root (Path): Root of the closed service.
        agpl_root (Path): Root of the AGPL sources.
    """

    EXTENSIONS: ClassVar[FrozenSet[str]] = frozenset(
        {
            ".py",
            ".pyi",
            ".ts",
            ".tsx",
            ".js",
            ".mjs",
            ".vue",
            ".css",
            ".scss",
            ".html",
            ".sh",
            ".yaml",
            ".yml",
            ".toml",
            ".cfg",
            ".ini",
            ".json",
        }
    )
    DOCKERFILE_PREFIX: ClassVar[str] = "Dockerfile"
    EXCLUDED_DIRS: ClassVar[FrozenSet[str]] = frozenset(
        {
            "docs",
            ".git",
            ".venv",
            "node_modules",
            "__pycache__",
            ".mypy_cache",
            ".ruff_cache",
            ".pytest_cache",
            ".graphify",
            "graphify-out",
            "dist",
            "build",
            "worktrees",
        }
    )
    EXCLUDED_FILES: ClassVar[FrozenSet[str]] = frozenset({"uv.lock", "pnpm-lock.yaml", "package-lock.json"})
    ALLOWED_PACKAGES: ClassVar[FrozenSet[str]] = frozenset({"erp_devops", "erp_models", "common_storage_lib"})
    ALLOWED_PROJECTS: ClassVar[FrozenSet[str]] = frozenset({"erp-models", "common-storage-lib"})
    MIN_FILE_LINES: ClassVar[int] = 5
    WINDOW_LINES: ClassVar[int] = 20
    DEPENDENCY_NAME: ClassVar[re.Pattern[str]] = re.compile(r"^\s*([A-Za-z0-9][A-Za-z0-9._-]*)")

    def __init__(self, closed_root: Path, agpl_root: Path) -> None:
        """Keep the two roots to compare."""
        self.closed_root = closed_root
        self.agpl_root = agpl_root

    def is_read(self, name: str) -> bool:
        """Say whether a file of this name is code or configuration."""
        if name in self.EXCLUDED_FILES:
            return False
        return name.startswith(self.DOCKERFILE_PREFIX) or Path(name).suffix.lower() in self.EXTENSIONS

    def source_files(self, root: Path, skip: Optional[Path]) -> List[Path]:
        """List the files to read under a root, leaving out the excluded folders and the ``skip`` folder."""
        files: List[Path] = []
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = sorted(
                name
                for name in dirnames
                if name not in self.EXCLUDED_DIRS and (skip is None or Path(dirpath, name).resolve() != skip)
            )
            files.extend(Path(dirpath, name) for name in sorted(filenames) if self.is_read(name))
        return files

    def normalise(self, path: Path) -> List[str]:
        """Read a file as stripped lines without the blank ones."""
        text = path.read_text(encoding="utf-8", errors="replace")
        return [line.strip() for line in text.splitlines() if line.strip()]

    def digest(self, lines: List[str]) -> bytes:
        """Hash a run of normalised lines."""
        return hashlib.blake2b("\n".join(lines).encode("utf-8"), digest_size=16).digest()

    def canonical(self, name: str) -> str:
        """Normalise a project name the way packaging does."""
        return re.sub(r"[-_.]+", "-", name).lower()

    def project_name(self, path: Path) -> Optional[str]:
        """Read the normalised ``[project].name`` of a ``pyproject.toml``, if it has one."""
        try:
            name = tomllib.loads(path.read_text(encoding="utf-8")).get("project", {}).get("name")
        except tomllib.TOMLDecodeError:
            return None
        return self.canonical(name) if isinstance(name, str) else None

    def requirement_names(self, requirements: JsonValue) -> Set[str]:
        """Read the project names of a list of requirement strings, leaving out anything else."""
        names: Set[str] = set()
        if isinstance(requirements, list):
            for requirement in requirements:
                match = self.DEPENDENCY_NAME.match(requirement) if isinstance(requirement, str) else None
                if match:
                    names.add(self.canonical(match.group(1)))
        return names

    def dependency_names(self, path: Path) -> Set[str]:
        """Read every project a ``pyproject.toml`` depends on, in every table that can name one."""
        try:
            data = tomllib.loads(path.read_text(encoding="utf-8"))
        except tomllib.TOMLDecodeError:
            return set()
        names: Set[str] = set()
        project = data.get("project", {})
        names |= self.requirement_names(project.get("dependencies"))
        for group in project.get("optional-dependencies", {}).values():
            names |= self.requirement_names(group)
        for group in data.get("dependency-groups", {}).values():
            names |= self.requirement_names(group)
        uv = data.get("tool", {}).get("uv", {})
        names |= self.requirement_names(uv.get("dev-dependencies"))
        names |= {self.canonical(name) for name in uv.get("sources", {})}
        return names

    def imported_packages(self, path: Path) -> Set[str]:
        """Read the top-level packages a Python file imports, or none when it does not parse."""
        try:
            tree = ast.parse(path.read_text(encoding="utf-8", errors="replace"))
        except SyntaxError:
            return set()
        packages: Set[str] = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                packages |= {alias.name.split(".")[0] for alias in node.names}
            elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
                packages.add(node.module.split(".")[0])
        return packages

    def agpl_packages(self, agpl_files: List[Path]) -> Set[str]:
        """Find the top-level packages of the AGPL tree, the folders ``<x>/src/<pkg>/`` with an ``__init__.py``."""
        return {
            path.parent.name for path in agpl_files if path.name == "__init__.py" and path.parent.parent.name == "src"
        } - self.ALLOWED_PACKAGES

    def offenders(self) -> List[str]:
        """List every offence, one line each, naming the closed file and the AGPL file or package.

        Raises:
            FileNotFoundError: When a root is not a folder, so that a wrong path never reads as a clean tree.
        """
        for root in (self.closed_root, self.agpl_root):
            if not root.is_dir():
                raise FileNotFoundError(f"The folder to scan does not exist: {root}")
        closed_files = self.source_files(self.closed_root, None)
        agpl_files = self.source_files(self.agpl_root, self.closed_root.resolve())
        whole: Dict[bytes, str] = {}
        windows: Dict[bytes, str] = {}
        names: Dict[str, str] = {}
        for path in agpl_files:
            relative = path.relative_to(self.agpl_root).as_posix()
            lines = self.normalise(path)
            if len(lines) >= self.MIN_FILE_LINES:
                whole.setdefault(self.digest(lines), relative)
            for start in range(len(lines) - self.WINDOW_LINES + 1):
                windows.setdefault(self.digest(lines[start : start + self.WINDOW_LINES]), relative)
            if path.name == "pyproject.toml":
                name = self.project_name(path)
                if name and name not in self.ALLOWED_PROJECTS:
                    names.setdefault(name, relative)
        packages = self.agpl_packages(agpl_files)
        found: List[str] = []
        for path in closed_files:
            relative = path.relative_to(self.closed_root).as_posix()
            lines = self.normalise(path)
            copied = whole.get(self.digest(lines)) if len(lines) >= self.MIN_FILE_LINES else None
            if copied:
                found.append(f"{relative}: is a copy of the AGPL file {copied}.")
            else:
                for start in range(len(lines) - self.WINDOW_LINES + 1):
                    partial = windows.get(self.digest(lines[start : start + self.WINDOW_LINES]))
                    if partial:
                        found.append(
                            f"{relative}: copies {self.WINDOW_LINES} consecutive lines from the AGPL file {partial}."
                        )
                        break
            if path.suffix == ".py":
                for package in sorted(self.imported_packages(path) & packages):
                    found.append(f"{relative}: imports the AGPL package {package}.")
            if path.name == "pyproject.toml":
                for name in sorted(self.dependency_names(path) & set(names)):
                    found.append(f"{relative}: depends on the AGPL project {name} ({names[name]}).")
        return found
