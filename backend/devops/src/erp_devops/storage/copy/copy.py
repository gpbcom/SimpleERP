from __future__ import annotations

# Standard library imports
import asyncio
from logging import Logger, getLogger
from pathlib import Path
from typing import List, Optional

# Third-party imports
from pydantic import ValidationError

# First-party imports
from erp_devops.storage.bases.base import BaseRepository
from erp_devops.storage.copy.exceptions import SECopyReadUnreadableError, SECopyStorageUnreadableError
from erp_models.base.no_payload import NoPayload
from erp_models.ids.record_id import RecordId
from erp_models.records.copy.exceptions import SEInvalidCopyReadException, SEInvalidMaskedCopyException
from erp_models.records.copy.masked import MaskedCopy
from erp_models.records.copy.read import CopyRead


class CopyRepository(BaseRepository[MaskedCopy, RecordId, MaskedCopy, NoPayload, NoPayload]):
    """Keep the masked copy of each run and the record of every read of a copy (D442, BR-F25-04).

    Attributes:
        copies_dir (Path): The folder holding ``<run_id>.json`` for each run, the masked copies.
        audit_path (Path): The append-only JSON-lines file of every read of a copy, served or refused.
        logger (Logger): Logger instance.

    Notes:
        - The entity is the masked copy: ``create`` saves the copy of a run, ``read`` gives it back by run id.
        - **Commands:** ``create`` and ``read`` of the copies, then ``create_copy_read``, ``read_copy_read`` and
          ``list_copy_reads`` of the record of reads.
        - **The record of reads only appends: an earlier line is never rewritten or removed.**
        - **Unsupported:** ``update``, ``delete`` and ``list`` raise ``SEOperationNotSupportedError``: a second save
          for the same run replaces the first through ``create``, and the copies are never listed.
        - The live data of a company is ``CompanySourceRepository``'s.
        - A save puts a temporary file beside the copy, then renames it over the copy.
        - The blocking file work of the async operations runs through ``asyncio.to_thread``, in sync helpers.
        - **No value of a copy is ever logged**, only the run ids.
    """

    def __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None:
        """Initialise the repository.

        Args:
            copies_dir (Path): The folder the copies are stored in, created on the first save.
            audit_path (Path): The file the reads are recorded in, created on the first append.
            logger (Optional[Logger]): Logger instance.
        """
        self.copies_dir = copies_dir
        self.audit_path = audit_path
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _path(self, run_id: RecordId) -> Path:
        """Return the file of a run.

        Args:
            run_id (RecordId): The run.

        Returns:
            Path: The file path.

        Raises:
            SECopyStorageUnreadableError: When the run id is not a plain file name.
        """
        if Path(run_id.value).name != run_id.value:
            self.logger.error("Refused the run id %r as a file name.", run_id.value)
            raise SECopyStorageUnreadableError(f"Invalid run id: {run_id.value!r}. Must be a plain file name.")
        return self.copies_dir / f"{run_id.value}.json"

    def _save(self, copy: MaskedCopy) -> MaskedCopy:
        """Write the copy of a run, replacing any earlier one, blocking.

        Args:
            copy (MaskedCopy): The copy to store.

        Returns:
            MaskedCopy: The copy stored.

        Raises:
            SECopyStorageUnreadableError: When the file cannot be written.
        """
        path = self._path(copy.run_id)
        temporary = path.with_suffix(".json.tmp")
        try:
            self.copies_dir.mkdir(parents=True, exist_ok=True)
            temporary.write_text(copy.model_dump_json(), encoding="utf-8")
            temporary.replace(path)
        except OSError as error:
            self.logger.error("Cannot write the copy of run %s: %s.", copy.run_id, type(error).__name__)
            raise SECopyStorageUnreadableError(f"Cannot write the copy of run {copy.run_id.value!r}.") from error
        self.logger.info("Saved the copy of run %s.", copy.run_id)
        return copy

    def _load(self, run_id: RecordId) -> Optional[MaskedCopy]:
        """Read the copy of a run, blocking.

        Args:
            run_id (RecordId): The run.

        Returns:
            Optional[MaskedCopy]: The copy, or ``None`` when the run never saved one.

        Raises:
            SECopyStorageUnreadableError: When the file is not a valid copy.
        """
        path = self._path(run_id)
        if not path.is_file():
            self.logger.debug("No copy for run %s.", run_id)
            return None
        try:
            copy = MaskedCopy.model_validate_json(path.read_text(encoding="utf-8"))
        except (OSError, ValueError, ValidationError, SEInvalidMaskedCopyException) as error:
            self.logger.error("Cannot read the copy of run %s: %s.", run_id, type(error).__name__)
            raise SECopyStorageUnreadableError(f"Cannot read the copy of run {run_id.value!r}.") from error
        self.logger.debug("Read the copy of run %s.", run_id)
        return copy

    def _append_read(self, read: CopyRead) -> CopyRead:
        """Append one read to the record of reads, blocking.

        Args:
            read (CopyRead): The read to record.

        Returns:
            CopyRead: The read recorded.

        Raises:
            SECopyReadUnreadableError: When the file cannot be written.
        """
        try:
            self.audit_path.parent.mkdir(parents=True, exist_ok=True)
            with self.audit_path.open("a", encoding="utf-8", newline="\n") as handle:
                handle.write(read.model_dump_json() + "\n")
        except OSError as error:
            self.logger.error("Cannot append to the audit %s: %s.", self.audit_path, type(error).__name__)
            raise SECopyReadUnreadableError(f"Cannot append to {str(self.audit_path)!r}.") from error
        self.logger.info("Audited a %s read of run %s.", read.outcome, read.run_id)
        return read

    def _load_reads(self, run_id: Optional[RecordId]) -> List[CopyRead]:
        """Read the recorded reads, in the order they were appended, blocking.

        Args:
            run_id (Optional[RecordId]): Keep only the reads of this run, or all when ``None``.

        Returns:
            List[CopyRead]: The reads, empty when there is no record file.

        Raises:
            SECopyReadUnreadableError: When the file or a line is not readable.
        """
        if not self.audit_path.exists():
            self.logger.debug("No audit file at %s.", self.audit_path)
            return []
        try:
            lines = [line for line in self.audit_path.read_text(encoding="utf-8").splitlines() if line.strip()]
            reads = [CopyRead.model_validate_json(line) for line in lines]
        except (OSError, ValueError, ValidationError, SEInvalidCopyReadException) as error:
            self.logger.error("Cannot read the audit %s: %s.", self.audit_path, type(error).__name__)
            raise SECopyReadUnreadableError(f"Cannot read {str(self.audit_path)!r}.") from error
        kept = [read for read in reads if run_id is None or read.run_id == run_id]
        self.logger.debug("Read %d audited reads, kept %d.", len(reads), len(kept))
        return kept

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: MaskedCopy) -> MaskedCopy:
        """Save the copy of a run, replacing any earlier one.

        Args:
            payload (MaskedCopy): The copy to store.

        Returns:
            MaskedCopy: The copy stored.

        Raises:
            SECopyStorageUnreadableError: When the file cannot be written.
        """
        self.logger.info("Start creating the copy of run %s.", payload.run_id.value)
        return await asyncio.to_thread(self._save, payload)

    async def read(self, key: RecordId) -> Optional[MaskedCopy]:
        """Read the copy of a run.

        Args:
            key (RecordId): The run.

        Returns:
            Optional[MaskedCopy]: The copy, or ``None`` when the run never saved one.

        Raises:
            SECopyStorageUnreadableError: When the file is not a valid copy.
        """
        self.logger.info("Start reading the copy of run %s.", key.value)
        return await asyncio.to_thread(self._load, key)

    async def update(self, key: RecordId, change: NoPayload) -> MaskedCopy:
        """Refuse: a copy is replaced by ``create``.

        Args:
            key (RecordId): The run.
            change (NoPayload): Nothing.

        Returns:
            MaskedCopy: Never returned, the call always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start updating the copy of run %s.", key.value)
        raise self._unsupported("update")

    async def delete(self, key: RecordId) -> None:
        """Refuse: a copy is kept.

        Args:
            key (RecordId): The run.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start deleting the copy of run %s.", key.value)
        raise self._unsupported("delete")

    async def list(self, query: NoPayload) -> List[MaskedCopy]:
        """Refuse: the copies are not listed.

        Args:
            query (NoPayload): Nothing.

        Returns:
            List[MaskedCopy]: Never returned, the call always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start listing the copies.")
        raise self._unsupported("list")

    async def create_copy_read(self, payload: CopyRead) -> CopyRead:
        """Append one read to the record of reads.

        Args:
            payload (CopyRead): The read to record.

        Returns:
            CopyRead: The read recorded.

        Raises:
            SECopyReadUnreadableError: When the file cannot be written.
        """
        self.logger.info("Start recording a read of run %s.", payload.run_id.value)
        return await asyncio.to_thread(self._append_read, payload)

    async def read_copy_read(self, key: RecordId) -> Optional[CopyRead]:
        """Find the first read recorded for a run.

        Args:
            key (RecordId): The run.

        Returns:
            Optional[CopyRead]: The read, or ``None`` when the run was never read.

        Raises:
            SECopyReadUnreadableError: When the file or a line is not readable.
        """
        self.logger.info("Start reading the first read of run %s.", key.value)
        reads = await asyncio.to_thread(self._load_reads, key)
        if not reads:
            self.logger.debug("No read recorded for run %s.", key)
            return None
        return reads[0]

    async def list_copy_reads(self, query: Optional[RecordId]) -> List[CopyRead]:
        """Read the recorded reads, in the order they were appended.

        Args:
            query (Optional[RecordId]): Keep only the reads of this run, or all when ``None``.

        Returns:
            List[CopyRead]: The reads, empty when there is no record file.

        Raises:
            SECopyReadUnreadableError: When the file or a line is not readable.
        """
        self.logger.info("Start listing the reads of %s.", query.value if query is not None else "every run")
        return await asyncio.to_thread(self._load_reads, query)
