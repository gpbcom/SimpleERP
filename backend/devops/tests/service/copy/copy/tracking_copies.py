from __future__ import annotations

from logging import Logger
from typing import List, Optional, Unpack

from erp_devops.storage.bases.database import Database
from erp_devops.storage.copy.copy import CopyRepository
from erp_devops.storage.copy.internals.copy.read import CopyReadOptions
from erp_devops.storage.copy.internals.enums import CopyRecord
from erp_models.ids.record_id import RecordId
from erp_models.records.copy.masked import MaskedCopy


class TrackingCopies(CopyRepository):
    """A real copy repository that notes which of its two readings of a copy a caller used."""

    def __init__(self, database: Database, logger: Optional[Logger] = None) -> None:
        """Open the repository and start with no call noted.

        Args:
            database (Database): The open database.
            logger (Optional[Logger]): The logger of the repository, if any.
        """
        super().__init__(database, logger)
        self.calls: List[str] = []

    async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[CopyReadOptions]) -> Optional[MaskedCopy]:
        """Note which reading is asked, then delegate to the real repository.

        Args:
            key (Optional[RecordId]): The run whose copy is read, for the whole copy.
            **kwargs (Unpack[CopyReadOptions]): The options that select another reading.

        Returns:
            Optional[MaskedCopy]: The copy read, or ``None`` when there is none.
        """
        if kwargs.get("record") is None:
            self.calls.append("read")
        elif kwargs.get("record") == CopyRecord.PART:
            self.calls.append("read_part")
        return await super().read(key, **kwargs)
