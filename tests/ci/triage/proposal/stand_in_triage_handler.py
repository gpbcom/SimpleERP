from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler
from typing import List


class StandInTriageHandler(BaseHTTPRequestHandler):
    """Answer each POST with the next programmed status and record the request."""

    def log_message(self, format: str, *args: object) -> None:
        """Stay silent, so a test run prints nothing of the stand-in."""

    def do_POST(self) -> None:
        """Record the request, then answer the next programmed status."""
        length = int(self.headers.get("Content-Length", "0"))
        body = self.rfile.read(length).decode("utf-8")
        service = self.server.stand_in  # type: ignore[attr-defined]
        service.requests.append(
            {
                "method": self.command,
                "path": self.path,
                "headers": {name.lower(): value for name, value in self.headers.items()},
                "body": body,
            }
        )
        statuses: List[int] = service.statuses
        index = len(service.requests) - 1
        status = statuses[index] if index < len(statuses) else statuses[-1]
        payload = json.dumps({"status": status}).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)
