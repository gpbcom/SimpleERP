from __future__ import annotations

from typing import ClassVar, Tuple

from erp_devops.service.bases.paged import PagedService
from erp_models.paging.list_page.list_page import ListPage
from erp_models.schema.requests.github.read.enums import ReadView


class SampleUnviewedPagedService(PagedService[str, str, str, str, str]):
    VIEWS: ClassVar[Tuple[ReadView, ...]] = ()

    async def create(self, payload: str) -> str:
        return payload

    async def get(self, key: str) -> str:
        return key

    async def update(self, key: str, change: str) -> str:
        raise self._unsupported("update")

    async def delete(self, key: str) -> None:
        return None

    async def list(self, query: str) -> ListPage:
        return ListPage(items=[], total=0)
