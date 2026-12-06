from __future__ import annotations

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.schema.requests.copy.refresh.exceptions import (
    SEInvalidRefreshRequestException,
    SERefreshRequestInvalidCompanyId,
    SERefreshRequestInvalidRunId,
)
from erp_models.schema.requests.copy.refresh.refresh import RefreshRequest


class TestRefreshRequest:
    def test_defaults(self) -> None:
        with pytest.raises(ValidationError):
            RefreshRequest.model_validate({})

    def test_full_valid_construction(self) -> None:
        request = RefreshRequest.model_validate({"run_id": "run-1", "company_id": "C-laptop-seeded"})
        assert (request.run_id, request.company_id) == ("run-1", "C-laptop-seeded")

    def test_strings_are_stripped(self) -> None:
        request = RefreshRequest.model_validate({"run_id": "  run-1 ", "company_id": " C-1  "})
        assert (request.run_id, request.company_id) == ("run-1", "C-1")

    def test_none_becomes_the_default(self) -> None:
        with pytest.raises(SERefreshRequestInvalidRunId):
            RefreshRequest.model_validate({"run_id": None, "company_id": "C-1"})

    @pytest.mark.parametrize("value", ["", "   ", None, 1, True, 1.5, ["run-1"], {"run": 1}])
    def test_rejects_bad_values(self, value: JsonValue) -> None:
        with pytest.raises(SERefreshRequestInvalidRunId):
            RefreshRequest.model_validate({"run_id": value, "company_id": "C-1"})
        with pytest.raises(SERefreshRequestInvalidCompanyId):
            RefreshRequest.model_validate({"run_id": "run-1", "company_id": value})

    def test_the_field_errors_belong_to_the_model_exception_family(self) -> None:
        assert issubclass(SERefreshRequestInvalidRunId, SEInvalidRefreshRequestException)
        assert issubclass(SERefreshRequestInvalidCompanyId, SEInvalidRefreshRequestException)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            RefreshRequest.model_validate({"run_id": "run-1", "company_id": "C-1", "extra": 1})

    def test_round_trip(self) -> None:
        request = RefreshRequest(run_id="run-1", company_id="C-1")
        assert RefreshRequest.model_validate(request.model_dump(mode="json")) == request
        assert RefreshRequest.model_validate_json(request.model_dump_json()) == request
