from __future__ import annotations

import dataclasses
import json
import time
from collections.abc import AsyncGenerator, Callable, Sequence
from contextlib import aclosing
from datetime import UTC, datetime
from pathlib import Path
from typing import IO, Dict, List, Literal, Optional, cast

import anyio
from claude_agent_sdk import ClaudeAgentOptions, ClaudeSDKError, Message, ResultMessage, Transport, query
from claude_agent_sdk.types import McpServerConfig
from pydantic import BaseModel, ConfigDict, Field

from qa_orchestrator.agentfile import AgentSpec
from qa_orchestrator.config import AgentBudget
from qa_orchestrator.context import RunContext
from qa_orchestrator.contracts.registry import ContractRegistry
from qa_orchestrator.logs import get_logger
from qa_orchestrator.usage import TokenCounts, UsageRecorder
from qa_orchestrator.validate.issues import CheckReport
from qa_orchestrator.validate.schemas import SchemaCheck

AgentStatus = Literal[
    "ok",
    "agent_output_invalid",
    "timeout",
    "max_turns_exceeded",
    "token_ceiling_reached",
    "agent_error",
]
TransportFactory = Callable[[], Transport]


class SEAgentConfigError(ValueError):
    """Raised when an agent can't be called as configured: an MCP server it names is not in the run context."""


@dataclasses.dataclass(frozen=True)
class ExpectedOutput:
    """One file an agent call must write, and the contract it must follow.

    Attributes:
        path (str): The file, relative to the call's folder, such as ``outcome.json``.
        contract (str): The contract of ``contracts/`` it follows, such as ``finding``.
    """

    path: str
    contract: str


class AttemptRecord(BaseModel):
    """What one attempt of an agent call did and cost.

    Attributes:
        number (int): 1, or 2 for the retry with the validation errors.
        status (str): How it ended.
        started_at (datetime): When it started.
        duration_s (float): How long it took.
        turns (int): The assistant turns.
        tool_calls (Dict[str, int]): The tool calls, by tool.
        tokens_by_model (Dict[str, TokenCounts]): The tokens, by model and type.
        cost_usd (Optional[float]): The API-equivalent cost the result reports.
        result_subtype (Optional[str]): The subtype of the final result, such as ``success``.
        errors (List[str]): The validation errors, or why the attempt stopped.
        log (str): The attempt's message log, relative to the call's folder.
    """

    model_config = ConfigDict(extra="forbid")

    number: int
    status: AgentStatus
    started_at: datetime
    duration_s: float
    turns: int
    tool_calls: Dict[str, int]
    tokens_by_model: Dict[str, TokenCounts]
    cost_usd: Optional[float] = None
    result_subtype: Optional[str] = None
    errors: List[str] = Field(default_factory=list)
    log: str


class AgentResult(BaseModel):
    """The result of one agent call, written to ``call.json`` in its folder (§11.5).

    Attributes:
        agent (str): The agent.
        run_id (str): The run.
        step (str): The step that called it.
        model (str): The model of its definition.
        effort (Optional[str]): Its effort.
        status (str): ``ok``, or why its output can't be used.
        agent_dir (str): The call's folder, relative to the QA root.
        outputs (List[str]): The files it wrote that were validated, relative to its folder.
        attempts (List[AttemptRecord]): Each attempt.
        tokens_by_model (Dict[str, TokenCounts]): The tokens of every attempt, by model and type.
        duration_s (float): The time of every attempt.
    """

    model_config = ConfigDict(extra="forbid")

    agent: str
    run_id: str
    step: str
    model: str
    effort: Optional[str]
    status: AgentStatus
    agent_dir: str
    outputs: List[str]
    attempts: List[AttemptRecord]
    tokens_by_model: Dict[str, TokenCounts]
    duration_s: float

    @property
    def ok(self) -> bool:
        """Whether the call's outputs are valid and may be used."""
        return self.status == "ok"


class SEAgentStopped(Exception):
    """Raised inside an attempt to stop it on a limit; carries the status it ends with."""

    def __init__(self, status: AgentStatus, message: str) -> None:
        """Create the stop.

        Args:
            status (AgentStatus): The status the attempt ends with.
            message (str): Why it stopped.
        """
        super().__init__(message)
        self.status: AgentStatus = status


