from __future__ import annotations

from typing import Dict

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.schema.responses.agent.exceptions import SEToolInputSchemaInvalidRoot
from erp_models.schema.responses.agent.input_schema import ToolInputSchema


class TestToolInputSchema:
    def test_defaults(self) -> None:
        assert ToolInputSchema().root == {}

    def test_full_valid_construction(self) -> None:
        document: Dict[str, JsonValue] = {"a": 1, "b": {"c": [1, "x", None, True]}}
        assert ToolInputSchema(document).root == document

    def test_none_becomes_the_default(self) -> None:
        assert ToolInputSchema(None).root == {}

    @pytest.mark.parametrize("value", [[], "text", 3, True])
    def test_rejects_bad_values(self, value: JsonValue) -> None:
        with pytest.raises(SEToolInputSchemaInvalidRoot):
            ToolInputSchema.model_validate(value)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(SEToolInputSchemaInvalidRoot):
            ToolInputSchema.model_validate({1: "x"})

    def test_is_frozen(self) -> None:
        model = ToolInputSchema({"a": 1})
        with pytest.raises(ValidationError):
            model.root = {}

    def test_round_trip(self) -> None:
        model = ToolInputSchema({"a": 1, "b": {"c": [1, "x", None, True]}})
        assert ToolInputSchema.model_validate(model.model_dump()) == model
        assert ToolInputSchema.model_validate_json(model.model_dump_json()) == model
