from __future__ import annotations

from typing import List, Union

from common_storage_lib.database.exceptions import SEDatabaseRefusedError
from erp_devops.storage.request.status import RequestStatusRepository
from erp_models.records.request.comment import RequestComment
from erp_models.records.request.notice.notice import RequestNotice
from erp_models.records.request.offer.choice import RequestOfferChoice
from erp_models.records.request.rating import RequestRating
from erp_models.records.request.status import RequestStatus
from erp_models.records.request.webhook.webhook import RequestWebhook


class FailingNoticeRepository(RequestStatusRepository):
    """A status repository whose notice writes are always refused by the database."""

    async def create(
        self,
        payload: Union[
            RequestStatus,
            RequestNotice,
            List[RequestNotice],
            RequestWebhook,
            List[RequestWebhook],
            RequestComment,
            RequestRating,
            RequestOfferChoice,
        ],
    ) -> Union[
        RequestStatus,
        RequestNotice,
        List[RequestNotice],
        RequestWebhook,
        List[RequestWebhook],
        RequestComment,
        RequestRating,
        RequestOfferChoice,
    ]:
        """Refuse to store notices and delegate every other record.

        Args:
            payload (Union[RequestStatus, RequestNotice, List[RequestNotice], ...]): The record to store.

        Returns:
            Union[RequestStatus, RequestNotice, List[RequestNotice], ...]: The stored record, for anything but notices.

        Raises:
            SEDatabaseRefusedError: When the payload is a notice or a list of notices.
        """
        if isinstance(payload, RequestNotice) or (
            isinstance(payload, list) and payload and all(isinstance(item, RequestNotice) for item in payload)
        ):
            raise SEDatabaseRefusedError("The notice is refused by the test.")
        return await super().create(payload)
