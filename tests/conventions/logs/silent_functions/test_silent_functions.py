from __future__ import annotations

from tests.conventions.helpers import ROOT
from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner


class TestSilentFunctions:
    def test_no_function_of_the_repository_is_silent(self) -> None:
        assert SilentFunctionScanner(ROOT).breaches() == []
