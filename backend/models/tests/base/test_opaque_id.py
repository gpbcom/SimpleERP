from __future__ import annotations

from typing import Optional, Type

import pytest
from pydantic import BaseModel, JsonValue, ValidationError, create_model

from erp_models.base.exceptions import SEInvalidOpaqueIdException, SEOpaqueIdInvalidValue
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.base.opaque_id import OpaqueId
from erp_models.ids.company_id import CompanyId
from erp_models.ids.exceptions.company_id_exceptions import SECompanyIdInvalidValue
from erp_models.ids.exceptions.record_id_exceptions import SERecordIdInvalidValue
from erp_models.ids.record_id import RecordId


class TestOpaqueId:
    def test_configuration(self) -> None:
        assert issubclass(OpaqueId, FrozenErpModel)
        assert OpaqueId.INVALID_VALUE is SEOpaqueIdInvalidValue
        assert issubclass(SEOpaqueIdInvalidValue, SEInvalidOpaqueIdException)
        assert not issubclass(SEOpaqueIdInvalidValue, ValueError)

    def test_defaults(self) -> None:
        with pytest.raises(ValidationError):
            OpaqueId()

    def test_full_valid_construction(self) -> None:
        assert OpaqueId(value="C-12").value == "C-12"

    def test_none_becomes_the_default(self) -> None:
        with pytest.raises(SEOpaqueIdInvalidValue):
            OpaqueId(value=None)

    @pytest.mark.parametrize("value", ["", "   ", True, 12, ["a"]])
    def test_rejects_bad_values(self, value: JsonValue) -> None:
        with pytest.raises(SEOpaqueIdInvalidValue):
            OpaqueId(value=value)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            OpaqueId(value="C-12", other="x")

    def test_round_trip(self) -> None:
        original = OpaqueId(value="C-12")
        assert OpaqueId.model_validate(original.model_dump(mode="json")) == original
        assert OpaqueId.model_validate_json(original.model_dump_json()) == original

    def test_the_text_is_stripped(self) -> None:
        assert OpaqueId(value=" C-12 ").value == "C-12"

    def test_ids_with_the_same_value_are_equal_and_hash_alike(self) -> None:
        assert OpaqueId(value="C-12") == OpaqueId(value=" C-12")
        assert hash(OpaqueId(value="C-12")) == hash(OpaqueId(value="C-12"))

    def test_assignment_is_refused(self) -> None:
        instance = OpaqueId(value="C-12")
        with pytest.raises(ValidationError):
            instance.value = "C-13"

    def test_it_is_read_from_a_plain_text(self) -> None:
        assert OpaqueId.model_validate("C-12") == OpaqueId(value="C-12")
        assert OpaqueId.model_validate_json('"C-12"') == OpaqueId(value="C-12")
        assert OpaqueId.model_validate(" C-12 ").value == "C-12"

    def test_it_is_still_read_from_a_mapping(self) -> None:
        assert OpaqueId.model_validate({"value": "C-12"}) == OpaqueId(value="C-12")
        assert OpaqueId.model_validate_json('{"value": "C-12"}') == OpaqueId(value="C-12")

    def test_it_is_read_from_an_instance(self) -> None:
        original = OpaqueId(value="C-12")
        assert OpaqueId.model_validate(original) == original

    def test_it_is_written_as_its_text(self) -> None:
        original = OpaqueId(value="C-12")
        assert original.model_dump() == "C-12"
        assert original.model_dump(mode="json") == "C-12"
        assert original.model_dump_json() == '"C-12"'

    def test_str_gives_the_text(self) -> None:
        assert str(OpaqueId(value="C-12")) == "C-12"

    @pytest.mark.parametrize("value", ["", "   ", True, 12, ["a"], None])
    def test_a_bad_plain_value_is_refused_with_the_exception_of_the_type(self, value: JsonValue) -> None:
        with pytest.raises(SEOpaqueIdInvalidValue):
            OpaqueId.model_validate(value)
        with pytest.raises(SEOpaqueIdInvalidValue):
            OpaqueId.model_validate({"value": value})

    @pytest.mark.parametrize("value", ['""', '"  "', "true", "12", '["a"]'])
    def test_a_bad_json_text_is_refused_with_the_exception_of_the_type(self, value: str) -> None:
        with pytest.raises(SEOpaqueIdInvalidValue):
            OpaqueId.model_validate_json(value)

    def test_a_mapping_with_an_unknown_key_is_refused(self) -> None:
        with pytest.raises(ValidationError):
            OpaqueId.model_validate({"value": "C-12", "other": "x"})

    def test_an_id_of_one_kind_is_refused_where_another_is_expected(self) -> None:
        with pytest.raises(SERecordIdInvalidValue):
            RecordId.model_validate(CompanyId(value="C-12"))
        with pytest.raises(SECompanyIdInvalidValue):
            CompanyId.model_validate(RecordId(value="C-12"))

    def test_ids_of_two_kinds_are_never_equal(self) -> None:
        assert CompanyId(value="C-12") != RecordId(value="C-12")

    @pytest.mark.parametrize("kind", [OpaqueId, CompanyId, RecordId])
    def test_the_json_schema_of_an_id_is_a_string(self, kind: Type[OpaqueId]) -> None:
        assert kind.model_json_schema()["type"] == "string"
        assert kind.model_json_schema(mode="serialization")["type"] == "string"
        assert "$ref" not in kind.model_json_schema()

    @pytest.mark.parametrize("mode", ["validation", "serialization"])
    def test_a_field_typed_with_an_id_has_an_inline_schema_and_the_title_of_a_str(self, mode: str) -> None:
        sample = create_model(  # type: ignore[call-overload]
            "Sample", run_id=(RecordId, ...), other_id=(Optional[RecordId], None)
        )
        schema = sample.model_json_schema(mode=mode)

        assert "$defs" not in schema
        assert "$ref" not in str(schema)
        assert schema["properties"]["run_id"]["type"] == "string"
        assert schema["properties"]["run_id"]["title"] == "Run Id"
        assert {"type": "string"} in schema["properties"]["other_id"]["anyOf"]
        assert schema["properties"]["other_id"]["title"] == "Other Id"

    def test_a_sample_model_reads_and_writes_ids_as_texts(self) -> None:
        sample: Type[BaseModel] = create_model("Sample", run_id=(RecordId, ...))  # type: ignore[call-overload]
        built = sample.model_validate({"run_id": "R-1"})

        assert built.model_dump() == {"run_id": "R-1"}
        assert sample.model_validate({"run_id": {"value": "R-1"}}) == built

    def test_text_of_gives_the_value_of_an_instance_of_the_class(self) -> None:
        assert OpaqueId.text_of(OpaqueId(value="C-12")) == "C-12"
        assert CompanyId.text_of(CompanyId(value="C-12")) == "C-12"

    def test_text_of_gives_what_a_value_mapping_holds(self) -> None:
        assert CompanyId.text_of({"value": "C-12"}) == "C-12"
        assert CompanyId.text_of({"value": 12}) == 12

    @pytest.mark.parametrize("value", ["C-12", 12, True, None, ["a"], {"value": "a", "other": "b"}, {"other": "a"}, {}])
    def test_text_of_returns_anything_else_unchanged(self, value: JsonValue) -> None:
        assert CompanyId.text_of(value) == value

    def test_text_of_returns_an_id_of_another_kind_unchanged(self) -> None:
        other = RecordId(value="C-12")
        assert CompanyId.text_of(other) is other
