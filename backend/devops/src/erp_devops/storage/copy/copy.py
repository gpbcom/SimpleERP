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
from erp_devops.models.copies.exceptions import SEInvalidMaskedCopyException
from erp_devops.models.masked_copies.masked_copy import MaskedCopy
from erp_devops.models.no_payloads.no_payload import NoPayload
from erp_devops.storage.copy.exceptions import SECopyStorageUnreadableError


class CopyRepository(BaseRepository[MaskedCopy, str, MaskedCopy, NoPayload, NoPayload]):
    """Keep the masked copy of each run (D442, BR-F25-04).

    Attributes:
        copies_dir (Path): The folder holding ``<run_id>.json`` for each run, the masked copies.
        logger (Logger): Logger instance.

    Notes:
        - The entity is the masked copy: ``create`` saves the copy of a run, ``read`` gives it back by run id.
        - ``update``, ``delete`` and ``list`` raise ``SEOperationNotSupportedError``: a second save for the same run
          replaces the first through ``create``, and the copies are never listed.
        - The live data of a company is ``CompanySourceRepository``'s, and the record of reads is
          ``CopyReadRepository``'s.
        - A save puts a temporary file beside the copy, then renames it over the copy.
        - The blocking file work of the async operations runs through ``asyncio.to_thread``, in sync helpers.
        - **No value of a copy is ever logged**, only the run ids.
    """

    def __init__(self, copies_dir: Path, logger: Optional[Logger] = None) -> None:
        """Initialise the repository.

        Args:
            copies_dir (Path): The folder the copies are stored in, created on the first save.
            logger (Optional[Logger]): Logger instance.
        """
        self.copies_dir = copies_dir
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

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

    def _load(self, run_id: str) -> Optional[MaskedCopy]:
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
        return await asyncio.to_thread(self._load, key)

    async def update(self, key: str, change: NoPayload) -> MaskedCopy:
        """Refuse: a copy is replaced by ``create``.

        Args:
            key (str): The run.
            change (NoPayload): Nothing.

        Returns:
            MaskedCopy: Never returned, the call always raises.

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

        Returns:
            List[MaskedCopy]: Never returned, the call always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("list")
