from __future__ import annotations

import inspect
from typing import Type

import pytest

from erp_devops.storage.bases.base import BaseRepository
from erp_devops.storage.copy.company_source import CompanySourceRepository
from erp_devops.storage.github.user.ticket.ticket import UserTicketRepository
from erp_devops.storage.github.vulnerability.vulnerability import VulnerabilityRepository
from erp_devops.storage.platform.configuration import ConfigurationRepository


class TestSubclassSignatures:
    """The devops repositories that take no option keep ``None`` defaults on ``read`` and ``list``."""

    @pytest.mark.parametrize(
        "repository",
        [CompanySourceRepository, UserTicketRepository, VulnerabilityRepository, ConfigurationRepository],
    )
    def test_a_read_key_and_a_list_query_default_to_none(self, repository: Type[BaseRepository]) -> None:
        """Check that ``read``'s ``key`` and ``list``'s ``query`` default to ``None``.

        Args:
            repository (Type[BaseRepository]): The repository class.

        Returns:
            None: Nothing.
        """
        assert inspect.signature(repository.read).parameters["key"].default is None
        assert inspect.signature(repository.list).parameters["query"].default is None
