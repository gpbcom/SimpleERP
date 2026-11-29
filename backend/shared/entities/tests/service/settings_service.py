from __future__ import annotations

from logging import Logger
from typing import Optional

from erp_entities.service.base_service import BaseService
from erp_models.base.no_payload import NoPayload
from erp_models.paging.cursor_page import CursorPage


class SettingsService(BaseService[str, None, NoPayload, str, NoPayload]):
    """A single-resource service: it answers ``get(None)`` and supports nothing to create, delete or list."""

    def __init__(self, logger: Optional[Logger] = None) -> None:
        super().__init__(logger)
        self.settings = "dark"

    async def create(self, payload: NoPayload) -> str:
        self._not_supported("create")

    async def get(self, key: None) -> Optional[str]:
        return self.settings

    async def update(self, key: None, change: str) -> str:
        self.settings = change
        return change

    async def delete(self, key: None) -> None:
        self._not_supported("delete")

    async def list(self, query: NoPayload) -> CursorPage[str]:
        self._not_supported("list")
