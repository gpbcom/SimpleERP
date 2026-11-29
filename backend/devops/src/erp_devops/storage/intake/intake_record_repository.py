from __future__ import annotations

# Standard library imports
import os
import tempfile
from logging import Logger, getLogger
from pathlib import Path
from typing import List, Optional

# Third-party imports
from pydantic import ValidationError

# First-party imports
from erp_devops.models.intake.intake_record import IntakeRecord
from erp_devops.storage.intake.exceptions import SEIntakeRecordUnreadableError, SEIntakeRecordUnwritableError


class IntakeRecordRepository:
    """Keep one JSON file per intake submission (UC-F25-01, UC-F25-02, BR-F25-02).

    Attributes:
        records_dir (Path): The folder that holds ``<submission_id>.json``.
        logger (Logger): Logger instance.

    Notes:
        - This file store keeps what was typed until the closed service has its database (an assumption of T1.08).
        - A save writes a temporary file in the same folder, then ``os.replace`` it, so a reader sees the whole old
          record or the whole new one, never half of one.
        - A listing reads every file, so a damaged file stops it with ``SEIntakeRecordUnreadableError``.
        - **The record holds personal data: its text, company and reporter are never logged.**
    """

    def __init__(self, records_dir: Path, logger: Optional[Logger] = None) -> None:
        """Initialise the repository.

        Args:
            records_dir (Path): The folder that holds the records, created on the first save.
            logger (Optional[Logger]): Logger instance.
        """
        self.records_dir = records_dir
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _path(self, submission_id: str) -> Path:
        """Give the file of a submission.

        Args:
            submission_id (str): The submission identifier.

        Returns:
            Path: ``<records_dir>/<submission_id>.json``.
        """
        return self.records_dir / f"{submission_id}.json"

    def _write(self, path: Path, content: str) -> None:
        """Write a file atomically.

        Args:
            path (Path): The final file.
            content (str): The text to store.

        Raises:
            OSError: If the folder or the file cannot be written.
        """
        self.records_dir.mkdir(parents=True, exist_ok=True)
        descriptor, temporary = tempfile.mkstemp(dir=self.records_dir, prefix=".record-", suffix=".tmp")
        try:
            with os.fdopen(descriptor, "w", encoding="utf-8") as stream:
                stream.write(content)
            os.replace(temporary, path)
        except OSError:
            Path(temporary).unlink(missing_ok=True)
            raise

    ############################
    # Publicly Exposed Methods #
    ############################

    def save(self, record: IntakeRecord) -> None:
        """Store a record, replacing the one of the same submission.

        Args:
            record (IntakeRecord): The record to store.

        Raises:
            SEIntakeRecordUnwritableError: If the record cannot be written.
        """
        submission_id = record.submission.submission_id
        self.logger.debug("Saving the intake record of submission %s.", submission_id)
        try:
            self._write(self._path(submission_id), record.model_dump_json())
        except OSError as error:
            self.logger.error(
                "Cannot save the intake record of submission %s: %s.", submission_id, type(error).__name__
            )
            raise SEIntakeRecordUnwritableError(
                f"Cannot save the intake record of submission {submission_id!r}."
            ) from error
        self.logger.info("Saved the intake record of submission %s.", submission_id)

    def load(self, submission_id: str) -> Optional[IntakeRecord]:
        """Read the record of a submission.

        Args:
            submission_id (str): The submission identifier.

        Returns:
            Optional[IntakeRecord]: The record, or ``None`` when there is none.

        Raises:
            SEIntakeRecordUnreadableError: If the file cannot be read or is not a valid record.
        """
        path = self._path(submission_id)
        self.logger.debug("Loading the intake record of submission %s.", submission_id)
        try:
            content = path.read_text(encoding="utf-8")
            return IntakeRecord.model_validate_json(content)
        except FileNotFoundError:
            self.logger.debug("No intake record for submission %s.", submission_id)
            return None
        except (OSError, UnicodeDecodeError, ValidationError) as error:
            self.logger.error(
                "Cannot read the intake record of submission %s: %s.", submission_id, type(error).__name__
            )
            raise SEIntakeRecordUnreadableError(
                f"Cannot read the intake record of submission {submission_id!r}."
            ) from error

    def list_records(self) -> List[IntakeRecord]:
        """Read every stored record, in the order of their submission identifiers.

        Returns:
            List[IntakeRecord]: The records, or an empty list when there is no folder or no record.

        Raises:
            SEIntakeRecordUnreadableError: If a file cannot be read or is not a valid record.
        """
        if not self.records_dir.is_dir():
            self.logger.debug("No intake record folder yet.")
            return []
        records: List[IntakeRecord] = []
        for path in sorted(self.records_dir.glob("*.json")):
            record = self.load(path.stem)
            if record is not None:
                records.append(record)
        self.logger.debug("Listed %d intake records.", len(records))
        return records

    def modified_at(self, submission_id: str) -> Optional[float]:
        """Give the time a record was last written.

        Args:
            submission_id (str): The submission identifier.

        Returns:
            Optional[float]: The modification time of its file, in seconds since the epoch, or ``None`` when there
                is no such record.
        """
        try:
            return self._path(submission_id).stat().st_mtime
        except FileNotFoundError:
            self.logger.debug("No intake record for submission %s.", submission_id)
            return None
