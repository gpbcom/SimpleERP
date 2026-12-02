from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from erp_ci.bugs.reproduction_record.commands.reproduction_record_command import ReproductionRecordCommand

    sys.exit(ReproductionRecordCommand().main(sys.argv[1:]))
