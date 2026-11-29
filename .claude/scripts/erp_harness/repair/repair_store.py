from __future__ import annotations

# Standard library imports
import json
from logging import Logger, getLogger
from pathlib import Path
from typing import Dict, Optional

# First-party imports
from erp_harness.repair.models.exceptions import SERepairError
from erp_harness.verification.records.verification_records import VerificationRecords
from erp_harness.verification.storage.verification_store import VerificationStore


class RepairStore:
    """The repair state of a ticket and its blockers, in the git common directory (UC-F25-35).

    Attributes:
        store (VerificationStore): The verification records, which give the ticket's folder.
        records (VerificationRecords): The audit events.
        logger (Logger): Logger instance.

    Notes:
        The state lives in ``<git common dir>/erp/<ticket>/repairs.json`` and the escalations in ``blockers.json``
        beside it. Verification records are only read: the repaired commit is verified by ``verification.py``.
    """

    def __init__(
        self,
        store: Optional[VerificationStore] = None,
        records: Optional[VerificationRecords] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the store.

        Args:
            store (Optional[VerificationStore]): The verification records. Defaults to a new one.
            records (Optional[VerificationRecords]): The audit events. Defaults to a new one.
            logger (Optional[Logger]): Logger instance.
        """
        self.store = store if store else VerificationStore()
        self.records = records if records else VerificationRecords()
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def ticket_folder(self, top: Path, ticket: str) -> Path:
        """Return the folder of the ticket in the git common directory.

        Args:
            top (Path): A checkout of the repository.
            ticket (str): The ticket ID.

        Returns:
            Path: The folder.
        """
        return self.store.store_dir(top, ticket).parent

    def load_json(self, path: Path, default: Dict[str, object]) -> Dict[str, object]:
        """Read a JSON object, or return a default when the file does not exist.

        Args:
            path (Path): The file.
            default (Dict[str, object]): What to return when there is no file.

        Returns:
            Dict[str, object]: The object.
        """
        if not path.is_file():
            return default
        loaded: Dict[str, object] = json.loads(path.read_text(encoding="utf-8"))
        return loaded

    def save_json(self, path: Path, data: object) -> None:
        """Write JSON to a path, replacing the file as a whole.

        Args:
            path (Path): The file.
            data (object): The JSON value.
        """
        path.parent.mkdir(parents=True, exist_ok=True)
        temporary = path.with_name(path.name + ".tmp")
        temporary.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        temporary.replace(path)

    def load_state(self, top: Path, ticket: str) -> Dict[str, object]:
        """Return the repair state of a ticket, empty when no cycle was opened.

        Args:
            top (Path): A checkout of the repository.
            ticket (str): The ticket ID.

        Returns:
            Dict[str, object]: The state.
        """
        empty: Dict[str, object] = {
            "ticket": ticket,
            "cycle": 0,
            "contract_version": None,
            "file_ownership": {},
            "cycles": [],
            "events": [],
        }
        return self.load_json(self.ticket_folder(top, ticket) / "repairs.json", empty)

    def save_state(self, top: Path, state: Dict[str, object]) -> None:
        """Write the repair state of its ticket.

        Args:
            top (Path): A checkout of the repository.
            state (Dict[str, object]): The state.
        """
        self.save_json(self.ticket_folder(top, str(state["ticket"])) / "repairs.json", state)

    def add_event(self, state: Dict[str, object], role: str, event: str, detail: str) -> None:
        """Add one audit event to the state (UC-F25-35).

        Args:
            state (Dict[str, object]): The state.
            role (str): The role that acted.
            event (str): The event.
            detail (str): What happened.
        """
        state["events"] = [
            *self.records.items_of(state, "events"),
            {"event": event, "role": str(role), "at": self.records.now(), "detail": detail},
        ]

    def current_cycle(self, state: Dict[str, object]) -> Dict[str, object]:
        """Return the latest cycle of the state, or refuse when none was opened.

        Args:
            state (Dict[str, object]): The state.

        Returns:
            Dict[str, object]: The cycle.

        Raises:
            SERepairError: When no cycle is open.
        """
        cycles = self.records.items_of(state, "cycles")
        if not cycles:
            self.logger.info("No repair cycle is open for this ticket.")
            raise SERepairError("No repair cycle is open for this ticket.")
        return cycles[-1]
