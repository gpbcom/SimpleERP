from __future__ import annotations

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.schema.responses.platform.service_health.enums import ServiceHealthState
from erp_models.schema.responses.platform.service_health.exceptions import (
    SEInvalidServiceHealthException,
    SEServiceHealthInvalidStatus,
)
from erp_models.schema.responses.platform.service_health.service_health import ServiceHealth


class TestServiceHealth:
    def test_defaults(self) -> None:
        assert ServiceHealth().status is ServiceHealthState.OK

    def test_the_default_is_written_as_ok_in_json(self) -> None:
        assert ServiceHealth().model_dump(mode="json") == {"status": "ok"}

    @pytest.mark.parametrize("status", [ServiceHealthState.OK, "ok"])
    def test_full_valid_construction(self, status: JsonValue) -> None:
        health = ServiceHealth.model_validate({"status": status})
        assert health.status is ServiceHealthState.OK

    def test_none_becomes_the_default(self) -> None:
        health = ServiceHealth.model_validate({"status": None})
        assert health.status is ServiceHealthState.OK

    @pytest.mark.parametrize("value", ["", "   ", "down", "OK", 1, True, 1.5, ["ok"], {"status": "ok"}])
    def test_rejects_bad_values(self, value: JsonValue) -> None:
        with pytest.raises(SEServiceHealthInvalidStatus):
            ServiceHealth.model_validate({"status": value})

    def test_the_status_error_belongs_to_the_model_exception_family(self) -> None:
        assert issubclass(SEServiceHealthInvalidStatus, SEInvalidServiceHealthException)
        with pytest.raises(SEInvalidServiceHealthException):
            ServiceHealth.model_validate({"status": "down"})

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            ServiceHealth.model_validate({"status": "ok", "extra": 1})

    def test_round_trip(self) -> None:
        health = ServiceHealth()
        assert ServiceHealth.model_validate(health.model_dump(mode="json")) == health
        assert ServiceHealth.model_validate_json(health.model_dump_json()) == health
