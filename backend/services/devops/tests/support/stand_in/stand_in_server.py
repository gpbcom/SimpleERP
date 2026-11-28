from __future__ import annotations

from functools import partial
from http.server import ThreadingHTTPServer
from threading import Thread
from typing import List, Optional

from tests.support.stand_in.stand_in_answer import StandInAnswer
from tests.support.stand_in.stand_in_handler import StandInHandler
from tests.support.stand_in.stand_in_request import StandInRequest
from tests.support.stand_in.stand_in_state import StandInState


class StandInServer:
    """A small HTTP server on the local host that stands in for a service the tests call.

    Attributes:
        state (StandInState): The answers it gives and the requests it received.
        httpd (Optional[ThreadingHTTPServer]): The listening server, once initialised.
        thread (Optional[Thread]): The thread that serves it.
    """

    def __init__(self) -> None:
        self.state = StandInState()
        self.httpd: Optional[ThreadingHTTPServer] = None
        self.thread: Optional[Thread] = None

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    def url(self) -> str:
        """The base URL of the server, without a trailing slash."""
        assert self.httpd is not None, "The stand-in server is not initialised."
        return f"http://127.0.0.1:{self.httpd.server_address[1]}"

    @property
    def requests(self) -> List[StandInRequest]:
        """Every request received so far, in order."""
        return self.state.requests

    def answer(self, method: str, path: str, answer: StandInAnswer) -> None:
        """Answer a method and a path with a status and a JSON body, from now on."""
        self.state.set_answer(method, path, answer)

    def initialize(self) -> None:
        """Listen on a free port of the local host and serve in a thread."""
        self.httpd = ThreadingHTTPServer(("127.0.0.1", 0), partial(StandInHandler, self.state))
        self.httpd.daemon_threads = True
        self.thread = Thread(target=self.httpd.serve_forever, daemon=True)
        self.thread.start()

    def close(self) -> None:
        """Stop serving and free the port, safely even if never initialised."""
        if self.httpd is not None:
            self.httpd.shutdown()
            self.httpd.server_close()
            self.httpd = None
        if self.thread is not None:
            self.thread.join()
            self.thread = None
