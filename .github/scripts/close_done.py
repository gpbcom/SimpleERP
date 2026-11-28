"""Close what a merged pull request finished: its issues, their parents and their milestones (TKT-15, TKT-17)."""

from __future__ import annotations

# Standard library imports
import argparse
import json
import re
import subprocess
import sys
from typing import Dict, List, Optional, Sequence, Set, Union

USAGE = """Close what a merged pull request finished: its issues, their parents and their milestones (TKT-15, TKT-17).

Usage:
    python3 .github/scripts/close_done.py --repo <owner/name> --pr <number>
    python3 .github/scripts/close_done.py --repo <owner/name> --issue <number> [--issue <number> ...]

GitHub closes the issues a pull request names (``Closes #12``) only when a person merges it: a merge made by the
``automerge`` workflow with ``GITHUB_TOKEN`` leaves them open, and GitHub never closes a parent issue or a milestone
by itself. With ``--pr``, the pull request must be merged; its issues are the ones GitHub links to it and the ones its
body names with a closing keyword. With ``--issue``, the given issues are the starting point (a repair).

Each of those issues is closed as completed. Then, going up, every parent issue (an epic, then its phase) whose
sub-issues are all closed is closed too, and every milestone of those issues that holds no open issue any more is
closed. It changes nothing on a pull request that is not merged, and running it again does nothing twice.
"""

Json = Union[None, bool, int, float, str, List["Json"], Dict[str, "Json"]]


