from __future__ import annotations

from logging import Logger
from typing import List, Optional

from erp_devops.storage.bases.database import Database
from erp_devops.storage.copy.copy import CopyRepository
from erp_models.ids.record_id import RecordId
from erp_models.records.copy.enums import CopyTool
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

    async def read(self, key: RecordId) -> Optional[MaskedCopy]:
        """Note a ``read`` call, then read the copy of a run.

        Args:
            key (RecordId): The run whose copy is read.

        Returns:
            Optional[MaskedCopy]: The copy of the run, or ``None`` when it has none.
        """
        self.calls.append("read")
        return await super().read(key)

    async def read_part(self, run_id: RecordId, tool: CopyTool, page: Optional[str]) -> Optional[MaskedCopy]:
        """Note a ``read_part`` call, then read one part of the copy of a run.

        Args:
            run_id (RecordId): The run whose copy is read.
            tool (CopyTool): The tool that selects the part.
            page (Optional[str]): The page of the part, if any.

        Returns:
            Optional[MaskedCopy]: The part of the copy, or ``None`` when the run has none.
        """
        self.calls.append("read_part")
        return await super().read_part(run_id, tool, page)
