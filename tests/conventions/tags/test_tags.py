"""Every endpoint of the repository carries one kebab-case tag, named in its AppFactory.TAGS (D586)."""

from __future__ import annotations

import pytest

from tests.conventions.helpers import ROOT
from tests.conventions.tags.tag_scanner import TagScanner


class TestTags:
    @pytest.mark.parametrize(
        "rule",
        ["tags_not_in_kebab_case", "endpoints_without_one_tag", "tags_missing_from_app_tags"],
    )
    def test_the_repository_follows_the_rule(self, rule: str) -> None:
        assert getattr(TagScanner(ROOT), rule)() == []
