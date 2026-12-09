from __future__ import annotations

import json
from datetime import UTC, datetime
from decimal import Decimal
from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.records.spend.budget.enums import BudgetNoticeKind
from erp_models.records.spend.budget.exceptions import (
    SEBudgetNoticeInvalidAmountEur,
    SEBudgetNoticeInvalidNoticeKind,
    SEBudgetNoticeInvalidRaisedAt,
    SEBudgetNoticeInvalidRecipients,
    SEBudgetNoticeInvalidRequest,
    SEBudgetNoticeInvalidSpentEur,
    SEBudgetNoticeInvalidThresholdPct,
    SEInvalidBudgetNoticeException,
)
from erp_models.records.spend.budget.notice import BudgetNotice


class TestBudgetNotice:
    def valid_fields(self) -> Dict[str, JsonValue]:
        return {
            "request": 12,
            "notice_kind": "warning",
            "threshold_pct": 80,
            "spent_eur": "200.00",
            "amount_eur": "250.00",
            "raised_at": "2026-11-20T08:00:00+00:00",
            "recipients": "maintainers",
        }

    def test_defaults(self) -> None:
        fields = self.valid_fields()
        del fields["recipients"]
        assert BudgetNotice.model_validate(fields).recipients == "maintainers"

    def test_full_valid_construction(self) -> None:
        notice = BudgetNotice.model_validate(self.valid_fields())
        assert notice.request == 12
        assert notice.notice_kind is BudgetNoticeKind.WARNING
        assert notice.threshold_pct == 80
        assert notice.spent_eur == Decimal("200.00")
        assert notice.amount_eur == Decimal("250.00")
        assert notice.raised_at == datetime(2026, 11, 20, 8, 0, tzinfo=UTC)
        assert notice.recipients == "maintainers"

    def test_none_becomes_the_default(self) -> None:
        fields = self.valid_fields()
        fields["recipients"] = None
        assert BudgetNotice.model_validate(fields).recipients == "maintainers"

    @pytest.mark.parametrize(
        ("field", "error"),
        [
            ("request", SEBudgetNoticeInvalidRequest),
            ("notice_kind", SEBudgetNoticeInvalidNoticeKind),
            ("threshold_pct", SEBudgetNoticeInvalidThresholdPct),
            ("spent_eur", SEBudgetNoticeInvalidSpentEur),
            ("amount_eur", SEBudgetNoticeInvalidAmountEur),
            ("raised_at", SEBudgetNoticeInvalidRaisedAt),
        ],
    )
    def test_none_is_refused_for_a_required_field(self, field: str, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = None
        with pytest.raises(error):
            BudgetNotice.model_validate(fields)

    @pytest.mark.parametrize(
        "field", ["request", "notice_kind", "threshold_pct", "spent_eur", "amount_eur", "raised_at"]
    )
    def test_a_missing_required_field_is_refused(self, field: str) -> None:
        fields = self.valid_fields()
        del fields[field]
        with pytest.raises(ValidationError):
            BudgetNotice.model_validate(fields)

    @pytest.mark.parametrize(("kind", "threshold"), [(BudgetNoticeKind.WARNING, 80), (BudgetNoticeKind.REACHED, 100)])
    def test_every_notice_kind_is_accepted(self, kind: BudgetNoticeKind, threshold: int) -> None:
        fields = self.valid_fields()
        fields["notice_kind"] = kind.value
        fields["threshold_pct"] = threshold
        assert BudgetNotice.model_validate(fields).notice_kind is kind

    @pytest.mark.parametrize("threshold", [1, 50, 100])
    def test_a_threshold_in_zero_exclusive_to_one_hundred_is_accepted(self, threshold: int) -> None:
        fields = self.valid_fields()
        fields["threshold_pct"] = threshold
        assert BudgetNotice.model_validate(fields).threshold_pct == threshold

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("request", 0, SEBudgetNoticeInvalidRequest),
            ("request", True, SEBudgetNoticeInvalidRequest),
            ("request", "12", SEBudgetNoticeInvalidRequest),
            ("notice_kind", "stopped", SEBudgetNoticeInvalidNoticeKind),
            ("notice_kind", "", SEBudgetNoticeInvalidNoticeKind),
            ("notice_kind", 3, SEBudgetNoticeInvalidNoticeKind),
            ("threshold_pct", 0, SEBudgetNoticeInvalidThresholdPct),
            ("threshold_pct", -1, SEBudgetNoticeInvalidThresholdPct),
            ("threshold_pct", 101, SEBudgetNoticeInvalidThresholdPct),
            ("threshold_pct", True, SEBudgetNoticeInvalidThresholdPct),
            ("threshold_pct", "80", SEBudgetNoticeInvalidThresholdPct),
            ("threshold_pct", 80.5, SEBudgetNoticeInvalidThresholdPct),
            ("spent_eur", "-0.01", SEBudgetNoticeInvalidSpentEur),
            ("spent_eur", "NaN", SEBudgetNoticeInvalidSpentEur),
            ("spent_eur", "abc", SEBudgetNoticeInvalidSpentEur),
            ("spent_eur", True, SEBudgetNoticeInvalidSpentEur),
            ("amount_eur", 0, SEBudgetNoticeInvalidAmountEur),
            ("amount_eur", "-1", SEBudgetNoticeInvalidAmountEur),
            ("amount_eur", "abc", SEBudgetNoticeInvalidAmountEur),
            ("amount_eur", True, SEBudgetNoticeInvalidAmountEur),
            ("raised_at", "yesterday", SEBudgetNoticeInvalidRaisedAt),
            ("raised_at", "2026-11-20T08:00:00", SEBudgetNoticeInvalidRaisedAt),
            ("raised_at", 5, SEBudgetNoticeInvalidRaisedAt),
            ("recipients", "customers", SEBudgetNoticeInvalidRecipients),
            ("recipients", "", SEBudgetNoticeInvalidRecipients),
            ("recipients", ["maintainers"], SEBudgetNoticeInvalidRecipients),
            ("recipients", 3, SEBudgetNoticeInvalidRecipients),
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = value
        with pytest.raises(error):
            BudgetNotice.model_validate(fields)

    @pytest.mark.parametrize(
        ("field", "error"),
        [("amount_eur", SEBudgetNoticeInvalidAmountEur), ("spent_eur", SEBudgetNoticeInvalidSpentEur)],
    )
    @pytest.mark.parametrize("value", [True, False])
    def test_a_bool_is_rejected_for_an_amount(self, field: str, error: Type[Exception], value: bool) -> None:
        fields = self.valid_fields()
        fields[field] = value
        with pytest.raises(error):
            BudgetNotice.model_validate(fields)

    @pytest.mark.parametrize(
        "error",
        [
            SEBudgetNoticeInvalidRequest,
            SEBudgetNoticeInvalidNoticeKind,
            SEBudgetNoticeInvalidThresholdPct,
            SEBudgetNoticeInvalidSpentEur,
            SEBudgetNoticeInvalidAmountEur,
            SEBudgetNoticeInvalidRaisedAt,
            SEBudgetNoticeInvalidRecipients,
        ],
    )
    def test_every_field_exception_shares_the_model_base(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidBudgetNoticeException)

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["extra"] = "x"
        with pytest.raises(ValidationError):
            BudgetNotice.model_validate(fields)

    def test_it_is_frozen(self) -> None:
        notice = BudgetNotice.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            notice.threshold_pct = 90

    def test_round_trip(self) -> None:
        notice = BudgetNotice.model_validate(self.valid_fields())
        assert BudgetNotice.model_validate(notice.model_dump()) == notice
        assert BudgetNotice.model_validate(notice.model_dump(mode="json")) == notice
        assert BudgetNotice.model_validate_json(notice.model_dump_json()) == notice

    def test_a_stored_line_keeps_the_keys_request_and_notice_kind(self) -> None:
        stored = json.loads(BudgetNotice.model_validate(self.valid_fields()).model_dump_json())
        assert stored["request"] == 12
        assert stored["notice_kind"] == "warning"
        assert "request_id" not in stored
        assert "kind" not in stored

    def test_the_api_answers_the_keys_request_id_and_kind(self) -> None:
        answered = BudgetNotice.model_validate(self.valid_fields()).model_dump(mode="json", by_alias=True)
        assert answered["request_id"] == 12
        assert answered["kind"] == "warning"
        assert "request" not in answered
        assert "notice_kind" not in answered
