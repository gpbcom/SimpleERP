from __future__ import annotations

# Standard library imports
import os
import posixpath
import re
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, FrozenSet, List, Optional, Tuple

# First-party imports
from erp_harness.layout.models.exceptions import SEServiceMoveError
from erp_harness.layout.models.service_move_report import ServiceMoveReport
from erp_harness.layout.paths.retired_lines import RetiredLines


class ServiceMove:
    """Move the services from ``backend/services/<service>/`` to ``backend/<service>/`` and rewrite the paths (D576).

    Attributes:
        OLD_FOLDER (str): The folder the services leave.
        NEW_FOLDER (str): The folder they move to.
        SERVICE_MARKER (str): The file that makes a folder a service.
        SCOPE (Tuple[str, ...]): The paths, folders ending in ``/``, whose files are rewritten.
        LEFT_OUT (Tuple[str, ...]): The paths of the scope that are never rewritten.
        SKIPPED_PARTS (FrozenSet[str]): The folder names that are never entered.
        TICKETS (str): The folder of the tickets' documents.
        LINK_PATTERNS (Tuple[re.Pattern[str], ...]): The relative links of a Markdown file, the target in group 2.
        LINE_PATTERN (re.Pattern[str]): One line of a text, its line ending included.
        EXTERNAL_PATTERN (re.Pattern[str]): A link target that is no relative path.
        TARGET_PATTERN (re.Pattern[str]): A link target split into its path and its query or fragment.
        root (Path): The root of the repository.
        skipped (List[str]): The files, relative to the root, left untouched.
        retired (RetiredLines): Decides every line.
        logger (Logger): Logger instance.

    Notes:
        - **The retired-path rules are those of ``RetiredLines``**: they are never written a second time here.
        - Run again, it does nothing twice: no service is left to move, and a rewritten line names no retired path.
    """

    OLD_FOLDER: ClassVar[str] = "backend/services"
    NEW_FOLDER: ClassVar[str] = "backend"
    SERVICE_MARKER: ClassVar[str] = "Dockerfile"
    SCOPE: ClassVar[Tuple[str, ...]] = (
        "docs/",
        "backend/",
        "frontend/",
        "infra/",
        "bruno/",
        "tests/layout/",
        "tests/infra/",
        ".github/workflows/",
        ".github/dependabot.yml",
        "AGENT.md",
        "CLAUDE.md",
        "CONTRIBUTING.md",
        "README.md",
        "compose.e2e.yaml",
        "pyproject.toml",
    )
    LEFT_OUT: ClassVar[Tuple[str, ...]] = (
        "docs/tickets/",
        "docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md",
    )
    SKIPPED_PARTS: ClassVar[FrozenSet[str]] = frozenset(
        {"node_modules", ".git", ".venv", "__pycache__", "dist", ".graphify"}
    )
    TICKETS: ClassVar[str] = "docs/tickets"
    LINK_PATTERNS: ClassVar[Tuple[re.Pattern[str], ...]] = (
        re.compile(r"(\]\()([^)\s]+)"),
        re.compile(r'(href=")([^"]*)'),
        re.compile(r'(src=")([^"]*)'),
    )
    LINE_PATTERN: ClassVar[re.Pattern[str]] = re.compile(r"[^\n]*\n|[^\n]+")
    EXTERNAL_PATTERN: ClassVar[re.Pattern[str]] = re.compile(r"^([A-Za-z][A-Za-z0-9+.-]*:|#|/|<|$)")
    TARGET_PATTERN: ClassVar[re.Pattern[str]] = re.compile(r"^([^?#]*)(.*)$", re.DOTALL)

    def __init__(
        self,
        root: Path,
        skipped: Optional[List[str]] = None,
        retired: Optional[RetiredLines] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the move.

        Args:
            root (Path): The root of the repository.
            skipped (Optional[List[str]]): The files, relative to the root, left untouched.
            retired (Optional[RetiredLines]): Decides every line. Defaults to a new one.
            logger (Optional[Logger]): Logger instance.
        """
        self.root = root
        self.skipped = list(skipped) if skipped else []
        self.retired = retired if retired else RetiredLines()
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _walk(self, folder: Path) -> List[str]:
        """List the files under a folder, relative to the root, leaving out the skipped parts.

        Args:
            folder (Path): The folder.

        Returns:
            List[str]: The files, in posix form.
        """
        found: List[str] = []
        for current, names, files in os.walk(folder):
            names[:] = [name for name in names if name not in self.SKIPPED_PARTS]
            for name in files:
                found.append((Path(current) / name).relative_to(self.root).as_posix())
        self.logger.debug("Found %d files under %s.", len(found), folder)
        return found

    def _covered(self) -> List[str]:
        """List the files that ``rewrite`` covers: in the scope, not left out and not skipped.

        Returns:
            List[str]: The files, sorted.
        """
        found: List[str] = []
        for entry in self.SCOPE:
            path = self.root / entry
            if entry.endswith("/"):
                if path.is_dir():
                    found.extend(self._walk(path))
            elif path.is_file():
                found.append(entry)
        kept = [name for name in set(found) if not name.startswith(self.LEFT_OUT) and name not in self.skipped]
        self.logger.debug("The rewrite covers %d files.", len(kept))
        return sorted(kept)

    def _read(self, name: str) -> Optional[str]:
        """Read a file as UTF-8, without any translation of its line endings.

        Args:
            name (str): The file, relative to the root.

        Returns:
            Optional[str]: Its text, or ``None`` when it does not decode.
        """
        try:
            return (self.root / name).read_bytes().decode("utf-8")
        except UnicodeDecodeError:
            self.logger.warning("Leaving %s as it is: it is not UTF-8.", name)
            return None

    def _rewrite_files(self, names: List[str]) -> List[str]:
        """Rewrite the text of files and return those that changed.

        Args:
            names (List[str]): The files, relative to the root.

        Returns:
            List[str]: The changed files, sorted.
        """
        changed: List[str] = []
        for name in names:
            text = self._read(name)
            if text is None:
                continue
            rewritten = self.rewrite_text(text)
            if rewritten != text:
                (self.root / name).write_bytes(rewritten.encode("utf-8"))
                changed.append(name)
                self.logger.info("Rewrote %s.", name)
        return sorted(changed)

    def _new_place(self, path: str, moves: List[Tuple[str, str]]) -> str:
        """Map a path that may be inside a moved folder to its place after the move.

        Args:
            path (str): The path, relative to the root.
            moves (List[Tuple[str, str]]): The ``(old, new)`` folders.

        Returns:
            str: The new path.
        """
        for old, new in moves:
            if path == old or path.startswith(old + "/"):
                return new + path[len(old) :]
        return path

    def _old_place(self, path: str, moves: List[Tuple[str, str]]) -> str:
        """Map a path inside a moved folder back to where it was before the move.

        Args:
            path (str): The path, relative to the root.
            moves (List[Tuple[str, str]]): The ``(old, new)`` folders.

        Returns:
            str: The old path.
        """
        for old, new in moves:
            if path == new or path.startswith(new + "/"):
                return old + path[len(new) :]
        return path

    def _relink_target(self, target: str, old_dir: str, new_dir: str, moves: List[Tuple[str, str]]) -> str:
        """Rewrite one relative link target so that it opens the same file as before the move.

        Args:
            target (str): The link target.
            old_dir (str): The folder of the file before the move, relative to the root.
            new_dir (str): The folder of the file after the move, relative to the root.
            moves (List[Tuple[str, str]]): The ``(old, new)`` folders.

        Returns:
            str: The new target, or the target itself when it needs no change.
        """
        if self.EXTERNAL_PATTERN.match(target):
            return target
        split = self.TARGET_PATTERN.match(target)
        if split is None or not split.group(1):
            return target
        path, rest = split.group(1), split.group(2)
        old_target = posixpath.normpath(posixpath.join(old_dir, path))
        new_target = self._new_place(old_target, moves)
        relative = posixpath.relpath(new_target, new_dir)
        if relative == posixpath.normpath(path):
            return target
        if path.endswith("/"):
            relative += "/"
        self.logger.debug("Relinked %s to %s.", target, relative)
        return relative + rest

    def _relink_text(self, text: str, old_dir: str, new_dir: str, moves: List[Tuple[str, str]]) -> str:
        """Rewrite the relative links of a text.

        Args:
            text (str): The text.
            old_dir (str): The folder of the file before the move, relative to the root.
            new_dir (str): The folder of the file after the move, relative to the root.
            moves (List[Tuple[str, str]]): The ``(old, new)`` folders.

        Returns:
            str: The text with its links rewritten.
        """
        for pattern in self.LINK_PATTERNS:
            pieces: List[str] = []
            last = 0
            for found in pattern.finditer(text):
                pieces.append(text[last : found.start(2)])
                pieces.append(self._relink_target(found.group(2), old_dir, new_dir, moves))
                last = found.end(2)
            pieces.append(text[last:])
            text = "".join(pieces)
        return text

    ############################
    # Publicly Exposed Methods #
    ############################

    def services(self) -> List[str]:
        """List the services still under ``backend/services/``.

        Returns:
            List[str]: The sorted ``backend/services/<name>`` of every visible folder that holds a ``Dockerfile``.
        """
        folder = self.root / self.OLD_FOLDER
        if not folder.is_dir():
            return []
        found = [
            f"{self.OLD_FOLDER}/{path.name}"
            for path in folder.iterdir()
            if path.is_dir() and not path.name.startswith(".") and (path / self.SERVICE_MARKER).is_file()
        ]
        self.logger.debug("Found %d services under %s.", len(found), self.OLD_FOLDER)
        return sorted(found)

    def rewrite_text(self, text: str) -> str:
        """Rewrite the retired paths of a text, line by line.

        Args:
            text (str): The text.

        Returns:
            str: The text, with its line endings kept.
        """
        return "".join(self.retired.rewrite_line(line) for line in self.LINE_PATTERN.findall(text))

    def move(self) -> List[Tuple[str, str]]:
        """Rename each service folder to ``backend/<name>``.

        Returns:
            List[Tuple[str, str]]: The sorted ``(old, new)`` pairs, or none when nothing is left to move.

        Raises:
            SEServiceMoveError: When a target already exists. Nothing is moved then.
        """
        pairs = [(old, f"{self.NEW_FOLDER}/{old.rsplit('/', 1)[1]}") for old in self.services()]
        for _, new in pairs:
            if (self.root / new).exists():
                self.logger.error("Cannot move a service: %s already exists.", new)
                raise SEServiceMoveError(f"Cannot move a service: {new} already exists.")
        for old, new in pairs:
            (self.root / old).rename(self.root / new)
            self.logger.info("Moved %s to %s.", old, new)
        return pairs

    def relink(self, moves: List[Tuple[str, str]]) -> List[str]:
        """Rewrite the relative links of the Markdown files of the moved folders.

        Args:
            moves (List[Tuple[str, str]]): The ``(old, new)`` folders.

        Returns:
            List[str]: The changed files, sorted.
        """
        changed: List[str] = []
        for _, new in moves:
            for name in self._walk(self.root / new):
                if not name.endswith(".md"):
                    continue
                text = self._read(name)
                if text is None:
                    continue
                old_dir = posixpath.dirname(self._old_place(name, moves))
                relinked = self._relink_text(text, old_dir, posixpath.dirname(name), moves)
                if relinked != text:
                    (self.root / name).write_bytes(relinked.encode("utf-8"))
                    changed.append(name)
                    self.logger.info("Relinked %s.", name)
        return sorted(changed)

    def rewrite(self, tickets: Optional[List[str]] = None) -> List[str]:
        """Rewrite the retired paths of the files of the scope, or of some tickets' documents.

        Args:
            tickets (Optional[List[str]]): The ticket IDs whose ``docs/tickets/<ID>/`` only is rewritten.

        Returns:
            List[str]: The changed files, sorted.
        """
        if tickets is None:
            return self._rewrite_files(self._covered())
        names: List[str] = []
        for ticket in tickets:
            folder = self.root / self.TICKETS / ticket
            if folder.is_dir():
                names.extend(self._walk(folder))
        return self._rewrite_files(sorted(name for name in set(names) if name not in self.skipped))

    def remaining(self) -> List[str]:
        """List the lines of the covered files that still name a retired path.

        Returns:
            List[str]: The ``<path>:<line>: <text>`` of each line that would still name a retired path once rewritten.
        """
        found: List[str] = []
        for name in self._covered():
            text = self._read(name)
            if text is None:
                continue
            for number, line in enumerate(text.splitlines(), start=1):
                rewritten = self.retired.rewrite_line(line)
                if self.retired.names_retired(rewritten) and not self.retired.records_move(rewritten):
                    found.append(f"{name}:{number}: {line}")
        self.logger.debug("%d lines still name a retired path.", len(found))
        return found

    def apply(self) -> ServiceMoveReport:
        """Move the services, relink their documents, rewrite the paths and list what remains.

        Returns:
            ServiceMoveReport: What was done.
        """
        moves = self.move()
        relinked = self.relink(moves)
        rewritten = self.rewrite()
        remaining = self.remaining()
        self.logger.info("Moved %d services and rewrote %d files.", len(moves), len(rewritten))
        return ServiceMoveReport(tuple(moves), tuple(relinked), tuple(rewritten), tuple(remaining))
