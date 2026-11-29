from __future__ import annotations

# Standard library imports
import importlib
import sys
from pathlib import Path
from typing import Dict, List

# Third-party imports
import pytest

# First-party imports
from erp_harness.layout.shapes.enum_grouper import EnumGrouper
from erp_harness.layout.shapes.models.exceptions import SEShapeCodemodError
from erp_harness.layout.shapes.models.module_move import ModuleMove

FEATURE_STATE = '''from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class FeatureState(StrEnum):
    """The state of a feature.

    Attributes:
        ON (str): The feature is on.
        OFF (str): The feature is off.
    """

    ON = "on"
    OFF = "off"
'''

ITEM_KIND = '''from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique
from typing import ClassVar

# First-party imports
from erp_sales.models.reads.enums.feature_state import FeatureState


@unique
class ItemKind(StrEnum):
    """The kind of an item."""

    GOOD = "good"
    SERVICE = "service"


@unique
class AaaFirst(StrEnum):
    """Sorts before the other classes of the folder."""

    ONE = "one"
'''

THIRD_PARTY = """from __future__ import annotations

# Third-party imports
import yaml

# First-party imports
from . import sibling
from erp_models.base import Base
from erp_sales.models.reads.enums.feature_state import FeatureState


class Zulu(Base):
    value = yaml
"""


