from __future__ import annotations

from erp_harness.layout.models.exceptions.se_module_move_error import SEModuleMoveError


class SEModuleMoveConflictError(SEModuleMoveError):
    """Raised when a move has its source and target both missing or both present, or two moves share a target."""
