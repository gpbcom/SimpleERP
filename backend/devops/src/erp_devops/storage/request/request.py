from __future__ import annotations

# Standard library imports
import asyncio
import os
import tempfile
from logging import Logger, getLogger
from pathlib import Path
from typing import List, Optional

# Third-party imports
from pydantic import ValidationError

# First-party imports
from erp_devops.storage.bases.base import BaseRepository
from erp_devops.storage.request.exceptions import (
    SERequestIntakeRecordUnreadableError,
    SERequestIntakeRecordUnwritableError,
)
from erp_models.ids.record_id import RecordId
from erp_models.records.request.intake.query import IntakeRecordQuery
from erp_models.records.request.intake.record import IntakeRecord


class RequestRepository(BaseRepository[IntakeRecord, RecordId, IntakeRecord, IntakeRecord, IntakeRecordQuery]):
    """Keep one JSON file per intake submission (UC-F25-01, UC-F25-02, BR-F25-02).

    Attributes:
        records_dir (Path): The folder that holds ``<submission_id>.json``.
        logger (Logger): Logger instance.

    Notes:
        - This file store keeps what was typed until the closed service has its database (an assumption of T1.08).
        - A write puts a temporary file in the same folder, then ``os.replace`` it, so a reader sees the whole old
          record or the whole new one, never half of one.
        - A listing reads every file, so a damaged file stops it with ``SERequestIntakeRecordUnreadableError``.
        - A record is never removed: ``delete`` raises ``SEOperationNotSupportedError``.
        - The modification time of a file is the private order of ``recently_changed_first``.
        - The blocking file work runs through ``asyncio.to_thread``, in private sync helpers.
        - **The record holds personal data: its text, company and reporter are never logged.**
    """

    def __init__(self, records_dir: Path, logger: Optional[Logger] = None) -> None:
        """Initialise the repository.

        Args:
            records_dir (Path): The folder that holds the records, created on the first write.
            logger (Optional[Logger]): Logger instance.
        """
        self.records_dir = records_dir
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _path(self, submission_id: RecordId) -> Path:
        """Give the file of a submission.

        Args:
            submission_id (RecordId): The submission identifier.

        Returns:
            Path: ``<records_dir>/<submission_id>.json``.
        """
        return self.records_dir / f"{submission_id.value}.json"

    def _write_atomically(self, path: Path, content: str) -> None:
        """Write a file atomically.

        Args:
            path (Path): The final file.
            content (str): The text to store.

        Raises:
            OSError: If the folder or the file cannot be written.
        """
        self.logger.debug("Writing one record file atomically.")
        self.records_dir.mkdir(parents=True, exist_ok=True)
        descriptor, temporary = tempfile.mkstemp(dir=self.records_dir, prefix=".record-", suffix=".tmp")
        try:
            with os.fdopen(descriptor, "w", encoding="utf-8") as stream:
                stream.write(content)
            os.replace(temporary, path)
        except OSError as error:
            self.logger.error("Cannot write one record file: %s.", type(error).__name__)
            Path(temporary).unlink(missing_ok=True)
            raise

    def _save(self, record: IntakeRecord) -> IntakeRecord:
        """Store a record, replacing the one of the same submission, blocking.

        Args:
            record (IntakeRecord): The record to store.

        Returns:
            IntakeRecord: The record stored.

        Raises:
            SERequestIntakeRecordUnwritableError: If the record cannot be written.
        """
        submission_id = record.submission.submission_id
        self.logger.debug("Saving one intake record.")
        try:
            self._write_atomically(self._path(submission_id), record.model_dump_json())
        except OSError as error:
            self.logger.error("Cannot save one intake record: %s.", type(error).__name__)
            raise SERequestIntakeRecordUnwritableError(
                f"Cannot save the intake record of submission {submission_id.value!r}."
            ) from error
        self.logger.info("Saved one intake record.")
        return record

    def _load(self, submission_id: RecordId) -> Optional[IntakeRecord]:
        """Read the record of a submission, blocking.

        Args:
            submission_id (RecordId): The submission identifier.

        Returns:
            Optional[IntakeRecord]: The record, or ``None`` when there is none.

        Raises:
            SERequestIntakeRecordUnreadableError: If the file cannot be read or is not a valid record.
        """
        self.logger.debug("Loading one intake record.")
        try:
            content = self._path(submission_id).read_text(encoding="utf-8")
            return IntakeRecord.model_validate_json(content)
        except FileNotFoundError:
            self.logger.debug("No intake record for the submission.")
            return None
        except (OSError, UnicodeDecodeError, ValidationError) as error:
            self.logger.error("Cannot read one intake record: %s.", type(error).__name__)
            raise SERequestIntakeRecordUnreadableError(
                f"Cannot read the intake record of submission {submission_id.value!r}."
            ) from error

    def _modified_at(self, submission_id: RecordId) -> float:
        """Give the time a record file was last written.

        Args:
            submission_id (RecordId): The submission identifier.

        Returns:
            float: The modification time, in seconds since the epoch, or ``0.0`` when the file is gone.
        """
        try:
            return self._path(submission_id).stat().st_mtime
        except FileNotFoundError:
            self.logger.debug("No intake record for the submission.")
            return 0.0

    def _list(self, recently_changed_first: bool) -> List[IntakeRecord]:
        """Read every stored record, blocking.

        Args:
            recently_changed_first (bool): Whether to put the last written record first.

        Returns:
            List[IntakeRecord]: The records by submission id, or by decreasing modification time.

        Raises:
            SERequestIntakeRecordUnreadableError: If a file cannot be read or is not a valid record.
        """
        if not self.records_dir.is_dir():
            self.logger.debug("No intake record folder yet.")
            return []
        identifiers = [RecordId(value=stem) for stem in sorted(path.stem for path in self.records_dir.glob("*.json"))]
        if recently_changed_first:
            identifiers.sort(key=self._modified_at, reverse=True)
        records: List[IntakeRecord] = []
        for submission_id in identifiers:
            record = self._load(submission_id)
            if record is not None:
                records.append(record)
        self.logger.debug("Listed %d intake records.", len(records))
        return records

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: IntakeRecord) -> IntakeRecord:
        """Write the record of a submission atomically.

        Args:
            payload (IntakeRecord): The record to store.

        Returns:
            IntakeRecord: The record stored.

        Raises:
            SERequestIntakeRecordUnwritableError: If the record cannot be written.
        """
        self.logger.info("Start creating one intake record.")
        return await asyncio.to_thread(self._save, payload)

    async def read(self, key: RecordId) -> Optional[IntakeRecord]:
        """Read the record of a submission.

        Args:
            key (RecordId): The submission identifier.

        Returns:
            Optional[IntakeRecord]: The record, or ``None`` when there is none.

        Raises:
            SERequestIntakeRecordUnreadableError: If the file cannot be read or is not a valid record.
        """
        self.logger.info("Start reading one intake record.")
        return await asyncio.to_thread(self._load, key)

    async def update(self, key: RecordId, change: IntakeRecord) -> IntakeRecord:
        """Replace the stored record of a submission atomically.

        Args:
            key (RecordId): The submission identifier, which ``change`` carries too.
            change (IntakeRecord): The record to store.

        Returns:
            IntakeRecord: The record stored.

        Raises:
            SERequestIntakeRecordUnwritableError: If the record cannot be written.
        """
        self.logger.info("Start updating one intake record.")
        return await asyncio.to_thread(self._save, change)

    async def delete(self, key: RecordId) -> None:
        """Refuse: an intake record is kept.

        Args:
            key (RecordId): The submission identifier.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start deleting one intake record.")
        raise self._unsupported("delete")

    async def list(self, query: IntakeRecordQuery) -> List[IntakeRecord]:
        """List every stored record.

        Args:
            query (IntakeRecordQuery): The order wanted.

        Returns:
            List[IntakeRecord]: The records by submission id, or the last written first.

        Raises:
            SERequestIntakeRecordUnreadableError: If a file cannot be read or is not a valid record.
        """
        self.logger.info("Start listing the intake records.")
        return await asyncio.to_thread(self._list, query.recently_changed_first)
