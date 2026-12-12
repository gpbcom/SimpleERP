from __future__ import annotations

from typing import ClassVar, List

import pytest

from tests.conventions.helpers import ROOT
from tests.conventions.repository_options.repository_option_scanner import RepositoryOptionScanner


class TestRepositoryOptions:
    """Check that the repositories of the repository follow D602.

    Attributes:
        RULES (ClassVar[List[str]]): The four rules of the scanner.
    """

    RULES: ClassVar[List[str]] = ["extra_public_methods", "untyped_options", "stray_option_types", "internals_imports"]

    @pytest.mark.parametrize("rule", RULES)
    def test_the_repository_follows_the_rule(self, rule: str) -> None:
        """Check that the real repository has no offender of the rule.

        Args:
            rule (str): The scanner method.
        """
        assert getattr(RepositoryOptionScanner(ROOT), rule)() == []
