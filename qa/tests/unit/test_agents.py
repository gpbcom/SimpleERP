from __future__ import annotations

import json
from collections.abc import Sequence
from pathlib import Path
from typing import Dict, List, Optional

import pytest
from pydantic import JsonValue

from qa_orchestrator.agents import AgentRunner, ExpectedOutput, SEAgentConfigError, run_agent
from qa_orchestrator.config import AgentBudget, AgentsConfig, QaConfig
from qa_orchestrator.context import RunContext
from tests.unit.fake_transport import FakeTransport, Script, assistant, model_usage, result, usage

RUN_ID = "P3-7c21e0a94b1f-a1"
MODEL = "claude-sonnet-5-5"
pytestmark = pytest.mark.anyio


def finding(qa_root: Path) -> Dict[str, JsonValue]:
    loaded: Dict[str, JsonValue] = json.loads(
        (qa_root / "contracts" / "examples" / "finding.example.json").read_text(encoding="utf-8")
    )
    return loaded


def write_writer_agent(root: Path, extra: str = "") -> None:
    (root / ".claude" / "agents" / "writer.md").write_text(
        "---\nname: writer\ndescription: Writes one finding.\ntools: Read, Write\n"
        f"model: {MODEL}\neffort: medium\nmaxTurns: 5\n{extra}---\nYou write the finding of run {{run_id}}.\n",
        encoding="utf-8",
    )


def context(root: Path, budget: Optional[AgentBudget] = None, **values: object) -> RunContext:
    config = QaConfig(agents=AgentsConfig(default=budget if budget else AgentBudget(timeout_s=30)))
    return RunContext(root, RUN_ID, step="TRIAGE", config=config, values=values)


class Factory:
    """Makes one fake transport per attempt, and keeps them for the assertions."""

    def __init__(self, script: Script, hang: bool = False) -> None:
        self.script = script
        self.hang = hang
        self.made: List[FakeTransport] = []

    def __call__(self) -> FakeTransport:
        transport = FakeTransport(self.script, self.hang)
        self.made.append(transport)
        return transport


def writing_script(folder: Path, documents: Sequence[Optional[Dict[str, JsonValue]]]) -> Script:
    """Write ``finding.json`` in the call's folder, one document per attempt (None writes nothing), then answer."""
    attempts: List[int] = []

    def play(prompt: str) -> List[Dict[str, JsonValue]]:
        document = documents[len(attempts)]
        attempts.append(1)
        if document is not None:
            (folder / "finding.json").write_text(json.dumps(document), encoding="utf-8")
        return [
            assistant(MODEL, f"msg-{len(attempts)}-1", "Reading.", usage(100, 20, 1000, 0), tool="Read"),
            assistant(MODEL, f"msg-{len(attempts)}-1", "Same response, second block.", usage(100, 20, 1000, 0)),
            assistant(MODEL, f"msg-{len(attempts)}-2", "Writing.", usage(50, 30, 0, 1000), tool="Write"),
            result(2, {MODEL: model_usage(150, 50, 1000, 1000)}),
        ]

    return play


