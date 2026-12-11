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
    """The tests of ``RefreshRequest``."""

    def test_defaults(self) -> None:
        """Check that an empty mapping is refused, because the run and the company have no default."""
        with pytest.raises(ValidationError):
            RefreshRequest.model_validate({})

    def test_full_valid_construction(self) -> None:
        """Check that the run id and the company id are read as a ``RecordId`` and a ``CompanyId``."""
        request = RefreshRequest.model_validate({"run_id": "run-1", "company_id": "C-laptop-seeded"})
        assert (request.run_id, request.company_id) == (RecordId(value="run-1"), CompanyId(value="C-laptop-seeded"))

    def test_strings_are_stripped(self) -> None:
        """Check that the spaces around the run id and the company id are removed."""
        request = RefreshRequest.model_validate({"run_id": "  run-1 ", "company_id": " C-1  "})
        assert (request.run_id, request.company_id) == (RecordId(value="run-1"), CompanyId(value="C-1"))

    def test_none_becomes_the_default(self) -> None:
        """Check that a ``None`` run id is refused with ``SERefreshRequestInvalidRunId``, because it has no default."""
        with pytest.raises(SERefreshRequestInvalidRunId):
            RefreshRequest.model_validate({"run_id": None, "company_id": "C-1"})

    @pytest.mark.parametrize("value", ["", "   ", None, 1, True, 1.5, ["run-1"], {"run": 1}])
    def test_rejects_bad_values(self, value: JsonValue) -> None:
        """Check that a blank text, ``None``, a number, a boolean, a list or a mapping is refused for both ids.

        Args:
            value (JsonValue): The bad value.
        """
        with pytest.raises(SERefreshRequestInvalidRunId):
            RefreshRequest.model_validate({"run_id": value, "company_id": "C-1"})
        with pytest.raises(SERefreshRequestInvalidCompanyId):
            RefreshRequest.model_validate({"run_id": "run-1", "company_id": value})

    def test_a_run_id_of_128_characters_passes_and_of_129_is_refused(self) -> None:
        """Check that the maximum run id length is 128, that 128 characters are accepted and that 129 are refused."""
        assert RefreshRequest.RUN_ID_MAX == 128
        assert len(RefreshRequest(run_id="r" * 128, company_id="C-1").run_id.value) == 128
        with pytest.raises(SERefreshRequestInvalidRunId):
            RefreshRequest.model_validate({"run_id": "r" * 129, "company_id": "C-1"})

    def test_a_company_id_of_128_characters_passes_and_of_129_is_refused(self) -> None:
        """Check that a company id of 128 characters is accepted and one of 129 is refused."""
        assert len(RefreshRequest(run_id="run-1", company_id="c" * 128).company_id.value) == 128
        with pytest.raises(SERefreshRequestInvalidCompanyId):
            RefreshRequest.model_validate({"run_id": "run-1", "company_id": "c" * 129})

    def test_the_field_errors_belong_to_the_model_exception_family(self) -> None:
        """Check that both field exceptions are subclasses of the model base exception."""
        assert issubclass(SERefreshRequestInvalidRunId, SEInvalidRefreshRequestException)
        assert issubclass(SERefreshRequestInvalidCompanyId, SEInvalidRefreshRequestException)

    def test_rejects_unknown_keys(self) -> None:
        """Check that an unknown key is refused."""
        with pytest.raises(ValidationError):
            RefreshRequest.model_validate({"run_id": "run-1", "company_id": "C-1", "extra": 1})

    def test_round_trip(self) -> None:
        """Check that the request is rebuilt equal from its JSON dictionary and from its JSON."""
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
        """Check that an id is built as the right id class from a text, a mapping and an instance.

        Args:
            field (str): The name of the id field.
            kind (Type[OpaqueId]): The id class of the field.
        """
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
        """Check that an id is written as its bare text in a dictionary and in JSON, and read back equal.

        Args:
            field (str): The name of the id field.
            kind (Type[OpaqueId]): The id class of the field.
        """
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
        """Check that an id of the other kind is refused with the exception of the field.

        Args:
            field (str): The name of the id field.
            kind (Type[OpaqueId]): The id class of the field.
            error (Type[Exception]): The exception expected.
        """
        other = RecordId if kind is CompanyId else CompanyId
        with pytest.raises(error):
            RefreshRequest.model_validate(
                {**{"run_id": "run-1", "company_id": "C-1"}, field: other(value=self.sample_ids()[field])}
            )

    def sample_ids(self) -> Dict[str, str]:
        """Give the texts of the two ids used by the tests.

        Returns:
            The run id and the company id texts, by field name.
        """
        return {"run_id": "run-7", "company_id": "C-7"}
