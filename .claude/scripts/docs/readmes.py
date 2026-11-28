#!/usr/bin/env python3
"""Check and draw the README of every folder of SimpleERP (TKT-29).

Every ``README.md`` of the repository, but the root one and those of ``docs/``, ``.claude/`` and ``.github/``, is
written in the shape of the root ``README.md`` and has, in this order of sections:

- ``Table of contents``;
- ``Overview``: what the folder is, and which specifications it delivers;
- ``Business logic``: the rules it enforces, in business terms;
- ``How it works``: the technical mechanism, step by step, with at least one Mermaid diagram;
- ``Code graph``: the graphify graph of the folder's code, ``.graphify/graph.svg``, drawn by this script;
- ``Structure``: the tree of the folder, in a fenced block, one line per entry.

A folder whose graph would be empty (no code yet, or only code graphify draws no symbol of, such as Terraform) says
why in its ``Code graph`` section, on a line starting ``> No code graph:``, instead of the image.

Commands:

- ``folders`` prints every folder that has such a README.
- ``graph [--folder <path>]...`` draws the graph of each folder (every folder without ``--folder``), with the pinned
  graphify, from the folder's code without its tests: ``<folder>/.graphify/graph.svg`` and ``GRAPH_REPORT.md``. The
  SVG carries the digest of the sources it was drawn from.
- ``check [--folder <path>]...`` prints one line per problem (a missing section or diagram, a missing or stale graph)
  and exits 1 when there is one. It never runs graphify: a graph is stale when the digest of its folder's sources
  differs from the one it carries.

The work is ``ReadmesCommand`` of ``erp_harness.docs``.
"""

from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from erp_harness.docs.commands.readmes_command import ReadmesCommand

    sys.exit(ReadmesCommand().main(sys.argv[1:]))