class TestRunAgent:
    async def test_a_valid_output_ends_ok_with_tokens_by_model_and_type(self, tmp_qa_root: Path) -> None:
        write_writer_agent(tmp_qa_root)
        ctx = context(tmp_qa_root)
        folder = ctx.run_dir / "agents" / "writer" / "1"
        factory = Factory(writing_script(folder, [finding(tmp_qa_root)]))

        outcome = await run_agent("writer", "Write it.", ctx, [ExpectedOutput("finding.json", "finding")], factory)

        assert outcome.status == "ok"
        assert outcome.ok
        assert outcome.agent_dir == f"runs/{RUN_ID}/agents/writer/1"
        assert len(outcome.attempts) == 1
        attempt = outcome.attempts[0]
        assert attempt.turns == 2
        assert attempt.tool_calls == {"Read": 1, "Write": 1}
        assert attempt.tokens_by_model[MODEL].model_dump() == {
            "input": 150,
            "output": 50,
            "cache_write": 1000,
            "cache_read": 1000,
        }
        assert attempt.cost_usd == pytest.approx(0.01)
        assert attempt.result_subtype == "success"
        assert factory.made[0].prompts == ["Write it."]
        assert factory.made[0].control_requests == ["initialize"]
        assert factory.made[0].closed

    async def test_the_call_is_recorded_in_its_folder(self, tmp_qa_root: Path) -> None:
        write_writer_agent(tmp_qa_root)
        ctx = context(tmp_qa_root)
        folder = ctx.run_dir / "agents" / "writer" / "1"
        await run_agent(
            "writer",
            "Write it.",
            ctx,
            [ExpectedOutput("finding.json", "finding")],
            Factory(writing_script(folder, [finding(tmp_qa_root)])),
        )

        call = json.loads((folder / "call.json").read_text(encoding="utf-8"))
        assert call["status"] == "ok"
        assert call["run_id"] == RUN_ID
        assert call["step"] == "TRIAGE"
        assert call["model"] == MODEL
        assert call["effort"] == "medium"
        assert call["tokens_by_model"][MODEL]["input"] == 150
        log = (folder / "messages-a1.jsonl").read_text(encoding="utf-8").splitlines()
        assert [json.loads(line)["type"] for line in log] == [
            "AssistantMessage",
            "AssistantMessage",
            "AssistantMessage",
            "ResultMessage",
        ]

    async def test_without_a_model_usage_report_each_api_call_counts_once(self, tmp_qa_root: Path) -> None:
        write_writer_agent(tmp_qa_root)
        ctx = context(tmp_qa_root)

        def play(prompt: str) -> List[Dict[str, JsonValue]]:
            return [
                assistant(MODEL, "a", tokens=usage(10, 1, 100, 0)),
                assistant(MODEL, "a", tokens=usage(10, 1, 100, 0)),
                assistant("claude-haiku-5-5", "b", tokens=usage(5, 2, 0, 7)),
                result(2),
            ]

        outcome = await run_agent("writer", "Write it.", ctx, (), Factory(play))

        assert outcome.status == "ok"
        assert outcome.tokens_by_model[MODEL].model_dump() == {
            "input": 10,
            "output": 1,
            "cache_write": 100,
            "cache_read": 0,
        }
        assert outcome.tokens_by_model["claude-haiku-5-5"].model_dump() == {
            "input": 5,
            "output": 2,
            "cache_write": 0,
            "cache_read": 7,
        }

    async def test_an_invalid_output_is_retried_once_with_its_errors(self, tmp_qa_root: Path) -> None:
        write_writer_agent(tmp_qa_root)
        ctx = context(tmp_qa_root)
        folder = ctx.run_dir / "agents" / "writer" / "1"
        broken = {**finding(tmp_qa_root), "severity": "S9"}
        factory = Factory(writing_script(folder, [broken, finding(tmp_qa_root)]))

        outcome = await run_agent("writer", "Write it.", ctx, [ExpectedOutput("finding.json", "finding")], factory)

        assert outcome.status == "ok"
        assert [attempt.status for attempt in outcome.attempts] == ["agent_output_invalid", "ok"]
        assert outcome.attempts[0].errors == ["finding.json:$.severity: 'S9' is not one of ['S1', 'S2', 'S3', 'S4']"]
        retry = factory.made[1].prompts[0]
        assert retry.startswith("Write it.\n\nYour previous attempt wrote outputs that are not valid.")
        assert "- finding.json:$.severity: 'S9' is not one of" in retry
        assert outcome.tokens_by_model[MODEL].input == 300

    async def test_an_output_invalid_twice_is_recorded_and_the_step_goes_on(self, tmp_qa_root: Path) -> None:
        write_writer_agent(tmp_qa_root)
        ctx = context(tmp_qa_root)
        folder = ctx.run_dir / "agents" / "writer" / "1"
        factory = Factory(writing_script(folder, [None, None]))

        outcome = await run_agent("writer", "Write it.", ctx, [ExpectedOutput("finding.json", "finding")], factory)

        assert outcome.status == "agent_output_invalid"
        assert not outcome.ok
        assert len(outcome.attempts) == 2
        assert outcome.attempts[1].errors == ["finding.json:$: The file was not written."]

    async def test_a_model_error_is_reported_with_its_file_and_json_path(self, tmp_qa_root: Path) -> None:
        write_writer_agent(tmp_qa_root)
        ctx = context(tmp_qa_root, AgentBudget(timeout_s=30, output_retries=0))
        folder = ctx.run_dir / "agents" / "writer" / "1"
        bug_without_quote = {key: value for key, value in finding(tmp_qa_root).items() if key != "spec_quote"}
        factory = Factory(writing_script(folder, [bug_without_quote]))

        outcome = await run_agent("writer", "Write it.", ctx, [ExpectedOutput("finding.json", "finding")], factory)

        assert outcome.status == "agent_output_invalid"
        assert outcome.attempts[0].errors == ["finding.json:$: 'spec_quote' is a required property"]

    async def test_more_turns_than_max_turns_stop_the_call(self, tmp_qa_root: Path) -> None:
        write_writer_agent(tmp_qa_root)
        ctx = context(tmp_qa_root)

        def play(prompt: str) -> List[Dict[str, JsonValue]]:
            return [assistant(MODEL, f"m{index}", tokens=usage(1, 1)) for index in range(8)] + [result(8)]

        outcome = await run_agent("writer", "Write it.", ctx, (), Factory(play))

        assert outcome.status == "max_turns_exceeded"
        assert outcome.attempts[0].turns == 6
        assert outcome.attempts[0].errors == ["More than 5 turns."]
        assert len(outcome.attempts) == 1

    async def test_the_cli_reporting_max_turns_is_max_turns_exceeded(self, tmp_qa_root: Path) -> None:
        write_writer_agent(tmp_qa_root)
        ctx = context(tmp_qa_root)

        def play(prompt: str) -> List[Dict[str, JsonValue]]:
            return [assistant(MODEL, "m1"), result(5, subtype="error_max_turns", is_error=True)]

        outcome = await run_agent("writer", "Write it.", ctx, (), Factory(play))

        assert outcome.status == "max_turns_exceeded"

    async def test_a_call_with_no_result_in_time_times_out(self, tmp_qa_root: Path) -> None:
        write_writer_agent(tmp_qa_root)
        ctx = context(tmp_qa_root, AgentBudget(timeout_s=0.3))
        factory = Factory(lambda prompt: [], hang=True)

        outcome = await run_agent("writer", "Write it.", ctx, (), factory)

        assert outcome.status == "timeout"
        assert outcome.attempts[0].errors == ["No result within 0.3 s."]
        assert len(outcome.attempts) == 1
        assert factory.made[0].closed

    async def test_more_tokens_than_the_ceiling_stop_the_call(self, tmp_qa_root: Path) -> None:
        write_writer_agent(tmp_qa_root)
        ctx = context(tmp_qa_root, AgentBudget(timeout_s=30, token_ceiling=1000))

        def play(prompt: str) -> List[Dict[str, JsonValue]]:
            return [
                assistant(MODEL, "m1", tokens=usage(400, 100, 0, 50_000)),
                assistant(MODEL, "m2", tokens=usage(600, 1)),
                result(2),
            ]

        outcome = await run_agent("writer", "Write it.", ctx, (), Factory(play))

        assert outcome.status == "token_ceiling_reached"
        assert outcome.attempts[0].turns == 2
        assert outcome.tokens_by_model[MODEL].cache_read == 50_000

    async def test_each_call_gets_its_own_numbered_folder(self, tmp_qa_root: Path) -> None:
        write_writer_agent(tmp_qa_root)
        ctx = context(tmp_qa_root)
        factory = Factory(lambda prompt: [assistant(MODEL, "m1"), result(1)])

        first = await run_agent("writer", "One.", ctx, (), factory)
        second = await run_agent("writer", "Two.", ctx, (), factory)

        assert first.agent_dir.endswith("/writer/1")
        assert second.agent_dir.endswith("/writer/2")


