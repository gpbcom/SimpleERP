from __future__ import annotations

# First-party imports
from erp_devops.storage.bases.internals.options import RepositoryOptions
from erp_devops.storage.request.internals.enums import RequestStatusRecord
from erp_models.ids.company_id import CompanyId
from erp_models.paging.listing_query import ListingQuery
from erp_models.records.request.notice.enums import NoticeChannel


class RequestStatusReadOptions(RepositoryOptions, total=False):
    """The options of ``RequestStatusRepository.read``.

    Attributes:
        for_update (bool): Whether to lock the row of the status until the transaction ends.
        record (RequestStatusRecord): The kind of record to read, the current status when it is left out.
        listing (ListingQuery): The company and the filters, for the counts of a company.
        request (int): The request number, for the rating, the offer choice and the offer notice.
        company (CompanyId): The company, for the notice count, the rating, the offer choice and the offer notice.
        channel (NoticeChannel): The channel, for the notice count.
    """

    for_update: bool
    record: RequestStatusRecord
    listing: ListingQuery
    request: int
    company: CompanyId
    channel: NoticeChannel
