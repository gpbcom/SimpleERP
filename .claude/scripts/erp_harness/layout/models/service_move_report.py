from __future__ import annotations

# Standard library imports
from dataclasses import dataclass
from typing import Tuple


@dataclass(frozen=True)
class ServiceMoveReport:
    """What one move of the services did.

    Attributes:
        moved (Tuple[Tuple[str, str], ...]): The ``(old folder, new folder)`` pairs.
        relinked (Tuple[str, ...]): The Markdown files whose relative links were rewritten, relative to the root.
        rewritten (Tuple[str, ...]): The files whose text was rewritten, relative to the root.
        remaining (Tuple[str, ...]): The ``<path>:<line>: <text>`` lines that still name a retired path.
    """

    moved: Tuple[Tuple[str, str], ...]
    relinked: Tuple[str, ...]
    rewritten: Tuple[str, ...]
    remaining: Tuple[str, ...]
