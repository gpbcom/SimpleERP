"""Check one ``TICKET.md`` against its template and the specifications (TKT-2, TKT-21).

The title and status, the sections of the template in order, the Roadmap lines and their phase page, every
specification ID (each the ID of a page of ``docs/specs/``), every relative link and anchor, the technical, screen and
budget links, the Given, when, then of each acceptance criterion, and no placeholder or em dash left.

Usage, from the repository root: ``python3 .claude/skills/ticket/scripts/check_ticket.py <ID> [--root <repo root>]``
prints nothing and exits 0 for a valid ticket, prints each problem and exits 1 otherwise, and exits 2 on wrong
arguments. The work is ``CheckTicketCommand`` of ``erp_harness.tickets``.
"""

from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
    from erp_harness.tickets.commands.check_ticket_command import CheckTicketCommand

    sys.exit(CheckTicketCommand().main(sys.argv[1:]))
