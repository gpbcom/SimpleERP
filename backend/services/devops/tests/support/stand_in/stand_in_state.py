from __future__ import annotations

from threading import Lock
from typing import Dict, List, Optional, Tuple

from tests.support.stand_in.stand_in_answer import StandInAnswer
from tests.support.stand_in.stand_in_request import StandInRequest


class StandInState:
    """The answers a stand-in server gives and the requests it received.

    Attributes:
        requests (List[StandInRequest]): Every request received, in order.
        answers (Dict[Tuple[str, str], StandInAnswer]): The answer of each method and path.
        lock (Lock): Guards both, since the server answers from several threads.
    """

    def __init__(self) -> None:
        self.requests: List[StandInRequest] = []
        self.answers: Dict[Tuple[str, str], StandInAnswer] = {}
        self.lock = Lock()

    ############################
    # Publicly Exposed Methods #
    ############################

    def record(self, request: StandInRequest) -> Optional[StandInAnswer]:
        """Keep one request and return the answer set for its method and path, if any."""
        with self.lock:
            self.requests.append(request)
            return self.answers.get((request.method, request.path))

    def set_answer(self, method: str, path: str, answer: StandInAnswer) -> None:
        """Set the answer to give from now on to a method and a path."""
        with self.lock:
            self.answers[(method.upper(), path)] = answer
