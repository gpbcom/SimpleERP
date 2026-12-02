from __future__ import annotations


class SEFixRecordsRefused(Exception):
    """Raised when the records or the branches do not allow a fix pull request (BR-F25-08), ending with exit code 2."""
