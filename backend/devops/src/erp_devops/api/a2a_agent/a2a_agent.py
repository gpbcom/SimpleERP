from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import ClassVar, Dict, List, Optional
from uuid import uuid4

# Third-party imports
from pydantic import JsonValue
from starlette.applications import Starlette
from starlette.requests import Request
from starlette.responses import JSONResponse
from starlette.routing import Route
from starlette.types import ASGIApp

# First-party imports
from erp_devops.api.mounted_app.mounted_app import MountedApp
from erp_devops.api.tool_runner.tool_runner import ToolRunner
from erp_models.ids.company_id import CompanyId
from erp_models.outputs.assistant.enums import ToolOutcomeStatus
from erp_models.schema.requests.assistant.tool_call import AssistantToolCall
from erp_models.schema.responses.agent.card import A2aAgentCard


class A2aAgent(MountedApp):
    """The devops agents of the hosted edition as an A2A agent, with the caller's rights (D412, BR-F3-34).

    Attributes:
        PROTOCOL_VERSION (ClassVar[str]): The A2A protocol version served.
        CARD_PATH (ClassVar[str]): The path of the agent card.
        NAME (ClassVar[str]): The name of the agent.
        VERSION (ClassVar[str]): The version of the agent.
        SEND_METHOD (ClassVar[str]): The only JSON-RPC method served.
        PARSE_ERROR (ClassVar[int]): The JSON-RPC code of a body that is not JSON.
        INVALID_REQUEST (ClassVar[int]): The JSON-RPC code of a body that is not a JSON-RPC request.
        METHOD_NOT_FOUND (ClassVar[int]): The JSON-RPC code of an unknown method.
        INVALID_PARAMS (ClassVar[int]): The JSON-RPC code of wrong parameters.
        STATES (ClassVar[Dict[ToolOutcomeStatus, str]]): The task state of each outcome status.
        runner (ToolRunner): The runner of the tools, which applies the caller's rights.
        logger (Logger): Logger instance.
        app (Starlette): The ASGI application.

    Notes:
        - **The role and the company come from the request headers**, never from the message.
        - The company, the arguments and the content are never logged.
    """

    PROTOCOL_VERSION: ClassVar[str] = "0.3.0"
    CARD_PATH: ClassVar[str] = "/.well-known/agent-card.json"
    NAME: ClassVar[str] = "SimpleERP devops"
    VERSION: ClassVar[str] = "1.0.0"
    SEND_METHOD: ClassVar[str] = "message/send"
    PARSE_ERROR: ClassVar[int] = -32700
    INVALID_REQUEST: ClassVar[int] = -32600
    METHOD_NOT_FOUND: ClassVar[int] = -32601
    INVALID_PARAMS: ClassVar[int] = -32602
    STATES: ClassVar[Dict[ToolOutcomeStatus, str]] = {
        ToolOutcomeStatus.SERVED: "completed",
        ToolOutcomeStatus.CONFIRMATION_NEEDED: "input-required",
        ToolOutcomeStatus.REFUSED: "rejected",
        ToolOutcomeStatus.INVALID: "failed",
        ToolOutcomeStatus.FAILED: "failed",
    }

    def __init__(self, runner: ToolRunner, logger: Optional[Logger] = None) -> None:
        """Build the application and its two routes.

        Args:
            runner (ToolRunner): The runner of the tools.
            logger (Optional[Logger]): Logger instance.
        """
        self.runner = runner
        self.logger = logger if logger else getLogger(__name__)
        self.app = Starlette(
            routes=[
                Route(self.CARD_PATH, self.serve_card, methods=["GET"]),
                Route("/", self.serve_rpc, methods=["POST"]),
            ]
        )

    ############################
    # Internal Helpers Methods #
    ############################

    def _error(self, request_id: JsonValue, code: int, text: str) -> JSONResponse:
        """Build a JSON-RPC error answer.

        Args:
            request_id (JsonValue): The id of the request, or None.
            code (int): The JSON-RPC error code.
            text (str): The plain message of the error.

        Returns:
            JSONResponse: The answer, with HTTP status 200.
        """
        self.logger.warning("Answered a JSON-RPC error with code %d.", code)
        body: Dict[str, JsonValue] = {
            "jsonrpc": "2.0",
            "id": request_id,
            "error": {"code": code, "message": text},
        }
        return JSONResponse(body)

    def _data_of(self, params: JsonValue) -> Optional[Dict[str, JsonValue]]:
        """Find the first data part of the message.

        Args:
            params (JsonValue): The params of the request.

        Returns:
            Optional[Dict[str, JsonValue]]: The data of the part, or None when there is none.
        """
        message = params.get("message") if isinstance(params, dict) else None
        parts = message.get("parts") if isinstance(message, dict) else None
        for part in parts if isinstance(parts, list) else []:
            data = part.get("data") if isinstance(part, dict) and part.get("kind") == "data" else None
            if isinstance(data, dict):
                self.logger.debug("Found a data part with %d keys.", len(data))
                return data
        self.logger.debug("Found no data part.")
        return None

    def _context_of(self, params: JsonValue) -> str:
        """Return the context id of the message, or a new one.

        Args:
            params (JsonValue): The params of the request, already checked.

        Returns:
            str: The context id.
        """
        if isinstance(params, dict):
            message = params.get("message")
            if isinstance(message, dict):
                context = message.get("contextId")
                if isinstance(context, str) and context:
                    return context
        self.logger.debug("The message has no context, so a new one is made.")
        return uuid4().hex

    def _call_of(self, data: Dict[str, JsonValue], request: Request) -> Optional[AssistantToolCall]:
        """Build the tool call of a data part and the request headers.

        Args:
            data (Dict[str, JsonValue]): The data of the part.
            request (Request): The HTTP request, which holds the role and the company.

        Returns:
            Optional[AssistantToolCall]: The call, or None when the data is wrong.
        """
        skill = data.get("skill")
        arguments = data.get("arguments")
        confirmed = data.get("confirmed")
        if not isinstance(skill, str) or not skill.strip():
            self.logger.warning("The data part has no skill.")
            return None
        if arguments is not None and not isinstance(arguments, dict):
            self.logger.warning("The arguments of the data part are not an object.")
            return None
        if confirmed is not None and not isinstance(confirmed, bool):
            self.logger.warning("The confirmation of the data part is not a boolean.")
            return None
        company = request.headers.get(ToolRunner.COMPANY_HEADER)
        return AssistantToolCall(
            tool=skill,
            arguments=arguments or {},
            role=request.headers.get(ToolRunner.ROLE_HEADER),
            company=CompanyId(value=company.strip()) if company is not None and company.strip() else None,
            confirmed=confirmed or False,
        )

    ############################
    # Publicly Exposed Methods #
    ############################

    def card(self, url: str) -> A2aAgentCard:
        """Build the agent card.

        Args:
            url (str): The address of the agent.

        Returns:
            A2aAgentCard: The card, with one skill per catalogued tool.
        """
        skills: List[JsonValue] = [
            {
                "id": tool.name,
                "name": tool.name,
                "description": self.runner.description(tool),
                "tags": [tool.effect.value],
            }
            for tool in self.runner.catalog.tools
        ]
        self.logger.debug("Built the agent card with %d skills.", len(skills))
        document: Dict[str, JsonValue] = {
            "protocolVersion": self.PROTOCOL_VERSION,
            "name": self.NAME,
            "description": "The SimpleERP devops agents, which act with the rights of the caller.",
            "url": url,
            "version": self.VERSION,
            "preferredTransport": "JSONRPC",
            "capabilities": {"streaming": False, "pushNotifications": False},
            "defaultInputModes": ["application/json"],
            "defaultOutputModes": ["application/json"],
            "skills": skills,
        }
        return A2aAgentCard(document)

    def asgi_app(self) -> ASGIApp:
        """Return the ASGI application to mount.

        Returns:
            ASGIApp: The application.
        """
        return self.app

    async def serve_card(self, request: Request) -> JSONResponse:
        """Serve the agent card.

        Args:
            request (Request): The HTTP request.

        Returns:
            JSONResponse: The card.
        """
        self.logger.info("Start serving the %s.", "agent card")
        base = str(request.base_url).rstrip("/")
        mount = str(request.scope.get("root_path", "")).removeprefix(str(request.scope.get("app_root_path", "")))
        card = self.card(f"{base}{mount}/")
        self.logger.info("Served the agent card with %d skills.", len(self.runner.catalog.tools))
        return JSONResponse(card.root)

    async def serve_rpc(self, request: Request) -> JSONResponse:
        """Answer one JSON-RPC request.

        Args:
            request (Request): The HTTP request.

        Returns:
            JSONResponse: The JSON-RPC answer, always with HTTP status 200.
        """
        self.logger.info("Start serving the %s method.", self.SEND_METHOD)
        try:
            body = await request.json()
        except ValueError:
            return self._error(None, self.PARSE_ERROR, "The body is not JSON.")
        if not isinstance(body, dict) or body.get("jsonrpc") != "2.0" or not isinstance(body.get("method"), str):
            return self._error(None, self.INVALID_REQUEST, "The body is not a JSON-RPC 2.0 request.")
        request_id = body.get("id")
        if body["method"] != self.SEND_METHOD:
            return self._error(request_id, self.METHOD_NOT_FOUND, "Only message/send is served.")
        params = body.get("params")
        data = self._data_of(params)
        call = self._call_of(data, request) if data is not None else None
        if call is None:
            return self._error(request_id, self.INVALID_PARAMS, "The message needs a data part with a skill.")
        outcome = await self.runner.invoke(call)
        state = self.STATES[outcome.status]
        self.logger.info("Answered the task of skill %s with state %s.", call.tool, state)
        result: Dict[str, JsonValue] = {
            "kind": "task",
            "id": uuid4().hex,
            "contextId": self._context_of(params),
            "status": {
                "state": state,
                "message": {
                    "kind": "message",
                    "role": "agent",
                    "messageId": uuid4().hex,
                    "parts": [{"kind": "text", "text": outcome.message}],
                },
            },
            "artifacts": [
                {
                    "artifactId": uuid4().hex,
                    "parts": [{"kind": "data", "data": outcome.model_dump(mode="json")}],
                }
            ],
        }
        answer: Dict[str, JsonValue] = {"jsonrpc": "2.0", "id": request_id, "result": result}
        return JSONResponse(answer)
