from __future__ import annotations

# Standard library imports
import shutil
import subprocess
from logging import Logger, getLogger
from pathlib import Path
from types import ModuleType
from typing import ClassVar, Dict, List, Optional, Tuple

# First-party imports
from erp_harness.hooks.harness_script_loader import HarnessScriptLoader
from erp_harness.tickets.tree.git.git_trees import GitTrees
from erp_harness.tickets.tree.git.ticket_git import TicketGit
from erp_harness.tickets.tree.models.exceptions import SETicketTreeError


class LockRebuilder:
    """The lock files a ticket's commit holds, rebuilt from the ticket's own tree, never the shared checkout's (TKT-5).

    Attributes:
        LOCK_FILES (Tuple[Tuple[str, Tuple[str, ...], Tuple[str, ...]], ...]): Each lock file, the files whose change
            calls for rebuilding it, and the command that rebuilds it.
        LOCK_TIMEOUT_S (int): How long one rebuild may take.
        TAIL_LINES (int): How many lines of a failed rebuild's output the error quotes.
        CHECKS_MODULE (str): The name the verifier's ``checks.py`` is loaded under.
        SCRIPTS (Path): The folder of the harness scripts, ``.claude/scripts``.
        notes (List[str]): The notes for the person, in the order they arise: the command prints them on stderr.
        checks_path (Path): The verifier's ``checks.py``, which makes and removes the clean trees.
        git (TicketGit): Runs git.
        trees (GitTrees): Writes the trees.
        loader (HarnessScriptLoader): Loads ``checks.py``.
        logger (Logger): Logger instance.

    Notes:
        - **Several tickets share the main checkout (TKT-16)**, so its ``uv.lock`` and ``pnpm-lock.yaml`` hold every
          running ticket's changes at once: committed as they are, they carry another ticket's half-built package, or
          miss the ticket's own (T0.03, T0.05, T0.10, T0.12).
        - Each lock is rebuilt in a clean tree of ``HEAD`` holding only the ticket's own files (``uv lock``,
          ``pnpm install --lockfile-only``), and its content is returned for the commit; the shared checkout's lock is
          left as it is, for the other tickets.
        - A missing ``uv`` or ``pnpm`` leaves the lock as it is, with a note (TKT-24).
        - ``checks.py`` is not converted yet (TKT-33): it is read by its path, as the hooks read it.
    """

    LOCK_FILES: ClassVar[Tuple[Tuple[str, Tuple[str, ...], Tuple[str, ...]], ...]] = (
        ("uv.lock", ("pyproject.toml",), ("uv", "lock")),
        (
            "pnpm-lock.yaml",
            ("package.json", "pnpm-workspace.yaml"),
            ("pnpm", "install", "--lockfile-only", "--prefer-offline"),
        ),
    )
    LOCK_TIMEOUT_S: ClassVar[int] = 600
    TAIL_LINES: ClassVar[int] = 12
    CHECKS_MODULE: ClassVar[str] = "erp_ticket_tree_checks"
    SCRIPTS: ClassVar[Path] = Path(__file__).resolve().parents[4]

    def __init__(
        self,
        notes: List[str],
        checks_path: Optional[Path] = None,
        git: Optional[TicketGit] = None,
        trees: Optional[GitTrees] = None,
        loader: Optional[HarnessScriptLoader] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the rebuild of the locks.

        Args:
            notes (List[str]): The notes for the person, shared with the other parts of the command.
            checks_path (Optional[Path]): The verifier's ``checks.py``. Defaults to the one of this harness.
            git (Optional[TicketGit]): Runs git. Defaults to a new one.
            trees (Optional[GitTrees]): Writes the trees. Defaults to new ones on ``git``.
            loader (Optional[HarnessScriptLoader]): Loads ``checks.py``. Defaults to a new one.
            logger (Optional[Logger]): Logger instance.
        """
        self.notes = notes
        self.checks_path = checks_path if checks_path else self.SCRIPTS / "tickets" / "checks.py"
        self.git = git if git else TicketGit()
        self.trees = trees if trees else GitTrees(self.git)
        self.loader = loader if loader else HarnessScriptLoader()
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _load_checks(self) -> Optional[ModuleType]:
        """Load the verifier's ``checks.py``, which makes and removes the clean trees.

        Returns:
            Optional[ModuleType]: The module, or ``None`` when it cannot be loaded.
        """
        try:
            return self.loader.load(self.checks_path, self.CHECKS_MODULE)
        except (ImportError, OSError, SyntaxError) as error:
            self.logger.info("%s could not be loaded (%s).", self.checks_path.name, type(error).__name__)
            self.notes.append(f"note: {self.checks_path.name} could not be loaded ({type(error).__name__}).")
            return None

    def _rebuild(self, tree: Path, lock: str, command: Tuple[str, ...]) -> bytes:
        """Rebuild one lock in a clean tree and return its content.

        Args:
            tree (Path): The clean tree.
            lock (str): The lock file.
            command (Tuple[str, ...]): The command that rebuilds it.

        Returns:
            bytes: The rebuilt lock.

        Raises:
            SETicketTreeError: When the command times out or fails: CI would refuse the lock too.
        """
        try:
            result = subprocess.run(
                list(command), cwd=tree, capture_output=True, text=True, timeout=self.LOCK_TIMEOUT_S, check=False
            )
        except subprocess.TimeoutExpired as error:
            self.logger.info("%s timed out.", " ".join(command))
            raise SETicketTreeError(f"{' '.join(command)} timed out after {self.LOCK_TIMEOUT_S} s.") from error
        if result.returncode != 0:
            self.logger.info("%s exited with %d.", " ".join(command), result.returncode)
            tail = "\n".join((result.stdout + result.stderr).strip().splitlines()[-self.TAIL_LINES :])
            raise SETicketTreeError(
                f"{lock} could not be rebuilt from the ticket's own files with {' '.join(command)}. "  # noqa: E501
                f"Fix the ticket's manifests first:\n{tail}"
            )
        self.logger.info("Rebuilt %s from the ticket's own files.", lock)
        return (tree / lock).read_bytes()

    ############################
    # Publicly Exposed Methods #
    ############################

    def locks_to_rebuild(self, home: Path, own: List[str]) -> List[Tuple[str, Tuple[str, ...]]]:
        """Return the lock files the ticket's own changes call for rebuilding, each with its command.

        Args:
            home (Path): The ticket's home.
            own (List[str]): The files the ticket changes.

        Returns:
            List[Tuple[str, Tuple[str, ...]]]: Each lock and its command.

        Notes:
            A lock is rebuilt when the ticket changed a file it is computed from (a ``pyproject.toml``, a
            ``package.json``) or the lock itself, and the repository has that lock.
        """
        found = []
        for lock, sources, command in self.LOCK_FILES:
            calls = any(Path(name).name in sources or name == lock for name in own)
            exists = (home / lock).is_file() or bool(self.git.command(home, "ls-tree", "HEAD", "--", lock)[1])
            if calls and exists:
                found.append((lock, command))
        return found

    def rebuilt_locks(self, home: Path, paths: List[str]) -> Tuple[Dict[str, bytes], List[str]]:
        """Rebuild the lock files from the ticket's own tree: ``HEAD`` and the ticket's own files only.

        Args:
            home (Path): The ticket's home.
            paths (List[str]): The ticket's own files.

        Returns:
            Tuple[Dict[str, bytes], List[str]]: The content of each rebuilt lock, and a note for each lock left as it
            is because its tool is missing or no clean tree can be made.

        Raises:
            SETicketTreeError: When a lock cannot be rebuilt from the ticket's own files: CI would refuse it too.
        """
        changed = self.git.command(home, "diff", "--name-only", "HEAD", self.trees.snapshot(home), "--", *paths)[1]
        own = [name for name in changed.splitlines() if name]
        wanted = self.locks_to_rebuild(home, own)
        notes = [
            f"{lock} is not rebuilt: {command[0]} is not installed."
            for lock, command in wanted
            if not shutil.which(command[0])
        ]
        wanted = [(lock, command) for lock, command in wanted if shutil.which(command[0])]
        checks = self._load_checks() if wanted else None
        if checks is None:
            return {}, notes + [f"{lock} is not rebuilt: no clean tree can be made." for lock, _ in wanted]
        tree = Path(checks.isolated_tree(own, home))
        rebuilt: Dict[str, bytes] = {}
        try:
            for lock, command in wanted:
                rebuilt[lock] = self._rebuild(tree, lock, command)
        finally:
            checks.remove_tree(tree, home)
        return rebuilt, notes
