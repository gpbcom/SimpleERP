from __future__ import annotations

from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.records.spend.budget.notice import BudgetNotice
from erp_models.schema.responses.spend.budget.exceptions import (
    SEBudgetNoticePageInvalidItems,
    SEBudgetNoticePageInvalidPage,
    SEBudgetNoticePageInvalidSize,
    SEBudgetNoticePageInvalidTotal,
    SEInvalidBudgetNoticePageException,
)
from erp_models.schema.responses.spend.budget.notice_page import BudgetNoticePage


class TestBudgetNoticePage:
    def item_fields(self) -> Dict[str, JsonValue]:
        return {
            "request": 12,
            "notice_kind": "warning",
            "threshold_pct": 80,
            "spent_eur": "200.00",
            "amount_eur": "250.00",
            "raised_at": "2026-12-01T10:00:00+00:00",
        }

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"items": [self.item_fields()], "page": 2, "size": 10, "total": 11}

    def test_defaults(self) -> None:
        page = BudgetNoticePage.model_validate({})
        assert page.items == []
        assert page.page == 1
        assert page.size == 50
        assert page.total == 0

    def test_full_valid_construction(self) -> None:
        page = BudgetNoticePage.model_validate(self.valid_fields())
        assert page.items == [BudgetNotice.model_validate(self.item_fields())]
        assert page.page == 2
        assert page.size == 10
        assert page.total == 11

    def test_an_item_model_is_accepted(self) -> None:
        item = BudgetNotice.model_validate(self.item_fields())
        assert BudgetNoticePage.model_validate({"items": [item]}).items == [item]

    @pytest.mark.parametrize(
        ("field", "default"),
        [("items", []), ("page", 1), ("size", 50), ("total", 0)],
    )
    def test_none_becomes_the_default(self, field: str, default: JsonValue) -> None:
        fields = self.valid_fields()
        fields[field] = None
        assert getattr(BudgetNoticePage.model_validate(fields), field) == default

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("items", "x", SEBudgetNoticePageInvalidItems),
            ("items", {}, SEBudgetNoticePageInvalidItems),
            ("items", [3], SEBudgetNoticePageInvalidItems),
            ("page", 0, SEBudgetNoticePageInvalidPage),
            ("page", True, SEBudgetNoticePageInvalidPage),
            ("page", "1", SEBudgetNoticePageInvalidPage),
            ("page", 1.5, SEBudgetNoticePageInvalidPage),
            ("size", 0, SEBudgetNoticePageInvalidSize),
            ("size", True, SEBudgetNoticePageInvalidSize),
            ("size", "10", SEBudgetNoticePageInvalidSize),
            ("total", -1, SEBudgetNoticePageInvalidTotal),
            ("total", True, SEBudgetNoticePageInvalidTotal),
            ("total", "3", SEBudgetNoticePageInvalidTotal),
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = value
        with pytest.raises(error):
            BudgetNoticePage.model_validate(fields)

    @pytest.mark.parametrize(
        "error",
        [
            SEBudgetNoticePageInvalidItems,
            SEBudgetNoticePageInvalidPage,
            SEBudgetNoticePageInvalidSize,
            SEBudgetNoticePageInvalidTotal,
        ],
    )
    def test_every_field_exception_shares_the_model_base(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidBudgetNoticePageException)

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["extra"] = "x"
        with pytest.raises(ValidationError):
            BudgetNoticePage.model_validate(fields)

    def test_it_is_frozen(self) -> None:
        page = BudgetNoticePage.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            page.page = 9

    def test_round_trip(self) -> None:
        page = BudgetNoticePage.model_validate(self.valid_fields())
        assert BudgetNoticePage.model_validate(page.model_dump()) == page
        assert BudgetNoticePage.model_validate(page.model_dump(mode="json")) == page
        assert BudgetNoticePage.model_validate_json(page.model_dump_json()) == page

    def test_the_items_are_answered_with_the_api_keys(self) -> None:
        page = BudgetNoticePage.model_validate(self.valid_fields())
        item = page.model_dump(mode="json", by_alias=True)["items"][0]
        assert item["request_id"] == 12
        assert item["kind"] == "warning"
        assert "request" not in item
        assert "notice_kind" not in item