class DoneCloser:
    """What a merged pull request finished on GitHub, closed through ``gh``.

    Attributes:
        CLOSING (re.Pattern[str]): A closing keyword followed by an issue of this repository, as GitHub reads them.
        PULL_REQUEST (str): The GraphQL query of a pull request's state, body and linked issues.
        ISSUE (str): The GraphQL query of an issue's state, milestone and parent.
        CHILDREN (str): The GraphQL query of an issue's state and the state of each of its sub-issues.
        repo (str): The repository, ``owner/name``.
        closed (List[int]): The issues closed by this run, in order.
        milestones_closed (List[int]): The milestones closed by this run, in order.
    """

    CLOSING = re.compile(r"(?i)\b(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?)\s*:?\s+#(\d+)\b")
    PULL_REQUEST = (
        "query($owner:String!,$name:String!,$number:Int!){ repository(owner:$owner,name:$name){ "
        "pullRequest(number:$number){ merged body closingIssuesReferences(first:100){ nodes{ number } } } } }"
    )
    ISSUE = (
        "query($owner:String!,$name:String!,$number:Int!){ repository(owner:$owner,name:$name){ "
        "issue(number:$number){ number state milestone{ number } parent{ number state } } } }"
    )
    CHILDREN = (
        "query($owner:String!,$name:String!,$number:Int!){ repository(owner:$owner,name:$name){ "
        "issue(number:$number){ number state subIssues(first:100){ totalCount nodes{ number state } } } } }"
    )

    def __init__(self, repo: str) -> None:
        """Initialise the closer of one repository.

        Args:
            repo (str): The repository, ``owner/name``.
        """
        self.repo = repo
        self.closed: List[int] = []
        self.milestones_closed: List[int] = []

    ############################
    # Internal Helpers Methods #
    ############################

    def _gh(self, args: List[str]) -> str:
        result = subprocess.run(["gh", *args], capture_output=True, text=True, check=False)
        if result.returncode != 0:
            raise SystemExit(f"gh {' '.join(args[:3])} failed: {result.stderr.strip()}")
        return result.stdout

    def _graphql(self, query: str, number: int) -> Dict[str, Json]:
        owner, name = self.repo.split("/", 1)
        out = self._gh(
            [
                "api",
                "graphql",
                "-f",
                f"query={query}",
                "-f",
                f"owner={owner}",
                "-f",
                f"name={name}",
                "-F",
                f"number={number}",
            ]
        )
        data = json.loads(out)["data"]["repository"]
        assert isinstance(data, dict)
        return data

    def _issue(self, number: int) -> Dict[str, Json]:
        issue = self._graphql(self.ISSUE, number)["issue"]
        assert isinstance(issue, dict)
        return issue

    def _close_issue(self, number: int) -> None:
        self._gh(
            [
                "api",
                "-X",
                "PATCH",
                f"repos/{self.repo}/issues/{number}",
                "-f",
                "state=closed",
                "-f",
                "state_reason=completed",
                "--silent",
            ]
        )
        self.closed.append(number)
        print(f"🏁 Closed #{number}.")

    def _milestone_of(self, issue: Dict[str, Json]) -> Optional[int]:
        milestone = issue.get("milestone")
        if isinstance(milestone, dict) and isinstance(milestone.get("number"), int):
            number = milestone["number"]
            assert isinstance(number, int)
            return number
        return None

    def _all_children_closed(self, number: int) -> bool:
        issue = self._graphql(self.CHILDREN, number)["issue"]
        assert isinstance(issue, dict)
        children = issue.get("subIssues")
        if issue.get("state") != "OPEN" or not isinstance(children, dict):
            return False
        nodes = children.get("nodes")
        if not isinstance(nodes, list) or not nodes or children.get("totalCount") != len(nodes):
            return False
        for node in nodes:
            assert isinstance(node, dict)
            if node.get("state") != "CLOSED" and node.get("number") not in self.closed:
                return False
        return True

    def _close_milestone(self, number: int) -> None:
        milestone = json.loads(self._gh(["api", f"repos/{self.repo}/milestones/{number}"]))
        if milestone.get("state") != "open":
            return
        listed = self._gh(
            [
                "api",
                f"repos/{self.repo}/issues?milestone={number}&state=open&per_page=100",
                "--paginate",
                "--jq",
                ".[].number",
            ]
        )
        left = [int(n) for n in listed.split() if n.isdigit() and int(n) not in self.closed]
        if left:
            print(f"Milestone {milestone.get('title', number)} keeps {len(left)} open issues.")
            return
        self._gh(["api", "-X", "PATCH", f"repos/{self.repo}/milestones/{number}", "-f", "state=closed", "--silent"])
        self.milestones_closed.append(number)
        print(f"🏆 Closed milestone {milestone.get('title', number)}.")

    ############################
    # Publicly Exposed Methods #
    ############################

    def issues_of(self, pr: int) -> List[int]:
        """Return the issues a merged pull request closes, or none when it is not merged.

        Args:
            pr (int): The pull request.

        Returns:
            List[int]: The issues GitHub links to it and those its body names with a closing keyword, sorted.
        """
        data = self._graphql(self.PULL_REQUEST, pr)["pullRequest"]
        assert isinstance(data, dict)
        if data.get("merged") is not True:
            print(f"#{pr} is not merged: nothing to close.")
            return []
        numbers: Set[int] = set()
        references = data.get("closingIssuesReferences")
        if isinstance(references, dict) and isinstance(references.get("nodes"), list):
            for node in references["nodes"]:
                if isinstance(node, dict) and isinstance(node.get("number"), int):
                    number = node["number"]
                    assert isinstance(number, int)
                    numbers.add(number)
        body = data.get("body")
        if isinstance(body, str):
            numbers |= {int(found) for found in self.CLOSING.findall(body)}
        return sorted(numbers)

    def close_done(self, numbers: List[int]) -> None:
        """Close these issues, then every parent whose sub-issues are all closed, then their empty milestones.

        Args:
            numbers (List[int]): The issues the work finished.

        Notes:
            - **GitHub's counts lag behind its writes:** a parent's ``subIssuesSummary`` or a milestone's
              ``open_issues`` read just after a close can still count the child as open. So a parent is judged only
              once every issue of the batch is handled, from the state of each of its sub-issues, and every issue this
              run closed counts as closed; a milestone is judged from the list of its open issues, the same way.
            - **A parent with an open sub-issue stays open**, and so does a milestone with an open issue: only what
              is entirely done is closed.
        """
        milestones: List[int] = []
        parents: List[int] = []
        seen: Set[int] = set()
        queue = list(numbers)
        while queue or parents:
            if not queue:
                parent = parents.pop(0)
                if parent not in seen and self._all_children_closed(parent):
                    queue.append(parent)
                continue
            number = queue.pop(0)
            if number in seen:
                continue
            seen.add(number)
            issue = self._issue(number)
            if issue.get("state") == "OPEN":
                self._close_issue(number)
            milestone = self._milestone_of(issue)
            if milestone is not None and milestone not in milestones:
                milestones.append(milestone)
            parent = issue.get("parent")
            if isinstance(parent, dict) and parent.get("state") == "OPEN" and isinstance(parent.get("number"), int):
                parent_number = parent["number"]
                assert isinstance(parent_number, int)
                if parent_number not in parents:
                    parents.append(parent_number)
        for milestone in milestones:
            self._close_milestone(milestone)


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Close what the pull request or the given issues finished."""
    parser = argparse.ArgumentParser(description=USAGE.splitlines()[0])
    parser.add_argument("--repo", required=True)
    target = parser.add_mutually_exclusive_group(required=True)
    target.add_argument("--pr", type=int)
    target.add_argument("--issue", type=int, action="append")
    args = parser.parse_args(argv)
    closer = DoneCloser(args.repo)
    numbers = closer.issues_of(args.pr) if args.pr is not None else list(args.issue)
    closer.close_done(numbers)
    print(f"Closed {len(closer.closed)} issues and {len(closer.milestones_closed)} milestones.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
