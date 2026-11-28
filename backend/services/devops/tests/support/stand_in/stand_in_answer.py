from __future__ import annotations

from dataclasses import dataclass
from typing import Dict

from pydantic import JsonValue


@dataclass(frozen=True)
class StandInAnswer:
    """What the stand-in server answers to a method and a path.

    Attributes:
        status (int): The HTTP status code.
        body (Dict[str, JsonValue]): The JSON object sent back.
    """

    status: int
    body: Dict[str, JsonValue]
