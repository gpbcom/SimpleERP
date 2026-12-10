from __future__ import annotations

from typing import Dict

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.schema.responses.agent.card import A2aAgentCard
from erp_models.schema.responses.agent.exceptions import SEA2aAgentCardInvalidRoot


class TestA2aAgentCard:
    def test_defaults(self) -> None:
        assert A2aAgentCard().root == {}

    def test_full_valid_construction(self) -> None:
        document: Dict[str, JsonValue] = {"a": 1, "b": {"c": [1, "x", None, True]}}
        assert A2aAgentCard(document).root == document

    def test_none_becomes_the_default(self) -> None:
        assert A2aAgentCard(None).root == {}

    @pytest.mark.parametrize("value", [[], "text", 3, True])
    def test_rejects_bad_values(self, value: JsonValue) -> None:
        with pytest.raises(SEA2aAgentCardInvalidRoot):
            A2aAgentCard.model_validate(value)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(SEA2aAgentCardInvalidRoot):
            A2aAgentCard.model_validate({1: "x"})

    def test_is_frozen(self) -> None:
        model = A2aAgentCard({"a": 1})
        with pytest.raises(ValidationError):
            model.root = {}

    def test_round_trip(self) -> None:
        model = A2aAgentCard({"a": 1, "b": {"c": [1, "x", None, True]}})
        assert A2aAgentCard.model_validate(model.model_dump()) == model
        assert A2aAgentCard.model_validate_json(model.model_dump_json()) == model
