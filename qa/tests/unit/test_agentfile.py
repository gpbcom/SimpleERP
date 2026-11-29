from __future__ import annotations

from pathlib import Path

import pytest

from qa_orchestrator.agentfile import AgentFileReader, SEAgentFileError, SEAgentPlaceholderMissing, load_agent


def write_agent(folder: Path, name: str, frontmatter: str, body: str = "You help.\n") -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"{name}.md"
    path.write_text(f"---\n{frontmatter}---\n{body}", encoding="utf-8")
    return path


class TestAgentFile:
    def test_the_three_agents_of_chapter_11_parse(self, qa_root: Path) -> None:
        agents = AgentFileReader(qa_root / ".claude" / "agents").load_all()
        assert sorted(agents) == ["persona-agent", "persona-researcher", "triager"]
        researcher = agents["persona-researcher"]
        assert researcher.model == "claude-fable-5-2"
        assert researcher.effort == "high"
        assert researcher.max_turns == 200
        assert researcher.tools == ["WebSearch", "WebFetch", "Read", "Write"]
        persona = agents["persona-agent"]
        assert persona.mcp_server_names() == ["playwright"]
        assert persona.tools == ["Read", "Write", "mcp__playwright__*"]
        assert agents["triager"].tools[1:] == ["mcp__qa__rerun_script", "mcp__qa__spec_search", "mcp__qa__manifest"]

    def test_the_body_keeps_its_text_and_lists_its_placeholders(self, qa_root: Path) -> None:
        persona = load_agent("persona-agent", qa_root / ".claude" / "agents")
        assert persona.body.startswith("You are {persona.name}: {persona.summary}\n")
        assert persona.placeholders() == [
            "persona.name",
            "persona.summary",
            "persona.software_skill",
            "persona.patience",
            "run_id",
            "mission_id",
            "fingerprint",
        ]

    def test_placeholders_are_filled_through_mappings_and_attributes(self, qa_root: Path) -> None:
        researcher = load_agent("persona-researcher", qa_root / ".claude" / "agents")
        prompt = researcher.render_prompt({"persona_id": "accountant"})
        assert "personas/index.yaml (entry for accountant)" in prompt
        assert "{persona_id}" not in prompt

        class Card:
            name = "Claire"
            summary = "In-house accountant."
            software_skill = "intermediate"
            patience = "medium"

        persona = load_agent("persona-agent", qa_root / ".claude" / "agents")
        text = persona.render_prompt(
            {
                "persona": Card(),
                "run_id": "P3-7c21e0a94b1f-a1",
                "mission_id": "MIS-ACC-007",
                "fingerprint": "fr_3b9e51c0a2d4e6f8",
            }
        )
        assert text.startswith("You are Claire: In-house accountant.\n")
        assert "runs/P3-7c21e0a94b1f-a1/missions/MIS-ACC-007.yaml" in text

    def test_a_missing_placeholder_names_every_one_missing(self, qa_root: Path) -> None:
        persona = load_agent("persona-agent", qa_root / ".claude" / "agents")
        with pytest.raises(SEAgentPlaceholderMissing, match=r"persona\.name, persona\.summary"):
            persona.render_prompt({"run_id": "P3-7c21e0a94b1f-a1"})

    def test_json_braces_in_a_body_are_no_placeholders(self, tmp_path: Path) -> None:
        path = write_agent(tmp_path, "writer", "name: writer\ndescription: Writes.\nmodel: m\n", 'Write {"a": 1}.\n')
        spec = AgentFileReader(tmp_path).parse(path)
        assert spec.placeholders() == []
        assert spec.render_prompt({}) == 'Write {"a": 1}.\n'

    def test_tools_may_be_a_list(self, tmp_path: Path) -> None:
        write_agent(tmp_path, "lister", "name: lister\ndescription: Lists.\nmodel: m\ntools: [Read, Grep]\n")
        assert load_agent("lister", tmp_path).tools == ["Read", "Grep"]

    @pytest.mark.parametrize(
        ("frontmatter", "message"),
        [
            ("name: bad\ndescription: Bad.\nmodel: m\nmaxturns: 3\n", "unknown frontmatter key 'maxturns'"),
            ("name: other\ndescription: Bad.\nmodel: m\n", "is not the file's name"),
            ("name: bad\ndescription: Bad.\n", "invalid model"),
            ("name: bad\ndescription: Bad.\nmodel: m\neffort: extreme\n", "invalid effort"),
            ("name: bad\ndescription: Bad.\nmodel: m\nmaxTurns: 0\n", "invalid maxTurns"),
            ("name: bad\n description: [\n", "not valid YAML"),
        ],
    )
    def test_an_invalid_frontmatter_is_refused(self, tmp_path: Path, frontmatter: str, message: str) -> None:
        path = write_agent(tmp_path, "bad", frontmatter)
        with pytest.raises(SEAgentFileError, match=message):
            AgentFileReader(tmp_path).parse(path)

    def test_a_file_without_frontmatter_is_refused(self, tmp_path: Path) -> None:
        path = tmp_path / "plain.md"
        path.write_text("You help.\n", encoding="utf-8")
        with pytest.raises(SEAgentFileError, match="no frontmatter"):
            AgentFileReader(tmp_path).parse(path)

    def test_an_unknown_agent_is_refused(self, tmp_path: Path) -> None:
        with pytest.raises(SEAgentFileError, match="No agent named 'ghost'"):
            load_agent("ghost", tmp_path)
