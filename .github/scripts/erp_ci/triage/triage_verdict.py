from __future__ import annotations

# Standard library imports
import json
import math
import re
from logging import Logger, getLogger
from typing import List, Optional

# First-party imports
from erp_ci.models.json_types import JsonTypes


class TriageVerdict:
    """Turn the triage agent's final text into a decision, under a policy kept outside the prompt.

    Attributes:
        KEYS (frozenset): The exactly five keys of an agent answer.
        VERDICTS (frozenset): The verdicts an agent may give.
        SEVERITIES (frozenset): The severities of E-F25-11.
        FENCE (Pattern): A single ``json`` fence around the whole answer.
        issue (int): The request being triaged.
        candidates (List[int]): The open issues the prepare step listed.
        threshold (float): The similarity from which a match is clear, in (0, 1].
        logger (Logger): Logger instance.

    Notes:
        - A duplicate is linked only with a similarity at or above the threshold (BR-F25-03).
        - A new request is filed only below the threshold.
        - **Everything else, an invalid answer included, is ``unsure`` and goes to the maintainer.**
        - The triage proposal is kept for a ticket that stays open (UC-F25-21, BR-F25-14).
    """

    KEYS = frozenset({"verdict", "duplicate_of", "similarity", "severity", "priority"})
    VERDICTS = frozenset({"duplicate", "new", "unsure"})
    SEVERITIES = frozenset({"critical", "high", "normal", "low"})
    FENCE = re.compile(r"\A```json[ \t]*\n(.*)\n```[ \t]*\Z", re.DOTALL)

    def __init__(self, issue: int, candidates: List[int], threshold: float, logger: Optional[Logger] = None) -> None:
        """Store the inputs of one decision.

        Args:
            issue (int): The request being triaged.
            candidates (List[int]): The open issues the prepare step listed.
            threshold (float): The similarity threshold, in (0, 1].
            logger (Optional[Logger]): Logger instance.
        """
        self.issue = issue
        self.candidates = candidates
        self.threshold = threshold
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _parse(self, text: str) -> Optional[JsonTypes.Object]:
        """Parse the answer text as one JSON object, alone or in a single fence.

        Args:
            text (str): The agent's final text.

        Returns:
            Optional[JsonTypes.Object]: The object, or ``None`` when the text is anything else.
        """
        self.logger.debug("Parsing the answer of the agent.")
        body = text.strip()
        fenced = self.FENCE.match(body)
        if fenced:
            body = fenced.group(1)
        try:
            value = json.loads(body)
        except ValueError:
            self.logger.warning("The answer of the agent is not valid JSON.")
            return None
        if not isinstance(value, dict):
            return None
        return value

    def _is_valid(self, answer: JsonTypes.Object) -> bool:
        """Check the keys, types and values of an answer.

        Args:
            answer (JsonTypes.Object): The parsed answer.

        Returns:
            bool: ``True`` when every key is valid.
        """
        self.logger.debug("Checking the keys of the answer.")
        if set(answer) != self.KEYS:
            return False
        verdict = answer["verdict"]
        target = answer["duplicate_of"]
        similarity = answer["similarity"]
        severity = answer["severity"]
        priority = answer["priority"]
        if not isinstance(verdict, str) or verdict not in self.VERDICTS:
            return False
        if not isinstance(severity, str) or severity not in self.SEVERITIES:
            return False
        if isinstance(priority, bool) or not isinstance(priority, int) or priority < 1:
            return False
        if isinstance(similarity, bool) or not isinstance(similarity, (int, float)):
            return False
        if not math.isfinite(similarity) or not 0 <= similarity <= 1:
            return False
        if target is None:
            return True
        if isinstance(target, bool) or not isinstance(target, int):
            return False
        return verdict != "new" and target in self.candidates and target != self.issue

    def _decision(
        self, decision: str, duplicate_of: JsonTypes.Value, triage: Optional[JsonTypes.Object]
    ) -> JsonTypes.Object:
        """Build the decision object.

        Args:
            decision (str): ``duplicate``, ``filed`` or ``unsure``.
            duplicate_of (JsonTypes.Value): The linked issue number, or ``None``.
            triage (Optional[JsonTypes.Object]): The proposal, or ``None``.

        Returns:
            JsonTypes.Object: The decision.
        """
        self.logger.debug("Issue %d is %s.", self.issue, decision)
        return {"issue": self.issue, "decision": decision, "duplicate_of": duplicate_of, "triage": triage}

    ############################
    # Publicly Exposed Methods #
    ############################

    def decide(self, text: str) -> JsonTypes.Object:
        """Decide what to do with the request from the agent's final text.

        Args:
            text (str): The agent's final text.

        Returns:
            JsonTypes.Object: The decision, ``unsure`` and without a proposal for an invalid answer.
        """
        answer = self._parse(text)
        if answer is None or not self._is_valid(answer):
            self.logger.warning("The answer for issue %d is invalid, so it is unsure.", self.issue)
            return self._decision("unsure", None, None)
        triage: JsonTypes.Object = {"severity": answer["severity"], "priority": answer["priority"]}
        target = answer["duplicate_of"]
        similarity = answer["similarity"]
        clear = isinstance(similarity, (int, float)) and similarity >= self.threshold
        if answer["verdict"] == "duplicate" and target is not None and clear:
            return self._decision("duplicate", target, None)
        if answer["verdict"] == "new" and not clear:
            return self._decision("filed", None, triage)
        return self._decision("unsure", target, triage)
