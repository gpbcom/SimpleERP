"""Every endpoint of the repository returns a Pydantic model of erp_models (D587)."""

from __future__ import annotations

import pytest

from tests.conventions.helpers import ROOT
from tests.conventions.responses.response_scanner import ResponseScanner


class TestResponses:
    @pytest.mark.parametrize(
        "rule",
        ["endpoints_not_returning_a_model", "endpoints_building_a_response", "none_returns_without_no_content"],
    )
    def test_the_repository_follows_the_rule(self, rule: str) -> None:
        assert getattr(ResponseScanner(ROOT), rule)() == []
