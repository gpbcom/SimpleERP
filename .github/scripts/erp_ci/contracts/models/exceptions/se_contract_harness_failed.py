from __future__ import annotations

from erp_ci.commands.models.exceptions import SECiError


class SEContractHarnessFailed(SECiError):
    """Raised when the harness command ``work_contract.py`` fails or prints no JSON object."""
