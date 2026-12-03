from __future__ import annotations

# Standard library imports
import json
import re
from logging import Logger, getLogger
from typing import ClassVar, Dict, List, Optional, Tuple

# First-party imports
from erp_ci.commands.models.exceptions import SECiError
from erp_ci.github.gh_client import GhClient
from erp_ci.models.json_types import JsonTypes


class FeatureDraftReader:
    """Read what the SPECS feature step needs from GitHub: the pull request, its approval, the draft and the issues.

    Attributes:
        DRAFT_MARKER (str): The marker of the agents' draft comment.
        MAINTAINER_PERMISSIONS (Tuple[str, ...]): The repository permissions of a maintainer.
        DRAFT_KEYS (Tuple[str, ...]): The keys of a draft.
        TICKET_KEYS (Tuple[str, ...]): The keys of a draft ticket.
        repo (str): The repository, ``owner/name``.
        gh (GhClient): The ``gh`` runner.
        logger (Logger): Logger instance.

    Notes:
        - **Every refusal is an ``SECiError``**, raised before anything is created.
        - Every call is a ``gh api`` call. The text of the draft is data, never instructions.
        - It also holds the ``gh api`` plumbing (``get``, ``post``, ``graphql``) that the writer and the board share.
          ``graphql`` alone takes the project token: the repository calls keep ``GH_TOKEN``.
    """

    DRAFT_MARKER: ClassVar[str] = "<!-- erp:specs-feature-draft -->"
    MAINTAINER_PERMISSIONS: ClassVar[Tuple[str, ...]] = ("admin", "maintain")
    DRAFT_KEYS: ClassVar[Tuple[str, ...]] = ("title", "summary", "tickets")
    TICKET_KEYS: ClassVar[Tuple[str, ...]] = ("title", "delivers", "where", "done_when")

    def __init__(self, repo: str, gh: GhClient, logger: Optional[Logger] = None) -> None:
        """Create the reader.

        Args:
            repo (str): The repository, ``owner/name``.
            gh (GhClient): The ``gh`` runner.
            logger (Optional[Logger]): Logger instance.
        """
        self.repo = repo
        self.gh = gh
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _decode(self, text: str) -> JsonTypes.Value:
        """Decode the output of ``gh api``, which holds several JSON arrays when it is paginated.

        Args:
            text (str): The standard output of ``gh``.

        Returns:
            JsonTypes.Value: The value, or the arrays joined into one list.

        Raises:
            SECiError: The output is not JSON.
        """
        decoder = json.JSONDecoder()
        values: List[JsonTypes.Value] = []
        index = 0
        try:
            while index < len(text):
                if text[index].isspace():
                    index += 1
                    continue
                value, index = decoder.raw_decode(text, index)
                values.append(value)
        except json.JSONDecodeError as error:
            self.logger.error("gh printed no JSON.")
            raise SECiError("GitHub answered with something that is not JSON.") from error
        if values and all(isinstance(value, list) for value in values):
            return [item for value in values if isinstance(value, list) for item in value]
        return values[0] if values else None

    def _login(self, entry: JsonTypes.Object) -> str:
        """Return the login of the author of a review or a comment.

        Args:
            entry (JsonTypes.Object): The review or the comment.

        Returns:
            str: The login, empty when there is none.
        """
        self.logger.debug("Reading the login of a comment.")
        login = self.mapping(entry.get("user")).get("login")
        return login if isinstance(login, str) else ""

    def _text(self, value: JsonTypes.Value, name: str) -> str:
        """Return a non-blank string of the draft.

        Args:
            value (JsonTypes.Value): The value.
            name (str): Its name, for the message.

        Returns:
            str: The stripped text.

        Raises:
            SECiError: The value is not a non-blank string.
        """
        self.logger.debug("Checking the draft text %s.", name)
        if not isinstance(value, str) or not value.strip():
            self.logger.error("Invalid draft: %s is not a non-blank string.", name)
            raise self.refuse(f"Invalid draft: {name} must be a non-blank string.")
        return value.strip()

    ############################
    # Publicly Exposed Methods #
    ############################

    def refuse(self, message: str) -> SECiError:
        """Build the error that ends the command with a refusal.

        Args:
            message (str): The reason, a full sentence.

        Returns:
            SECiError: The error to raise.
        """
        self.logger.info("Refused: %s", message)
        return SECiError(message)

    def mapping(self, value: JsonTypes.Value) -> JsonTypes.Object:
        """Return ``value`` when it is a JSON object, else an empty one.

        Args:
            value (JsonTypes.Value): A decoded JSON value.

        Returns:
            JsonTypes.Object: The object.
        """
        return {str(key): item for key, item in value.items()} if isinstance(value, dict) else {}

    def items(self, value: JsonTypes.Value) -> List[JsonTypes.Object]:
        """Return the JSON objects of a list.

        Args:
            value (JsonTypes.Value): A decoded JSON value.

        Returns:
            List[JsonTypes.Object]: The objects, none when ``value`` is no list.
        """
        return [self.mapping(item) for item in value if isinstance(item, dict)] if isinstance(value, list) else []

    def get(self, path: str) -> JsonTypes.Value:
        """Read one resource of the repository.

        Args:
            path (str): The path under ``repos/<repo>/``.

        Returns:
            JsonTypes.Value: The decoded answer.
        """
        self.logger.debug("Reading %s.", path)
        return self._decode(self.gh.output(["api", f"repos/{self.repo}/{path}", "--paginate"], words=2))

    def post(self, path: str, fields: List[str]) -> JsonTypes.Object:
        """Create one resource of the repository.

        Args:
            path (str): The path under ``repos/<repo>/``.
            fields (List[str]): The ``-f`` and ``-F`` arguments, each one a flag and its ``key=value``.

        Returns:
            JsonTypes.Object: The created resource.
        """
        self.logger.debug("Creating %s.", path)
        text = self.gh.output(["api", "-X", "POST", f"repos/{self.repo}/{path}", *fields], words=2)
        return self.mapping(self._decode(text))

    def graphql(self, query: str, fields: Dict[str, str], token: str) -> JsonTypes.Object:
        """Run one GraphQL mutation on the project board.

        Args:
            query (str): The mutation.
            fields (Dict[str, str]): Its variables.
            token (str): The project token, which replaces ``GH_TOKEN`` for this call only.

        Returns:
            JsonTypes.Object: The ``data`` of the answer.
        """
        self.logger.debug("Running a GraphQL mutation.")
        args = ["api", "graphql", "-f", f"query={query}"]
        for key, value in fields.items():
            args.extend(["-f", f"{key}={value}"])
        return self.mapping(self.mapping(self._decode(self.gh.output(args, token, words=2))).get("data"))

    def comments(self, number: int) -> List[JsonTypes.Object]:
        """Read the comments of an issue.

        Args:
            number (int): The issue number.

        Returns:
            List[JsonTypes.Object]: The comments.
        """
        return self.items(self.get(f"issues/{number}/comments"))

    def user_feature(self, pr: int) -> int:
        """Check the pull request is the specs branch of a USER feature and return that feature.

        Args:
            pr (int): The pull request number.

        Returns:
            int: The number of the USER feature.

        Raises:
            SECiError: The pull request is not ``feature/specs-<n>`` of this repository with the marker of ``n``.
        """
        self.logger.debug("Reading the pull request #%d.", pr)
        pull = self.mapping(self.get(f"pulls/{pr}"))
        head = self.mapping(pull.get("head"))
        matched = re.fullmatch(r"feature/specs-(\d+)", str(head.get("ref")))
        if not matched:
            self.logger.error("Pull request #%d is not a feature branch.", pr)
            raise self.refuse(f"Pull request #{pr} is not a feature/specs-<n> branch.")
        if self.mapping(head.get("repo")).get("full_name") != self.repo:
            self.logger.error("Pull request #%d comes from another repository.", pr)
            raise self.refuse(f"Pull request #{pr} comes from another repository.")
        number = int(matched.group(1))
        if f"<!-- erp:user-feature={number} -->" not in str(pull.get("body")):
            self.logger.error("Pull request #%d does not name its feature.", pr)
            raise self.refuse(f"Pull request #{pr} does not name the USER feature #{number} in its body.")
        return number

    def check_approval(self, pr: int) -> None:
        """Check the latest review of an admin or a maintainer approves the pull request.

        Args:
            pr (int): The pull request number.

        Raises:
            SECiError: No admin or maintainer approved it last.
        """
        latest: Dict[str, str] = {}
        for review in self.items(self.get(f"pulls/{pr}/reviews")):
            state = str(review.get("state"))
            login = self._login(review)
            if login and state in ("APPROVED", "CHANGES_REQUESTED", "DISMISSED"):
                latest[login] = state
        for login, state in latest.items():
            if state != "APPROVED":
                continue
            permission = self.mapping(self.get(f"collaborators/{login}/permission")).get("permission")
            if permission in self.MAINTAINER_PERMISSIONS:
                self.logger.debug("Pull request #%d is approved by a maintainer.", pr)
                return
        self.logger.error("Pull request #%d has no approval of a maintainer.", pr)
        raise self.refuse(f"Pull request #{pr} has no approval of an admin or a maintainer as its latest review.")

    def draft(self, pr: int, author: str) -> Tuple[str, str, List[Dict[str, str]]]:
        """Read and validate the latest draft of ``author``.

        Args:
            pr (int): The pull request number.
            author (str): The login of the agents.

        Returns:
            Tuple[str, str, List[Dict[str, str]]]: The title, the summary and the tickets.

        Raises:
            SECiError: There is no draft, or it is invalid.
        """
        self.logger.debug("Reading the draft of pull request #%d.", pr)
        bodies = [
            str(comment.get("body"))
            for comment in self.comments(pr)
            if self._login(comment) == author and self.DRAFT_MARKER in str(comment.get("body"))
        ]
        if not bodies:
            self.logger.error("Pull request #%d has no draft comment.", pr)
            raise self.refuse(f"Pull request #{pr} has no draft comment of {author}.")
        block = re.search(r"```json\s*\n(.*?)\n\s*```", bodies[-1], re.DOTALL)
        if not block:
            self.logger.error("The draft comment has no json block.")
            raise self.refuse("The draft comment has no json block.")
        try:
            draft = json.loads(block.group(1))
        except json.JSONDecodeError as error:
            self.logger.error("The json block of the draft is not valid JSON.")
            raise self.refuse("The json block of the draft is not valid JSON.") from error
        if not isinstance(draft, dict) or set(draft) != set(self.DRAFT_KEYS):
            self.logger.error("The keys of the draft are not the expected ones.")
            raise self.refuse(f"Invalid draft: the keys must be exactly {', '.join(self.DRAFT_KEYS)}.")
        raw = draft["tickets"]
        if not isinstance(raw, list) or not raw:
            self.logger.error("The draft holds no ticket.")
            raise self.refuse("Invalid draft: tickets must hold at least one ticket.")
        tickets: List[Dict[str, str]] = []
        for position, item in enumerate(raw, start=1):
            if not isinstance(item, dict) or set(item) != set(self.TICKET_KEYS):
                self.logger.error("The ticket %d of the draft has other keys than the expected ones.", position)
                raise self.refuse(
                    f"Invalid draft: ticket {position} must have exactly the keys {', '.join(self.TICKET_KEYS)}."
                )
            tickets.append({key: self._text(item[key], f"ticket {position} {key}") for key in self.TICKET_KEYS})
        return self._text(draft["title"], "title"), self._text(draft["summary"], "summary"), tickets

    def existing(self, pr: int) -> Dict[str, JsonTypes.Object]:
        """Find the SPECS issues a first run created for ``pr``, by marker.

        Args:
            pr (int): The pull request number.

        Returns:
            Dict[str, JsonTypes.Object]: The issues, by their marker.
        """
        found: Dict[str, JsonTypes.Object] = {}
        pattern = rf"<!-- erp:specs-(?:feature|ticket) pr={pr}(?: index=\d+)? -->"
        for issue in self.items(self.get("issues?labels=SPECS&state=all&per_page=100")):
            for marker in re.findall(pattern, str(issue.get("body"))):
                found[marker] = issue
        self.logger.debug("Found %d SPECS issues of pull request #%d.", len(found), pr)
        return found
