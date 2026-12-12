from __future__ import annotations

import json
from pathlib import Path

import pytest

from erp_devops.service.copy.copy import CopyService
from erp_devops.service.copy.exceptions import SECopyReadRefusedError
from erp_devops.service.factories.copy_refresh_job import CopyRefreshJobFactory
from erp_devops.storage.bases.database import Database
from erp_devops.storage.copy.company_source import CompanySourceRepository
from erp_devops.storage.copy.copy import CopyRepository
from erp_devops.storage.copy.internals.enums import CopyRecord
from erp_models.configuration.copy.copies import CopiesConfig
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.copy.enums import ReadOutcome
from erp_models.schema.responses.copy.enums import CopyState

COMPANY = "C-laptop-seeded"
COMPANY_ID = CompanyId(value=COMPANY)
EMAIL = "jeanne.martin@example.fr"


class TestCopyConstruction:
    """The tests of the copy service built from its configuration and a database."""

    @pytest.fixture
    def config(self, sources: CompanySourceRepository) -> CopiesConfig:
        """Build the copies configuration with the masking catalogue of the service.

        Args:
            sources (CompanySourceRepository): The company sources of the test, which must exist before the copy.

        Returns:
            CopiesConfig: A configuration whose masking catalogue is ``conf/catalogs/masking.yaml``.
        """
        return CopiesConfig(
            masking_catalog_path=Path(__file__).resolve().parents[4] / "conf" / "catalogs" / "masking.yaml",
        )

    def test_the_refresh_factory_is_a_refresh_job_factory(self, config: CopiesConfig, database: Database) -> None:
        """Check that ``refresh_factory`` returns a ``CopyRefreshJobFactory``.

        Args:
            config (CopiesConfig): The copies configuration of the test.
            database (Database): The open database of the test.
        """
        factory = CopyService(config, database).refresh_factory(RecordId(value="R-1"), COMPANY_ID)

        assert isinstance(factory, CopyRefreshJobFactory)

    async def test_a_refreshed_copy_is_served_masked_by_the_built_service(
        self, config: CopiesConfig, database: Database
    ) -> None:
        """Check that a copy refreshed through the factory is ready, and is served with its email masked.

        Args:
            config (CopiesConfig): The copies configuration of the test.
            database (Database): The open database of the test.
        """
        service = CopyService(config, database)
        job = service.refresh_factory(RecordId(value="R-1"), COMPANY_ID).create()
        await job.execute()
        assert job.state == CopyState.READY

        answer = await service.get(RecordId(value="R-1"), "copy_logs", COMPANY_ID)

        assert "INV-42" in json.dumps(answer)
        assert EMAIL not in json.dumps(answer)
        assert (await service.copy_of(RecordId(value="R-1"))).company_id == COMPANY_ID

    async def test_a_run_without_a_copy_is_refused(self, config: CopiesConfig, database: Database) -> None:
        """Check that reading a run that has no copy raises ``SECopyReadRefusedError``.

        Args:
            config (CopiesConfig): The copies configuration of the test.
            database (Database): The open database of the test.
        """
        with pytest.raises(SECopyReadRefusedError):
            await CopyService(config, database).get(RecordId(value="R-none"), "copy_logs", COMPANY_ID)

    async def test_a_refused_read_is_audited_in_the_database(
        self, config: CopiesConfig, database: Database, copies: CopyRepository
    ) -> None:
        """Check that a refused read leaves one read of outcome ``REFUSED`` in the database.

        Args:
            config (CopiesConfig): The copies configuration of the test.
            database (Database): The open database of the test.
            copies (CopyRepository): The copy repository of the test.
        """
        with pytest.raises(SECopyReadRefusedError):
            await CopyService(config, database).get(RecordId(value="R-none"), "copy_logs", COMPANY_ID)

        reads = await copies.list(record=CopyRecord.READ, run_id=RecordId(value="R-none"))
        assert [read.outcome for read in reads] == [ReadOutcome.REFUSED]

    @pytest.mark.parametrize("operation", ["create", "update", "delete", "list"])
    async def test_the_other_operations_are_not_supported(
        self, config: CopiesConfig, database: Database, operation: str
    ) -> None:
        """Check that ``create``, ``update``, ``delete`` and ``list`` each raise ``SEOperationNotSupportedError``.

        Args:
            config (CopiesConfig): The copies configuration of the test.
            database (Database): The open database of the test.
            operation (str): The operation called.
        """
        service = CopyService(config, database)
        arguments = {
            "create": (None,),
            "update": (RecordId(value="R-1"), None),
            "delete": (RecordId(value="R-1"),),
            "list": (None,),
        }[operation]

        with pytest.raises(SEOperationNotSupportedError):
            await getattr(service, operation)(*arguments)
