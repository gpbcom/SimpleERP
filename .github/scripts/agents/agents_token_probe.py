from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from erp_ci.agents.commands.agents_token_probe_command import AgentsTokenProbeCommand

    sys.exit(AgentsTokenProbeCommand().main(sys.argv[1:]))
