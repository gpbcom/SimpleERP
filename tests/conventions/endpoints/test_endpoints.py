"""The repository's endpoints are async, and carry their OpenAPI description then a form feed (D576)."""

from __future__ import annotations

import pytest

from tests.conventions.endpoints.endpoint_scanner import EndpointScanner
from tests.conventions.helpers import ROOT


class TestEndpoints:
    @pytest.mark.parametrize(
        "rule",
        ["sync_endpoints", "endpoint_docstrings_without_form_feed", "form_feeds_outside_endpoints"],
    )
    def test_the_repository_follows_the_rule(self, rule: str) -> None:
        assert getattr(EndpointScanner(ROOT), rule)() == []
