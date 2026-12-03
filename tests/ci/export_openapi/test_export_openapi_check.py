"""``export_openapi.py --check`` holds the committed document to the exact bytes the export writes (TKT-6).

A change to a committed OpenAPI document runs Playwright and regenerates the api-client, so the document must move
only when the API does: CI runs the check under two hash seeds, which fails a document built from a set.
"""

from __future__ import annotations

import json
from pathlib import Path

from tests.ci.export_openapi.conftest import ServiceWriter
from tests.ci.export_openapi.helpers import SET_FACTORY, run_export


class TestExportOpenapiCheck:
    def test_a_freshly_exported_document_passes_and_is_not_written_again(self, service: Path, work_dir: Path) -> None:
        run_export([str(service)], work_dir, service / "src")
        document = service / "openapi.json"
        before = (document.read_bytes(), document.stat().st_mtime_ns)
        result = run_export(["--check", str(service)], work_dir, service / "src")
        assert (result.returncode, result.stdout.strip()) == (0, f"{service}/openapi.json is the exported document.")
        assert (document.read_bytes(), document.stat().st_mtime_ns) == before

    def test_the_same_json_in_other_bytes_fails_with_the_command_that_regenerates_it(
        self, service: Path, work_dir: Path
    ) -> None:
        run_export([str(service)], work_dir, service / "src")
        document = service / "openapi.json"
        reformatted = json.dumps(json.loads(document.read_text(encoding="utf-8")), indent=4) + "\n"
        document.write_text(reformatted, encoding="utf-8")
        result = run_export(["--check", str(service)], work_dir, service / "src")
        assert result.returncode == 1
        assert "is not, byte for byte, the exported document" in result.stderr
        assert f"uv run --package service python .github/scripts/api/export_openapi.py {service}" in result.stderr
        assert document.read_text(encoding="utf-8") == reformatted

    def test_a_missing_document_fails(self, service: Path, work_dir: Path) -> None:
        result = run_export(["--check", str(service)], work_dir, service / "src")
        assert result.returncode == 1
        assert not (service / "openapi.json").exists()

    def test_a_document_that_depends_on_the_hash_seed_fails_under_another_seed(
        self, tmp_path: Path, writer: ServiceWriter, work_dir: Path
    ) -> None:
        service = writer.write(tmp_path / "service", SET_FACTORY)
        assert run_export([str(service)], work_dir, service / "src", seed=0).returncode == 0
        codes = {
            run_export(["--check", str(service)], work_dir, service / "src", seed=seed).returncode
            for seed in range(1, 6)
        }
        assert 1 in codes

    def test_a_deterministic_document_passes_under_every_seed(self, service: Path, work_dir: Path) -> None:
        assert run_export([str(service)], work_dir, service / "src", seed=0).returncode == 0
        for seed in range(1, 4):
            assert run_export(["--check", str(service)], work_dir, service / "src", seed=seed).returncode == 0

    def test_an_option_in_place_of_the_folder_is_refused(self, service: Path, work_dir: Path) -> None:
        result = run_export(["--check", "--check"], work_dir, service / "src")
        assert result.returncode == 2
        assert result.stderr.strip() == "Usage: export_openapi.py [--check] <service folder>"
