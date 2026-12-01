from __future__ import annotations

# Standard library imports
from dataclasses import dataclass
from typing import Dict


@dataclass(frozen=True)
class CommentDecision:
    """What one comment of a maintainer decides about the agents' work.

    Attributes:
        decision (str): ``approve``, ``refuse``, ``revise``, ``stuck`` or ``none``.
        number (str): The number of the issue or pull request commented.
        kind (str): ``issue`` or ``pull_request``.
        maintainer (str): The login of the commenter, empty when the decision is ``none``.
        decided_at (str): The time of the comment.
        reason (str): The reason given with ``/approve`` or ``/refuse``.
        request (str): The request given with ``/revise``.
        branch (str): The branch to revise.
        pull_request (str): The number of the pull request to revise.
        head_sha (str): The commit the pull request's head is at.
        comment_url (str): The address of the comment.
        problem (str): The sentence that says why a ``stuck`` decision was taken.
    """

    decision: str = "none"
    number: str = ""
    kind: str = ""
    maintainer: str = ""
    decided_at: str = ""
    reason: str = ""
    request: str = ""
    branch: str = ""
    pull_request: str = ""
    head_sha: str = ""
    comment_url: str = ""
    problem: str = ""

    ############################
    # Publicly Exposed Methods #
    ############################

    def outputs(self) -> Dict[str, str]:
        """Return the decision as the ordered outputs the workflow reads.

        Returns:
            Dict[str, str]: Each output name with its value.
        """
        return {
            "decision": self.decision,
            "number": self.number,
            "kind": self.kind,
            "maintainer": self.maintainer,
            "decided_at": self.decided_at,
            "reason": self.reason,
            "request": self.request,
            "branch": self.branch,
            "pull_request": self.pull_request,
            "head_sha": self.head_sha,
            "comment_url": self.comment_url,
            "problem": self.problem,
        }
