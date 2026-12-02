from __future__ import annotations

# First-party imports
from erp_ci.commands.models.exceptions import SECiError


class SEFixTestFirstError(SECiError):
    """Base class for every usage or git error of the tests-first checks, which ends the command with exit code 2."""
