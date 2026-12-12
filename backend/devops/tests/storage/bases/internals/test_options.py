from __future__ import annotations

from erp_devops.storage.bases.internals.options import RepositoryOptions


class TestRepositoryOptions:
    """The options of every operation of the devops repository base."""

    def test_the_options_are_not_total(self) -> None:
        """Check that ``RepositoryOptions`` is a ``TypedDict`` that is not total.

        Returns:
            None: Nothing.
        """
        assert RepositoryOptions.__total__ is False

    def test_the_options_hold_no_key(self) -> None:
        """Check that ``RepositoryOptions`` declares no key.

        Returns:
            None: Nothing.
        """
        assert RepositoryOptions.__annotations__ == {}
        assert RepositoryOptions() == {}
