"""Report and revert every removal of the approval label and every status move made while it is on (D441)."""

from __future__ import annotations

# Standard library imports
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Sequence, Tuple, Union

USAGE = """Report and revert every removal of the approval label and every status move made while it is on (D441).

Usage:
    python3 .github/scripts/approval_guard.py --repo <owner/name> --event-name <name> --event-path <file>

The event name is issues, repository_dispatch, schedule or workflow_dispatch.
Environment: GH_TOKEN (the repository), PROJECT_TOKEN (the board), GITHUB_STEP_SUMMARY (the report, when set).

While ``needs-maintainer-approval`` is on an issue (BR-F25-07), its card may only rest in ``📥 Backlog``. Only a
maintainer (a ``User`` whose role is admin or maintain, D452) may remove the label. The guard answers four events:

- ``issues`` ``unlabeled`` of the label, by someone else: the label is put back, a report is commented, and any card
  of the board outside Backlog goes back to it. A maintainer's removal writes nothing.
- ``issues`` ``labeled`` with the label: any card outside Backlog goes back to it, and a report is commented.
- ``repository_dispatch`` ``projects_v2_item``: a labelled open issue whose card left Backlog is moved back, whoever
  moved it, because Backlog is the only status allowed while the label is on.
- ``schedule`` and ``workflow_dispatch``: the same check over every open labelled issue.

An empty PROJECT_TOKEN skips the board calls, still puts the label back, prints an error naming it and exits 1.
Running it again writes nothing twice.
"""

Json = Union[None, bool, int, float, str, List["Json"], Dict[str, "Json"]]


