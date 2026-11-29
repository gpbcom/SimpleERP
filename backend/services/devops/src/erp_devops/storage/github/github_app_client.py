from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from time import time
from typing import ClassVar, Dict, List, Optional, Type

# Third-party imports
import httpx
import jwt
from pydantic import BaseModel, JsonValue, ValidationError

# First-party imports
from erp_devops.models.config.intake.github_app_config import GithubAppConfig
from erp_devops.models.github.advisories.github_advisory import GithubAdvisory
from erp_devops.models.github.advisories.github_advisory_draft import GithubAdvisoryDraft
from erp_devops.models.github.github_installation_token import GithubInstallationToken
from erp_devops.models.github.issues.github_issue import GithubIssue
from erp_devops.models.github.issues.github_issue_draft import GithubIssueDraft
from erp_devops.models.reads.exceptions import SEInvalidReadIssueException
from erp_devops.models.reads.read_issue import ReadIssue
from erp_devops.storage.github.exceptions import SEGithubNotAnsweringError, SEGithubRefusedError
from erp_devops.storage.secrets.secret_file_reader import SecretFileReader


class GithubAppClient:
    """Call the GitHub API as the intake's GitHub App (D435).

    Attributes:
        API_VERSION (str): The GitHub API version sent on every call.
        SEARCH_PAGE_SIZE (int): How many issues one search page holds, the most GitHub gives.
        SEARCH_PAGE_MAX (int): How many search pages are read at most, GitHub's search stops at 1000 results.
        JWT_BACKDATE_S (int): How far the JWT's ``iat`` is set in the past, for clock drift, in seconds.
        JWT_LIFETIME_S (int): How long the JWT lives after its ``iat``, in seconds, so 600 at most for GitHub.
        config (GithubAppConfig): How to reach GitHub.
        secrets (SecretFileReader): Where the App's private key is read.
        logger (Logger): Logger instance.

    Notes:
        - **Never logged or quoted: the JWT, the installation token, the key and the text of a request.** An error
          log holds the type of the exception or the HTTP status only.
        - Each call mints a JWT, exchanges it for an installation token, then calls the API: nothing is cached and
          nothing is retried, the service layer retries.
        - An ``httpx.AsyncClient`` is opened per call, so the class has no ``start`` or ``stop``.
    """

    API_VERSION: ClassVar[str] = "2022-11-28"
    SEARCH_PAGE_SIZE: ClassVar[int] = 100
    SEARCH_PAGE_MAX: ClassVar[int] = 10
    JWT_BACKDATE_S: ClassVar[int] = 60
    JWT_LIFETIME_S: ClassVar[int] = 540

    def __init__(self, config: GithubAppConfig, secrets: SecretFileReader, logger: Optional[Logger] = None) -> None:
        """Initialise the client.

        Args:
            config (GithubAppConfig): How to reach GitHub.
            secrets (SecretFileReader): Where the App's private key is read.
            logger (Optional[Logger]): Logger instance.
        """
        self.config = config
        self.secrets = secrets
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
        """Log a refusal and build the exception to raise.

        Args:
            reason (str): The reason, never a secret or a request text.

        Returns:
            SEGithubRefusedError: The exception to raise.
        """
        self.logger.error("GitHub refused the call: %s.", reason)
        return SEGithubRefusedError(f"GitHub refused the call. {reason}.")

    def _not_answering(self, reason: str) -> SEGithubNotAnsweringError:
        """Log an unanswered call and build the exception to raise.

        Args:
            reason (str): The reason, never a secret or a request text.

        Returns:
            SEGithubNotAnsweringError: The exception to raise.
        """
        self.logger.error("GitHub did not answer the call: %s.", reason)
        return SEGithubNotAnsweringError(f"GitHub did not answer the call. {reason}.")

    def _app_jwt(self) -> str:
        """Mint the App's JWT, signed with RS256.

        Returns:
            str: The JWT, a secret.

        Raises:
            SEGithubRefusedError: If ``app_id`` is not set, or the key cannot sign.
        """
        if self.config.app_id is None:
            raise self._refuse("The App id is not set")
        key = self.secrets.read(self.config.private_key_key)
        issued_at = int(time()) - self.JWT_BACKDATE_S
        claims = {"iat": issued_at, "exp": issued_at + self.JWT_LIFETIME_S, "iss": str(self.config.app_id)}
        try:
            return jwt.encode(claims, key, algorithm="RS256")
        except (ValueError, TypeError, jwt.PyJWTError) as error:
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
            raise self._refuse(f"The answer is not JSON ({type(error).__name__})") from error
        if not isinstance(data, dict):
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
            raise self._not_answering(f"HTTP {status}")
        raise self._refuse(f"HTTP {status}")

    def _issue_of(self, response: httpx.Response) -> GithubIssue:
        """Read an issue from an answer.

        Args:
            response (httpx.Response): The successful answer.

        Returns:
            GithubIssue: The issue.

        Raises:
            SEGithubRefusedError: If the answer is not a valid issue.
        """
        try:
            return GithubIssue.model_validate(self._kept_fields(GithubIssue, response))
        except ValidationError as error:
            raise self._refuse(f"The answer is not valid ({type(error).__name__})") from error

    def _read_issue_of(self, data: JsonValue) -> ReadIssue:
        """Read the fields the lists need from one issue of an answer.

        Args:
            data (JsonValue): One issue, as GitHub sends it.

        Returns:
            ReadIssue: The number, the label names and the time of the last change.

        Raises:
            SEGithubRefusedError: If the issue is not a JSON object or is not valid.
        """
        if not isinstance(data, dict):
            raise self._refuse("The answer holds an issue that is not a JSON object")
        raw_labels = data.get("labels")
        names: List[JsonValue] = []
        for label in raw_labels if isinstance(raw_labels, list) else []:
            names.append(label.get("name") if isinstance(label, dict) else label)
        try:
            return ReadIssue.model_validate(
                {"number": data.get("number"), "labels": names, "updated_at": data.get("updated_at")}
            )
        except (ValidationError, SEInvalidReadIssueException) as error:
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
            raise self._refuse(f"The answer is not JSON ({type(error).__name__})") from error
        items = data.get("items") if isinstance(data, dict) else None
        if not isinstance(items, list):
            raise self._refuse("The answer holds no list of issues")
        return items

    def _advisory_of(self, response: httpx.Response) -> GithubAdvisory:
        """Read an advisory from an answer.

        Args:
            response (httpx.Response): The successful answer.

        Returns:
            GithubAdvisory: The advisory.

        Raises:
            SEGithubRefusedError: If the answer is not a valid advisory.
        """
        try:
            return GithubAdvisory.model_validate(self._kept_fields(GithubAdvisory, response))
        except ValidationError as error:
            raise self._refuse(f"The answer is not valid ({type(error).__name__})") from error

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
        except ValidationError as error:
            raise self._refuse(f"The answer is not valid ({type(error).__name__})") from error
        if not token:
            raise self._refuse("The answer holds no token")
        return token

    async def _send(self, client: httpx.AsyncClient, path: str, bearer: str, body: Dict[str, object]) -> httpx.Response:
        """Send one POST and check its status.

        Args:
            client (httpx.AsyncClient): The open client.
            path (str): The path to post to.
            bearer (str): The JWT or the installation token.
            body (Dict[str, object]): The JSON body, never logged.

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
        """
        if self.config.installation_id is None:
            raise self._refuse("The installation id is not set")
        app_jwt = self._app_jwt()
        self.logger.debug("Asking an installation token.")
        exchange = await self._send(
            client, f"/app/installations/{self.config.installation_id}/access_tokens", app_jwt, {}
        )
        return self._token_of(exchange)

    async def _post(self, path: str, body: Dict[str, object]) -> httpx.Response:
        """Exchange a JWT for an installation token, then post with it.

        Args:
            path (str): The path to post to.
            body (Dict[str, object]): The JSON body, never logged.

        Returns:
            httpx.Response: The successful answer.

        Raises:
            SEGithubNotAnsweringError: If GitHub cannot be reached, times out, answers a 5xx or a 429.
            SEGithubRefusedError: If a setting is missing or GitHub answers another non-2xx status.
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
        """
        async with httpx.AsyncClient(base_url=self.config.api_url, timeout=self.config.timeout_s) as client:
            token = await self._installation_token(client)
            self.logger.debug("Reading %s.", path)
            try:
                return await client.get(path, headers=self._headers(token), params=params)
            except httpx.TransportError as error:
                raise self._not_answering(type(error).__name__) from error

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create_issue(self, draft: GithubIssueDraft) -> GithubIssue:
        """Open an issue.

        Args:
            draft (GithubIssueDraft): The title, body and labels.

        Returns:
            GithubIssue: The issue GitHub created.

        Raises:
            SEGithubNotAnsweringError: If GitHub cannot be reached, times out, answers a 5xx or a 429.
            SEGithubRefusedError: If a setting is missing or GitHub answers another non-2xx status.
        """
        labels: List[str] = [str(label.value) for label in draft.labels]
        response = await self._post(
            self._repo_path("issues"), {"title": draft.title, "body": draft.body, "labels": labels}
        )
        issue = self._issue_of(response)
        self.logger.info("Created the issue %d.", issue.number)
        return issue

    async def add_sub_issue(self, issue_number: int, sub_issue_id: int) -> None:
        """Link an issue as a sub-issue of another.

        Args:
            issue_number (int): The number of the parent issue.
            sub_issue_id (int): The global id of the child issue.

        Raises:
            SEGithubNotAnsweringError: If GitHub cannot be reached, times out, answers a 5xx or a 429.
            SEGithubRefusedError: If a setting is missing or GitHub answers another non-2xx status.
        """
        await self._post(self._repo_path(f"issues/{issue_number}/sub_issues"), {"sub_issue_id": sub_issue_id})
        self.logger.info("Linked a sub-issue to the issue %d.", issue_number)

    async def report_vulnerability(self, draft: GithubAdvisoryDraft) -> GithubAdvisory:
        """Open a private security advisory (BR-F25-12).

        Args:
            draft (GithubAdvisoryDraft): The summary and description.

        Returns:
            GithubAdvisory: The advisory GitHub created.

        Raises:
            SEGithubNotAnsweringError: If GitHub cannot be reached, times out, answers a 5xx or a 429.
            SEGithubRefusedError: If a setting is missing or GitHub answers another non-2xx status.
        """
        response = await self._post(
            self._repo_path("security-advisories/reports"),
            {"summary": draft.summary, "description": draft.description},
        )
        advisory = self._advisory_of(response)
        self.logger.info("Reported a vulnerability.")
        return advisory

    async def list_issues(self, label: str) -> List[ReadIssue]:
        """Read the issues of the repository that carry a label.

        Args:
            label (str): The label to search.

        Returns:
            List[ReadIssue]: The issues, in the order GitHub gives them, with the fields the lists need.

        Raises:
            SEGithubNotAnsweringError: If GitHub cannot be reached, times out, answers a 5xx or a 429.
            SEGithubRefusedError: If a setting is missing, GitHub answers another non-2xx status or the answer is
                not valid.
        """
        query = f'repo:{self.config.owner}/{self.config.repository} is:issue label:"{label}"'
        issues: List[ReadIssue] = []
        for page in range(1, self.SEARCH_PAGE_MAX + 1):
            response = await self._get(
                "/search/issues", {"q": query, "per_page": str(self.SEARCH_PAGE_SIZE), "page": str(page)}
            )
            self._check(response)
            found = self._items_of(response)
            issues.extend(self._read_issue_of(item) for item in found)
            if len(found) < self.SEARCH_PAGE_SIZE:
                break
        self.logger.info("Read %d issues of a label.", len(issues))
        return issues

    async def get_issue(self, number: int) -> Optional[ReadIssue]:
        """Read one issue of the repository.

        Args:
            number (int): The number of the issue.

        Returns:
            Optional[ReadIssue]: The issue with the fields the lists need, or ``None`` when GitHub does not know it.

        Raises:
            SEGithubNotAnsweringError: If GitHub cannot be reached, times out, answers a 5xx or a 429.
            SEGithubRefusedError: If a setting is missing, GitHub answers another non-2xx status or the answer is
                not valid.
        """
        response = await self._get(self._repo_path(f"issues/{number}"), {})
        if response.status_code == 404:
            self.logger.debug("GitHub does not know the issue %d.", number)
            return None
        self._check(response)
        try:
            data: JsonValue = response.json()
        except ValueError as error:
            raise self._refuse(f"The answer is not JSON ({type(error).__name__})") from error
        issue = self._read_issue_of(data)
        self.logger.info("Read the issue %d.", number)
        return issue
