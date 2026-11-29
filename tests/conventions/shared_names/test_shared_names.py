"""No two classes of one layer share a public method name without a common base class (D576)."""

from __future__ import annotations

from tests.conventions.helpers import ROOT
from tests.conventions.shared_names.shared_name_scanner import SharedNameScanner


class TestSharedNames:
    def test_no_layer_has_unrelated_classes_sharing_a_public_method_name(self) -> None:
        assert SharedNameScanner(ROOT).unrelated_shared_names() == []
