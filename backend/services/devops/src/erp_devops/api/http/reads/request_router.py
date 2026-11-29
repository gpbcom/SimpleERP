from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import Dict, Optional

# Third-party imports
from fastapi import APIRouter

# First-party imports
from erp_devops.models.reads.items.request_item import RequestItem
from erp_devops.models.reads.list_page import ListPage
from erp_devops.service.reads.exceptions import SEReadNotFoundError
from erp_devops.service.reads.list_pager import ListPager
from erp_devops.service.reads.request_reader import RequestReader


class RequestRouter:
    """The read routes of the bug or feature requests (S-F25-L01, E-F25-01).

    Attributes:
        reader (RequestReader): Reads the requests.
        logger (Logger): Logger instance.
        router (APIRouter): The router, with ``GET /intake/requests`` and ``GET /intake/requests/{reference}``.

    Notes:
        - The router holds no business rule: the failures are raised by the reader and answered by the problem
          handler.
        - **A security report is answered as private, with no text and no issue** (BR-F25-12).
    """

    def __init__(self, reader: RequestReader, logger: Optional[Logger] = None) -> None:
        """Initialise the router.

        Args:
            reader (RequestReader): Reads the requests.
            logger (Optional[Logger]): Logger instance.
        """
        self.reader = reader
        self.logger = logger if logger else getLogger(__name__)
        self.router = APIRouter()
        self.router.add_api_route("/intake/requests", self.list_requests, methods=["GET"], response_model=ListPage)
        self.router.add_api_route(
            "/intake/requests/{reference}", self.get_request, methods=["GET"], response_model=RequestItem
        )

    ############################
    # Publicly Exposed Methods #
    ############################

    def list_requests(
        self,
        cursor: Optional[str] = None,
        limit: int = ListPager.LIMIT_MAX,
        view: Optional[str] = None,
        company: Optional[str] = None,
        kind: Optional[str] = None,
        state: Optional[str] = None,
    ) -> ListPage:
        """Answer ``GET /intake/requests``.

        Args:
            cursor (Optional[str]): The ``next_cursor`` of the previous page.
            limit (int): The size of the page, 1 to 50.
            view (Optional[str]): The id of the saved view.
            company (Optional[str]): Keep the requests of this company.
            kind (Optional[str]): Keep the requests of this kind.
            state (Optional[str]): Keep the requests in this lifecycle state, such as ``Active``.

        Returns:
            ListPage: One page of requests, with the total and the facets.
        """
        filters: Dict[str, str] = {
            name: value for name, value in (("company", company), ("kind", kind), ("state", state)) if value is not None
        }
        self.logger.debug("Listing the requests with %d filters.", len(filters))
        return self.reader.list_requests(cursor, limit, view, filters)

    def get_request(self, reference: str) -> RequestItem:
        """Answer ``GET /intake/requests/{reference}``.

        Args:
            reference (str): The reference of the intake receipt.

        Returns:
            RequestItem: The request.

        Raises:
            SEReadNotFoundError: When there is no such request.
        """
        item = self.reader.get_request(reference)
        if item is None:
            self.logger.warning("A request that does not exist was asked for.")
            raise SEReadNotFoundError("The request does not exist.")
        return item
