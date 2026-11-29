from __future__ import annotations

# Standard library imports
import base64
import binascii
import re
from logging import Logger, getLogger
from typing import ClassVar, Dict, List, Optional, Tuple

# Third-party imports
from pydantic import JsonValue

# First-party imports
from erp_devops.models.reads.enums import ReadView
from erp_devops.models.reads.list_page import ListPage
from erp_devops.service.reads.exceptions import (
    SEReadInvalidCursorError,
    SEReadInvalidLimitError,
    SEReadInvalidViewError,
)


class ListPager:
    """Check the parameters of a list and cut its rows into pages (S-F25-L01 to S-F25-L03).

    Attributes:
        LIMIT_MIN (int): The smallest page size.
        LIMIT_MAX (int): The server page size, the largest page the list pages show.
        CURSOR_PREFIX (str): What starts the text a cursor encodes.
        CURSOR_PATTERN (re.Pattern[str]): The shape of the text a cursor encodes.
        logger (Logger): Logger instance.

    Notes:
        - A cursor is the base64 of the offset of the next row, so it is opaque to the caller and the service
          rebuilds nothing from it but a number.
        - **No view, cursor or filter value is logged**: a filter may quote a company.
    """

    LIMIT_MIN: ClassVar[int] = 1
    LIMIT_MAX: ClassVar[int] = 50
    CURSOR_PREFIX: ClassVar[str] = "o"
    CURSOR_PATTERN: ClassVar[re.Pattern[str]] = re.compile(r"o[0-9]{1,9}")

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Initialise the pager.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _facets(self, rows: List[Dict[str, JsonValue]], facet_fields: Tuple[str, ...]) -> Dict[str, Dict[str, int]]:
        """Count, for each facet, how many rows hold each value.

        Args:
            rows (List[Dict[str, JsonValue]]): The rows that match the filters.
            facet_fields (Tuple[str, ...]): The fields that are facets.

        Returns:
            Dict[str, Dict[str, int]]: The counts, with every facet present even when empty.
        """
        facets: Dict[str, Dict[str, int]] = {field: {} for field in facet_fields}
        for row in rows:
            for field in facet_fields:
                value = str(row.get(field))
                facets[field][value] = facets[field].get(value, 0) + 1
        return facets

    ############################
    # Publicly Exposed Methods #
    ############################

    def view_of(self, view: Optional[str], allowed: Tuple[ReadView, ...]) -> ReadView:
        """Read the saved view asked for.

        Args:
            view (Optional[str]): The id of the view, or ``None`` for the first one the list names.
            allowed (Tuple[ReadView, ...]): The views the list names, the first being the default.

        Returns:
            ReadView: The view.

        Raises:
            SEReadInvalidViewError: When the list does not name the view.
        """
        if view is None:
            return allowed[0]
        for candidate in allowed:
            if candidate.value == view:
                self.logger.debug("Read the view %s.", candidate.value)
                return candidate
        self.logger.error("A view the list does not name was asked for.")
        raise SEReadInvalidViewError(
            "Invalid view. "  # noqa: E501
            "Must be one of the views the list names."
        )

    def check_limit(self, limit: int) -> None:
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

    def encode(self, offset: int) -> str:
        """Encode the offset of the next row as a cursor.

        Args:
            offset (int): The offset.

        Returns:
            str: The opaque cursor.
        """
        return base64.urlsafe_b64encode(f"{self.CURSOR_PREFIX}{offset}".encode("ascii")).decode("ascii")

    def offset_of(self, cursor: Optional[str]) -> int:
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

    def page(
        self,
        rows: List[Dict[str, JsonValue]],
        filters: Dict[str, str],
        facet_fields: Tuple[str, ...],
        offset: int,
        limit: int,
    ) -> ListPage:
        """Filter the rows, count the facets and cut one page.

        Args:
            rows (List[Dict[str, JsonValue]]): Every row of the view, in order.
            filters (Dict[str, str]): The value each filtered field must hold.
            facet_fields (Tuple[str, ...]): The fields that are facets.
            offset (int): The offset of the first row of the page.
            limit (int): The size of the page.

        Returns:
            ListPage: The page, with the total and the facets of the filtered rows.
        """
        matching = [row for row in rows if all(row.get(name) == value for name, value in filters.items())]
        end = offset + limit
        page = ListPage(
            items=matching[offset:end],
            next_cursor=self.encode(end) if end < len(matching) else None,
            total=len(matching),
            facets=self._facets(matching, facet_fields),
        )
        self.logger.info("Cut a page of %d rows out of %d.", len(page.items), page.total)
        return page
