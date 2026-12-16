from __future__ import annotations

# Standard library imports
from typing import NamedTuple, Tuple


class MemberList(NamedTuple):
    """The names a TypeScript import or union lists, whether on one line or on several.

    Attributes:
        start (str): What comes before the names, such as ``import {`` or ``routeName?:``.
        members (Tuple[str, ...]): The names, in order.
        end (str): What comes after them, such as ``} from 'vue'``, empty for a union.
        wrapped (bool): Whether the file writes one name per line.
    """

    start: str
    members: Tuple[str, ...]
    end: str
    wrapped: bool
