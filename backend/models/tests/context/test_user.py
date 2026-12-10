from __future__ import annotations

from typing import Dict, Union

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.context.exceptions.user_context_exceptions import (
    SEUserContextInvalidCompanyId,
    SEUserContextInvalidUserId,
)
from erp_models.context.user import UserContext
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.ids.user_id import UserId


class TestUserContext:
    def test_defaults(self) -> None:
        with pytest.raises(ValidationError):
            UserContext.model_validate({})
        with pytest.raises(ValidationError):
            UserContext.model_validate({"user_id": "U-1"})
        with pytest.raises(ValidationError):
            UserContext.model_validate({"company_id": CompanyId(value="C-12")})

    def test_full_valid_construction(self) -> None:
        context = UserContext(user_id="  U-1 ", company_id=CompanyId(value="C-12"))
        assert context.user_id == UserId(value="U-1")
        assert context.company_id == CompanyId(value="C-12")

    def test_none_becomes_the_default(self) -> None:
        assert all(field.is_required() for field in UserContext.model_fields.values())

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("user_id", "", SEUserContextInvalidUserId),
            ("user_id", "   ", SEUserContextInvalidUserId),
            ("user_id", None, SEUserContextInvalidUserId),
            ("user_id", 42, SEUserContextInvalidUserId),
            ("user_id", True, SEUserContextInvalidUserId),
            ("company_id", None, SEUserContextInvalidCompanyId),
            ("company_id", 42, SEUserContextInvalidCompanyId),
            ("company_id", True, SEUserContextInvalidCompanyId),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: type[Exception]) -> None:
        data: Dict[str, JsonValue] = {"user_id": "U-1", "company_id": {"value": "C-12"}}
        data[name] = value
        with pytest.raises(error):
            UserContext.model_validate(data)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            UserContext.model_validate({"user_id": "U-1", "company_id": {"value": "C-12"}, "unknown": 1})

    def test_round_trip(self) -> None:
        context = UserContext(user_id="U-1", company_id=CompanyId(value="C-12"))
        assert UserContext.model_validate(context.model_dump()) == context
        assert UserContext.model_validate_json(context.model_dump_json()) == context

    def test_assignment_is_refused_because_the_model_is_frozen(self) -> None:
        context = UserContext(user_id="U-1", company_id=CompanyId(value="C-12"))
        with pytest.raises(ValidationError):
            context.user_id = "U-2"

    @pytest.mark.parametrize("value", ["U-1", {"value": "U-1"}, UserId(value="U-1")])
    def test_the_user_id_is_read_from_a_text_a_mapping_or_an_instance(self, value: Union[JsonValue, UserId]) -> None:
        context = UserContext.model_validate({"user_id": value, "company_id": "C-12"})

        assert isinstance(context.user_id, UserId)
        assert context.user_id == UserId(value="U-1")
        assert context.company_id == CompanyId(value="C-12")

    def test_the_ids_are_written_as_their_text(self) -> None:
        context = UserContext(user_id="U-1", company_id=CompanyId(value="C-12"))

        assert context.model_dump(mode="json") == {"user_id": "U-1", "company_id": "C-12"}
        assert context.model_dump_json() == '{"user_id":"U-1","company_id":"C-12"}'

    def test_an_id_of_another_kind_is_refused(self) -> None:
        with pytest.raises(SEUserContextInvalidUserId):
            UserContext.model_validate({"user_id": RecordId(value="U-1"), "company_id": "C-12"})
        with pytest.raises(SEUserContextInvalidCompanyId):
            UserContext.model_validate({"user_id": "U-1", "company_id": UserId(value="C-12")})
