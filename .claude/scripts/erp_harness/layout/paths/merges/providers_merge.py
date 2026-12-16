from __future__ import annotations

# Standard library imports
import ast
from logging import Logger, getLogger
from typing import ClassVar, Dict, List, Optional, Set, Tuple

# First-party imports
from erp_harness.layout.paths.merges.key_merge import KeyMerge
from erp_harness.layout.paths.merges.version_merge import VersionMerge


class ProvidersMerge(VersionMerge):
    """The merge of two versions of an ``api/dependencies.py``: its imports, then its ``get_<x>`` providers.

    Attributes:
        GROUPS (Tuple[str, ...]): The comment above each group of imports, in order, empty for ``__future__``.
        LINE_LENGTH (int): The longest line ruff leaves on one line.
        keys (KeyMerge): Merges the providers, each one whole.
        logger (Logger): Logger instance.

    Notes:
        - The imports of both versions are kept, each once and sorted as ruff sorts them, without those one version
          removed. A provider is taken whole from the version that added or changed it: no line of two providers is
          ever mixed, which a merge by lines does, since every provider holds the same ``Args:`` and ``Returns:``.
        - **A version this class would not write back byte for byte is left to a person**: a module with anything
          else in it, such as a comment between two providers or an import under another name.
        - A provider both versions changed in different ways is left to a person.
    """

    GROUPS: ClassVar[Tuple[str, ...]] = (
        "",
        "# Standard library imports",
        "# Third-party imports",
        "# First-party imports",
    )
    LINE_LENGTH: ClassVar[int] = 120

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the merge.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.keys = KeyMerge()
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _import_lines(self, imports: Set[Tuple[str, str]]) -> List[str]:
        """Return the import statements of one group, sorted as ruff sorts them.

        Args:
            imports (Set[Tuple[str, str]]): Each module with a name imported from it, empty for ``import <module>``.

        Returns:
            List[str]: The lines: ``import`` statements first, then one ``from`` statement per module.
        """
        lines = [f"import {module}" for module, name in sorted(imports) if not name]
        for module in sorted({module for module, name in imports if name}):
            names = sorted(
                (name for source, name in imports if source == module and name),
                key=lambda name: (0 if name.isupper() and len(name) > 1 else 1 if name[0].isupper() else 2, name),
            )
            line = f"from {module} import {', '.join(names)}"
            if len(line) > self.LINE_LENGTH:
                line = "\n".join([f"from {module} import (", *(f"    {name}," for name in names), ")"])
            lines.append(line)
        self.logger.debug("Wrote %d import statements.", len(lines))
        return lines

    def _text(self, groups: Dict[str, Set[Tuple[str, str]]], providers: Dict[str, str]) -> str:
        """Return a module as it is committed.

        Args:
            groups (Dict[str, Set[Tuple[str, str]]]): The imports, by the comment above their group.
            providers (Dict[str, str]): The text of each provider, by name, in order.

        Returns:
            str: The module.
        """
        heads = [
            "\n".join([*([group] if group else []), *self._import_lines(groups[group])])
            for group in self.GROUPS
            if groups.get(group)
        ]
        self.logger.debug("Wrote %d groups of imports and %d providers.", len(heads), len(providers))
        return "\n\n\n".join(["\n\n".join(heads), *providers.values()]) + "\n"

    def _read(self, content: bytes) -> Optional[Tuple[Dict[str, Set[Tuple[str, str]]], Dict[str, str]]]:
        """Read one version of the module.

        Args:
            content (bytes): The version.

        Returns:
            Optional[Tuple[Dict[str, Set[Tuple[str, str]]], Dict[str, str]]]: Its imports by group and its providers by
            name, or ``None`` when they are not the whole module.
        """
        try:
            text = content.decode("utf-8")
            body = ast.parse(text).body
        except (SyntaxError, ValueError) as error:
            self.logger.warning("A version of the module cannot be read (%s).", type(error).__name__)
            return None
        lines = text.splitlines()
        groups: Dict[str, Set[Tuple[str, str]]] = {}
        providers: Dict[str, str] = {}
        group = ""
        for node in body:
            above = lines[node.lineno - 2] if node.lineno > 1 else ""
            group = above if above in self.GROUPS[1:] else group
            if isinstance(node, ast.ImportFrom):
                groups.setdefault(group, set()).update((str(node.module), alias.name) for alias in node.names)
            elif isinstance(node, ast.Import):
                groups.setdefault(group, set()).update((alias.name, "") for alias in node.names)
            elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                start = min([node.lineno, *(decorator.lineno for decorator in node.decorator_list)])
                providers[node.name] = "\n".join(lines[start - 1 : node.end_lineno])
        if self._text(groups, providers) != text:
            self.logger.debug("A version of the module holds more than imports and providers.")
            return None
        return groups, providers

    ############################
    # Publicly Exposed Methods #
    ############################

    def merged(self, base: bytes, ours: bytes, theirs: bytes) -> Optional[bytes]:
        """Merge the ticket's version of the module with the version of ``develop``.

        Args:
            base (bytes): The version both started from.
            ours (bytes): The ticket's version.
            theirs (bytes): The version of ``develop``.

        Returns:
            Optional[bytes]: The merged module, or ``None`` when both changed one provider, or a version holds more than
            imports and providers.
        """
        versions = [version for version in map(self._read, (base, ours, theirs)) if version is not None]
        if len(versions) != 3:
            return None
        before, mine, other = versions
        providers = self.keys.merged(before[1], mine[1], other[1])
        if providers is None:
            return None
        groups: Dict[str, Set[Tuple[str, str]]] = {}
        for group in self.GROUPS:
            start, own, upstream = (version[0].get(group, set()) for version in (before, mine, other))
            groups[group] = (upstream | (own - start)) - (start - own)
        self.logger.debug("Merged the two versions of the module.")
        return self._text(groups, providers).encode("utf-8")
