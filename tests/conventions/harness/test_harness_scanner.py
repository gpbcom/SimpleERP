"""The harness rules pass a clean tree of command files and package files, and catch each violation (TKT-33)."""

from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict, Tuple

import pytest

from tests.conventions.convention_scanner import ConventionScanner
from tests.conventions.exceptions.exception_scanner import ExceptionScanner
from tests.conventions.harness.harness_scanner import HarnessScanner


class TestHarnessScanner:
    PACKAGE: ClassVar[str] = ".claude/scripts/erp_harness/demo"
    COMMAND_MODULE: ClassVar[str] = f"{PACKAGE}/commands/demo_command.py"
    SKILL_COMMAND: ClassVar[str] = ".claude/skills/demo/scripts/demo.py"
    SCRIPT_COMMAND: ClassVar[str] = ".claude/scripts/demo/demo_tool.py"
    HOOK_COMMAND: ClassVar[str] = ".claude/hooks/demo_hook.py"
    CI_COMMAND: ClassVar[str] = ".github/scripts/ci_demo.py"
    CI_MODULE: ClassVar[str] = ".github/scripts/erp_ci/demo/ci_demo_command.py"
    COMMAND_CLASS: ClassVar[str] = (
        "from __future__ import annotations\n\n"
        "# Standard library imports\nfrom typing import List\n\n"
        "# First-party imports\nfrom erp_harness.demo.models.demo_row import DemoRow\n\n\n"
        "class DemoCommand:\n"
        '    """Print one row."""\n\n'
        "    def main(self, argv: List[str]) -> int:\n"
        '        """Print the row and return 0."""\n'
        "        print(DemoRow(name=argv[0]))\n"
        "        return 0\n"
    )
    CI_CLASS: ClassVar[str] = (
        "from __future__ import annotations\n\n"
        "# Standard library imports\nfrom typing import List\n\n\n"
        "class CiDemoCommand:\n"
        '    """Print nothing."""\n\n'
        "    def main(self, argv: List[str]) -> int:\n"
        '        """Return 0."""\n'
        "        return 0\n"
    )
    MODEL: ClassVar[str] = (
        "from __future__ import annotations\n\n"
        "# Standard library imports\nfrom dataclasses import dataclass\n\n\n"
        "@dataclass(frozen=True)\nclass DemoRow:\n"
        '    """One row."""\n\n'
        "    name: str\n"
    )
    WORKER: ClassVar[str] = (
        "from __future__ import annotations\n\n"
        "# Standard library imports\nimport re\nfrom logging import Logger, getLogger\n"
        "from typing import ClassVar, Optional\n\n"
        "# Third-party imports\nimport yaml\n\n\n"
        "class DemoReader:\n"
        '    """Read a row."""\n\n'
        '    WORD: ClassVar[re.Pattern[str]] = re.compile(r"\\w+")\n\n'
        "    def __init__(self, logger: Optional[Logger] = None) -> None:\n"
        '        """Create the reader."""\n'
        "        self.logger = logger if logger else getLogger(__name__)\n\n"
        "    def _load(self, text: str) -> object:\n"
        '        """Load a text."""\n'
        "        return yaml.safe_load(text)\n"
    )

    def command_file(self, insert: str, module: str = "erp_harness.demo.commands.demo_command") -> str:
        name = "CiDemoCommand" if module.startswith("erp_ci") else "DemoCommand"
        return (
            '"""Run the demo.\n\nUsage: ``python3 demo.py <name>``.\n"""\n\n'
            "from __future__ import annotations\n\n"
            "# Standard library imports\nimport sys\nfrom pathlib import Path\n\n"
            'if __name__ == "__main__":\n'
            f"    sys.path.insert(0, str({insert}))\n"
            f"    from {module} import {name}\n\n"
            f"    sys.exit({name}().main(sys.argv[1:]))\n"
        )

    def clean_tree(self) -> Dict[str, str]:
        return {
            ".claude/scripts/erp_harness/__init__.py": "",
            f"{self.PACKAGE}/__init__.py": "",
            f"{self.PACKAGE}/demo_reader.py": self.WORKER,
            self.COMMAND_MODULE: self.COMMAND_CLASS,
            f"{self.PACKAGE}/models/demo_row.py": self.MODEL,
            self.SKILL_COMMAND: self.command_file('Path(__file__).resolve().parents[3] / "scripts"'),
            self.SCRIPT_COMMAND: self.command_file("Path(__file__).resolve().parents[1]"),
            self.HOOK_COMMAND: self.command_file('Path(__file__).resolve().parent.parent / "scripts"'),
            self.CI_COMMAND: self.command_file("Path(__file__).resolve().parent", "erp_ci.demo.ci_demo_command"),
            self.CI_MODULE: self.CI_CLASS,
        }

    def write(self, root: Path, files: Dict[str, str]) -> Path:
        for name, text in {**self.clean_tree(), **files}.items():
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text(text, encoding="utf-8")
        return root

    RULES: ClassVar[Tuple[str, ...]] = (
        "module_level_code",
        "command_file_shapes",
        "nested_imports",
        "foreign_imports",
        "entry_points_in_packages",
        "prints_outside_commands",
        "missing_docstrings",
        "data_holders_outside_models",
        "ungrouped_imports",
    )
    COMMAND_TAIL: ClassVar[str] = "    sys.exit(DemoCommand().main(sys.argv[1:]))\n"
    BROKEN: ClassVar[Dict[str, Tuple[str, str, str]]] = {
        "module-function": ("module_level_code", f"{PACKAGE}/demo_reader.py", "def helper() -> None:\n    pass\n"),
        "module-constant": ("module_level_code", f"{PACKAGE}/demo_reader.py", "LIMIT = 5\n"),
        "module-logger": (
            "module_level_code",
            f"{PACKAGE}/demo_reader.py",
            "import logging\nLOG = logging.getLogger()\n",
        ),
        "module-path-insert": ("module_level_code", SKILL_COMMAND, "import sys\nsys.path.insert(0, 'x')\n"),
        "guard-in-a-package": (
            "module_level_code",
            f"{PACKAGE}/demo_reader.py",
            'if __name__ == "__main__":\n    pass\n',
        ),
        "command-without-docstring": ("command_file_shapes", SKILL_COMMAND, "from __future__ import annotations\n"),
        "command-with-a-function": ("command_file_shapes", SKILL_COMMAND, "def main() -> int:\n    return 0\n"),
        "command-with-a-class": ("command_file_shapes", SKILL_COMMAND, "class Demo:\n    pass\n"),
        "command-wrong-folder": ("command_file_shapes", SKILL_COMMAND, "parents[2]"),
        "command-not-a-command-class": ("command_file_shapes", SKILL_COMMAND, "import DemoReader"),
        "command-missing-class": ("command_file_shapes", SKILL_COMMAND, "demo_command import MissingCommand"),
        "command-other-package": ("command_file_shapes", SKILL_COMMAND, "from erp_ci.demo.ci_demo_command"),
        "command-extra-import": ("command_file_shapes", SKILL_COMMAND, "import sys\nimport os\n"),
        "command-extra-statement": ("command_file_shapes", SKILL_COMMAND, "    print('x')\n" + COMMAND_TAIL),
        "command-other-exit": ("command_file_shapes", SKILL_COMMAND, "    DemoCommand().main(sys.argv)\n"),
        "nested-import": ("nested_imports", f"{PACKAGE}/demo_reader.py", "        import json\n"),
        "late-import": ("nested_imports", f"{PACKAGE}/demo_reader.py", "\nimport json\n"),
        "third-party": ("foreign_imports", f"{PACKAGE}/demo_reader.py", "import requests\n"),
        "pydantic": ("foreign_imports", f"{PACKAGE}/demo_reader.py", "from pydantic import BaseModel\n"),
        "other-harness-package": (
            "foreign_imports",
            CI_MODULE,
            "from erp_harness.demo.demo_reader import DemoReader\n",
        ),
        "relative": ("foreign_imports", f"{PACKAGE}/demo_reader.py", "from . import demo_command\n"),
        "argv-in-a-package": ("entry_points_in_packages", f"{PACKAGE}/demo_reader.py", "sys.argv[1:]"),
        "path-in-a-package": ("entry_points_in_packages", f"{PACKAGE}/demo_reader.py", "sys.path.insert(0, text)"),
        "print-outside-a-command": ("prints_outside_commands", f"{PACKAGE}/demo_reader.py", "print(text)"),
        "private-without-docstring": (
            "missing_docstrings",
            f"{PACKAGE}/demo_reader.py",
            '        """Load a text."""\n',
        ),
        "dataclass-outside-models": ("data_holders_outside_models", f"{PACKAGE}/demo_row.py", ""),
        "enum-outside-models": (
            "data_holders_outside_models",
            f"{PACKAGE}/demo_kind.py",
            'from enum import StrEnum\n\n\nclass DemoKind(StrEnum):\n    """A kind."""\n',
        ),
        "no-group-comment": ("ungrouped_imports", f"{PACKAGE}/demo_reader.py", "# Third-party imports\n"),
    }

    def broken(self, root: Path, case: str) -> Path:
        """Write the clean tree with one file broken the way ``case`` names."""
        tree = self.clean_tree()
        _, name, change = self.BROKEN[case]
        original = tree.get(name, "")
        match case:
            case "module-function" | "module-constant" | "module-logger" | "guard-in-a-package" | "late-import":
                text = original + change
            case "module-path-insert" | "command-with-a-function" | "command-with-a-class":
                text = original + change
            case "command-without-docstring":
                text = original.split('"""\n\n', 1)[1]
            case "command-wrong-folder":
                text = original.replace("parents[3]", change)
            case "command-not-a-command-class":
                text = original.replace("demo_command import DemoCommand", "demo_reader import DemoReader")
            case "command-missing-class":
                text = original.replace("demo_command import DemoCommand", change)
            case "command-other-package":
                text = original.replace("from erp_harness.demo.commands.demo_command", change)
            case "command-extra-import":
                text = original.replace("import sys\n", change)
            case "command-extra-statement" | "command-other-exit":
                text = original.replace(self.COMMAND_TAIL, change)
            case "nested-import":
                text = original.replace('        """Load a text."""\n', '        """Load a text."""\n' + change)
            case "third-party" | "pydantic" | "relative" | "other-harness-package":
                text = original.replace("\n\n\nclass", f"\n{change}\n\nclass")
            case "argv-in-a-package" | "path-in-a-package" | "print-outside-a-command":
                text = original.replace("import re\n", "import re\nimport sys\n").replace(
                    "return yaml.safe_load(text)", f"{change}\n        return yaml.safe_load(text)"
                )
            case "private-without-docstring":
                text = original.replace(change, "")
            case "dataclass-outside-models":
                text = self.MODEL
            case "no-group-comment":
                text = original.replace("# Standard library imports\n", "").replace(change, "")
            case "enum-outside-models":
                text = f"from __future__ import annotations\n\n# Standard library imports\n{change}"
            case _:
                raise ValueError(case)
        assert text != original, case
        tree[name] = text
        return self.write(root, tree)

    @pytest.mark.parametrize("rule", RULES)
    def test_an_empty_tree_passes(self, tmp_path: Path, rule: str) -> None:
        assert getattr(HarnessScanner(tmp_path), rule)() == []

    @pytest.mark.parametrize("rule", RULES)
    def test_a_clean_harness_passes(self, tmp_path: Path, rule: str) -> None:
        assert getattr(HarnessScanner(self.write(tmp_path, {})), rule)() == []

    @pytest.mark.parametrize("case", sorted(BROKEN))
    def test_each_violation_is_caught_by_its_rule(self, tmp_path: Path, case: str) -> None:
        rule = self.BROKEN[case][0]
        assert getattr(HarnessScanner(self.broken(tmp_path, case)), rule)(), case

    @pytest.mark.parametrize("case", sorted(BROKEN))
    def test_a_broken_file_in_the_backlog_is_not_judged(self, tmp_path: Path, case: str) -> None:
        root = self.broken(tmp_path, case)
        name = self.BROKEN[case][1]
        table = "[tool.ruff.lint.per-file-ignores]\n"
        (root / "pyproject.toml").write_text(f'{table}"{name}" = []\n', encoding="utf-8")
        scanner = HarnessScanner(root)
        assert not [o for rule in self.RULES for o in getattr(scanner, rule)() if o.startswith(f"{name}:")], case

    def test_the_offender_names_the_file_and_line(self, tmp_path: Path) -> None:
        root = self.broken(tmp_path, "module-constant")
        assert HarnessScanner(root).module_level_code() == [f"{self.PACKAGE}/demo_reader.py:24 assignment"]

    def test_the_rules_of_the_packages_apply_to_the_converted_harness(self, tmp_path: Path) -> None:
        nested = "class DemoTool:\n    def a(self) -> None:\n        def b() -> None: ...\n"
        root = self.write(tmp_path, {f"{self.PACKAGE}/demo_tool.py": nested})
        assert ConventionScanner(root).nested_functions() == [f"{self.PACKAGE}/demo_tool.py:3"]
        (root / "pyproject.toml").write_text(
            f'[tool.ruff.lint.per-file-ignores]\n"{self.PACKAGE}/demo_tool.py" = []\n', encoding="utf-8"
        )
        assert ConventionScanner(root).nested_functions() == []

    def test_the_exception_rules_apply_to_the_harness_packages(self, tmp_path: Path) -> None:
        exception = "class DemoError(Exception):\n    pass\n"
        root = self.write(tmp_path, {f"{self.PACKAGE}/models/exceptions/demo_error.py": exception})
        assert ExceptionScanner(root).misnamed_exceptions() == [f"{self.PACKAGE}/models/exceptions/demo_error.py:1"]
