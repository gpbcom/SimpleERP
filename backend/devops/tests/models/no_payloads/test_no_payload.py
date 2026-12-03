from __future__ import annotations

from typing import Dict

import pytest
from pydantic import JsonValue, ValidationError

from erp_devops.models.no_payloads.no_payload import NoPayload


class TestNoPayload:
    def test_defaults(self) -> None:
        assert NoPayload.model_fields == {}

    def test_full_valid_construction(self) -> None:
        assert NoPayload() == NoPayload()

    def test_it_is_frozen(self) -> None:
        payload = NoPayload()
        with pytest.raises(ValidationError):
            payload.extra = 1  # type: ignore[attr-defined]

    @pytest.mark.parametrize("fields", [{"x": 1}, {"name": "a", "other": None}])
    def test_rejects_unknown_keys(self, fields: Dict[str, JsonValue]) -> None:
        with pytest.raises(ValidationError):
            NoPayload(**fields)

    def test_round_trip(self) -> None:
        payload = NoPayload()
        assert payload.model_dump() == {}
        assert NoPayload.model_validate(payload.model_dump()) == payload
        assert NoPayload.model_validate_json(payload.model_dump_json()) == payload
