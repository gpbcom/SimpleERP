"""The data model rules pass a sound model and catch each breach (D596)."""

from __future__ import annotations

from pathlib import Path
from typing import ClassVar, List

import pytest

from tests.conventions.data_model.data_model_scanner import DataModelScanner


class TestDataModelScanner:
    RULES: ClassVar[List[str]] = [
        "entities_not_placed_once",
        "rows_against_their_kind",
        "fixed_rows_that_change",
        "rows_without_their_company",
        "tables_described_twice",
        "links_to_nowhere",
        "links_across_companies",
        "databases_against_the_catalog",
        "tables_without_sound_keys",
    ]
    SALES: ClassVar[str] = "services/sales.md"
    DEVOPS: ClassVar[str] = "services/devops.md"
    DATABASE: ClassVar[str] = "devops-database.md"
    HEADER: ClassVar[str] = (
        "| Entity | Table | Kind | Database | Part of | Refers to | Note |\n|---|---|---|---|---|---|---|\n"
    )
    CUSTOMER: ClassVar[str] = "| `customer` | record | company | - | - | - |"
    LINE: ClassVar[str] = "| `invoice_line` | line | company | `invoice` | `devops.run` | - |"
    RUN: ClassVar[str] = "| `run` | entry | devops | - | - | - |"
    READ_INDEX: ClassVar[str] = "| index | `run_id`, `at` | The reads of a run |"
    LIFECYCLE: ClassVar[str] = "stateDiagram-v2\n  [*] --> Running : UC-F1-01\n  Running --> {state} : UC-F1-01\n"

    def row(self, entity: str, rest: str) -> str:
        return f"| [{entity}](../../../02-functional/f01-demo/data/{entity}.md) {rest}\n"

    def write(self, root: Path) -> Path:
        model = root / DataModelScanner.MODEL
        (model / "services").mkdir(parents=True)
        (model / "sectors").mkdir()
        entities = root / "docs/specs/02-functional/f01-demo/data"
        entities.mkdir(parents=True)
        for name in ("customer", "invoice", "line", "buyer", "label", "run"):
            (entities / f"e-{name}.md").write_text(f"# {name}\n", encoding="utf-8")
        (model / self.SALES).write_text(
            "# Sales\n\nSchema `sales`.\n\n"
            + self.HEADER
            + self.row("e-customer", self.CUSTOMER)
            + self.row("e-invoice", "| `invoice` | document | company | - | `customer` | - |")
            + self.row("e-line", self.LINE)
            + self.row("e-buyer", "| `sales.customer` | same | company | - | - | - |")
            + self.row("e-label", "| - | external | - | - | - | - |")
            + "\n## Without a page\n\n| Table | Kind | Holds | Why |\n|---|---|---|---|\n"
            + "| `balance` | computed | What is owed | - |\n",
            encoding="utf-8",
        )
        (model / self.DEVOPS).write_text(
            "# DevOps\n\nSchema `devops`.\n\n" + self.HEADER + self.row("e-run", self.RUN), encoding="utf-8"
        )
        columns = "| Column | Type | Empty | Rule |\n|---|---|---|---|\n"
        keys = "\n| Key or index | Columns | Serves |\n|---|---|---|\n"
        (model / self.DATABASE).write_text(
            "# The DevOps database\n\n## Tables\n\n### `devops.run`\n\n- **Service user may:** read, add\n\n"
            f"{columns}| `id` | `uuid` | no | - |\n{keys}| primary key | `id` | - |\n\n"
            "### `devops.run_read`\n\n- **Service user may:** read, add\n\n"
            f"{columns}| `id` | `uuid` | no | - |\n| `run_id` | `uuid` | no | - |\n| `at` | `timestamptz` | no | - |\n"
            f"{keys}| primary key | `id` | - |\n| foreign key to `devops.run` | `run_id` | - |\n{self.READ_INDEX}\n"
            "\n## Later\n\n| Table | Ticket |\n|---|---|\n",
            encoding="utf-8",
        )
        return root

    def change(self, root: Path, page: str, old: str, new: str) -> None:
        path = root / DataModelScanner.MODEL / page
        text = path.read_text(encoding="utf-8")
        assert old in text
        path.write_text(text.replace(old, new, 1), encoding="utf-8")

    def broken(self, root: Path) -> List[str]:
        return [rule for rule in self.RULES if getattr(DataModelScanner(root), rule)()]

    def test_a_sound_model_passes_every_rule(self, tmp_path: Path) -> None:
        assert self.broken(self.write(tmp_path)) == []

    def test_an_entity_page_without_a_row_is_found(self, tmp_path: Path) -> None:
        root = self.write(tmp_path)
        (root / "docs/specs/02-functional/f01-demo/data/e-new.md").write_text("# new\n", encoding="utf-8")
        assert DataModelScanner(root).entities_not_placed_once() == [
            "docs/specs/02-functional/f01-demo/data/e-new.md: placed 0 times"
        ]

    @pytest.mark.parametrize(
        ("rule", "page", "old", "new"),
        [
            ("entities_not_placed_once", SALES, "data/e-buyer.md", "data/e-customer.md"),
            ("entities_not_placed_once", SALES, "data/e-buyer.md", "data/e-gone.md"),
            ("rows_against_their_kind", SALES, "Schema `sales`", "No schema"),
            ("rows_against_their_kind", SALES, "| record | company |", "| thing | company |"),
            ("rows_against_their_kind", SALES, "| record | company |", "| record | elsewhere |"),
            ("rows_against_their_kind", SALES, "| record | company |", "| reference | company |"),
            ("rows_against_their_kind", SALES, "| - | external |", "| `label` | external |"),
            ("rows_against_their_kind", SALES, "| `customer` | record |", "| - | record |"),
            ("rows_against_their_kind", SALES, "| line | company | `invoice` |", "| line | company | - |"),
            ("rows_against_their_kind", SALES, "| document | company | - |", "| document | company | `customer` |"),
            ("tables_described_twice", SALES, "| `balance` |", "| `invoice` |"),
            ("tables_described_twice", DATABASE, "### `devops.run_read`", "### `devops.run`"),
            ("links_to_nowhere", SALES, "| `sales.customer` | same |", "| `sales.buyer` | same |"),
            ("links_to_nowhere", SALES, "| - | `customer` | - |", "| - | `client` | - |"),
            ("links_to_nowhere", SALES, "| - | `customer` | - |", "| - | `balance` | - |"),
            ("links_to_nowhere", SALES, "| record | company |", "| record | installation |"),
            ("links_to_nowhere", SALES, "| line | company | `invoice` |", "| line | company | `devops.run` |"),
            ("databases_against_the_catalog", DATABASE, "### `devops.run`\n", "### `devops.walk`\n"),
            ("links_across_companies", SALES, "| `sales.customer` | same |", "| `sc01.customer` | same |"),
            ("links_across_companies", SALES, "| - | `customer` | - |", "| - | `sc01.customer` | - |"),
            (
                "links_across_companies",
                DEVOPS,
                "| entry | devops | - | - |",
                "| entry | installation | - | `sales.invoice` |",
            ),
            ("databases_against_the_catalog", DATABASE, "read, add\n", "read, add, change\n"),
            ("databases_against_the_catalog", DATABASE, "read, add\n", "read, add, delete\n"),
            ("tables_without_sound_keys", DATABASE, "| primary key | `id` |", "| unique | `id` |"),
            ("tables_without_sound_keys", DATABASE, "- **Service user may:** read, add\n", "\n"),
            ("tables_without_sound_keys", DATABASE, "| index | `run_id`, `at` |", "| index | `run_id`, `when` |"),
            ("tables_without_sound_keys", DATABASE, "| `run_id` | `uuid` |", "| `run_id` | `text` |"),
            ("tables_without_sound_keys", DATABASE, "| index | `run_id`, `at` |", "| index | `at`, `run_id` |"),
            (
                "tables_without_sound_keys",
                DATABASE,
                "| index | `run_id`, `at` |",
                "| index, where `at is null` | `run_id` |",
            ),
            ("tables_without_sound_keys", DATABASE, "| index | `run_id`", "| index, where `when = 'at'` | `run_id`"),
            ("tables_without_sound_keys", DATABASE, "| The reads of a run |", "| - |"),
        ],
    )
    def test_a_breach_is_found_by_its_rule(self, tmp_path: Path, rule: str, page: str, old: str, new: str) -> None:
        root = self.write(tmp_path)
        self.change(root, page, old, new)
        assert rule in self.broken(root)

    @pytest.mark.parametrize(("state", "broken"), [("Done", ["fixed_rows_that_change"]), ("Expired", [])])
    def test_an_entry_that_changes_state_is_found_unless_the_date_gives_it(
        self, tmp_path: Path, state: str, broken: List[str]
    ) -> None:
        root = self.write(tmp_path)
        page = root / "docs/specs/02-functional/f01-demo/data/e-run.md"
        page.write_text(self.LIFECYCLE.format(state=state), encoding="utf-8")
        assert self.broken(root) == broken

    def test_a_table_shared_by_companies_names_the_company_of_its_rows(self, tmp_path: Path) -> None:
        root = self.write(tmp_path)
        fields = "| Name | Type | Validation |\n|---|---|---|\n| company, plan | records | - |\n"
        page = root / "docs/specs/02-functional/f01-demo/data/e-label.md"
        page.write_text(fields, encoding="utf-8")
        self.change(root, self.SALES, "| - | external | - |", "| `label` | record | installation |")
        assert self.broken(root) == ["rows_without_their_company"]

    @pytest.mark.parametrize("name", ["devops.run_history", "devops.audit_entry"])
    def test_the_past_is_never_changed_nor_deleted(self, tmp_path: Path, name: str) -> None:
        root = self.write(tmp_path)
        self.change(
            root,
            self.DATABASE,
            "### `devops.run_read`\n\n- **Service user may:** read, add",
            f"### `{name}`\n\n- **Service user may:** read, add, delete",
        )
        assert self.broken(root) == ["databases_against_the_catalog"]

    def test_an_index_on_the_filled_rows_serves_a_foreign_key(self, tmp_path: Path) -> None:
        root = self.write(tmp_path)
        self.change(root, self.DATABASE, "| index | `run_id`", "| index, where `run_id is not null` | `run_id`")
        assert self.broken(root) == []

    def test_a_table_left_to_a_later_ticket_may_miss_its_columns(self, tmp_path: Path) -> None:
        root = self.write(tmp_path)
        self.change(root, self.DEVOPS, "| `run` | entry |", "| `walk` | entry |")
        self.change(root, self.SALES, "`devops.run`", "`devops.walk`")
        assert self.broken(root) == ["databases_against_the_catalog"]
        later = "| Table | Ticket |\n|---|---|\n"
        self.change(root, self.DATABASE, later, f"{later}| `devops.walk` | - |\n")
        assert self.broken(root) == []

    def test_a_line_kept_in_another_schema_finds_its_parent_there(self, tmp_path: Path) -> None:
        root = self.write(tmp_path)
        line, run = self.row("e-line", self.LINE), self.row("e-run", self.RUN)
        self.change(root, self.SALES, line, "")
        self.change(root, self.DEVOPS, run, run + line.replace("`invoice_line`", "`sales.invoice_line`"))
        assert self.broken(root) == []
