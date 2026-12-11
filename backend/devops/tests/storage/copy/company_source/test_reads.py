from __future__ import annotations

import pytest

from erp_devops.storage.copy.company_source import CompanySourceRepository
from erp_devops.storage.copy.exceptions import (
    SECompanySourceNotFoundError,
    SECompanySourceStorageError,
    SECompanySourceUnreadableError,
)
from erp_models.ids.company_id import CompanyId


class TestReads:
    """The tests of the reads of the company sources."""

    def test_the_errors_are_company_source_storage_errors(self) -> None:
        """Check that the not found and unreadable errors are kinds of company source storage error."""
        assert issubclass(SECompanySourceNotFoundError, SECompanySourceStorageError)
        assert issubclass(SECompanySourceUnreadableError, SECompanySourceStorageError)

    async def test_the_source_of_the_seeded_company_has_all_its_data(self, sources: CompanySourceRepository) -> None:
        """Check that the source of the seeded company holds its identifier, country, sector, records and two logs.
        Args:
            sources (CompanySourceRepository): The repository of the company sources.
        """
        content = await sources.read(CompanyId(value="C-laptop-seeded"))

        assert content is not None
        assert content.root["company_id"] == "C-laptop-seeded"
        assert content.root["country"] == "FR"
        assert content.root["sectors"] == ["SC03"]
        assert "records" in content.root
        assert len(content.root["logs"]) == 2

    async def test_the_source_of_a_company_with_unknown_sectors_has_no_sectors(
        self, sources: CompanySourceRepository
    ) -> None:
        """Check that the source of a company whose sectors are unknown has no ``sectors`` entry.
        Args:
            sources (CompanySourceRepository): The repository of the company sources.
        """
        content = await sources.read(CompanyId(value="C-laptop-unknown"))

        assert content is not None
        assert content.root.get("sectors") is None

    async def test_the_source_of_a_health_practice_lists_its_sector(self, sources: CompanySourceRepository) -> None:
        """Check that the source of a health practice lists the sector ``SC09``.
        Args:
            sources (CompanySourceRepository): The repository of the company sources.
        """
        content = await sources.read(CompanyId(value="C-laptop-health"))

        assert content is not None
        assert content.root["sectors"] == ["SC09"]

    async def test_reading_twice_gives_the_same_source(self, sources: CompanySourceRepository) -> None:
        """Check that two reads of one company give equal sources.
        Args:
            sources (CompanySourceRepository): The repository of the company sources.
        """
        first = await sources.read(CompanyId(value="C-laptop-seeded"))

        assert await sources.read(CompanyId(value="C-laptop-seeded")) == first

    @pytest.mark.parametrize("company_id", ["C-nobody", "C-laptop-seede"])
    async def test_a_company_without_a_source_is_not_found(
        self, sources: CompanySourceRepository, company_id: str
    ) -> None:
        """Check that a company with no source, or a near miss of one, raises the not found error.

        Args:
            sources (CompanySourceRepository): The repository of the company sources.
            company_id (str): The identifier of the company that is read.
        """
        with pytest.raises(SECompanySourceNotFoundError):
            await sources.read(CompanyId(value=company_id))
