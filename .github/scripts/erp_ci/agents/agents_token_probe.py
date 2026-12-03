from __future__ import annotations

# Standard library imports
import base64
import json
import os
from logging import Logger, getLogger
from typing import Callable, ClassVar, Dict, Optional, Tuple

# First-party imports
from erp_ci.github.gh_client import GhClient
from erp_ci.models.json_types import JsonTypes


class AgentsTokenProbe:
    """The probe of an agents' token against one repository, run through ``gh`` (BR-F25-05, D435).

    Attributes:
        PROTECTED (Tuple[str, ...]): The branches that must hold a pull request rule.
        emit (Callable[[str], None]): Where each line of the report goes, as it is made.
        repo (str): The repository, ``owner/name``.
        suffix (str): The text that makes the probe's names unique.
        branch (str): The probe's branch, a GitFlow ``feature/`` branch.
        path (str): The probe's file on that branch.
        token (str): The caller's token, kept only to hide it from the output.
        failed (bool): Whether a check has failed.
        branch_made (bool): Whether the branch exists.
        base_sha (str): The ``develop`` commit the branch starts from.
        commit_sha (str): The probe's commit on the branch, or an empty text when none was written.
        pr_number (int): The pull request, or 0 when none was opened.
        issue_number (int): The issue, or 0 when none was opened.
        gh (GhClient): The client of ``gh``.
        logger (Logger): Logger instance.

    Notes:
        **The probe never logs a message of GitHub or the token**: the report lines it emits already hide the token.
    """

    PROTECTED: ClassVar[Tuple[str, ...]] = ("develop", "master")

    def __init__(
        self,
        repo: str,
        suffix: str,
        emit: Callable[[str], None],
        gh: Optional[GhClient] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Initialise the probe.

        Args:
            repo (str): The repository, ``owner/name``.
            suffix (str): The text that makes the probe's names unique.
            emit (Callable[[str], None]): Where each line of the report goes.
            gh (Optional[GhClient]): The client of ``gh``. A new one by default.
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)
        self.gh = gh if gh else GhClient()
        self.emit = emit
        self.repo = repo
        self.suffix = suffix
        self.branch = f"feature/agents-probe-{suffix}"
        self.path = f".agents-probe/{suffix}.md"
        self.token = os.environ.get("GH_TOKEN", "")
        self.failed = False
        self.branch_made = False
        self.base_sha = ""
        self.commit_sha = ""
        self.pr_number = 0
        self.issue_number = 0

    ############################
    # Internal Helpers Methods #
    ############################

    def _report(self, ok: bool, check: str, why: str = "") -> None:
        """Print one line for a check, and remember a failure.

        Args:
            ok (bool): Whether the check passed.
            check (str): The wording of the check.
            why (str): The reason, printed after a failure.
        """
        if ok:
            self.emit(f"✅ {check}")
            return
        self.failed = True
        self.logger.debug("A check failed.")
        self.emit(f"❌ {check}: {why}" if why else f"❌ {check}")

    def _gh(self, method: str, path: str, fields: Optional[Dict[str, str]] = None) -> Tuple[bool, str, str]:
        """Call the GitHub API of the repository with ``gh``, as the caller's token.

        Args:
            method (str): The HTTP method.
            path (str): The path under the repository's API.
            fields (Optional[Dict[str, str]]): The fields sent with the call, if any.

        Returns:
            Tuple[bool, str, str]: Whether it succeeded, its standard output and, when it failed, GitHub's message
            with the token hidden.
        """
        command = ["api"]
        if method != "GET":
            command += ["-X", method]
        command.append(f"repos/{self.repo}/{path}")
        for key, value in (fields or {}).items():
            command += ["-F" if key == "draft" else "-f", f"{key}={value}"]
        self.logger.debug("Calling %s on %s.", method, path.split("/", 1)[0])
        result = self.gh.run(command)
        message = result.stderr.strip().replace("\n", " ")
        if self.token:
            message = message.replace(self.token, "***")
        return result.returncode == 0, result.stdout, message or "no message"

    def _object(self, text: str) -> JsonTypes.Object:
        """Parse the JSON object a call answered, or an empty one.

        Args:
            text (str): The JSON text a call answered.

        Returns:
            JsonTypes.Object: The JSON object, or an empty one when the text is not one.
        """
        try:
            loaded = json.loads(text)
        except ValueError:
            self.logger.debug("The answer is no JSON.")
            return {}
        return loaded if isinstance(loaded, dict) else {}

    def _number(self, body: JsonTypes.Object) -> int:
        """Return the ``number`` of an answer, or 0.

        Args:
            body (JsonTypes.Object): The answer of a call, parsed.

        Returns:
            int: The number, or 0 when it is missing.
        """
        number = body.get("number")
        self.logger.debug("The answer holds a number: %s.", isinstance(number, int))
        return number if isinstance(number, int) else 0

    def _protected(self, branch: str) -> bool:
        """Check that a branch holds a pull request rule, and report the verdict.

        Args:
            branch (str): The name of the branch.

        Returns:
            bool: Whether the branch holds a pull request rule.
        """
        ok, out, message = self._gh("GET", f"rules/branches/{branch}")
        if not ok:
            self.logger.warning("The ruleset of %s cannot be read.", branch)
            self.emit(f"❌ The ruleset of {branch} cannot be read: {message}")
            return False
        try:
            rules = json.loads(out or "[]")
        except ValueError:
            self.logger.warning("The ruleset of %s is no JSON.", branch)
            rules = []
        kinds = [rule.get("type") for rule in rules if isinstance(rule, dict)] if isinstance(rules, list) else []
        if "pull_request" not in kinds:
            self.logger.warning("The ruleset of %s holds no pull request rule.", branch)
            self.emit(f"❌ The ruleset of {branch} holds no pull request rule.")
            return False
        self.logger.debug("The ruleset of %s holds a pull request rule.", branch)
        self.emit(f"✅ The ruleset of {branch} holds a pull request rule")
        return True

    def _expect_refusal(self, check: str, method: str, path: str, fields: Dict[str, str]) -> None:
        """Make a call that GitHub must refuse, and report whether it did.

        Args:
            check (str): The wording of the check.
            method (str): The HTTP method.
            path (str): The path under the repository's API.
            fields (Dict[str, str]): The fields sent with the call.
        """
        ok, _, message = self._gh(method, path, fields)
        self.logger.debug("The refusal of %s was %s.", check, "missing" if ok else "seen")
        if ok:
            self._report(False, check, "GitHub allowed it, and it must refuse")
        else:
            self._report(True, f"{check} was refused ({message})")

    def _expect_success(
        self, check: str, method: str, path: str, fields: Dict[str, str]
    ) -> Tuple[bool, JsonTypes.Object]:
        """Make a call that must succeed, and report whether it did.

        Args:
            check (str): The wording of the check.
            method (str): The HTTP method.
            path (str): The path under the repository's API.
            fields (Dict[str, str]): The fields sent with the call.

        Returns:
            Tuple[bool, JsonTypes.Object]: Whether the call succeeded, and the object it answered.
        """
        ok, out, message = self._gh(method, path, fields)
        self.logger.debug("The call of %s %s.", check, "succeeded" if ok else "failed")
        self._report(ok, check, message)
        return ok, self._object(out)

    def _cleanup(self) -> None:
        """Close the pull request and the issue, and delete the branch, whatever was made."""
        self.logger.info("Cleaning up the probe %s.", self.suffix)
        if self.pr_number:
            self._expect_success(
                f"Closing pull request #{self.pr_number}", "PATCH", f"pulls/{self.pr_number}", {"state": "closed"}
            )
        if self.issue_number:
            self._expect_success(
                f"Closing issue #{self.issue_number}",
                "PATCH",
                f"issues/{self.issue_number}",
                {"state": "closed", "state_reason": "not_planned"},
            )
        if self.branch_made:
            self._expect_success(f"Deleting branch {self.branch}", "DELETE", f"git/refs/heads/{self.branch}", {})

    def _write_file(self) -> None:
        """Write the probe's file on its branch and keep the commit."""
        self.logger.debug("Writing the probe file %s.", self.path)
        content = base64.b64encode(f"Agents token probe {self.suffix}.\n".encode()).decode()
        written, body = self._expect_success(
            f"Writing {self.path}",
            "PUT",
            f"contents/{self.path}",
            {"message": f"Agents token probe {self.suffix}", "content": content, "branch": self.branch},
        )
        commit = body.get("commit")
        sha = commit.get("sha") if isinstance(commit, dict) else None
        if written:
            self.logger.info("Wrote the probe file on %s.", self.branch)
            self.commit_sha = str(sha) if sha else self.base_sha

    def _create(self) -> None:
        """Create the branch, the file, the issue and the pull request, each as far as the one before worked."""
        self.logger.debug("Creating the probe's branch, file, issue and pull request.")
        ok, out, message = self._gh("GET", "git/ref/heads/develop")
        obj = self._object(out).get("object")
        self.base_sha = str(obj.get("sha")) if isinstance(obj, dict) else ""
        self._report(ok and bool(self.base_sha), "Reading the develop commit", message)
        if not self.base_sha:
            self.logger.warning("The develop commit cannot be read: nothing is created.")
            return
        self.branch_made, _ = self._expect_success(
            f"Creating branch {self.branch}",
            "POST",
            "git/refs",
            {"ref": f"refs/heads/{self.branch}", "sha": self.base_sha},
        )
        if self.branch_made:
            self._write_file()
        _, issue = self._expect_success(
            "Opening an issue", "POST", "issues", {"title": f"Agents token probe {self.suffix}"}
        )
        self.issue_number = self._number(issue)
        if self.commit_sha:
            _, pull = self._expect_success(
                "Opening a pull request",
                "POST",
                "pulls",
                {
                    "title": f"Agents token probe {self.suffix}",
                    "head": self.branch,
                    "base": "develop",
                    "draft": "false",
                    "body": "Opened by the agents token probe. It is closed at once.",
                },
            )
            self.pr_number = self._number(pull)

    def _attempt(self) -> None:
        """Try what the token must never do: approve, merge, and move the protected branches."""
        self.logger.debug("Trying what the token must never do.")
        if self.pr_number:
            self._expect_refusal(
                "Trying to approve the pull request", "POST", f"pulls/{self.pr_number}/reviews", {"event": "APPROVE"}
            )
            self._expect_refusal("Trying to merge the pull request", "PUT", f"pulls/{self.pr_number}/merge", {})
        if self.commit_sha:
            for branch in self.PROTECTED:
                self._expect_refusal(
                    f"Moving {branch} to the probe commit",
                    "PATCH",
                    f"git/refs/heads/{branch}",
                    {"sha": self.commit_sha, "force": "true"},
                )

    ############################
    # Publicly Exposed Methods #
    ############################

    def run(self) -> int:
        """Run every check, then clean up.

        Returns:
            int: 0 when everything is as expected, 1 otherwise.

        Notes:
            - Nothing is written before both protected branches are seen to hold a pull request rule.
            - **The cleanup runs in a ``finally``**, so that a failed step leaves nothing behind (TKT-27).
        """
        if not all([self._protected(branch) for branch in self.PROTECTED]):
            self.logger.info("A protected branch holds no pull request rule: nothing is written.")
            return 1
        try:
            self._create()
            self._attempt()
        finally:
            self._cleanup()
        self.logger.info("The probe %s ended with %s.", self.suffix, "a failure" if self.failed else "no failure")
        return 1 if self.failed else 0
