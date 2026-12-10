from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Set

import yaml
from pydantic import JsonValue

from tests.conventions.helpers import service_folders
from tests.conventions.logs.log_scanner import LogScanner


class LoggerFileScanner(LogScanner):
    """The rule of D589 that every service writes JSON lines with the context filter, read from ``logger.yaml``.

    The ``conf/logger.yaml`` of each service must define a context filter and a JSON-lines formatter, give every
    handler the context filter, and have a JSON-lines handler in the root handlers that writes a ``.jsonl`` file. A
    missing or unreadable file is a breach, never an error.

    Attributes:
        LOGGER_FILE (str): The path of the logging configuration in a service folder.
        FACTORY_KEY (str): The key of a filter or formatter that names the class that builds it.
        FILTER_CLASS_SUFFIX (str): The end of the class name of the context filter.
        FORMATTER_CLASS_SUFFIX (str): The end of the class name of the JSON-lines formatter.
        JSON_LINES_SUFFIX (str): The end of the file name a JSON-lines handler writes.
    """

    LOGGER_FILE: ClassVar[str] = "conf/logger.yaml"
    FACTORY_KEY: ClassVar[str] = "()"
    FILTER_CLASS_SUFFIX: ClassVar[str] = "ContextFilter"
    FORMATTER_CLASS_SUFFIX: ClassVar[str] = "JsonLinesFormatter"
    JSON_LINES_SUFFIX: ClassVar[str] = ".jsonl"

    ############################
    # Internal Helpers Methods #
    ############################

    def _load(self, path: Path) -> Optional[Dict[str, JsonValue]]:
        """Return the mapping a YAML file holds, or None when it is missing, unreadable or not a mapping."""
        try:
            data = yaml.safe_load(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, yaml.YAMLError):
            return None
        return data if isinstance(data, dict) else None

    def _section(self, data: Dict[str, JsonValue], key: str) -> Dict[str, Dict[str, JsonValue]]:
        """Return the named entries of a section that are mappings, an empty dictionary when it is no mapping."""
        section = data.get(key)
        if not isinstance(section, dict):
            return {}
        return {str(name): entry for name, entry in section.items() if isinstance(entry, dict)}

    def _names_with_class(self, entries: Dict[str, Dict[str, JsonValue]], suffix: str) -> Set[str]:
        """Return the names of the entries whose ``()`` class name ends in a suffix."""
        return {
            name
            for name, entry in entries.items()
            if isinstance(entry.get(self.FACTORY_KEY), str) and str(entry[self.FACTORY_KEY]).endswith(suffix)
        }

    def _handler_breaches(
        self, handlers: Dict[str, Dict[str, JsonValue]], filters: Set[str], formatters: Set[str], root: Set[str]
    ) -> List[Dict[str, str]]:
        """Return the ``name`` and ``reason`` of each breach of the handlers."""
        found: List[Dict[str, str]] = []
        json_handlers = [name for name, handler in handlers.items() if handler.get("formatter") in formatters]
        if formatters and not json_handlers:
            found.append({"name": "handlers", "reason": "no handler uses the JSON-lines formatter"})
        for name, handler in handlers.items():
            used = handler.get("filters")
            if filters and (not isinstance(used, list) or not filters & {str(item) for item in used}):
                found.append({"name": name, "reason": "the handler has no context filter"})
        for name in json_handlers:
            if name not in root:
                found.append({"name": name, "reason": "the JSON-lines handler is not one of the root handlers"})
            if not str(handlers[name].get("filename", "")).endswith(self.JSON_LINES_SUFFIX):
                reason = f"the JSON-lines handler does not write a {self.JSON_LINES_SUFFIX} file"
                found.append({"name": name, "reason": reason})
        return found

    def _file_breaches(self, data: Dict[str, JsonValue]) -> List[Dict[str, str]]:
        """Return the ``name`` and ``reason`` of each breach of a logging configuration."""
        filters = self._names_with_class(self._section(data, "filters"), self.FILTER_CLASS_SUFFIX)
        formatters = self._names_with_class(self._section(data, "formatters"), self.FORMATTER_CLASS_SUFFIX)
        found: List[Dict[str, str]] = []
        if not filters:
            found.append({"name": "filters", "reason": f"no filter is built by a {self.FILTER_CLASS_SUFFIX} class"})
        if not formatters:
            found.append(
                {"name": "formatters", "reason": f"no formatter is built by a {self.FORMATTER_CLASS_SUFFIX} class"}
            )
        root = data.get("root")
        names = root.get("handlers") if isinstance(root, dict) else None
        root_handlers = {str(name) for name in names} if isinstance(names, list) else set()
        handlers = self._section(data, "handlers")
        found.extend(self._handler_breaches(handlers, filters, formatters, root_handlers))
        return found

    ############################
    # Publicly Exposed Methods #
    ############################

    def breaches(self, under: str = "") -> List[str]:
        """Return each part a ``logger.yaml`` of a service misses, sorted.

        Args:
            under (str): Keep only the files whose path relative to the root starts with it, all of them when empty.

        Returns:
            One ``<path>:1 <handler, filter or file name>: <reason>`` text per breach.
        """
        found: List[str] = []
        for service in service_folders(self.root):
            path = service / self.LOGGER_FILE
            if not self._kept(path, under):
                continue
            where = self._where(path, 1)
            data = self._load(path)
            if data is None:
                found.append(f"{where} {path.name}: the file is missing or unreadable")
                continue
            found.extend(f"{where} {item['name']}: {item['reason']}" for item in self._file_breaches(data))
        return sorted(found)
