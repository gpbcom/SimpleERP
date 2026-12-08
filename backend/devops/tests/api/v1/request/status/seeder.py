from __future__ import annotations

import asyncio
from pathlib import Path

from erp_devops.storage.request.request import RequestRepository
from tests.api.v1.helpers import a_record


class RequestStatusSeeder:
    def __init__(self, records_dir: Path) -> None:
        self.repository = RequestRepository(records_dir)

    def __call__(self, submission_id: str, ticket: int, company: str = "Acme") -> None:
        asyncio.run(self.repository.create(a_record(submission_id, company=company, ticket=ticket)))
