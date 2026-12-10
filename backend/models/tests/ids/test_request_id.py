from __future__ import annotations

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.base.opaque_id import OpaqueId
from erp_models.ids.exceptions.request_id_exceptions import SEInvalidRequestIdException, SERequestIdInvalidValue
from erp_models.ids.request_id import RequestId


class TestRequestId:
    def test_defaults(self) -> None:
        with pytest.raises(ValidationError):
            RequestId()  # type: ignore[call-arg]

    def test_full_valid_construction(self) -> None:
        request_id = RequestId(value="  Q-7  ")

        assert request_id.value == "Q-7"
        assert isinstance(request_id, OpaqueId)
        assert RequestId.INVALID_VALUE is SERequestIdInvalidValue

    def test_none_becomes_the_default(self) -> None:
        with pytest.raises(SERequestIdInvalidValue):
            RequestId(value=None)  # type: ignore[arg-type]

    @pytest.mark.parametrize("value", ["", "  ", True, 12, ["C-12"]])
    def test_rejects_bad_values(self, value: JsonValue) -> None:
        with pytest.raises(SERequestIdInvalidValue):
            RequestId(value=value)  # type: ignore[arg-type]

    def test_the_value_exception_is_a_model_exception_and_not_a_value_error(self) -> None:
        assert issubclass(SERequestIdInvalidValue, SEInvalidRequestIdException)
        assert not issubclass(SERequestIdInvalidValue, ValueError)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            RequestId(value="Q-7", other="x")  # type: ignore[call-arg]

    def test_round_trip(self) -> None:
        request_id = RequestId(value="C-12")

        assert request_id.model_dump(mode="json") == "C-12"
        assert request_id.model_dump_json() == '"C-12"'
        assert RequestId.model_validate(request_id.model_dump(mode="json")) == request_id
        assert RequestId.model_validate_json(request_id.model_dump_json()) == request_id

    def test_it_is_read_from_a_plain_text_a_mapping_and_an_instance(self) -> None:
        expected = RequestId(value="C-12")

        assert RequestId.model_validate("C-12") == expected
        assert RequestId.model_validate_json('"C-12"') == expected
        assert RequestId.model_validate({"value": "C-12"}) == expected
        assert RequestId.model_validate_json('{"value": "C-12"}') == expected
        assert RequestId.model_validate(expected) == expected

    @pytest.mark.parametrize("value", ["", "  ", True, 12, ["C-12"]])
    def test_a_bad_plain_or_mapped_value_raises_the_exception_of_the_type(self, value: JsonValue) -> None:
        with pytest.raises(SERequestIdInvalidValue):
            RequestId.model_validate(value)
        with pytest.raises(SERequestIdInvalidValue):
            RequestId.model_validate({"value": value})

    def test_str_gives_the_text_and_the_json_schema_is_a_string(self) -> None:
        assert str(RequestId(value="C-12")) == "C-12"
        assert RequestId.model_json_schema()["type"] == "string"
