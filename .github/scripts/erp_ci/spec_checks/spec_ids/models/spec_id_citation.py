from __future__ import annotations

# Standard library imports
from typing import NamedTuple, Optional


class SpecIdCitation(NamedTuple):
    """One specification ID written in a file, as ``spec_ids.py --scan`` reports it.

    Attributes:
        line (int): The line, counted from 1.
        column (int): The offset of the match in its line, counted from 0.
        text (str): The match as written.
        spec_id (str): The normalised ID.
        page (Optional[str]): The page of the ID, relative to the root in POSIX form, or None when it is unknown.
    """

    line: int
    column: int
    text: str
    spec_id: str
    page: Optional[str]
