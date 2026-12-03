from __future__ import annotations

# Standard library imports
import json
import os
import re
import subprocess
from datetime import UTC, datetime
from logging import Logger, getLogger
from typing import ClassVar, List, Optional, cast

# First-party imports
from erp_ci.models.json_types import JsonTypes
from erp_ci.runs.checkpoint_validator import CheckpointValidator
from erp_ci.runs.models.exceptions import SECheckpointRefused, SECheckpointUnreadable
from erp_ci.runs.models.stored_checkpoint import StoredCheckpoint


class CheckpointComments:
    """The checkpoints of one issue, as GitHub stores them: one comment per run.

    Attributes:
        MARKER (str): The start of the first line of a checkpoint comment, before the run identifier.
        SENTENCE (str): The sentence under the marker.
        AUTHOR_ENV (str): The environment variable that names the login of the agents' GitHub App.
        repo (str): The repository, ``owner/name``.
        issue (int): The issue number.
        validator (CheckpointValidator): Validates a checkpoint and the change of a stored one.
        logger (Logger): Logger instance.

    Notes:
        The checkpoint is one comment per run on the ticket's issue, never a file of the checkout nor a commit.
    """

    MARKER: ClassVar[str] = "<!-- agent-run-checkpoint run="
    SENTENCE: ClassVar[str] = "Checkpoint of the agent run, saved apart from the code."
    AUTHOR_ENV: ClassVar[str] = "AGENT_APP_LOGIN"

    def __init__(self, repo: str, issue: int, validator: CheckpointValidator, logger: Optional[Logger] = None) -> None:
        """Keep the issue whose comments hold the checkpoints.

        Args:
            repo (str): The repository, ``owner/name``.
            issue (int): The issue number.
            validator (CheckpointValidator): Validates a checkpoint and the change of a stored one.
            logger (Optional[Logger]): Logger instance.
        """
        self.repo = repo
        self.issue = issue
        self.validator = validator
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _body(self, checkpoint: JsonTypes.Object) -> str:
        """Render the comment that stores a checkpoint.

        Args:
            checkpoint (JsonTypes.Object): The checkpoint.

        Returns:
            str: The marker, a sentence and the JSON block.
        """
        self.logger.debug("Rendering the comment of run %s.", checkpoint["run"])
        block = json.dumps(checkpoint, indent=2, sort_keys=True)
        return f"{self.MARKER}{checkpoint['run']} -->\n{self.SENTENCE}\n\n```json\n{block}\n```\n"

    def _decode(self, body: str, run: str) -> JsonTypes.Object:
        """Read a checkpoint out of a comment.

        Args:
            body (str): The comment text.
            run (str): The run the comment is for.

        Returns:
            JsonTypes.Object: The validated checkpoint.

        Raises:
            SECheckpointUnreadable: When the comment holds no readable JSON block or an invalid checkpoint.
        """
        self.logger.debug("Decoding the checkpoint of run %s.", run)
        found = re.search(r"```json\n(.*?)\n```", body, re.DOTALL)
        if found is None:
            self.logger.error("The checkpoint of run %s has no json block.", run)
            raise SECheckpointUnreadable(f"Unreadable checkpoint of run {run}: no json block.")
        try:
            data = json.loads(found.group(1))
            checkpoint = self.validator.validate(data, True)
        except json.JSONDecodeError as error:
            self.logger.error("The checkpoint of run %s is invalid json.", run)
            raise SECheckpointUnreadable(f"Unreadable checkpoint of run {run}: invalid json, {error.msg}.") from error
        except (SECheckpointRefused, ValueError) as error:
            self.logger.error("The checkpoint of run %s is refused: %s.", run, type(error).__name__)
            raise SECheckpointUnreadable(f"Unreadable checkpoint of run {run}: {error}") from error
        if checkpoint["run"] != run:
            self.logger.error("The checkpoint of run %s holds another run.", run)
            raise SECheckpointUnreadable(f"Unreadable checkpoint of run {run}: its run is {checkpoint['run']}.")
        return checkpoint

    def _gh(self, args: List[str]) -> str:
        """Run ``gh`` and return its output.

        Args:
            args (List[str]): The arguments after ``gh``.

        Returns:
            str: What gh printed.

        Raises:
            SECheckpointUnreadable: When gh is missing or fails.
        """
        self.logger.debug("Running gh %s.", " ".join(args[:2]))
        try:
            done = subprocess.run(["gh", *args], capture_output=True, text=True, check=True)
        except (OSError, subprocess.CalledProcessError) as error:
            self.logger.error("gh %s failed: %s.", " ".join(args[:2]), type(error).__name__)
            raise SECheckpointUnreadable(f"GitHub could not be reached: {type(error).__name__}.") from error
        return done.stdout

    def _comments(self) -> List[JsonTypes.Object]:
        """List the comments of the issue, each with its id, body and author login.

        Returns:
            List[JsonTypes.Object]: The comments.

        Raises:
            SECheckpointUnreadable: When the listing cannot be read.
        """
        self.logger.debug("Reading the comments of issue %s.", self.issue)
        path = f"repos/{self.repo}/issues/{self.issue}/comments?per_page=100"
        text = self._gh(["api", path, "--paginate", "--jq", ".[] | {id, body, login: .user.login}"])
        decoder = json.JSONDecoder()
        comments: List[JsonTypes.Object] = []
        position = 0
        try:
            while True:
                while position < len(text) and text[position].isspace():
                    position += 1
                if position >= len(text):
                    return comments
                item, position = decoder.raw_decode(text, position)
                comments.append(cast(JsonTypes.Object, item))
        except json.JSONDecodeError as error:
            self.logger.error("The comments of issue %s are unreadable.", self.issue)
            raise SECheckpointUnreadable("The comments of the issue are unreadable: invalid json.") from error

    ############################
    # Publicly Exposed Methods #
    ############################

    def find(self, run: str) -> Optional[StoredCheckpoint]:
        """Find the one comment of a run, written by the agents' GitHub App.

        Args:
            run (str): The run identifier.

        Returns:
            Optional[StoredCheckpoint]: The comment id and its checkpoint, or None.

        Raises:
            SECheckpointUnreadable: When two comments hold the run or the one found is unreadable.
            SECheckpointRefused: When ``AGENT_APP_LOGIN`` is not set.

        Notes:
            **A comment with the marker written by anyone else is ignored**, as UC-F25-37 lets the agents write
            checkpoints only. The login comes from ``AGENT_APP_LOGIN``.
            It is never guessed: without it the script refuses.
        """
        first_line = f"{self.MARKER}{run} -->"
        author = os.environ.get(self.AUTHOR_ENV, "").strip()
        if not author:
            self.logger.error("The environment variable %s is not set.", self.AUTHOR_ENV)
            raise SECheckpointRefused(f"Missing {self.AUTHOR_ENV}. Must be the login of the agents' GitHub App.")
        mine = [
            c
            for c in self._comments()
            if c.get("login") == author and str(c.get("body", "")).splitlines()[:1] == [first_line]
        ]
        if len(mine) > 1:
            self.logger.error("Run %s has %d checkpoint comments.", run, len(mine))
            raise SECheckpointUnreadable(f"Unreadable checkpoint of run {run}: {len(mine)} comments hold it.")
        if not mine:
            self.logger.debug("Run %s has no checkpoint.", run)
            return None
        return StoredCheckpoint(mine[0]["id"], self._decode(str(mine[0]["body"]), run))

    def store(self, checkpoint: JsonTypes.Object, found: Optional[StoredCheckpoint]) -> None:
        """Write a validated checkpoint, as a new comment or in place.

        Args:
            checkpoint (JsonTypes.Object): The checkpoint, with its ``saved_at`` set here.
            found (Optional[StoredCheckpoint]): The stored comment id and checkpoint, if any.

        Raises:
            SECheckpointRefused: When the stored checkpoint forbids the change.
            SECheckpointUnreadable: When GitHub cannot be written.
        """
        if found is not None:
            self.validator.check_invariants(found.checkpoint, checkpoint)
        checkpoint["saved_at"] = datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
        body = f"body={self._body(checkpoint)}"
        base = f"repos/{self.repo}/issues"
        if found is None:
            self._gh(["api", "-X", "POST", f"{base}/{self.issue}/comments", "-f", body])
        else:
            self._gh(["api", "-X", "PATCH", f"{base}/comments/{found.comment_id}", "-f", body])
        self.logger.info("Stored the checkpoint of run %s.", checkpoint["run"])
