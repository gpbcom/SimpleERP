from __future__ import annotations

# Standard library imports
from dataclasses import dataclass


@dataclass(frozen=True)
class JournalAgent:
    """One agent of a workflow, as its journal tells it.

    Attributes:
        label (object): The label the workflow gave it.
        phase (object): The phase it works in.
        agent_id (object): The identifier of its transcript.
        done (bool): Whether its result came back.
        result (object): Its result, ``None`` until it is done.
    """

    label: object
    phase: object
    agent_id: object
    done: bool
    result: object
