"""Save, mark and load the run checkpoint of the agent team, on GitHub (E-F25-23, UC-F25-37, BR-F25-30)."""

from __future__ import annotations

# Standard library imports
import argparse
import json
import math
import os
import re
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Sequence, Tuple, cast


class RunCheckpoint:
    """The run checkpoint of one issue: its comments on GitHub, its validation and its invariants.

    Attributes:
        USAGE (str): The help text of the command line.
        MARKER (str): The start of the first line of a checkpoint comment, before the run identifier.
        SENTENCE (str): The sentence under the marker.
        STAGES (Tuple[str, ...]): The last stage finished.
        STATES (Tuple[str, ...]): The lifecycle states of a checkpoint.
        ENDED (Tuple[str, ...]): The states in which a checkpoint never changes.
        STOP_CAUSES (Tuple[str, ...]): Why a run stopped.
        FIELDS (Tuple[str, ...]): Every field of a checkpoint, and no other is allowed.
        METRICS (Tuple[str, ...]): The metrics, each added up across resumes.
        COUNTERS (Tuple[str, ...]): The metrics that are whole numbers.
        AUTHOR_ENV (str): The environment variable that names the login of the agents' GitHub App.
        COMMIT (str): The pattern of a commit identifier.
        DONE (int): Exit code of a command done.
        REFUSED (int): Exit code of a command refused with nothing written.
        USAGE_ERROR (int): Exit code of a wrong command line.
        UNREADABLE (int): Exit code of a checkpoint or a listing that cannot be read.
        NONE (int): Exit code when the run has no checkpoint.
        repo (str): The repository, ``owner/name``.
        issue (int): The issue number.
    """

    USAGE: ClassVar[str] = """Save, mark and load the run checkpoint of the agent team (E-F25-23, UC-F25-37, BR-F25-30).

Usage:
    python3 .github/scripts/run_checkpoint.py save --repo R --issue N --file F
    python3 .github/scripts/run_checkpoint.py mark --repo R --issue N --run ID --stage S [--state S] [--stop-cause C]
        [--verified-commit SHA] [--candidate-commit SHA] [--integration-branch B] [--pull-request N]
    python3 .github/scripts/run_checkpoint.py load --repo R --issue N --run ID --out F

The checkpoint is one comment per run on the ticket's issue, never a file of the checkout nor a commit. An empty
option of ``mark`` means not given. ``--file`` and ``--out`` stay outside the checkout.

Exit codes: 0 done, 1 refused with nothing written, 2 usage, 3 unreadable, 4 no checkpoint for the run.
"""
    MARKER: ClassVar[str] = "<!-- agent-run-checkpoint run="
    SENTENCE: ClassVar[str] = "Checkpoint of the agent run, saved apart from the code."
    STAGES: ClassVar[Tuple[str, ...]] = ("started", "workers_done", "integrated", "verified", "pull_request_open")
    STATES: ClassVar[Tuple[str, ...]] = ("queued", "active", "interrupted", "finished", "abandoned")
    ENDED: ClassVar[Tuple[str, ...]] = ("finished", "abandoned")
    STOP_CAUSES: ClassVar[Tuple[str, ...]] = ("none", "lost_runner", "timeout", "turn_limit", "budget")
    FIELDS: ClassVar[Tuple[str, ...]] = (
        "run",
        "repository",
        "issue",
        "starting_commit",
        "worker_branches",
        "integration_branch",
        "candidate_commit",
        "stage",
        "verified_commit",
        "draft_pull_request",
        "stop_cause",
        "metrics",
        "saved_at",
        "state",
        "owner",
    )
    METRICS: ClassVar[Tuple[str, ...]] = ("elapsed_s", "ai_cost_usd", "repair_cycles", "maintainer_interventions")
    COUNTERS: ClassVar[Tuple[str, ...]] = ("repair_cycles", "maintainer_interventions")
    AUTHOR_ENV: ClassVar[str] = "AGENT_APP_LOGIN"
    COMMIT: ClassVar[str] = r"[0-9a-f]{40}"
    DONE: ClassVar[int] = 0
    REFUSED: ClassVar[int] = 1
    USAGE_ERROR: ClassVar[int] = 2
    UNREADABLE: ClassVar[int] = 3
    NONE: ClassVar[int] = 4

    def __init__(self, repo: str, issue: int) -> None:
        """Initialise the store of one issue.

        Args:
            repo (str): The repository, ``owner/name``.
            issue (int): The issue number.
        """
        self.repo = repo
        self.issue = issue

    ############################
    # Internal Helpers Methods #
    ############################

    def _commit(self, field: str, value: object, optional: bool) -> Optional[str]:
        """Validate a commit identifier.

        Args:
            field (str): The field name, for the message.
            value (object): The value to check.
            optional (bool): Whether None is allowed.

        Returns:
            Optional[str]: The commit, or None when optional and absent.

        Raises:
            ValueError: When the value is not 40 lowercase hexadecimal characters.
        """
        if value is None and optional:
            return None
        if not isinstance(value, str) or not re.fullmatch(self.COMMIT, value):
            raise ValueError(f"Invalid {field}: {value!r}. Must be 40 lowercase hexadecimal characters.")  # noqa: E501
        return value

    def _text(self, field: str, value: object, optional: bool = False) -> Optional[str]:
        """Validate a non-empty string.

        Args:
            field (str): The field name, for the message.
            value (object): The value to check.
            optional (bool): Whether None is allowed.

        Returns:
            Optional[str]: The stripped string, or None when optional and absent.

        Raises:
            ValueError: When the value is not a non-empty string.
        """
        if value is None and optional:
            return None
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"Invalid {field}: {value!r}. Must be a non-empty string.")  # noqa: E501
        return value.strip()

    def _choice(self, field: str, value: object, choices: Sequence[str]) -> str:
        """Validate a member of an enum.

        Args:
            field (str): The field name, for the message.
            value (object): The value to check.
            choices (Sequence[str]): The allowed values.

        Returns:
            str: The value.

        Raises:
            ValueError: When the value is not one of the choices.
        """
        if not isinstance(value, str) or value not in choices:
            raise ValueError(f"Invalid {field}: {value!r}. Must be one of {', '.join(choices)}.")  # noqa: E501
        return value

    def _workers(self, value: object) -> List[Dict[str, object]]:
        """Validate the worker branches.

        Args:
            value (object): The value to check.

        Returns:
            List[Dict[str, object]]: The branches, each with its role, branch and commits.

        Raises:
            ValueError: When the list or one of its entries is invalid.
        """
        if not isinstance(value, list):
            raise ValueError(f"Invalid worker_branches: {value!r}. Must be a list.")  # noqa: E501
        workers: List[Dict[str, object]] = []
        for entry in value:
            if not isinstance(entry, dict) or set(entry) != {"role", "branch", "commits"}:
                raise ValueError(f"Invalid worker_branches: {entry!r}. Must hold a role, a branch and commits.")  # noqa: E501
            commits = entry["commits"]
            if not isinstance(commits, list):
                raise ValueError(f"Invalid worker_branches commits: {commits!r}. Must be a list.")  # noqa: E501
            workers.append(
                {
                    "role": self._text("worker_branches role", entry["role"]),
                    "branch": self._text("worker_branches branch", entry["branch"]),
                    "commits": [self._commit("worker_branches commit", commit, False) for commit in commits],
                }
            )
        return workers

    def _metrics(self, value: object) -> Dict[str, object]:
        """Validate the metrics.

        Args:
            value (object): The value to check.

        Returns:
            Dict[str, object]: The four metrics.

        Raises:
            ValueError: When a metric is missing, unknown, negative or not a number.
        """
        if not isinstance(value, dict) or set(value) != set(self.METRICS):
            raise ValueError(f"Invalid metrics: {value!r}. Must hold {', '.join(self.METRICS)}.")  # noqa: E501
        for name in self.METRICS:
            number = value[name]
            whole = name in self.COUNTERS
            kind = int if whole else (int, float)
            if isinstance(number, bool) or not isinstance(number, kind) or not math.isfinite(number) or number < 0:
                raise ValueError(f"Invalid metrics {name}: {number!r}. Must be a number of 0 or more.")  # noqa: E501
        return dict(value)

    def _validate(self, data: object, require_saved_at: bool) -> Dict[str, object]:
        """Validate a whole checkpoint.

        Args:
            data (object): The decoded checkpoint.
            require_saved_at (bool): Whether ``saved_at`` must be present, as in a stored checkpoint.

        Returns:
            Dict[str, object]: The checkpoint, normalised.

        Raises:
            ValueError: When a field is missing, unknown or invalid.
        """
        if not isinstance(data, dict):
            raise ValueError(f"Invalid checkpoint: {data!r}. Must be a JSON object.")  # noqa: E501
        required = [name for name in self.FIELDS if name != "saved_at" or require_saved_at]
        missing = [name for name in required if name not in data]
        unknown = [name for name in data if name not in self.FIELDS]
        if missing or unknown:
            raise ValueError(f"Invalid fields: missing {missing}, unknown {unknown}. Must match the checkpoint.")  # noqa: E501
        issue = data["issue"]
        if isinstance(issue, bool) or not isinstance(issue, int) or issue != self.issue:
            raise ValueError(f"Invalid issue: {issue!r}. Must be {self.issue}.")  # noqa: E501
        if data["repository"] != self.repo:
            raise ValueError(f"Invalid repository: {data['repository']!r}. Must be {self.repo}.")  # noqa: E501
        pull_request = data["draft_pull_request"]
        if pull_request is not None and (
            isinstance(pull_request, bool) or not isinstance(pull_request, int) or pull_request < 1
        ):
            raise ValueError(f"Invalid draft_pull_request: {pull_request!r}. Must be a number or null.")  # noqa: E501
        saved_at = data.get("saved_at", "")
        if not isinstance(saved_at, str):
            raise ValueError(f"Invalid saved_at: {saved_at!r}. Must be a string.")  # noqa: E501
        return {
            "run": self._text("run", data["run"]),
            "repository": self.repo,
            "issue": issue,
            "starting_commit": self._commit("starting_commit", data["starting_commit"], False),
            "worker_branches": self._workers(data["worker_branches"]),
            "integration_branch": self._text("integration_branch", data["integration_branch"], True),
            "candidate_commit": self._commit("candidate_commit", data["candidate_commit"], True),
            "stage": self._choice("stage", data["stage"], self.STAGES),
            "verified_commit": self._commit("verified_commit", data["verified_commit"], True),
            "draft_pull_request": pull_request,
            "stop_cause": self._choice("stop_cause", data["stop_cause"], self.STOP_CAUSES),
            "metrics": self._metrics(data["metrics"]),
            "saved_at": saved_at,
            "state": self._choice("state", data["state"], self.STATES),
            "owner": self._text("owner", data["owner"]),
        }

    def _check_invariants(self, stored: Dict[str, object], new: Dict[str, object]) -> None:
        """Refuse a save that rewrites or loses what the stored checkpoint recorded.

        Args:
            stored (Dict[str, object]): The checkpoint on GitHub.
            new (Dict[str, object]): The checkpoint to save.

        Raises:
            ValueError: When the stored run has ended, or the save changes the starting commit, loses a worker
                branch or commit, replaces the draft pull request or lowers a metric.
        """
        if stored["state"] in self.ENDED:
            raise ValueError(f"Run {stored['run']} is {stored['state']}. A checkpoint that has ended is never changed.")  # noqa: E501
        if stored["starting_commit"] != new["starting_commit"]:
            raise ValueError("The starting commit never changes.")
        kept = {str(w["branch"]): w for w in cast(List[Dict[str, object]], new["worker_branches"])}
        for worker in cast(List[Dict[str, object]], stored["worker_branches"]):
            branch = str(worker["branch"])
            now = kept.get(branch)
            if now is None or now["role"] != worker["role"]:
                raise ValueError(f"The worker branch {branch} is lost. No worker branch is dropped.")  # noqa: E501
            lost = [c for c in cast(List[str], worker["commits"]) if c not in cast(List[str], now["commits"])]
            if lost:
                raise ValueError(f"The worker branch {branch} loses commits: {lost}. No commit is dropped.")  # noqa: E501
        pull_request = stored["draft_pull_request"]
        if pull_request is not None and new["draft_pull_request"] != pull_request:
            raise ValueError(f"The draft pull request {pull_request} is recorded. It is never replaced.")  # noqa: E501
        old_metrics = cast(Dict[str, float], stored["metrics"])
        new_metrics = cast(Dict[str, float], new["metrics"])
        for name in self.METRICS:
            if new_metrics[name] < old_metrics[name]:
                raise ValueError(f"The metric {name} decreases. Metrics are added up across resumes.")  # noqa: E501

    def _body(self, checkpoint: Dict[str, object]) -> str:
        """Render the comment that stores a checkpoint.

        Args:
            checkpoint (Dict[str, object]): The checkpoint.

        Returns:
            str: The marker, a sentence and the JSON block.
        """
        block = json.dumps(checkpoint, indent=2, sort_keys=True)
        return f"{self.MARKER}{checkpoint['run']} -->\n{self.SENTENCE}\n\n```json\n{block}\n```\n"

    def _decode(self, body: str, run: str) -> Dict[str, object]:
        """Read a checkpoint out of a comment.

        Args:
            body (str): The comment text.
            run (str): The run the comment is for.

        Returns:
            Dict[str, object]: The validated checkpoint.

        Raises:
            RuntimeError: When the comment holds no readable JSON block or an invalid checkpoint.
        """
        found = re.search(r"```json\n(.*?)\n```", body, re.DOTALL)
        if found is None:
            raise RuntimeError(f"Unreadable checkpoint of run {run}: no json block.")
        try:
            data = json.loads(found.group(1))
            checkpoint = self._validate(data, True)
        except json.JSONDecodeError as error:
            raise RuntimeError(f"Unreadable checkpoint of run {run}: invalid json, {error.msg}.") from error
        except ValueError as error:
            raise RuntimeError(f"Unreadable checkpoint of run {run}: {error}") from error
        if checkpoint["run"] != run:
            raise RuntimeError(f"Unreadable checkpoint of run {run}: its run is {checkpoint['run']}.")  # noqa: E501
        return checkpoint

    def _gh(self, args: List[str]) -> str:
        """Run ``gh`` and return its output.

        Args:
            args (List[str]): The arguments after ``gh``.

        Returns:
            str: What gh printed.

        Raises:
            RuntimeError: When gh is missing or fails.
        """
        try:
            done = subprocess.run(["gh", *args], capture_output=True, text=True, check=True)
        except (OSError, subprocess.CalledProcessError) as error:
            raise RuntimeError(f"GitHub could not be reached: {type(error).__name__}.") from error
        return done.stdout

    def _comments(self) -> List[Dict[str, object]]:
        """List the comments of the issue, each with its id, body and author login.

        Returns:
            List[Dict[str, object]]: The comments.

        Raises:
            RuntimeError: When the listing cannot be read.
        """
        path = f"repos/{self.repo}/issues/{self.issue}/comments?per_page=100"
        text = self._gh(["api", path, "--paginate", "--jq", ".[] | {id, body, login: .user.login}"])
        decoder = json.JSONDecoder()
        comments: List[Dict[str, object]] = []
        position = 0
        try:
            while True:
                while position < len(text) and text[position].isspace():
                    position += 1
                if position >= len(text):
                    return comments
                item, position = decoder.raw_decode(text, position)
                comments.append(cast(Dict[str, object], item))
        except json.JSONDecodeError as error:
            raise RuntimeError("The comments of the issue are unreadable: invalid json.") from error

    def _find(self, run: str) -> Optional[Tuple[object, Dict[str, object]]]:
        """Find the one comment of a run, written by the agents' GitHub App.

        Args:
            run (str): The run identifier.

        Returns:
            Optional[Tuple[object, Dict[str, object]]]: The comment id and its checkpoint, or None.

        Raises:
            RuntimeError: When two comments hold the run or the one found is unreadable.
            ValueError: When ``AGENT_APP_LOGIN`` is not set.

        Notes:
            **A comment with the marker written by anyone else is ignored**, as UC-F25-37 lets the agents write
            checkpoints only. The login comes from ``AGENT_APP_LOGIN``.
            It is never guessed: without it the script refuses.
        """
        first_line = f"{self.MARKER}{run} -->"
        author = os.environ.get(self.AUTHOR_ENV, "").strip()
        if not author:
            raise ValueError(f"Missing {self.AUTHOR_ENV}. Must be the login of the agents' GitHub App.")  # noqa: E501
        mine = [
            c
            for c in self._comments()
            if c.get("login") == author and str(c.get("body", "")).splitlines()[:1] == [first_line]
        ]
        if len(mine) > 1:
            raise RuntimeError(f"Unreadable checkpoint of run {run}: {len(mine)} comments hold it.")
        if not mine:
            return None
        return mine[0]["id"], self._decode(str(mine[0]["body"]), run)

    def _store(self, checkpoint: Dict[str, object], found: Optional[Tuple[object, Dict[str, object]]]) -> None:
        """Write a validated checkpoint, as a new comment or in place.

        Args:
            checkpoint (Dict[str, object]): The checkpoint, with its ``saved_at`` set here.
            found (Optional[Tuple[object, Dict[str, object]]]): The stored comment id and checkpoint, if any.

        Raises:
            ValueError: When the stored checkpoint forbids the change.
            RuntimeError: When GitHub cannot be written.
        """
        if found is not None:
            self._check_invariants(found[1], checkpoint)
        checkpoint["saved_at"] = datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
        body = f"body={self._body(checkpoint)}"
        base = f"repos/{self.repo}/issues"
        if found is None:
            self._gh(["api", "-X", "POST", f"{base}/{self.issue}/comments", "-f", body])
        else:
            self._gh(["api", "-X", "PATCH", f"{base}/comments/{found[0]}", "-f", body])

    def _toplevel(self) -> Optional[Path]:
        """Return the checkout the script runs in, if any.

        Returns:
            Optional[Path]: The top level of the git work tree, or None outside one.
        """
        try:
            done = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=True)
        except (OSError, subprocess.CalledProcessError):
            return None
        return Path(done.stdout.strip()).resolve()

    def _outside(self, path: Path) -> Path:
        """Refuse a path inside the checkout.

        Args:
            path (Path): The file to read or write.

        Returns:
            Path: The resolved path.

        Raises:
            ValueError: When the path is inside the checkout.
        """
        resolved = path.resolve()
        top = self._toplevel()
        if top is not None and (resolved == top or top in resolved.parents):
            raise ValueError(f"Invalid path: {str(path)!r}. Must be outside the checkout.")  # noqa: E501
        return resolved

    ############################
    # Publicly Exposed Methods #
    ############################

    def save(self, file: Path) -> None:
        """Save the checkpoint of a file as the comment of its run.

        Args:
            file (Path): The JSON file, outside the checkout.

        Raises:
            ValueError: When the file or the save is refused.
            RuntimeError: When the stored checkpoint or GitHub is unreadable.
        """
        path = self._outside(file)
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as error:
            raise ValueError(f"Invalid file: {str(file)!r}. Must be readable JSON.") from error  # noqa: E501
        checkpoint = self._validate(data, False)
        self._store(checkpoint, self._find(str(checkpoint["run"])))

    def mark(self, run: str, stage: str, options: Dict[str, str]) -> int:
        """Move the stored checkpoint of a run to a stage, and record what is given.

        Args:
            run (str): The run identifier.
            stage (str): The stage reached.
            options (Dict[str, str]): The other fields to set; an empty value is not given.

        Returns:
            int: ``DONE``, or ``NONE`` when the run has no checkpoint.

        Raises:
            ValueError: When a value or the change is refused.
            RuntimeError: When the stored checkpoint or GitHub is unreadable.
        """
        found = self._find(run)
        if found is None:
            return self.NONE
        new = json.loads(json.dumps(found[1]))
        new["stage"] = stage
        for field, value in options.items():
            if value == "":
                continue
            new[field] = int(value) if field == "draft_pull_request" and value.isdigit() else value
        self._store(self._validate(new, False), found)
        return self.DONE

    def load(self, run: str, out: Path) -> int:
        """Write the stored checkpoint of a run to a file outside the checkout.

        Args:
            run (str): The run identifier.
            out (Path): Where to write it.

        Returns:
            int: ``DONE``, or ``NONE`` when the run has no checkpoint.

        Raises:
            ValueError: When ``out`` is inside the checkout.
            RuntimeError: When the stored checkpoint or GitHub is unreadable.
        """
        target = self._outside(out)
        found = self._find(run)
        if found is None:
            return self.NONE
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(found[1], indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return self.DONE

    @classmethod
    def parser(cls) -> argparse.ArgumentParser:
        """Build the command line.

        Returns:
            argparse.ArgumentParser: The parser, with its three subcommands.
        """
        parser = argparse.ArgumentParser(prog="run_checkpoint.py", usage=cls.USAGE)
        commands = parser.add_subparsers(dest="command", required=True)
        for name in ("save", "mark", "load"):
            command = commands.add_parser(name, usage=cls.USAGE)
            command.add_argument("--repo", required=True)
            command.add_argument("--issue", required=True, type=int)
            if name != "save":
                command.add_argument("--run", required=True)
        commands.choices["save"].add_argument("--file", required=True, type=Path)
        commands.choices["load"].add_argument("--out", required=True, type=Path)
        mark = commands.choices["mark"]
        mark.add_argument("--stage", required=True)
        for option in (
            "state",
            "stop-cause",
            "verified-commit",
            "candidate-commit",
            "integration-branch",
            "pull-request",
        ):
            mark.add_argument(f"--{option}", default="")
        return parser

    @classmethod
    def main(cls, argv: List[str]) -> int:
        """Run one command and return its exit code.

        Args:
            argv (List[str]): The command line without the program name.

        Returns:
            int: The exit code of the module docstring.
        """
        arguments = cls.parser().parse_args(argv)
        store = cls(arguments.repo, arguments.issue)
        try:
            match arguments.command:
                case "save":
                    store.save(arguments.file)
                    return cls.DONE
                case "mark":
                    options = {
                        "state": arguments.state,
                        "stop_cause": arguments.stop_cause,
                        "verified_commit": arguments.verified_commit,
                        "candidate_commit": arguments.candidate_commit,
                        "integration_branch": arguments.integration_branch,
                        "draft_pull_request": arguments.pull_request,
                    }
                    return store.mark(arguments.run, arguments.stage, options)
                case _:
                    return store.load(arguments.run, arguments.out)
        except ValueError as error:
            print(f"Refused: {error}", file=sys.stderr)
            return cls.REFUSED
        except RuntimeError as error:
            print(str(error), file=sys.stderr)
            return cls.UNREADABLE


if __name__ == "__main__":
    sys.exit(RunCheckpoint.main(sys.argv[1:]))
