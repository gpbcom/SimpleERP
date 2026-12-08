from __future__ import annotations

from logging import Logger
from typing import ClassVar, Optional, Tuple

from erp_devops.service.bases.paged import PagedService
from erp_models.paging.list_page.list_page import ListPage
from erp_models.schema.requests.github.read.enums import ReadView


class SamplePagedService(PagedService[str, str, str, str, str]):
    VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.RECENTLY_CHANGED)
    FACETS: ClassVar[Tuple[str, ...]] = ("state",)

    def __init__(self, logger: Optional[Logger] = None) -> None:
        super().__init__(logger)

    async def create(self, payload: str) -> str:
        return payload

    async def get(self, key: str) -> Optional[str]:
        return key

    async def update(self, key: str, change: str) -> str:
        raise self._unsupported("update")

    async def delete(self, key: str) -> None:
        return None

    async def list(self, query: str) -> ListPage:
        return ListPage(items=[], total=0)
