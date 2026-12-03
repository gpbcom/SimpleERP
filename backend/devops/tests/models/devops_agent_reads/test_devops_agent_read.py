from __future__ import annotations

from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_devops.models.devops_agent_reads.devops_agent_read import DevopsAgentRead
from erp_devops.models.devops_agent_reads.exceptions.devops_agent_read_exceptions import (
    SEDevopsAgentReadInvalidCustomerRef,
    SEDevopsAgentReadInvalidReference,
    SEDevopsAgentReadInvalidTarget,
    SEInvalidDevopsAgentReadException,
)
from erp_devops.models.devops_agent_runs.enums import ReadTarget


class TestDevopsAgentRead:
    def a_read(self) -> Dict[str, JsonValue]:
        return {"target": "repository", "reference": "gpbcom/SimpleERP@develop"}

    def test_defaults(self) -> None:
        read = DevopsAgentRead.model_validate(self.a_read())
        assert read.target is ReadTarget.REPOSITORY
        assert read.reference == "gpbcom/SimpleERP@develop"
        assert read.customer_ref is None

    def test_full_valid_construction(self) -> None:
        read = DevopsAgentRead(target=ReadTarget.MASKED_COPY, reference="copy-17", customer_ref="cust-9")
        assert read.target is ReadTarget.MASKED_COPY
        assert read.reference == "copy-17"
        assert read.customer_ref == "cust-9"

    def test_none_becomes_the_default(self) -> None:
        fields = self.a_read()
        fields["customer_ref"] = None
        assert DevopsAgentRead.model_validate(fields).customer_ref is None

    def test_a_reference_is_stripped(self) -> None:
        fields = self.a_read()
        fields["reference"] = "  docs/specs  "
        assert DevopsAgentRead.model_validate(fields).reference == "docs/specs"

    @pytest.mark.parametrize("field", ["target", "reference"])
    def test_a_missing_required_field_is_refused(self, field: str) -> None:
        fields = self.a_read()
        del fields[field]
        with pytest.raises(ValidationError):
            DevopsAgentRead.model_validate(fields)

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("target", None, SEDevopsAgentReadInvalidTarget),
            ("target", "", SEDevopsAgentReadInvalidTarget),
            ("target", "production", SEDevopsAgentReadInvalidTarget),
            ("target", 3, SEDevopsAgentReadInvalidTarget),
            ("target", True, SEDevopsAgentReadInvalidTarget),
            ("reference", None, SEDevopsAgentReadInvalidReference),
            ("reference", "", SEDevopsAgentReadInvalidReference),
            ("reference", "   ", SEDevopsAgentReadInvalidReference),
            ("reference", "Jane Doe asked for a refund", SEDevopsAgentReadInvalidReference),
            ("reference", "two\twords", SEDevopsAgentReadInvalidReference),
            ("reference", "a" * 513, SEDevopsAgentReadInvalidReference),
            ("reference", 7, SEDevopsAgentReadInvalidReference),
            ("reference", True, SEDevopsAgentReadInvalidReference),
            ("customer_ref", "", SEDevopsAgentReadInvalidCustomerRef),
            ("customer_ref", "Jane Doe", SEDevopsAgentReadInvalidCustomerRef),
            ("customer_ref", "c" * 129, SEDevopsAgentReadInvalidCustomerRef),
            ("customer_ref", 5, SEDevopsAgentReadInvalidCustomerRef),
            ("customer_ref", True, SEDevopsAgentReadInvalidCustomerRef),
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.a_read()
        fields[field] = value
        with pytest.raises(error):
            DevopsAgentRead.model_validate(fields)

    def test_the_longest_reference_is_accepted(self) -> None:
        fields = self.a_read()
        fields["reference"] = "a" * 512
        assert len(DevopsAgentRead.model_validate(fields).reference) == 512

    def test_a_masked_copy_without_a_customer_is_refused(self) -> None:
        with pytest.raises(SEDevopsAgentReadInvalidCustomerRef):
            DevopsAgentRead.model_validate({"target": "masked_copy", "reference": "copy-17"})

    @pytest.mark.parametrize("target", ["repository", "specs"])
    def test_a_customer_on_another_target_is_refused(self, target: str) -> None:
        with pytest.raises(SEDevopsAgentReadInvalidCustomerRef):
            DevopsAgentRead.model_validate({"target": target, "reference": "x", "customer_ref": "cust-9"})

    @pytest.mark.parametrize(
        "error",
        [SEDevopsAgentReadInvalidTarget, SEDevopsAgentReadInvalidReference, SEDevopsAgentReadInvalidCustomerRef],
    )
    def test_every_field_exception_shares_the_model_base(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidDevopsAgentReadException)

    @pytest.mark.parametrize("key", ["content", "body"])
    def test_rejects_unknown_keys(self, key: str) -> None:
        fields = self.a_read()
        fields[key] = "the text that was read"
        with pytest.raises(ValidationError):
            DevopsAgentRead.model_validate(fields)

    def test_it_is_frozen(self) -> None:
        read = DevopsAgentRead.model_validate(self.a_read())
        with pytest.raises(ValidationError):
            read.reference = "other"

    def test_round_trip(self) -> None:
        read = DevopsAgentRead(target=ReadTarget.MASKED_COPY, reference="copy-17", customer_ref="cust-9")
        dumped = read.model_dump(mode="json")
        assert dumped == {"target": "masked_copy", "reference": "copy-17", "customer_ref": "cust-9"}
        assert DevopsAgentRead.model_validate(dumped) == read
        assert DevopsAgentRead.model_validate_json(read.model_dump_json()) == read
