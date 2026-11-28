from __future__ import annotations

from erp_ci.commands.models.exceptions import SECiError


class SEReleaseReportsMissing(SECiError):
    """Raised when CI left no test report, because a release never reaches master without its tests."""
