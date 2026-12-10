from __future__ import annotations

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.base.opaque_id import OpaqueId
from erp_models.ids.exceptions.user_id_exceptions import SEInvalidUserIdException, SEUserIdInvalidValue
from erp_models.ids.user_id import UserId


class TestUserId:
    def test_defaults(self) -> None:
        with pytest.raises(ValidationError):
            UserId()  # type: ignore[call-arg]

    def test_full_valid_construction(self) -> None:
        user_id = UserId(value="  U-7  ")

        assert user_id.value == "U-7"
        assert isinstance(user_id, OpaqueId)
        assert UserId.INVALID_VALUE is SEUserIdInvalidValue

    def test_none_becomes_the_default(self) -> None:
        with pytest.raises(SEUserIdInvalidValue):
            UserId(value=None)  # type: ignore[arg-type]

    @pytest.mark.parametrize("value", ["", "  ", True, 12, ["C-12"]])
    def test_rejects_bad_values(self, value: JsonValue) -> None:
        with pytest.raises(SEUserIdInvalidValue):
            UserId(value=value)  # type: ignore[arg-type]

    def test_the_value_exception_is_a_model_exception_and_not_a_value_error(self) -> None:
        assert issubclass(SEUserIdInvalidValue, SEInvalidUserIdException)
        assert not issubclass(SEUserIdInvalidValue, ValueError)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            UserId(value="U-7", other="x")  # type: ignore[call-arg]

    def test_round_trip(self) -> None:
        user_id = UserId(value="C-12")

        assert user_id.model_dump(mode="json") == "C-12"
        assert user_id.model_dump_json() == '"C-12"'
        assert UserId.model_validate(user_id.model_dump(mode="json")) == user_id
        assert UserId.model_validate_json(user_id.model_dump_json()) == user_id

    def test_it_is_read_from_a_plain_text_a_mapping_and_an_instance(self) -> None:
        expected = UserId(value="C-12")

        assert UserId.model_validate("C-12") == expected
        assert UserId.model_validate_json('"C-12"') == expected
        assert UserId.model_validate({"value": "C-12"}) == expected
        assert UserId.model_validate_json('{"value": "C-12"}') == expected
        assert UserId.model_validate(expected) == expected

    @pytest.mark.parametrize("value", ["", "  ", True, 12, ["C-12"]])
    def test_a_bad_plain_or_mapped_value_raises_the_exception_of_the_type(self, value: JsonValue) -> None:
        with pytest.raises(SEUserIdInvalidValue):
            UserId.model_validate(value)
        with pytest.raises(SEUserIdInvalidValue):
            UserId.model_validate({"value": value})

    def test_str_gives_the_text_and_the_json_schema_is_a_string(self) -> None:
        assert str(UserId(value="C-12")) == "C-12"
        assert UserId.model_json_schema()["type"] == "string"
