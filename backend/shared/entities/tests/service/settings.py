from __future__ import annotations

from logging import Logger, getLogger
from typing import Optional

from erp_entities.service.base import BaseService
from erp_models.base.no_payload import NoPayload
from erp_models.paging.cursor_pages.cursor_page import CursorPage


class SettingsService(BaseService[str, None, NoPayload, str, NoPayload]):
    """A single-resource service: it answers ``get(None)`` and supports nothing to create, delete or list."""

    def __init__(self, logger: Optional[Logger] = None) -> None:
        self.logger = logger if logger else getLogger(__name__)
        self.settings = "dark"

    async def create(self, payload: NoPayload) -> str:
        raise self._unsupported("create")

    async def get(self, key: None) -> Optional[str]:
        return self.settings

    async def update(self, key: None, change: str) -> str:
        self.settings = change
        return change

    async def delete(self, key: None) -> None:
        raise self._unsupported("delete")

    async def list(self, query: NoPayload) -> CursorPage[str]:
        raise self._unsupported("list")
