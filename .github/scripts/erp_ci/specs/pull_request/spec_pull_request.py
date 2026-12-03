from __future__ import annotations

# Standard library imports
import json
import os
import tempfile
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.commands.models.exceptions import SECiError
from erp_ci.github.gh_client import GhClient
from erp_ci.pulls.process_runner import ProcessRunner


class SpecPullRequest:
    """Open the pull request of the agents' spec branch to ``develop`` (UC-F25-06, BR-F25-05).

    Attributes:
        BRANCH_PREFIX (str): The prefix of the spec branch of a USER feature.
        SPEC_FOLDER (str): The only folder the branch may change.
        BASE (str): The branch the pull request targets.
        repo (str): The repository, ``<owner>/<name>``.
        issue (int): The number of the USER feature.
        branch (str): The spec branch.
        gh (GhClient): Runs ``gh``.
        runner (ProcessRunner): Runs ``git``.
        logger (Logger): Logger instance.

    Notes:
        - **The step never adds a label, merges or reviews**: only a maintainer merges a spec pull request.
        - A branch that changes a file outside ``docs/specs/`` is refused and the files are listed.
        - A rerun reuses the open pull request of the branch instead of opening a second one.
    """

    BRANCH_PREFIX: ClassVar[str] = "feature/specs-"
    SPEC_FOLDER: ClassVar[str] = "docs/specs/"
    BASE: ClassVar[str] = "develop"

    def __init__(self, repo: str, issue: int, branch: str, logger: Optional[Logger] = None) -> None:
        """Create the step.

        Args:
            repo (str): The repository, ``<owner>/<name>``.
            issue (int): The number of the USER feature.
            branch (str): The spec branch.
            logger (Optional[Logger]): Logger instance.
        """
        self.repo = repo
        self.issue = issue
        self.branch = branch
        self.logger = logger if logger else getLogger(__name__)
        self.gh = GhClient(self.logger)
        self.runner = ProcessRunner(self.logger)

    ############################
    # Internal Helpers Methods #
    ############################

    def _refuse(self, message: str) -> SECiError:
        """Log a refusal and build its error.

        Args:
            message (str): Why the step stops.

        Returns:
            SECiError: The error to raise, which the command prints on stderr.
        """
        self.logger.info("Refused: %s", message)
        return SECiError(message)

    def _body(self) -> str:
        """Render the body of the pull request.

        Returns:
            str: The body, which refers to the feature without closing it.
        """
        return (
            f"Draft of the specification changes for the feature #{self.issue}.\n\n"
            f"Refs #{self.issue}\n\n"
            "This draft stays open: only a maintainer merges it, and the agents never merge or deploy.\n\n"
            f"<!-- erp:user-feature={self.issue} -->\n"
        )

    def _git(self, args: List[str]) -> str:
        """Run ``git`` and return its standard output.

        Args:
            args (List[str]): The arguments of ``git``.

        Returns:
            str: The standard output.

        Raises:
            SECiError: ``git`` exited with an error.
        """
        self.logger.debug("Running git %s.", args[0])
        code, out, err = self.runner.call(["git", *args])
        if code != 0:
            self.logger.error("git %s failed.", args[0])
            raise self._refuse(f"git {args[0]} failed: {err.strip()}")
        return out

    def _changed_files(self) -> List[str]:
        """Fetch the branches and list the files the branch changes against ``develop``.

        Returns:
            List[str]: The changed paths, empty when the branch changes nothing.
        """
        self.logger.debug("Listing the files changed by %s.", self.branch)
        self._git(["fetch", "origin", self.BASE, self.branch])
        diff = self._git(["diff", "--no-renames", "--name-only", f"origin/{self.BASE}...origin/{self.branch}"])
        return [line for line in diff.splitlines() if line.strip()]

    def _check_branch(self) -> None:
        """Refuse a branch that is not the spec branch of the feature, or that changes more than the specs.

        Raises:
            SECiError: The branch is misnamed, empty or changes a file outside ``docs/specs/``.
        """
        expected = f"{self.BRANCH_PREFIX}{self.issue}"
        if self.branch != expected:
            self.logger.error("The branch %s is not the expected one.", self.branch)
            raise self._refuse(f"Refused: the branch must be {expected}, not {self.branch}.")
        files = self._changed_files()
        if not files:
            self.logger.error("The branch %s changes no file.", self.branch)
            raise self._refuse(f"Refused: {self.branch} changes no file against {self.BASE}.")
        outside = [name for name in files if not name.startswith(self.SPEC_FOLDER)]
        if outside:
            self.logger.error("The branch %s changes %d files outside the specifications.", self.branch, len(outside))
            raise self._refuse(f"Refused: files outside {self.SPEC_FOLDER}: " + ", ".join(outside))
        self.logger.debug("%s changes %d spec files.", self.branch, len(files))

    def _title(self) -> str:
        """Read the title of the USER feature.

        Returns:
            str: The issue title.

        Raises:
            SECiError: ``gh`` failed or answered without a title.
        """
        self.logger.debug("Reading the title of issue #%d.", self.issue)
        raw = self.gh.output(["issue", "view", str(self.issue), "--repo", self.repo, "--json", "title,state"], words=2)
        try:
            return str(json.loads(raw)["title"])
        except (ValueError, KeyError, TypeError) as error:
            self.logger.error("gh issue view answered no title: %s.", type(error).__name__)
            raise self._refuse(f"Failed: gh issue view answered no title ({type(error).__name__}).") from error

    def _open_number(self) -> Optional[int]:
        """Find the open pull request of the branch.

        Returns:
            Optional[int]: Its number, ``None`` when there is none.

        Raises:
            SECiError: ``gh`` failed or answered something unreadable.
        """
        self.logger.debug("Looking for the open pull request of %s.", self.branch)
        args = ["pr", "list", "--repo", self.repo, "--head", self.branch, "--state", "open", "--json", "number,url"]
        raw = self.gh.output(args, words=2)
        try:
            listed = json.loads(raw)
            return int(listed[0]["number"]) if listed else None
        except (ValueError, KeyError, TypeError, IndexError) as error:
            self.logger.error("gh pr list answered no number: %s.", type(error).__name__)
            raise self._refuse(f"Failed: gh pr list answered no number ({type(error).__name__}).") from error

    def _create(self, title: str) -> int:
        """Open the pull request to ``develop``, with no label.

        Args:
            title (str): The title of the USER feature.

        Returns:
            int: The new pull request number.

        Raises:
            SECiError: ``gh`` failed or printed no pull request address.
        """
        with tempfile.TemporaryDirectory() as folder:
            body_file = Path(folder) / "body.md"
            body_file.write_text(self._body(), encoding="utf-8")
            args = ["pr", "create", "--repo", self.repo, "--base", self.BASE, "--head", self.branch]
            args += ["--title", f"Specs: {title} (#{self.issue})", "--body-file", str(body_file)]
            url = self.gh.output(args, words=2).strip()
        tail = url.rsplit("/", 1)[-1]
        if not tail.isdigit():
            self.logger.error("gh pr create printed no pull request address.")
            raise self._refuse(f"Failed: gh pr create printed no pull request address: {url!r}")
        self.logger.info("Opened pull request %s.", tail)
        return int(tail)

    ############################
    # Publicly Exposed Methods #
    ############################

    def open(self) -> int:
        """Check the branch, then open the pull request or reuse the open one.

        Returns:
            int: The pull request number.

        Raises:
            SECiError: The branch is refused or a call fails.
        """
        self._check_branch()
        title = self._title()
        number = self._open_number()
        if number is None:
            return self._create(title)
        self.logger.info("Reusing open pull request %d.", number)
        return number

    def publish(self, number: int) -> None:
        """Append ``pull_request=<n>`` to ``$GITHUB_OUTPUT`` when it is set.

        Args:
            number (int): The pull request number.
        """
        target = os.environ.get("GITHUB_OUTPUT")
        if not target:
            self.logger.debug("GITHUB_OUTPUT is not set.")
            return
        with Path(target).open("a", encoding="utf-8") as output:
            output.write(f"pull_request={number}\n")
        self.logger.info("Spec pull request %d is ready.", number)
