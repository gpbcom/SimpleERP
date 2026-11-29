from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from erp_ci.spec_checks.tool_checks.commands.tool_checks_command import ToolChecksCommand

    sys.exit(ToolChecksCommand().main(sys.argv[1:]))
