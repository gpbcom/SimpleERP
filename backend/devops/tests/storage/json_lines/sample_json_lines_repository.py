from __future__ import annotations

from typing import List, Optional

from erp_devops.models.base.no_payload import NoPayload
from erp_devops.storage.json_lines.json_lines_repository import JsonLinesRepository


class SampleJsonLinesRepository(JsonLinesRepository[str, str, str, NoPayload, str]):
    """A concrete repository for the tests: each record is its own line, with ``update`` and ``delete`` unsupported."""

    def append_line(self, line: str) -> None:
        self._append(line)

    def read_all_lines(self) -> List[str]:
        return self._read_lines()

    async def create(self, payload: str) -> str:
        self.append_line(payload)
        return payload

    async def read(self, key: str) -> Optional[str]:
        return key if key in self.read_all_lines() else None

    async def update(self, key: str, change: NoPayload) -> str:
        raise self._unsupported("update")

    async def delete(self, key: str) -> None:
        raise self._unsupported("delete")

    async def list(self, query: str) -> List[str]:
        return [line for line in self.read_all_lines() if query in line]
