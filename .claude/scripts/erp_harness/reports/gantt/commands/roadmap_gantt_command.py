from __future__ import annotations

# Standard library imports
import argparse
import json
import re
import sys
from logging import Logger, getLogger
from typing import ClassVar, List, Optional, Tuple

# First-party imports
from erp_harness.commands.harness_command import HarnessCommand
from erp_harness.reports.gantt.calibration.agent_calibrator import AgentCalibrator
from erp_harness.reports.gantt.models.exceptions import SERoadmapError, SERoadmapPhaseError
from erp_harness.reports.gantt.pilots.pilot_finder import PilotFinder
from erp_harness.reports.gantt.plan.plan_page import PlanPage
from erp_harness.reports.gantt.roadmap.roadmap_paths import RoadmapPaths


class RoadmapGanttCommand(HarnessCommand):
    """The command ``roadmap_gantt.py build|check|calibrate|pilots``: the parallel plan of the roadmap.

    Attributes:
        DESCRIPTION (str): What the command's help says it does.
        COMMANDS (Tuple[str, ...]): The four subcommands.
        PHASE (re.Pattern[str]): A phase as the command line writes it, ``P0``.
        paths (RoadmapPaths): Where the roadmap and its outputs are.
        logger (Logger): Logger instance.

    Notes:
        - ``build`` writes the two outputs, ``check`` prints one line per stale output and exits 1, ``calibrate``
          sets the agent hours of each size from a finished phase and ``pilots`` lists the pilot tickets of a phase.
        - **A failure the roadmap explains (a missing page, a phase mistyped) is printed on stderr and exits 1**, as
          the command always did.
    """

    DESCRIPTION: ClassVar[str] = (
        "Build the parallel plan of the roadmap: which tickets can run at the same time, and their Gantt charts."
    )
    COMMANDS: ClassVar[Tuple[str, ...]] = ("build", "check", "calibrate", "pilots")
    PHASE: ClassVar[re.Pattern[str]] = re.compile(r"P(\d+)")

    def __init__(self, paths: Optional[RoadmapPaths] = None, logger: Optional[Logger] = None) -> None:
        """Create the command.

        Args:
            paths (Optional[RoadmapPaths]): Where the roadmap is. Defaults to the environment's repository.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger if logger else getLogger(__name__))
        self.paths = paths if paths else RoadmapPaths()

    ############################
    # Internal Helpers Methods #
    ############################

    def _phase_option(self, text: str) -> int:
        """Read a phase option: ``P0``, ``P1`` and so on.

        Args:
            text (str): The option's value.

        Returns:
            int: The phase number.

        Raises:
            SERoadmapPhaseError: When the text is no phase.
        """
        match = self.PHASE.fullmatch(text or "")
        if not match:
            self.logger.info("Refused the phase %r.", text)
            raise SERoadmapPhaseError(f"Unknown phase {text!r}: use P0, P1 ...")
        return int(match.group(1))

    def _calibrate(self, arguments: argparse.Namespace) -> int:
        """Print the calibration from a phase, and write it with ``--write``.

        Args:
            arguments (argparse.Namespace): The parsed command line.

        Returns:
            int: 0.
        """
        calibrator = AgentCalibrator(self.paths)
        found = calibrator.calibration(self._phase_option(arguments.from_phase))
        print(calibrator.table(found))
        if arguments.write:
            calibrator.write(found)
            print(
                f"wrote {self.paths.graph.relative_to(self.paths.root)}: "
                "run python3 .claude/scripts/reports/roadmap_gantt.py build"
            )
        return 0

    def _pilots(self, arguments: argparse.Namespace) -> int:
        """Print the pilots of a phase.

        Args:
            arguments (argparse.Namespace): The parsed command line.

        Returns:
            int: 0.
        """
        finder = PilotFinder(self.paths)
        number = self._phase_option(arguments.phase)
        listed = finder.pilots(number)
        print(json.dumps(listed, ensure_ascii=False) if arguments.json else finder.pilots_text(number, listed))
        return 0

    def _outputs(self, command: str) -> int:
        """Build the outputs, or print the ones that are stale.

        Args:
            command (str): ``build`` or ``check``.

        Returns:
            int: 0, or 1 when ``check`` finds a stale output.
        """
        page = PlanPage(self.paths)
        if command == "build":
            page.build()
            return 0
        stale = list(page.stale())
        for path in stale:
            print(
                f"{path.relative_to(self.paths.root)}: out of date, "
                "run python3 .claude/scripts/reports/roadmap_gantt.py build"
            )
        return 1 if stale else 0

    ############################
    # Publicly Exposed Methods #
    ############################

    def handle(self, argv: List[str]) -> int:
        """Run one subcommand.

        Args:
            argv (List[str]): ``build``, ``check``, ``calibrate --from-phase P0 [--write]`` or ``pilots --phase P1
                [--json]``.

        Returns:
            int: The exit code: 0 when all is well, 1 for a stale output or a failure the roadmap explains.
        """
        parser = argparse.ArgumentParser(description=self.DESCRIPTION)
        parser.add_argument("command", choices=list(self.COMMANDS))
        parser.add_argument("--from-phase", default="")
        parser.add_argument("--phase", default="")
        parser.add_argument("--write", action="store_true")
        parser.add_argument("--json", action="store_true")
        arguments = parser.parse_args(argv)
        try:
            if arguments.command == "calibrate":
                return self._calibrate(arguments)
            if arguments.command == "pilots":
                return self._pilots(arguments)
            return self._outputs(arguments.command)
        except SERoadmapError as error:
            print(str(error), file=sys.stderr)
            return 1
