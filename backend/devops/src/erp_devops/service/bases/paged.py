from __future__ import annotations

# Standard library imports
import base64
import binascii
import re
from collections.abc import Hashable
from logging import Logger, getLogger
from typing import ClassVar, Dict, List, Optional, Tuple

# Third-party imports
from pydantic import JsonValue

# First-party imports
from erp_devops.service.bases.base import BaseService
from erp_devops.service.exceptions import (
    SEReadInvalidCursorError,
    SEReadInvalidLimitError,
    SEReadInvalidViewError,
    SEReadNoViewError,
)
from erp_models.paging.list_page.list_page import ListPage
from erp_models.schema.requests.github.read.enums import ReadView


class PagedService[ResourceT, KeyT: Hashable, CreateT, ChangeT, QueryT](
    BaseService[ResourceT, KeyT, CreateT, ChangeT, QueryT]
):
    """The abstract generic base of a service that lists its entities page by page, with an opaque cursor.

    Attributes:
        LIMIT_MIN (int): The smallest page size.
        LIMIT_MAX (int): The largest page size.
        CURSOR_PREFIX (str): What starts the text a cursor encodes.
        CURSOR_PATTERN (re.Pattern[str]): The shape of the text a cursor encodes.
        VIEWS (Tuple[ReadView, ...]): The saved views of the list, the first being the default, set by the subclass.
        FACETS (Tuple[str, ...]): The facets of the list, which are also its filters, set by the subclass.
        logger (Logger): Logger instance, set by the subclass.

    Notes:
        - A cursor is the base64 of the offset of the next row, so it is opaque to the caller.
        - **No cursor value is logged.**
    """

    LIMIT_MIN: ClassVar[int] = 1
    LIMIT_MAX: ClassVar[int] = 50
    CURSOR_PREFIX: ClassVar[str] = "o"
    CURSOR_PATTERN: ClassVar[re.Pattern[str]] = re.compile(r"o[0-9]{1,9}")
    VIEWS: ClassVar[Tuple[ReadView, ...]] = ()
    FACETS: ClassVar[Tuple[str, ...]] = ()

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Initialise the base.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _page(
        self,
        rows: List[Dict[str, JsonValue]],
        total: int,
        offset: int,
        limit: int,
        facets: Optional[Dict[str, Dict[str, int]]] = None,
    ) -> ListPage:
        """Build a page from the rows of a window.

        Args:
            rows (List[Dict[str, JsonValue]]): The rows of the page.
            total (int): How many rows match, whatever the page.
            offset (int): The offset of the first row of the page.
            limit (int): The size of the page.
            facets (Optional[Dict[str, Dict[str, int]]]): The facet counts, or ``None`` for none.

        Returns:
            ListPage: The rows, the cursor of the next page when there is one, the total and the facets.
        """
        end = offset + limit
        self.logger.debug("Built a page of %d rows out of %d.", len(rows), total)
        return ListPage(
            items=rows,
            next_cursor=self._encode(end) if end < total else None,
            total=total,
            facets=facets if facets else {},
        )

    def _view_of(self, view: Optional[str]) -> ReadView:
        """Read the saved view asked for.

        Args:
            view (Optional[str]): The id of the view, or ``None`` for the default.

        Returns:
            ReadView: The view.

        Raises:
            SEReadNoViewError: When the service sets no saved view.
            SEReadInvalidViewError: When the list does not name the view.
        """
        if not self.VIEWS:
            self.logger.error("The list names no saved view.")
            raise SEReadNoViewError(
                "Invalid views: none. "  # noqa: E501
                "Must name at least one saved view."
            )
        if view is None:
            return self.VIEWS[0]
        for candidate in self.VIEWS:
            if candidate.value == view:
                self.logger.debug("Read the view %s.", candidate.value)
                return candidate
        self.logger.error("A view the list does not name was asked for.")
        raise SEReadInvalidViewError(
            "Invalid view. "  # noqa: E501
            "Must be one of the views the list names."
        )

    def _facets(self, rows: List[Dict[str, JsonValue]]) -> Dict[str, Dict[str, int]]:
        """Count, for each facet, how many rows hold each value.

        Args:
            rows (List[Dict[str, JsonValue]]): The rows that match the filters.

        Returns:
            Dict[str, Dict[str, int]]: The counts, with every facet present even when empty.
        """
        facets: Dict[str, Dict[str, int]] = {field: {} for field in self.FACETS}
        for row in rows:
            for field in self.FACETS:
                value = str(row.get(field))
                facets[field][value] = facets[field].get(value, 0) + 1
        self.logger.debug("Counted %d facets on %d rows.", len(facets), len(rows))
        return facets

    def _filtered_page(
        self, rows: List[Dict[str, JsonValue]], filters: Dict[str, str], offset: int, limit: int
    ) -> ListPage:
        """Filter the rows, count the facets and cut one page.

        Args:
            rows (List[Dict[str, JsonValue]]): Every row of the view, in order.
            filters (Dict[str, str]): The value each filtered field must hold.
            offset (int): The offset of the first row of the page.
            limit (int): The size of the page.

        Returns:
            ListPage: The page, with the total and the facets of the filtered rows.
        """
        matching = [row for row in rows if all(row.get(name) == value for name, value in filters.items())]
        page = self._page(matching[offset : offset + limit], len(matching), offset, limit, self._facets(matching))
        self.logger.info("Cut a page of %d rows out of %d.", len(page.items), page.total)
        return page

    def _check_limit(self, limit: int) -> None:
        """Check the size of the page asked for.

        Args:
            limit (int): The size of the page.

        Raises:
            SEReadInvalidLimitError: When it is not between ``LIMIT_MIN`` and ``LIMIT_MAX``.
        """
        if isinstance(limit, bool) or not self.LIMIT_MIN <= limit <= self.LIMIT_MAX:
            self.logger.error("A page size outside %d to %d was asked for.", self.LIMIT_MIN, self.LIMIT_MAX)
            raise SEReadInvalidLimitError(
                f"Invalid limit: {limit!r}. "  # noqa: E501
                f"Must be in [{self.LIMIT_MIN}, {self.LIMIT_MAX}]."
            )

    def _encode(self, offset: int) -> str:
        """Encode the offset of the next row as a cursor.

        Args:
            offset (int): The offset.

        Returns:
            str: The opaque cursor.
        """
        return base64.urlsafe_b64encode(f"{self.CURSOR_PREFIX}{offset}".encode("ascii")).decode("ascii")

    def _offset_of(self, cursor: Optional[str]) -> int:
        """Decode a cursor the service gave.

        Args:
            cursor (Optional[str]): The cursor, or ``None`` for the first page.

        Returns:
            int: The offset of the first row of the page.

        Raises:
            SEReadInvalidCursorError: When the cursor is not one this service encodes.
        """
        if cursor is None:
            return 0
        try:
            text = base64.b64decode(cursor.encode("ascii"), altchars=b"-_", validate=True).decode("ascii")
        except (ValueError, binascii.Error) as error:
            self.logger.error("A cursor the service did not give was sent (%s).", type(error).__name__)
            raise SEReadInvalidCursorError(
                "Invalid cursor. "  # noqa: E501
                "Must be the next_cursor of a previous page."
            ) from error
        if not self.CURSOR_PATTERN.fullmatch(text):
            self.logger.error("A cursor the service did not give was sent.")
            raise SEReadInvalidCursorError(
                "Invalid cursor. "  # noqa: E501
                "Must be the next_cursor of a previous page."
            )
        return int(text[len(self.CURSOR_PREFIX) :])
