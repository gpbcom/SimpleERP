from __future__ import annotations

from typing import Dict, Type

import pytest
from pydantic import BaseModel, JsonValue, ValidationError

from erp_models.records.copy.company_snapshot.company_snapshot import CompanySnapshot
from erp_models.records.copy.company_snapshot.exceptions import (
    SECompanySnapshotInvalidCompanyId,
    SECompanySnapshotInvalidCountry,
    SECompanySnapshotInvalidEvents,
    SECompanySnapshotInvalidLogs,
    SECompanySnapshotInvalidMetrics,
    SECompanySnapshotInvalidRecords,
    SECompanySnapshotInvalidSectors,
    SEInvalidCompanySnapshotException,
)


class TestCompanySnapshot:
    def minimal_fields(self) -> Dict[str, JsonValue]:
        return {"company_id": "co-1", "country": "FR"}

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {
            "company_id": "co-1",
            "country": "fr",
            "sectors": ["SC02"],
            "records": {"customer": [{"name": "Acme", "balance": 12}]},
            "logs": ["started", "stopped"],
            "events": [{"type": "invoice.posted", "n": 1}],
            "metrics": {"latency_ms": 12.5, "count": 3},
        }

    def test_a_company_snapshot_is_a_pydantic_model(self) -> None:
        assert issubclass(CompanySnapshot, BaseModel)

    def test_defaults(self) -> None:
        built = CompanySnapshot.model_validate(self.minimal_fields())
        assert (built.company_id, built.country, built.sectors) == ("co-1", "FR", None)
        assert built.records == {}
        assert built.logs == []
        assert built.events == []
        assert built.metrics == {}

    def test_full_valid_construction(self) -> None:
        built = CompanySnapshot.model_validate(self.valid_fields())
        assert built.country == "FR"
        assert built.sectors == ["SC02"]
        assert built.records == {"customer": [{"name": "Acme", "balance": 12}]}
        assert built.logs == ["started", "stopped"]
        assert built.events == [{"type": "invoice.posted", "n": 1}]
        assert built.metrics == {"latency_ms": 12.5, "count": 3.0}

    @pytest.mark.parametrize(
        ("name", "default"),
        [("sectors", None), ("records", {}), ("logs", []), ("events", []), ("metrics", {})],
    )
    def test_none_becomes_the_default(self, name: str, default: JsonValue) -> None:
        values = self.minimal_fields()
        values[name] = None
        assert getattr(CompanySnapshot.model_validate(values), name) == default

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("company_id", "", SECompanySnapshotInvalidCompanyId),
            ("company_id", 5, SECompanySnapshotInvalidCompanyId),
            ("country", "FRA", SECompanySnapshotInvalidCountry),
            ("country", 5, SECompanySnapshotInvalidCountry),
            ("sectors", ["sc01"], SECompanySnapshotInvalidSectors),
            ("sectors", "SC01", SECompanySnapshotInvalidSectors),
            ("records", [], SECompanySnapshotInvalidRecords),
            ("records", {"customer": {"a": 1}}, SECompanySnapshotInvalidRecords),
            ("records", {"customer": ["text"]}, SECompanySnapshotInvalidRecords),
            ("records", {"": [{"a": 1}]}, SECompanySnapshotInvalidRecords),
            ("records", "x", SECompanySnapshotInvalidRecords),
            ("logs", "line", SECompanySnapshotInvalidLogs),
            ("logs", [5], SECompanySnapshotInvalidLogs),
            ("logs", {"a": "b"}, SECompanySnapshotInvalidLogs),
            ("events", {"a": 1}, SECompanySnapshotInvalidEvents),
            ("events", ["text"], SECompanySnapshotInvalidEvents),
            ("events", [5], SECompanySnapshotInvalidEvents),
            ("metrics", [1.0], SECompanySnapshotInvalidMetrics),
            ("metrics", {"a": "x"}, SECompanySnapshotInvalidMetrics),
            ("metrics", {"a": True}, SECompanySnapshotInvalidMetrics),
            ("metrics", {"a": None}, SECompanySnapshotInvalidMetrics),
            ("metrics", {"": 1.0}, SECompanySnapshotInvalidMetrics),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        values = self.valid_fields()
        values[name] = value
        with pytest.raises(error):
            CompanySnapshot.model_validate(values)

    @pytest.mark.parametrize(
        "error",
        [
            SECompanySnapshotInvalidCompanyId,
            SECompanySnapshotInvalidCountry,
            SECompanySnapshotInvalidSectors,
            SECompanySnapshotInvalidRecords,
            SECompanySnapshotInvalidLogs,
            SECompanySnapshotInvalidEvents,
            SECompanySnapshotInvalidMetrics,
        ],
    )
    def test_every_field_error_shares_the_base_exception(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidCompanySnapshotException)

    def test_rejects_unknown_keys(self) -> None:
        values = self.valid_fields()
        values["extra"] = "x"
        with pytest.raises(ValidationError):
            CompanySnapshot.model_validate(values)

    def test_round_trip(self) -> None:
        built = CompanySnapshot.model_validate(self.valid_fields())
        assert CompanySnapshot.model_validate(built.model_dump()) == built
        assert CompanySnapshot.model_validate(built.model_dump(mode="json")) == built
        assert CompanySnapshot.model_validate_json(built.model_dump_json()) == built
