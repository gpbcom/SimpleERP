from __future__ import annotations

from logging import Logger, getLogger
from typing import Dict, Optional

from erp_devops.entities.services.base import BaseService
from erp_devops.models.list_pages.list_page import ListPage


class SampleService(BaseService[str, str, str, str, str]):
    """A concrete service for the tests: a dictionary of texts, with ``update`` unsupported."""

    def __init__(self, logger: Optional[Logger] = None) -> None:
        self.items: Dict[str, str] = {}
        self.logger = logger if logger else getLogger(__name__)

    async def create(self, payload: str) -> str:
        self.items[payload] = payload
        return payload

    async def get(self, key: str) -> Optional[str]:
        return self.items.get(key)

    async def update(self, key: str, change: str) -> str:
        raise self._unsupported("update")

    async def delete(self, key: str) -> None:
        self.items.pop(key, None)

    async def list(self, query: str) -> ListPage:
        rows = [{"name": name} for name in self.items if query in name]
        return ListPage(items=rows, total=len(rows))
