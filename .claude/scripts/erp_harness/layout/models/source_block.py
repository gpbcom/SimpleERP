from __future__ import annotations

# Standard library imports
from typing import NamedTuple, Tuple


class SourceBlock(NamedTuple):
    """One entry of a file laid out by its indentation, such as a Compose service or a route.

    Attributes:
        above (str): The empty lines and the comments above it.
        head (str): Its first line, empty for the comments that close a level.
        children (Tuple[SourceBlock, ...]): The entries indented under it, in order.
        tail (str): The line that closes it, such as ``},``, empty when none does.
    """

    above: str
    head: str
    children: Tuple[SourceBlock, ...]
    tail: str
