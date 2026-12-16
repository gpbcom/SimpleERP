from __future__ import annotations

# Standard library imports
import json
import re
from pathlib import Path
from typing import Dict, Set

# Third-party imports
import pytest

# First-party imports
from erp_harness.layout.paths.mergeable_files import MergeableFiles
from erp_harness.models.json_types import JsonTypes
from erp_harness.reports.gantt.areas.area_resolver import AreaResolver
from erp_harness.reports.gantt.roadmap.roadmap_paths import RoadmapPaths
from erp_harness.tickets.start.start_rule import StartRule

ROOT = Path(__file__).resolve().parents[4]
PHASES = ROOT / "docs/specs/00-vision/roadmap/phases"
SERVICE = "backend/devops/src/erp_devops/service"
REACHED = {"backend/devops", "backend/platform"}


class TestStartRuleRoadmapAreas:
    """Tests of the areas of the real ticket graph, and of those a model change adds to them (TKT-16)."""

    def _tickets(self) -> Dict[str, JsonTypes.Object]:
        """Return the tickets of the roadmap's graph.

        Returns:
            Dict[str, JsonTypes.Object]: Each ticket, by ID.
        """
        tickets: Dict[str, JsonTypes.Object] = json.loads(
            (PHASES / "gantt/ticket-graph.json").read_text(encoding="utf-8")
        )["tickets"]
        return tickets

    def test_each_area_names_the_folders_of_the_roadmap(self) -> None:
        """Check that a ticket's paths in the graph stand in the folders its phase page names, no more and no fewer.

        Notes:
            - The rows that name T1.37, which moved the services, still name the folders of both layouts: they are done.
            - A folder whose only file the ticket changes is mergeable, such as ``infra/compose``, stands in the phase
              page and not in the graph, which names no mergeable file.
        """
        resolver, tickets = AreaResolver(RoadmapPaths(ROOT)), self._tickets()
        known = resolver.known_folders(tickets)
        wrong = {}
        for page in sorted(PHASES.glob("[0-9]*.md")):
            for line in page.read_text(encoding="utf-8").splitlines():
                row = re.match(r'\| <a id="t\d+-\d+"></a>(T\d+\.\d+) ', line)
                if row and row[1] in tickets and "T1.37" not in line:
                    where = resolver.areas(re.split(r"(?<!\\)\|", line)[3], known)
                    area = resolver.areas(str(tickets[row[1]]["area"]), known)
                    if area - where or where - area - {"infra/compose"}:
                        wrong[row[1]] = where ^ area
        assert wrong == {}

    def test_no_area_names_a_mergeable_file(self) -> None:
        """Check that no area holds a file two tickets may both change, which would keep the second one waiting."""
        mergeable, areas = MergeableFiles(), {ticket: str(info["area"]) for ticket, info in self._tickets().items()}
        named = {ticket: [p for p in area.split(", ") if mergeable.is_mergeable(p)] for ticket, area in areas.items()}
        assert {ticket: paths for ticket, paths in named.items() if paths} == {}

    def test_an_area_naming_a_path_of_a_package_is_read_as_its_paths(self) -> None:
        """Check that no item of such an area sends the whole text back to the layout folders."""
        resolver = AreaResolver(RoadmapPaths(ROOT))
        areas = {ticket: str(info["area"]) for ticket, info in self._tickets().items() if "/src/" in str(info["area"])}
        assert areas
        for ticket, area in areas.items():
            assert resolver.precise_areas(area, {}) == set(area.split(", ")), ticket

    @pytest.mark.parametrize(
        ("area", "expected"),
        [
            ("backend/models", {"backend/models", *REACHED}),
            (f"{SERVICE}/roadmap", {f"{SERVICE}/roadmap", "backend/platform"}),
            ("backend/devops", {"backend/devops", "backend/platform"}),
        ],
        ids=["no-path-of-an-importer", "a-path-of-an-importer", "a-whole-importer"],
    )
    def test_an_importer_the_ticket_names_paths_of_is_locked_at_those_paths(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, area: str, expected: Set[str]
    ) -> None:
        """Check that a model change locks an importing package whole only when the ticket's area names nothing in it.

        Args:
            tmp_path (Path): The main checkout.
            monkeypatch (pytest.MonkeyPatch): Sets the packages the model change reaches.
            area (str): The area of the ticket in the graph.
            expected (Set[str]): The areas locked.
        """
        rule = StartRule()
        monkeypatch.setattr(rule.plans, "plan_files", lambda main, ticket: set())
        monkeypatch.setattr(rule.model_areas, "areas_of", lambda files, root: set(REACHED))
        assert rule.areas_of(tmp_path, {"T9.01": {"area": area}}, "T9.01") == expected
