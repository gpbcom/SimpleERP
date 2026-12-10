from __future__ import annotations

from typing import Dict

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.outputs.contract.document import OpenApiDocument
from erp_models.outputs.contract.exceptions import SEOpenApiDocumentInvalidRoot


class TestOpenApiDocument:
    def test_defaults(self) -> None:
        assert OpenApiDocument().root == {}

    def test_full_valid_construction(self) -> None:
        document: Dict[str, JsonValue] = {"a": 1, "b": {"c": [1, "x", None, True]}}
        assert OpenApiDocument(document).root == document

    def test_none_becomes_the_default(self) -> None:
        assert OpenApiDocument(None).root == {}

    @pytest.mark.parametrize("value", [[], "text", 3, True])
    def test_rejects_bad_values(self, value: JsonValue) -> None:
        with pytest.raises(SEOpenApiDocumentInvalidRoot):
            OpenApiDocument.model_validate(value)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(SEOpenApiDocumentInvalidRoot):
            OpenApiDocument.model_validate({1: "x"})

    def test_is_frozen(self) -> None:
        model = OpenApiDocument({"a": 1})
        with pytest.raises(ValidationError):
            model.root = {}

    def test_round_trip(self) -> None:
        model = OpenApiDocument({"a": 1, "b": {"c": [1, "x", None, True]}})
        assert OpenApiDocument.model_validate(model.model_dump()) == model
        assert OpenApiDocument.model_validate_json(model.model_dump_json()) == model
