from __future__ import annotations

# First-party imports
from erp_devops.storage.bases.internals.options import RepositoryOptions
from erp_devops.storage.request.internals.enums import RequestRecord
from erp_models.ids.company_id import CompanyId
from erp_models.paging.listing_query import ListingQuery


class RequestReadOptions(RepositoryOptions, total=False):
    """The options of ``RequestRepository.read``.

    Attributes:
        record (RequestRecord): The kind of record to read, where no key means the main record.
        listing (ListingQuery): The filters of the counts to read.
        request (int): The number of the ticket whose reported request is read.
        company (CompanyId): The company that reported the request.
    """

    record: RequestRecord
    listing: ListingQuery
    request: int
    company: CompanyId
