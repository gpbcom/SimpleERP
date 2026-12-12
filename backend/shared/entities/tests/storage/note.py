from __future__ import annotations

from logging import Logger, getLogger
from typing import Dict, List, Optional, Unpack

from erp_entities.storage.base import BaseRepository
from erp_entities.storage.internals.options import RepositoryOptions
from erp_models.base.no_payload import NoPayload


class NoteRepository(BaseRepository[str, int, str, str, NoPayload]):
    """An in-memory repository of notes, whose records are plain strings."""

    def __init__(self, logger: Optional[Logger] = None) -> None:
        self.logger = logger if logger else getLogger(__name__)
        self.notes: Dict[int, str] = {}

    async def create(self, payload: str, **kwargs: Unpack[RepositoryOptions]) -> str:
        self.notes[len(self.notes) + 1] = payload
        return payload

    async def read(self, key: Optional[int] = None, **kwargs: Unpack[RepositoryOptions]) -> Optional[str]:
        return None if key is None else self.notes.get(key)

    async def update(self, key: int, change: str, **kwargs: Unpack[RepositoryOptions]) -> str:
        self.notes[key] = change
        return change

    async def delete(self, key: int, **kwargs: Unpack[RepositoryOptions]) -> None:
        raise self._unsupported("delete")

    async def list(self, query: Optional[NoPayload] = None, **kwargs: Unpack[RepositoryOptions]) -> List[str]:
        return [self.notes[key] for key in sorted(self.notes)]
