from __future__ import annotations

import json
from datetime import UTC, datetime
from typing import Dict, Type

import pytest
from pydantic import BaseModel, JsonValue, ValidationError

from erp_models.base.opaque_id import OpaqueId
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.copy.exceptions import (
    SEInvalidMaskedCopyException,
    SEMaskedCopyContentNotReady,
    SEMaskedCopyInvalidCompanyId,
    SEMaskedCopyInvalidCountry,
    SEMaskedCopyInvalidEvents,
    SEMaskedCopyInvalidLogs,
    SEMaskedCopyInvalidMetrics,
    SEMaskedCopyInvalidRecords,
    SEMaskedCopyInvalidRefreshedAt,
    SEMaskedCopyInvalidRunId,
    SEMaskedCopyInvalidState,
)
from erp_models.records.copy.masked import MaskedCopy
from erp_models.schema.responses.copy.enums import CopyState


class TestMaskedCopy:
    def minimal_fields(self) -> Dict[str, JsonValue]:
        return {
            "run_id": "run-1",
            "company_id": "co-1",
            "country": "FR",
            "state": "refreshing",
            "refreshed_at": "2026-12-01T10:00:00+00:00",
        }

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {
            "run_id": "run-1",
            "company_id": "co-1",
            "country": "fr",
            "state": "ready",
            "refreshed_at": "2026-12-01T10:00:00+00:00",
            "records": {"customer": [{"name": "Masked"}]},
            "logs": ["line"],
            "events": [{"type": "x"}],
            "metrics": {"count": 2.5},
        }

    def test_a_masked_copy_is_a_pydantic_model(self) -> None:
        assert issubclass(MaskedCopy, BaseModel)

    def test_defaults(self) -> None:
        built = MaskedCopy.model_validate(self.minimal_fields())
        assert built.state is CopyState.REFRESHING
        assert built.refreshed_at == datetime(2026, 12, 1, 10, tzinfo=UTC)
        assert built.records == {}
        assert built.logs == []
        assert built.events == []
        assert built.metrics == {}

    def test_full_valid_construction(self) -> None:
        built = MaskedCopy.model_validate(self.valid_fields())
        assert (built.run_id, built.company_id, built.country) == (
            RecordId(value="run-1"),
            CompanyId(value="co-1"),
            "FR",
        )
        assert built.state is CopyState.READY
        assert built.records == {"customer": [{"name": "Masked"}]}
        assert built.logs == ["line"]
        assert built.events == [{"type": "x"}]
        assert built.metrics == {"count": 2.5}

    def test_the_copy_is_frozen(self) -> None:
        built = MaskedCopy.model_validate(self.minimal_fields())
        with pytest.raises(ValidationError):
            built.state = CopyState.READY

    @pytest.mark.parametrize("name", ["records", "logs", "events", "metrics"])
    def test_none_becomes_the_default(self, name: str) -> None:
        values = self.minimal_fields()
        values[name] = None
        assert not getattr(MaskedCopy.model_validate(values), name)

    @pytest.mark.parametrize("state", ["refreshing", "held-for-person", "failed"])
    def test_a_copy_that_is_not_ready_without_content_is_valid(self, state: str) -> None:
        values = self.minimal_fields()
        values["state"] = state
        assert MaskedCopy.model_validate(values).state is CopyState(state)

    @pytest.mark.parametrize("state", ["refreshing", "held-for-person", "failed"])
    @pytest.mark.parametrize(
        ("name", "value"),
        [
            ("records", {"customer": [{"a": 1}]}),
            ("logs", ["line"]),
            ("events", [{"a": 1}]),
            ("metrics", {"a": 1.0}),
        ],
    )
    def test_content_on_a_copy_that_is_not_ready_is_refused(self, state: str, name: str, value: JsonValue) -> None:
        values = self.minimal_fields()
        values["state"] = state
        values[name] = value
        with pytest.raises(SEMaskedCopyContentNotReady):
            MaskedCopy.model_validate(values)

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("run_id", "", SEMaskedCopyInvalidRunId),
            ("run_id", "   ", SEMaskedCopyInvalidRunId),
            ("run_id", 5, SEMaskedCopyInvalidRunId),
            ("company_id", "", SEMaskedCopyInvalidCompanyId),
            ("company_id", 5, SEMaskedCopyInvalidCompanyId),
            ("country", "FRA", SEMaskedCopyInvalidCountry),
            ("country", 5, SEMaskedCopyInvalidCountry),
            ("state", "done", SEMaskedCopyInvalidState),
            ("state", None, SEMaskedCopyInvalidState),
            ("state", 3, SEMaskedCopyInvalidState),
            ("refreshed_at", "yesterday", SEMaskedCopyInvalidRefreshedAt),
            ("refreshed_at", "2026-12-01T10:00:00", SEMaskedCopyInvalidRefreshedAt),
            ("refreshed_at", None, SEMaskedCopyInvalidRefreshedAt),
            ("refreshed_at", 5, SEMaskedCopyInvalidRefreshedAt),
            ("records", {"customer": {"a": 1}}, SEMaskedCopyInvalidRecords),
            ("records", "x", SEMaskedCopyInvalidRecords),
            ("logs", [5], SEMaskedCopyInvalidLogs),
            ("logs", "line", SEMaskedCopyInvalidLogs),
            ("events", ["text"], SEMaskedCopyInvalidEvents),
            ("events", {"a": 1}, SEMaskedCopyInvalidEvents),
            ("metrics", {"a": True}, SEMaskedCopyInvalidMetrics),
            ("metrics", {"a": "x"}, SEMaskedCopyInvalidMetrics),
            ("metrics", [1.0], SEMaskedCopyInvalidMetrics),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        values = self.valid_fields()
        values[name] = value
        with pytest.raises(error):
            MaskedCopy.model_validate(values)

    @pytest.mark.parametrize(
        "error",
        [
            SEMaskedCopyContentNotReady,
            SEMaskedCopyInvalidRunId,
            SEMaskedCopyInvalidCompanyId,
            SEMaskedCopyInvalidCountry,
            SEMaskedCopyInvalidState,
            SEMaskedCopyInvalidRefreshedAt,
            SEMaskedCopyInvalidRecords,
            SEMaskedCopyInvalidLogs,
            SEMaskedCopyInvalidEvents,
            SEMaskedCopyInvalidMetrics,
        ],
    )
    def test_every_error_shares_the_base_exception(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidMaskedCopyException)

    def test_rejects_unknown_keys(self) -> None:
        values = self.valid_fields()
        values["extra"] = "x"
        with pytest.raises(ValidationError):
            MaskedCopy.model_validate(values)

    def test_round_trip(self) -> None:
        built = MaskedCopy.model_validate(self.valid_fields())
        assert MaskedCopy.model_validate(built.model_dump()) == built
        assert MaskedCopy.model_validate(built.model_dump(mode="json")) == built
        assert MaskedCopy.model_validate_json(built.model_dump_json()) == built

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("run_id", RecordId),
            ("company_id", CompanyId),
        ],
    )
    def test_an_id_is_built_from_a_text_a_record_or_an_instance(self, field: str, kind: Type[OpaqueId]) -> None:
        text = self.sample_ids()[field]
        expected = kind(value=text)
        for given in (text, {"value": text}, expected):
            built = MaskedCopy.model_validate({**self.valid_fields(), field: given})
            assert getattr(built, field) == expected
            assert type(getattr(built, field)) is kind

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("run_id", RecordId),
            ("company_id", CompanyId),
        ],
    )
    def test_an_id_is_written_as_its_text(self, field: str, kind: Type[OpaqueId]) -> None:
        text = self.sample_ids()[field]
        built = MaskedCopy.model_validate({**self.valid_fields(), field: text})
        assert built.model_dump()[field] == text
        assert built.model_dump(mode="json")[field] == text
        assert json.loads(built.model_dump_json())[field] == text
        assert MaskedCopy.model_validate_json(built.model_dump_json()) == built

    @pytest.mark.parametrize(
        ("field", "kind", "error"),
        [
            ("run_id", RecordId, SEMaskedCopyInvalidRunId),
            ("company_id", CompanyId, SEMaskedCopyInvalidCompanyId),
        ],
    )
    def test_an_id_of_another_kind_is_refused_with_the_field_exception(
        self, field: str, kind: Type[OpaqueId], error: Type[Exception]
    ) -> None:
        other = RecordId if kind is CompanyId else CompanyId
        with pytest.raises(error):
            MaskedCopy.model_validate({**self.valid_fields(), field: other(value=self.sample_ids()[field])})

    def sample_ids(self) -> Dict[str, str]:
        return {"run_id": "run-7", "company_id": "C-7"}