class TestAgentOptions:
    def test_the_options_come_from_the_agent_file_and_the_context(self, tmp_qa_root: Path) -> None:
        write_writer_agent(tmp_qa_root)
        ctx = context(tmp_qa_root)
        runner = AgentRunner(ctx)
        folder = ctx.agent_dir("writer")

        options = runner.options(ctx.load_agent("writer"), ctx.config.agents.default, folder)

        assert options.model == MODEL
        assert options.effort == "medium"
        assert options.max_turns == 5
        assert options.allowed_tools == ["Read", "Write"]
        assert options.system_prompt == f"You write the finding of run {RUN_ID}.\n"
        assert options.cwd == str(folder)
        assert options.permission_mode == "dontAsk"
        assert options.mcp_servers == {}

    def test_max_turns_falls_back_to_the_configuration(self, tmp_qa_root: Path) -> None:
        (tmp_qa_root / ".claude" / "agents" / "plain.md").write_text(
            f"---\nname: plain\ndescription: Plain.\nmodel: {MODEL}\n---\nHello.\n", encoding="utf-8"
        )
        ctx = context(tmp_qa_root, AgentBudget(max_turns=42))

        options = AgentRunner(ctx).options(ctx.load_agent("plain"), ctx.config.agents.default, tmp_qa_root)

        assert options.max_turns == 42
        assert options.effort is None

    def test_the_mcp_servers_an_agent_names_come_from_the_context(self, tmp_qa_root: Path) -> None:
        persona = {"name": "Claire", "summary": "Accountant.", "software_skill": "intermediate", "patience": "medium"}
        ctx = context(tmp_qa_root, persona=persona, mission_id="MIS-ACC-007", fingerprint="fr_3b9e51c0a2d4e6f8")
        server = {"command": "npx", "args": ["@playwright/mcp"]}
        ctx.mcp_servers["playwright"] = server  # type: ignore[assignment]
        spec = ctx.load_agent("persona-agent")

        options = AgentRunner(ctx).options(spec, ctx.config.agents.default, tmp_qa_root)

        assert options.mcp_servers == {"playwright": server}
        assert str(options.system_prompt).startswith("You are Claire: Accountant.\n")

    def test_an_mcp_server_the_context_lacks_is_refused(self, tmp_qa_root: Path) -> None:
        ctx = context(tmp_qa_root)
        with pytest.raises(SEAgentConfigError, match="needs the MCP server 'playwright'"):
            AgentRunner(ctx).options(ctx.load_agent("persona-agent"), ctx.config.agents.default, tmp_qa_root)
