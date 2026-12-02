from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from erp_ci.agent_fix.product_ticket.commands.product_ticket_command import ProductTicketCommand

    sys.exit(ProductTicketCommand().main(sys.argv[1:]))
