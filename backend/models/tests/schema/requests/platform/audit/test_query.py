from __future__ import annotations

import json
from datetime import UTC, datetime
from typing import Dict, Type

import pytest
from pydantic import BaseModel, JsonValue, ValidationError

from erp_models.base.opaque_id import OpaqueId
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.platform.audit.enums import AuditKind
from erp_models.schema.requests.platform.audit.exceptions import (
    SEAuditQueryInvalidKind,
    SEAuditQueryInvalidLimit,
    SEAuditQueryInvalidOffset,
    SEAuditQueryInvalidRequest,
    SEAuditQueryInvalidRunId,
    SEAuditQueryInvalidSince,
    SEAuditQueryInvalidUntil,
    SEInvalidAuditQueryException,
)
from erp_models.schema.requests.platform.audit.query import AuditQuery


class TestAuditQuery:
    def valid_fields(self) -> Dict[str, JsonValue]:
        return {
            "kind": "write",
            "request": 12,
            "run_id": "run-1",
            "since": "2026-12-01T00:00:00+00:00",
            "until": "2026-12-02T00:00:00+00:00",
            "offset": 100,
            "limit": 25,
        }

    def test_an_audit_query_is_a_pydantic_model(self) -> None:
        assert issubclass(AuditQuery, BaseModel)

    def test_the_bounds_are_class_constants(self) -> None:
        assert (AuditQuery.OFFSET_MIN, AuditQuery.LIMIT_MIN, AuditQuery.LIMIT_MAX) == (0, 1, 200)

    def test_defaults(self) -> None:
        built = AuditQuery.model_validate({})
        assert (built.kind, built.request, built.run_id, built.since, built.until) == (None, None, None, None, None)
        assert (built.offset, built.limit) == (0, 50)

    def test_full_valid_construction(self) -> None:
        built = AuditQuery.model_validate(self.valid_fields())
        assert built.kind is AuditKind.WRITE
        assert built.request == 12
        assert built.run_id == RecordId(value="run-1")
        assert built.since == datetime(2026, 12, 1, tzinfo=UTC)
        assert built.until == datetime(2026, 12, 2, tzinfo=UTC)
        assert (built.offset, built.limit) == (100, 25)

    def test_the_query_is_frozen(self) -> None:
        built = AuditQuery.model_validate({})
        with pytest.raises(ValidationError):
            built.limit = 3

    @pytest.mark.parametrize(
        ("name", "default"),
        [
            ("kind", None),
            ("request", None),
            ("run_id", None),
            ("since", None),
            ("until", None),
            ("offset", 0),
            ("limit", 50),
        ],
    )
    def test_none_becomes_the_default(self, name: str, default: JsonValue) -> None:
        values = self.valid_fields()
        values[name] = None
        assert getattr(AuditQuery.model_validate(values), name) == default

    @pytest.mark.parametrize("limit", [1, 200])
    def test_the_limit_bounds_are_accepted(self, limit: int) -> None:
        assert AuditQuery.model_validate({"limit": limit}).limit == limit

    def test_an_offset_of_zero_is_accepted(self) -> None:
        assert AuditQuery.model_validate({"offset": 0}).offset == 0

    def test_a_run_id_is_stripped(self) -> None:
        assert AuditQuery.model_validate({"run_id": "  run-1 "}).run_id == RecordId(value="run-1")

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("kind", "delete", SEAuditQueryInvalidKind),
            ("kind", 3, SEAuditQueryInvalidKind),
            ("request", 0, SEAuditQueryInvalidRequest),
            ("request", -1, SEAuditQueryInvalidRequest),
            ("request", True, SEAuditQueryInvalidRequest),
            ("request", "5", SEAuditQueryInvalidRequest),
            ("run_id", "", SEAuditQueryInvalidRunId),
            ("run_id", "   ", SEAuditQueryInvalidRunId),
            ("run_id", 5, SEAuditQueryInvalidRunId),
            ("since", "yesterday", SEAuditQueryInvalidSince),
            ("since", "2026-12-01T00:00:00", SEAuditQueryInvalidSince),
            ("since", 5, SEAuditQueryInvalidSince),
            ("until", "tomorrow", SEAuditQueryInvalidUntil),
            ("until", "2026-12-02T00:00:00", SEAuditQueryInvalidUntil),
            ("until", "2026-11-30T00:00:00+00:00", SEAuditQueryInvalidUntil),
            ("offset", -1, SEAuditQueryInvalidOffset),
            ("offset", True, SEAuditQueryInvalidOffset),
            ("offset", "0", SEAuditQueryInvalidOffset),
            ("limit", 0, SEAuditQueryInvalidLimit),
            ("limit", 201, SEAuditQueryInvalidLimit),
            ("limit", True, SEAuditQueryInvalidLimit),
            ("limit", "50", SEAuditQueryInvalidLimit),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        values = self.valid_fields()
        values[name] = value
        with pytest.raises(error):
            AuditQuery.model_validate(values)

    @pytest.mark.parametrize(
        "error",
        [
            SEAuditQueryInvalidKind,
            SEAuditQueryInvalidRequest,
            SEAuditQueryInvalidRunId,
            SEAuditQueryInvalidSince,
            SEAuditQueryInvalidUntil,
            SEAuditQueryInvalidOffset,
            SEAuditQueryInvalidLimit,
        ],
    )
    def test_every_field_error_shares_the_base_exception(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidAuditQueryException)

    def test_equal_since_and_until_are_accepted(self) -> None:
        values: Dict[str, JsonValue] = {"since": "2026-12-01T00:00:00+00:00", "until": "2026-12-01T00:00:00+00:00"}
        built = AuditQuery.model_validate(values)
        assert built.since == built.until

    def test_an_until_alone_is_accepted(self) -> None:
        assert AuditQuery.model_validate({"until": "2026-12-01T00:00:00+00:00"}).since is None

    def test_rejects_unknown_keys(self) -> None:
        values = self.valid_fields()
        values["extra"] = "x"
        with pytest.raises(ValidationError):
            AuditQuery.model_validate(values)

    def test_round_trip(self) -> None:
        built = AuditQuery.model_validate(self.valid_fields())
        assert AuditQuery.model_validate(built.model_dump()) == built
        assert AuditQuery.model_validate(built.model_dump(mode="json")) == built
        assert AuditQuery.model_validate_json(built.model_dump_json()) == built

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("run_id", RecordId),
        ],
    )
    def test_an_id_is_built_from_a_text_a_record_or_an_instance(self, field: str, kind: Type[OpaqueId]) -> None:
        text = self.sample_ids()[field]
        expected = kind(value=text)
        for given in (text, {"value": text}, expected):
            built = AuditQuery.model_validate({**self.valid_fields(), field: given})
            assert getattr(built, field) == expected
            assert type(getattr(built, field)) is kind

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("run_id", RecordId),
        ],
    )
    def test_an_id_is_written_as_its_text(self, field: str, kind: Type[OpaqueId]) -> None:
        text = self.sample_ids()[field]
        built = AuditQuery.model_validate({**self.valid_fields(), field: text})
        assert built.model_dump()[field] == text
        assert built.model_dump(mode="json")[field] == text
        assert json.loads(built.model_dump_json())[field] == text
        assert AuditQuery.model_validate_json(built.model_dump_json()) == built

    @pytest.mark.parametrize(
        ("field", "kind", "error"),
        [
            ("run_id", RecordId, SEAuditQueryInvalidRunId),
        ],
    )
    def test_an_id_of_another_kind_is_refused_with_the_field_exception(
        self, field: str, kind: Type[OpaqueId], error: Type[Exception]
    ) -> None:
        other = RecordId if kind is CompanyId else CompanyId
        with pytest.raises(error):
            AuditQuery.model_validate({**self.valid_fields(), field: other(value=self.sample_ids()[field])})

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("run_id", RecordId),
        ],
    )
    def test_an_absent_optional_id_stays_none(self, field: str, kind: Type[OpaqueId]) -> None:
        built = AuditQuery.model_validate({**self.valid_fields(), field: None})
        assert getattr(built, field) is None

    def sample_ids(self) -> Dict[str, str]:
        return {"run_id": "run-7"}
