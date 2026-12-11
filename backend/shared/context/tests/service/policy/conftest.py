from __future__ import annotations

import pytest

from erp_models.context.record_ref import RecordRef
from erp_models.context.user import UserContext
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.ids.user_id import UserId


@pytest.fixture
def user() -> UserContext:
    return UserContext(user_id=UserId(value="user-7"), company_id=CompanyId(value="C-1"))


@pytest.fixture
def record() -> RecordRef:
    return RecordRef(record_type="invoice", company_id=CompanyId(value="C-1"), record_id=RecordId(value="rec-42"))
