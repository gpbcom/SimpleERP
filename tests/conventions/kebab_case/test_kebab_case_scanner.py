"""The kebab case rules pass a clean tree and catch each breach (D583)."""

from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict

from tests.conventions.kebab_case.kebab_case_scanner import KebabCaseScanner


class TestKebabCaseScanner:
    ENUM_FILE: ClassVar[str] = "backend/demo/src/erp_demo/rights.py"
    CATALOG: ClassVar[str] = "backend/x/conf/catalogs/error-codes.yaml"
    MODEL_FILE: ClassVar[str] = "backend/models/src/erp_models/errors/error.py"
    LOCALE: ClassVar[str] = "frontend/devops/src/locales/intake/intake.en.json"
    PACKAGE_LOCALE: ClassVar[str] = "frontend/packages/i18n/src/catalogues/en/errors.json"
    ENUM_TEXT: ClassVar[str] = "from enum import StrEnum\n\n\nclass Right(StrEnum):\n    CHANGED = '{value}'\n"

    def write(self, root: Path, files: Dict[str, str]) -> Path:
        for name, text in files.items():
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text(text, encoding="utf-8")
        return root

    def enum_tree(self, root: Path, value: str) -> Path:
        return self.write(root, {self.ENUM_FILE: self.ENUM_TEXT.format(value=value)})

    def test_a_snake_case_enum_value_is_reported(self, tmp_path: Path) -> None:
        root = self.enum_tree(tmp_path, "right_changed")
        assert KebabCaseScanner(root).snake_enum_values() == [f"{self.ENUM_FILE}:5 Right.CHANGED = 'right_changed'"]

    def test_a_kebab_case_enum_value_passes(self, tmp_path: Path) -> None:
        root = self.enum_tree(tmp_path, "right-changed")
        assert KebabCaseScanner(root).snake_enum_values() == []

    def test_an_enum_value_in_the_exceptions_passes(self, tmp_path: Path) -> None:
        root = self.enum_tree(tmp_path, "pull_requests")
        assert KebabCaseScanner(root).snake_enum_values() == []

    def test_every_copy_tool_name_is_an_exception(self, tmp_path: Path) -> None:
        names = ["copy_status", "copy_logs", "copy_events", "copy_metrics", "copy_browse"]
        assert set(names) <= set(KebabCaseScanner(tmp_path).value_exceptions)

    def test_the_value_exceptions_can_be_overridden(self, tmp_path: Path) -> None:
        root = self.enum_tree(tmp_path, "right_changed")
        scanner = KebabCaseScanner(root, value_exceptions={"right_changed": "a system spells it so"})
        assert scanner.snake_enum_values() == []

    def test_an_override_replaces_the_default_value_exceptions(self, tmp_path: Path) -> None:
        root = self.enum_tree(tmp_path, "pull_requests")
        scanner = KebabCaseScanner(root, value_exceptions={})
        assert scanner.snake_enum_values() == [f"{self.ENUM_FILE}:5 Right.CHANGED = 'pull_requests'"]

    def test_an_enum_outside_the_areas_is_left_out(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {"plugins/x/src/rights.py": self.ENUM_TEXT.format(value="right_changed")})
        assert KebabCaseScanner(root).snake_enum_values() == []

    def test_a_class_that_is_no_str_enum_is_left_out(self, tmp_path: Path) -> None:
        text = "class Right:\n    CHANGED = 'right_changed'\n"
        root = self.write(tmp_path, {self.ENUM_FILE: text})
        assert KebabCaseScanner(root).snake_enum_values() == []

    def test_a_snake_case_catalog_value_is_reported(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {self.CATALOG: "- message: errors.devops_intake_01.title\n"})
        assert KebabCaseScanner(root).snake_catalog_entries() == [
            f"{self.CATALOG}: value 'errors.devops_intake_01.title'"
        ]

    def test_a_snake_case_catalog_data_key_is_reported(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {self.CATALOG: "methods:\n  credit_card: on\n"})
        assert KebabCaseScanner(root).snake_catalog_entries() == [f"{self.CATALOG}: key 'credit_card'"]

    def test_a_catalog_value_in_the_exceptions_passes(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {self.CATALOG: "message: a.b_c\n"})
        scanner = KebabCaseScanner(root, value_exceptions={"a.b_c": "a system spells it so"})
        assert scanner.snake_catalog_entries() == []

    def test_a_catalog_key_that_a_model_field_names_passes(self, tmp_path: Path) -> None:
        model = "class Error:\n    title_key: str\n"
        root = self.write(tmp_path, {self.CATALOG: "title_key: errors.title\n", self.MODEL_FILE: model})
        assert KebabCaseScanner(root).snake_catalog_entries() == []

    def test_the_same_key_is_reported_when_no_model_names_it(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {self.CATALOG: "title_key: errors.title\n"})
        assert KebabCaseScanner(root).snake_catalog_entries() == [f"{self.CATALOG}: key 'title_key'"]

    def test_a_free_text_value_with_spaces_passes(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {self.CATALOG: "text: see errors.credit_card now\npattern: ^a_b c$\n"})
        assert KebabCaseScanner(root).snake_catalog_entries() == []

    def test_a_kebab_case_catalog_passes(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {self.CATALOG: "credit-card:\n  title: errors.intake-01.title\n"})
        assert KebabCaseScanner(root).snake_catalog_entries() == []

    def test_a_yaml_file_outside_a_catalog_folder_is_left_out(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {"backend/x/conf/app-config.yaml": "credit_card: on\n"})
        assert KebabCaseScanner(root).snake_catalog_entries() == []

    def test_a_snake_case_key_of_the_devops_locales_is_reported(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {self.LOCALE: '{"intake": {"devops_intake_01": "Intake"}}'})
        assert KebabCaseScanner(root).snake_message_keys() == [f"{self.LOCALE}: key 'intake.devops_intake_01'"]

    def test_a_snake_case_key_of_the_i18n_package_is_reported(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {self.PACKAGE_LOCALE: '{"devops_intake_01": "Intake"}'})
        assert KebabCaseScanner(root).snake_message_keys() == [f"{self.PACKAGE_LOCALE}: key 'devops_intake_01'"]

    def test_a_kebab_case_message_catalog_passes(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {self.LOCALE: '{"intake": {"devops-intake-01": "Intake_x"}}'})
        assert KebabCaseScanner(root).snake_message_keys() == []

    def test_a_json_file_outside_the_message_catalogs_is_left_out(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {"frontend/devops/src/data/data.json": '{"a_b": 1}'})
        assert KebabCaseScanner(root).snake_message_keys() == []

    def test_a_json_file_that_cannot_be_parsed_is_left_out(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {self.LOCALE: "{not json"})
        assert KebabCaseScanner(root).snake_message_keys() == []

    def test_a_yaml_file_that_cannot_be_parsed_is_left_out(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {self.CATALOG: "a: [unclosed\n"})
        assert KebabCaseScanner(root).snake_catalog_entries() == []

    def test_file_names_with_an_underscore_are_reported_sorted(self, tmp_path: Path) -> None:
        names = [
            "backend/x/conf/catalogs/error_codes.yaml",
            "backend/x/openapi_before.json",
            "frontend/devops/src/health_practice.json",
        ]
        root = self.write(tmp_path, {name: "{}" for name in names})
        assert KebabCaseScanner(root).snake_file_names() == [
            f"{name}: file name holds an underscore" for name in sorted(names)
        ]

    def test_a_file_name_in_the_exceptions_passes(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {"backend/x/GRAPH_REPORT.md": "x", "backend/x/templates/_helpers.tpl": "x"})
        assert KebabCaseScanner(root).snake_file_names() == []

    def test_the_file_exceptions_can_be_overridden(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {"backend/x/a_b.json": "{}"})
        scanner = KebabCaseScanner(root, file_exceptions={"a_b.json": "a tool spells it so"})
        assert scanner.snake_file_names() == []

    def test_a_python_file_name_passes(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {"backend/x/src/erp_x/my_module.py": "x = 1\n"})
        assert KebabCaseScanner(root).snake_file_names() == []

    def test_a_file_below_node_modules_is_left_out(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {"frontend/devops/node_modules/pkg/some_file.json": "{}"})
        assert KebabCaseScanner(root).snake_file_names() == []

    def test_a_file_outside_the_areas_is_left_out(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {"docs/some_file.json": "{}"})
        assert KebabCaseScanner(root).snake_file_names() == []
