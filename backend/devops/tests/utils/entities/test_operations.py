from __future__ import annotations

from typing import List

import pytest

from erp_devops.service.bases.base import BaseService
from erp_devops.storage.bases.base import BaseRepository
from erp_devops.utils.entities.operations import EntityOperations


class TestEntityOperations:
    """Tests of ``EntityOperations``, the shared parent of the service and repository bases."""

    @pytest.mark.parametrize("base", [BaseService, BaseRepository])
    def test_each_base_derives_from_the_shared_parent(self, base: type) -> None:
        """Check that each base class derives from ``EntityOperations``.

        Args:
            base (type): The base class of the services or of the repositories.
        """
        assert issubclass(base, EntityOperations)

    @pytest.mark.parametrize("method", ["create", "update", "delete", "list"])
    def test_the_shared_operations_are_abstract_in_the_parent(self, method: str) -> None:
        """Check that each shared operation is abstract in ``EntityOperations``.

        Args:
            method (str): The name of the operation.
        """
        assert method in EntityOperations.__abstractmethods__

    @pytest.mark.parametrize(
        ("base", "methods"),
        [
            (BaseService, ["create", "update", "delete", "list", "_unsupported"]),
            (BaseRepository, ["_unsupported"]),
        ],
    )
    def test_the_bases_do_not_redeclare_the_shared_operations(self, base: type, methods: List[str]) -> None:
        """Check that a base class does not declare a shared helper or operation again.

        Args:
            base (type): The base class of the services or of the repositories.
            methods (List[str]): The names the base must leave to ``EntityOperations``.

        Notes:
            - The repository base redeclares the four operations, to add the repository options to their signature.
        """
        for method in methods:
            assert method not in vars(base)
