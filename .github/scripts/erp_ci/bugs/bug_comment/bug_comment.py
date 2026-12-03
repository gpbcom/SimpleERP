from __future__ import annotations

# Standard library imports
import json
import os
import subprocess
import tempfile
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.bugs.bug_comment.models.exceptions import SEBugCommentPostFailed, SEBugCommentRecordInvalid
from erp_ci.models.json_types import JsonTypes


class BugComment:
    """Render the comment of a bug reproduction and post it on the user's issue.

    Attributes:
        OUTCOMES (List[str]): The outcomes a record may hold.
        AGENTS_LINE (str): The line saying the DevOps agents wrote the comment (BR-F25-01).
        repo (str): The repository, ``owner/name``.
        record_path (Path): The reproduction record, a JSON file.
        logger (Logger): Logger instance.

    Notes:
        - **The body holds only what the record holds** and the fixed sentences below, never another field and never
          a company (BR-F25-13, build study).
        - The body file is always removed, even when ``gh`` fails (TKT-27).
    """

    OUTCOMES: ClassVar[List[str]] = ["reproduced", "not_reproduced", "excluded_health_data"]
    AGENTS_LINE: ClassVar[str] = "_This comment was written by the SimpleERP DevOps agents, which are AI agents._"

    def __init__(self, repo: str, record_path: Path, logger: Optional[Logger] = None) -> None:
        """Create the comment.

        Args:
            repo (str): The repository, ``owner/name``.
            record_path (Path): The reproduction record.
            logger (Optional[Logger]): Logger instance.
        """
        self.repo = repo
        self.record_path = record_path
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _read(self) -> JsonTypes.Object:
        """Read and check the record.

        Returns:
            JsonTypes.Object: The record.

        Raises:
            SEBugCommentRecordInvalid: When the file is unreadable, not a JSON object, or has an unknown outcome.
        """
        try:
            record = json.loads(self.record_path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as error:
            self.logger.error("Cannot read the record: %s.", type(error).__name__)
            raise SEBugCommentRecordInvalid(f"The record {self.record_path} cannot be read as JSON.") from error
        if not isinstance(record, dict):
            self.logger.error("The record is not a JSON object.")
            raise SEBugCommentRecordInvalid(f"The record {self.record_path} is not a JSON object.")
        if record.get("outcome") not in self.OUTCOMES:
            self.logger.error("Unknown outcome %r.", record.get("outcome"))
            raise SEBugCommentRecordInvalid(
                f"Unknown outcome: {record.get('outcome')!r}. "  # noqa: E501
                f"Must be one of {self.OUTCOMES}."
            )
        request = record.get("request")
        if isinstance(request, bool) or not isinstance(request, int):
            self.logger.error("The record names no request.")
            raise SEBugCommentRecordInvalid("The record names no request number.")
        return record

    def _strings(self, value: JsonTypes.Value) -> List[str]:
        """Return the strings of a list, and nothing else.

        Args:
            value (JsonTypes.Value): A value of the record.

        Returns:
            List[str]: Its string items, empty when it is no list.
        """
        return [item for item in value if isinstance(item, str)] if isinstance(value, list) else []

    def _evidence(self, record: JsonTypes.Object) -> List[str]:
        """Render the steps and the evidence of a record.

        Args:
            record (JsonTypes.Object): The record.

        Returns:
            List[str]: The Markdown lines.
        """
        lines = ["**Steps**", ""]
        lines += [f"{number}. {step}" for number, step in enumerate(self._strings(record.get("steps")), start=1)]
        lines += ["", "**Evidence**", ""]
        lines += [f"- `{item}`" for item in self._strings(record.get("evidence"))]
        self.logger.debug("Rendered the steps and the evidence.")
        return lines

    def _causes(self, record: JsonTypes.Object, cause: JsonTypes.Object) -> List[str]:
        """Render the located causes, linked at the record's commit.

        Args:
            record (JsonTypes.Object): The record.
            cause (JsonTypes.Object): Its located cause.

        Returns:
            List[str]: The Markdown lines.
        """
        base = f"https://github.com/{self.repo}/blob/{record.get('commit')}"
        lines = ["", "**Cause found in the code**", ""]
        locations = cause.get("causes")
        for location in locations if isinstance(locations, list) else []:
            if not isinstance(location, dict):
                self.logger.warning("A cause location is not an object and is left out.")
                continue
            path, line = location.get("path"), location.get("line")
            lines.append(f"- [{path}:{line}]({base}/{path}#L{line}): {location.get('explanation')}")
        specs = self._strings(cause.get("specs"))
        if specs:
            lines += ["", "Specification pages: " + ", ".join(specs) + "."]
        return lines

    def _located(self, cause: JsonTypes.Value) -> Optional[JsonTypes.Object]:
        """Return the cause when it is found.

        Args:
            cause (JsonTypes.Value): The ``cause`` field of the record.

        Returns:
            Optional[JsonTypes.Object]: The cause, or ``None`` when it is absent or unknown.
        """
        if isinstance(cause, dict) and cause.get("status") == "found" and cause.get("causes"):
            self.logger.debug("The cause is located.")
            return cause
        self.logger.debug("The cause is not located.")
        return None

    def _render(self, record: JsonTypes.Object) -> str:
        """Render the body of the comment for the outcome of the record.

        Args:
            record (JsonTypes.Object): The record.

        Returns:
            str: The Markdown body.
        """
        outcome = record["outcome"]
        self.logger.debug("Rendering the comment of outcome %s.", outcome)
        if outcome == "excluded_health_data":
            lines = [
                "This request concerns a company whose data is out of the agents' reach (BR-F25-13).",
                "The DevOps agents did not open it and wrote no steps or evidence.",
                "A person will take over this request.",
            ]
        elif outcome == "not_reproduced":
            lines = [
                "The bug did not reproduce on the managed SimpleERP.",
                "The SimpleERP maintainer and the hosting engineer are asked for more information:",
                "what the user did, on which screen, and what they expected.",
            ]
        else:
            located = self._located(record.get("cause"))
            lines = ["The bug was reproduced on the managed SimpleERP.", "", *self._evidence(record)]
            if located is not None:
                lines += self._causes(record, located)
                lines += ["", "The SimpleERP maintainer can start from these locations."]
            else:
                lines += [
                    "",
                    "The cause is unknown. The SimpleERP maintainer is asked to look into it, "
                    "starting from the steps and the evidence above.",
                ]
        return "\n".join([*lines, "", self.AGENTS_LINE, ""])

    ############################
    # Publicly Exposed Methods #
    ############################

    def post(self) -> int:
        """Read the record and post its comment once.

        Returns:
            int: The number of the issue commented.

        Raises:
            SEBugCommentRecordInvalid: When the record is not valid.
            SEBugCommentPostFailed: When ``gh`` fails or is missing.
        """
        record = self._read()
        request = int(str(record["request"]))
        body = self._render(record)
        descriptor, name = tempfile.mkstemp(suffix=".md", prefix="bug-comment-")
        path = Path(name)
        try:
            with os.fdopen(descriptor, "w", encoding="utf-8") as handle:
                handle.write(body)
            command = ["gh", "issue", "comment", str(request), "--repo", self.repo, "--body-file", name]
            self.logger.debug("Posting the comment on issue %d.", request)
            try:
                result = subprocess.run(command, capture_output=True, text=True, check=False)
            except OSError as error:
                self.logger.error("Cannot run gh: %s.", type(error).__name__)
                raise SEBugCommentPostFailed("The gh command cannot be run.") from error
            if result.returncode != 0:
                self.logger.error("gh failed with exit code %d.", result.returncode)
                raise SEBugCommentPostFailed(result.stderr.strip() or "gh failed to post the comment.")
        finally:
            path.unlink(missing_ok=True)
        self.logger.info("Posted the comment on issue %d.", request)
        return request