class TestEnumGrouper:
    def write(self, root: Path, files: Dict[str, str]) -> Path:
        for relative, text in files.items():
            path = root / "src" / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        return root / "src"

    def basic(self, root: Path) -> Path:
        return self.write(
            root,
            {
                "erp_sales/models/reads/enums/__init__.py": "",
                "erp_sales/models/reads/enums/feature_state.py": FEATURE_STATE,
                "erp_sales/models/reads/enums/item_kind.py": ITEM_KIND,
                "erp_sales/models/reads/read_model.py": "from __future__ import annotations\n",
            },
        )

    def snapshot(self, source: Path) -> Dict[str, bytes]:
        return {
            str(path.relative_to(source)): path.read_bytes() for path in sorted(source.rglob("*")) if path.is_file()
        }

    def names(self, moves: List[ModuleMove]) -> List[str]:
        return [move.name for move in moves]

    def test_plan_gives_one_move_per_enum_class_sorted_by_module_then_name(self, tmp_path: Path) -> None:
        source = self.basic(tmp_path)

        moves = EnumGrouper(source).plan()

        new_module = "erp_sales.models.reads.enums"
        assert moves == [
            ModuleMove("FeatureState", "erp_sales.models.reads.enums.feature_state", new_module),
            ModuleMove("AaaFirst", "erp_sales.models.reads.enums.item_kind", new_module),
            ModuleMove("ItemKind", "erp_sales.models.reads.enums.item_kind", new_module),
        ]

    def test_plan_writes_nothing(self, tmp_path: Path) -> None:
        source = self.basic(tmp_path)
        before = self.snapshot(source)

        EnumGrouper(source).plan()

        assert self.snapshot(source) == before

    def test_plan_of_a_source_without_an_enums_folder_is_empty(self, tmp_path: Path) -> None:
        source = self.write(tmp_path, {"erp_sales/models/reads/read_model.py": "from __future__ import annotations\n"})

        assert EnumGrouper(source).plan() == []
        assert EnumGrouper(source).apply() == []

    def test_apply_writes_enums_py_and_removes_the_enums_folder_whole(self, tmp_path: Path) -> None:
        source = self.basic(tmp_path)

        EnumGrouper(source).apply()

        reads = source / "erp_sales" / "models" / "reads"
        assert (reads / "enums.py").is_file()
        assert not (reads / "enums").exists()
        assert (reads / "read_model.py").is_file()

    def test_apply_returns_the_moves_that_plan_gave(self, tmp_path: Path) -> None:
        source = self.basic(tmp_path)
        planned = EnumGrouper(source).plan()

        assert EnumGrouper(source).apply() == planned

    def test_the_new_module_imports_with_the_same_members(self, tmp_path: Path) -> None:
        source = self.basic(tmp_path)
        EnumGrouper(source).apply()
        saved = {name: module for name, module in sys.modules.items() if name.split(".")[0] == "erp_sales"}
        for name in saved:
            del sys.modules[name]
        sys.path.insert(0, str(source))
        try:
            module = importlib.import_module("erp_sales.models.reads.enums")
            members = {name: [item.value for item in getattr(module, name)] for name in ("FeatureState", "ItemKind")}
            first = [item.value for item in module.AaaFirst]
        finally:
            sys.path.remove(str(source))
            for name in [name for name in sys.modules if name.split(".")[0] == "erp_sales"]:
                del sys.modules[name]
            sys.modules.update(saved)
        assert members == {"FeatureState": ["on", "off"], "ItemKind": ["good", "service"]}
        assert first == ["one"]

    def test_classes_are_sorted_by_name_with_decorators_and_docstrings_verbatim(self, tmp_path: Path) -> None:
        source = self.basic(tmp_path)

        EnumGrouper(source).apply()

        text = (source / "erp_sales/models/reads/enums.py").read_text(encoding="utf-8")
        positions = [text.index(f"class {name}(") for name in ("AaaFirst", "FeatureState", "ItemKind")]
        assert positions == sorted(positions)
        assert text.count("@unique\nclass ") == 3
        assert '    """The state of a feature.\n\n    Attributes:\n        ON (str): The feature is on.' in text
        assert '    ON = "on"\n    OFF = "off"\n' in text
        assert '"""Sorts before the other classes of the folder."""' in text
        assert "\n\n\n@unique\nclass FeatureState" in text

    def test_future_import_comes_first_and_there_is_no_all(self, tmp_path: Path) -> None:
        source = self.basic(tmp_path)

        EnumGrouper(source).apply()

        text = (source / "erp_sales/models/reads/enums.py").read_text(encoding="utf-8")
        assert text.startswith("from __future__ import annotations\n")
        assert text.count("from __future__ import annotations") == 1
        assert "__all__" not in text

    def test_imports_are_deduplicated_under_their_group_comments(self, tmp_path: Path) -> None:
        source = self.basic(tmp_path)

        EnumGrouper(source).apply()

        text = (source / "erp_sales/models/reads/enums.py").read_text(encoding="utf-8")
        assert text.count("from enum import StrEnum, unique") == 1
        assert text.count("# Standard library imports") == 1
        assert "# Third-party imports" not in text
        assert "# First-party imports" not in text
        assert text.index("# Standard library imports") < text.index("from enum import StrEnum, unique")
        assert "from typing import ClassVar" in text

    def test_an_import_of_a_sibling_module_of_the_enums_package_is_dropped(self, tmp_path: Path) -> None:
        source = self.basic(tmp_path)

        EnumGrouper(source).apply()

        text = (source / "erp_sales/models/reads/enums.py").read_text(encoding="utf-8")
        assert "erp_sales.models.reads.enums.feature_state" not in text
        assert "# First-party imports" not in text

    def test_third_party_and_first_party_groups_are_written_in_order(self, tmp_path: Path) -> None:
        source = self.write(
            tmp_path,
            {
                "erp_sales/models/reads/enums/__init__.py": "",
                "erp_sales/models/reads/enums/feature_state.py": FEATURE_STATE,
                "erp_sales/models/reads/enums/zulu.py": THIRD_PARTY,
            },
        )

        EnumGrouper(source).apply()

        text = (source / "erp_sales/models/reads/enums.py").read_text(encoding="utf-8")
        comments = ["# Standard library imports", "# Third-party imports", "# First-party imports"]
        positions = [text.index(comment) for comment in comments]
        assert positions == sorted(positions)
        assert text.index("import yaml") > positions[1]
        assert text.index("from erp_models.base import Base") > positions[2]
        assert text.index("from . import sibling") > positions[2]
        assert text.index("class FeatureState") > text.index("from erp_models.base import Base")
        assert "erp_sales.models.reads.enums.feature_state" not in text

    def test_a_second_apply_returns_nothing_and_changes_no_byte(self, tmp_path: Path) -> None:
        source = self.basic(tmp_path)
        EnumGrouper(source).apply()
        before = self.snapshot(source)

        assert EnumGrouper(source).apply() == []
        assert self.snapshot(source) == before

    def test_every_enums_folder_of_the_source_is_grouped(self, tmp_path: Path) -> None:
        source = self.write(
            tmp_path,
            {
                "erp_sales/models/reads/enums/feature_state.py": FEATURE_STATE,
                "erp_sales/models/writes/enums/feature_state.py": FEATURE_STATE,
            },
        )

        moves = EnumGrouper(source).apply()

        assert [move.new_module for move in moves] == ["erp_sales.models.reads.enums", "erp_sales.models.writes.enums"]
        assert (source / "erp_sales/models/reads/enums.py").is_file()
        assert (source / "erp_sales/models/writes/enums.py").is_file()

    def test_an_existing_enums_py_is_refused_and_nothing_is_written(self, tmp_path: Path) -> None:
        source = self.basic(tmp_path)
        (source / "erp_sales/models/reads/enums.py").write_text(
            "from __future__ import annotations\n", encoding="utf-8"
        )
        before = self.snapshot(source)

        with pytest.raises(SEShapeCodemodError):
            EnumGrouper(source).apply()
        with pytest.raises(SEShapeCodemodError):
            EnumGrouper(source).plan()

        assert self.snapshot(source) == before

    @pytest.mark.parametrize(
        "others",
        [
            ["a", "b", "c", "d", "e"],
            ["a", "b", "c", "d", "e", "f"],
        ],
    )
    def test_a_folder_that_would_hold_more_than_five_python_files_is_refused(
        self, tmp_path: Path, others: List[str]
    ) -> None:
        layout = {
            "erp_sales/models/reads/enums/feature_state.py": FEATURE_STATE,
            "erp_sales/models/reads/__init__.py": "",
        }
        layout.update({f"erp_sales/models/reads/{name}.py": "from __future__ import annotations\n" for name in others})
        source = self.write(tmp_path, layout)
        before = self.snapshot(source)

        with pytest.raises(SEShapeCodemodError):
            EnumGrouper(source).apply()

        assert self.snapshot(source) == before

    def test_a_folder_that_ends_with_five_python_files_is_accepted(self, tmp_path: Path) -> None:
        layout = {
            "erp_sales/models/reads/enums/feature_state.py": FEATURE_STATE,
            "erp_sales/models/reads/__init__.py": "",
            "erp_sales/models/reads/conftest.py": "",
        }
        layout.update({f"erp_sales/models/reads/{name}.py": "from __future__ import annotations\n" for name in "abcd"})
        source = self.write(tmp_path, layout)

        moves = EnumGrouper(source).apply()

        assert self.names(moves) == ["FeatureState"]
        assert (source / "erp_sales/models/reads/enums.py").is_file()
