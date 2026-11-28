from __future__ import annotations

import ast
import sys
from pathlib import Path
from typing import ClassVar, FrozenSet, Iterator, List, Optional, Set, Tuple

from tests.conventions.harness.harness_files import HarnessFiles
from tests.conventions.imports.import_group_scanner import ImportGroupScanner


class HarnessScanner:
    """The rules of ``AGENT.md`` ("Harness code") that only the harness has, read from one repository tree (TKT-33).

    Every harness file that is not in the backlog is judged (``HarnessFiles``), and the two docstring rules judge the
    backlog too: no harness file has a module docstring, as the code of P0 has none, and every class, function and
    method of every harness file has one. A command file holds only ``from __future__ import annotations``,
    ``import sys`` and ``from pathlib import Path`` under their group comment, and one ``if __name__ == "__main__":``
    block that puts the script folder on ``sys.path``, imports one command class and exits with its ``main``. A package
    file holds classes, and its data holders sit in ``models/``. Each rule returns its offenders as ``path:line`` texts,
    so that a test asserts the list is empty.

    Attributes:
        THIRD_PARTY (FrozenSet[str]): The modules outside the standard library that the harness may import.
        STANDARD_IMPORTS (FrozenSet[str]): The imports of a command file, besides ``__future__``.
        COMMAND_SUFFIX (str): What the name of a command class ends with.
        DATA_HOLDER_BASES (FrozenSet[str]): The bases that make a class a data holder.
        MODELS (str): The folder of the data holders.
        EXCEPTIONS (str): The folder of the exceptions, whose files write no import groups.
        ENTRY_POINTS (FrozenSet[str]): What only a command file reads.
        root (Path): The repository tree read.
        files (HarnessFiles): The harness files of the tree.
    """

    THIRD_PARTY: ClassVar[FrozenSet[str]] = frozenset({"yaml"})
    STANDARD_IMPORTS: ClassVar[FrozenSet[str]] = frozenset({"sys", "pathlib.Path"})
    COMMAND_SUFFIX: ClassVar[str] = "Command"
    DATA_HOLDER_BASES: ClassVar[FrozenSet[str]] = frozenset({"NamedTuple", "TypedDict", "Enum", "StrEnum", "IntEnum"})
    MODELS: ClassVar[str] = "models"
    EXCEPTIONS: ClassVar[str] = "exceptions"
    ENTRY_POINTS: ClassVar[FrozenSet[str]] = frozenset({"sys.argv", "sys.path"})

    def __init__(self, root: Path) -> None:
        self.root = root
        self.files = HarnessFiles(root)

    ############################
    # Internal Helpers Methods #
    ############################

    def _trees(self, commands: bool = True, packages: bool = True) -> Iterator[Tuple[Path, ast.Module]]:
        for path in self.files.converted():
            if (commands and self.files.is_command_file(path)) or (packages and self.files.is_package_file(path)):
                yield path, ast.parse(path.read_text(encoding="utf-8"))

    def _every_tree(self) -> Iterator[Tuple[Path, ast.Module]]:
        """Yield every harness file of the tree with its syntax tree, the files of the backlog included."""
        for path in self.files.all_files():
            yield path, ast.parse(path.read_text(encoding="utf-8"))

    def _where(self, path: Path, node: ast.AST) -> str:
        return f"{path.relative_to(self.root).as_posix()}:{getattr(node, 'lineno', 1)}"

    def _is_docstring(self, node: ast.stmt) -> bool:
        return isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str)

    def _is_main_guard(self, node: ast.stmt) -> bool:
        return isinstance(node, ast.If) and ast.unparse(node.test) in (
            "__name__ == '__main__'",
            '__name__ == "__main__"',
        )

    def _is_all(self, node: ast.stmt) -> bool:
        targets = (
            node.targets if isinstance(node, ast.Assign) else [node.target] if isinstance(node, ast.AnnAssign) else []
        )
        return len(targets) == 1 and isinstance(targets[0], ast.Name) and targets[0].id == "__all__"

    def _imported_names(self, node: ast.stmt) -> List[str]:
        if isinstance(node, ast.Import):
            return [alias.name for alias in node.names]
        if isinstance(node, ast.ImportFrom):
            return [f"{node.module}.{alias.name}" for alias in node.names]
        return []

    def _evaluate(self, node: ast.expr, path: Path) -> Optional[Path]:
        """Return the folder a ``Path(__file__)...`` expression names for a file, or None for any other expression."""
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div) and isinstance(node.right, ast.Constant):
            left = self._evaluate(node.left, path)
            return left / str(node.right.value) if left is not None else None
        if isinstance(node, ast.Attribute) and node.attr == "parent":
            inner = self._evaluate(node.value, path)
            return inner.parent if inner is not None else None
        if (
            isinstance(node, ast.Subscript)
            and isinstance(node.value, ast.Attribute)
            and node.value.attr == "parents"
            and isinstance(node.slice, ast.Constant)
            and isinstance(node.slice.value, int)
        ):
            inner = self._evaluate(node.value.value, path)
            return inner.parents[node.slice.value] if inner is not None else None
        if isinstance(node, ast.Call) and not node.args and isinstance(node.func, ast.Attribute):
            return self._evaluate(node.func.value, path) if node.func.attr == "resolve" else None
        if isinstance(node, ast.Call) and ast.unparse(node) == "Path(__file__)":
            return path.resolve()
        return None

    def _guard_problems(self, path: Path, guard: ast.If) -> List[str]:
        """Return what is wrong with the ``__main__`` block of a command file."""
        body = guard.body
        if len(body) != 3:
            return [f"{self._where(path, guard)} the __main__ block must hold 3 statements, not {len(body)}"]
        insert, imported, call = body
        problems: List[str] = []
        folder = self.files.script_folder(path).resolve()
        target: Optional[Path] = None
        if (
            isinstance(insert, ast.Expr)
            and isinstance(insert.value, ast.Call)
            and ast.unparse(insert.value.func) == "sys.path.insert"
            and len(insert.value.args) == 2
            and ast.unparse(insert.value.args[0]) == "0"
            and isinstance(insert.value.args[1], ast.Call)
            and ast.unparse(insert.value.args[1].func) == "str"
            and len(insert.value.args[1].args) == 1
        ):
            target = self._evaluate(insert.value.args[1].args[0], path)
        if target != folder:
            problems.append(f"{self._where(path, insert)} must put {folder.relative_to(self.root.resolve())} first")
        package = self.files.package(path)
        name = ""
        if (
            isinstance(imported, ast.ImportFrom)
            and imported.level == 0
            and str(imported.module).startswith(f"{package}.")
            and len(imported.names) == 1
            and imported.names[0].asname is None
            and imported.names[0].name.endswith(self.COMMAND_SUFFIX)
        ):
            module = self.files.script_folder(path) / f"{str(imported.module).replace('.', '/')}.py"
            defined = module.is_file() and any(
                isinstance(node, ast.ClassDef) and node.name == imported.names[0].name
                for node in ast.parse(module.read_text(encoding="utf-8")).body
            )
            name = imported.names[0].name if defined else ""
        if not name:
            problems.append(f"{self._where(path, imported)} must import one existing {package} *{self.COMMAND_SUFFIX}")
        if not (isinstance(call, ast.Expr) and ast.unparse(call.value) == f"sys.exit({name}().main(sys.argv[1:]))"):
            problems.append(
                f"{self._where(path, call)} must be sys.exit(<Name>{self.COMMAND_SUFFIX}().main(sys.argv[1:]))"
            )
        return problems

    ############################
    # Publicly Exposed Methods #
    ############################

    def module_level_code(self) -> List[str]:
        """Return every module-level statement but the docstring, the imports, the classes, ``__all__`` and the
        ``__main__`` block of a command file."""
        offenders: List[str] = []
        for path, tree in self._trees():
            command = self.files.is_command_file(path)
            for index, node in enumerate(tree.body):
                if (index == 0 and self._is_docstring(node)) or isinstance(node, (ast.Import, ast.ImportFrom)):
                    continue
                if isinstance(node, ast.ClassDef) or self._is_all(node) or (command and self._is_main_guard(node)):
                    continue
                if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    kind = f"function {node.name}"
                elif isinstance(node, (ast.Assign, ast.AnnAssign, ast.AugAssign)):
                    kind = "assignment"
                else:
                    kind = f"statement {type(node).__name__}"
                offenders.append(f"{self._where(path, node)} {kind}")
        return offenders

    def command_file_shapes(self) -> List[str]:
        """Return what each command file holds beyond its three imports and its ``__main__`` block: a docstring too."""
        offenders: List[str] = []
        for path, tree in self._trees(packages=False):
            body = tree.body
            if body and self._is_docstring(body[0]):
                offenders.append(f"{self._where(path, body[0])} has a module docstring")
            future = [node for node in body if isinstance(node, ast.ImportFrom) and node.module == "__future__"]
            if len(future) != 1 or ast.unparse(future[0]) != "from __future__ import annotations":
                offenders.append(f"{self._where(path, tree)} needs from __future__ import annotations")
            imports = {
                name
                for node in body
                if isinstance(node, (ast.Import, ast.ImportFrom)) and node not in future
                for name in self._imported_names(node)
            }
            if imports != self.STANDARD_IMPORTS:
                offenders.append(
                    f"{self._where(path, tree)} imports {sorted(imports)}, not {sorted(self.STANDARD_IMPORTS)}"
                )
            offenders += [
                f"{self._where(path, node)} class in a command file" for node in body if isinstance(node, ast.ClassDef)
            ]
            guards = [node for node in body if self._is_main_guard(node)]
            if len(guards) != 1 or body[-1] is not guards[0] or not isinstance(guards[0], ast.If):
                offenders.append(f"{self._where(path, tree)} must end with one __main__ block")
                continue
            if guards[0].orelse:
                offenders.append(f"{self._where(path, guards[0])} the __main__ block has an else")
            offenders += self._guard_problems(path, guards[0])
        return offenders

    def nested_imports(self) -> List[str]:
        """Return every import below the top of its file: after the first other statement, or inside a block, but the
        command import of a ``__main__`` block."""
        offenders: List[str] = []
        for path, tree in self._trees():
            allowed: Set[int] = set()
            for node in tree.body:
                if self.files.is_command_file(path) and self._is_main_guard(node) and isinstance(node, ast.If):
                    allowed |= {id(item) for item in node.body if isinstance(item, ast.ImportFrom)}
            code = False
            for index, node in enumerate(tree.body):
                if isinstance(node, (ast.Import, ast.ImportFrom)):
                    if code:
                        offenders.append(f"{self._where(path, node)} import below the top")
                    continue
                code = code or not (index == 0 and self._is_docstring(node))
                offenders += [
                    f"{self._where(path, inner)} import inside a block"
                    for inner in ast.walk(node)
                    if isinstance(inner, (ast.Import, ast.ImportFrom)) and id(inner) not in allowed
                ]
        return offenders

    def foreign_imports(self) -> List[str]:
        """Return every import of a module outside the standard library, ``yaml`` and the file's own package."""
        offenders: List[str] = []
        for path, tree in self._trees():
            allowed = set(sys.stdlib_module_names) | self.THIRD_PARTY | {"__future__", self.files.package(path)}
            for node in ast.walk(tree):
                if isinstance(node, ast.ImportFrom) and node.level:
                    offenders.append(f"{self._where(path, node)} relative import")
                    continue
                roots = (
                    {name.split(".")[0] for name in self._imported_names(node)}
                    if isinstance(node, (ast.Import, ast.ImportFrom))
                    else set()
                )
                offenders += [f"{self._where(path, node)} imports {root}" for root in sorted(roots - allowed)]
        return offenders

    def entry_points_in_packages(self) -> List[str]:
        """Return every read of ``sys.argv`` or ``sys.path`` in a package file: only a command file reads them."""
        offenders: List[str] = []
        for path, tree in self._trees(commands=False):
            for node in ast.walk(tree):
                if isinstance(node, ast.Attribute) and ast.unparse(node) in self.ENTRY_POINTS:
                    offenders.append(f"{self._where(path, node)} {ast.unparse(node)}")
                elif isinstance(node, ast.ImportFrom) and node.module == "sys":
                    offenders += [
                        f"{self._where(path, node)} sys.{alias.name}"
                        for alias in node.names
                        if f"sys.{alias.name}" in self.ENTRY_POINTS
                    ]
        return offenders

    def prints_outside_commands(self) -> List[str]:
        """Return every ``print`` of a package file outside a command class: other classes return their results."""
        offenders: List[str] = []
        for path, tree in self._trees(commands=False):
            for owner in tree.body:
                if isinstance(owner, ast.ClassDef) and owner.name.endswith(self.COMMAND_SUFFIX):
                    continue
                offenders += [
                    f"{self._where(path, node)} print"
                    for node in ast.walk(owner)
                    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "print"
                ]
        return offenders

    def module_docstrings(self) -> List[str]:
        """Return every harness file that starts with a module docstring, converted or in the backlog."""
        return [
            f"{self._where(path, tree.body[0])} module docstring"
            for path, tree in self._every_tree()
            if tree.body and self._is_docstring(tree.body[0])
        ]

    def missing_docstrings(self) -> List[str]:
        """Return every class, function and method of a harness file without a docstring, converted or in the backlog,
        private and nested ones included."""
        return [
            f"{self._where(path, node)} {node.name}"
            for path, tree in self._every_tree()
            for node in ast.walk(tree)
            if isinstance(node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef))
            and ast.get_docstring(node) is None
        ]

    def data_holders_outside_models(self) -> List[str]:
        """Return every dataclass, named tuple, typed dictionary or enum of a package file outside a ``models/``."""
        offenders: List[str] = []
        for path, tree in self._trees(commands=False):
            if self.MODELS in path.relative_to(self.files.script_folder(path)).parts[:-1]:
                continue
            for node in tree.body:
                if not isinstance(node, ast.ClassDef):
                    continue
                decorators = {
                    ast.unparse(item.func if isinstance(item, ast.Call) else item) for item in node.decorator_list
                }
                bases = {ast.unparse(base).split(".")[-1] for base in node.bases}
                if decorators & {"dataclass", "dataclasses.dataclass"} or bases & self.DATA_HOLDER_BASES:
                    offenders.append(f"{self._where(path, node)} {node.name}")
        return offenders

    def ungrouped_imports(self) -> List[str]:
        """Return the first import of each file that writes no import group comment, but ``__init__.py`` and the
        files of an ``exceptions/`` folder (``AGENT.md``, "Imports")."""
        comments = {ImportGroupScanner.STANDARD, ImportGroupScanner.THIRD_PARTY, ImportGroupScanner.FIRST_PARTY}
        offenders: List[str] = []
        for path, tree in self._trees():
            if path.name == "__init__.py" or self.EXCEPTIONS in path.relative_to(self.root).parts[:-1]:
                continue
            imports = [
                node
                for node in tree.body
                if isinstance(node, (ast.Import, ast.ImportFrom)) and getattr(node, "module", None) != "__future__"
            ]
            lines = {line.strip() for line in path.read_text(encoding="utf-8").splitlines()}
            if imports and not comments & lines:
                offenders.append(f"{self._where(path, imports[0])} no import group comment")
        return offenders
