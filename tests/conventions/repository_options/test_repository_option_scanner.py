from __future__ import annotations

from pathlib import Path
from typing import Callable, ClassVar, Dict, List, Tuple

import pytest

from tests.conventions.repository_options.repository_option_scanner import RepositoryOptionScanner


class TestRepositoryOptionScanner:
    """Check that the scanner of the repository options finds each breach of D602 and spares a compliant tree.

    Attributes:
        SALES (ClassVar[str]): The source package of the fixture service.
        REPOSITORY (ClassVar[str]): The path of the fixture repository.
        OPTIONS (ClassVar[str]): The path of the fixture option type.
        IMPORT_LIST (ClassVar[str]): The import of the option type.
        IMPORT_BASE_OPTIONS (ClassVar[str]): The import of ``RepositoryOptions`` of the bases of a service.
        IMPORT_ENTITIES_OPTIONS (ClassVar[str]): The import of ``RepositoryOptions`` of ``erp_entities``.
        IMPORT_BASE_OTHER (ClassVar[str]): The import of another module of the bases' ``internals/``.
        IMPL (ClassVar[str]): An implementation of ``list``.
        HEAD (ClassVar[str]): The start of the fixture repository file.
        OPTIONS_TEXT (ClassVar[str]): The fixture option type, with the two keys ``record`` and ``repository``.
        GOOD_LIST (ClassVar[str]): A ``list`` with its overloads and its implementation.
        CASES (ClassVar[List[Tuple[str, Dict[str, str], int]]]): The rule, the files written over the compliant tree and
            the number of offenders.
        RULES (ClassVar[List[str]]): The four rules.
    """

    SALES: ClassVar[str] = "backend/sales/src/erp_sales"
    REPOSITORY: ClassVar[str] = f"{SALES}/storage/agent/agent.py"
    OPTIONS: ClassVar[str] = f"{SALES}/storage/agent/internals/list.py"
    HEAD: ClassVar[str] = (
        "from __future__ import annotations\n\n"
        "from typing import Any, List, Optional, Unpack, overload\n\n"
        "from erp_sales.storage.agent.internals.list import AgentListOptions\n\n\n"
        "class AgentRepository:\n"
    )
    OPTIONS_TEXT: ClassVar[str] = (
        "from __future__ import annotations\n\nfrom typing import TypedDict\n\n\n"
        "class AgentListOptions(TypedDict):\n    record: str\n    repository: str\n"
    )
    GOOD_LIST: ClassVar[str] = (
        "    @overload\n"
        "    async def list(self, query: Optional[int] = None) -> List[int]: ...\n"
        "    @overload\n"
        "    async def list(self, query: None = None, *, record: str, repository: str) -> List[str]: ...\n"
        "    async def list(self, query: Optional[int] = None, **kwargs: Unpack[AgentListOptions]) -> List[int]:\n"
        "        return []\n"
    )
    IMPORT_LIST: ClassVar[str] = "from erp_sales.storage.agent.internals.list import AgentListOptions\n"
    IMPORT_BASE_OPTIONS: ClassVar[str] = "from erp_sales.storage.bases.internals.options import RepositoryOptions\n"
    IMPORT_ENTITIES_OPTIONS: ClassVar[str] = "from erp_entities.storage.internals.options import RepositoryOptions\n"
    IMPORT_BASE_OTHER: ClassVar[str] = "from erp_sales.storage.bases.internals.other import Other\n"
    IMPL: ClassVar[str] = (
        "    async def list(self, query: Optional[int] = None, **kwargs: Unpack[AgentListOptions]) -> int: ...\n"
    )
    OPERATIONS_TEXT: ClassVar[str] = (
        "    async def create(self, payload: int) -> int:\n        return payload\n"
        "    async def read(self, key: int) -> int:\n        return key\n"
        "    async def update(self, key: int, change: int) -> int:\n        return change\n"
        "    async def delete(self, key: int) -> None: ...\n"
    )
    CASES: ClassVar[List[Tuple[str, Dict[str, str], int]]] = [
        ("extra_public_methods", {REPOSITORY: HEAD + OPERATIONS_TEXT + GOOD_LIST}, 0),
        ("extra_public_methods", {REPOSITORY: HEAD + GOOD_LIST + "    async def list_rights(self) -> None: ...\n"}, 1),
        ("extra_public_methods", {REPOSITORY: HEAD + GOOD_LIST + "    def count(self) -> int:\n        return 1\n"}, 1),
        (
            "extra_public_methods",
            {REPOSITORY: HEAD + GOOD_LIST + "    @property\n    def name(self) -> str:\n        return ''\n"},
            1,
        ),
        (
            "extra_public_methods",
            {REPOSITORY: HEAD + GOOD_LIST + "    def _helper(self) -> int:\n        return 1\n"},
            0,
        ),
        ("extra_public_methods", {REPOSITORY: HEAD + GOOD_LIST + "    def __init__(self) -> None: ...\n"}, 0),
        (
            "extra_public_methods",
            {f"{SALES}/storage/agent/helper.py": "class AgentHelper:\n    def run(self) -> None: ...\n"},
            0,
        ),
        (
            "extra_public_methods",
            {f"{SALES}/service/agent/agent.py": "class AgentRepository:\n    def run(self) -> None: ...\n"},
            0,
        ),
        (
            "extra_public_methods",
            {f"{SALES}/service/base.py": "class BaseRepository:\n    def run(self) -> None: ...\n"},
            1,
        ),
        ("untyped_options", {REPOSITORY: HEAD + OPERATIONS_TEXT + GOOD_LIST}, 0),
        ("untyped_options", {REPOSITORY: HEAD + "    async def list(self, *args: int) -> None: ...\n"}, 1),
        ("untyped_options", {REPOSITORY: HEAD + "    async def list(self, **kwargs: Any) -> None: ...\n"}, 1),
        ("untyped_options", {REPOSITORY: HEAD + "    async def list(self, **kwargs) -> None: ...\n"}, 1),
        ("untyped_options", {REPOSITORY: HEAD + "    async def list(self, query: int, record: str) -> None: ...\n"}, 1),
        ("untyped_options", {REPOSITORY: HEAD + "    async def update(self, key: int, change: int) -> None: ...\n"}, 0),
        ("untyped_options", {REPOSITORY: HEAD + "    async def read(self, key: int, other: int) -> None: ...\n"}, 1),
        ("untyped_options", {REPOSITORY: HEAD + "    async def read(self, key: int, *, lock: bool) -> None: ...\n"}, 1),
        (
            "untyped_options",
            {
                REPOSITORY: HEAD
                + "    @overload\n"
                + "    async def list(self, query: None = None, *, colour: str) -> List[str]: ...\n"
                + IMPL
            },
            1,
        ),
        (
            "untyped_options",
            {
                REPOSITORY: HEAD
                + "    @overload\n"
                + "    async def list(self, query: None = None, *, record: str) -> List[str]: ...\n"
                + "    async def list(self, query: Optional[int] = None) -> None: ...\n"
            },
            1,
        ),
        (
            "untyped_options",
            {REPOSITORY: HEAD + "    async def other(self, *args: int, **kwargs: Any) -> None: ...\n"},
            0,
        ),
        ("stray_option_types", {OPTIONS: OPTIONS_TEXT}, 0),
        ("stray_option_types", {f"{SALES}/storage/agent/list.py": OPTIONS_TEXT}, 1),
        ("stray_option_types", {f"{SALES}/storage/agent/internals/agent/list.py": OPTIONS_TEXT}, 0),
        ("stray_option_types", {f"{SALES}/utils/options.py": OPTIONS_TEXT}, 1),
        ("stray_option_types", {f"{SALES}/utils/shape.py": OPTIONS_TEXT.replace("AgentListOptions", "AgentShape")}, 0),
        (
            "stray_option_types",
            {f"{SALES}/storage/agent/shape.py": OPTIONS_TEXT.replace("AgentListOptions", "AgentShape")},
            1,
        ),
        (
            "stray_option_types",
            {f"{SALES}/storage/agent/plain.py": "class AgentPlain:\n    record: str\n"},
            0,
        ),
        ("internals_imports", {REPOSITORY: HEAD + GOOD_LIST}, 0),
        (
            "internals_imports",
            {f"{SALES}/service/agent/agent.py": IMPORT_LIST},
            1,
        ),
        (
            "internals_imports",
            {f"{SALES}/service/agent/agent.py": "from erp_sales.storage.agent.internals.enums import AgentRecord\n"},
            0,
        ),
        (
            "internals_imports",
            {f"{SALES}/service/agent/agent.py": "from erp_sales.storage.agent.internals import enums\n"},
            0,
        ),
        (
            "internals_imports",
            {f"{SALES}/service/agent/agent.py": "from erp_sales.storage.agent.internals import list\n"},
            1,
        ),
        (
            "internals_imports",
            {f"{SALES}/service/agent/agent.py": "import erp_sales.storage.agent.internals.list\n"},
            1,
        ),
        (
            "internals_imports",
            {f"{SALES}/storage/other/other.py": IMPORT_LIST},
            1,
        ),
        (
            "internals_imports",
            {f"{SALES}/storage/agent/other.py": "from .internals.list import AgentListOptions\n"},
            0,
        ),
        (
            "internals_imports",
            {f"{SALES}/storage/other/other.py": "from ..agent.internals.list import AgentListOptions\n"},
            1,
        ),
        (
            "internals_imports",
            {f"{SALES}/storage/agent/internals/agent/list.py": IMPORT_LIST},
            0,
        ),
        (
            "internals_imports",
            {f"{SALES}/storage/agent/internals/agent/list.py": IMPORT_BASE_OPTIONS},
            0,
        ),
        (
            "internals_imports",
            {f"{SALES}/storage/agent/internals/agent/list.py": IMPORT_ENTITIES_OPTIONS},
            0,
        ),
        (
            "internals_imports",
            {f"{SALES}/service/agent/agent.py": IMPORT_BASE_OPTIONS},
            1,
        ),
        (
            "internals_imports",
            {f"{SALES}/storage/agent/agent.py": IMPORT_BASE_OPTIONS},
            1,
        ),
        (
            "internals_imports",
            {f"{SALES}/storage/agent/internals/agent/list.py": IMPORT_BASE_OTHER},
            1,
        ),
    ]
    RULES: ClassVar[List[str]] = ["extra_public_methods", "untyped_options", "stray_option_types", "internals_imports"]

    def write(self, root: Path, files: Dict[str, str]) -> Path:
        """Write files under a root.

        Args:
            root (Path): The root.
            files (Dict[str, str]): The text of each file, by its path relative to the root.

        Returns:
            Path: The root.
        """
        for name, text in files.items():
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text(text, encoding="utf-8")
        return root

    def tree(self, extra: Dict[str, str]) -> Dict[str, str]:
        """Return the compliant fixture tree, with some files written over it.

        Args:
            extra (Dict[str, str]): The files that replace or join the compliant ones.

        Returns:
            Dict[str, str]: The files of the tree.
        """
        files = {
            "backend/sales/Dockerfile": "FROM scratch\n",
            "backend/sales/pyproject.toml": '[project]\nname = "sales"\n',
            self.REPOSITORY: self.HEAD + self.OPERATIONS_TEXT + self.GOOD_LIST,
            self.OPTIONS: self.OPTIONS_TEXT,
        }
        return {**files, **extra}

    def scan(self, root: Path, rule: str) -> List[str]:
        """Run one rule on a tree.

        Args:
            root (Path): The root of the tree.
            rule (str): The name of the scanner method.

        Returns:
            List[str]: The offenders.
        """
        method: Callable[[], List[str]] = getattr(RepositoryOptionScanner(root), rule)
        return method()

    def test_the_conforming_tree_passes_all_four_rules(self, tmp_path: Path) -> None:
        """Check that a tree with five operations and typed options in internals has no offender.

        Args:
            tmp_path (Path): The temporary folder.
        """
        root = self.write(tmp_path, self.tree({}))
        assert {rule: self.scan(root, rule) for rule in self.RULES} == {rule: [] for rule in self.RULES}

    @pytest.mark.parametrize(("rule", "files", "count"), CASES)
    def test_each_breach_is_found_and_its_clean_twin_is_not(
        self, tmp_path: Path, rule: str, files: Dict[str, str], count: int
    ) -> None:
        """Check that each breach gives its offenders and each compliant twin gives none.

        Args:
            tmp_path (Path): The temporary folder.
            rule (str): The scanner method.
            files (Dict[str, str]): The files written over the compliant tree.
            count (int): The expected number of offenders.
        """
        root = self.write(tmp_path, self.tree(files))
        assert len(self.scan(root, rule)) == count

    def test_an_offender_names_its_file_its_line_and_its_reason(self, tmp_path: Path) -> None:
        """Check that an offender reads ``path:line reason`` with the path relative to the root.

        Args:
            tmp_path (Path): The temporary folder.
        """
        text = self.HEAD + "    async def list_rights(self) -> None: ...\n"
        root = self.write(tmp_path, self.tree({self.REPOSITORY: text}))
        offenders = RepositoryOptionScanner(root).extra_public_methods()
        assert len(offenders) == 1
        assert offenders[0].startswith(f"{self.REPOSITORY}:{len(self.HEAD.splitlines()) + 1} ")

    def test_the_offenders_are_sorted(self, tmp_path: Path) -> None:
        """Check that the offenders of a rule come sorted.

        Args:
            tmp_path (Path): The temporary folder.
        """
        text = self.HEAD + "    def b(self) -> None: ...\n    def a(self) -> None: ...\n"
        root = self.write(tmp_path, self.tree({self.REPOSITORY: text}))
        offenders = RepositoryOptionScanner(root).extra_public_methods()
        assert offenders == sorted(offenders)
        assert len(offenders) == 2

    def test_a_repository_is_found_by_its_name_and_its_folder_whatever_its_file_is_called(self, tmp_path: Path) -> None:
        """Check that a repository is found by its class name below ``storage/``, not by its file name.

        Args:
            tmp_path (Path): The temporary folder.
        """
        text = "class AnythingRepository:\n    def run(self) -> None: ...\n"
        root = self.write(tmp_path, self.tree({f"{self.SALES}/storage/agent/anything_at_all.py": text}))
        assert len(RepositoryOptionScanner(root).extra_public_methods()) == 1

    def test_a_file_that_cannot_be_parsed_is_left_out(self, tmp_path: Path) -> None:
        """Check that a file with a syntax error raises no error and gives no offender.

        Args:
            tmp_path (Path): The temporary folder.
        """
        root = self.write(tmp_path, self.tree({f"{self.SALES}/storage/agent/broken.py": "class (:\n"}))
        assert {rule: self.scan(root, rule) for rule in self.RULES} == {rule: [] for rule in self.RULES}

    def test_the_operations_and_their_positional_parameters_are_pinned(self) -> None:
        """Check that the scanner pins the five operations and what each one takes."""
        assert RepositoryOptionScanner.OPERATIONS == ("create", "read", "update", "delete", "list")
        assert RepositoryOptionScanner.POSITIONAL["update"] == ("key", "change")
        assert set(RepositoryOptionScanner.POSITIONAL) == set(RepositoryOptionScanner.OPERATIONS)
