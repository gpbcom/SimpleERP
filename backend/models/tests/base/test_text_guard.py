from __future__ import annotations

from typing import Dict, List, Type

import pytest
from pydantic import Field, JsonValue, create_model

from erp_models.base.erp_model import ErpModel
from erp_models.base.exceptions import SEInvalidTextGuardException, SETextGuardNulCharacter
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.base.text_guard import TextGuard


class TestTextGuard:
    """The tests of the guard that refuses the NUL character in a text.

    Attributes:
        NUL (str): The NUL character.
    """

    NUL = chr(0)

    def sample(self, base: Type[ErpModel]) -> Type[ErpModel]:
        """Build a model of the given base with one free-form ``payload`` field.

        Args:
            base (Type[ErpModel]): The base class of the model.

        Returns:
            The model class.
        """
        return create_model(
            "SampleModel",
            __base__=base,
            payload=(JsonValue, Field(default=None, description="A free document.")),
        )

    @pytest.mark.parametrize(
        "value",
        [
            "a" + NUL + "b",
            ["fine", ["deep" + NUL]],
            {"key" + NUL: "value"},
            {"key": "value" + NUL},
            {"outer": {"inner": [{"k": "v" + NUL}]}},
            {"outer": [{"k" + NUL: 1}]},
        ],
    )
    def test_a_nul_character_is_refused_wherever_it_is(self, value: JsonValue) -> None:
        """Check that a NUL character is refused in a text, a list, a key or a value, at any depth.

        Args:
            value (JsonValue): The document that holds a NUL character.
        """
        with pytest.raises(SETextGuardNulCharacter):
            TextGuard.refuse_nul(value)

    @pytest.mark.parametrize(
        "value",
        ["ab", ["fine", ["deep"]], {"key": "value"}, {"outer": {"inner": [{"k": "v"}]}}, 12, 1.5, True, None, [], {}],
    )
    def test_the_same_input_without_it_passes_unchanged(self, value: JsonValue) -> None:
        """Check that a document without a NUL character is returned equal to the one given.

        Args:
            value (JsonValue): The document without a NUL character.
        """
        assert TextGuard.refuse_nul(value) == value

    def test_the_returned_value_is_the_one_given(self) -> None:
        """Check that the guard returns the very object it was given."""
        document = {"a": ["b"]}

        assert TextGuard.refuse_nul(document) is document

    def test_any_other_object_passes(self) -> None:
        """Check that an object that is no JSON value is returned as it is."""
        marker = object()

        assert TextGuard.refuse_nul(marker) is marker  # type: ignore[arg-type]

    def test_the_exception_belongs_to_the_model_family_and_never_quotes_the_text(self) -> None:
        """Check that the refusal is in the family of the text guard and its message does not quote the text."""
        assert issubclass(SETextGuardNulCharacter, SEInvalidTextGuardException)
        with pytest.raises(SETextGuardNulCharacter) as caught:
            TextGuard.refuse_nul("secret-text" + self.NUL)
        assert "secret-text" not in str(caught.value)

    @pytest.mark.parametrize("base", [ErpModel, FrozenErpModel])
    @pytest.mark.parametrize("payload", ["a" + NUL, ["x", ["y" + NUL]], {"k" + NUL: 1}, {"k": {"n": "v" + NUL}}])
    def test_a_model_refuses_a_nul_character_in_its_input(self, base: Type[ErpModel], payload: JsonValue) -> None:
        """Check that a model of either base refuses a payload that holds a NUL character.

        Args:
            base (Type[ErpModel]): The base class of the model.
            payload (JsonValue): The payload with a NUL character.
        """
        with pytest.raises(SETextGuardNulCharacter):
            self.sample(base)(payload=payload)

    @pytest.mark.parametrize("base", [ErpModel, FrozenErpModel])
    def test_a_model_accepts_the_same_input_without_it(self, base: Type[ErpModel]) -> None:
        """Check that a model of either base keeps a payload without a NUL character.

        Args:
            base (Type[ErpModel]): The base class of the model.
        """
        payload: Dict[str, List[str]] = {"k": ["v"]}

        assert self.sample(base)(payload=payload).payload == payload  # type: ignore[attr-defined]
