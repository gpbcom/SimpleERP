from __future__ import annotations

# Standard library imports
import subprocess
from logging import Logger, getLogger
from pathlib import Path
from typing import List, Optional

# First-party imports
from erp_ci.agent_fix.fix_test_first.models.exceptions import SEFixTestFirstGitFailed


class FixGit:
    """What the tests-first checks read from git: a commit, the files two commits differ by and their ancestry.

    Attributes:
        root (Path): The repository read.
        logger (Logger): Logger instance.
    """

    def __init__(self, root: Path, logger: Optional[Logger] = None) -> None:
        """Create the reader of one repository.

        Args:
            root (Path): The repository.
            logger (Optional[Logger]): Logger instance.
        """
        self.root = root
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _git(self, *args: str) -> subprocess.CompletedProcess[str]:
        """Run one git command in the repository, without a shell.

        Args:
            *args (str): The arguments after ``git``.

        Returns:
            subprocess.CompletedProcess[str]: The finished process, whatever its exit code.

        Raises:
            SEFixTestFirstGitFailed: When git cannot be started.
        """
        self.logger.debug("Running git %s.", " ".join(args))
        try:
            return subprocess.run(["git", *args], cwd=self.root, capture_output=True, text=True, check=False)
        except OSError as error:
            self.logger.error("Cannot run git: %s.", type(error).__name__)
            raise SEFixTestFirstGitFailed(f"Cannot run git: {type(error).__name__}.") from error

    ############################
    # Publicly Exposed Methods #
    ############################

    def resolve(self, reference: str) -> str:
        """Resolve a reference to the SHA of a commit.

        Args:
            reference (str): A branch, a tag or a SHA.

        Returns:
            str: The full SHA of the commit.

        Raises:
            SEFixTestFirstGitFailed: When the reference names no commit.
        """
        result = self._git("rev-parse", "--verify", "--quiet", f"{reference}^{{commit}}")
        if result.returncode != 0:
            self.logger.error("The reference %s names no commit.", reference)
            raise SEFixTestFirstGitFailed(f"The reference {reference!r} names no commit.")
        return result.stdout.strip()

    def changed_files(self, base: str, head: str) -> List[str]:
        """List the files a head changed since it left a base, as the pull request shows them.

        Args:
            base (str): The base commit.
            head (str): The head commit.

        Returns:
            List[str]: The paths, relative to the repository, sorted by git, with no rename detection.

        Raises:
            SEFixTestFirstGitFailed: When git cannot compare the two commits.
        """
        result = self._git("diff", "--name-only", "--no-renames", "-z", f"{base}...{head}", "--")
        if result.returncode != 0:
            self.logger.error("Cannot compare %s and %s.", base, head)
            raise SEFixTestFirstGitFailed(f"Cannot compare {base!r} and {head!r}.")
        return [name for name in result.stdout.split("\0") if name]

    def is_ancestor(self, ancestor: str, descendant: str) -> bool:
        """Tell whether a commit is an ancestor of another.

        Args:
            ancestor (str): The older commit.
            descendant (str): The newer commit.

        Returns:
            bool: ``True`` when the first is reachable from the second.

        Raises:
            SEFixTestFirstGitFailed: When git cannot answer, for instance for an unknown commit.
        """
        result = self._git("merge-base", "--is-ancestor", ancestor, descendant)
        if result.returncode not in (0, 1):
            self.logger.error("Cannot tell whether %s is an ancestor of %s.", ancestor, descendant)
            raise SEFixTestFirstGitFailed(f"Cannot tell whether {ancestor!r} is an ancestor of {descendant!r}.")
        return result.returncode == 0
