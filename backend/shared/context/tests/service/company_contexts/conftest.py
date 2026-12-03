from __future__ import annotations

import pytest

from erp_context.service.company_contexts.company_context import CompanyContextService
from erp_context.storage.request_contexts.request_context import RequestContextStore


@pytest.fixture
def store() -> RequestContextStore:
    return RequestContextStore()


@pytest.fixture
def service(store: RequestContextStore) -> CompanyContextService:
    return CompanyContextService(store)
