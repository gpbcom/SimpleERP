from __future__ import annotations

# Standard library imports
import json
import posixpath
import re
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional, Pattern, cast

# First-party imports
from erp_ci.models.json_types import JsonTypes
from erp_ci.pulls.models.draft_options import DraftOptions
from erp_ci.pulls.models.draft_records import DraftRecords
from erp_ci.pulls.process_runner import ProcessRunner


class DraftInputs:
    """Read and check everything a draft pull request needs that is not on GitHub: the records, the template, the files.

    Attributes:
        PLACEHOLDERS (List[str]): The placeholders every template must hold.
        SUMMARY_FIELDS (List[str]): The parts of the summary, all required.
        SCREENSHOT_ROOT (str): The only folder a screenshot may come from.
        TEMPLATE_PATH (str): The default template, from the repository root.
        SHA_PATTERN (Pattern[str]): A full commit hash.
        options (DraftOptions): The parsed command line.
        reasons (List[str]): Why the pull request is refused, shared with the other parts of the draft.
        runner (ProcessRunner): Runs ``git``.
        logger (Logger): Logger instance.
    """

    PLACEHOLDERS: ClassVar[List[str]] = [
        "issue",
        "problem",
        "changes",
        "acceptance",
        "verified_commit",
        "commands",
        "known_limits",
        "review",
        "screenshots",
        "ci",
    ]
    SUMMARY_FIELDS: ClassVar[List[str]] = [
        "title",
        "issue",
        "problem",
        "changes",
        "acceptance",
        "known_limits",
        "review",
    ]
    SCREENSHOT_ROOT: ClassVar[str] = "docs/specs/"
    TEMPLATE_PATH: ClassVar[str] = ".claude/skills/ticket/templates/DRAFT_PULL_REQUEST.md"
    SHA_PATTERN: ClassVar[Pattern[str]] = re.compile(r"^[0-9a-f]{40}$")

    def __init__(
        self,
        options: DraftOptions,
        reasons: List[str],
        runner: Optional[ProcessRunner] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Keep the command line and the list the reasons are recorded in.

        Args:
            options (DraftOptions): The parsed command line.
            reasons (List[str]): Where every reason of a refusal is recorded.
            runner (Optional[ProcessRunner]): Runs ``git``. A new one when ``None``.
            logger (Optional[Logger]): Logger instance.
        """
        self.options = options
        self.reasons = reasons
        self.logger = logger if logger else getLogger(__name__)
        self.runner = runner if runner else ProcessRunner(self.logger)

    ############################
    # Internal Helpers Methods #
    ############################

    def _text(self, value: JsonTypes.Value) -> bool:
        """Tell whether a value is a non-empty string.

        Args:
            value (JsonTypes.Value): The value.

        Returns:
            bool: ``True`` for a string with a visible character.
        """
        return isinstance(value, str) and bool(value.strip())

    def _toplevel(self) -> Optional[str]:
        """Return the root of the checkout the script runs in.

        Returns:
            Optional[str]: The resolved root, or ``None`` after recording why there is none.
        """
        code, out, _ = self.runner.call(["git", "rev-parse", "--show-toplevel"])
        if code != 0 or not out.strip():
            self.logger.debug("There is no checkout to run in.")
            self.reasons.append("The script must run inside the checkout of the verified commit.")
            return None
        return str(Path(out.strip()).resolve())

    def _check_summary(self, summary: JsonTypes.Object) -> None:
        """Record every part of the summary that is missing or empty.

        Args:
            summary (JsonTypes.Object): The summary.
        """
        for field in self.SUMMARY_FIELDS:
            value = summary.get(field)
            if value is None:
                self.reasons.append(f"The summary lacks its {field} part.")
            elif field == "issue":
                if isinstance(value, bool) or not isinstance(value, int):
                    self.reasons.append(f"The summary part issue must be an issue number, not {value!r}.")
            elif field == "known_limits":
                if not isinstance(value, list) or not all(self._text(item) for item in value):
                    self.reasons.append("The summary part known_limits must be a list of sentences.")
            elif field == "changes":
                if not isinstance(value, list) or not value or not all(self._text(item) for item in value):
                    self.reasons.append("The summary part changes must be a non-empty list of sentences.")
            elif field == "acceptance":
                if not isinstance(value, list) or not value or not all(self._acceptance_ok(item) for item in value):
                    self.reasons.append("The summary part acceptance needs entries with a criterion and a result.")
            elif not self._text(value):
                self.reasons.append(f"The summary part {field} must not be empty.")

    def _acceptance_ok(self, item: JsonTypes.Value) -> bool:
        """Tell whether an acceptance entry has a criterion and a result.

        Args:
            item (JsonTypes.Value): The entry.

        Returns:
            bool: ``True`` when both are non-empty strings.
        """
        return isinstance(item, dict) and self._text(item.get("criterion")) and self._text(item.get("result"))

    def _check_verification(self, verification: JsonTypes.Object) -> None:
        """Record why a verification does not allow a pull request.

        Args:
            verification (JsonTypes.Object): The verification record.
        """
        self.logger.debug("Checking the verification.")
        state = verification.get("state")
        verdict = verification.get("verdict")
        if state != "Passed" or verdict != "PASS":
            self.reasons.append(f"The verification is {state!r} with verdict {verdict!r}, not Passed with PASS.")
        commit = verification.get("candidate_commit")
        if not isinstance(commit, str) or not self.SHA_PATTERN.match(commit):
            self.reasons.append("The verification candidate_commit must be a full 40-character commit.")
        checks = verification.get("checks")
        if not isinstance(checks, list) or not checks:
            self.reasons.append("The verification checks must be a non-empty list.")
            return
        for index, check in enumerate(checks):
            if not isinstance(check, dict):
                self.reasons.append(f"The verification check {index} must be an object.")
                continue
            code = check.get("exit_code")
            if isinstance(code, bool) or not isinstance(code, int):
                self.reasons.append(f"The verification check {index} has no integer exit_code: {code!r}.")
            if not self._text(check.get("command")) or not self._text(check.get("evidence")):
                self.reasons.append(f"The verification check {index} needs a command and an evidence.")

    def _check_template(self, template: str) -> None:
        """Record every placeholder the template lacks.

        Args:
            template (str): The template text.
        """
        for name in self.PLACEHOLDERS:
            if "{{" + name + "}}" not in template:
                self.reasons.append(f"The template lacks the placeholder {name}.")

    def _default_template(self, top: Optional[str]) -> str:
        """Return the default template: the checkout's own, else the one of the repository holding this script.

        Args:
            top (Optional[str]): The checkout root, if there is one.

        Returns:
            str: The path of the template.
        """
        self.logger.debug("Looking for the template in the checkout.")
        own = Path(top) / self.TEMPLATE_PATH if top else None
        if own is not None and own.is_file():
            return str(own)
        return str(self.options.repository / self.TEMPLATE_PATH)

    def _check_inputs(
        self, verification: Optional[JsonTypes.Object], summary: Optional[JsonTypes.Object], top: Optional[str]
    ) -> str:
        """Check everything that needs no GitHub call, and return the template text.

        Args:
            verification (Optional[JsonTypes.Object]): The verification, if it was read.
            summary (Optional[JsonTypes.Object]): The summary, if it was read.
            top (Optional[str]): The checkout root, if there is one.

        Returns:
            str: The template text, empty when it cannot be read.
        """
        self.logger.debug("Checking the inputs of the draft.")
        template = ""
        path = self.options.template_file or self._default_template(top)
        try:
            template = Path(path).read_text(encoding="utf-8")
        except OSError as error:
            self.reasons.append(f"The template {path} cannot be read: {type(error).__name__}.")
        else:
            self._check_template(template)
        if summary is not None:
            self._check_summary(summary)
        if verification is not None:
            self._check_verification(verification)
        if top is not None and Path(self.options.body_file).resolve().is_relative_to(top):
            self.reasons.append(f"The body file {self.options.body_file} must be outside the checkout {top}.")
        return template

    ############################
    # Publicly Exposed Methods #
    ############################

    def read_json(self, path: str, what: str) -> Optional[JsonTypes.Object]:
        """Read a JSON object, recording why it cannot be read.

        Args:
            path (str): The file.
            what (str): Its name in the reasons.

        Returns:
            Optional[JsonTypes.Object]: The object, or ``None``.
        """
        self.logger.debug("Reading the %s file.", what)
        try:
            loaded = json.loads(Path(path).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as error:
            self.reasons.append(f"The {what} file {path} cannot be read: {type(error).__name__}.")
            return None
        if not isinstance(loaded, dict):
            self.reasons.append(f"The {what} file {path} must hold a JSON object.")
            return None
        return cast(JsonTypes.Object, loaded)

    def check(self) -> Optional[DraftRecords]:
        """Read the verification and the summary, and check them with the template and the body file.

        Returns:
            Optional[DraftRecords]: ``None`` after recording why when anything is wrong, else what was read.
        """
        verification = self.read_json(self.options.verification_file, "verification")
        summary = self.read_json(self.options.summary_file, "summary")
        template = self._check_inputs(verification, summary, self._toplevel())
        if self.reasons or verification is None or summary is None:
            self.logger.debug("The inputs of the draft are refused: %d reasons.", len(self.reasons))
            return None
        return DraftRecords(verification, summary, template)

    def check_screenshots(self, sha: str) -> None:
        """Record every screenshot that is outside the specifications or missing at the verified commit.

        Args:
            sha (str): The verified commit.
        """
        self.logger.debug("Checking %d screenshots at %s.", len(self.options.screenshots), sha)
        if self.options.frontend and not self.options.screenshots:
            self.reasons.append("A FRONTEND ticket needs at least one --screenshot.")
        for path in self.options.screenshots:
            if posixpath.normpath(path) != path or not path.startswith(self.SCREENSHOT_ROOT):
                self.reasons.append(f"The screenshot {path} is not a normal path under {self.SCREENSHOT_ROOT}.")
                continue
            code, _, _ = self.runner.call(["git", "cat-file", "-e", f"{sha}:{path}"])
            if code != 0:
                self.reasons.append(f"The screenshot {path} does not exist at the verified commit {sha}.")
