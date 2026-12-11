from __future__ import annotations

import pytest

from tests.conventions.helpers import ROOT
from tests.conventions.signatures.signature_scanner import SignatureScanner


class TestSignatures:
    @pytest.mark.parametrize(
        "rule",
        ["methods_with_json_dictionaries", "endpoints_with_json_dictionaries", "bases_with_json_dictionaries"],
    )
    def test_the_repository_follows_the_rule(self, rule: str) -> None:
        assert getattr(SignatureScanner(ROOT), rule)() == []
