from __future__ import annotations

# Standard library imports
from typing import List

from erp_harness.models.json_types import JsonTypes
from tests.harness.work_contract.build.helpers import a_task, build, by_id, sample_ticket, tasks_of


class TestContractBuildBug:
    def graph(self) -> List[JsonTypes.Object]:
        return [
            a_task("K01", "implementer", ["src/a.py"], done_when="pytest src"),
            a_task("K02", "frontend-implementer", ["frontend/view.vue"], done_when="pnpm test"),
            a_task("K03", "test-writer", ["tests/a_test.py"], done_when="pytest tests"),
            a_task("K04", "test-writer", ["tests/b_test.py"], done_when="pytest tests/b"),
        ]

    def test_the_first_test_engineer_task_is_moved_first_with_a_failing_test(self) -> None:
        contract = build(graph=self.graph(), ticket=sample_ticket(kind="bug"))
        assert next(task["id"] for task in tasks_of(contract)) == "K03"
        assert by_id(contract, "K03")["failing_test"] is True
        assert by_id(contract, "K04")["failing_test"] is False

    def test_every_backend_and_frontend_task_depends_on_it(self) -> None:
        contract = build(graph=self.graph(), ticket=sample_ticket(kind="bug"))
        assert "K03" in list(by_id(contract, "K01")["depends_on"])  # type: ignore[call-overload]
        assert "K03" in list(by_id(contract, "K02")["depends_on"])  # type: ignore[call-overload]

    def test_its_check_comes_first_in_the_required_checks(self) -> None:
        contract = build(graph=self.graph(), ticket=sample_ticket(kind="bug"))
        assert next(iter(contract["required_checks"])) == "pytest tests"  # type: ignore[call-overload]

    def test_a_feature_keeps_the_order_and_has_no_failing_test(self) -> None:
        contract = build(graph=self.graph(), ticket=sample_ticket(kind="feature"))
        assert next(task["id"] for task in tasks_of(contract)) == "K01"
        assert all(task["failing_test"] is False for task in tasks_of(contract))
