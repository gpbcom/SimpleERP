from __future__ import annotations

# First-party imports
from erp_devops.storage.bases.internals.options import RepositoryOptions
from erp_devops.storage.request.internals.enums import RequestStatusRecord
from erp_models.ids.company_id import CompanyId
from erp_models.paging.listing_query import ListingQuery
from erp_models.records.request.notice.enums import NoticeChannel


class RequestStatusListOptions(RepositoryOptions, total=False):
    """The options of ``RequestStatusRepository.list``.

    Attributes:
        record (RequestStatusRecord): The kind of record to list, the status changes of a request when it is left out.
        release (str): The release, for the planned requests.
        after (int): The number the planned requests are above.
        offset (int): How many rows to skip, for the declined requests and the notices.
        limit (int): How many rows at most, for the planned requests, the declined requests and the notices.
        listing (ListingQuery): The company, the view, the filters and the page, for the items of a company.
        company (CompanyId): The company, for the notices and the comments.
        channel (NoticeChannel): The channel, for the notices.
        request (int): The request number, for the webhooks and the comments.
    """

    record: RequestStatusRecord
    release: str
    after: int
    offset: int
    limit: int
    listing: ListingQuery
    company: CompanyId
    channel: NoticeChannel
    request: int
