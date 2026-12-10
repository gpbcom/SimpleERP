from __future__ import annotations

import logging
from pathlib import Path

import pytest

from erp_models.catalogs.refusal.catalog import RefusalCatalog
from erp_models.context.record_ref import RecordRef
from erp_models.context.user import UserContext
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.ids.user_id import UserId


@pytest.fixture
def catalog() -> RefusalCatalog:
    path = Path(__file__).resolve().parents[3] / "conf" / "catalogs" / "refusal-codes.yaml"
    return RefusalCatalog.load(path)


@pytest.fixture
def user() -> UserContext:
    return UserContext(user_id=UserId(value="user-7"), company_id=CompanyId(value="C-1"))


@pytest.fixture
def record() -> RecordRef:
    return RecordRef(record_type="invoice", company_id=CompanyId(value="C-1"), record_id=RecordId(value="rec-42"))


@pytest.fixture
def other_company_record() -> RecordRef:
    return RecordRef(record_type="invoice", company_id=CompanyId(value="C-2"), record_id=RecordId(value="rec-99"))


@pytest.fixture
def logger() -> logging.Logger:
    return logging.getLogger("tests.rights")
