"""Open or update the agent team's DRAFT pull request after a PASS verification (UC-F25-36, BR-F25-29).

Usage:
    python3 .github/scripts/draft_pull_request.py --repo <owner/name> --branch <branch> --base <base>
        --verification <file.json> --summary <file.json> --body-file <file.md>
        [--checkpoint <file.json>] [--frontend] [--screenshot <path> ...] [--template <file.md>]

Exit codes: 0 with ``pull_request=<n>`` on stdout, 1 when the pull request is refused (the reasons are on stderr),
2 on a usage error.

The pull request is refused unless the verification is ``Passed`` with the verdict ``PASS``, the remote head of the
branch is the verified commit, the summary is complete and every check has an integer exit code. The body is written
only to ``--body-file``, which must lie outside the checkout. The script only creates a draft, edits a pull request
and removes the ``automerge`` label: it never merges, marks ready, reviews or adds a label (BR-F25-05).
It uses the standard library only, as the runner's ``python3`` runs it.
"""

from __future__ import annotations

# Standard library imports
import argparse
import json
import posixpath
import re
import subprocess
import sys
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Pattern, Tuple, cast


class DraftPullRequest:
    """Check a verified candidate, render its body and open or update its draft pull request.

    Attributes:
        PLACEHOLDERS (List[str]): The placeholders every template must hold.
        SUMMARY_FIELDS (List[str]): The parts of the summary, all required.
        SCREENSHOT_ROOT (str): The only folder a screenshot may come from.
        TEMPLATE_PATH (str): The default template, from the repository root.
        LABEL (str): The label the script removes and never adds.
        SHA_PATTERN (Pattern[str]): A full commit hash.
        repo (str): The repository, ``owner/name``.
        branch (str): The head branch of the pull request.
        base (str): The branch the pull request targets.
        verification_file (str): The verification record, JSON.
        summary_file (str): The release engineer's summary, JSON.
        body_file (str): Where the body is written.
        checkpoint_file (Optional[str]): The run checkpoint, JSON.
        frontend (bool): Whether the ticket is a FRONTEND one.
        screenshots (List[str]): The screenshots, as paths of the repository.
        template_file (Optional[str]): The template, or ``None`` for the default.
        reasons (List[str]): Why the pull request is refused.
        warnings (List[str]): What was done that the person must know.
        labels (List[str]): The labels of the pull request to update.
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
    LABEL: ClassVar[str] = "automerge"
    SHA_PATTERN: ClassVar[Pattern[str]] = re.compile(r"^[0-9a-f]{40}$")

    def __init__(self, arguments: argparse.Namespace) -> None:
        """Keep the parsed command line.

        Args:
            arguments (argparse.Namespace): The parsed command line.
        """
        self.repo = str(arguments.repo)
        self.branch = str(arguments.branch)
        self.base = str(arguments.base)
        self.verification_file = str(arguments.verification)
        self.summary_file = str(arguments.summary)
        self.body_file = str(arguments.body_file)
        self.checkpoint_file: Optional[str] = arguments.checkpoint
        self.frontend = bool(arguments.frontend)
        self.screenshots: List[str] = list(arguments.screenshot or [])
        self.template_file: Optional[str] = arguments.template
        self.reasons: List[str] = []
        self.warnings: List[str] = []
        self.labels: List[str] = []

    ############################
    # Internal Helpers Methods #
    ############################

    def _run(self, command: List[str]) -> Tuple[int, str, str]:
        """Run a command and return its exit code, output and error output.

        Args:
            command (List[str]): The command and its arguments.

        Returns:
            Tuple[int, str, str]: The exit code, stdout and stderr, with 127 when the command is missing.
        """
        try:
            done = subprocess.run(command, capture_output=True, text=True, check=False)
        except OSError as error:
            return 127, "", f"{command[0]}: {type(error).__name__}"
        return done.returncode, done.stdout, done.stderr

    def _gh_json(self, command: List[str]) -> Optional[Dict[str, object]]:
        """Run a ``gh`` call and return its JSON, or ``None`` after recording why it failed.

        Args:
            command (List[str]): The ``gh`` arguments.

        Returns:
            Optional[Dict[str, object]]: The object, or a ``{"items": [...]}`` wrapper of a list, or ``None``.
        """
        code, out, err = self._run(["gh", *command])
        name = " ".join(command[:2])
        if code != 0:
            self.reasons.append(f"The call gh {name} failed: {err.strip() or 'no message'}")
            return None
        try:
            loaded = json.loads(out)
        except json.JSONDecodeError:
            self.reasons.append(f"The call gh {name} did not answer with JSON.")
            return None
        return cast(Dict[str, object], loaded) if isinstance(loaded, dict) else {"items": loaded}

    def _read_json(self, path: str, what: str) -> Optional[Dict[str, object]]:
        """Read a JSON object, recording why it cannot be read.

        Args:
            path (str): The file.
            what (str): Its name in the reasons.

        Returns:
            Optional[Dict[str, object]]: The object, or ``None``.
        """
        try:
            loaded = json.loads(Path(path).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as error:
            self.reasons.append(f"The {what} file {path} cannot be read: {type(error).__name__}.")
            return None
        if not isinstance(loaded, dict):
            self.reasons.append(f"The {what} file {path} must hold a JSON object.")
            return None
        return cast(Dict[str, object], loaded)

    def _text(self, value: object) -> bool:
        """Tell whether a value is a non-empty string.

        Args:
            value (object): The value.

        Returns:
            bool: ``True`` for a string with a visible character.
        """
        return isinstance(value, str) and bool(value.strip())

    def _toplevel(self) -> Optional[str]:
        """Return the root of the checkout the script runs in.

        Returns:
            Optional[str]: The resolved root, or ``None`` after recording why there is none.
        """
        code, out, _ = self._run(["git", "rev-parse", "--show-toplevel"])
        if code != 0 or not out.strip():
            self.reasons.append("The script must run inside the checkout of the verified commit.")
            return None
        return str(Path(out.strip()).resolve())

    def _check_summary(self, summary: Dict[str, object]) -> None:
        """Record every part of the summary that is missing or empty.

        Args:
            summary (Dict[str, object]): The summary.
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

    def _acceptance_ok(self, item: object) -> bool:
        """Tell whether an acceptance entry has a criterion and a result.

        Args:
            item (object): The entry.

        Returns:
            bool: ``True`` when both are non-empty strings.
        """
        return isinstance(item, dict) and self._text(item.get("criterion")) and self._text(item.get("result"))

    def _check_verification(self, verification: Dict[str, object]) -> None:
        """Record why a verification does not allow a pull request.

        Args:
            verification (Dict[str, object]): The verification record.
        """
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

    def _check_screenshots(self, sha: str) -> None:
        """Record every screenshot that is outside the specifications or missing at the verified commit.

        Args:
            sha (str): The verified commit.
        """
        if self.frontend and not self.screenshots:
            self.reasons.append("A FRONTEND ticket needs at least one --screenshot.")
        for path in self.screenshots:
            if posixpath.normpath(path) != path or not path.startswith(self.SCREENSHOT_ROOT):
                self.reasons.append(f"The screenshot {path} is not a normal path under {self.SCREENSHOT_ROOT}.")
                continue
            code, _, _ = self._run(["git", "cat-file", "-e", f"{sha}:{path}"])
            if code != 0:
                self.reasons.append(f"The screenshot {path} does not exist at the verified commit {sha}.")

    def _fence(self, lines: List[str]) -> str:
        """Wrap lines in a code fence longer than any backtick run they hold.

        Args:
            lines (List[str]): The lines, kept verbatim.

        Returns:
            str: The fenced block.
        """
        longest = max([len(run) for line in lines for run in re.findall(r"`+", line)] + [2])
        fence = "`" * (longest + 1)
        return "\n".join([fence, *lines, fence])

    def _values(self, summary: Dict[str, object], verification: Dict[str, object], sha: str) -> Dict[str, str]:
        """Compute what each placeholder is replaced with.

        Args:
            summary (Dict[str, object]): The validated summary.
            verification (Dict[str, object]): The validated verification.
            sha (str): The verified commit.

        Returns:
            Dict[str, str]: The text of each placeholder.
        """
        changes = "\n".join(f"- {item}" for item in cast(List[str], summary["changes"]))
        entries = cast(List[Dict[str, str]], summary["acceptance"])
        acceptance = "\n".join(f"- {entry['criterion']}: {entry['result']}" for entry in entries)
        limits = cast(List[str], summary["known_limits"])
        checks = cast(List[Dict[str, object]], verification["checks"])
        commands = self._fence(
            [f"exit {check['exit_code']} | {check['command']} | evidence: {check['evidence']}" for check in checks]
        )
        if self.screenshots:
            shots = "\n\n".join(
                f"![{path}](https://github.com/{self.repo}/blob/{sha}/{path}?raw=true)" for path in self.screenshots
            )
        else:
            shots = "This ticket is not FRONTEND: it has no screenshots."
        return {
            "issue": f"#{summary['issue']}",
            "problem": str(summary["problem"]).strip(),
            "changes": changes,
            "acceptance": acceptance,
            "verified_commit": sha,
            "commands": commands,
            "known_limits": "\n".join(f"- {item}" for item in limits) if limits else "None reported.",
            "review": str(summary["review"]).strip(),
            "screenshots": shots,
            "ci": "The GitHub CI results are not reported yet. They are separate from the local checks above.",
        }

    def _fill(self, template: str, values: Dict[str, str]) -> str:
        """Replace each placeholder in one pass, so that a value holding braces is never replaced again.

        Args:
            template (str): The template text.
            values (Dict[str, str]): The text of each placeholder.

        Returns:
            str: The body.
        """
        parts = re.split(r"(\{\{\w+\}\})", template)
        return "".join(values.get(part[2:-2], part) if part.startswith("{{") else part for part in parts)

    def _label_names(self, labels: object) -> List[str]:
        """Return the names of the labels of a pull request.

        Args:
            labels (object): The ``labels`` of a ``gh`` answer.

        Returns:
            List[str]: The names.
        """
        if not isinstance(labels, list):
            return []
        return [str(label["name"]) for label in labels if isinstance(label, dict) and "name" in label]

    def _find_target(self) -> Optional[int]:
        """Find the pull request to update, or ``None`` when a draft must be created.

        Returns:
            Optional[int]: The pull request number to update, or ``None``.
        """
        number: Optional[int] = None
        if self.checkpoint_file is not None:
            checkpoint = self._read_json(self.checkpoint_file, "checkpoint")
            if checkpoint is None:
                return None
            recorded = checkpoint.get("draft_pull_request")
            if isinstance(recorded, int) and not isinstance(recorded, bool):
                number = recorded
        if number is not None:
            view = self._gh_json(
                ["pr", "view", str(number), "-R", self.repo, "--json", "number,state,headRefName,isDraft,labels"]
            )
            if view is None:
                return None
            if view.get("state") != "OPEN" or view.get("headRefName") != self.branch:
                self.reasons.append(
                    f"The pull request {number} of the checkpoint is {view.get('state')} on "
                    f"{view.get('headRefName')}, so no new one is opened."
                )
                return None
            self.labels = self._label_names(view.get("labels"))
            return number
        listed = self._gh_json(
            ["pr", "list", "-R", self.repo, "--head", self.branch, "--state", "open", "--json", "number,isDraft,labels"]
        )
        if listed is None:
            return None
        items = listed.get("items")
        if isinstance(items, list) and items and isinstance(items[0], dict):
            first = cast(Dict[str, object], items[0])
            found = first.get("number")
            if isinstance(found, int):
                self.labels = self._label_names(first.get("labels"))
                return found
        return None

    def _create(self, title: str) -> Optional[int]:
        """Create the draft pull request.

        Args:
            title (str): The pull request title.

        Returns:
            Optional[int]: The new number, or ``None`` after recording why it failed.
        """
        code, out, err = self._run(
            [
                *["gh", "pr", "create", "-R", self.repo, "--draft", "--head", self.branch, "--base", self.base],
                *["--title", title, "--body-file", self.body_file],
            ]
        )
        found = re.search(r"/pull/(\d+)\s*$", out.strip())
        if code != 0 or found is None:
            self.reasons.append(f"The draft pull request cannot be created: {err.strip() or out.strip()}")
            return None
        return int(found.group(1))

    def _update(self, target: int, title: str) -> bool:
        """Update a pull request, and remove the ``automerge`` label when it holds it.

        Args:
            target (int): The pull request number.
            title (str): The pull request title.

        Returns:
            bool: ``True`` when it worked, ``False`` after recording why it did not.
        """
        number = str(target)
        code, _, err = self._run(
            ["gh", "pr", "edit", number, "-R", self.repo, "--title", title, "--body-file", self.body_file]
        )
        if code != 0:
            self.reasons.append(f"The pull request {target} cannot be updated: {err.strip()}")
            return False
        if self.LABEL not in self.labels:
            return True
        code, _, err = self._run(["gh", "pr", "edit", number, "-R", self.repo, "--remove-label", self.LABEL])
        if code != 0:
            self.reasons.append(f"The label {self.LABEL} cannot be removed from {target}: {err.strip()}")
            return False
        self.warnings.append(f"Removed the {self.LABEL} label from pull request {target}.")
        return True

    def _refuse(self) -> int:
        """Print the reasons the pull request is refused.

        Returns:
            int: ``1``.
        """
        for reason in self.reasons:
            print(f"Refused: {reason}", file=sys.stderr)
        return 1

    def _check_inputs(
        self, verification: Optional[Dict[str, object]], summary: Optional[Dict[str, object]], top: Optional[str]
    ) -> str:
        """Check everything that needs no GitHub call, and return the template text.

        Args:
            verification (Optional[Dict[str, object]]): The verification, if it was read.
            summary (Optional[Dict[str, object]]): The summary, if it was read.
            top (Optional[str]): The checkout root, if there is one.

        Returns:
            str: The template text, empty when it cannot be read.
        """
        template = ""
        path = self.template_file or self._default_template(top)
        if path is not None:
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
        if top is not None and Path(self.body_file).resolve().is_relative_to(top):
            self.reasons.append(f"The body file {self.body_file} must be outside the checkout {top}.")
        return template

    def _default_template(self, top: Optional[str]) -> str:
        """Return the default template: the checkout's own, else the one of the repository holding this script.

        Args:
            top (Optional[str]): The checkout root, if there is one.

        Returns:
            str: The path of the template.
        """
        own = Path(top) / self.TEMPLATE_PATH if top else None
        if own is not None and own.is_file():
            return str(own)
        return str(Path(__file__).resolve().parents[2] / self.TEMPLATE_PATH)

    def _check_head(self, sha: str) -> None:
        """Record why the remote head is not the verified commit.

        Args:
            sha (str): The verified commit.
        """
        code, out, err = self._run(
            ["gh", "api", f"repos/{self.repo}/git/ref/heads/{self.branch}", "--jq", ".object.sha"]
        )
        head = out.strip().lower()
        if code != 0:
            self.reasons.append(f"The remote head of {self.branch} cannot be read: {err.strip() or 'no message'}")
        elif head != sha:
            self.reasons.append(f"The remote head {head} of {self.branch} differs from the verified commit {sha}.")

    ############################
    # Publicly Exposed Methods #
    ############################

    def run(self) -> int:
        """Validate, render and open or update the draft pull request.

        Returns:
            int: ``0`` when the pull request is open, ``1`` when it is refused.
        """
        verification = self._read_json(self.verification_file, "verification")
        summary = self._read_json(self.summary_file, "summary")
        template = self._check_inputs(verification, summary, self._toplevel())
        if self.reasons or verification is None or summary is None:
            return self._refuse()
        sha = str(verification["candidate_commit"])
        self._check_screenshots(sha)
        self._check_head(sha)
        target = None if self.reasons else self._find_target()
        if self.reasons:
            return self._refuse()
        body = self._fill(template, self._values(summary, verification, sha))
        Path(self.body_file).write_text(body, encoding="utf-8")
        title = str(summary["title"]).strip()
        if target is None:
            target = self._create(title)
        elif not self._update(target, title):
            target = None
        if target is None:
            return self._refuse()
        for warning in self.warnings:
            print(warning, file=sys.stderr)
        print(f"pull_request={target}")
        return 0

    @classmethod
    def main(cls, argv: List[str]) -> int:
        """Parse the command line and run.

        Args:
            argv (List[str]): The arguments after the program name.

        Returns:
            int: The exit code.
        """
        parser = argparse.ArgumentParser(description="Open or update the draft pull request of a verified branch.")
        parser.add_argument("--repo", required=True)
        parser.add_argument("--branch", required=True)
        parser.add_argument("--base", required=True)
        parser.add_argument("--verification", required=True)
        parser.add_argument("--summary", required=True)
        parser.add_argument("--body-file", required=True)
        parser.add_argument("--checkpoint")
        parser.add_argument("--frontend", action="store_true")
        parser.add_argument("--screenshot", action="append")
        parser.add_argument("--template")
        return cls(parser.parse_args(argv)).run()


if __name__ == "__main__":
    sys.exit(DraftPullRequest.main(sys.argv[1:]))
