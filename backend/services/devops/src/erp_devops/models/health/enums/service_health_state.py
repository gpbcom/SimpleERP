from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class ServiceHealthState(StrEnum):
    """The states a service reports about itself.

    Attributes:
        OK: The service is up and answers.
    """

    OK = "ok"
