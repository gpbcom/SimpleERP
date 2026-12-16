from __future__ import annotations

# Standard library imports
from abc import ABC, abstractmethod
from typing import Optional


class VersionMerge(ABC):
    """The merge of two versions of a file by what it holds, not by its lines (TKT-16)."""

    ############################
    # Publicly Exposed Methods #
    ############################

    @abstractmethod
    def merged(self, base: bytes, ours: bytes, theirs: bytes) -> Optional[bytes]:
        """Merge the ticket's version of a file with the version of ``develop``.

        Args:
            base (bytes): The version both started from.
            ours (bytes): The ticket's version.
            theirs (bytes): The version of ``develop``.

        Returns:
            Optional[bytes]: The merged content, or ``None`` when a person must merge it.
        """
