from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from time import time
from typing import ClassVar, Dict, List, Optional, Type

# Third-party imports
import httpx
import jwt
from pydantic import BaseModel, JsonValue, ValidationError

# First-party imports
from erp_devops.storage.bases.base import BaseRepository
from erp_devops.storage.exceptions import SEGithubNotAnsweringError, SEGithubRefusedError, SESecretUnreadableError
from erp_models.configuration.github.app import GithubAppConfig
from erp_models.records.github.exceptions import SEInvalidGithubInstallationTokenException
from erp_models.records.github.installation_token import GithubInstallationToken
from erp_models.records.github.issue.draft import GithubIssueDraft
from erp_models.records.github.issue.query import GithubIssueQuery
from erp_models.records.github.issue.sub_issue_link import GithubSubIssueLink
from erp_models.schema.requests.github.read.exceptions import SEInvalidReadIssueException
from erp_models.schema.requests.github.read.issue import ReadIssue


class UserTicketRepository(BaseRepository[ReadIssue, int, GithubIssueDraft, GithubSubIssueLink, GithubIssueQuery]):
    """Create, read, link and list the GitHub issues of the users' tickets, as the intake's GitHub App (D435).

    Attributes:
        API_VERSION (str): The GitHub API version sent on every call.
        SEARCH_PAGE_SIZE (int): How many issues one search page holds, the most GitHub gives.
        SEARCH_PAGE_MAX (int): How many search pages are read at most, GitHub's search stops at 1000 results.
        JWT_BACKDATE_S (int): How far the JWT's ``iat`` is set in the past, for clock drift, in seconds.
        JWT_LIFETIME_S (int): How long the JWT lives after its ``iat``, in seconds, so 600 at most for GitHub.
        config (GithubAppConfig): How to reach GitHub.
        secrets_dir (Path): The folder that holds one file per secret, the App's private key included.
        logger (Logger): Logger instance.

    Notes:
        - **Never logged or quoted: the JWT, the installation token, the key and the text of a request.** An error
          log holds the type of the exception or the HTTP status only.
        - Each call mints a JWT from the private key, exchanges it for an installation token, then calls the API:
          nothing is cached and nothing is retried, the service layer retries.
        - A ticket is never removed: ``delete`` raises ``SEOperationNotSupportedError``.
        - An ``httpx.AsyncClient`` is opened per call, so the class has no ``start`` or ``stop``.
        - The helpers are private methods of this class: the two GitHub repositories share no helper class (D576).
    """

    API_VERSION: ClassVar[str] = "2022-11-28"
    SEARCH_PAGE_SIZE: ClassVar[int] = 100
    SEARCH_PAGE_MAX: ClassVar[int] = 10
    JWT_BACKDATE_S: ClassVar[int] = 60
    JWT_LIFETIME_S: ClassVar[int] = 540

    def __init__(self, config: GithubAppConfig, secrets_dir: Path, logger: Optional[Logger] = None) -> None:
        """Initialise the repository.

        Args:
            config (GithubAppConfig): How to reach GitHub.
            secrets_dir (Path): The folder that holds one file per secret, the App's private key included.
            logger (Optional[Logger]): Logger instance.
        """
        self.config = config
        self.secrets_dir = secrets_dir
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _headers(self, bearer: str) -> Dict[str, str]:
        """Build the headers of a call.

        Args:
            bearer (str): The JWT or the installation token.

        Returns:
            Dict[str, str]: The headers, which hold the secret.
        """
        return {
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": self.API_VERSION,
            "Authorization": f"Bearer {bearer}",
        }

    def _repo_path(self, suffix: str) -> str:
        """Build the path of a repository endpoint.

        Args:
            suffix (str): The path after the repository.

        Returns:
            str: The path, starting with a slash.
        """
        return f"/repos/{self.config.owner}/{self.config.repository}/{suffix}"

    def _refuse(self, reason: str) -> SEGithubRefusedError:
        """Build the exception for a refusal.

        Args:
            reason (str): The reason, never a secret or a request text.

        Returns:
            SEGithubRefusedError: The exception to raise.
        """
        return SEGithubRefusedError(f"GitHub refused the call. {reason}.")

    def _not_answering(self, reason: str) -> SEGithubNotAnsweringError:
        """Build the exception for an unanswered call.

        Args:
            reason (str): The reason, never a secret or a request text.

        Returns:
            SEGithubNotAnsweringError: The exception to raise.
        """
        return SEGithubNotAnsweringError(f"GitHub did not answer the call. {reason}.")

    def _unreadable(self, key: str, reason: str) -> SESecretUnreadableError:
        """Build the exception for an unreadable secret.

        Args:
            key (str): The key that was asked.
            reason (str): The reason, never the value.

        Returns:
            SESecretUnreadableError: The exception to raise.
        """
        return SESecretUnreadableError(f"Cannot read the secret {key!r}. {reason}.")

    def _read_private_key(self) -> str:
        """Read the App's private key from the secrets folder.

        Returns:
            str: The key without its surrounding whitespace, a secret.

        Raises:
            SESecretUnreadableError: If the key is not a plain file name, or the file is missing, unreadable or empty.
        """
        key = self.config.private_key_key
        self.logger.debug("Reading the secret %r.", key)
        if not key or key in (".", "..") or Path(key).name != key or "\\" in key:
            self.logger.error("Cannot read the secret %r: The key must be a plain file name.", key)
            raise self._unreadable(key, "The key must be a plain file name")
        try:
            value = (self.secrets_dir / key).read_text(encoding="utf-8").strip()
        except (OSError, UnicodeDecodeError) as error:
            self.logger.error("Cannot read the secret %r: The file is unreadable (%s).", key, type(error).__name__)
            raise self._unreadable(key, f"The file is unreadable ({type(error).__name__})") from error
        if not value:
            self.logger.error("Cannot read the secret %r: The file is empty.", key)
            raise self._unreadable(key, "The file is empty")
        self.logger.info("Read the secret %r.", key)
        return value

    def _app_jwt(self) -> str:
        """Mint the App's JWT, signed with RS256.

        Returns:
            str: The JWT, a secret.

        Raises:
            SEGithubRefusedError: If ``app_id`` is not set, or the key cannot sign.
            SESecretUnreadableError: If the private key cannot be read.
        """
        if self.config.app_id is None:
            self.logger.error("GitHub refused the call: The App id is not set.")
            raise self._refuse("The App id is not set")
        key = self._read_private_key()
        issued_at = int(time()) - self.JWT_BACKDATE_S
        claims = {"iat": issued_at, "exp": issued_at + self.JWT_LIFETIME_S, "iss": str(self.config.app_id)}
        try:
            return jwt.encode(claims, key, algorithm="RS256")
        except (ValueError, TypeError, jwt.PyJWTError) as error:
            self.logger.error("GitHub refused the call: The private key cannot sign (%s).", type(error).__name__)
            raise self._refuse(f"The private key cannot sign ({type(error).__name__})") from error

    def _kept_fields(self, model: Type[BaseModel], response: httpx.Response) -> Dict[str, JsonValue]:
        """Read, from an answer, the fields a model keeps.

        Args:
            model (Type[BaseModel]): The model that will hold them.
            response (httpx.Response): The successful answer.

        Returns:
            Dict[str, JsonValue]: The fields of the model that the answer holds.

        Raises:
            SEGithubRefusedError: If the answer is not a JSON object.
        """
        try:
            data = response.json()
        except ValueError as error:
            self.logger.error("GitHub refused the call: The answer is not JSON (%s).", type(error).__name__)
            raise self._refuse(f"The answer is not JSON ({type(error).__name__})") from error
        if not isinstance(data, dict):
            self.logger.error("GitHub refused the call: The answer is not a JSON object.")
            raise self._refuse("The answer is not a JSON object")
        return {name: data[name] for name in model.model_fields if name in data}

    def _check(self, response: httpx.Response) -> None:
        """Map a non-2xx answer to its exception.

        Args:
            response (httpx.Response): The answer.

        Raises:
            SEGithubNotAnsweringError: On a 5xx or a 429.
            SEGithubRefusedError: On any other non-2xx status.
        """
        status = response.status_code
        if 200 <= status < 300:
            return
        if status >= 500 or status == 429:
            self.logger.error("GitHub did not answer the call: HTTP %s.", status)
            raise self._not_answering(f"HTTP {status}")
        self.logger.error("GitHub refused the call: HTTP %s.", status)
        raise self._refuse(f"HTTP {status}")

    def _token_of(self, response: httpx.Response) -> str:
        """Read the installation token from an answer.

        Args:
            response (httpx.Response): The successful answer.

        Returns:
            str: The installation token, a secret.

        Raises:
            SEGithubRefusedError: If the answer holds no valid token.
        """
        try:
            token = GithubInstallationToken.model_validate(self._kept_fields(GithubInstallationToken, response)).token
        except (ValidationError, SEInvalidGithubInstallationTokenException) as error:
            self.logger.error("GitHub refused the call: The answer is not valid (%s).", type(error).__name__)
            raise self._refuse(f"The answer is not valid ({type(error).__name__})") from error
        if not token:
            self.logger.error("GitHub refused the call: The answer holds no token.")
            raise self._refuse("The answer holds no token")
        return token

    def _issue_of(self, response: httpx.Response) -> ReadIssue:
        """Read one issue from an answer.

        Args:
            response (httpx.Response): The successful answer.

        Returns:
            ReadIssue: The issue.

        Raises:
            SEGithubRefusedError: If the answer is not a valid issue.
        """
        try:
            data: JsonValue = response.json()
        except ValueError as error:
            self.logger.error("GitHub refused the call: The answer is not JSON (%s).", type(error).__name__)
            raise self._refuse(f"The answer is not JSON ({type(error).__name__})") from error
        return self._read_issue_of(data)

    def _read_issue_of(self, data: JsonValue) -> ReadIssue:
        """Read the fields of an issue from one issue of an answer.

        Args:
            data (JsonValue): One issue, as GitHub sends it.

        Returns:
            ReadIssue: The identifier, the number, the label names, the time of the last change and the address.

        Raises:
            SEGithubRefusedError: If the issue is not a JSON object or is not valid.
        """
        if not isinstance(data, dict):
            self.logger.error("GitHub refused the call: The answer holds an issue that is not a JSON object.")
            raise self._refuse("The answer holds an issue that is not a JSON object")
        raw_labels = data.get("labels")
        names: List[JsonValue] = []
        for label in raw_labels if isinstance(raw_labels, list) else []:
            names.append(label.get("name") if isinstance(label, dict) else label)
        fields: Dict[str, JsonValue] = {
            "number": data.get("number"),
            "labels": names,
            "updated_at": data.get("updated_at"),
        }
        for name in ("id", "html_url"):
            if name in data:
                fields[name] = data[name]
        try:
            return ReadIssue.model_validate(fields)
        except (ValidationError, SEInvalidReadIssueException) as error:
            self.logger.error("GitHub refused the call: The answer is not valid (%s).", type(error).__name__)
            raise self._refuse(f"The answer is not valid ({type(error).__name__})") from error

    def _items_of(self, response: httpx.Response) -> List[JsonValue]:
        """Read the issues of a search answer.

        Args:
            response (httpx.Response): The successful answer.

        Returns:
            List[JsonValue]: The ``items`` of the answer.

        Raises:
            SEGithubRefusedError: If the answer is not a JSON object with a list of items.
        """
        try:
            data = response.json()
        except ValueError as error:
            self.logger.error("GitHub refused the call: The answer is not JSON (%s).", type(error).__name__)
            raise self._refuse(f"The answer is not JSON ({type(error).__name__})") from error
        items = data.get("items") if isinstance(data, dict) else None
        if not isinstance(items, list):
            self.logger.error("GitHub refused the call: The answer holds no list of issues.")
            raise self._refuse("The answer holds no list of issues")
        return items

    async def _send(
        self, client: httpx.AsyncClient, path: str, bearer: str, body: Dict[str, JsonValue]
    ) -> httpx.Response:
        """Send one POST and check its status.

        Args:
            client (httpx.AsyncClient): The open client.
            path (str): The path to post to.
            bearer (str): The JWT or the installation token.
            body (Dict[str, JsonValue]): The JSON body, never logged.

        Returns:
            httpx.Response: The successful answer.

        Raises:
            SEGithubNotAnsweringError: If GitHub cannot be reached, times out, answers a 5xx or a 429.
            SEGithubRefusedError: On any other non-2xx status.
        """
        self.logger.debug("Posting to %s.", path)
        try:
            response = await client.post(path, headers=self._headers(bearer), json=body)
        except httpx.TransportError as error:
            self.logger.error("GitHub did not answer the call: %s.", type(error).__name__)
            raise self._not_answering(type(error).__name__) from error
        self._check(response)
        return response

    async def _installation_token(self, client: httpx.AsyncClient) -> str:
        """Exchange a JWT for an installation token.

        Args:
            client (httpx.AsyncClient): The open client.

        Returns:
            str: The installation token, a secret.

        Raises:
            SEGithubNotAnsweringError: If GitHub cannot be reached, times out, answers a 5xx or a 429.
            SEGithubRefusedError: If a setting is missing or GitHub answers another non-2xx status.
            SESecretUnreadableError: If the private key cannot be read.
        """
        if self.config.installation_id is None:
            self.logger.error("GitHub refused the call: The installation id is not set.")
            raise self._refuse("The installation id is not set")
        app_jwt = self._app_jwt()
        self.logger.debug("Asking an installation token.")
        exchange = await self._send(
            client, f"/app/installations/{self.config.installation_id}/access_tokens", app_jwt, {}
        )
        return self._token_of(exchange)

    async def _post(self, path: str, body: Dict[str, JsonValue]) -> httpx.Response:
        """Exchange a JWT for an installation token, then post with it.

        Args:
            path (str): The path to post to.
            body (Dict[str, JsonValue]): The JSON body, never logged.

        Returns:
            httpx.Response: The successful answer.

        Raises:
            SEGithubNotAnsweringError: If GitHub cannot be reached, times out, answers a 5xx or a 429.
            SEGithubRefusedError: If a setting is missing or GitHub answers another non-2xx status.
            SESecretUnreadableError: If the private key cannot be read.
        """
        async with httpx.AsyncClient(base_url=self.config.api_url, timeout=self.config.timeout_s) as client:
            token = await self._installation_token(client)
            return await self._send(client, path, token, body)

    async def _get(self, path: str, params: Dict[str, str]) -> httpx.Response:
        """Exchange a JWT for an installation token, then read with it.

        Args:
            path (str): The path to read.
            params (Dict[str, str]): The query of the call.

        Returns:
            httpx.Response: The answer, whatever its status: the caller checks it.

        Raises:
            SEGithubNotAnsweringError: If GitHub cannot be reached or times out.
            SEGithubRefusedError: If a setting is missing or the token exchange is refused.
            SESecretUnreadableError: If the private key cannot be read.
        """
        async with httpx.AsyncClient(base_url=self.config.api_url, timeout=self.config.timeout_s) as client:
            token = await self._installation_token(client)
            self.logger.debug("Reading %s.", path)
            try:
                return await client.get(path, headers=self._headers(token), params=params)
            except httpx.TransportError as error:
                self.logger.error("GitHub did not answer the call: %s.", type(error).__name__)
                raise self._not_answering(type(error).__name__) from error

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: GithubIssueDraft) -> ReadIssue:
        """Open an issue.

        Args:
            payload (GithubIssueDraft): The title, body and labels.

        Returns:
            ReadIssue: The issue GitHub created, with its id and address.

        Raises:
            SEGithubNotAnsweringError: If GitHub cannot be reached, times out, answers a 5xx or a 429.
            SEGithubRefusedError: If a setting is missing, GitHub answers another non-2xx status or the answer is
                not valid.
            SESecretUnreadableError: If the private key cannot be read.
        """
        self.logger.info("Start creating an issue.")
        labels: List[JsonValue] = [str(label.value) for label in payload.labels]
        response = await self._post(
            self._repo_path("issues"), {"title": payload.title, "body": payload.body, "labels": labels}
        )
        issue = self._issue_of(response)
        self.logger.info("Created the issue %d.", issue.number)
        return issue

    async def read(self, key: Optional[int] = None) -> Optional[ReadIssue]:
        """Read one issue of the repository.

        Args:
            key (Optional[int]): The number of the issue, ``None`` reads nothing.

        Returns:
            Optional[ReadIssue]: The issue, or ``None`` when no key is given or GitHub does not know it.

        Raises:
            SEGithubNotAnsweringError: If GitHub cannot be reached, times out, answers a 5xx or a 429.
            SEGithubRefusedError: If a setting is missing, GitHub answers another non-2xx status or the answer is
                not valid.
            SESecretUnreadableError: If the private key cannot be read.
        """
        self.logger.info("Start reading the issue %s.", key)
        if key is None:
            self.logger.debug("No issue asked for, nothing to read.")
            return None
        response = await self._get(self._repo_path(f"issues/{key}"), {})
        if response.status_code == 404:
            self.logger.debug("GitHub does not know the issue %d.", key)
            return None
        self._check(response)
        issue = self._issue_of(response)
        self.logger.info("Read the issue %d.", key)
        return issue

    async def update(self, key: int, change: GithubSubIssueLink) -> ReadIssue:
        """Link an issue as a sub-issue of another.

        Args:
            key (int): The number of the parent issue.
            change (GithubSubIssueLink): The sub-issue to attach.

        Returns:
            ReadIssue: The parent issue of GitHub's answer.

        Raises:
            SEGithubNotAnsweringError: If GitHub cannot be reached, times out, answers a 5xx or a 429.
            SEGithubRefusedError: If a setting is missing, GitHub answers another non-2xx status or the answer is
                not valid.
            SESecretUnreadableError: If the private key cannot be read.
        """
        self.logger.info("Start linking a sub-issue to the issue %d.", key)
        response = await self._post(self._repo_path(f"issues/{key}/sub_issues"), {"sub_issue_id": change.sub_issue_id})
        parent = self._issue_of(response)
        self.logger.info("Linked a sub-issue to the issue %d.", key)
        return parent

    async def delete(self, key: int) -> None:
        """Refuse an operation this repository does not support.

        Args:
            key (int): The number of the issue.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start delete of the issue %d, which is not supported.", key)
        raise self._unsupported("delete")

    async def list(self, query: Optional[GithubIssueQuery] = None) -> List[ReadIssue]:
        """List the issues that carry one label, page by page.

        Args:
            query (Optional[GithubIssueQuery]): The label the issues must carry, ``None`` lists nothing.

        Returns:
            List[ReadIssue]: The issues found, at most ``SEARCH_PAGE_SIZE * SEARCH_PAGE_MAX`` of them.

        Raises:
            SEGithubNotAnsweringError: If GitHub cannot be reached, times out, answers a 5xx or a 429.
            SEGithubRefusedError: If a setting is missing, GitHub answers another non-2xx status or the answer is
                not valid.
            SESecretUnreadableError: If the private key cannot be read.
        """
        self.logger.info("Start listing the issues of a label.")
        if query is None:
            self.logger.debug("No label asked for, nothing to list.")
            return []
        search = f'repo:{self.config.owner}/{self.config.repository} is:issue label:"{query.label}"'
        issues: List[ReadIssue] = []
        for page in range(1, self.SEARCH_PAGE_MAX + 1):
            response = await self._get(
                "/search/issues", {"q": search, "per_page": str(self.SEARCH_PAGE_SIZE), "page": str(page)}
            )
            self._check(response)
            found = self._items_of(response)
            issues.extend(self._read_issue_of(item) for item in found)
            if len(found) < self.SEARCH_PAGE_SIZE:
                break
        self.logger.info("Read %d issues of a label.", len(issues))
        return issues
