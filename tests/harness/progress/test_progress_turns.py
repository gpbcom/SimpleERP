"""An agent that ends without its result at its ``maxTurns`` limit is labelled capped, apart from one that ran out of
context, and each step of the timings records its turns and its effort level (TKT-7, TKT-9, TKT-10, L-81).

The journal says only that an agent ended without its result (L-62). Its transcript counts its turns, and its file in
``.claude/agents/`` sets its limit, so ``progress.py`` can tell a capped agent from the rest, and TKT-7 can compare
effort levels on the turns and tokens of real tickets.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional

from erp_harness.models.json_types import JsonTypes
from erp_harness.reports.progress.live.run_reader import RunReader
from erp_harness.reports.progress.transcripts.agent_file import AgentFile
from tests.harness.wiring.helpers import agent_frontmatter, agent_path

REPOSITORY = Path(__file__).resolve().parents[3]
SCRIPT = REPOSITORY / ".claude" / "scripts" / "reports" / "progress.py"
TICKET = "T9.11"
RUN_ID = "wf_turns_probe"
USAGE = {"input_tokens": 10, "output_tokens": 1_000}


def main_checkout() -> Path:
    out = subprocess.run(
        ["git", "-C", str(REPOSITORY), "worktree", "list", "--porcelain"], capture_output=True, text=True, check=True
    ).stdout
    return Path(out.splitlines()[0].split(" ", 1)[1])


def limit_of(kind: str) -> int:
    return int(agent_frontmatter(agent_path(kind))["maxTurns"])


def transcript(replies: int, effort: Optional[str]) -> str:
    rows: List[str] = []
    for number in range(replies):
        stamp = f"2026-12-09T10:{number // 60:02d}:{number % 60:02d}"
        message = {"id": f"m{number}", "model": "claude-sonnet-5-5", "usage": USAGE}
        row: JsonTypes.Object = {"type": "assistant", "timestamp": stamp, "message": message}
        if effort:
            row["effort"] = effort
        rows += [json.dumps(row), json.dumps(row)]
    return "\n".join(rows) + "\n"


def a_run(config_dir: Path) -> Path:
    """Write a run whose implementer ends at its turn limit, a second one below it, a failed verifier and a worker."""
    project = config_dir / "projects" / re.sub(r"[^A-Za-z0-9]", "-", str(main_checkout()))
    run = project / "session" / "subagents" / "workflows" / RUN_ID
    run.mkdir(parents=True)
    agents: Dict[str, JsonTypes.Object] = {
        "a1": {
            "label": "K01 implementer",
            "kind": "implementer",
            "replies": limit_of("implementer"),
            "effort": "medium",
        },
        "a2": {"label": "K02 implementer", "kind": "implementer", "replies": 3, "effort": "medium"},
        "a3": {"label": "verifier round 1", "kind": "verifier", "replies": 2, "effort": None},
        "a4": {"label": "K03 test-writer", "kind": "test-writer", "replies": 5, "effort": "high"},
    }
    journal: List[JsonTypes.Object] = []
    for ident, agent in agents.items():
        label, phase = f"{TICKET} {agent['label']}", "Verify" if ident == "a3" else "Waves"
        journal.append({"type": "started", "key": ident, "label": label, "phase": phase, "agentId": ident})
        meta = {"agentType": agent["kind"], "model": "claude-sonnet-5-5"}
        (run / f"agent-{ident}.meta.json").write_text(json.dumps(meta), encoding="utf-8")
        text = transcript(int(agent["replies"]), agent["effort"])  # type: ignore[arg-type]
        (run / f"agent-{ident}.jsonl").write_text(text, encoding="utf-8")
    journal += [
        {"type": "failed", "key": "a1", "agentId": "a1"},
        {"type": "failed", "key": "a2", "agentId": "a2"},
        {"type": "result", "key": "a3", "result": {"passed": False, "failures": []}},
        {"type": "result", "key": "a4", "result": {"status": "done"}},
    ]
    (run / "journal.jsonl").write_text("".join(json.dumps(event) + "\n" for event in journal), encoding="utf-8")
    return run


def timings(config_dir: Path) -> Dict[str, List[str]]:
    env = {**os.environ, "CLAUDE_CONFIG_DIR": str(config_dir)}
    command = [sys.executable, str(SCRIPT), "timings", "--ticket", TICKET]
    result = subprocess.run(command, capture_output=True, text=True, env=env, check=False, timeout=60)
    assert result.returncode == 0, result.stdout + result.stderr
    rows: Dict[str, List[str]] = {}
    for line in result.stdout.splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if line.startswith("|") and f" {TICKET} " in f" {cells[0]}":
            rows[cells[0].split(f"{TICKET} ", 1)[1]] = cells
    assert "| Step | Model | Effort | Turns | Start |" in result.stdout
    return rows


class TestProgressTurns:
    def test_the_timings_label_an_agent_that_ended_at_its_turn_limit_as_capped(self, tmp_path: Path) -> None:
        a_run(tmp_path)
        limit = limit_of("implementer")
        rows = timings(tmp_path)
        assert rows["K01 implementer"][0].startswith("🧱 ")
        assert rows["K01 implementer"][3] == f"{limit} · 🧱 capped at {limit} turns"

    def test_the_timings_keep_ended_without_its_result_below_the_turn_limit(self, tmp_path: Path) -> None:
        a_run(tmp_path)
        rows = timings(tmp_path)
        assert rows["K02 implementer"][0].startswith("❌ ")
        assert rows["K02 implementer"][3] == "3 · ended without its result"

    def test_each_step_of_the_timings_records_its_turns_and_its_effort(self, tmp_path: Path) -> None:
        a_run(tmp_path)
        rows = timings(tmp_path)
        assert rows["K03 test-writer"][2:4] == ["high", "5"]
        assert rows["K03 test-writer"][0].startswith("✅ ")
        verifier_effort = agent_frontmatter(agent_path("verifier"))["effort"]
        assert rows["verifier round 1"][2:4] == [verifier_effort, "2"]

    def test_a_failed_check_round_is_marked_apart_from_a_failed_agent(self, tmp_path: Path) -> None:
        a_run(tmp_path)
        assert timings(tmp_path)["verifier round 1"][0].startswith("🔁 ")

    def test_the_watch_labels_an_agent_that_ended_at_its_turn_limit_as_capped(self, tmp_path: Path) -> None:
        live = RunReader().read(a_run(tmp_path))
        limit = limit_of("implementer")
        agents = {agent.label: agent for agent in live.agents}
        capped = agents[f"{TICKET} K01 implementer"]
        assert capped.state == "🧱"
        assert capped.result == f"🧱 capped at {limit} turns: the workflow retries it or stops"
        below = agents[f"{TICKET} K02 implementer"]
        assert below.state == "❌"
        assert below.result == RunReader.FAILED_RESULT

    def test_an_agent_without_a_file_is_never_capped(self, tmp_path: Path) -> None:
        agents = AgentFile(tmp_path)
        assert agents.settings("nobody").max_turns is None
        assert agents.ending("nobody", 500) == AgentFile.UNFINISHED
