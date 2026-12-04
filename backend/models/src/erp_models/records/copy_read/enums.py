from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class CopyTool(StrEnum):
    """The read-only tools an agent has on a masked copy (BR-F25-04).

    Attributes:
        COPY_BROWSE (str): Browse the records.
        COPY_EVENTS (str): Read the events.
        COPY_LOGS (str): Read the logs.
        COPY_METRICS (str): Read the metrics.
        COPY_STATUS (str): Read the state of the copy.
    """

    COPY_BROWSE = "copy_browse"
    COPY_EVENTS = "copy_events"
    COPY_LOGS = "copy_logs"
    COPY_METRICS = "copy_metrics"
    COPY_STATUS = "copy_status"


@unique
class ReadOutcome(StrEnum):
    """What came of one read of a masked copy (BR-F25-04).

    Attributes:
        REFUSED (str): The read was refused.
        SERVED (str): The read was served.
    """

    REFUSED = "refused"
    SERVED = "served"
