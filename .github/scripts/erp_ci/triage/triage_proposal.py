from __future__ import annotations

# Standard library imports
import json
import os
import time
import urllib.error
import urllib.request
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.models.json_types import JsonTypes


class TriageProposal:
    """Post the severity and priority proposed for one issue to the triage record.

    Attributes:
        URL_VARIABLE (str): The variable holding the full endpoint URL.
        TOKEN_VARIABLE (str): The variable holding the bearer token.
        RETRIES (int): The number of retries after the first try.
        TIMEOUT_S (int): The timeout of one call, in seconds.
        decision (Path): The decision file written by the triage step.
        backoff_s (float): The base wait between two tries, in seconds.
        message (str): The line the command prints once ``run`` has returned.
        logger (Logger): Logger instance.

    Notes:
        - A 5xx answer, a timeout or a connection error is retried with waits of 1, 2 and 4 times ``backoff_s``.
        - **A 4xx answer is never retried, and the token is never printed.**
    """

    URL_VARIABLE: ClassVar[str] = "DEVOPS_TRIAGE_URL"
    TOKEN_VARIABLE: ClassVar[str] = "DEVOPS_TRIAGE_TOKEN"
    RETRIES: ClassVar[int] = 3
    TIMEOUT_S: ClassVar[int] = 10

    def __init__(self, decision: Path, backoff_s: float = 1.0, logger: Optional[Logger] = None) -> None:
        """Keep the decision file and the base wait.

        Args:
            decision (Path): The decision file.
            backoff_s (float): The base wait between two tries, in seconds.
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)
        self.decision = decision
        self.message = ""
        self.backoff_s = backoff_s

    ############################
    # Internal Helpers Methods #
    ############################

    def _post(self, url: str, token: str, body: bytes) -> Optional[int]:
        """Make one call and return its status, or None when the service could not be reached.

        Args:
            url (str): The endpoint URL.
            token (str): The bearer token.
            body (bytes): The JSON body.

        Returns:
            Optional[int]: The HTTP status, or None on a timeout or a connection error.
        """
        self.logger.debug("Posting a proposal comment.")
        request = urllib.request.Request(
            url,
            data=body,
            method="POST",
            headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
        )
        try:
            with urllib.request.urlopen(request, timeout=self.TIMEOUT_S) as response:  # noqa: S310
                return int(response.status)
        except urllib.error.HTTPError as error:
            self.logger.warning("GitHub answered %d to the proposal.", error.code)
            return int(error.code)
        except (urllib.error.URLError, OSError):
            self.logger.warning("The proposal could not be posted.")
            return None

    ############################
    # Publicly Exposed Methods #
    ############################

    def run(self) -> int:
        """Send the proposal when the decision has one.

        Returns:
            int: The exit code, 0 on success.
        """
        data = json.loads(self.decision.read_text(encoding="utf-8"))
        triage = data.get("triage")
        if not triage:
            self.logger.debug("No triage proposed in %s.", self.decision)
            self.message = "No triage proposed: nothing to send."
            return 0
        url = os.environ.get(self.URL_VARIABLE, "").strip()
        token = os.environ.get(self.TOKEN_VARIABLE, "").strip()
        missing: List[str] = []
        if not url:
            missing.append(self.URL_VARIABLE)
        if not token:
            missing.append(self.TOKEN_VARIABLE)
        if missing:
            self.message = f"Missing variable: {', '.join(missing)}."
            return 2
        payload: JsonTypes.Object = {
            "ticket": data["issue"],
            "severity": triage["severity"],
            "priority": triage["priority"],
        }
        body = json.dumps(payload).encode("utf-8")
        status: Optional[int] = None
        for attempt in range(self.RETRIES + 1):
            status = self._post(url, token, body)
            if status is not None and 200 <= status < 300:
                self.message = f"Triage proposed for issue {data['issue']}: status {status}."
                return 0
            if status is not None and status < 500:
                break
            if attempt < self.RETRIES:
                time.sleep(self.backoff_s * (2**attempt))
        self.logger.error("The triage proposal ended with status %s.", status)
        shown = status if status is not None else "no answer"
        self.message = f"Triage proposal failed: {shown}."
        return 1
