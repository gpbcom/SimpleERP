from __future__ import annotations

from erp_entities.storage.internals.options import RepositoryOptions


class TestRepositoryOptions:
    """Tests of the options every repository operation accepts."""

    def test_the_options_are_a_typed_dictionary_that_is_not_total(self) -> None:
        """Check that ``RepositoryOptions`` is a ``TypedDict`` with ``__total__`` false.

        Returns:
            None: Nothing.

        Raises:
            AssertionError: If it is total or not a typed dictionary.
        """
        assert RepositoryOptions.__total__ is False
        assert issubclass(RepositoryOptions, dict)

    def test_the_options_have_no_key(self) -> None:
        """Check that ``RepositoryOptions`` declares no key.

        Returns:
            None: Nothing.

        Raises:
            AssertionError: If a key is declared.
        """
        assert RepositoryOptions.__annotations__ == {}
        assert RepositoryOptions() == {}
