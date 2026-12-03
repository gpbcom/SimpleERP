from __future__ import annotations

import json
from pathlib import Path
from typing import ClassVar, Dict

import pytest

from erp_harness.layout.paths.repository_paths import RepositoryPaths


class TestRepositoryPaths:
    ROOT: ClassVar[Path] = Path(__file__).resolve().parents[2]
    D576: ClassVar[str] = "docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md"
    COMPOSE: ClassVar[str] = "services:\n  web:\n    build:\n      context: {context}\n      dockerfile: {dockerfile}\n"

    def write(self, root: Path, files: Dict[str, str]) -> None:
        for name, text in files.items():
            path = root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")

    def only_problem(self, root: Path, name: str) -> None:
        problems = RepositoryPaths(root).problems()
        assert len(problems) == 1
        assert problems[0].startswith(name)

    def test_a_readme_link_to_a_missing_file_is_a_problem(self, tmp_path: Path) -> None:
        self.write(tmp_path, {"README.md": "See [the guide](docs/missing.md).\n"})
        self.only_problem(tmp_path, "README.md")

    def test_an_href_to_a_missing_file_in_a_technical_page_is_a_problem(self, tmp_path: Path) -> None:
        self.write(tmp_path, {"docs/technical/page.md": '<a href="gone.html">gone</a>\n'})
        self.only_problem(tmp_path, "docs/technical/page.md")

    def test_a_dockerfile_copy_of_a_missing_source_is_a_problem(self, tmp_path: Path) -> None:
        self.write(tmp_path, {"backend/api/Dockerfile": "FROM scratch\nCOPY missing/file.txt /app/\n"})
        self.only_problem(tmp_path, "backend/api/Dockerfile")

    def test_a_compose_build_context_that_is_no_folder_is_a_problem(self, tmp_path: Path) -> None:
        text = self.COMPOSE.format(context="nowhere", dockerfile="Dockerfile")
        self.write(tmp_path, {"compose.e2e.yaml": text})
        self.only_problem(tmp_path, "compose.e2e.yaml")

    def test_a_compose_dockerfile_that_is_no_file_is_a_problem(self, tmp_path: Path) -> None:
        text = self.COMPOSE.format(context="app", dockerfile="Missing.Dockerfile")
        self.write(tmp_path, {"compose.e2e.yaml": text, "app/keep.txt": "x\n"})
        self.only_problem(tmp_path, "compose.e2e.yaml")

    def test_a_dependabot_directory_that_is_no_folder_is_a_problem(self, tmp_path: Path) -> None:
        text = 'version: 2\nupdates:\n  - package-ecosystem: pip\n    directory: "/nowhere"\n'
        self.write(tmp_path, {".github/dependabot.yml": text})
        self.only_problem(tmp_path, ".github/dependabot.yml")

    def test_a_package_script_input_to_a_missing_file_is_a_problem(self, tmp_path: Path) -> None:
        text = json.dumps({"scripts": {"gen": "tool --input missing.json --out x"}})
        self.write(tmp_path, {"frontend/app/package.json": text})
        self.only_problem(tmp_path, "frontend/app/package.json")

    def test_agent_md_naming_a_retired_path_is_a_problem(self, tmp_path: Path) -> None:
        self.write(tmp_path, {"AGENT.md": "Services live in backend/services/x today.\n"})
        self.only_problem(tmp_path, "AGENT.md")

    def test_a_clean_tree_has_no_problem(self, tmp_path: Path) -> None:
        self.write(tmp_path, {"README.md": "See [self](README.md).\n", "docs/a.md": "x\n"})
        assert RepositoryPaths(tmp_path).problems() == []

    @pytest.mark.parametrize(
        "text",
        [
            "```\n[x](missing.md)\n```\n",
            "[site](https://example.com/missing.md)\n",
            "[top](#anchor)\n",
        ],
    )
    def test_links_that_are_not_files_are_ignored(self, tmp_path: Path, text: str) -> None:
        self.write(tmp_path, {"README.md": text})
        assert RepositoryPaths(tmp_path).problems() == []

    def test_a_copy_from_another_stage_is_ignored(self, tmp_path: Path) -> None:
        self.write(tmp_path, {"Dockerfile": "FROM scratch\nCOPY --from=build /out /app\n"})
        assert RepositoryPaths(tmp_path).problems() == []

    def test_a_dependabot_directory_with_a_wildcard_is_ignored(self, tmp_path: Path) -> None:
        text = 'version: 2\nupdates:\n  - package-ecosystem: pip\n    directories: ["/backend/*"]\n'
        self.write(tmp_path, {".github/dependabot.yml": text})
        assert RepositoryPaths(tmp_path).problems() == []

    def test_a_line_stating_the_move_passes(self, tmp_path: Path) -> None:
        self.write(tmp_path, {"AGENT.md": "backend/services/devops moved to backend/devops.\n"})
        assert RepositoryPaths(tmp_path).problems() == []

    def test_the_decision_page_may_name_the_retired_path(self, tmp_path: Path) -> None:
        self.write(tmp_path, {self.D576: "The folder backend/services is gone.\n"})
        assert RepositoryPaths(tmp_path).problems() == []

    @pytest.mark.parametrize("name", ["node_modules/pkg/README.md", "frontend/node_modules/pkg/README.md"])
    def test_node_modules_are_not_scanned(self, tmp_path: Path, name: str) -> None:
        self.write(tmp_path, {name: "[x](missing.md) and backend/services/x\n"})
        assert RepositoryPaths(tmp_path).problems() == []

    def test_downloaded_terraform_providers_are_not_scanned(self, tmp_path: Path) -> None:
        name = "infra/terraform/aws/.terraform/providers/x/README.md"
        self.write(tmp_path, {name: "[x](missing.md)\n"})
        assert RepositoryPaths(tmp_path).problems() == []

    def test_the_record_of_the_move_in_its_own_ticket_is_not_reported(self, tmp_path: Path) -> None:
        self.write(tmp_path, {"docs/tickets/T1.44/PROGRESS.md": "Work in backend/services/x today.\n"})
        assert RepositoryPaths(tmp_path).problems() == []

    def test_a_retired_path_in_another_ticket_is_still_reported(self, tmp_path: Path) -> None:
        self.write(tmp_path, {"docs/tickets/T1.45/PROGRESS.md": "Work in backend/services/x today.\n"})
        self.only_problem(tmp_path, "docs/tickets/T1.45/PROGRESS.md")

    def test_a_ticket_document_naming_a_retired_path_is_a_problem(self, tmp_path: Path) -> None:
        self.write(tmp_path, {"docs/tickets/T1.1/TICKET.md": "Work in backend/services/x today.\n"})
        self.only_problem(tmp_path, "docs/tickets/T1.1/TICKET.md")

    def test_a_ticket_document_stating_the_move_passes(self, tmp_path: Path) -> None:
        text = "backend/services/devops moved to backend/devops.\n"
        self.write(tmp_path, {"docs/tickets/T1.1/TICKET.md": text})
        assert RepositoryPaths(tmp_path).problems() == []

    def test_a_dead_link_in_a_ticket_document_is_not_reported(self, tmp_path: Path) -> None:
        self.write(tmp_path, {"docs/tickets/T1.1/TICKET.md": "[x](missing.md)\n"})
        assert RepositoryPaths(tmp_path).problems() == []

    def test_the_repository_names_no_dead_path(self) -> None:
        assert RepositoryPaths(self.ROOT).problems() == []
