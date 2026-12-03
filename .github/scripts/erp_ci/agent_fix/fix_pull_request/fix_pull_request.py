from __future__ import annotations

# Standard library imports
import json
import os
import re
import tempfile
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.agent_fix.fix_pull_request.models.exceptions import SEFixRecordsRefused
from erp_ci.agent_fix.fix_test_first.models.exceptions import SEFixTestFirstRecordUnreadable
from erp_ci.agent_fix.fix_test_first.models.fix_record import FixRecord
from erp_ci.github.gh_client import GhClient


class FixPullRequest:
    """The branch and the draft pull request of an agent's fix, made through ``gh`` (UC-F25-10, BR-F25-05).

    Attributes:
        SLUG_MAX (int): The longest slug of a branch name.
        SLUG_FALLBACK (str): The slug of a title that holds no letter or digit.
        WAITING (str): The sentence that says no agent merges the pull request.
        repo (str): The repository, ``owner/name``.
        gh (GhClient): The client of ``gh``.
        logger (Logger): Logger instance.

    Notes:
        - **It never merges, never marks a pull request ready and never adds a label**: only a maintainer merges
          (BR-F25-05, D435).
        - The body quotes ``Refs #<n>`` and never a closing keyword, so that a merge never closes the issue by itself.
        - The ticket title is untrusted text: it is one argument of a list, never read by a shell.
    """

    SLUG_MAX: ClassVar[int] = 40
    SLUG_FALLBACK: ClassVar[str] = "fix"
    WAITING: ClassVar[str] = "Waiting for a maintainer's review: no agent merges this pull request."

    def __init__(self, repo: str, gh: Optional[GhClient] = None, logger: Optional[Logger] = None) -> None:
        """Initialise the maker of one repository's fix pull requests.

        Args:
            repo (str): The repository, ``owner/name``.
            gh (Optional[GhClient]): The client of ``gh``. A new one by default.
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)
        self.gh = gh if gh else GhClient()
        self.repo = repo

    ############################
    # Internal Helpers Methods #
    ############################

    def _title_of(self, issue: int) -> str:
        """Read the title of an issue.

        Args:
            issue (int): The issue.

        Returns:
            str: Its title.
        """
        out = self.gh.output(["issue", "view", str(issue), "-R", self.repo, "--json", "title"])
        title = json.loads(out).get("title")
        self.logger.debug("Read the title of the issue %d.", issue)
        return title if isinstance(title, str) else ""

    def _slug(self, title: str) -> str:
        """Turn a title into the slug of a branch name.

        Args:
            title (str): The title of the issue.

        Returns:
            str: Lower case words joined by hyphens, at most ``SLUG_MAX`` characters, or ``SLUG_FALLBACK``.
        """
        slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[: self.SLUG_MAX].strip("-")
        self.logger.debug("Slugged a title into %r.", slug if slug else self.SLUG_FALLBACK)
        return slug if slug else self.SLUG_FALLBACK

    def _ref_sha(self, name: str) -> Optional[str]:
        """Read the commit a branch points to.

        Args:
            name (str): The branch name.

        Returns:
            Optional[str]: The commit, or ``None`` when the branch does not exist.
        """
        result = self.gh.run(["api", f"repos/{self.repo}/git/ref/heads/{name}", "--jq", ".object.sha"])
        if result.returncode != 0:
            self.logger.debug("The branch %s does not exist.", name)
            return None
        return result.stdout.strip()

    def _record(self, path: Path) -> FixRecord:
        """Read one run record, the document ``fix_test_first`` wrote.

        Args:
            path (Path): The JSON record.

        Returns:
            FixRecord: The record.

        Raises:
            SEFixRecordsRefused: The record is unreadable or incomplete.

        Notes:
            - The record is read with the model that wrote it, ``FixRecord.from_dict`` of ``fix_test_first``, so the
              document has one definition.
        """
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(data, dict):
                self.logger.error("The record %s is not a JSON object.", path.name)
                raise TypeError("The record is not a JSON object.")
            return FixRecord.from_dict(data)
        except (OSError, ValueError, TypeError, SEFixTestFirstRecordUnreadable) as error:
            self.logger.error("The record %s is unusable: %s.", path.name, type(error).__name__)
            raise SEFixRecordsRefused(f"The record {path.name} is unreadable or incomplete.") from error

    def _check(self, red: FixRecord, green: FixRecord) -> None:
        """Check that the two records prove a fix made tests first.

        Args:
            red (FixRecord): The red run.
            green (FixRecord): The green run.

        Raises:
            SEFixRecordsRefused: The red run is not red, the green run is not green, or the green run follows
                another red commit.
        """
        if red.verdict != "red" or red.exit_code != 1:
            self.logger.error("The red record is not red.")
            raise SEFixRecordsRefused("The red record is not red: it must have verdict red and exit code 1.")
        if green.verdict != "green" or green.exit_code != 0:
            self.logger.error("The green record is not green.")
            raise SEFixRecordsRefused("The green record is not green: it must have verdict green and exit code 0.")
        if green.red_commit != red.commit:
            self.logger.error("The green record follows another red commit.")
            raise SEFixRecordsRefused("The green record follows another red commit than the red record.")

    def _body(self, issue: int, red: FixRecord, green: FixRecord, run_url: str) -> str:
        """Write the body of the pull request.

        Args:
            issue (int): The issue the fix is for.
            red (FixRecord): The red run.
            green (FixRecord): The green run.
            run_url (str): The URL of the workflow run.

        Returns:
            str: The body, with ``Refs #<issue>`` and no closing keyword.
        """
        files = "\n".join(f"  - `{name}`" for name in red.files)
        self.logger.debug("Wrote the body of the pull request of the issue %d.", issue)
        return (
            f"Refs #{issue}\n\n"
            "## Red run\n\n"
            f"- Commit: {red.commit}\n"
            f"- Command: `{red.command}`\n"
            f"- Result: exit code {red.exit_code}\n"
            f"- Test files:\n{files}\n\n"
            "## Green run\n\n"
            f"- Commit: {green.commit}\n"
            f"- Command: `{green.command}`\n"
            f"- Result: exit code {green.exit_code}\n\n"
            f"Run: {run_url}\n\n"
            f"{self.WAITING}\n"
        )

    def _with_body_file(self, body: str, args: List[str]) -> str:
        """Run ``gh`` with the body in a temporary file, removed afterwards.

        Args:
            body (str): The body.
            args (List[str]): The arguments of ``gh``, to which ``--body-file <path>`` is added.

        Returns:
            str: The standard output of ``gh``.
        """
        handle, name = tempfile.mkstemp(prefix="fix-pr-", suffix=".md")
        try:
            with os.fdopen(handle, "w", encoding="utf-8") as file:
                file.write(body)
            self.logger.debug("Wrote the body to a temporary file.")
            return self.gh.output([*args, "--body-file", name])
        finally:
            Path(name).unlink(missing_ok=True)

    ############################
    # Publicly Exposed Methods #
    ############################

    def branch(self, issue: int, base: str) -> str:
        """Create the fix branch of an issue from the base, or reuse it.

        Args:
            issue (int): The issue.
            base (str): The branch to start from, ``develop``.

        Returns:
            str: ``bugfix/GH-<issue>-<slug>``.

        Raises:
            SEFixRecordsRefused: The base branch does not exist.
        """
        name = f"bugfix/GH-{issue}-{self._slug(self._title_of(issue))}"
        if self._ref_sha(name) is not None:
            self.logger.info("Reusing the branch %s.", name)
            return name
        sha = self._ref_sha(base)
        if sha is None:
            self.logger.error("The base branch %s does not exist.", base)
            raise SEFixRecordsRefused(f"The base branch {base} does not exist.")
        self.gh.output(
            ["api", "-X", "POST", f"repos/{self.repo}/git/refs", "-f", f"ref=refs/heads/{name}", "-f", f"sha={sha}"]
        )
        self.logger.info("Created the branch %s.", name)
        return name

    def open(self, issue: int, branch: str, base: str, red_record: Path, green_record: Path, run_url: str) -> int:
        """Open the fix as a draft pull request, or update the one already open.

        Args:
            issue (int): The issue.
            branch (str): The fix branch.
            base (str): The branch the pull request goes to, ``develop``.
            red_record (Path): The record of the red run.
            green_record (Path): The record of the green run.
            run_url (str): The URL of the workflow run.

        Returns:
            int: The number of the pull request.

        Raises:
            SEFixRecordsRefused: The records do not prove the fix, before anything is written.
        """
        red = self._record(red_record)
        green = self._record(green_record)
        self._check(red, green)
        title = f"GH-{issue}: {self._title_of(issue)}"
        body = self._body(issue, red, green, run_url)
        listing = ["pr", "list", "-R", self.repo, "--head", branch, "--state", "open", "--json", "number"]
        found = json.loads(self.gh.output(listing))
        if found:
            number = int(found[0]["number"])
            self._with_body_file(body, ["pr", "edit", str(number), "-R", self.repo, "--title", title])
            self.logger.info("Updated the pull request %d.", number)
            return number
        creation = ["pr", "create", "--draft", "-R", self.repo, "--base", base, "--head", branch, "--title", title]
        out = self._with_body_file(body, creation)
        number = int(out.strip().rstrip("/").rsplit("/", 1)[1])
        self.logger.info("Opened the draft pull request %d.", number)
        return number
