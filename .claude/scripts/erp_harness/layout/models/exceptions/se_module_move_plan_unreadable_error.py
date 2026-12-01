from __future__ import annotations

from erp_harness.layout.models.exceptions.se_module_move_error import SEModuleMoveError


class SEModuleMovePlanUnreadableError(SEModuleMoveError):
    """Raised when a move plan is missing, is not YAML, or is not ``{"moves": [{"from": str, "to": str}]}``."""
