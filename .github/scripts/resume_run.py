from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from erp_ci.runs.commands.resume_run_command import ResumeRunCommand

    sys.exit(ResumeRunCommand().main(sys.argv[1:]))
