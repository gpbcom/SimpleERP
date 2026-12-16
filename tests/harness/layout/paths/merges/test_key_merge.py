from __future__ import annotations

# Standard library imports
from typing import Dict, List

# Third-party imports
import pytest

# First-party imports
from erp_harness.layout.paths.merges.key_merge import KeyMerge


class TestKeyMerge:
    """Tests of the merge of two versions of an ordered list of named entries."""

    def _entries(self, names: str) -> Dict[str, str]:
        """Return entries named by one letter.

        Args:
            names (str): Their names, in order, an upper-case one being the changed version of the entry.

        Returns:
            Dict[str, str]: The entries, by name in lower case.
        """
        return {name.lower(): name for name in names}

    @pytest.mark.parametrize(
        ("base", "ours", "theirs", "expected"),
        [
            ("az", "abz", "acz", "acbz"),
            ("az", "baz", "az", "baz"),
            ("abz", "az", "abcz", "acz"),
            ("ab", "Ab", "aB", "AB"),
            ("ab", "aB", "aB", "aB"),
        ],
        ids=["both-added", "added-first", "one-removed", "each-changed-one", "same-change"],
    )
    def test_the_entries_of_both_versions_are_kept_in_order(
        self, base: str, ours: str, theirs: str, expected: str
    ) -> None:
        """Check which entries are kept, and where.

        Args:
            base (str): The entries both started from.
            ours (str): The ticket's entries.
            theirs (str): The entries of ``develop``.
            expected (str): The merged entries.
        """
        merged = KeyMerge().merged(*(self._entries(names) for names in (base, ours, theirs)))
        assert merged == self._entries(expected)
        assert list(merged or {}) == list(self._entries(expected))

    def test_an_entry_both_changed_goes_to_the_given_merge(self) -> None:
        """Check that an entry both changed is merged by the given method, and left to a person without one."""
        sides: List[Dict[str, str]] = [{"a": "1"}, {"a": "2"}, {"a": "3"}]
        assert KeyMerge().merged(*sides) is None
        assert KeyMerge().merged(*sides, both=lambda before, mine, other: before + mine + other) == {"a": "123"}

    def test_an_entry_one_changed_and_the_other_removed_is_left_to_a_person(self) -> None:
        """Check that such an entry is never given to the method, which asks for three versions."""
        assert KeyMerge().merged({"a": "1"}, {"a": "2"}, {}, both=lambda before, mine, other: mine) is None
