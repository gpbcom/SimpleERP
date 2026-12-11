from __future__ import annotations

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.base.opaque_id import OpaqueId
from erp_models.ids.company_id import CompanyId
from erp_models.ids.exceptions.company_id_exceptions import (
    SECompanyIdInvalidValue,
    SEInvalidCompanyIdException,
)
from erp_models.ids.record_id import RecordId


class TestCompanyId:
    """The tests of ``CompanyId``."""

    def test_defaults(self) -> None:
        """Check that a company id cannot be built without a value, because it has no default."""
        with pytest.raises(ValidationError):
            CompanyId()  # type: ignore[call-arg]

    def test_full_valid_construction(self) -> None:
        """Check that the value is stripped, the id is an ``OpaqueId`` and it names ``SECompanyIdInvalidValue``."""
        company_id = CompanyId(value="  C-12  ")

        assert company_id.value == "C-12"
        assert isinstance(company_id, OpaqueId)
        assert CompanyId.INVALID_VALUE is SECompanyIdInvalidValue

    def test_none_becomes_the_default(self) -> None:
        """Check that a ``None`` value is refused with ``SECompanyIdInvalidValue``, because the value has no default."""
        with pytest.raises(SECompanyIdInvalidValue):
            CompanyId(value=None)  # type: ignore[arg-type]

    @pytest.mark.parametrize("value", ["", "  ", True, 12, ["C-12"]])
    def test_rejects_bad_values(self, value: JsonValue) -> None:
        """Check that a blank text, a boolean, a number or a list raises ``SECompanyIdInvalidValue``.

        Args:
            value (JsonValue): The bad value.
        """
        with pytest.raises(SECompanyIdInvalidValue):
            CompanyId(value=value)  # type: ignore[arg-type]

    def test_a_value_of_128_characters_passes_and_of_129_is_refused(self) -> None:
        """Check that a value of 128 characters is accepted, the maximum is 128 and 129 characters are refused."""
        assert len(CompanyId(value="c" * 128).value) == 128
        assert CompanyId.VALUE_MAX == 128
        with pytest.raises(SECompanyIdInvalidValue):
            CompanyId(value="c" * 129)

    def test_the_value_exception_is_a_model_exception_and_not_a_value_error(self) -> None:
        """Check that the value exception belongs to the model family and is not a ``ValueError``."""
        assert issubclass(SECompanyIdInvalidValue, SEInvalidCompanyIdException)
        assert not issubclass(SECompanyIdInvalidValue, ValueError)

    def test_rejects_unknown_keys(self) -> None:
        """Check that an unknown key is refused."""
        with pytest.raises(ValidationError):
            CompanyId(value="C-12", other="x")  # type: ignore[call-arg]

    def test_round_trip(self) -> None:
        """Check that the id is written as its bare text and rebuilt equal from its dictionary and from its JSON."""
        company_id = CompanyId(value="C-12")

        assert company_id.model_dump(mode="json") == "C-12"
        assert company_id.model_dump_json() == '"C-12"'
        assert CompanyId.model_validate(company_id.model_dump(mode="json")) == company_id
        assert CompanyId.model_validate_json(company_id.model_dump_json()) == company_id

    def test_a_company_id_never_equals_a_record_id_of_the_same_text(self) -> None:
        """Check that a company id is not equal to a record id with the same text."""
        assert CompanyId(value="C-12") != RecordId(value="C-12")

    def test_two_company_ids_with_the_same_text_are_equal_and_hash_alike(self) -> None:
        """Check that two company ids with the same text are equal and have the same hash."""
        first = CompanyId(value="C-12")
        second = CompanyId(value="C-12")

        assert first == second
        assert hash(first) == hash(second)

    @pytest.mark.parametrize("text", ["C-12", "c-12", "COMPANY_9", "0042"])
    def test_the_text_is_kept_as_given(self, text: str) -> None:
        """Check that the case and the digits of the text are kept as given.

        Args:
            text (str): The text of the id.
        """
        assert CompanyId(value=text).value == text

    def test_assignment_is_refused(self) -> None:
        """Check that assigning the value of the frozen id raises a validation error."""
        company_id = CompanyId(value="C-12")

        with pytest.raises(ValidationError):
            company_id.value = "C-13"  # type: ignore[misc]

    def test_it_is_read_from_a_plain_text_a_mapping_and_an_instance(self) -> None:
        """Check that an id is read equal from a plain text, a JSON text, a mapping and an instance."""
        expected = CompanyId(value="C-12")

        assert CompanyId.model_validate("C-12") == expected
        assert CompanyId.model_validate_json('"C-12"') == expected
        assert CompanyId.model_validate({"value": "C-12"}) == expected
        assert CompanyId.model_validate_json('{"value": "C-12"}') == expected
        assert CompanyId.model_validate(expected) == expected

    @pytest.mark.parametrize("value", ["", "  ", True, 12, ["C-12"]])
    def test_a_bad_plain_or_mapped_value_raises_the_exception_of_the_type(self, value: JsonValue) -> None:
        """Check that a bad value raises ``SECompanyIdInvalidValue``, given plain or in a mapping.

        Args:
            value (JsonValue): The bad value.
        """
        with pytest.raises(SECompanyIdInvalidValue):
            CompanyId.model_validate(value)
        with pytest.raises(SECompanyIdInvalidValue):
            CompanyId.model_validate({"value": value})

    def test_str_gives_the_text_and_the_json_schema_is_a_string(self) -> None:
        """Check that ``str`` gives the text of the id and that its JSON schema is a string."""
        assert str(CompanyId(value="C-12")) == "C-12"
        assert CompanyId.model_json_schema()["type"] == "string"
