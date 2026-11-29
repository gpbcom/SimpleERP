from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from erp_ci.runs.commands.run_checkpoint_command import RunCheckpointCommand

    sys.exit(RunCheckpointCommand().main(sys.argv[1:]))
