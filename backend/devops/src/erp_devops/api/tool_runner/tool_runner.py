from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import ClassVar, Dict, List, Optional, Set, Tuple
from urllib.parse import quote

# Third-party imports
import httpx
from fastapi import FastAPI
from pydantic import JsonValue

# First-party imports
from erp_devops.utils.log_context.context import LogContext
from erp_models.catalogs.assistant.tool.catalog import AssistantToolCatalog
from erp_models.catalogs.assistant.tool.enums import ToolEffect
from erp_models.catalogs.assistant.tool.tool import AssistantTool
from erp_models.outputs.assistant.enums import ToolOutcomeStatus
from erp_models.outputs.assistant.tool_outcome import AssistantToolOutcome
from erp_models.schema.requests.assistant.tool_call import AssistantToolCall
from erp_models.schema.responses.agent.input_schema import ToolInputSchema


class ToolRunner:
    """Turn a tool call into a call of the devops HTTP API, with the caller's rights (BR-F3-34, D411, D412).

    Attributes:
        ROLE_HEADER (ClassVar[str]): The header that carries the caller's role.
        COMPANY_HEADER (ClassVar[str]): The header that carries the caller's company.
        REQUEST_HEADER (ClassVar[str]): The header that carries the request id the inner call keeps.
        BASE_URL (ClassVar[str]): The base address of the in-process application.
        BODY_ARGUMENT (ClassVar[str]): The argument that holds the JSON request body.
        CONFIRMED_ARGUMENT (ClassVar[str]): The argument that confirms a write.
        REFUSED_STATUSES (ClassVar[Tuple[int, ...]]): The HTTP statuses that mean the caller may not.
        INVALID_STATUSES (ClassVar[Tuple[int, ...]]): The HTTP statuses that mean the request is wrong.
        REF_PREFIX (ClassVar[str]): The start of a reference to a component schema.
        DEFS_PREFIX (ClassVar[str]): The start of a reference to a definition of the input schema.
        application (FastAPI): The application the tools are called on.
        catalog (AssistantToolCatalog): The tools that may be called.
        logger (Logger): Logger instance.

    Notes:
        - **The endpoints' own role guards and company checks apply**, because every call goes through the application.
        - The company, the arguments and the content are never logged.
    """

    ROLE_HEADER: ClassVar[str] = "X-SimpleERP-Role"
    COMPANY_HEADER: ClassVar[str] = "X-SimpleERP-Company"
    REQUEST_HEADER: ClassVar[str] = "X-Request-ID"
    BASE_URL: ClassVar[str] = "http://devops"
    BODY_ARGUMENT: ClassVar[str] = "body"
    CONFIRMED_ARGUMENT: ClassVar[str] = "confirmed"
    REFUSED_STATUSES: ClassVar[Tuple[int, ...]] = (401, 403, 404)
    INVALID_STATUSES: ClassVar[Tuple[int, ...]] = (400, 409, 422)
    REF_PREFIX: ClassVar[str] = "#/components/schemas/"
    DEFS_PREFIX: ClassVar[str] = "#/$defs/"

    def __init__(self, application: FastAPI, catalog: AssistantToolCatalog, logger: Optional[Logger] = None) -> None:
        """Store the application and the catalogue.

        Args:
            application (FastAPI): The application the tools are called on.
            catalog (AssistantToolCatalog): The tools that may be called.
            logger (Optional[Logger]): Logger instance.
        """
        self.application = application
        self.catalog = catalog
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _mapping(self, value: JsonValue) -> Dict[str, JsonValue]:
        """Return a value as a dictionary.

        Args:
            value (JsonValue): The value.

        Returns:
            Dict[str, JsonValue]: The value when it is a dictionary, else an empty one.
        """
        return value if isinstance(value, dict) else {}

    def _sequence(self, value: JsonValue) -> List[JsonValue]:
        """Return a value as a list.

        Args:
            value (JsonValue): The value.

        Returns:
            List[JsonValue]: The value when it is a list, else an empty one.
        """
        return value if isinstance(value, list) else []

    def _operation(self, tool: AssistantTool) -> Dict[str, JsonValue]:
        """Find the operation of a tool in the OpenAPI document.

        Args:
            tool (AssistantTool): The tool.

        Returns:
            Dict[str, JsonValue]: The operation, or an empty one when the document has none.
        """
        self.logger.debug("Looking up the operation of tool %s.", tool.name)
        paths = self._mapping(self.application.openapi().get("paths"))
        return self._mapping(self._mapping(paths.get(tool.path)).get(tool.method.lower()))

    def _parameters(self, tool: AssistantTool) -> List[Dict[str, JsonValue]]:
        """List the path and query parameters of a tool's operation.

        Args:
            tool (AssistantTool): The tool.

        Returns:
            List[Dict[str, JsonValue]]: The parameters, in the document's order.
        """
        found = [self._mapping(item) for item in self._sequence(self._operation(tool).get("parameters"))]
        kept = [item for item in found if item.get("in") in ("path", "query")]
        self.logger.debug("The tool has %d path and query parameters.", len(kept))
        return kept

    def _body_schema(self, tool: AssistantTool) -> Optional[JsonValue]:
        """Return the schema of a tool's JSON request body.

        Args:
            tool (AssistantTool): The tool.

        Returns:
            Optional[JsonValue]: The schema, or ``None`` when the operation has no JSON body.
        """
        self.logger.debug("Looking up the JSON body of tool %s.", tool.name)
        body = self._mapping(self._operation(tool).get("requestBody"))
        content = self._mapping(self._mapping(body.get("content")).get("application/json"))
        return content.get("schema")

    def _rewrite(self, value: JsonValue, refs: Set[str]) -> JsonValue:
        """Point every component reference of a schema at ``$defs``.

        Args:
            value (JsonValue): The schema, or a part of it.
            refs (Set[str]): The names of the referenced components, filled as they are met.

        Returns:
            JsonValue: A copy of the schema with the new references.
        """
        if isinstance(value, dict):
            copy: Dict[str, JsonValue] = {}
            for key, item in value.items():
                if key == "$ref" and isinstance(item, str) and item.startswith(self.REF_PREFIX):
                    name = item[len(self.REF_PREFIX) :]
                    refs.add(name)
                    self.logger.debug("Rewrote the reference to component %s.", name)
                    copy[key] = self.DEFS_PREFIX + name
                else:
                    copy[key] = self._rewrite(item, refs)
            return copy
        if isinstance(value, list):
            return [self._rewrite(item, refs) for item in value]
        return value

    def _definitions(self, refs: Set[str]) -> Dict[str, JsonValue]:
        """Copy the referenced component schemas, and those they reference.

        Args:
            refs (Set[str]): The names of the components referenced by the input schema.

        Returns:
            Dict[str, JsonValue]: The definitions, by name.
        """
        components = self._mapping(self._mapping(self.application.openapi().get("components")).get("schemas"))
        self.logger.debug("Copying %d referenced components.", len(refs))
        definitions: Dict[str, JsonValue] = {}
        pending = sorted(refs)
        while pending:
            name = pending.pop()
            if name in definitions or name not in components:
                continue
            inner: Set[str] = set()
            definitions[name] = self._rewrite(components[name], inner)
            pending.extend(sorted(inner - set(definitions)))
        return definitions

    def _text(self, value: JsonValue) -> str:
        """Write a parameter value as text.

        Args:
            value (JsonValue): The value.

        Returns:
            str: ``true`` or ``false`` for a boolean, else the plain text of the value.
        """
        return str(value).lower() if isinstance(value, bool) else str(value)

    def _outcome(
        self,
        tool: str,
        status: ToolOutcomeStatus,
        message: str,
        http_status: Optional[int] = None,
        content: JsonValue = None,
    ) -> AssistantToolOutcome:
        """Build an outcome and log it.

        Args:
            tool (str): The name of the tool.
            status (ToolOutcomeStatus): How the call ended.
            message (str): The answer, in plain words.
            http_status (Optional[int]): The HTTP status, when an answer came.
            content (JsonValue): The endpoint's answer or its problem.

        Returns:
            AssistantToolOutcome: The outcome.
        """
        if status is ToolOutcomeStatus.SERVED or status is ToolOutcomeStatus.CONFIRMATION_NEEDED:
            self.logger.info("Tool %s ended as %s (HTTP %s).", tool, status.value, http_status)
        else:
            self.logger.warning("Tool %s ended as %s (HTTP %s).", tool, status.value, http_status)
        return AssistantToolOutcome(tool=tool, status=status, message=message, http_status=http_status, content=content)

    def _problem(self, tool: AssistantTool, call: AssistantToolCall) -> Optional[AssistantToolOutcome]:
        """Check a call against the roles and the schema.

        Args:
            tool (AssistantTool): The tool that was called.
            call (AssistantToolCall): The call.

        Returns:
            Optional[AssistantToolOutcome]: The refusal or the invalid answer, or ``None`` when the call may go on.
        """
        if call.role is None or call.role not in tool.roles:
            self.logger.debug("The role of the call is not one of the tool's roles.")
            return self._outcome(call.tool, ToolOutcomeStatus.REFUSED, "Your role does not allow you to do this.")
        schema = self.input_schema(tool).root
        properties = self._mapping(schema.get("properties"))
        unknown = sorted(key for key in call.arguments if key not in properties)
        missing = sorted(str(key) for key in self._sequence(schema.get("required")) if key not in call.arguments)
        if unknown or missing:
            self.logger.debug("The call has %d unknown and %d missing arguments.", len(unknown), len(missing))
            return self._outcome(
                call.tool,
                ToolOutcomeStatus.INVALID,
                f"This request is incomplete or has details it does not know: {', '.join(unknown + missing)}.",
            )
        return None

    def _target(self, tool: AssistantTool, call: AssistantToolCall) -> Tuple[str, Dict[str, List[str]]]:
        """Build the path and the query of a call.

        Args:
            tool (AssistantTool): The tool.
            call (AssistantToolCall): The call.

        Returns:
            Tuple[str, Dict[str, List[str]]]: The path with its parameters, and the query values by name.
        """
        self.logger.debug("Building the path and query of tool %s.", tool.name)
        path = tool.path
        query: Dict[str, List[str]] = {}
        for parameter in self._parameters(tool):
            name = str(parameter.get("name"))
            value = call.arguments.get(name)
            if value is None:
                continue
            if parameter.get("in") == "path":
                path = path.replace("{" + name + "}", quote(self._text(value), safe=""))
            else:
                items = value if isinstance(value, list) else [value]
                query[name] = [self._text(item) for item in items]
        return path, query

    def _answer(self, tool: AssistantTool, response: httpx.Response) -> AssistantToolOutcome:
        """Turn the application's response into an outcome.

        Args:
            tool (AssistantTool): The tool that was called.
            response (httpx.Response): The response.

        Returns:
            AssistantToolOutcome: The outcome.
        """
        code = response.status_code
        content: JsonValue = None
        if response.content:
            try:
                content = response.json()
            except ValueError:
                self.logger.debug("The answer is not JSON.")
        if 200 <= code < 300:
            return self._outcome(tool.name, ToolOutcomeStatus.SERVED, "Done.", code, content)
        if code in self.REFUSED_STATUSES:
            return self._outcome(
                tool.name, ToolOutcomeStatus.REFUSED, "You are not allowed to do this, or it does not exist.", code
            )
        if code in self.INVALID_STATUSES:
            return self._outcome(
                tool.name, ToolOutcomeStatus.INVALID, "The request was not accepted as it was sent.", code, content
            )
        return self._outcome(tool.name, ToolOutcomeStatus.FAILED, "Something went wrong, please try again.", code)

    ############################
    # Publicly Exposed Methods #
    ############################

    def description(self, tool: AssistantTool) -> str:
        """Describe a tool.

        Args:
            tool (AssistantTool): The tool.

        Returns:
            str: The summary of its operation, else its description, else the tool name.
        """
        self.logger.debug("Describing tool %s.", tool.name)
        operation = self._operation(tool)
        for key in ("summary", "description"):
            text = operation.get(key)
            if isinstance(text, str) and text.strip():
                return text.strip()
        return tool.name

    def input_schema(self, tool: AssistantTool) -> ToolInputSchema:
        """Build the JSON schema of a tool's arguments.

        Args:
            tool (AssistantTool): The tool.

        Returns:
            ToolInputSchema: An object schema with one property per parameter, ``body`` and ``confirmed``.
        """
        self.logger.debug("Building the input schema of tool %s.", tool.name)
        refs: Set[str] = set()
        properties: Dict[str, JsonValue] = {}
        required: List[JsonValue] = []
        for parameter in self._parameters(tool):
            name = str(parameter.get("name"))
            properties[name] = self._rewrite(parameter.get("schema", {}), refs)
            if parameter.get("in") == "path" or parameter.get("required") is True:
                required.append(name)
        body = self._body_schema(tool)
        if body is not None:
            properties[self.BODY_ARGUMENT] = self._rewrite(body, refs)
            if self._mapping(self._operation(tool).get("requestBody")).get("required") is True:
                required.append(self.BODY_ARGUMENT)
        if tool.effect is not ToolEffect.READ:
            properties[self.CONFIRMED_ARGUMENT] = {"type": "boolean"}
        schema: Dict[str, JsonValue] = {
            "type": "object",
            "properties": properties,
            "required": required,
            "additionalProperties": False,
        }
        definitions = self._definitions(refs)
        if definitions:
            schema["$defs"] = definitions
        return ToolInputSchema(schema)

    async def invoke(self, call: AssistantToolCall) -> AssistantToolOutcome:
        """Serve one tool call, within the caller's roles.

        Args:
            call (AssistantToolCall): The call.

        Returns:
            AssistantToolOutcome: How the call ended, in plain words.
        """
        tool = self.catalog.tool(call.tool)
        if tool is None:
            self.logger.debug("The tool is not in the catalogue.")
            return self._outcome(call.tool, ToolOutcomeStatus.REFUSED, "This tool does not exist.")
        problem = self._problem(tool, call)
        if problem is not None:
            return problem
        if tool.effect is not ToolEffect.READ and not (
            call.confirmed or call.arguments.get(self.CONFIRMED_ARGUMENT) is True
        ):
            return self._outcome(
                call.tool,
                ToolOutcomeStatus.CONFIRMATION_NEEDED,
                f"Please confirm that you want to do this: {self.description(tool)}",
            )
        path, query = self._target(tool, call)
        headers = {self.ROLE_HEADER: str(call.role)}
        if call.company is not None:
            headers[self.COMPANY_HEADER] = str(call.company)
        bound = LogContext.tags().request
        if bound is not None:
            headers[self.REQUEST_HEADER] = str(bound)
        transport = httpx.ASGITransport(app=self.application, raise_app_exceptions=False)
        try:
            async with httpx.AsyncClient(transport=transport, base_url=self.BASE_URL) as client:
                response = await client.request(
                    tool.method,
                    path,
                    params=query,
                    headers=headers,
                    json=call.arguments.get(self.BODY_ARGUMENT),
                )
        except httpx.HTTPError as error:
            self.logger.error("The call of tool %s failed: %s.", call.tool, type(error).__name__)
            return self._outcome(call.tool, ToolOutcomeStatus.FAILED, "Something went wrong, please try again.")
        return self._answer(tool, response)
