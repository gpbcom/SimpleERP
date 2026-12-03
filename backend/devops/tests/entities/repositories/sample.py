from __future__ import annotations

from logging import Logger, getLogger
from typing import Dict, List, Optional

from erp_devops.entities.repositories.base import BaseRepository


class SampleRepository(BaseRepository[str, str, str, str, str]):
    """A concrete repository for the tests: a dictionary of texts, with ``update`` unsupported."""

    def __init__(self, logger: Optional[Logger] = None) -> None:
        self.records: Dict[str, str] = {}
        self.logger = logger if logger else getLogger(__name__)

    async def create(self, payload: str) -> str:
        self.records[payload] = payload
        return payload

    async def read(self, key: str) -> Optional[str]:
        return self.records.get(key)

    async def update(self, key: str, change: str) -> str:
        raise self._unsupported("update")

    async def delete(self, key: str) -> None:
        self.records.pop(key, None)

    async def list(self, query: str) -> List[str]:
        return [name for name in self.records if query in name]
