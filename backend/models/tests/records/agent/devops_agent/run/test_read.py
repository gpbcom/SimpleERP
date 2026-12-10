from __future__ import annotations

import json
from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.base.opaque_id import OpaqueId
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.agent.devops_agent.run.enums import ReadTarget
from erp_models.records.agent.devops_agent.run.exceptions import (
    SEDevOpsAgentReadInvalidCustomerRef,
    SEDevOpsAgentReadInvalidReference,
    SEDevOpsAgentReadInvalidTarget,
    SEInvalidDevOpsAgentReadException,
)
from erp_models.records.agent.devops_agent.run.read import DevOpsAgentRead


class TestDevOpsAgentRead:
    def a_read(self) -> Dict[str, JsonValue]:
        return {"target": "repository", "reference": "gpbcom/SimpleERP@develop"}

    def a_copy_read(self) -> Dict[str, JsonValue]:
        return {"target": "masked-copy", "reference": "copy-17"}

    def test_defaults(self) -> None:
        read = DevOpsAgentRead.model_validate(self.a_read())
        assert read.target is ReadTarget.REPOSITORY
        assert read.reference == "gpbcom/SimpleERP@develop"
        assert read.customer_ref is None

    def test_full_valid_construction(self) -> None:
        read = DevOpsAgentRead(target=ReadTarget.MASKED_COPY, reference="copy-17", customer_ref="cust-9")
        assert read.target is ReadTarget.MASKED_COPY
        assert read.reference == "copy-17"
        assert read.customer_ref == RecordId(value="cust-9")

    def test_none_becomes_the_default(self) -> None:
        fields = self.a_read()
        fields["customer_ref"] = None
        assert DevOpsAgentRead.model_validate(fields).customer_ref is None

    def test_a_reference_is_stripped(self) -> None:
        fields = self.a_read()
        fields["reference"] = "  docs/specs  "
        assert DevOpsAgentRead.model_validate(fields).reference == "docs/specs"

    @pytest.mark.parametrize("field", ["target", "reference"])
    def test_a_missing_required_field_is_refused(self, field: str) -> None:
        fields = self.a_read()
        del fields[field]
        with pytest.raises(ValidationError):
            DevOpsAgentRead.model_validate(fields)

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("target", None, SEDevOpsAgentReadInvalidTarget),
            ("target", "", SEDevOpsAgentReadInvalidTarget),
            ("target", "production", SEDevOpsAgentReadInvalidTarget),
            ("target", 3, SEDevOpsAgentReadInvalidTarget),
            ("target", True, SEDevOpsAgentReadInvalidTarget),
            ("reference", None, SEDevOpsAgentReadInvalidReference),
            ("reference", "", SEDevOpsAgentReadInvalidReference),
            ("reference", "   ", SEDevOpsAgentReadInvalidReference),
            ("reference", "Jane Doe asked for a refund", SEDevOpsAgentReadInvalidReference),
            ("reference", "two\twords", SEDevOpsAgentReadInvalidReference),
            ("reference", "a" * 513, SEDevOpsAgentReadInvalidReference),
            ("reference", 7, SEDevOpsAgentReadInvalidReference),
            ("reference", True, SEDevOpsAgentReadInvalidReference),
            ("customer_ref", "", SEDevOpsAgentReadInvalidCustomerRef),
            ("customer_ref", "Jane Doe", SEDevOpsAgentReadInvalidCustomerRef),
            ("customer_ref", "c" * 129, SEDevOpsAgentReadInvalidCustomerRef),
            ("customer_ref", 5, SEDevOpsAgentReadInvalidCustomerRef),
            ("customer_ref", True, SEDevOpsAgentReadInvalidCustomerRef),
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.a_read()
        fields[field] = value
        with pytest.raises(error):
            DevOpsAgentRead.model_validate(fields)

    def test_the_longest_reference_is_accepted(self) -> None:
        fields = self.a_read()
        fields["reference"] = "a" * 512
        assert len(DevOpsAgentRead.model_validate(fields).reference) == 512

    def test_a_masked_copy_without_a_customer_is_refused(self) -> None:
        with pytest.raises(SEDevOpsAgentReadInvalidCustomerRef):
            DevOpsAgentRead.model_validate({"target": "masked-copy", "reference": "copy-17"})

    @pytest.mark.parametrize("target", ["repository", "specs"])
    def test_a_customer_on_another_target_is_refused(self, target: str) -> None:
        with pytest.raises(SEDevOpsAgentReadInvalidCustomerRef):
            DevOpsAgentRead.model_validate({"target": target, "reference": "x", "customer_ref": "cust-9"})

    @pytest.mark.parametrize(
        "error",
        [SEDevOpsAgentReadInvalidTarget, SEDevOpsAgentReadInvalidReference, SEDevOpsAgentReadInvalidCustomerRef],
    )
    def test_every_field_exception_shares_the_model_base(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidDevOpsAgentReadException)

    @pytest.mark.parametrize("key", ["content", "body"])
    def test_rejects_unknown_keys(self, key: str) -> None:
        fields = self.a_read()
        fields[key] = "the text that was read"
        with pytest.raises(ValidationError):
            DevOpsAgentRead.model_validate(fields)

    def test_it_is_frozen(self) -> None:
        read = DevOpsAgentRead.model_validate(self.a_read())
        with pytest.raises(ValidationError):
            read.reference = "other"

    def test_round_trip(self) -> None:
        read = DevOpsAgentRead(target=ReadTarget.MASKED_COPY, reference="copy-17", customer_ref="cust-9")
        dumped = read.model_dump(mode="json")
        assert dumped == {"target": "masked-copy", "reference": "copy-17", "customer_ref": "cust-9"}
        assert DevOpsAgentRead.model_validate(dumped) == read
        assert DevOpsAgentRead.model_validate_json(read.model_dump_json()) == read

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("customer_ref", RecordId),
        ],
    )
    def test_an_id_is_built_from_a_text_a_record_or_an_instance(self, field: str, kind: Type[OpaqueId]) -> None:
        text = self.sample_ids()[field]
        expected = kind(value=text)
        for given in (text, {"value": text}, expected):
            built = DevOpsAgentRead.model_validate({**self.a_copy_read(), field: given})
            assert getattr(built, field) == expected
            assert type(getattr(built, field)) is kind

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("customer_ref", RecordId),
        ],
    )
    def test_an_id_is_written_as_its_text(self, field: str, kind: Type[OpaqueId]) -> None:
        text = self.sample_ids()[field]
        built = DevOpsAgentRead.model_validate({**self.a_copy_read(), field: text})
        assert built.model_dump()[field] == text
        assert built.model_dump(mode="json")[field] == text
        assert json.loads(built.model_dump_json())[field] == text
        assert DevOpsAgentRead.model_validate_json(built.model_dump_json()) == built

    @pytest.mark.parametrize(
        ("field", "kind", "error"),
        [
            ("customer_ref", RecordId, SEDevOpsAgentReadInvalidCustomerRef),
        ],
    )
    def test_an_id_of_another_kind_is_refused_with_the_field_exception(
        self, field: str, kind: Type[OpaqueId], error: Type[Exception]
    ) -> None:
        other = RecordId if kind is CompanyId else CompanyId
        with pytest.raises(error):
            DevOpsAgentRead.model_validate({**self.a_copy_read(), field: other(value=self.sample_ids()[field])})

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("customer_ref", RecordId),
        ],
    )
    def test_an_absent_optional_id_stays_none(self, field: str, kind: Type[OpaqueId]) -> None:
        built = DevOpsAgentRead.model_validate({**self.a_read(), field: None})
        assert getattr(built, field) is None

    def sample_ids(self) -> Dict[str, str]:
        return {"customer_ref": "cust-7"}
