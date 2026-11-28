from __future__ import annotations

# Standard library imports
from typing import Dict, List, Optional

# Third-party imports
import pytest

# First-party imports
from erp_harness.contracts.contract_builder import ContractBuilder
from erp_harness.contracts.models.exceptions import SEContractRefusedError
from tests.harness.work_contract.build.helpers import ROLES, build, sample_ticket


class TestContractBuildRefusals:
    def test_a_ticket_awaiting_maintainer_approval_is_refused(self) -> None:
        ticket = sample_ticket(labels=["ticket", "needs-maintainer-approval"])
        with pytest.raises(SEContractRefusedError):
            build(ticket=ticket)

    @pytest.mark.parametrize(
        "note",
        [None, {}, {"pages": [], "files": []}, {"pages": []}, {"files": []}],
    )
    def test_a_missing_or_empty_study_note_is_refused(self, note: Optional[Dict[str, List[str]]]) -> None:
        with pytest.raises(SEContractRefusedError):
            ContractBuilder().build(
                graph=[],
                ticket=sample_ticket(),
                study_note=note,
                roles=ROLES,
                starting_commit="abc",
                owner="alice",
            )

    def test_an_agent_missing_from_the_roles_is_refused_and_named(self) -> None:
        roles = {agent: role for agent, role in ROLES.items() if agent != "frontend-implementer"}
        with pytest.raises(SEContractRefusedError, match="frontend-implementer"):
            build(roles=roles)

    @pytest.mark.parametrize("commit", ["", "   "])
    def test_an_empty_starting_commit_is_refused(self, commit: str) -> None:
        with pytest.raises(SEContractRefusedError):
            build(starting_commit=commit)
