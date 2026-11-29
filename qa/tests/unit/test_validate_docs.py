from __future__ import annotations

import shutil
from pathlib import Path
from typing import List

import pytest

from qa_orchestrator.validate.agents_check import AgentFilesCheck
from qa_orchestrator.validate.appendices import AppendixCheck
from qa_orchestrator.validate.links import LinkCheck
from qa_orchestrator.validate.mermaid import MermaidCheck

DESIGN = "docs/SIMPLEERP-QA-FLEET.md"
needs_node = pytest.mark.skipif(
    shutil.which("node") is None or not (Path(__file__).resolve().parents[2] / "node_modules" / "mermaid").is_dir(),
    reason="Node and `npm ci` in qa/ are needed to parse Mermaid (CI installs both).",
)


def lines(issues: object) -> List[str]:
    return [str(issue) for issue in issues]  # type: ignore[attr-defined]


def replace_in(path: Path, old: str, new: str, last: bool = False) -> None:
    text = path.read_text(encoding="utf-8")
    assert old in text
    if last:
        head, _, tail = text.rpartition(old)
        path.write_text(head + new + tail, encoding="utf-8")
    else:
        path.write_text(text.replace(old, new, 1), encoding="utf-8")


class TestAppendixCheck:
    def test_claude_md_and_the_contracts_are_the_copies_of_the_appendices(self, qa_root: Path) -> None:
        report = AppendixCheck(qa_root).run()
        assert report.issues == []
        assert report.counts == {"copies": 15}

    def test_an_edited_claude_md_is_reported_at_its_first_different_line(self, tmp_qa_root: Path) -> None:
        replace_in(tmp_qa_root / "CLAUDE.md", "Python 3.12", "Python 3.11")

        found = lines(AppendixCheck(tmp_qa_root).run().issues)

        assert len(found) == 1
        assert found[0].startswith("CLAUDE.md:line 50: Differs from Appendix A of docs/SIMPLEERP-QA-FLEET.md")

    def test_a_schema_changed_in_the_doc_only_is_reported(self, tmp_qa_root: Path) -> None:
        replace_in(tmp_qa_root / DESIGN, '"maxLength": 140', '"maxLength": 120')

        found = lines(AppendixCheck(tmp_qa_root).run().issues)

        assert found == [
            "contracts/finding.schema.json:line 43: Differs from the appendix block of finding.schema.json of "
            "docs/SIMPLEERP-QA-FLEET.md: update both in the same change. [appendices]"
        ]

    def test_missing_and_extra_copies_are_reported(self, tmp_qa_root: Path) -> None:
        (tmp_qa_root / "contracts" / "examples" / "scenario.example.json").unlink()
        shutil.copy(
            tmp_qa_root / "contracts" / "examples" / "finding.example.json",
            tmp_qa_root / "contracts" / "examples" / "extra.example.json",
        )

        found = lines(AppendixCheck(tmp_qa_root).run().issues)

        assert found == [
            "contracts/examples/scenario.example.json:line 1: The file is missing: extract it from the appendix block "
            "of scenario.example.json of docs/SIMPLEERP-QA-FLEET.md. [appendices]",
            "contracts/examples/extra.example.json:line 1: No appendix of docs/SIMPLEERP-QA-FLEET.md holds this file. "
            "[appendices]",
        ]

    def test_invalid_json_in_an_appendix_is_reported(self, tmp_qa_root: Path) -> None:
        replace_in(tmp_qa_root / DESIGN, '"maxLength": 140\n', '"maxLength": 140,\n', last=True)

        found = lines(AppendixCheck(tmp_qa_root).run().issues)

        assert any("contracts/finding.schema.json: invalid JSON" in line for line in found)


