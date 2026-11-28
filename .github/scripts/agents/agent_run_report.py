"""Report how an agent run of the CI stopped, from its execution file (BR-F25-30, BR-F25-11, D437).

Usage:
    python3 .github/scripts/agents/agent_run_report.py run --outcome <outcome> --execution-file <path> --max-turns <n>
    python3 .github/scripts/agents/agent_run_report.py verdict --result <result> --stop-reason <reason> --max-turns <n>

``run`` reads the last ``result`` element of the execution file and reads only its ``subtype``, ``num_turns`` and
``total_cost_usd``. It never prints, logs or writes the text of a message. It appends ``stop_reason``, ``turns`` and
``cost_usd`` to ``GITHUB_OUTPUT``, and one line to ``GITHUB_STEP_SUMMARY`` with the runner's name and environment.
The stop reasons are ``completed``, ``turn_limit``, ``budget``, ``error`` and ``timeout``. A missing or malformed file
gives ``timeout`` when the step was cancelled and ``error`` otherwise, never a traceback.

``verdict`` prints ``::error::`` and exits 1 when the run stopped on its timeout, its turns, its budget or an error.
The work is ``AgentRunReportCommand`` of ``erp_ci.agents``.
"""

from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from erp_ci.agents.commands.agent_run_report_command import AgentRunReportCommand

    sys.exit(AgentRunReportCommand().main(sys.argv[1:]))
