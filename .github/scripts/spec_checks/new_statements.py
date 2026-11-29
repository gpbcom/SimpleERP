from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from erp_ci.spec_checks.new_statements.commands.new_statements_command import NewStatementsCommand

    sys.exit(NewStatementsCommand().main(sys.argv[1:]))
