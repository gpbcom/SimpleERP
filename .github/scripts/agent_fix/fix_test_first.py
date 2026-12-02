from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from erp_ci.agent_fix.fix_test_first.commands.fix_test_first_command import FixTestFirstCommand

    sys.exit(FixTestFirstCommand().main(sys.argv[1:]))
