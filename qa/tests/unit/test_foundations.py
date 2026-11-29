from __future__ import annotations

from pathlib import Path

import pytest
from claude_agent_sdk import AssistantMessage, ResultMessage, TextBlock, ToolUseBlock
from pydantic import ValidationError

from qa_orchestrator.config import QaConfig
from qa_orchestrator.documents import DocumentReader
from qa_orchestrator.paths import QaRoot
from qa_orchestrator.usage import TokenCounts, UsageRecorder
from qa_orchestrator.validate.issues import json_path
from qa_orchestrator.validate.markdown import MarkdownDocument


class TestQaConfig:
    def test_the_configuration_of_the_qa_root_loads_with_the_defaults_of_7_5(self, qa_root: Path) -> None:
        config = QaConfig.load(qa_root / "config" / "qa.yaml")
        assert config.budgets.per_run_usd_soft == 150
        assert config.budgets.per_run_usd_hard == 300
        assert config.budgets.persona_mission.max_steps == 120
        assert config.agents.default.timeout_s == 1800
        assert config.agents.for_agent("triager") == config.agents.default

    def test_an_unknown_key_is_refused(self, tmp_path: Path) -> None:
        path = tmp_path / "qa.yaml"
        path.write_text("budgets:\n  per_run_usd_sfot: 1\n", encoding="utf-8")
        with pytest.raises(ValidationError, match="per_run_usd_sfot"):
            QaConfig.load(path)

    def test_an_override_applies_to_its_agent_only(self, tmp_path: Path) -> None:
        path = tmp_path / "qa.yaml"
        path.write_text("agents:\n  overrides:\n    persona-agent:\n      timeout_s: 1500\n", encoding="utf-8")
        config = QaConfig.load(path)
        assert config.agents.for_agent("persona-agent").timeout_s == 1500
        assert config.agents.for_agent("triager").timeout_s == 1800


class TestDocumentReader:
    def test_yaml_dates_stay_strings(self, tmp_path: Path) -> None:
        path = tmp_path / "dossier.yaml"
        path.write_text("researched_at: 2026-12-15T09:12:00Z\napplies_from: 2026-09-01\n", encoding="utf-8")
        assert DocumentReader().read(path) == {"researched_at": "2026-12-15T09:12:00Z", "applies_from": "2026-09-01"}

    def test_json_lines_are_one_document_per_line(self, tmp_path: Path) -> None:
        path = tmp_path / "friction.jsonl"
        path.write_text('{"step": 1}\n\n{"step": 2}\n', encoding="utf-8")
        assert DocumentReader().read(path) == [{"step": 1}, {"step": 2}]

    @pytest.mark.parametrize(("name", "text", "message"), [("a.json", "{", "does not parse"), ("a.txt", "", "Unknown")])
    def test_unreadable_documents_are_refused(self, tmp_path: Path, name: str, text: str, message: str) -> None:
        path = tmp_path / name
        path.write_text(text, encoding="utf-8")
        with pytest.raises(ValueError, match=message):
            DocumentReader().read(path)


class TestUsageRecorder:
    def test_a_response_split_in_blocks_counts_once_and_the_result_wins(self) -> None:
        recorder = UsageRecorder()
        tokens = {"input_tokens": 3, "output_tokens": 4, "cache_creation_input_tokens": 5, "cache_read_input_tokens": 6}
        for block in (TextBlock(text="a"), ToolUseBlock(id="t", name="Read", input={})):
            recorder.record(AssistantMessage(content=[block], model="m", usage=tokens, message_id="x"))
        assert recorder.turns == 1
        assert recorder.tool_calls == {"Read": 1}
        assert recorder.by_model() == {"m": TokenCounts(input=3, output=4, cache_write=5, cache_read=6)}
        assert recorder.billable() == 12
        recorder.record(
            ResultMessage(
                subtype="success",
                duration_ms=1,
                duration_api_ms=1,
                is_error=False,
                num_turns=1,
                session_id="s",
                model_usage={"m": {"inputTokens": 30, "outputTokens": 40, "cacheReadInputTokens": 60}},
            )
        )
        assert recorder.by_model() == {"m": TokenCounts(input=30, output=40, cache_write=0, cache_read=60)}


class TestMarkdownDocument:
    def test_a_four_backtick_fence_holds_a_three_backtick_one(self) -> None:
        text = "# T\n\n````markdown\n# Inner\n\n```bash\nls\n```\n````\n\n```mermaid\nflowchart LR\n  A --> B\n```\n"
        document = MarkdownDocument(text)
        blocks = document.blocks()
        assert [(block.info, block.start) for block in blocks] == [("markdown", 3), ("mermaid", 11)]
        assert blocks[0].text == "# Inner\n\n```bash\nls\n```\n"
        assert [heading for _, _, heading in document.headings()] == ["T"]

    def test_anchors_are_html_anchors_and_heading_slugs(self) -> None:
        document = MarkdownDocument(
            '<a id="ch-1"></a>\n\n## 1. Architecture\n\n### Q0 — Bootstrap\n\n## 1. Architecture\n'
        )
        assert document.anchors() == {"ch-1", "1-architecture", "q0--bootstrap", "1-architecture-1"}

    def test_the_restored_design_document_has_its_structure(self, qa_root: Path) -> None:
        document = MarkdownDocument((qa_root / "docs" / "SIMPLEERP-QA-FLEET.md").read_text(encoding="utf-8"))
        headings = [(level, text) for _, level, text in document.headings()]
        assert headings[0] == (1, "SimpleERP QA Persona Fleet — Design and Implementation Specification")
        assert (2, "1. Architecture") in headings
        assert (3, "2.3 Isolation architecture") in headings
        assert (4, "2.3.1 Controls") in headings
        assert (3, "14.3 D-16: the fleet in the monorepo") in headings
        assert (2, "Appendix A. CLAUDE.md (copy verbatim to the repo root)") in headings
        assert {"ch-1", "s-2-3-1", "app-c-finding", "s-14-3"} <= document.anchors()
        infos = [block.info for block in document.blocks()]
        assert infos.count("mermaid") == 28
        assert infos.count("json") == 20


class TestPaths:
    def test_the_root_is_found_from_a_folder_below_it(self, qa_root: Path, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.delenv("QA_ROOT", raising=False)
        assert QaRoot().find(qa_root / "src" / "qa_orchestrator") == qa_root

    def test_qa_root_names_it_explicitly(self, tmp_qa_root: Path, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setenv("QA_ROOT", str(tmp_qa_root))
        assert QaRoot().find(Path("/")) == tmp_qa_root

    def test_json_paths_name_keys_and_indexes(self) -> None:
        assert json_path(["needs", 0, "sources"]) == "$.needs[0].sources"
        assert json_path([]) == "$"
