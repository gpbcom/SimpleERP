from __future__ import annotations

from datetime import UTC, datetime
from typing import Dict

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.schema.responses.copy_summary.copy_summary import CopySummary
from erp_models.schema.responses.copy_summary.enums import CopyState
from erp_models.schema.responses.copy_summary.exceptions import (
    SECopySummaryInvalidCompanyId,
    SECopySummaryInvalidRefreshedAt,
    SECopySummaryInvalidRunId,
    SECopySummaryInvalidState,
    SEInvalidCopySummaryException,
)


class TestCopySummary:
    REFRESHED_AT = datetime(2027, 3, 1, 10, 0, tzinfo=UTC)

    def valid(self) -> Dict[str, JsonValue]:
        return {
            "run_id": "run-1",
            "company_id": "C-laptop-seeded",
            "state": "ready",
            "refreshed_at": self.REFRESHED_AT.isoformat(),
        }

    def test_defaults(self) -> None:
        with pytest.raises(ValidationError):
            CopySummary.model_validate({})

    @pytest.mark.parametrize("state", [CopyState.READY, "ready"])
    def test_full_valid_construction(self, state: JsonValue) -> None:
        summary = CopySummary.model_validate({**self.valid(), "state": state})
        assert (summary.run_id, summary.company_id, summary.state) == ("run-1", "C-laptop-seeded", CopyState.READY)
        assert summary.refreshed_at == self.REFRESHED_AT

    def test_none_becomes_the_default(self) -> None:
        with pytest.raises(SECopySummaryInvalidState):
            CopySummary.model_validate({**self.valid(), "state": None})

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("run_id", "", SECopySummaryInvalidRunId),
            ("run_id", "  ", SECopySummaryInvalidRunId),
            ("run_id", 1, SECopySummaryInvalidRunId),
            ("company_id", "", SECopySummaryInvalidCompanyId),
            ("company_id", True, SECopySummaryInvalidCompanyId),
            ("state", "done", SECopySummaryInvalidState),
            ("state", "READY", SECopySummaryInvalidState),
            ("state", 1, SECopySummaryInvalidState),
            ("refreshed_at", "2027-03-01T10:00:00", SECopySummaryInvalidRefreshedAt),
            ("refreshed_at", "yesterday", SECopySummaryInvalidRefreshedAt),
            ("refreshed_at", 1, SECopySummaryInvalidRefreshedAt),
            ("refreshed_at", True, SECopySummaryInvalidRefreshedAt),
            ("refreshed_at", None, SECopySummaryInvalidRefreshedAt),
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: type) -> None:
        with pytest.raises(error):
            CopySummary.model_validate({**self.valid(), field: value})

    def test_a_naive_datetime_is_refused(self) -> None:
        with pytest.raises(SECopySummaryInvalidRefreshedAt):
            CopySummary.model_validate({**self.valid(), "refreshed_at": datetime(2027, 3, 1, 10, 0)})

    def test_the_field_errors_belong_to_the_model_exception_family(self) -> None:
        assert issubclass(SECopySummaryInvalidRunId, SEInvalidCopySummaryException)
        assert issubclass(SECopySummaryInvalidState, SEInvalidCopySummaryException)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            CopySummary.model_validate({**self.valid(), "extra": 1})

    def test_round_trip(self) -> None:
        summary = CopySummary.model_validate(self.valid())
        assert CopySummary.model_validate(summary.model_dump(mode="json")) == summary
        assert CopySummary.model_validate_json(summary.model_dump_json()) == summary
