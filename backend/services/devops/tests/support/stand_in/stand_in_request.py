from __future__ import annotations

from dataclasses import dataclass
from typing import Dict


@dataclass(frozen=True)
class StandInRequest:
    """One request the stand-in server received.

    Attributes:
        method (str): The HTTP method, in capitals.
        path (str): The path of the request, without its query.
        headers (Dict[str, str]): The request headers, under the names the client sent.
        body (str): The request body, decoded as UTF-8.
    """

    method: str
    path: str
    headers: Dict[str, str]
    body: str
