from __future__ import annotations

# Standard library imports
import ast
from pathlib import Path
from typing import ClassVar, List, Optional, Tuple, Union

FunctionNode = Union[ast.FunctionDef, ast.AsyncFunctionDef]


class InternalHelperScanner:
    """Find the methods under an "Internal Helpers Methods" banner whose name has no leading underscore.

    Attributes:
        BANNER (str): The text of the banner that opens a class's internal helpers.
        PUBLIC_BANNER (str): The text of the banner that closes them.
        ROOTS (Tuple[str, ...]): The folders scanned, relative to the root.
        SKILL_SCRIPTS (str): The glob of the skills' script folders.
        EXCLUDED (Tuple[str, ...]): The folder names never scanned.
        root (Path): The repository root.
    """

    BANNER: ClassVar[str] = "Internal Helpers Methods"
    PUBLIC_BANNER: ClassVar[str] = "Publicly Exposed Methods"
    ROOTS: ClassVar[Tuple[str, ...]] = (
        "backend",
        "plugins",
        "sdk",
        "tests",
        ".claude/scripts",
        ".claude/hooks",
        ".github/scripts",
    )
    SKILL_SCRIPTS: ClassVar[str] = ".claude/skills/*/scripts"
    EXCLUDED: ClassVar[Tuple[str, ...]] = (".venv", "venv", "node_modules", "__pycache__", ".git")

    def __init__(self, root: Path) -> None:
        """Remember the root to scan.

        Args:
            root (Path): The repository root.
        """
        self.root = root

    ############################
    # Internal Helpers Methods #
    ############################

    def _folders(self) -> List[Path]:
        """List the folders to scan.

        Returns:
            List[Path]: The existing folders of ``ROOTS`` and of the skills' scripts.
        """
        folders = [self.root / name for name in self.ROOTS]
        folders.extend(sorted(self.root.glob(self.SKILL_SCRIPTS)))
        return [folder for folder in folders if folder.is_dir()]

    def _files(self) -> List[Path]:
        """List the Python files to scan.

        Returns:
            List[Path]: Every Python file, virtual environments and ``node_modules`` left out.
        """
        files: List[Path] = []
        for folder in self._folders():
            for path in folder.rglob("*.py"):
                if not set(path.relative_to(self.root).parts) & set(self.EXCLUDED):
                    files.append(path)
        return sorted(set(files))

    def _banner_line(self, lines: List[str], first: int, last: int, banner: str, skipped: List[Tuple[int, int]]) -> int:
        """Find the first comment line holding a banner within a class.

        Args:
            lines (List[str]): The source lines.
            first (int): The first line of the class, 1-based.
            last (int): The last line of the class, 1-based.
            banner (str): The banner text.
            skipped (List[Tuple[int, int]]): The line ranges of the nested classes.

        Returns:
            int: The line of the banner, or 0 when there is none.
        """
        for number in range(first, last + 1):
            text = lines[number - 1].strip()
            inside = any(start <= number <= end for start, end in skipped)
            if text.startswith("#") and banner in text and not inside:
                return number
        return 0

    def _class_breaches(self, node: ast.ClassDef, lines: List[str], name: str) -> List[str]:
        """List the breaches of one class.

        Args:
            node (ast.ClassDef): The class.
            lines (List[str]): The source lines of its file.
            name (str): The path of the file, relative to the root.

        Returns:
            List[str]: One ``path:line Class.method`` per breach.
        """
        last = node.end_lineno if node.end_lineno else node.lineno
        skipped: List[Tuple[int, int]] = [
            (child.lineno, child.end_lineno if child.end_lineno else child.lineno)
            for child in node.body
            if isinstance(child, ast.ClassDef)
        ]
        opening = self._banner_line(lines, node.lineno, last, self.BANNER, skipped)
        if not opening:
            return []
        closing: Optional[int] = self._banner_line(lines, opening + 1, last, self.PUBLIC_BANNER, skipped) or None
        found: List[str] = []
        for child in node.body:
            if not isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            first = min([child.lineno] + [decorator.lineno for decorator in child.decorator_list])
            if first > opening and (closing is None or first < closing) and not child.name.startswith("_"):
                found.append(f"{name}:{child.lineno} {node.name}.{child.name}")
        return found

    def _file_breaches(self, path: Path) -> List[str]:
        """List the breaches of one file.

        Args:
            path (Path): The file.

        Returns:
            List[str]: One ``path:line Class.method`` per breach, none when the file cannot be parsed.
        """
        text = path.read_text(encoding="utf-8")
        try:
            tree = ast.parse(text)
        except SyntaxError:
            return []
        lines = text.splitlines()
        name = path.relative_to(self.root).as_posix()
        found: List[str] = []
        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                found.extend(self._class_breaches(node, lines, name))
        return found

    ############################
    # Publicly Exposed Methods #
    ############################

    def breaches(self) -> List[str]:
        """List every method under an internal helpers banner without a leading underscore.

        Returns:
            List[str]: One ``path:line Class.method`` per breach, sorted.
        """
        found: List[str] = []
        for path in self._files():
            found.extend(self._file_breaches(path))
        return sorted(found)
