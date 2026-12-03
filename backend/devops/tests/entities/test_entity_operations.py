from __future__ import annotations

import pytest

from erp_devops.entities.entity_operations import EntityOperations
from erp_devops.entities.repositories.base import BaseRepository
from erp_devops.entities.services.base import BaseService


class TestEntityOperations:
    @pytest.mark.parametrize("base", [BaseService, BaseRepository])
    def test_each_base_derives_from_the_shared_parent(self, base: type) -> None:
        assert issubclass(base, EntityOperations)

    @pytest.mark.parametrize("method", ["create", "update", "delete", "list"])
    def test_the_shared_operations_are_abstract_in_the_parent(self, method: str) -> None:
        assert method in EntityOperations.__abstractmethods__

    @pytest.mark.parametrize("base", [BaseService, BaseRepository])
    def test_the_bases_do_not_redeclare_the_shared_operations(self, base: type) -> None:
        for method in ["create", "update", "delete", "list", "_unsupported"]:
            assert method not in vars(base)
