from __future__ import annotations

from pathlib import Path
from typing import Dict

LOGGER_FILE = "backend/demo/conf/logger.yaml"
SHARED_CONF = "backend/shared/lib/conf/logger.yaml"
LIBRARY_FILTER = "erp_logging.filters.context_filter.ContextFilter"
LIBRARY_FORMATTER = "erp_logging.formatters.json_lines_formatter.JsonLinesFormatter"
OWN_FILTER = "erp_demo.utils.logging.context_filter.ContextFilter"
OWN_FORMATTER = "erp_demo.utils.logging.json_lines_formatter.JsonLinesFormatter"


def write_tree(root: Path, files: Dict[str, str]) -> Path:
    base = {
        "pyproject.toml": "[tool.ruff]\n",
        "backend/demo/Dockerfile": "FROM scratch\n",
        "backend/demo/pyproject.toml": '[project]\nname = "erp-demo"\n',
        "backend/shared/lib/pyproject.toml": '[project]\nname = "erp-lib"\n',
    }
    for name, text in {**base, **files}.items():
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text(text, encoding="utf-8")
    return root


def logger_yaml(
    context_filter: str = LIBRARY_FILTER,
    json_formatter: str = LIBRARY_FORMATTER,
    with_filter: bool = True,
    with_formatter: bool = True,
    with_json_handler: bool = True,
    json_in_root: bool = True,
    json_handler_filtered: bool = True,
    json_handler_formatter: str = "json",
    json_filename: str = "logs/demo.jsonl",
    console_filtered: bool = True,
) -> str:
    """Return a ``logger.yaml`` text, complete by default, with one part left out or changed per argument."""
    lines = ["version: 1", "disable_existing_loggers: false", ""]
    if with_filter:
        lines += ["filters:", "  context:", f'    "()": {context_filter}', ""]
    lines += ["formatters:", "  console:", "    format: '%(message)s'"]
    if with_formatter:
        lines += ["  json:", f'    "()": {json_formatter}']
    lines += ["", "handlers:", "  console:", "    class: logging.StreamHandler", "    formatter: console"]
    if console_filtered and with_filter:
        lines += ["    filters: [context]"]
    names = ["console"]
    if with_json_handler:
        lines += [
            "  json:",
            "    class: logging.handlers.RotatingFileHandler",
            f"    formatter: {json_handler_formatter}",
            f"    filename: {json_filename}",
        ]
        if json_handler_filtered and with_filter:
            lines += ["    filters: [context]"]
        if json_in_root:
            names.append("json")
    lines += ["", "root:", "  level: DEBUG", f"  handlers: [{', '.join(names)}]", ""]
    return "\n".join(lines)
