from __future__ import annotations

import pytest

from erp_models.context.record_refs.record_ref import RecordRef
from erp_models.context.user_contexts.user_context import UserContext
from erp_models.ids.company_ids.company_id import CompanyId


@pytest.fixture
def user() -> UserContext:
    return UserContext(user_id="user-7", company_id=CompanyId(value="C-1"))


@pytest.fixture
def record() -> RecordRef:
    return RecordRef(record_type="invoice", company_id=CompanyId(value="C-1"), record_id="rec-42")
