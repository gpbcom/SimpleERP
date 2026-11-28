from __future__ import annotations

from http.server import BaseHTTPRequestHandler
from json import dumps
from socket import socket
from socketserver import BaseServer
from typing import Tuple, Union
from urllib.parse import urlsplit

from tests.support.stand_in.stand_in_answer import StandInAnswer
from tests.support.stand_in.stand_in_request import StandInRequest
from tests.support.stand_in.stand_in_state import StandInState


class StandInHandler(BaseHTTPRequestHandler):
    """Answer each request from the state of the stand-in server, and record it.

    Attributes:
        state (StandInState): The answers and the requests of the server.
    """

    def __init__(
        self,
        state: StandInState,
        request: Union[socket, Tuple[bytes, socket]],
        client_address: Tuple[str, int],
        server: BaseServer,
    ) -> None:
        self.state = state
        super().__init__(request, client_address, server)

    ############################
    # Internal Helpers Methods #
    ############################

    def respond(self) -> None:
        """Record the request, then send the answer set for it, or a 404."""
        length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(length).decode("utf-8") if length else ""
        request = StandInRequest(
            method=self.command,
            path=urlsplit(self.path).path,
            headers=dict(self.headers.items()),
            body=body,
        )
        answer = self.state.record(request) or StandInAnswer(status=404, body={"message": "No answer is set."})
        payload = dumps(answer.body).encode("utf-8")
        self.send_response(answer.status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    ############################
    # Publicly Exposed Methods #
    ############################

    def do_GET(self) -> None:
        """Answer a GET request."""
        self.respond()

    def do_POST(self) -> None:
        """Answer a POST request."""
        self.respond()

    def do_PUT(self) -> None:
        """Answer a PUT request."""
        self.respond()

    def do_PATCH(self) -> None:
        """Answer a PATCH request."""
        self.respond()

    def do_DELETE(self) -> None:
        """Answer a DELETE request."""
        self.respond()

    def log_message(self, format: str, *args: object) -> None:
        """Keep the test output quiet."""
