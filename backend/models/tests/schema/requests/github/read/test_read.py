from __future__ import annotations

import json
from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.base.opaque_id import OpaqueId
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.agent.devops_agent.run.enums import ReadTarget
from erp_models.schema.requests.github.read.exceptions import (
    SEInvalidReadRequestException,
    SEReadRequestInvalidReference,
    SEReadRequestInvalidRepository,
    SEReadRequestInvalidRequest,
    SEReadRequestInvalidRunCustomerRef,
    SEReadRequestInvalidRunId,
    SEReadRequestInvalidTarget,
    SEReadRequestInvalidTargetCustomerRef,
)
from erp_models.schema.requests.github.read.read import ReadRequest


class TestReadRequest:
    def a_read_request(self) -> Dict[str, JsonValue]:
        return {
            "run_id": "run-2026-12-01-0001",
            "repository": "gpbcom/SimpleERP",
            "request": 12,
            "target": "repository",
            "reference": "gpbcom/SimpleERP@develop",
        }

    def a_request_with(self, field: str, given: JsonValue) -> Dict[str, JsonValue]:
        fields = self.a_read_request()
        if field == "target_customer_ref":
            fields["target"] = "masked-copy"
        return {**fields, field: given}

    def test_defaults(self) -> None:
        read = ReadRequest.model_validate(self.a_read_request())
        assert read.run_id == RecordId(value="run-2026-12-01-0001")
        assert read.repository == "gpbcom/SimpleERP"
        assert read.request == 12
        assert read.run_customer_ref is None
        assert read.target is ReadTarget.REPOSITORY
        assert read.reference == "gpbcom/SimpleERP@develop"
        assert read.target_customer_ref is None

    def test_full_valid_construction(self) -> None:
        read = ReadRequest(
            run_id="run-9",
            repository="acme/app.v2",
            request=3,
            run_customer_ref="cust-1",
            target=ReadTarget.MASKED_COPY,
            reference="copy-17",
            target_customer_ref="cust-1",
        )
        assert read.run_customer_ref == RecordId(value="cust-1")
        assert read.target is ReadTarget.MASKED_COPY
        assert read.target_customer_ref == RecordId(value="cust-1")

    @pytest.mark.parametrize("field", ["run_customer_ref", "target_customer_ref"])
    def test_none_becomes_the_default(self, field: str) -> None:
        fields = self.a_read_request()
        fields[field] = None
        assert getattr(ReadRequest.model_validate(fields), field) is None

    @pytest.mark.parametrize("field", ["run_id", "repository", "request", "target", "reference"])
    def test_a_missing_required_field_is_refused(self, field: str) -> None:
        fields = self.a_read_request()
        del fields[field]
        with pytest.raises(ValidationError):
            ReadRequest.model_validate(fields)

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("run_id", None, SEReadRequestInvalidRunId),
            ("run_id", "", SEReadRequestInvalidRunId),
            ("run_id", "run 1", SEReadRequestInvalidRunId),
            ("run_id", "r" * 129, SEReadRequestInvalidRunId),
            ("run_id", 4, SEReadRequestInvalidRunId),
            ("repository", None, SEReadRequestInvalidRepository),
            ("repository", "", SEReadRequestInvalidRepository),
            ("repository", "SimpleERP", SEReadRequestInvalidRepository),
            ("repository", "a/b/c", SEReadRequestInvalidRepository),
            ("repository", "a b/c", SEReadRequestInvalidRepository),
            ("repository", "/c", SEReadRequestInvalidRepository),
            ("repository", 4, SEReadRequestInvalidRepository),
            ("request", None, SEReadRequestInvalidRequest),
            ("request", 0, SEReadRequestInvalidRequest),
            ("request", -1, SEReadRequestInvalidRequest),
            ("request", True, SEReadRequestInvalidRequest),
            ("request", "12", SEReadRequestInvalidRequest),
            ("request", 1.5, SEReadRequestInvalidRequest),
            ("run_customer_ref", "", SEReadRequestInvalidRunCustomerRef),
            ("run_customer_ref", "Jane Doe", SEReadRequestInvalidRunCustomerRef),
            ("run_customer_ref", "c" * 129, SEReadRequestInvalidRunCustomerRef),
            ("run_customer_ref", True, SEReadRequestInvalidRunCustomerRef),
            ("target", None, SEReadRequestInvalidTarget),
            ("target", "production", SEReadRequestInvalidTarget),
            ("target", 2, SEReadRequestInvalidTarget),
            ("reference", None, SEReadRequestInvalidReference),
            ("reference", "", SEReadRequestInvalidReference),
            ("reference", "some free text", SEReadRequestInvalidReference),
            ("reference", "a" * 513, SEReadRequestInvalidReference),
            ("reference", True, SEReadRequestInvalidReference),
            ("target_customer_ref", "", SEReadRequestInvalidTargetCustomerRef),
            ("target_customer_ref", "Jane Doe", SEReadRequestInvalidTargetCustomerRef),
            ("target_customer_ref", "c" * 129, SEReadRequestInvalidTargetCustomerRef),
            ("target_customer_ref", 5, SEReadRequestInvalidTargetCustomerRef),
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.a_read_request()
        fields[field] = value
        with pytest.raises(error):
            ReadRequest.model_validate(fields)

    def test_the_longest_reference_is_accepted(self) -> None:
        fields = self.a_read_request()
        fields["reference"] = "a" * 512
        assert len(ReadRequest.model_validate(fields).reference) == 512

    def test_a_masked_copy_without_a_customer_is_refused(self) -> None:
        fields = self.a_read_request()
        fields["target"] = "masked-copy"
        with pytest.raises(SEReadRequestInvalidTargetCustomerRef):
            ReadRequest.model_validate(fields)

    @pytest.mark.parametrize("target", ["repository", "specs"])
    def test_a_customer_on_another_target_is_refused(self, target: str) -> None:
        fields = self.a_read_request()
        fields["target"] = target
        fields["target_customer_ref"] = "cust-9"
        with pytest.raises(SEReadRequestInvalidTargetCustomerRef):
            ReadRequest.model_validate(fields)

    @pytest.mark.parametrize(
        "error",
        [
            SEReadRequestInvalidRunId,
            SEReadRequestInvalidRepository,
            SEReadRequestInvalidRequest,
            SEReadRequestInvalidRunCustomerRef,
            SEReadRequestInvalidTarget,
            SEReadRequestInvalidReference,
            SEReadRequestInvalidTargetCustomerRef,
        ],
    )
    def test_every_field_exception_shares_the_model_base(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidReadRequestException)

    @pytest.mark.parametrize("key", ["content", "body"])
    def test_rejects_unknown_keys(self, key: str) -> None:
        fields = self.a_read_request()
        fields[key] = "the text that was read"
        with pytest.raises(ValidationError):
            ReadRequest.model_validate(fields)

    def test_it_is_frozen(self) -> None:
        read = ReadRequest.model_validate(self.a_read_request())
        with pytest.raises(ValidationError):
            read.request = 2

    def test_round_trip(self) -> None:
        read = ReadRequest(
            run_id="run-9",
            repository="acme/app",
            request=3,
            target=ReadTarget.MASKED_COPY,
            reference="copy-17",
            target_customer_ref="cust-1",
        )
        dumped = read.model_dump(mode="json")
        assert dumped["target"] == "masked-copy"
        assert ReadRequest.model_validate(dumped) == read
        assert ReadRequest.model_validate_json(read.model_dump_json()) == read

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("run_id", RecordId),
            ("run_customer_ref", RecordId),
            ("target_customer_ref", RecordId),
        ],
    )
    def test_an_id_is_built_from_a_text_a_record_or_an_instance(self, field: str, kind: Type[OpaqueId]) -> None:
        text = self.sample_ids()[field]
        expected = kind(value=text)
        for given in (text, {"value": text}, expected):
            built = ReadRequest.model_validate(self.a_request_with(field, given))
            assert getattr(built, field) == expected
            assert type(getattr(built, field)) is kind

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("run_id", RecordId),
            ("run_customer_ref", RecordId),
            ("target_customer_ref", RecordId),
        ],
    )
    def test_an_id_is_written_as_its_text(self, field: str, kind: Type[OpaqueId]) -> None:
        text = self.sample_ids()[field]
        built = ReadRequest.model_validate(self.a_request_with(field, text))
        assert built.model_dump()[field] == text
        assert built.model_dump(mode="json")[field] == text
        assert json.loads(built.model_dump_json())[field] == text
        assert ReadRequest.model_validate_json(built.model_dump_json()) == built

    @pytest.mark.parametrize(
        ("field", "kind", "error"),
        [
            ("run_id", RecordId, SEReadRequestInvalidRunId),
            ("run_customer_ref", RecordId, SEReadRequestInvalidRunCustomerRef),
            ("target_customer_ref", RecordId, SEReadRequestInvalidTargetCustomerRef),
        ],
    )
    def test_an_id_of_another_kind_is_refused_with_the_field_exception(
        self, field: str, kind: Type[OpaqueId], error: Type[Exception]
    ) -> None:
        other = RecordId if kind is CompanyId else CompanyId
        with pytest.raises(error):
            ReadRequest.model_validate(self.a_request_with(field, other(value=self.sample_ids()[field])))

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("run_customer_ref", RecordId),
            ("target_customer_ref", RecordId),
        ],
    )
    def test_an_absent_optional_id_stays_none(self, field: str, kind: Type[OpaqueId]) -> None:
        built = ReadRequest.model_validate({**self.a_read_request(), field: None})
        assert getattr(built, field) is None

    def sample_ids(self) -> Dict[str, str]:
        return {"run_id": "run-7", "run_customer_ref": "cust-7", "target_customer_ref": "cust-8"}
