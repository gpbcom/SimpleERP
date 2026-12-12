from __future__ import annotations

# Standard library imports
from typing import List

# First-party imports
from erp_devops.storage.bases.internals.options import RepositoryOptions
from erp_devops.storage.request.internals.enums import RequestVoteRecord
from erp_models.ids.company_id import CompanyId
from erp_models.paging.listing_query import ListingQuery


class RequestVoteListOptions(RepositoryOptions, total=False):
    """The options of ``RequestVoteRepository.list``.

    Attributes:
        record (RequestVoteRecord): The kind of record to list, where no record means the counted votes of a request.
        requests (List[int]): The request numbers, for their tallies.
        company (CompanyId): The asking company, for the tallies.
        listing (ListingQuery): The company, the view, the filters and the page, for the lines.
    """

    record: RequestVoteRecord
    requests: List[int]
    company: CompanyId
    listing: ListingQuery
