from __future__ import annotations

from http.server import ThreadingHTTPServer
from threading import Thread
from typing import ClassVar, List, Optional

from erp_ci.models.json_types import JsonTypes
from tests.ci.triage.proposal.stand_in_triage_handler import StandInTriageHandler


class StandInTriageService:
    """A real local HTTP server that plays the closed triage service.

    It answers a programmed list of status codes, the last one for every request after the list, and records each
    request's method, path, headers (lower-case names) and body.
    """

    PATH: ClassVar[str] = "/v1/triage/proposals"

    def __init__(self, statuses: Optional[List[int]] = None) -> None:
        self.statuses: List[int] = list(statuses) if statuses else [201]
        self.requests: List[JsonTypes.Object] = []
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), StandInTriageHandler)
        self.server.stand_in = self  # type: ignore[attr-defined]
        self.thread = Thread(target=self.server.serve_forever, daemon=True)

    @property
    def url(self) -> str:
        """Return the full URL of the triage proposal endpoint."""
        return f"http://127.0.0.1:{self.server.server_address[1]}{self.PATH}"

    def serve(self) -> None:
        """Begin answering requests in a thread."""
        self.thread.start()

    def shut_down(self) -> None:
        """Stop answering and release the port."""
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=5)
