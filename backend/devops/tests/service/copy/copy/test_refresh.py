from __future__ import annotations

from pathlib import Path
from typing import List

import pytest

from erp_devops.service.copy.copy import CopyService
from erp_devops.service.copy.exceptions import SECopyReadRefusedError
from erp_devops.service.factories.copy_refresh_job import CopyRefreshJobFactory
from erp_devops.storage.bases.database import Database
from erp_devops.storage.copy.company_source import CompanySourceRepository
from erp_models.configuration.copy.copies import CopiesConfig
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.schema.responses.copy.enums import CopyState


class TestCopyServiceRefresh:
    """The tests of the refresh of a copy through ``CopyService``."""

    @pytest.fixture
    def config(self, sources: CompanySourceRepository) -> CopiesConfig:
        """Build the copies configuration with the masking catalogue of the service.

        Args:
            sources (CompanySourceRepository): The company sources of the test, which must exist before the copy.

        Returns:
            CopiesConfig: A configuration whose masking catalogue is ``conf/catalogs/masking.yaml``.
        """
        catalog = Path(__file__).resolve().parents[4] / "conf" / "catalogs" / "masking.yaml"
        return CopiesConfig(masking_catalog_path=catalog)

    def test_the_refresh_factory_is_a_refresh_job_factory(self, config: CopiesConfig, database: Database) -> None:
        """Check that ``refresh_factory`` returns a ``CopyRefreshJobFactory``.

        Args:
            config (CopiesConfig): The copies configuration of the test.
            database (Database): The open database of the test.
        """
        factory = CopyService(config, database).refresh_factory(
            RecordId(value="R-1"), CompanyId(value="C-laptop-seeded")
        )
        assert isinstance(factory, CopyRefreshJobFactory)

    async def test_a_refresh_is_readable_through_the_service(
        self, config: CopiesConfig, database: Database, personal_values: List[str]
    ) -> None:
        """Check that a refreshed copy is ready and that its logs hold none of the personal values.

        Args:
            config (CopiesConfig): The copies configuration of the test.
            database (Database): The open database of the test.
            personal_values (List[str]): The personal values of the seeded company.
        """
        services = CopyService(config, database)
        job = services.refresh_factory(RecordId(value="R-1"), CompanyId(value="C-laptop-seeded")).create()
        await job.execute()
        assert job.state == CopyState.READY
        answer = await services.get(RecordId(value="R-1"), "copy_logs", CompanyId(value="C-laptop-seeded"))
        text = str(answer)
        for value in personal_values:
            assert value not in text

    async def test_a_health_company_is_held_and_unreadable(self, config: CopiesConfig, database: Database) -> None:
        """Check that the copy of a health company is held for a person, and that reading it is refused.

        Args:
            config (CopiesConfig): The copies configuration of the test.
            database (Database): The open database of the test.
        """
        services = CopyService(config, database)
        job = services.refresh_factory(RecordId(value="R-2"), CompanyId(value="C-laptop-health")).create()
        await job.execute()
        assert job.state == CopyState.HELD_FOR_PERSON
        with pytest.raises(SECopyReadRefusedError):
            await services.get(RecordId(value="R-2"), "copy_logs", CompanyId(value="C-laptop-health"))
