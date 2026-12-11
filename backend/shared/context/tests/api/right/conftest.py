from __future__ import annotations

from typing import Iterator

import pytest

from erp_context.service.company_context.company_context import CompanyContextService
from erp_context.storage.request_context.request_context import RequestContextStore
from erp_models.catalogs.refusal.catalog import RefusalCatalog
from erp_models.context.request import RequestContext
from erp_models.ids.request_id import RequestId
from tests.api.right.helpers import REQUEST_ID, a_user, load_catalog


@pytest.fixture
def catalog() -> RefusalCatalog:
    return load_catalog()


@pytest.fixture
def context_service() -> CompanyContextService:
    return CompanyContextService(RequestContextStore())


@pytest.fixture
def bound_context(context_service: CompanyContextService) -> Iterator[CompanyContextService]:
    token = context_service.bind(RequestContext(user=a_user(), request_id=RequestId(value=REQUEST_ID)))
    yield context_service
    context_service.release(token)
