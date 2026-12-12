from __future__ import annotations

from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.configuration.platform.database_choice import DatabaseChoice
from erp_models.configuration.platform.exceptions import (
    SEDatabaseChoiceInvalidHost,
    SEDatabaseChoiceInvalidName,
    SEInvalidDatabaseChoiceException,
    SEInvalidDatabaseConfigException,
)


class TestDatabaseChoice:
    """The tests of ``DatabaseChoice``."""

    def test_defaults(self) -> None:
        """Check that the default choice is the ``devops`` database with no host."""
        choice = DatabaseChoice()
        assert choice.name == "devops"
        assert choice.host is None

    def test_the_model_is_strict_frozen_and_validates_its_defaults(self) -> None:
        """Check that the model forbids extra keys, validates its defaults and is frozen."""
        assert DatabaseChoice.model_config["extra"] == "forbid"
        assert DatabaseChoice.model_config["validate_default"] is True
        assert DatabaseChoice.model_config["frozen"] is True

    def test_full_valid_construction(self) -> None:
        """Check that both fields are kept when both are given."""
        choice = DatabaseChoice(name="outbox", host="db.internal")
        assert choice.name == "outbox"
        assert choice.host == "db.internal"

    @pytest.mark.parametrize("name", ["name", "host"])
    def test_none_becomes_the_default(self, name: str) -> None:
        """Check that giving ``None`` for a field gives its default.

        Args:
            name (str): The name of the field.
        """
        values: Dict[str, JsonValue] = {name: None}
        assert getattr(DatabaseChoice(**values), name) == getattr(DatabaseChoice(), name)

    @pytest.mark.parametrize("name", ["name", "host"])
    def test_a_text_is_stripped(self, name: str) -> None:
        """Check that the spaces and line breaks around a text field are removed.

        Args:
            name (str): The name of the field.
        """
        values: Dict[str, JsonValue] = {name: "  value \n"}
        assert getattr(DatabaseChoice(**values), name) == "value"

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("name", "", SEDatabaseChoiceInvalidName),
            ("name", "   ", SEDatabaseChoiceInvalidName),
            ("name", 12, SEDatabaseChoiceInvalidName),
            ("name", True, SEDatabaseChoiceInvalidName),
            ("name", ["devops"], SEDatabaseChoiceInvalidName),
            ("host", "", SEDatabaseChoiceInvalidHost),
            ("host", "   ", SEDatabaseChoiceInvalidHost),
            ("host", 12, SEDatabaseChoiceInvalidHost),
            ("host", True, SEDatabaseChoiceInvalidHost),
            ("host", ["db"], SEDatabaseChoiceInvalidHost),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        """Check that a bad value raises the exception of its field, which belongs to the family of the model.

        Args:
            name (str): The name of the field.
            value (JsonValue): The bad value.
            error (Type[Exception]): The exception expected.
        """
        values: Dict[str, JsonValue] = {name: value}
        with pytest.raises(error) as raised:
            DatabaseChoice(**values)
        assert isinstance(raised.value, SEInvalidDatabaseChoiceException)

    @pytest.mark.parametrize("error", [SEDatabaseChoiceInvalidHost, SEDatabaseChoiceInvalidName])
    def test_the_field_exceptions_subclass_the_base(self, error: Type[Exception]) -> None:
        """Check that each field exception is a subclass of the model base exception.

        Args:
            error (Type[Exception]): The exception expected.
        """
        assert issubclass(error, SEInvalidDatabaseChoiceException)

    def test_the_base_exception_shares_the_base_of_the_database_config(self) -> None:
        """Check that the model base exception and that of ``DatabaseConfig`` have the same direct base class."""
        assert SEInvalidDatabaseChoiceException.__bases__ == SEInvalidDatabaseConfigException.__bases__

    @pytest.mark.parametrize("key", ["port", "owner_user", "unknown"])
    def test_rejects_unknown_keys(self, key: str) -> None:
        """Check that a key that is not a field is refused.

        Args:
            key (str): The key to give.
        """
        values: Dict[str, JsonValue] = {key: 1}
        with pytest.raises(ValidationError):
            DatabaseChoice(**values)

    def test_assigning_an_attribute_is_refused(self) -> None:
        """Check that assigning an attribute of the frozen choice raises a validation error."""
        choice = DatabaseChoice()
        with pytest.raises(ValidationError):
            choice.name = "outbox"  # type: ignore[misc]

    def test_round_trip(self) -> None:
        """Check that the choice is rebuilt equal from its dictionary and from its JSON."""
        choice = DatabaseChoice(name="outbox", host="db")
        assert DatabaseChoice.model_validate(choice.model_dump()) == choice
        assert DatabaseChoice.model_validate_json(choice.model_dump_json()) == choice
