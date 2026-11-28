from __future__ import annotations

# Standard library imports
import json
from logging import Logger, getLogger
from typing import Dict, List, Optional, Tuple, cast

# First-party imports
from erp_harness.reports.gantt.models.exceptions import SERoadmapMissingError
from erp_harness.reports.gantt.models.field_wait import FieldWait
from erp_harness.reports.gantt.models.graph_hours import GraphHours
from erp_harness.reports.gantt.models.ticket_node import TicketNode
from erp_harness.reports.gantt.roadmap.roadmap_pages import RoadmapPages
from erp_harness.reports.gantt.roadmap.roadmap_paths import RoadmapPaths


class RoadmapGraph:
    """The ticket graph of the roadmap, ``gantt/ticket-graph.json``, and its typed readings.

    Attributes:
        paths (RoadmapPaths): Where the roadmap is.
        pages (RoadmapPages): The phase pages.
        logger (Logger): Logger instance.

    Notes:
        - ``load`` returns the JSON as it is, since a caller that writes it back keeps its layout and its values:
          the typed readings (``nodes``, ``hours``, ``lanes``) never change a number's type.
    """

    def __init__(
        self,
        paths: Optional[RoadmapPaths] = None,
        pages: Optional[RoadmapPages] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the reader of the graph.

        Args:
            paths (Optional[RoadmapPaths]): Where the roadmap is. Defaults to the environment's repository.
            pages (Optional[RoadmapPages]): The phase pages.
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)
        self.paths = paths if paths else RoadmapPaths()
        self.pages = pages if pages else RoadmapPages(self.paths)

    ############################
    # Publicly Exposed Methods #
    ############################

    def require(self) -> None:
        """Stop with what is missing when the roadmap has no phase page or no ticket graph yet.

        Raises:
            SERoadmapMissingError: When there is no phase page, or no ticket graph.
        """
        if not self.pages.phase_pages():
            self.logger.info("The roadmap has no phase page in %s.", self.paths.roadmap)
            raise SERoadmapMissingError(
                f"No phase page in {self.paths.ROADMAP_PATH}/ yet (NN-pK-<slug>.md, such as 01-p0-foundations.md): "
                "write the roadmap first."
            )
        if not self.paths.graph.is_file():
            self.logger.info("The roadmap has no ticket graph at %s.", self.paths.graph)
            raise SERoadmapMissingError(
                f"{self.paths.ROADMAP_PATH}/gantt/ticket-graph.json is missing: write the ticket graph first."
            )

    def load(self) -> Dict[str, object]:
        """Return the ticket graph as the JSON file holds it.

        Returns:
            Dict[str, object]: The graph.

        Raises:
            SERoadmapMissingError: When the roadmap has no phase page or no ticket graph yet.
        """
        self.require()
        graph: Dict[str, object] = json.loads(self.paths.graph.read_text(encoding="utf-8"))
        return graph

    def raw_tickets(self, graph: Dict[str, object]) -> Dict[str, Dict[str, object]]:
        """Return the tickets of a graph as the JSON holds them.

        Args:
            graph (Dict[str, object]): The graph, as ``load`` returns it.

        Returns:
            Dict[str, Dict[str, object]]: Each ticket's JSON object, by ID.
        """
        return cast(Dict[str, Dict[str, object]], graph["tickets"])

    def nodes(self, graph: Dict[str, object]) -> Dict[str, TicketNode]:
        """Return the tickets of a graph as typed nodes.

        Args:
            graph (Dict[str, object]): The graph, as ``load`` returns it.

        Returns:
            Dict[str, TicketNode]: Each ticket's node, by ID, in the graph's order.
        """
        found: Dict[str, TicketNode] = {}
        for ticket, info in self.raw_tickets(graph).items():
            field = cast(Optional[Dict[str, str]], info.get("field")) if "field" in info else None
            found[ticket] = TicketNode(
                size=cast(str, info["size"]),
                deps=cast(List[str], info["deps"]),
                external=cast(List[str], info["external"]) if "external" in info else [],
                area=str(info.get("area", "")),
                field=FieldWait(field["after"], field["start"], field["end"]) if field else None,
            )
        return found

    def hours(self, graph: Dict[str, object]) -> GraphHours:
        """Return the hours per size of a graph.

        Args:
            graph (Dict[str, object]): The graph, as ``load`` returns it.

        Returns:
            GraphHours: The agent hours, the review hours and the hours of a working day.
        """
        raw = cast(Dict[str, object], graph["hours"])
        return GraphHours(
            agent=cast(Dict[str, float], raw["agent"]),
            human=cast(Dict[str, float], raw["human"]),
            per_day=cast(float, raw["per_day"]),
        )

    def lanes(self, graph: Dict[str, object]) -> List[Tuple[str, int, float]]:
        """Return the scenarios of a graph: their name, their lanes and their review factor.

        Args:
            graph (Dict[str, object]): The graph, as ``load`` returns it.

        Returns:
            List[Tuple[str, int, float]]: One triple per scenario.
        """
        return [(cast(str, n), cast(int, k), cast(float, f)) for n, k, f in cast(List[List[object]], graph["lanes"])]

    def external_items(self, graph: Dict[str, object]) -> Dict[str, List[List[str]]]:
        """Return the external items of a graph, by group.

        Args:
            graph (Dict[str, object]): The graph, as ``load`` returns it.

        Returns:
            Dict[str, List[List[str]]]: Each group's items, each ``[id, date, name, link, end?]``.
        """
        return cast(Dict[str, List[List[str]]], graph.get("external_items", {}))
