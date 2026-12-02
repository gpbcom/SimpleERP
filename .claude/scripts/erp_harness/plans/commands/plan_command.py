from __future__ import annotations

# Standard library imports
import argparse
import json
import re
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Tuple

# First-party imports
from erp_harness.commands.harness_command import HarnessCommand
from erp_harness.plans.models.exceptions import SEPlanError
from erp_harness.plans.rendering.plan_page import PlanPage
from erp_harness.plans.rendering.plan_reader import PlanReader


class PlanCommand(HarnessCommand):
    """The command ``plan.py render|check|outline|task --ticket <ID> [--id K07]``: the task graph of a plan (TKT-3).

    Usage, from the repository root: ``python3 .claude/scripts/tickets/plan.py render --ticket T1.07`` writes the
    readable view of ``docs/tickets/<ID>/PLAN.md`` from its json block and folds the block; ``check`` prints a problem
    and exits 1 when the view is out of date; ``outline`` prints the graph as JSON without the briefs, done-whens and
    interfaces; ``task --id K07`` prints the brief and done-when of one task. A plan that cannot be read prints its
    problem and exits 1, and wrong arguments exit 2. The work is ``PlanPage`` and ``PlanReader`` of
    ``erp_harness.plans``.

    Attributes:
        DESCRIPTION (str): The description ``--help`` prints.
        COMMANDS (Tuple[str, ...]): The sub-commands.
        TICKET_PATTERN (re.Pattern[str]): A ticket ID, such as ``T1.07``.
        OUTLINE_LEFT_OUT (Tuple[str, ...]): The fields ``outline`` leaves out: the long texts the run gate never reads.
        root (Path): The root of the repository whose plans are read.
        reader (PlanReader): Reads the task graph.
        page (PlanPage): Renders the page.
        logger (Logger): Logger instance.

    Notes:
        - ``render`` writes the page only when it changes, so that a plan already rendered keeps its file untouched.
        - **The outline travels through the run gate's one runner step (TKT-7), which a haiku agent must relay whole.**
          **A field of unbounded length left in it overflows the runner**: a pinned ``interface`` made T1.19's outline
          33 KB, 27.7 KB of it interfaces, and the gate ended without a result. The gate reads only ``id``,
          ``title``, ``agent``, ``files`` and ``wave``.
        - **The outline stays under the runner's 30,000-character limit (TKT-7)**: each task's ``files`` are grouped by
          folder (``{"src/a/": ["x.py", "y.py"]}``) and the JSON is compact. ``ticket-run.js`` expands them again.
        - A worker loses nothing: a task's interface is already inside its brief (``check_plan.py`` refuses a plan
          whose brief lacks it, LV-P0-03), and ``task`` prints that brief.
    """

    DESCRIPTION: ClassVar[str] = "Render the task graph of a PLAN.md for people."
    COMMANDS: ClassVar[Tuple[str, ...]] = ("render", "check", "outline", "task")
    TICKET_PATTERN: ClassVar[re.Pattern[str]] = re.compile(r"T\d{1,2}\.\d{2}")
    OUTLINE_LEFT_OUT: ClassVar[Tuple[str, ...]] = ("brief", "done_when", "interface")

    def __init__(self, root: Optional[Path] = None, logger: Optional[Logger] = None) -> None:
        """Create the command.

        Args:
            root (Optional[Path]): The root of the repository. Defaults to the one that holds the harness.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger if logger else getLogger(__name__))
        self.root = root if root else self.REPOSITORY
        self.reader = PlanReader()
        self.page = PlanPage(self.reader)

    ############################
    # Internal Helpers Methods #
    ############################

    def _parser(self) -> argparse.ArgumentParser:
        """Return the parser of the command line.

        Returns:
            argparse.ArgumentParser: The parser.
        """
        parser = argparse.ArgumentParser(description=self.DESCRIPTION)
        parser.add_argument("command", choices=self.COMMANDS)
        parser.add_argument("--ticket", required=True)
        parser.add_argument("--id", help="The task id, for the task command.")
        return parser

    def _group_files(self, files: List[object]) -> Dict[str, List[str]]:
        """Group file paths by folder, keeping the order of the files.

        Args:
            files (List[object]): The paths of a task.

        Returns:
            Dict[str, List[str]]: The file names by folder, the folder with its trailing slash and ``""`` for a file
            at the root.
        """
        grouped: Dict[str, List[str]] = {}
        for path in files:
            folder, separator, name = str(path).rpartition("/")
            grouped.setdefault(folder + separator, []).append(name)
        self.logger.debug("Grouped %d files into %d folders.", len(files), len(grouped))
        return grouped

    def _show(self, graph: List[Dict[str, object]], command: str, task_id: Optional[str]) -> int:
        """Print the outline of the graph, or the brief and done-when of one task.

        Args:
            graph (List[Dict[str, object]]): The tasks.
            command (str): ``outline`` or ``task``.
            task_id (Optional[str]): The task, for ``task``.

        Returns:
            int: 0 when printed, 1 for an unknown task.
        """
        if command == "outline":
            outline = [
                {key: value for key, value in task.items() if key not in self.OUTLINE_LEFT_OUT} for task in graph
            ]
            for entry in outline:
                files = entry.get("files")
                if isinstance(files, list):
                    entry["files"] = self._group_files(files)
            print(json.dumps(outline, ensure_ascii=False, separators=(",", ":")))
            return 0
        task = next((task for task in graph if task["id"] == task_id), None)
        if task is None:
            self.logger.info("Unknown task %r.", task_id)
            print(f"Unknown task: {task_id!r}. Known: {', '.join(str(t['id']) for t in graph)}.")
            return 1
        print(f"# {task['id']}: {task['title']}\n\n## Brief\n\n{task['brief']}\n\n## Done when\n\n{task['done_when']}")
        return 0

    ############################
    # Publicly Exposed Methods #
    ############################

    def handle(self, argv: List[str]) -> int:
        """Run ``render``, ``check``, ``outline`` or ``task`` on the ``PLAN.md`` of the ticket named.

        Args:
            argv (List[str]): ``render|check|outline|task --ticket <ID> [--id <task>]``.

        Returns:
            int: 0 when done, 1 when the plan cannot be read, its view is out of date or the task is unknown.
        """
        parser = self._parser()
        arguments = parser.parse_args(argv)
        if not self.TICKET_PATTERN.fullmatch(arguments.ticket):
            self.logger.info("Refused the ticket %r.", arguments.ticket)
            parser.error(f"Invalid ticket: {arguments.ticket!r}. Must look like T1.07.")
        if arguments.command == "task" and not arguments.id:
            self.logger.info("Refused the task command without --id.")
            parser.error("The task command needs --id, such as --id K07.")
        path = self.root / "docs" / "tickets" / arguments.ticket / "PLAN.md"
        relative = path.relative_to(self.root)
        try:
            text = path.read_text(encoding="utf-8")
            if arguments.command in ("outline", "task"):
                return self._show(self.reader.read_graph(text)[1], arguments.command, arguments.id)
            rendered = self.page.render(text)
        except (OSError, SEPlanError) as error:
            self.logger.info("The plan %s cannot be read (%s).", relative, type(error).__name__)
            print(f"{relative}: {error}")
            return 1
        if arguments.command == "check":
            if rendered != text:
                self.logger.info("The view of %s is out of date.", relative)
                print(f"{relative}: the readable view is out of date. Run plan.py render --ticket {arguments.ticket}.")
                return 1
            return 0
        if rendered != text:
            path.write_text(rendered, encoding="utf-8")
            self.logger.info("Rendered %s.", relative)
        return 0
