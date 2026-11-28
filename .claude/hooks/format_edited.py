#!/usr/bin/env python3
"""The PostToolUse hook of SimpleERP on file edits: format only the edited file, with its language's formatter (TKT-13).

The formatters are listed in ``.claude/hooks/formatters.json``, of the edited file's work tree, else beside this hook.
A missing tool or a formatter not ready skips the file.

Usage: Claude Code runs it after ``Edit``, ``Write`` and ``MultiEdit``, with the payload on stdin:
``python3 .claude/hooks/format_edited.py``. It exits 0 when the file is formatted or skipped, and 2, with the
formatter's output on stderr, when the formatter fails. The work is ``FormatEditedCommand`` of ``erp_harness.hooks``.
"""

from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
    from erp_harness.hooks.commands.format_edited_command import FormatEditedCommand

    sys.exit(FormatEditedCommand().main(sys.argv[1:]))
