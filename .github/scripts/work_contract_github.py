from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from erp_ci.contracts.commands.work_contract_github_command import WorkContractGithubCommand

    sys.exit(WorkContractGithubCommand().main(sys.argv[1:]))