class AgentRunner:
    """Call one agent of ``.claude/agents/`` through the Claude Agent SDK, within its limits (§11.4, §11.5).

    Attributes:
        ctx (RunContext): The run the call belongs to.
        transport_factory (Optional[TransportFactory]): Makes the SDK transport of each attempt; None for the SDK's
            own subprocess transport, a fake one in the unit tests.
        validator (SchemaCheck): Validates the outputs against ``contracts/``.

    Notes:
        - Each attempt is one ``query()``: the agent's body, its placeholders filled, is the system prompt, its tools
          the allowed tools, its model, effort and ``maxTurns`` the SDK options (checked against claude-agent-sdk
          0.2.182, whose ``ClaudeAgentOptions`` has ``effort``).
        - **The limits are enforced here too, not only by the CLI**: the wall-clock timeout, the turns and the token
          ceiling stop the attempt as soon as they are passed, whatever the transport.
        - An output that fails validation is retried once, the errors appended to the task. If it fails again the
          status is ``agent_output_invalid`` and the step goes on (§11.5). A limit or an SDK error is not retried:
          the step decides (§3.4, EXPLORE).
        - The permission mode is the agent's, or ``dontAsk``: an unattended agent may only use its allowed tools.
    """

    def __init__(self, ctx: RunContext, transport_factory: Optional[TransportFactory] = None) -> None:
        """Create the runner of one run step.

        Args:
            ctx (RunContext): The run.
            transport_factory (Optional[TransportFactory]): Makes the transport of each attempt.
        """
        self.ctx = ctx
        self.transport_factory = transport_factory
        self.validator = SchemaCheck(ctx.root, ContractRegistry(ctx.root))

    def options(self, spec: AgentSpec, budget: AgentBudget, agent_dir: Path) -> ClaudeAgentOptions:
        """Build the SDK options of one agent call.

        Args:
            spec (AgentSpec): The agent.
            budget (AgentBudget): Its limits.
            agent_dir (Path): The call's folder, its working directory.

        Returns:
            ClaudeAgentOptions: The options.

        Raises:
            SEAgentConfigError: When the agent names an MCP server the run context does not have.
        """
        servers: Dict[str, McpServerConfig] = {}
        for name in spec.mcp_server_names():
            if name not in self.ctx.mcp_servers:
                raise SEAgentConfigError(f"Agent {spec.name} needs the MCP server {name!r}, which the run lacks.")
            servers[name] = self.ctx.mcp_servers[name]
        return ClaudeAgentOptions(
            model=spec.model,
            system_prompt=spec.render_prompt(self.ctx.placeholder_values()),
            allowed_tools=list(spec.tools),
            disallowed_tools=list(spec.disallowed_tools),
            mcp_servers=servers,
            cwd=str(agent_dir),
            max_turns=spec.max_turns if spec.max_turns else budget.max_turns,
            effort=spec.effort,
            permission_mode=spec.permission_mode if spec.permission_mode else "dontAsk",
        )

    def _log_line(self, handle: IO[str], started: float, message: Message) -> None:
        """Append one SDK message to the attempt's log, as JSON."""
        data = dataclasses.asdict(message) if dataclasses.is_dataclass(message) else {"value": repr(message)}
        line = {"t_s": round(time.monotonic() - started, 3), "type": type(message).__name__, "data": data}
        handle.write(json.dumps(line, default=str, ensure_ascii=False) + "\n")

    async def _stream(
        self,
        task: str,
        options: ClaudeAgentOptions,
        budget: AgentBudget,
        max_turns: int,
        log: Path,
        recorder: UsageRecorder,
    ) -> None:
        """Run one ``query()`` to its end or to a limit, logging every message and counting it in ``recorder``."""
        transport = self.transport_factory() if self.transport_factory else None
        started = time.monotonic()
        with log.open("w", encoding="utf-8") as handle:
            try:
                with anyio.fail_after(budget.timeout_s):
                    async with aclosing(
                        cast(AsyncGenerator[Message], query(prompt=task, options=options, transport=transport))
                    ) as stream:
                        async for message in stream:
                            self._log_line(handle, started, message)
                            recorder.record(message)
                            if recorder.turns > max_turns:
                                raise SEAgentStopped("max_turns_exceeded", f"More than {max_turns} turns.")
                            if recorder.billable() > budget.token_ceiling:
                                raise SEAgentStopped(
                                    "token_ceiling_reached", f"More than {budget.token_ceiling} tokens."
                                )
            except TimeoutError as error:
                raise SEAgentStopped("timeout", f"No result within {budget.timeout_s} s.") from error
            except ClaudeSDKError as error:
                raise SEAgentStopped("agent_error", f"{type(error).__name__}: {error}") from error

    def validate_outputs(self, agent_dir: Path, outputs: Sequence[ExpectedOutput]) -> List[str]:
        """Validate the files an agent call wrote against their contracts.

        Args:
            agent_dir (Path): The call's folder.
            outputs (Sequence[ExpectedOutput]): The files it must have written.

        Returns:
            List[str]: One line per error, with the file and the JSON path; empty when every file is valid.
        """
        report = CheckReport("agent-output")
        registry = self.validator.registry
        for output in outputs:
            path = agent_dir / output.path
            if not path.is_file():
                report.add(output.path, "$", "The file was not written.")
                continue
            self.validator.validate_document(registry.get(output.contract), path, report)
        return [f"{Path(issue.file).name}:{issue.location}: {issue.message}" for issue in report.issues]

    def _retry_task(self, task: str, errors: List[str]) -> str:
        """Return the task of the retry: the task, then the validation errors of the first attempt."""
        lines = "\n".join(f"- {error}" for error in errors)
        return (
            f"{task}\n\nYour previous attempt wrote outputs that are not valid. "
            f"Fix these errors and write the files again:\n{lines}\n"
        )

    async def run(self, name: str, task: str, outputs: Sequence[ExpectedOutput] = ()) -> AgentResult:
        """Call one agent, validate its outputs, retry once with the errors, and record the call.

        Args:
            name (str): The agent's name, its file in ``.claude/agents/``.
            task (str): The task, the call's user prompt.
            outputs (Sequence[ExpectedOutput]): The files the call must write in its folder.

        Returns:
            AgentResult: The call's status, attempts, tokens by model and type, also written to ``call.json``.
        """
        spec = self.ctx.load_agent(name)
        budget = self.ctx.config.agents.for_agent(name)
        agent_dir = self.ctx.agent_dir(name)
        options = self.options(spec, budget, agent_dir)
        max_turns = options.max_turns if options.max_turns else budget.max_turns
        logger = get_logger(self.ctx.run_id, self.ctx.step).bind(agent=name, agent_dir=str(agent_dir))
        attempts: List[AttemptRecord] = []
        prompt = task
        for number in range(1, budget.output_retries + 2):
            started_at = datetime.now(UTC)
            started = time.monotonic()
            log = f"messages-a{number}.jsonl"
            errors: List[str] = []
            recorder = UsageRecorder()
            try:
                await self._stream(prompt, options, budget, max_turns, agent_dir / log, recorder)
                status: AgentStatus = "ok"
                result = recorder.result
                if result is None or result.is_error:
                    subtype = result.subtype if result else "no result"
                    status = "max_turns_exceeded" if subtype == "error_max_turns" else "agent_error"
                    errors = [f"The agent ended without a successful result ({subtype})."]
                else:
                    errors = self.validate_outputs(agent_dir, outputs)
                    status = "agent_output_invalid" if errors else "ok"
            except SEAgentStopped as stop:
                status, errors = stop.status, [str(stop)]
            attempts.append(self._attempt(number, status, started_at, started, recorder, errors, log))
            logger.info(
                "agent_attempt",
                attempt=number,
                status=status,
                turns=recorder.turns,
                tokens_by_model={model: counts.model_dump() for model, counts in recorder.by_model().items()},
                errors=errors,
            )
            if status != "agent_output_invalid":
                break
            prompt = self._retry_task(task, errors)
        return self._finish(spec, agent_dir, outputs, attempts)

    def _attempt(
        self,
        number: int,
        status: AgentStatus,
        started_at: datetime,
        started: float,
        recorder: UsageRecorder,
        errors: List[str],
        log: str,
    ) -> AttemptRecord:
        """Record one attempt."""
        result: Optional[ResultMessage] = recorder.result
        return AttemptRecord(
            number=number,
            status=status,
            started_at=started_at,
            duration_s=round(time.monotonic() - started, 3),
            turns=recorder.turns,
            tool_calls=dict(recorder.tool_calls),
            tokens_by_model=recorder.by_model(),
            cost_usd=result.total_cost_usd if result else None,
            result_subtype=result.subtype if result else None,
            errors=errors,
            log=log,
        )

    def _finish(
        self, spec: AgentSpec, agent_dir: Path, outputs: Sequence[ExpectedOutput], attempts: List[AttemptRecord]
    ) -> AgentResult:
        """Sum the attempts into the call's result and write it to ``call.json``."""
        totals: Dict[str, TokenCounts] = {}
        for attempt in attempts:
            for model, counts in attempt.tokens_by_model.items():
                totals[model] = totals.get(model, TokenCounts()).plus(counts)
        result = AgentResult(
            agent=spec.name,
            run_id=self.ctx.run_id,
            step=self.ctx.step,
            model=spec.model,
            effort=spec.effort,
            status=attempts[-1].status,
            agent_dir=agent_dir.relative_to(self.ctx.root).as_posix(),
            outputs=[output.path for output in outputs],
            attempts=attempts,
            tokens_by_model=totals,
            duration_s=round(sum(attempt.duration_s for attempt in attempts), 3),
        )
        (agent_dir / "call.json").write_text(result.model_dump_json(indent=2) + "\n", encoding="utf-8")
        return result


async def run_agent(
    name: str,
    task: str,
    ctx: RunContext,
    outputs: Sequence[ExpectedOutput] = (),
    transport_factory: Optional[TransportFactory] = None,
) -> AgentResult:
    """Call one agent as the orchestrator does (§11.4): limits, logs, output validation and one retry.

    Args:
        name (str): The agent's name, its file in ``.claude/agents/``.
        task (str): The task.
        ctx (RunContext): The run the call belongs to.
        outputs (Sequence[ExpectedOutput]): The files the call must write, with their contracts.
        transport_factory (Optional[TransportFactory]): Makes the SDK transport of each attempt; the SDK's own by
            default.

    Returns:
        AgentResult: The call's result.
    """
    return await AgentRunner(ctx, transport_factory).run(name, task, outputs)
