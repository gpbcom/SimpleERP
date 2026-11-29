from __future__ import annotations

import json
from pathlib import Path
from typing import List

from qa_orchestrator.validate.schemas import SchemaCheck


def issues(root: Path) -> List[str]:
    return [str(issue) for issue in SchemaCheck(root).run().issues]


class TestSchemaCheck:
    def test_the_contracts_of_the_qa_root_are_valid(self, qa_root: Path) -> None:
        report = SchemaCheck(qa_root).run()
        assert report.issues == []
        assert report.counts == {"schemas": 7, "documents": 7}

    def test_an_invalid_example_is_reported_with_its_file_and_json_path(self, tmp_qa_root: Path) -> None:
        path = tmp_qa_root / "contracts" / "examples" / "persona-dossier.example.json"
        document = json.loads(path.read_text(encoding="utf-8"))
        document["needs"][1]["sources"] = ["S-3"]
        path.write_text(json.dumps(document), encoding="utf-8")

        assert issues(tmp_qa_root) == [
            "contracts/examples/persona-dossier.example.json:$.needs[1].sources[0]: "
            "'S-3' does not match '^S-[0-9]{3}$' [schemas]"
        ]

    def test_a_ledger_finding_is_validated_against_its_schema(self, tmp_qa_root: Path) -> None:
        source = tmp_qa_root / "contracts" / "examples" / "finding.example.json"
        document = json.loads(source.read_text(encoding="utf-8"))
        document["occurrences"][0]["seen_at"] = "yesterday"
        ledger = tmp_qa_root / "ledger" / "findings"
        ledger.mkdir(parents=True)
        (ledger / "bug_5c0d2f19a7e3b641.json").write_text(json.dumps(document), encoding="utf-8")

        assert issues(tmp_qa_root) == [
            "ledger/findings/bug_5c0d2f19a7e3b641.json:$.occurrences[0].seen_at: 'yesterday' is not a 'date-time' "
            "[schemas]"
        ]

    def test_a_yaml_dossier_keeps_its_dates_as_strings(self, tmp_qa_root: Path) -> None:
        source = tmp_qa_root / "contracts" / "examples" / "persona-dossier.example.json"
        document = json.loads(source.read_text(encoding="utf-8"))
        folder = tmp_qa_root / "personas" / "accountant"
        folder.mkdir(parents=True)
        lines = [f"{key}: {json.dumps(value)}" for key, value in document.items() if key != "researched_at"]
        (folder / "dossier.yaml").write_text("\n".join([*lines, "researched_at: 2026-12-15T09:12:00Z"]) + "\n")

        report = SchemaCheck(tmp_qa_root).run()

        assert report.issues == []
        assert report.counts["documents"] == 8

    def test_a_document_the_schema_accepts_but_the_model_refuses_is_reported(self, tmp_qa_root: Path) -> None:
        source = tmp_qa_root / "contracts" / "examples" / "milestone-event.example.json"
        document = json.loads(source.read_text(encoding="utf-8"))
        document["emitted_at"] = "2026-12-14T10:42:00"
        (tmp_qa_root / "events").mkdir()
        (tmp_qa_root / "events" / "P3.json").write_text(json.dumps(document), encoding="utf-8")

        found = issues(tmp_qa_root)

        assert len(found) == 1
        assert found[0].startswith("events/P3.json:$.emitted_at: ")

    def test_a_missing_or_invalid_schema_is_reported(self, tmp_qa_root: Path) -> None:
        (tmp_qa_root / "contracts" / "scenario.schema.json").unlink()
        path = tmp_qa_root / "contracts" / "finding.schema.json"
        schema = json.loads(path.read_text(encoding="utf-8"))
        schema["properties"]["title"]["maxLength"] = "long"
        path.write_text(json.dumps(schema), encoding="utf-8")
        (tmp_qa_root / "contracts" / "ticket.schema.json").write_text("{}", encoding="utf-8")

        found = issues(tmp_qa_root)

        assert "contracts/scenario.schema.json:$: The schema file is missing. [schemas]" in found
        assert "contracts/ticket.schema.json:$: No contract of the registry has this schema. [schemas]" in found
        assert any(
            line.startswith("contracts/finding.schema.json:$.properties.title.maxLength: Invalid schema")
            for line in found
        )

    def test_a_document_that_does_not_parse_is_reported(self, tmp_qa_root: Path) -> None:
        (tmp_qa_root / "contracts" / "examples" / "scenario.example.json").write_text("{", encoding="utf-8")

        found = issues(tmp_qa_root)

        assert len(found) == 1
        assert found[0].startswith("contracts/examples/scenario.example.json:$: scenario.example.json does not parse")
