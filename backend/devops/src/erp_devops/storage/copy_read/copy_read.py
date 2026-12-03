from __future__ import annotations

# Standard library imports
import asyncio
from logging import Logger, getLogger
from pathlib import Path
from typing import List, Optional

# Third-party imports
from pydantic import ValidationError

# First-party imports
from erp_devops.entities.repositories.base import BaseRepository
from erp_devops.models.copies.copy_read import CopyRead
from erp_devops.models.copies.exceptions import SEInvalidCopyReadException
from erp_devops.models.no_payloads.no_payload import NoPayload
from erp_devops.storage.copy_read.exceptions import SECopyReadUnreadableError


class CopyReadRepository(BaseRepository[CopyRead, str, CopyRead, NoPayload, Optional[str]]):
    """Keep the record of every read of a masked copy, served or refused (D442, BR-F25-04).

    Attributes:
        audit_path (Path): The append-only JSON-lines file of every read of a copy.
        logger (Logger): Logger instance.

    Notes:
        - The entity is the read of a copy: ``create`` appends one to the record, and ``list`` gives them back in
          the order they were appended, all of them or only those of one run.
        - ``read``, ``update`` and ``delete`` raise ``SEOperationNotSupportedError``: a read has no key and a
          recorded read is never changed or removed.
        - **The record of reads only appends: an earlier line is never rewritten or removed.**
        - The blocking file work of the async operations runs through ``asyncio.to_thread``, in sync helpers.
        - **No value read is ever logged**, only the run id, the outcome and counts.
    """

    def __init__(self, audit_path: Path, logger: Optional[Logger] = None) -> None:
        """Initialise the repository.

        Args:
            audit_path (Path): The file the reads are recorded in, created on the first append.
            logger (Optional[Logger]): Logger instance.
        """
        self.audit_path = audit_path
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _append(self, read: CopyRead) -> CopyRead:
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

    def _reads(self, run_id: Optional[str]) -> List[CopyRead]:
        """Read the recorded reads, in the order they were appended, blocking.

        Args:
            run_id (Optional[str]): Keep only the reads of this run, or all when ``None``.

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

    async def create(self, payload: CopyRead) -> CopyRead:
        """Append one read to the record of reads.

        Args:
            payload (CopyRead): The read to record.

        Returns:
            CopyRead: The read recorded.

        Raises:
            SECopyReadUnreadableError: When the file cannot be written.
        """
        return await asyncio.to_thread(self._append, payload)

    async def read(self, key: str) -> Optional[CopyRead]:
        """Refuse: a read has no key.

        Args:
            key (str): The run.

        Returns:
            Optional[CopyRead]: Never returned, the call always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("read")

    async def update(self, key: str, change: NoPayload) -> CopyRead:
        """Refuse: a recorded read is never changed.

        Args:
            key (str): The run.
            change (NoPayload): Nothing.

        Returns:
            CopyRead: Never returned, the call always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("update")

    async def delete(self, key: str) -> None:
        """Refuse: a recorded read is never removed.

        Args:
            key (str): The run.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("delete")

    async def list(self, query: Optional[str]) -> List[CopyRead]:
        """Read the recorded reads, in the order they were appended.

        Args:
            query (Optional[str]): Keep only the reads of this run, or all when ``None``.

        Returns:
            List[CopyRead]: The reads, empty when there is no record file.

        Raises:
            SECopyReadUnreadableError: When the file or a line is not readable.
        """
        return await asyncio.to_thread(self._reads, query)
