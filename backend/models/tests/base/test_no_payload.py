from __future__ import annotations

from typing import Dict

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.base.no_payload import NoPayload


class TestNoPayload:
    def test_it_builds_with_no_argument(self) -> None:
        assert isinstance(NoPayload(), NoPayload)

    def test_it_dumps_to_an_empty_mapping(self) -> None:
        assert NoPayload().model_dump() == {}

    def test_an_empty_mapping_validates_to_an_equal_instance(self) -> None:
        assert NoPayload.model_validate({}) == NoPayload()

    @pytest.mark.parametrize("data", [{"x": 1}, {"name": "a"}])
    def test_an_unknown_key_is_refused(self, data: Dict[str, JsonValue]) -> None:
        with pytest.raises(ValidationError):
            NoPayload.model_validate(data)

    def test_it_is_frozen_and_hashable(self) -> None:
        first, second = NoPayload(), NoPayload()
        assert first == second
        assert hash(first) == hash(second)
        assert len({first, second}) == 1

    def test_it_round_trips_through_json(self) -> None:
        assert NoPayload.model_validate_json(NoPayload().model_dump_json()) == NoPayload()

    def test_it_is_a_frozen_erp_model(self) -> None:
        assert issubclass(NoPayload, FrozenErpModel)
