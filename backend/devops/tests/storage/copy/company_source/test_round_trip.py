from __future__ import annotations

from pathlib import Path
from typing import Dict, List

import pytest
from pydantic import JsonValue

from erp_devops.storage.copy.company_source import CompanySourceRepository
from erp_models.configuration.platform.database import DatabaseConfig
from erp_models.ids.company_id import CompanyId
from erp_models.records.copy.company.source import CompanySource
from tests.support.postgres.source_loader import SourceLoader


class TestCompanySourceRoundTrip:
    """The tests of the sources the loader adds through its adapter, and the repository reads back.

    Attributes:
        DOCUMENTS (List[Dict[str, JsonValue]]): Documents with an empty list, an empty object, a null and no sector.
    """

    DOCUMENTS: List[Dict[str, JsonValue]] = [
        {"company_id": "C-empty-list", "country": "FR", "sectors": ["SC03"], "records": {"customers": []}},
        {"company_id": "C-empty-object", "country": "FR", "sectors": ["SC03"], "records": {"settings": {}}},
        {"company_id": "C-null", "country": "FR", "sectors": ["SC03"], "records": {"note": None}},
        {"company_id": "C-no-sector", "country": None, "sectors": None, "records": {"count": 3}},
        {"company_id": "C-two-sectors", "country": "DE", "sectors": ["SC03", "SC09"], "records": {"flag": True}},
        {
            "company_id": "C-nested",
            "country": "FR",
            "sectors": ["SC03"],
            "records": {"orders": [{"id": "O-1", "lines": [], "meta": {}, "comment": None, "total": 12.5}]},
        },
    ]

    @pytest.mark.parametrize("document", DOCUMENTS, ids=[str(item["company_id"]) for item in DOCUMENTS])
    async def test_a_source_added_by_the_loader_is_read_back_unchanged(
        self,
        database_config: DatabaseConfig,
        secrets_dir: Path,
        sources: CompanySourceRepository,
        document: Dict[str, JsonValue],
    ) -> None:
        """Check that a source with an empty list, an empty object, a null or no sector reads back equal.

        Args:
            database_config (DatabaseConfig): The database of the test.
            secrets_dir (Path): The folder of the password files.
            sources (CompanySourceRepository): The repository of the company sources.
            document (Dict[str, JsonValue]): The document the loader adds.
        """
        await SourceLoader(database_config, secrets_dir).add([CompanySource.model_validate(document)])

        read = await sources.read(CompanyId(value=str(document["company_id"])))

        assert read is not None
        assert read.root == document

    async def test_several_sources_added_together_keep_their_own_rows(
        self, database_config: DatabaseConfig, secrets_dir: Path, sources: CompanySourceRepository
    ) -> None:
        """Check that two sources added one after the other each read back with their own data.

        Args:
            database_config (DatabaseConfig): The database of the test.
            secrets_dir (Path): The folder of the password files.
            sources (CompanySourceRepository): The repository of the company sources.
        """
        loader = SourceLoader(database_config, secrets_dir)
        await loader.add([CompanySource.model_validate(item) for item in self.DOCUMENTS[:2]])

        first = await sources.read(CompanyId(value="C-empty-list"))
        second = await sources.read(CompanyId(value="C-empty-object"))

        assert [first.root if first else None, second.root if second else None] == self.DOCUMENTS[:2]
