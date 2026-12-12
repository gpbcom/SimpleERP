from __future__ import annotations

from typing import List

from common_storage_lib.database.exceptions import SEDatabaseRefusedError
from erp_devops.storage.request.status import RequestStatusRepository
from erp_models.records.request.notice.notice import RequestNotice


class FailingNoticeRepository(RequestStatusRepository):
    """A status repository whose notice writes are always refused by the database."""

    async def create_notice(self, notice: RequestNotice) -> RequestNotice:
        """Refuse to store one notice.

        Args:
            notice (RequestNotice): The notice to store.

        Returns:
            RequestNotice: Never, since the call always raises.

        Raises:
            SEDatabaseRefusedError: Always.
        """
        raise SEDatabaseRefusedError("The notice is refused by the test.")

    async def create_notices(self, notices: List[RequestNotice]) -> List[RequestNotice]:
        """Refuse to store several notices.

        Args:
            notices (List[RequestNotice]): The notices to store.

        Returns:
            List[RequestNotice]: Never, since the call always raises.

        Raises:
            SEDatabaseRefusedError: Always.
        """
        raise SEDatabaseRefusedError("The notices are refused by the test.")
