from __future__ import annotations

# Standard library imports
import json
from logging import Logger, getLogger
from pathlib import Path
from typing import Callable, ClassVar, Dict, List, Optional, Tuple

# First-party imports
from erp_ci.agents.models.exceptions import SEApprovalBoardOptionMissing
from erp_ci.github.gh_client import GhClient
from erp_ci.models.json_types import JsonTypes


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
        emit (Callable[[str], None]): Where each line of the report goes, as it is made.
        gh (GhClient): The client of ``gh``.
        logger (Logger): Logger instance.

    Notes:
        - **The two tokens are never mixed**: the repository's is the environment's ``GH_TOKEN``, the board's is
          passed to the calls that read or write the board, and never logged.
        - What ends a run on an error the command prints (a failed ``gh`` call, a board with no Backlog option) is
          logged at ``INFO``: a log line at ``ERROR`` would add a second line to the command's stderr.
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

    def __init__(
        self,
        repo: str,
        project_token: str,
        harness_file: Path,
        emit: Callable[[str], None],
        summary: Optional[str] = None,
        gh: Optional[GhClient] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Initialise the guard of one repository and its board.

        Args:
            repo (str): The repository, ``owner/name``.
            project_token (str): The token of the board, possibly empty.
            harness_file (Path): The ``harness.json`` that names the owner of the board and its title.
            emit (Callable[[str], None]): Where each line of the report goes.
            summary (Optional[str]): The step summary file to append each report to.
            gh (Optional[GhClient]): The client of ``gh``. A new one by default.
            logger (Optional[Logger]): Logger instance.
        """
        harness = json.loads(harness_file.read_text(encoding="utf-8"))
        self.logger = logger if logger else getLogger(__name__)
        self.gh = gh if gh else GhClient()
        self.emit = emit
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

    def _dict(self, value: JsonTypes.Value) -> JsonTypes.Object:
        """Return ``value`` when it is an object, else an empty one.

        Args:
            value (JsonTypes.Value): A parsed JSON value.

        Returns:
            JsonTypes.Object: The object, or an empty one.
        """
        return value if isinstance(value, dict) else {}

    def _list(self, value: JsonTypes.Value) -> List[JsonTypes.Value]:
        """Return ``value`` when it is an array, else an empty one.

        Args:
            value (JsonTypes.Value): A parsed JSON value.

        Returns:
            List[JsonTypes.Value]: The array, or an empty one.
        """
        return value if isinstance(value, list) else []

    def _graphql(self, query: str, strings: Dict[str, str], token: Optional[str] = None) -> JsonTypes.Object:
        """Run a GraphQL query or mutation and return its ``data``.

        Args:
            query (str): The GraphQL query or mutation.
            strings (Dict[str, str]): The string variables of the query, by name.
            token (Optional[str]): The token to call with, else the caller's own.

        Returns:
            JsonTypes.Object: The ``data`` object, or an empty one.
        """
        args = ["api", "graphql", "-f", f"query={query}"]
        for key, value in strings.items():
            args += ["-f", f"{key}={value}"]
        self.logger.debug("Running a GraphQL call with %d variables.", len(strings))
        return self._dict(self._dict(json.loads(self.gh.output(args, token))).get("data"))

    def _issue_query(self, number: int) -> JsonTypes.Object:
        """Read an issue's labels and cards with the board's token.

        Args:
            number (int): The number of the issue to read.

        Returns:
            JsonTypes.Object: The issue object, or an empty one.
        """
        owner, name = self.repo.split("/", 1)
        args = ["api", "graphql", "-f", f"query={self.ISSUE}", "-f", f"owner={owner}", "-f", f"name={name}"]
        args += ["-F", f"number={number}"]
        self.logger.debug("Reading the issue #%d.", number)
        data = self._dict(self._dict(json.loads(self.gh.output(args, self.project_token))).get("data"))
        return self._dict(self._dict(data.get("repository")).get("issue"))

    def _labels(self, issue: JsonTypes.Object) -> List[str]:
        """Return the names of an issue's labels.

        Args:
            issue (JsonTypes.Object): The issue, as read from GraphQL.

        Returns:
            List[str]: The label names.
        """
        nodes = self._list(self._dict(issue.get("labels")).get("nodes"))
        self.logger.debug("The issue holds %d labels.", len(nodes))
        return [str(self._dict(node).get("name")) for node in nodes]

    def _off_backlog(self, card: JsonTypes.Object) -> Optional[str]:
        """Return the status of a card of the board that is outside Backlog, else ``None``.

        Args:
            card (JsonTypes.Object): The card, as read from GraphQL.

        Returns:
            Optional[str]: The status, or None when the card is not on the board or is in Backlog.
        """
        if self._dict(card.get("project")).get("title") != self.project_title:
            self.logger.debug("The card is not on the board.")
            return None
        name = self._dict(card.get("fieldValueByName")).get("name")
        if name == self.BACKLOG:
            self.logger.debug("The card is in Backlog.")
            return None
        return str(name) if name else "no status"

    def _cards_outside(self, issue: JsonTypes.Object) -> List[Tuple[str, str]]:
        """Return the id and status of each card of the issue on the board outside Backlog.

        Args:
            issue (JsonTypes.Object): The issue, as read from GraphQL.

        Returns:
            List[Tuple[str, str]]: The id and status of each such card.
        """
        found: List[Tuple[str, str]] = []
        for node in self._list(self._dict(issue.get("projectItems")).get("nodes")):
            card = self._dict(node)
            status = self._off_backlog(card)
            if status is not None:
                found.append((str(card.get("id")), status))
        self.logger.debug("%d cards are outside Backlog.", len(found))
        return found

    def _is_maintainer(self, sender: JsonTypes.Object) -> bool:
        """Return whether the sender is a User with the role admin or maintain: a Bot never is.

        Args:
            sender (JsonTypes.Object): The ``sender`` of the event.

        Returns:
            bool: Whether the sender is a maintainer.
        """
        login = sender.get("login")
        if sender.get("type") != "User" or not isinstance(login, str):
            self.logger.debug("The sender is not a User.")
            return False
        result = self.gh.run(["api", f"repos/{self.repo}/collaborators/{login}/permission"])
        if result.returncode != 0:
            self.logger.warning("The permission of the sender cannot be read.")
            return False
        return self._dict(json.loads(result.stdout)).get("role_name") in self.ROLES

    def _put_label(self, number: int) -> None:
        """Put the approval label back on an issue.

        Args:
            number (int): The number of the issue.
        """
        path = f"repos/{self.repo}/issues/{number}/labels"
        self.gh.output(["api", "-X", "POST", path, "-f", f"labels[]={self.LABEL}", "--silent"])
        self.logger.info("Put the approval label back on #%d.", number)

    def _report(self, number: int, text: str) -> None:
        """Comment a report on the issue, emit it and append it to the step summary.

        Args:
            number (int): The number of the issue to comment on.
            text (str): The text of the report.
        """
        self.gh.output(
            ["api", "-X", "POST", f"repos/{self.repo}/issues/{number}/comments", "-f", f"body={text}", "--silent"]
        )
        self.logger.info("Reported on #%d.", number)
        self.emit(text)
        if self.summary:
            with open(self.summary, "a", encoding="utf-8") as handle:
                handle.write(text + "\n\n")

    def _board(self) -> Dict[str, str]:
        """Read the board's id, status field id and Backlog option id, once.

        Returns:
            Dict[str, str]: The ids of the project, its status field and its Backlog option.

        Raises:
            SEApprovalBoardOptionMissing: The board has no Backlog option.
        """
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
        self.logger.error("The board %r has no %r option.", self.project_title, self.BACKLOG)
        raise SEApprovalBoardOptionMissing(f"The board {self.project_title!r} has no {self.BACKLOG!r} option.")

    def _move_back(self, card: str) -> None:
        """Move one card to Backlog.

        Args:
            card (str): The id of the card.
        """
        board = self._board()
        strings = {"project": board["project"], "item": card, "field": board["field"], "option": board["option"]}
        self._graphql(self.MOVE, strings, self.project_token)
        self.logger.info("Moved a card back to Backlog.")
        self.emit(f"Moved card {card} back to {self.BACKLOG}.")

    def _revert(self, number: int, cause: str, restore_label: bool, cards: List[Tuple[str, str]]) -> None:
        """Put the label back and the cards in Backlog, and report it once.

        Args:
            number (int): The number of the issue.
            cause (str): The sentence that says what was undone.
            restore_label (bool): Whether the approval label must be put back.
            cards (List[Tuple[str, str]]): The id and status of each card to move back.
        """
        self.logger.debug("Reverting #%d: %d cards to move.", number, len(cards))
        done: List[str] = []
        if restore_label:
            self._put_label(number)
            done.append(f"The label `{self.LABEL}` was put back.")
        if cards:
            done.append(f"The card was moved back to `{self.BACKLOG}`.")
        self._report(number, " ".join([cause, *done, self.CITATION]))
        for card, _ in cards:
            self._move_back(card)
        self.logger.info("Reverted #%d.", number)

    def _missing_token(self) -> int:
        """Print the error of an empty PROJECT_TOKEN and return the failing exit code.

        Returns:
            int: The exit code, 1.
        """
        self.logger.info("PROJECT_TOKEN is empty.")
        self.emit("::error::PROJECT_TOKEN is empty, so the board was not read or changed.")
        return 1

    def _on_label(self, event: JsonTypes.Object) -> int:
        """Answer an ``issues`` event.

        Args:
            event (JsonTypes.Object): The ``issues`` event payload.

        Returns:
            int: The exit code.
        """
        action = event.get("action")
        label = self._dict(event.get("label")).get("name")
        number = self._dict(event.get("issue")).get("number")
        if action not in ("labeled", "unlabeled") or label != self.LABEL or not isinstance(number, int):
            self.logger.debug("The event is not about the approval label.")
            return 0
        sender = self._dict(event.get("sender"))
        actor = str(sender.get("login"))
        if action == "unlabeled":
            if self._is_maintainer(sender):
                self.emit(f"`{actor}` is a maintainer: the removal stands.")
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

    def _on_status(self, event: JsonTypes.Object) -> int:
        """Answer a ``projects_v2_item`` event relayed by ``repository_dispatch``.

        Args:
            event (JsonTypes.Object): The ``repository_dispatch`` event payload.

        Returns:
            int: The exit code.
        """
        payload = self._dict(event.get("client_payload"))
        item = self._dict(payload.get("projects_v2_item"))
        if item.get("content_type") != "Issue" or payload.get("action") == "deleted":
            self.logger.debug("The event is not about an issue card.")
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
            self.logger.debug("The card is not an issue of this repository outside Backlog.")
            return 0
        if content.get("state") != "OPEN" or self.LABEL not in self._labels(content):
            self.logger.debug("The issue is closed or holds no approval label.")
            return 0
        actor = self._dict(payload.get("sender")).get("login")
        cause = f"`{actor}` moved the card of #{number} to `{status}` while the label `{self.LABEL}` is on."
        self._revert(number, cause, False, [(str(node["id"]), status)])
        return 0

    def _labelled_issues(self) -> List[int]:
        """Return every open issue that holds the label, page by page.

        Returns:
            List[int]: The issue numbers.
        """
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
                self.logger.debug("Read %d labelled issues.", len(numbers))
                return numbers
            cursor = str(page["endCursor"])

    def _sweep(self) -> int:
        """Check every open labelled issue.

        Returns:
            int: The exit code.
        """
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
        self.logger.info("The sweep is done.")
        return 0

    ############################
    # Publicly Exposed Methods #
    ############################

    def guard(self, event_name: str, event: JsonTypes.Object) -> int:
        """Answer one event.

        Args:
            event_name (str): ``issues``, ``repository_dispatch``, ``schedule`` or ``workflow_dispatch``.
            event (JsonTypes.Object): The event payload.

        Returns:
            int: The exit code: 1 when PROJECT_TOKEN is empty and the board had to be read, else 0.

        Notes:
            - **Backlog is the only status allowed while the label is on**, so a maintainer's move is reverted too.
            - An event the guard does not know makes no gh call.
        """
        self.logger.debug("Answering a %s event.", event_name)
        match event_name:
            case "issues":
                return self._on_label(event)
            case "repository_dispatch":
                return self._on_status(event)
            case "schedule" | "workflow_dispatch":
                return self._sweep()
        return 0
