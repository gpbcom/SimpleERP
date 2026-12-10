from __future__ import annotations

import json
from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.base.opaque_id import OpaqueId
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.schema.requests.copy.exceptions import (
    SEInvalidRefreshRequestException,
    SERefreshRequestInvalidCompanyId,
    SERefreshRequestInvalidRunId,
)
from erp_models.schema.requests.copy.refresh import RefreshRequest


class TestRefreshRequest:
    def test_defaults(self) -> None:
        with pytest.raises(ValidationError):
            RefreshRequest.model_validate({})

    def test_full_valid_construction(self) -> None:
        request = RefreshRequest.model_validate({"run_id": "run-1", "company_id": "C-laptop-seeded"})
        assert (request.run_id, request.company_id) == (RecordId(value="run-1"), CompanyId(value="C-laptop-seeded"))

    def test_strings_are_stripped(self) -> None:
        request = RefreshRequest.model_validate({"run_id": "  run-1 ", "company_id": " C-1  "})
        assert (request.run_id, request.company_id) == (RecordId(value="run-1"), CompanyId(value="C-1"))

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
            built = RefreshRequest.model_validate({**{"run_id": "run-1", "company_id": "C-1"}, field: given})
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
        built = RefreshRequest.model_validate({**{"run_id": "run-1", "company_id": "C-1"}, field: text})
        assert built.model_dump()[field] == text
        assert built.model_dump(mode="json")[field] == text
        assert json.loads(built.model_dump_json())[field] == text
        assert RefreshRequest.model_validate_json(built.model_dump_json()) == built

    @pytest.mark.parametrize(
        ("field", "kind", "error"),
        [
            ("run_id", RecordId, SERefreshRequestInvalidRunId),
            ("company_id", CompanyId, SERefreshRequestInvalidCompanyId),
        ],
    )
    def test_an_id_of_another_kind_is_refused_with_the_field_exception(
        self, field: str, kind: Type[OpaqueId], error: Type[Exception]
    ) -> None:
        other = RecordId if kind is CompanyId else CompanyId
        with pytest.raises(error):
            RefreshRequest.model_validate(
                {**{"run_id": "run-1", "company_id": "C-1"}, field: other(value=self.sample_ids()[field])}
            )

    def sample_ids(self) -> Dict[str, str]:
        return {"run_id": "run-7", "company_id": "C-7"}
