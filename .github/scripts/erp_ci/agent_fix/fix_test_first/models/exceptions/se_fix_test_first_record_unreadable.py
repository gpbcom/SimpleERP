from __future__ import annotations

# First-party imports
from erp_ci.agent_fix.fix_test_first.models.exceptions.se_fix_test_first_error import SEFixTestFirstError


class SEFixTestFirstRecordUnreadable(SEFixTestFirstError):
    """Raised when the record of the red check cannot be read or does not hold what the green check needs."""
