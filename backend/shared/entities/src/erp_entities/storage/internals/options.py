from __future__ import annotations

# Standard library imports
from typing import TypedDict


class RepositoryOptions(TypedDict, total=False):
    """The typed options every repository operation accepts, with no key of its own.

    Notes:
        - A repository's own options class extends this one with the keys its operations read.
    """
