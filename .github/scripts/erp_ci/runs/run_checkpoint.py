from __future__ import annotations

# Standard library imports
import json
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, Optional

# First-party imports
from erp_ci.runs.checkpoint_comments import CheckpointComments
from erp_ci.runs.checkpoint_files import CheckpointFiles
from erp_ci.runs.checkpoint_validator import CheckpointValidator
from erp_ci.runs.models.exceptions import SECheckpointRefused


class RunCheckpoint:
    """The run checkpoint of one issue: save it, move it to a stage and load it.

    Attributes:
        DONE (int): Exit code of a command done.
        REFUSED (int): Exit code of a command refused with nothing written.
        USAGE_ERROR (int): Exit code of a wrong command line.
        UNREADABLE (int): Exit code of a checkpoint or a listing that cannot be read.
        NONE (int): Exit code when the run has no checkpoint.
        repo (str): The repository, ``owner/name``.
        issue (int): The issue number.
        validator (CheckpointValidator): Validates a checkpoint and the change of a stored one.
        comments (CheckpointComments): Reads and writes the checkpoints on GitHub.
        files (CheckpointFiles): Keeps the files outside the checkout.
        logger (Logger): Logger instance.
    """

    DONE: ClassVar[int] = 0
    REFUSED: ClassVar[int] = 1
    USAGE_ERROR: ClassVar[int] = 2
    UNREADABLE: ClassVar[int] = 3
    NONE: ClassVar[int] = 4

    def __init__(self, repo: str, issue: int, logger: Optional[Logger] = None) -> None:
        """Initialise the store of one issue.

        Args:
            repo (str): The repository, ``owner/name``.
            issue (int): The issue number.
            logger (Optional[Logger]): Logger instance.
        """
        self.repo = repo
        self.issue = issue
        self.logger = logger if logger else getLogger(__name__)
        self.validator = CheckpointValidator(repo, issue, self.logger)
        self.comments = CheckpointComments(repo, issue, self.validator, self.logger)
        self.files = CheckpointFiles(self.logger)

    ############################
    # Publicly Exposed Methods #
    ############################

    def save(self, file: Path) -> None:
        """Save the checkpoint of a file as the comment of its run.

        Args:
            file (Path): The JSON file, outside the checkout.

        Raises:
            SECheckpointRefused: When the file or the save is refused.
            SECheckpointUnreadable: When the stored checkpoint or GitHub is unreadable.
        """
        self.logger.debug("Saving the checkpoint file %s.", file.name)
        path = self.files.outside(file)
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as error:
            self.logger.error("The checkpoint file %s is not readable JSON.", file.name)
            raise SECheckpointRefused(f"Invalid file: {str(file)!r}. Must be readable JSON.") from error
        checkpoint = self.validator.validate(data, False)
        self.comments.store(checkpoint, self.comments.find(str(checkpoint["run"])))

    def mark(self, run: str, stage: str, options: Dict[str, str]) -> int:
        """Move the stored checkpoint of a run to a stage, and record what is given.

        Args:
            run (str): The run identifier.
            stage (str): The stage reached.
            options (Dict[str, str]): The other fields to set; an empty value is not given.

        Returns:
            int: ``DONE``, or ``NONE`` when the run has no checkpoint.

        Raises:
            SECheckpointRefused: When a value or the change is refused.
            SECheckpointUnreadable: When the stored checkpoint or GitHub is unreadable.
        """
        found = self.comments.find(run)
        if found is None:
            return self.NONE
        new = json.loads(json.dumps(found.checkpoint))
        new["stage"] = stage
        for field, value in options.items():
            if value == "":
                continue
            new[field] = int(value) if field == "draft_pull_request" and value.isdigit() else value
        self.comments.store(self.validator.validate(new, False), found)
        self.logger.info("Moved run %s to the stage %s.", run, stage)
        return self.DONE

    def load(self, run: str, out: Path) -> int:
        """Write the stored checkpoint of a run to a file outside the checkout.

        Args:
            run (str): The run identifier.
            out (Path): Where to write it.

        Returns:
            int: ``DONE``, or ``NONE`` when the run has no checkpoint.

        Raises:
            SECheckpointRefused: When ``out`` is inside the checkout.
            SECheckpointUnreadable: When the stored checkpoint or GitHub is unreadable.
        """
        target = self.files.outside(out)
        found = self.comments.find(run)
        if found is None:
            return self.NONE
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(found.checkpoint, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        self.logger.info("Loaded the checkpoint of run %s into %s.", run, target)
        return self.DONE
