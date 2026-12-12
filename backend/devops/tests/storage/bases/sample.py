from __future__ import annotations

from logging import Logger, getLogger
from typing import Dict, List, Optional, Unpack

from erp_devops.storage.bases.base import BaseRepository
from erp_devops.storage.bases.internals.options import RepositoryOptions


class SampleRepository(BaseRepository[str, str, str, str, str]):
    """A concrete repository for the tests: a dictionary of texts, with ``update`` unsupported."""

    def __init__(self, logger: Optional[Logger] = None) -> None:
        self.records: Dict[str, str] = {}
        self.logger = logger if logger else getLogger(__name__)

    async def create(self, payload: str, **kwargs: Unpack[RepositoryOptions]) -> str:
        self.records[payload] = payload
        return payload

    async def read(self, key: Optional[str] = None, **kwargs: Unpack[RepositoryOptions]) -> Optional[str]:
        if key is None:
            return None
        return self.records.get(key)

    async def update(self, key: str, change: str, **kwargs: Unpack[RepositoryOptions]) -> str:
        raise self._unsupported("update")

    async def delete(self, key: str, **kwargs: Unpack[RepositoryOptions]) -> None:
        self.records.pop(key, None)

    async def list(self, query: Optional[str] = None, **kwargs: Unpack[RepositoryOptions]) -> List[str]:
        if query is None:
            return []
        return [name for name in self.records if query in name]
