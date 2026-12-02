from __future__ import annotations

# Standard library imports
import asyncio
import json
from logging import Logger, getLogger
from pathlib import Path
from typing import Dict, List, Optional

# Third-party imports
from pydantic import JsonValue, ValidationError

# First-party imports
from erp_devops.entities.base_repository import BaseRepository
from erp_devops.models.base.no_payload import NoPayload
from erp_devops.models.copies.company_profile import CompanyProfile
from erp_devops.models.copies.company_snapshot import CompanySnapshot
from erp_devops.models.copies.copy_read import CopyRead
from erp_devops.models.copies.exceptions import (
    SEInvalidCompanyProfileException,
    SEInvalidCompanySnapshotException,
    SEInvalidCopyReadException,
    SEInvalidMaskedCopyException,
)
from erp_devops.models.copies.masked_copy import MaskedCopy
from erp_devops.storage.copy.exceptions import SECompanySourceNotFoundError, SECopyStorageUnreadableError


class CopyRepository(BaseRepository[MaskedCopy, str, MaskedCopy, NoPayload, NoPayload]):
    """Keep the masked copy of each run, read the live data of a company and record every read (D442, BR-F25-04).

    Attributes:
        source_dir (Path): The folder holding ``<company_id>.json`` for each company, the live data.
        copies_dir (Path): The folder holding ``<run_id>.json`` for each run, the masked copies.
        audit_path (Path): The append-only JSON-lines file of every read of a copy.
        logger (Logger): Logger instance.

    Notes:
        - The entity is the masked copy: ``create`` saves the copy of a run, ``read`` gives it back by run id.
        - ``update``, ``delete`` and ``list`` raise ``SEOperationNotSupportedError``: a second save for the same run
          replaces the first through ``create``, and the copies are never listed.
        - The named commands are ``profile`` and ``snapshot``, which read the live data of a company, ``append_read``
          and ``reads``, which keep and give back the record of every read, and ``saved_copy``, the blocking read of
          a copy for a caller that is not async.
        - **The live data is read-only: this class never writes in ``source_dir``.**
        - **The record of reads only appends: an earlier line is never rewritten or removed.**
        - A save puts a temporary file beside the copy, then renames it over the copy.
        - The blocking file work of the async operations runs through ``asyncio.to_thread``, in sync helpers.
        - **No value of a company, a copy or a read is ever logged**, only the company and run ids and counts.
    """

    def __init__(self, source_dir: Path, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None:
        """Initialise the repository.

        Args:
            source_dir (Path): The folder holding one live-data file per company.
            copies_dir (Path): The folder the copies are stored in, created on the first save.
            audit_path (Path): The file the reads are recorded in, created on the first append.
            logger (Optional[Logger]): Logger instance.
        """
        self.source_dir = source_dir
        self.copies_dir = copies_dir
        self.audit_path = audit_path
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _source_of(self, company_id: str) -> Dict[str, JsonValue]:
        """Read the JSON object of a company's live file.

        Args:
            company_id (str): The company.

        Returns:
            Dict[str, JsonValue]: The file's content.

        Raises:
            SECompanySourceNotFoundError: When the company has no file.
            SECopyStorageUnreadableError: When the file is not a JSON object.
        """
        path = self.source_dir / f"{company_id}.json"
        if Path(company_id).name != company_id or not path.is_file():
            self.logger.error("No source file for company %s.", company_id)
            raise SECompanySourceNotFoundError(f"No source file for company {company_id!r}.")
        try:
            content = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as error:
            self.logger.error("Cannot read the source of company %s: %s.", company_id, type(error).__name__)
            raise SECopyStorageUnreadableError(f"Cannot read the source of company {company_id!r}.") from error
        if not isinstance(content, dict):
            self.logger.error("The source of company %s is not a JSON object.", company_id)
            raise SECopyStorageUnreadableError(f"The source of company {company_id!r} is not a JSON object.")
        self.logger.debug("Read the source file of company %s.", company_id)
        return content

    def _path(self, run_id: str) -> Path:
        """Return the file of a run.

        Args:
            run_id (str): The run.

        Returns:
            Path: The file path.

        Raises:
            SECopyStorageUnreadableError: When the run id is not a plain file name.
        """
        if not run_id or Path(run_id).name != run_id:
            self.logger.error("Refused the run id %r as a file name.", run_id)
            raise SECopyStorageUnreadableError(f"Invalid run id: {run_id!r}. Must be a plain file name.")
        return self.copies_dir / f"{run_id}.json"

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
            raise SECopyStorageUnreadableError(f"Cannot write the copy of run {copy.run_id!r}.") from error
        self.logger.info("Saved the copy of run %s.", copy.run_id)
        return copy

    ############################
    # Publicly Exposed Methods #
    ############################

    def profile(self, company_id: str) -> CompanyProfile:
        """Read the identity of a company: its country and sectors.

        Args:
            company_id (str): The company.

        Returns:
            CompanyProfile: The company's profile.

        Raises:
            SECompanySourceNotFoundError: When the company has no file.
            SECopyStorageUnreadableError: When the identity is not valid.
        """
        content = self._source_of(company_id)
        try:
            profile = CompanyProfile.model_validate(
                {
                    "company_id": content.get("company_id"),
                    "country": content.get("country"),
                    "sectors": content.get("sectors"),
                }
            )
        except (ValidationError, SEInvalidCompanyProfileException) as error:
            self.logger.error("The profile of company %s is invalid.", company_id)
            raise SECopyStorageUnreadableError(f"The profile of company {company_id!r} is invalid.") from error
        self.logger.info("Read the profile of company %s.", company_id)
        return profile

    def snapshot(self, company_id: str) -> CompanySnapshot:
        """Read all the data of a company, before masking.

        Args:
            company_id (str): The company.

        Returns:
            CompanySnapshot: The company's data.

        Raises:
            SECompanySourceNotFoundError: When the company has no file.
            SECopyStorageUnreadableError: When the data is not valid.
        """
        content = self._source_of(company_id)
        try:
            snapshot = CompanySnapshot.model_validate(content)
        except (ValidationError, SEInvalidCompanySnapshotException) as error:
            self.logger.error("The snapshot of company %s is invalid.", company_id)
            raise SECopyStorageUnreadableError(f"The snapshot of company {company_id!r} is invalid.") from error
        self.logger.info("Read the snapshot of company %s: %d logs.", company_id, len(snapshot.logs))
        return snapshot

    def saved_copy(self, run_id: str) -> Optional[MaskedCopy]:
        """Read the copy of a run, blocking.

        Args:
            run_id (str): The run.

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
            raise SECopyStorageUnreadableError(f"Cannot read the copy of run {run_id!r}.") from error
        self.logger.debug("Read the copy of run %s.", run_id)
        return copy

    def append_read(self, read: CopyRead) -> None:
        """Append one read to the record of reads.

        Args:
            read (CopyRead): The read to record.

        Raises:
            SECopyStorageUnreadableError: When the file cannot be written.
        """
        try:
            self.audit_path.parent.mkdir(parents=True, exist_ok=True)
            with self.audit_path.open("a", encoding="utf-8", newline="\n") as handle:
                handle.write(read.model_dump_json() + "\n")
        except OSError as error:
            self.logger.error("Cannot append to the audit %s: %s.", self.audit_path, type(error).__name__)
            raise SECopyStorageUnreadableError(f"Cannot append to {str(self.audit_path)!r}.") from error
        self.logger.info("Audited a %s read of run %s.", read.outcome, read.run_id)

    def reads(self, run_id: Optional[str] = None) -> List[CopyRead]:
        """Read the recorded reads, in the order they were appended.

        Args:
            run_id (Optional[str]): Keep only the reads of this run, or all when ``None``.

        Returns:
            List[CopyRead]: The reads, empty when there is no record file.

        Raises:
            SECopyStorageUnreadableError: When the file or a line is not readable.
        """
        if not self.audit_path.exists():
            self.logger.debug("No audit file at %s.", self.audit_path)
            return []
        try:
            lines = [line for line in self.audit_path.read_text(encoding="utf-8").splitlines() if line.strip()]
            reads = [CopyRead.model_validate_json(line) for line in lines]
        except (OSError, ValueError, ValidationError, SEInvalidCopyReadException) as error:
            self.logger.error("Cannot read the audit %s: %s.", self.audit_path, type(error).__name__)
            raise SECopyStorageUnreadableError(f"Cannot read {str(self.audit_path)!r}.") from error
        kept = [read for read in reads if run_id is None or read.run_id == run_id]
        self.logger.debug("Read %d audited reads, kept %d.", len(reads), len(kept))
        return kept

    async def create(self, payload: MaskedCopy) -> MaskedCopy:
        """Save the copy of a run, replacing any earlier one.

        Args:
            payload (MaskedCopy): The copy to store.

        Returns:
            MaskedCopy: The copy stored.

        Raises:
            SECopyStorageUnreadableError: When the file cannot be written.
        """
        return await asyncio.to_thread(self._save, payload)

    async def read(self, key: str) -> Optional[MaskedCopy]:
        """Read the copy of a run.

        Args:
            key (str): The run.

        Returns:
            Optional[MaskedCopy]: The copy, or ``None`` when the run never saved one.

        Raises:
            SECopyStorageUnreadableError: When the file is not a valid copy.
        """
        return await asyncio.to_thread(self.saved_copy, key)

    async def update(self, key: str, change: NoPayload) -> MaskedCopy:
        """Refuse: a copy is replaced by ``create``.

        Args:
            key (str): The run.
            change (NoPayload): Nothing.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("update")

    async def delete(self, key: str) -> None:
        """Refuse: a copy is kept.

        Args:
            key (str): The run.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("delete")

    async def list(self, query: NoPayload) -> List[MaskedCopy]:
        """Refuse: the copies are not listed.

        Args:
            query (NoPayload): Nothing.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("list")
