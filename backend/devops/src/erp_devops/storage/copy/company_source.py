from __future__ import annotations

# Standard library imports
import asyncio
import json
from logging import Logger, getLogger
from pathlib import Path
from typing import Dict, List, Optional

# Third-party imports
from pydantic import JsonValue

# First-party imports
from erp_devops.storage.bases.base import BaseRepository
from erp_devops.storage.copy.exceptions import SECompanySourceNotFoundError, SECompanySourceUnreadableError
from erp_models.base.no_payload import NoPayload
from erp_models.records.copy.company.source import CompanySource


class CompanySourceRepository(BaseRepository[CompanySource, str, NoPayload, NoPayload, NoPayload]):
    """Read the live data of a company, the source of its masked copy (D442, BR-F25-04).

    Attributes:
        source_dir (Path): The folder holding ``<company_id>.json`` for each company, the live data.
        logger (Logger): Logger instance.

    Notes:
        - The entity is the company source: the JSON object of one company, as it is in its file.
        - ``read`` gives it back by company id, and raises when the company has no file.
        - ``create``, ``update``, ``delete`` and ``list`` raise ``SEOperationNotSupportedError``: the live data is
          not this service's to write, and the companies are not listed.
        - **The live data is read-only: this class never writes in ``source_dir``.**
        - The blocking file work of ``read`` runs through ``asyncio.to_thread``, in a sync helper.
        - **No value of a company is ever logged**, only the company id.
    """

    def __init__(self, source_dir: Path, logger: Optional[Logger] = None) -> None:
        """Initialise the repository.

        Args:
            source_dir (Path): The folder holding one live-data file per company.
            logger (Optional[Logger]): Logger instance.
        """
        self.source_dir = source_dir
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _load(self, company_id: str) -> Dict[str, JsonValue]:
        """Read the JSON object of a company's live file, blocking.

        Args:
            company_id (str): The company.

        Returns:
            Dict[str, JsonValue]: The file's content.

        Raises:
            SECompanySourceNotFoundError: When the company has no file.
            SECompanySourceUnreadableError: When the file is not a JSON object.
        """
        path = self.source_dir / f"{company_id}.json"
        if Path(company_id).name != company_id or not path.is_file():
            self.logger.error("No source file for company %s.", company_id)
            raise SECompanySourceNotFoundError(f"No source file for company {company_id!r}.")
        try:
            content = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as error:
            self.logger.error("Cannot read the source of company %s: %s.", company_id, type(error).__name__)
            raise SECompanySourceUnreadableError(f"Cannot read the source of company {company_id!r}.") from error
        if not isinstance(content, dict):
            self.logger.error("The source of company %s is not a JSON object.", company_id)
            raise SECompanySourceUnreadableError(f"The source of company {company_id!r} is not a JSON object.")
        self.logger.info("Read the source file of company %s.", company_id)
        return content

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: NoPayload) -> CompanySource:
        """Refuse: the live data is read-only.

        Args:
            payload (NoPayload): Nothing.

        Returns:
            CompanySource: Never returned, the call always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("create")

    async def read(self, key: str) -> Optional[CompanySource]:
        """Read the live data of a company.

        Args:
            key (str): The company.

        Returns:
            Optional[CompanySource]: The company's data, never ``None`` since a missing file raises.

        Raises:
            SECompanySourceNotFoundError: When the company has no file.
            SECompanySourceUnreadableError: When the file is not a JSON object.
        """
        content = await asyncio.to_thread(self._load, key)
        self.logger.debug("Read the live data of company %s.", key)
        return CompanySource(content)

    async def update(self, key: str, change: NoPayload) -> CompanySource:
        """Refuse: the live data is read-only.

        Args:
            key (str): The company.
            change (NoPayload): Nothing.

        Returns:
            CompanySource: Never returned, the call always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("update")

    async def delete(self, key: str) -> None:
        """Refuse: the live data is read-only.

        Args:
            key (str): The company.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("delete")

    async def list(self, query: NoPayload) -> List[CompanySource]:
        """Refuse: the companies are not listed.

        Args:
            query (NoPayload): Nothing.

        Returns:
            List[CompanySource]: Never returned, the call always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("list")
