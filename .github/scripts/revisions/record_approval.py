from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from erp_ci.revisions.record_approval.commands.record_approval_command import RecordApprovalCommand

    sys.exit(RecordApprovalCommand().main(sys.argv[1:]))
