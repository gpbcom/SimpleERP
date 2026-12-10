from __future__ import annotations

import pytest

from erp_devops.service.request.vote import RequestVoteService
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.company_id import CompanyId


class TestUnsupportedOperations:
    async def test_updating_a_vote_is_refused(self, service: RequestVoteService) -> None:
        with pytest.raises(SEOperationNotSupportedError):
            await service.update((101, CompanyId(value="Beta SA")), NoPayload())
