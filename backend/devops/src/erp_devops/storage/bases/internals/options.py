from __future__ import annotations

# Standard library imports
from typing import TypedDict


class RepositoryOptions(TypedDict, total=False):
    """The options of every operation of the devops repository base.

    Notes:
        - It declares no key yet: a repository that takes an option adds its own ``TypedDict`` (D602).
    """
