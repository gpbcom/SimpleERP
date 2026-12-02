from __future__ import annotations

# First-party imports
from erp_ci.agent_fix.fix_test_first.models.exceptions.se_fix_test_first_error import SEFixTestFirstError


class SEFixTestFirstGitFailed(SEFixTestFirstError):
    """Raised when git or the runner of the tests-first checks cannot run, or a reference names no commit."""