class TestMermaidCheck:
    def test_the_design_document_has_every_diagram_of_the_spec(self, qa_root: Path) -> None:
        diagrams = MermaidCheck(qa_root).diagrams()
        files = {diagram.file for diagram in diagrams}
        assert len([diagram for diagram in diagrams if diagram.file == DESIGN]) == 28
        assert files <= {DESIGN, "README.md"}
        kinds = {diagram.text.split()[0] for diagram in diagrams if diagram.file == DESIGN}
        assert kinds == {
            "erDiagram",
            "flowchart",
            "gantt",
            "mindmap",
            "pie",
            "quadrantChart",
            "sequenceDiagram",
            "stateDiagram-v2",
            "xychart-beta",
        }

    @needs_node
    def test_every_diagram_of_the_docs_parses(self, qa_root: Path) -> None:
        report = MermaidCheck(qa_root).run()
        assert report.issues == []
        assert report.counts["diagrams"] >= 28

    @needs_node
    def test_a_broken_diagram_is_reported_with_its_file_and_line(self, tmp_qa_root: Path) -> None:
        replace_in(tmp_qa_root / DESIGN, "  [*] --> RECEIVED\n", "  [*] --> RECEIVED -->\n")

        found = lines(MermaidCheck(tmp_qa_root).run().issues)

        assert len(found) == 1
        assert found[0].startswith(f"{DESIGN}:line ")
        assert "Mermaid does not parse" in found[0]

    def test_a_missing_node_is_an_error_not_a_skip(self, tmp_qa_root: Path) -> None:
        found = lines(MermaidCheck(tmp_qa_root, node="no-such-node-binary").run().issues)
        assert found == [
            "tools/mermaid/parse.mjs:line 1: Node is not installed ('no-such-node-binary'): the diagrams can't be "
            "parsed. [mermaid]"
        ]


class TestLinkCheck:
    def test_the_links_of_the_docs_resolve(self, qa_root: Path) -> None:
        report = LinkCheck(qa_root).run()
        assert report.issues == []
        assert report.counts["links"] >= 20

    def test_broken_links_and_anchors_are_reported(self, tmp_qa_root: Path) -> None:
        (tmp_qa_root / "docs" / "other.md").write_text(
            "# Other\n\n## Some heading\n\n"
            "[ok](SIMPLEERP-QA-FLEET.md#ch-1) [slug](#some-heading) [web](https://example.org/x)\n"
            "[gone](missing.md) [anchor](SIMPLEERP-QA-FLEET.md#ch-99) [out](../../AGENT.md)\n"
            "`[code](missing.md)`\n\n```text\n[fenced](missing.md)\n```\n",
            encoding="utf-8",
        )

        found = lines(LinkCheck(tmp_qa_root).run().issues)

        assert found == [
            "docs/other.md:line 6: The link 'missing.md' points to a file that does not exist. [links]",
            "docs/other.md:line 6: The link 'SIMPLEERP-QA-FLEET.md#ch-99' names an anchor its file does not have. "
            "[links]",
            "docs/other.md:line 6: The link '../../AGENT.md' leaves the QA root. [links]",
        ]


class TestAgentFilesCheck:
    def test_the_agents_parse_and_use_the_models_of_chapter_11(self, qa_root: Path) -> None:
        report = AgentFilesCheck(qa_root).run()
        assert report.issues == []
        assert report.counts == {"agents": 3}

    def test_an_agent_with_another_model_or_a_bad_file_is_reported(self, tmp_qa_root: Path) -> None:
        replace_in(tmp_qa_root / ".claude" / "agents" / "triager.md", "model: claude-opus-5-5", "model: gpt-x")
        (tmp_qa_root / ".claude" / "agents" / "broken.md").write_text("No frontmatter.\n", encoding="utf-8")

        found = lines(AgentFilesCheck(tmp_qa_root).run().issues)

        assert found == [
            ".claude/agents/broken.md:frontmatter: broken.md: no frontmatter. The file must start with a '---' line. "
            "[agents]",
            ".claude/agents/triager.md:frontmatter.model: The model 'gpt-x' is not in config/models.yaml. [agents]",
        ]
