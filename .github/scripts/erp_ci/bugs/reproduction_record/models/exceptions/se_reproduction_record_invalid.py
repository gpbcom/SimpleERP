from __future__ import annotations

from erp_ci.commands.models.exceptions import SECiError


class SEReproductionRecordInvalid(SECiError):
    """Raised when an input of the reproduction record is invalid, so that no record is written."""
