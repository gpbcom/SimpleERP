#!/usr/bin/env python3
"""Keep the specification references of a ticket's documents (TKT-2).

``TICKET.md``, ``PLAN.md`` and ``PROGRESS.md`` always refer to the specification: ``sync`` copies the specification
links of ``TICKET.md`` into a generated 📚 Specifications section of ``PLAN.md`` and ``PROGRESS.md``, and ``check``
names every link that does not resolve and every section that is missing or out of date.

Usage, from the repository root: ``python3 .claude/scripts/tickets/ticket_refs.py sync|check --ticket <ID>`` prints
nothing and exits 0 when all is well, prints each problem and exits 1 otherwise. The work is ``TicketRefsCommand`` of
``erp_harness.tickets``.
"""

from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from erp_harness.tickets.commands.ticket_refs_command import TicketRefsCommand

    sys.exit(TicketRefsCommand().main(sys.argv[1:]))
