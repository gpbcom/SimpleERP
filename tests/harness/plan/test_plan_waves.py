from __future__ import annotations

import copy
from typing import List

import pytest

from erp_harness.models.json_types import JsonTypes
from erp_harness.plans.models.exceptions import SEPlanError
from erp_harness.plans.writing.plan_waves import PlanWaves


def a_task(task_id: str, depends_on: List[str], files: List[str]) -> JsonTypes.Object:
    return {"id": task_id, "agent": "implementer", "depends_on": list(depends_on), "files": list(files), "brief": "B."}


class TestPlanWaves:
    def waves_of(self, tasks: List[JsonTypes.Object]) -> List[List[JsonTypes.Value]]:
        graph, _ = PlanWaves().compute(tasks)
        return [[task["id"], task["wave"]] for task in graph]

    def test_a_task_comes_one_wave_after_its_latest_dependency(self) -> None:
        tasks = [
            a_task("K03", ["K01", "K02"], ["c.py"]),
            a_task("K02", ["K01"], ["b.py"]),
            a_task("K01", [], ["a.py"]),
        ]
        assert self.waves_of(tasks) == [["K01", 1], ["K02", 2], ["K03", 3]]

    def test_two_tasks_of_one_wave_never_share_a_file(self) -> None:
        tasks = [a_task("K01", [], ["a.py"]), a_task("K02", [], ["a.py", "b.py"]), a_task("K03", ["K02"], ["c.py"])]
        graph, notes = PlanWaves().compute(tasks)
        assert [[task["id"], task["wave"]] for task in graph] == [["K01", 1], ["K02", 2], ["K03", 3]]
        assert notes == ["K02 shares a.py with K01: moved to wave 2."]

    def test_a_dependency_on_no_task_of_the_graph_is_dropped_and_noted(self) -> None:
        graph, notes = PlanWaves().compute([a_task("K01", ["K09", "K01"], ["a.py"])])
        assert graph[0]["depends_on"] == []
        assert graph[0]["wave"] == 1
        assert notes == ["K01: unknown dependencies dropped."]

    def test_a_dependency_cycle_is_refused(self) -> None:
        tasks = [a_task("K01", ["K02"], ["a.py"]), a_task("K02", ["K01"], ["b.py"])]
        with pytest.raises(SEPlanError, match="dependency cycle"):
            PlanWaves().compute(tasks)

    def test_the_tasks_given_are_not_changed_and_every_field_is_kept(self) -> None:
        tasks = [a_task("K02", ["K01", "K07"], ["b.py"]), a_task("K01", [], ["a.py"])]
        given = copy.deepcopy(tasks)
        graph, _ = PlanWaves().compute(tasks)
        assert tasks == given
        assert graph[1] == {**given[0], "depends_on": ["K01"], "wave": 2}