class ApprovalGuard:
    """What the approval label protects, read and reverted through ``gh``.

    Attributes:
        LABEL (str): The approval label.
        BACKLOG (str): The only status allowed while the label is on.
        ROLES (Tuple[str, ...]): The collaborator roles of a maintainer.
        CITATION (str): The rule and the decision every report cites.
        STATUS_FIELD (str): The GraphQL selection of a card's status.
        CARD (str): The GraphQL selection of a card's id, board and status.
        ISSUE (str): The query of an issue's labels and cards.
        NODE (str): The query of one card with its issue.
        SWEEP (str): The query of one page of open labelled issues.
        BOARD (str): The query of the board, its field and its options, with an owner type placeholder.
        MOVE (str): The mutation that sets a card's status.
        repo (str): The repository, ``owner/name``.
        owner (str): The owner of the board.
        owner_type (str): ``user`` or ``organization``.
        project_title (str): The title of the board.
        project_token (str): The token that reads and writes the board, possibly empty.
        summary (Optional[str]): The step summary file, when set.
        board (Optional[Dict[str, str]]): The board's id, field id and Backlog option id, once read.
    """

    LABEL: ClassVar[str] = "needs-maintainer-approval"
    BACKLOG: ClassVar[str] = "📥 Backlog"
    ROLES: ClassVar[Tuple[str, ...]] = ("admin", "maintain")
    CITATION: ClassVar[str] = (
        "BR-F25-07 and D441: only a maintainer removes the label, and Backlog is the only status while it is on."
    )
    STATUS_FIELD: ClassVar[str] = (
        'fieldValueByName(name:"Status"){ ... on ProjectV2ItemFieldSingleSelectValue { name optionId } }'
    )
    CARD: ClassVar[str] = "id project{ id title } " + STATUS_FIELD
    ISSUE: ClassVar[str] = (
        "query($owner:String!,$name:String!,$number:Int!){ repository(owner:$owner,name:$name){ "
        "issue(number:$number){ number state labels(first:100){ nodes{ name } } "
        "projectItems(first:50){ nodes{ " + CARD + " } } } } }"
    )
    NODE: ClassVar[str] = (
        "query($item:ID!){ node(id:$item){ ... on ProjectV2Item { " + CARD + " content{ ... on Issue { "
        "number state repository{ nameWithOwner } labels(first:100){ nodes{ name } } } } } } }"
    )
    SWEEP: ClassVar[str] = (
        "query($owner:String!,$name:String!,$label:String!,$cursor:String){ repository(owner:$owner,name:$name){ "
        "issues(first:100, states:OPEN, labels:[$label], after:$cursor){ nodes{ number } "
        "pageInfo{ hasNextPage endCursor } } } }"
    )
    BOARD: ClassVar[str] = (
        "query($owner:String!,$title:String!){ OWNER(login:$owner){ projectsV2(first:20, query:$title){ "
        'nodes{ id title field(name:"Status"){ ... on ProjectV2SingleSelectField { id options{ id name } } } } } } }'
    )
    MOVE: ClassVar[str] = (
        "mutation($project:ID!,$item:ID!,$field:ID!,$option:String!){ updateProjectV2ItemFieldValue(input:{"
        "projectId:$project,itemId:$item,fieldId:$field,value:{singleSelectOptionId:$option}}){ "
        "projectV2Item{ id } } }"
    )

    def __init__(self, repo: str, project_token: str, summary: Optional[str] = None) -> None:
        """Initialise the guard of one repository and its board.

        Args:
            repo (str): The repository, ``owner/name``.
            project_token (str): The token of the board, possibly empty.
            summary (Optional[str]): The step summary file to append each report to.
        """
        harness = json.loads(
            (Path(__file__).resolve().parents[2] / ".claude" / "harness.json").read_text(encoding="utf-8")
        )
        self.repo = repo
        self.owner = str(harness["owner"])
        self.owner_type = "organization" if harness.get("owner_type") == "organization" else "user"
        self.project_title = str(harness["project_title"])
        self.project_token = project_token
        self.summary = summary
        self.board: Optional[Dict[str, str]] = None

    ############################
    # Internal Helpers Methods #
    ############################

    def _run(self, args: List[str], token: Optional[str]) -> subprocess.CompletedProcess[str]:
        """Run ``gh``, with ``token`` as GH_TOKEN when given."""
        env = dict(os.environ)
        if token is not None:
            env["GH_TOKEN"] = token
        return subprocess.run(["gh", *args], capture_output=True, text=True, check=False, env=env)

    def _gh(self, args: List[str], token: Optional[str] = None) -> str:
        """Run ``gh`` and return its output, or stop with its stderr."""
        result = self._run(args, token)
        if result.returncode != 0:
            raise SystemExit(f"gh {' '.join(args[:3])} failed: {result.stderr.strip()}")
        return result.stdout

    def _dict(self, value: Json) -> Dict[str, Json]:
        """Return ``value`` when it is an object, else an empty one."""
        return value if isinstance(value, dict) else {}

    def _list(self, value: Json) -> List[Json]:
        """Return ``value`` when it is an array, else an empty one."""
        return value if isinstance(value, list) else []

    def _graphql(self, query: str, strings: Dict[str, str], token: Optional[str] = None) -> Dict[str, Json]:
        """Run a GraphQL query or mutation and return its ``data``."""
        args = ["api", "graphql", "-f", f"query={query}"]
        for key, value in strings.items():
            args += ["-f", f"{key}={value}"]
        return self._dict(self._dict(json.loads(self._gh(args, token))).get("data"))

    def _issue_query(self, number: int) -> Dict[str, Json]:
        """Read an issue's labels and cards with the board's token."""
        owner, name = self.repo.split("/", 1)
        args = ["api", "graphql", "-f", f"query={self.ISSUE}", "-f", f"owner={owner}", "-f", f"name={name}"]
        args += ["-F", f"number={number}"]
        data = self._dict(self._dict(json.loads(self._gh(args, self.project_token))).get("data"))
        return self._dict(self._dict(data.get("repository")).get("issue"))

    def _labels(self, issue: Dict[str, Json]) -> List[str]:
        """Return the names of an issue's labels."""
        nodes = self._list(self._dict(issue.get("labels")).get("nodes"))
        return [str(self._dict(node).get("name")) for node in nodes]

    def _off_backlog(self, card: Dict[str, Json]) -> Optional[str]:
        """Return the status of a card of the board that is outside Backlog, else ``None``."""
        if self._dict(card.get("project")).get("title") != self.project_title:
            return None
        name = self._dict(card.get("fieldValueByName")).get("name")
        if name == self.BACKLOG:
            return None
        return str(name) if name else "no status"

    def _cards_outside(self, issue: Dict[str, Json]) -> List[Tuple[str, str]]:
        """Return the id and status of each card of the issue on the board outside Backlog."""
        found: List[Tuple[str, str]] = []
        for node in self._list(self._dict(issue.get("projectItems")).get("nodes")):
            card = self._dict(node)
            status = self._off_backlog(card)
            if status is not None:
                found.append((str(card.get("id")), status))
        return found

    def _is_maintainer(self, sender: Dict[str, Json]) -> bool:
        """Return whether the sender is a User with the role admin or maintain: a Bot never is."""
        login = sender.get("login")
        if sender.get("type") != "User" or not isinstance(login, str):
            return False
        result = self._run(["api", f"repos/{self.repo}/collaborators/{login}/permission"], None)
        if result.returncode != 0:
            return False
        return self._dict(json.loads(result.stdout)).get("role_name") in self.ROLES

    def _put_label(self, number: int) -> None:
        """Put the approval label back on an issue."""
        path = f"repos/{self.repo}/issues/{number}/labels"
        self._gh(["api", "-X", "POST", path, "-f", f"labels[]={self.LABEL}", "--silent"])

    def _report(self, number: int, text: str) -> None:
        """Comment a report on the issue, print it and append it to the step summary."""
        self._gh(["api", "-X", "POST", f"repos/{self.repo}/issues/{number}/comments", "-f", f"body={text}", "--silent"])
        print(text)
        if self.summary:
            with open(self.summary, "a", encoding="utf-8") as handle:
                handle.write(text + "\n\n")

    def _board(self) -> Dict[str, str]:
        """Read the board's id, status field id and Backlog option id, once."""
        if self.board is not None:
            return self.board
        query = self.BOARD.replace("OWNER", self.owner_type)
        data = self._graphql(query, {"owner": self.owner, "title": self.project_title}, self.project_token)
        nodes = self._list(self._dict(self._dict(data.get(self.owner_type)).get("projectsV2")).get("nodes"))
        for node in nodes:
            project = self._dict(node)
            field = self._dict(project.get("field"))
            if project.get("title") != self.project_title:
                continue
            for option in self._list(field.get("options")):
                found = self._dict(option)
                if found.get("name") == self.BACKLOG:
                    self.board = {"project": str(project["id"]), "field": str(field["id"]), "option": str(found["id"])}
                    return self.board
        raise SystemExit(f"The board {self.project_title!r} has no {self.BACKLOG!r} option.")

    def _move_back(self, card: str) -> None:
        """Move one card to Backlog."""
        board = self._board()
        strings = {"project": board["project"], "item": card, "field": board["field"], "option": board["option"]}
        self._graphql(self.MOVE, strings, self.project_token)
        print(f"Moved card {card} back to {self.BACKLOG}.")

    def _revert(self, number: int, cause: str, restore_label: bool, cards: List[Tuple[str, str]]) -> None:
        """Put the label back and the cards in Backlog, and report it once."""
        done: List[str] = []
        if restore_label:
            self._put_label(number)
            done.append(f"The label `{self.LABEL}` was put back.")
        if cards:
            done.append(f"The card was moved back to `{self.BACKLOG}`.")
        self._report(number, " ".join([cause, *done, self.CITATION]))
        for card, _ in cards:
            self._move_back(card)

    def _missing_token(self) -> int:
        """Print the error of an empty PROJECT_TOKEN and return the failing exit code."""
        print("::error::PROJECT_TOKEN is empty, so the board was not read or changed.")
        return 1

    def _on_label(self, event: Dict[str, Json]) -> int:
        """Answer an ``issues`` event."""
        action = event.get("action")
        label = self._dict(event.get("label")).get("name")
        number = self._dict(event.get("issue")).get("number")
        if action not in ("labeled", "unlabeled") or label != self.LABEL or not isinstance(number, int):
            return 0
        sender = self._dict(event.get("sender"))
        actor = str(sender.get("login"))
        if action == "unlabeled":
            if self._is_maintainer(sender):
                print(f"`{actor}` is a maintainer: the removal stands.")
                return 0
            issue = self._issue_query(number) if self.project_token else {}
            restore = not issue or self.LABEL not in self._labels(issue)
            cards = self._cards_outside(issue)
            if restore or cards:
                self._revert(number, f"`{actor}` removed the label `{self.LABEL}` from #{number}.", restore, cards)
            return 0 if self.project_token else self._missing_token()
        if not self.project_token:
            return self._missing_token()
        cards = self._cards_outside(self._issue_query(number))
        if cards:
            cause = f"`{actor}` added the label `{self.LABEL}` to #{number} while its card was in `{cards[0][1]}`."
            self._revert(number, cause, False, cards)
        return 0

    def _on_status(self, event: Dict[str, Json]) -> int:
        """Answer a ``projects_v2_item`` event relayed by ``repository_dispatch``."""
        payload = self._dict(event.get("client_payload"))
        item = self._dict(payload.get("projects_v2_item"))
        if item.get("content_type") != "Issue" or payload.get("action") == "deleted":
            return 0
        if not self.project_token:
            return self._missing_token()
        data = self._graphql(self.NODE, {"item": str(item.get("node_id"))}, self.project_token)
        node = self._dict(data.get("node"))
        content = self._dict(node.get("content"))
        number = content.get("number")
        status = self._off_backlog(node)
        repository = self._dict(content.get("repository")).get("nameWithOwner")
        if not node or not isinstance(number, int) or status is None or repository != self.repo:
            return 0
        if content.get("state") != "OPEN" or self.LABEL not in self._labels(content):
            return 0
        actor = self._dict(payload.get("sender")).get("login")
        cause = f"`{actor}` moved the card of #{number} to `{status}` while the label `{self.LABEL}` is on."
        self._revert(number, cause, False, [(str(node["id"]), status)])
        return 0

    def _labelled_issues(self) -> List[int]:
        """Return every open issue that holds the label, page by page."""
        owner, name = self.repo.split("/", 1)
        numbers: List[int] = []
        cursor: Optional[str] = None
        while True:
            strings = {"owner": owner, "name": name, "label": self.LABEL}
            if cursor:
                strings["cursor"] = cursor
            data = self._graphql(self.SWEEP, strings)
            issues = self._dict(self._dict(data.get("repository")).get("issues"))
            for node in self._list(issues.get("nodes")):
                number = self._dict(node).get("number")
                if isinstance(number, int):
                    numbers.append(number)
            page = self._dict(issues.get("pageInfo"))
            if page.get("hasNextPage") is not True or not isinstance(page.get("endCursor"), str):
                return numbers
            cursor = str(page["endCursor"])

    def _sweep(self) -> int:
        """Check every open labelled issue."""
        if not self.project_token:
            return self._missing_token()
        for number in self._labelled_issues():
            issue = self._issue_query(number)
            if self.LABEL not in self._labels(issue):
                continue
            cards = self._cards_outside(issue)
            if cards:
                cause = f"The sweep found the card of #{number} in `{cards[0][1]}` while the label is on."
                self._revert(number, cause, False, cards)
        return 0

    ############################
    # Publicly Exposed Methods #
    ############################

    def guard(self, event_name: str, event: Dict[str, Json]) -> int:
        """Answer one event.

        Args:
            event_name (str): ``issues``, ``repository_dispatch``, ``schedule`` or ``workflow_dispatch``.
            event (Dict[str, Json]): The event payload.

        Returns:
            int: The exit code: 1 when PROJECT_TOKEN is empty and the board had to be read, else 0.

        Notes:
            - **Backlog is the only status allowed while the label is on**, so a maintainer's move is reverted too.
            - An event the guard does not know makes no gh call.
        """
        match event_name:
            case "issues":
                return self._on_label(event)
            case "repository_dispatch":
                return self._on_status(event)
            case "schedule" | "workflow_dispatch":
                return self._sweep()
        return 0


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Guard the approval label for one event."""
    parser = argparse.ArgumentParser(description=USAGE.splitlines()[0])
    parser.add_argument("--repo", required=True)
    parser.add_argument("--event-name", required=True)
    parser.add_argument("--event-path", required=True)
    args = parser.parse_args(argv)
    raw = json.loads(Path(args.event_path).read_text(encoding="utf-8"))
    event: Dict[str, Json] = raw if isinstance(raw, dict) else {}
    guard = ApprovalGuard(args.repo, os.environ.get("PROJECT_TOKEN", ""), os.environ.get("GITHUB_STEP_SUMMARY") or None)
    return guard.guard(args.event_name, event)


if __name__ == "__main__":
    sys.exit(main())
