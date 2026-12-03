from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import Optional

# First-party imports
from erp_harness.models.json_types import JsonTypes
from erp_harness.team.handoffs.handoff_fields import HandoffFields
from erp_harness.team.handoffs.models.exceptions import SETeamHandoffError


class HandoffValidator:
    """The shape of a handoff: the fields of E-F25-21 with the right types.

    Attributes:
        fields (HandoffFields): The typed reading of a handoff.
        logger (Logger): Logger instance.
    """

    def __init__(self, fields: Optional[HandoffFields] = None, logger: Optional[Logger] = None) -> None:
        """Create the validator.

        Args:
            fields (Optional[HandoffFields]): The typed reading. Defaults to a new one.
            logger (Optional[Logger]): Logger instance.
        """
        self.fields = fields if fields else HandoffFields()
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _fail(self, message: str) -> SETeamHandoffError:
        """Log a refusal and return it, to raise.

        Args:
            message (str): The reason.

        Returns:
            SETeamHandoffError: The error.
        """
        self.logger.info(message)
        return SETeamHandoffError(message)

    ############################
    # Publicly Exposed Methods #
    ############################

    def validate(self, loaded: JsonTypes.Value) -> JsonTypes.Object:
        """Return the handoff when it has the fields of E-F25-21 with the right types.

        Args:
            loaded (JsonTypes.Value): The JSON value read from the handoff file.

        Returns:
            JsonTypes.Object: The handoff.

        Raises:
            SETeamHandoffError: When the value is not a handoff.
        """
        if not isinstance(loaded, dict):
            raise self._fail("The handoff is not a JSON object.")
        missing = [name for name in self.fields.FIELDS if name not in loaded]
        if missing:
            raise self._fail(f"The handoff lacks the fields {', '.join(missing)}.")
        for name in ("role", "worktree", "branch", "starting_commit"):
            if not isinstance(loaded[name], str) or not loaded[name]:
                raise self._fail(f"The handoff field {name} must be a non-empty string.")
        if not isinstance(loaded["contract"], dict):
            raise self._fail("The handoff field contract must be an object.")
        for name in ("commits", "changed_files", "blockers"):
            if self.fields.string_list(loaded[name]) is None:
                raise self._fail(f"The handoff field {name} must be a list of strings.")
        checks = loaded["checks"]
        if not isinstance(checks, list) or not all(isinstance(item, dict) for item in checks):
            raise self._fail("The handoff field checks must be a list of objects.")
        handoff: JsonTypes.Object = dict(loaded)
        return handoff
