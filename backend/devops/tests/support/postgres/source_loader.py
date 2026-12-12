from __future__ import annotations

import json
from pathlib import Path
from typing import ClassVar, List

from common_storage_lib.adapters.source.copy.company_source.company_source import CompanySourceAdapter
from common_storage_lib.database.statements import Statements
from erp_devops.storage.bases.database import Database
from erp_models.configuration.platform.database import DatabaseConfig
from erp_models.ids.company_id import CompanyId
from erp_models.records.copy.company.source import CompanySource


class SourceLoader:
    """Load company sources into the company source tables with the loader's user, as the loader does.

    Attributes:
        LOADER_PASSWORD_KEY (str): The secret store entry that holds the loader's password.
    """

    LOADER_PASSWORD_KEY: ClassVar[str] = "database/loader-password"

    def __init__(self, config: DatabaseConfig, secrets_dir: Path) -> None:
        """Keep the database that the sources are loaded into, seen as the loader's user.

        Args:
            config (DatabaseConfig): The configuration of the database of the test.
            secrets_dir (Path): The folder of the password files, which holds the loader's.
        """
        self.config = config.model_copy(
            update={"service_user": config.loader_user, "service_password_key": self.LOADER_PASSWORD_KEY}
        )
        self.secrets_dir = secrets_dir

    async def add(self, sources: List[CompanySource]) -> None:
        """Add the rows of each source through its adapter, keyed by the ``company_id`` the source holds.

        Args:
            sources (List[CompanySource]): The sources to load.

        Notes:
            - One ``Statements.add`` call per source writes its rows, one statement per table.
        """
        database = Database(self.config, self.secrets_dir)
        await database.open()
        try:
            statements = Statements(database)
            for source in sources:
                adapter = CompanySourceAdapter(company_id=CompanyId(value=str(source.root["company_id"])))
                async with database.transaction():
                    await statements.add(adapter.to_rows(source))
        finally:
            await database.close()

    async def load(self, files: List[Path]) -> None:
        """Read the JSON files of the fixtures and add one source per file.

        Args:
            files (List[Path]): The JSON files of the fixtures.
        """
        await self.add([CompanySource.model_validate(json.loads(path.read_text(encoding="utf-8"))) for path in files])
