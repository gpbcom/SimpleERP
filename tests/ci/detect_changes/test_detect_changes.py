from __future__ import annotations

# Standard library imports
import json
from pathlib import Path
from typing import ClassVar

# Third-party imports
import pytest

# First-party imports
from tests.ci.detect_changes.helpers import (
    BACKOFFICE,
    CUSTOMER_PORTAL,
    E2E_KEY,
    HELM_KEY,
    IMAGES_KEY,
    KEYS,
    OPENAPI_DOCUMENT,
    PACKAGES_KEY,
    REPOSITORY_KEY,
    SALES,
    SERVICES_KEY,
    STOCK,
    TYPESCRIPT_KEY,
    compact,
    detect,
    nothing,
    outputs,
    run_detector,
    write_repo,
    write_repo_without_front_ends,
)


class TestDetectChanges:
    STOCK_IMAGE: ClassVar[str] = compact([{"folder": STOCK, "name": "stock"}])

    def test_the_output_is_six_lines_in_the_contract_order(self, tmp_path: Path) -> None:
        write_repo(tmp_path)
        result = run_detector(tmp_path, [f"{SALES}/x.py"])
        assert [line.split("=", 1)[0] for line in result.stdout.splitlines()] == KEYS
        values = outputs(result)
        for key in (SERVICES_KEY, PACKAGES_KEY, TYPESCRIPT_KEY, IMAGES_KEY):
            assert isinstance(json.loads(values[key]), list)
        assert values[REPOSITORY_KEY] in {"true", "false"}
        assert values[HELM_KEY] in {"true", "false"}

    def test_no_changed_path_selects_nothing(self, tmp_path: Path) -> None:
        assert detect(tmp_path, []) == nothing()

    def test_a_change_to_one_service_selects_only_that_service_and_its_image(self, tmp_path: Path) -> None:
        changed = [
            f"{SALES}/src/sales/service/quotes/quote_service.py",
            f"{SALES}/conf/app.yaml",
            f"{SALES}/Dockerfile",
        ]
        assert detect(tmp_path, changed) == {
            **nothing(),
            SERVICES_KEY: compact([SALES]),
            IMAGES_KEY: compact([{"folder": SALES, "name": "sales"}]),
        }

    def test_two_services_are_selected_sorted_and_once_each(self, tmp_path: Path) -> None:
        changed = [f"{STOCK}/a.py", f"{SALES}/a.py", f"{STOCK}/b.py"]
        assert detect(tmp_path, changed)[SERVICES_KEY] == compact([SALES, STOCK])

    def test_a_service_selects_its_image_with_it(self, tmp_path: Path) -> None:
        values = detect(tmp_path, [f"{STOCK}/tests/test_x.py"])
        assert values[SERVICES_KEY] == compact([STOCK])
        assert values[IMAGES_KEY] == compact([{"folder": STOCK, "name": "stock"}])

    @pytest.mark.parametrize(
        "path",
        [
            "backend/gone/x.py",
            "backend/drafts/x.py",
            "backend/_template/x.py",
            "backend/.hidden/x.py",
            "backend/README.md",
            "frontend/mobile/src/main.ts",
        ],
    )
    def test_a_folder_that_is_not_a_project_selects_nothing(self, tmp_path: Path, path: str) -> None:
        assert detect(tmp_path, [path]) == nothing()

    @pytest.mark.parametrize(
        ("path", "package"),
        [("plugins/hello/src/hello/plugin.py", "plugins/hello"), ("sdk/src/erp_sdk/cli.py", "sdk")],
    )
    def test_a_plugin_or_the_sdk_selects_only_its_own_package(self, tmp_path: Path, path: str, package: str) -> None:
        assert detect(tmp_path, [path]) == {**nothing(), PACKAGES_KEY: compact([package])}

    def test_a_front_end_app_selects_its_project_and_its_image(self, tmp_path: Path) -> None:
        assert detect(tmp_path, [f"{BACKOFFICE}/src/main.ts"]) == {
            **nothing(),
            TYPESCRIPT_KEY: compact([BACKOFFICE]),
            IMAGES_KEY: compact([{"folder": BACKOFFICE, "name": "backoffice"}]),
            E2E_KEY: "true",
        }

    def test_a_portal_image_is_named_after_the_portal(self, tmp_path: Path) -> None:
        values = detect(tmp_path, [f"{CUSTOMER_PORTAL}/src/App.vue"])
        assert values[TYPESCRIPT_KEY] == compact([CUSTOMER_PORTAL])
        assert values[IMAGES_KEY] == compact([{"folder": CUSTOMER_PORTAL, "name": "portal-customer"}])

    def test_two_folders_never_share_an_image_name(self, tmp_path: Path) -> None:
        write_repo(tmp_path)
        for folder in ("backend/devops", "frontend/devops"):
            (tmp_path / folder).mkdir(parents=True, exist_ok=True)
            (tmp_path / folder / "Dockerfile").write_text("FROM scratch\n", encoding="utf-8")
        (tmp_path / "frontend/devops/package.json").write_text("{}\n", encoding="utf-8")
        result = run_detector(tmp_path, ["backend/devops/x.py", "frontend/devops/src/main.ts"])
        assert result.returncode == 0, result.stderr
        images = json.loads(outputs(result)[IMAGES_KEY])
        names = [image["name"] for image in images]
        assert sorted(names) == ["devops", "devops-console"]

    @pytest.mark.parametrize(
        "path", ["tests/conventions/x.py", ".claude/hooks/x.py", ".githooks/pre-push", "qa/src/qa_orchestrator/cli.py"]
    )
    def test_tests_and_harness_set_only_the_repository_flag(self, tmp_path: Path, path: str) -> None:
        assert detect(tmp_path, [path]) == {**nothing(), REPOSITORY_KEY: "true"}

    @pytest.mark.parametrize(
        "path",
        [
            ".github/workflows/gitflow.yml",
            ".github/workflows/stage.yml",
            ".github/workflows/qa-ci.yml",
            ".github/dependabot.yml",
        ],
    )
    def test_a_workflow_that_is_not_reused_runs_only_the_repository_tests(self, tmp_path: Path, path: str) -> None:
        assert detect(tmp_path, [path]) == {**nothing(), REPOSITORY_KEY: "true"}

    @pytest.mark.parametrize(
        "path",
        [
            "docs/specs/03-technical/data-model/devops-database.md",
            "docs/specs/03-technical/data-model/services/sales.md",
            "docs/specs/02-functional/f06-customers-and-sales/data/e-f06-01-customer.md",
            "docs/specs/03-technical/t03-audit-trail/data/e-t03-01-audit-entry.md",
            "docs/specs/08-sectors/sc01-construction/data/e-sc01-02-quote-lot.md",
        ],
    )
    def test_the_data_model_and_the_entity_pages_run_only_the_repository_tests(self, tmp_path: Path, path: str) -> None:
        assert detect(tmp_path, [path]) == {**nothing(), REPOSITORY_KEY: "true"}

    @pytest.mark.parametrize(
        "path",
        [
            "docs/specs/02-functional/f06-customers-and-sales/README.md",
            "README.md",
            "AGENT.md",
            "packs/countries/fr/vat.yaml",
        ],
    )
    def test_unrelated_paths_select_nothing(self, tmp_path: Path, path: str) -> None:
        assert detect(tmp_path, [path]) == nothing()

    def test_blank_lines_and_surrounding_spaces_are_ignored(self, tmp_path: Path) -> None:
        values = detect(tmp_path, ["", f"  {STOCK}/x.py  ", "   ", ""])
        assert values == {**nothing(), SERVICES_KEY: compact([STOCK]), IMAGES_KEY: self.STOCK_IMAGE}

    def test_an_unknown_argument_exits_with_two_and_a_usage_line(self, tmp_path: Path) -> None:
        write_repo(tmp_path)
        result = run_detector(tmp_path, [], "--bogus")
        assert result.returncode == 2
        assert "usage" in result.stderr.lower()

    def test_a_changed_openapi_document_selects_its_service_and_every_front_end(self, tmp_path: Path) -> None:
        values = detect(tmp_path, [f"{SALES}/{OPENAPI_DOCUMENT}"])
        assert values == {
            **nothing(),
            SERVICES_KEY: compact([SALES]),
            TYPESCRIPT_KEY: compact(sorted([BACKOFFICE, CUSTOMER_PORTAL, "frontend/packages/ui"])),
            IMAGES_KEY: compact(
                [
                    {"folder": SALES, "name": "sales"},
                    {"folder": BACKOFFICE, "name": "backoffice"},
                    {"folder": CUSTOMER_PORTAL, "name": "portal-customer"},
                ]
            ),
            E2E_KEY: "true",
        }

    @pytest.mark.parametrize(
        "path",
        [
            f"{SALES}/tests/{OPENAPI_DOCUMENT}",
            f"{SALES}/src/sales/{OPENAPI_DOCUMENT}",
            f"{SALES}/docs/{OPENAPI_DOCUMENT}",
        ],
    )
    def test_an_openapi_document_name_elsewhere_in_a_service_selects_no_front_end(
        self, tmp_path: Path, path: str
    ) -> None:
        values = detect(tmp_path, [path])
        assert values[TYPESCRIPT_KEY] == "[]"
        assert values[SERVICES_KEY] == compact([SALES])
        assert values[IMAGES_KEY] == compact([{"folder": SALES, "name": "sales"}])

    def test_another_file_of_a_service_selects_no_front_end(self, tmp_path: Path) -> None:
        values = detect(tmp_path, [f"{SALES}/conf/app.yaml"])
        assert values[TYPESCRIPT_KEY] == "[]"
        assert values[IMAGES_KEY] == compact([{"folder": SALES, "name": "sales"}])

    def test_a_changed_openapi_document_selects_nothing_extra_without_a_front_end_project(self, tmp_path: Path) -> None:
        write_repo_without_front_ends(tmp_path)
        result = run_detector(tmp_path, [f"{STOCK}/{OPENAPI_DOCUMENT}"])
        assert result.returncode == 0, result.stderr
        assert outputs(result) == {
            **nothing(),
            SERVICES_KEY: compact([STOCK]),
            IMAGES_KEY: self.STOCK_IMAGE,
        }
