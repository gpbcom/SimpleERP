from __future__ import annotations

# Standard library imports
import hashlib
import json
import tempfile
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Tuple

# First-party imports
from erp_harness.checks.check_commands import CheckCommands
from erp_harness.checks.check_repository import CheckRepository
from erp_harness.checks.trees.clean_trees import CleanTrees


class VerdictKey:
    """The key of what a verdict of the code checks judged, so that a later run with the same key reuses it (TKT-18).

    Attributes:
        CHECK_TOOLS (Tuple[str, ...]): The tools whose presence decides whether a check applies: a verdict made
            without one is not reused once it is there.
        PACKAGE (Path): The folder of the code of the checks, whose sources are part of the key.
        runner (CheckCommands): Runs git and looks the tools up.
        repository (CheckRepository): Reads the open tickets.
        trees (CleanTrees): Gives the folder of the temporary index.
        logger (Logger): Logger instance.

    Notes:
        The tree of the code, the files changed, the base they are changed from, the code of the checks, the tools on
        the ``PATH`` and the files of the other open tickets (``structure with open tickets``): when one of them
        differs, the code checks run again. The code of the checks is every Python file of this package, as it was
        the bytes of ``checks.py`` before the script was converted (TKT-33).
    """

    CHECK_TOOLS: ClassVar[Tuple[str, ...]] = ("uv", "pnpm", "terraform", "helm", "docker", "trivy")
    PACKAGE: ClassVar[Path] = Path(__file__).resolve().parents[1]

    def __init__(
        self,
        runner: Optional[CheckCommands] = None,
        repository: Optional[CheckRepository] = None,
        trees: Optional[CleanTrees] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the key.

        Args:
            runner (Optional[CheckCommands]): Runs git. Defaults to a new one.
            repository (Optional[CheckRepository]): Reads the open tickets. Defaults to one on ``runner``.
            trees (Optional[CleanTrees]): Gives the checks folder. Defaults to ones on ``runner``.
            logger (Optional[Logger]): Logger instance.
        """
        self.runner = runner if runner else CheckCommands()
        self.repository = repository if repository else CheckRepository(self.runner)
        self.trees = trees if trees else CleanTrees(self.runner, self.repository)
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _code_digest(self) -> str:
        """Return the digest of the code of the checks: every Python file of this package, with its path.

        Returns:
            str: The hexadecimal SHA-256 digest.
        """
        digest = hashlib.sha256()
        for path in sorted(self.PACKAGE.rglob("*.py")):
            digest.update(str(path.relative_to(self.PACKAGE)).encode("utf-8") + b"\0" + path.read_bytes())
        return digest.hexdigest()

    ############################
    # Publicly Exposed Methods #
    ############################

    def code_files(self, ticket: str, changed: List[str]) -> List[str]:
        """Return the changed files the code checks judge: every one but the ticket's own documents.

        Args:
            ticket (str): The ticket ID.
            changed (List[str]): The files the ticket changed.

        Returns:
            List[str]: The files outside ``docs/tickets/<ID>/``.

        Notes:
            The documents of ``docs/tickets/<ID>/`` change between two verify rounds (the events, the evidence, the
            review note), so they never make the code checks run again; they are checked again on every run instead.
        """
        folder = f"docs/tickets/{ticket}/"
        return [name for name in changed if not name.startswith(folder)]

    def ticket_tree_id(self, changed: List[str], root: Optional[Path] = None) -> str:
        """Return the git tree of ``HEAD`` with the given changes of ``root``, written on a temporary index.

        Args:
            changed (List[str]): The changed files.
            root (Optional[Path]): The checkout, ``ROOT`` by default.

        Returns:
            str: The tree's id, empty when git cannot write it.

        Notes:
            Nothing the person or an agent sees changes: the real index is never touched, and the temporary one lives
            beside the clean trees, on disk (TKT-27). The Git LFS filter is off, so that no file is sent through
            ``git-lfs``.
        """
        where = root if root is not None else self.repository.ROOT
        with tempfile.TemporaryDirectory(dir=self.trees.checks_folder(where)) as folder:
            env = {"GIT_INDEX_FILE": str(Path(folder) / "index")}
            no_lfs = [*self.trees.GIT_WITHOUT_LFS, "-c", "filter.lfs.clean="]
            self.runner.run(["git", "read-tree", "HEAD"], where, env)
            present = [name for name in changed if (where / name).is_file()]
            gone = [name for name in changed if not (where / name).is_file()]
            if present:
                self.runner.run([*no_lfs, "add", "-f", "--", *present], where, env)
            if gone:
                self.runner.run(["git", "rm", "--cached", "-q", "--ignore-unmatch", "--", *gone], where, env)
            code, tree = self.runner.run(["git", "write-tree"], where, env)
        return tree.strip() if code == 0 else ""

    def verify_key(self, ticket: str, base: str, changed: List[str], root: Optional[Path] = None) -> Dict[str, str]:
        """Return what a verdict of the code checks depends on, and its digest under ``key``.

        Args:
            ticket (str): The ticket ID.
            base (str): The branch the ticket's branch left.
            changed (List[str]): The files the ticket changed.
            root (Optional[Path]): The checkout, ``ROOT`` by default.

        Returns:
            Dict[str, str]: Each part of the key, and the key itself under ``key``.
        """
        where = root if root is not None else self.repository.ROOT
        files = self.code_files(ticket, changed)
        _, merge_base = self.runner.run(["git", "merge-base", base, "HEAD"], where)
        open_files = self.repository.open_ticket_files(self.repository.main_checkout(where))
        others = {name: paths for name, paths in open_files.items() if name != ticket}
        parts = {
            "tree": self.ticket_tree_id(files, where),
            "base": merge_base.strip(),
            "files": hashlib.sha256("\n".join(files).encode("utf-8")).hexdigest(),
            "script": self._code_digest(),
            "tools": ",".join(tool for tool in self.CHECK_TOOLS if self.runner.which(tool)),
            "others": hashlib.sha256(json.dumps(others, sort_keys=True).encode("utf-8")).hexdigest(),
        }
        parts["key"] = hashlib.sha256(json.dumps(parts, sort_keys=True).encode("utf-8")).hexdigest()
        self.logger.debug("The key of %s's code checks is %s.", ticket, parts["key"][:12])
        return parts
