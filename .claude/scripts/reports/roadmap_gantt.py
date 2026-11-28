#!/usr/bin/env python3
"""Build the parallel plan of the roadmap: which tickets can run at the same time, and their Gantt charts.

Usage, from the repository root:
    python3 .claude/scripts/reports/roadmap_gantt.py build
    python3 .claude/scripts/reports/roadmap_gantt.py check
    python3 .claude/scripts/reports/roadmap_gantt.py calibrate --from-phase P0 [--write]
    python3 .claude/scripts/reports/roadmap_gantt.py pilots --phase P1 [--json]

Inputs:
- the phase pages ``docs/specs/00-vision/roadmap/phases/NN-pK-<slug>.md`` (found by the glob ``[0-9][0-9]-p*.md``,
  whatever their number), titled ``# 🛣️ P0: Foundations``, with their epic, sprint and ticket rows;
- the phases' dates, read from the Mermaid gantt of ``phases/README.md``
  (``P0 Foundations :p0, 2026-12-07, 2027-01-29``);
- ``phases/gantt/ticket-graph.json``: for each ticket, the tickets it needs (``deps``), the external items its
  acceptance needs (a partner, a real company, a certification), its areas, its size, and whether it only exists once
  an external item has happened (``field``); the external items with their dates; the hours per size; the scenarios
  (lanes, review factor);
- the tickets merged on ``develop``: those whose ``docs/tickets/<ID>/EXPLAIN.md`` is committed there (TKT-14), and the
  ``PROGRESS.md`` timings of those tickets (agent minutes and tokens).

The schedule starts on the day of the last merged ticket. Each scenario runs K lanes: a ticket starts when every ticket
it needs is merged and no open ticket shares one of its areas, holds its lane until it is merged, and one person
approves and reviews the tickets one after another. The ticket with the most work after it goes first.

``build`` writes ``phases/gantt/parallel-plan.html`` (interactive Gantt charts, from the template next to this script)
and the text between the ``<!-- gantt:plan -->`` markers of ``phases/parallel-plan.md`` (the page is created when it
does not exist). ``check`` prints one line per stale output and exits 1, or prints nothing.

``calibrate`` sets the agent hours of each size (``hours.agent`` of the graph) from the agent time measured on the
merged tickets of a phase (``Time with agents working`` of their ``PROGRESS.md``): a size with at least
``CALIBRATION_MIN_TICKETS`` tickets measured takes their median, which an outlier does not move; a size with fewer
keeps its estimate times the phase's ratio of measured to estimated hours. ``--write`` writes the hours and the
calibration (``hours.calibration``) into the graph; run ``build`` after it. Without ``--write``, it prints the table.

``pilots`` lists the pilot tickets of a phase (TKT-20): for each kind of area that no earlier phase has (a service
image, a front end, Compose, Helm, Terraform...), the ticket of the phase of that kind that can start first. They run
before the rest of the phase, so that the harness gaps of a new kind are met and fixed on one ticket, not on all. A
kind is left out once a ticket of the phase of that kind is merged. It prints one line per pilot (``--json``: the
list), and ``no pilot left`` when every new kind is rehearsed.

``ERP_REPOSITORY`` names another repository to read the roadmap and the tickets from (the tests use it).
"""

from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from erp_harness.reports.gantt.commands.roadmap_gantt_command import RoadmapGanttCommand

    sys.exit(RoadmapGanttCommand().main(sys.argv[1:]))
