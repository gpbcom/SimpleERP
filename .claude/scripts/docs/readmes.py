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
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Dict, List, Optional, Tuple

ROOT = Path(__file__).resolve().parents[3]
GRAPHIFY = "graphifyy==0.9.122"
MATPLOTLIB = "matplotlib==3.10.7"
# spring_layout needs SciPy past 500 nodes, and NetworkX draws the layout: both pinned, so that a graph drawn twice is the same.
SCIPY = "scipy==1.18.1"
NETWORKX = "networkx==3.7"
GRAPH_FOLDER = ".graphify"
GRAPH_SVG = f"{GRAPH_FOLDER}/graph.svg"
GRAPH_REPORT = f"{GRAPH_FOLDER}/GRAPH_REPORT.md"
STAMP = re.compile(r"<!-- graphify sources sha256:([0-9a-f]{64}) nodes:(\d+) -->")
NO_GRAPH = "> No code graph:"
SECTIONS: Tuple[str, ...] = (
    "Table of contents",
    "Overview",
    "Business logic",
    "How it works",
    "Code graph",
    "Structure",
)
EXCLUDED_ROOTS: Tuple[str, ...] = ("docs/", ".claude/", ".github/")
# The extensions graphify reads as code (``graphify.detect.CODE_EXTENSIONS``) that SimpleERP holds.
CODE_SUFFIXES = (
    ".py",
    ".ts",
    ".tsx",
    ".js",
    ".mjs",
    ".cjs",
    ".vue",
    ".css",
    ".sh",
    ".sql",
    ".json",
    ".yaml",
    ".yml",
    ".tf",
    ".tfvars",
    ".hcl",
)
# Tests, generated files and locks are not the folder's code.
EXCLUDED_PARTS = {"tests", "e2e", "node_modules", "dist", GRAPH_FOLDER, "__snapshots__", "test-results"}
EXCLUDED_NAMES = {"pnpm-lock.yaml", "package-lock.json", "uv.lock", ".terraform.lock.hcl"}
MATPLOTLIBRC = "svg.hashsalt: simpleerp\nsvg.fonttype: none\n"
USAGE = "usage: readmes.py folders | graph [--folder <path>]... | check [--folder <path>]..."


def tracked(root: Path) -> List[str]:
    command = ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"]
    out = subprocess.run(command, cwd=root, capture_output=True, text=True, check=True).stdout
    return sorted(name for name in out.split("\0") if name)


def readme_folders(root: Path = ROOT) -> List[str]:
    """Return every folder whose README must follow the shape, relative to ``root``."""
    folders = []
    for name in tracked(root):
        if not name.endswith("/README.md") or name.startswith(EXCLUDED_ROOTS):
            continue
        if EXCLUDED_PARTS & set(name.split("/")[:-1]) or (root / name).is_symlink():
            continue
        folders.append(name.rsplit("/", 1)[0])
    return folders


def sources(folder: str, root: Path = ROOT, names: Optional[List[str]] = None) -> List[str]:
    """Return the code files of ``folder`` that graphify reads, its tests and generated files left out."""
    found = []
    for name in names if names is not None else tracked(root):
        if not name.startswith(f"{folder}/"):
            continue
        parts = name[len(folder) + 1 :].split("/")
        if EXCLUDED_PARTS & set(parts[:-1]) or parts[-1] in EXCLUDED_NAMES:
            continue
        if name.endswith(CODE_SUFFIXES) and (root / name).is_file():
            found.append(name)
    return found


def digest(folder: str, files: List[str], root: Path = ROOT) -> str:
    """Return the digest of the sources a graph is drawn from, with the graphify version that draws it."""
    hasher = hashlib.sha256(f"{GRAPHIFY}\n".encode())
    for name in files:
        hasher.update(f"{name[len(folder) + 1 :]}\0".encode())
        hasher.update(hashlib.sha256((root / name).read_bytes()).digest())
    return hasher.hexdigest()


def sections(text: str) -> List[Tuple[str, str]]:
    """Return the level-2 sections of a README as (title without its emoji, body)."""
    found: List[Tuple[str, str]] = []
    fenced = False
    title: Optional[str] = None
    body: List[str] = []
    for line in text.splitlines():
        if line.startswith("```"):
            fenced = not fenced
        if not fenced and line.startswith("## "):
            if title is not None:
                found.append((title, "\n".join(body)))
            title = re.sub(r"^[^A-Za-z]+", "", line[3:]).strip()
            body = []
        elif title is not None:
            body.append(line)
    if title is not None:
        found.append((title, "\n".join(body)))
    return found


def shape_problems(folder: str, text: str, has_graph: bool) -> List[str]:
    """Return what the README of ``folder`` lacks of the shape."""
    problems = []
    found = sections(text)
    titles = [title for title, _ in found]
    missing = [section for section in SECTIONS if section not in titles]
    for section in missing:
        problems.append(f"{folder}/README.md: no section '{section}'")
    present = [title for title in titles if title in SECTIONS]
    if not missing and present != [section for section in SECTIONS if section in present]:
        problems.append(f"{folder}/README.md: the sections are not in the order {', '.join(SECTIONS)}")
    bodies: Dict[str, str] = dict(found)
    if "```mermaid" not in bodies.get("How it works", ""):
        problems.append(f"{folder}/README.md: no Mermaid diagram in 'How it works'")
    graph = bodies.get("Code graph", "")
    if has_graph and f"]({GRAPH_SVG})" not in graph:
        problems.append(f"{folder}/README.md: 'Code graph' does not show {GRAPH_SVG}")
    if not has_graph and NO_GRAPH not in graph:
        problems.append(f"{folder}/README.md: its graph is empty, and 'Code graph' does not say why ('{NO_GRAPH} ...')")
    if not re.search(r"^```(text)?\s*$", bodies.get("Structure", ""), re.M):
        problems.append(f"{folder}/README.md: 'Structure' has no fenced tree")
    return problems


def drawn_nodes(folder: str, root: Path = ROOT) -> int:
    """Return the number of nodes the graph of ``folder`` holds, 0 when it has none or no graph."""
    svg = root / folder / GRAPH_SVG
    stamp = STAMP.search(svg.read_text(encoding="utf-8", errors="replace")[:4000]) if svg.is_file() else None
    return int(stamp.group(2)) if stamp else 0


def graph_problems(folder: str, files: List[str], root: Path = ROOT) -> List[str]:
    """Return why the graph of ``folder`` is missing or stale, if it is."""
    if not files:
        return []
    svg = root / folder / GRAPH_SVG
    if not svg.is_file():
        return [f"{folder}/{GRAPH_SVG}: missing, run: python3 .claude/scripts/docs/readmes.py graph --folder {folder}"]
    head = svg.read_text(encoding="utf-8", errors="replace")[:4000]
    stamp = STAMP.search(head)
    if not stamp or stamp.group(1) != digest(folder, files, root):
        return [f"{folder}/{GRAPH_SVG}: stale, run: python3 .claude/scripts/docs/readmes.py graph --folder {folder}"]
    return []


def check(folders: List[str], root: Path = ROOT) -> List[str]:
    """Return every problem of the READMEs of ``folders``."""
    names = tracked(root)
    problems = []
    for folder in folders:
        readme = root / folder / "README.md"
        if not readme.is_file():
            problems.append(f"{folder}/README.md: missing")
            continue
        files = sources(folder, root, names)
        problems += shape_problems(folder, readme.read_text(encoding="utf-8"), drawn_nodes(folder, root) > 0)
        problems += graph_problems(folder, files, root)
    return problems


def graphify(arguments: List[str], cwd: Path, env: Dict[str, str]) -> None:
    command = [
        "uvx",
        "--quiet",
        "--from",
        GRAPHIFY,
        "--with",
        MATPLOTLIB,
        "--with",
        SCIPY,
        "--with",
        NETWORKX,
        "graphify",
    ]
    command += arguments
    result = subprocess.run(command, cwd=cwd, env=env, capture_output=True, text=True, check=False)
    if result.returncode != 0:
        raise RuntimeError(f"graphify {' '.join(arguments)} failed:\n{result.stdout[-2000:]}\n{result.stderr[-2000:]}")


def draw(folder: str, root: Path = ROOT) -> Optional[Path]:
    """Draw the graph of ``folder`` into ``<folder>/.graphify/``; return the SVG, or None when it holds no code."""
    files = sources(folder, root)
    if not files:
        return None
    with tempfile.TemporaryDirectory(prefix="erp-readme-graph-") as temp:
        corpus = Path(temp) / (Path(folder).name or "repository")
        for name in files:
            target = corpus / name[len(folder) + 1 :]
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(root / name, target)
        config = Path(temp) / "matplotlib"
        config.mkdir()
        (config / "matplotlibrc").write_text(MATPLOTLIBRC, encoding="utf-8")
        env = {**os.environ, "MPLCONFIGDIR": str(config)}
        graphify(["update", str(corpus), "--force"], Path(temp), env)
        out = corpus / "graphify-out"
        graphify(["export", "svg", "--graph", str(out / "graph.json")], Path(temp), env)
        target = root / folder / GRAPH_FOLDER
        target.mkdir(parents=True, exist_ok=True)
        svg = (out / "graph.svg").read_text(encoding="utf-8")
        svg = re.sub(r"\s*<dc:date>[^<]*</dc:date>", "", svg)
        nodes = len(json.loads((out / "graph.json").read_text(encoding="utf-8")).get("nodes", []))
        stamp = f"<!-- graphify sources sha256:{digest(folder, files, root)} nodes:{nodes} -->"
        svg = re.sub(r"^(<\?xml[^>]*\?>\n)", lambda match: f"{match.group(1)}{stamp}\n", svg, count=1)
        if not STAMP.search(svg[:4000]):
            svg = f"{stamp}\n{svg}"
        (target / "graph.svg").write_text(svg, encoding="utf-8")
        report = (out / "GRAPH_REPORT.md").read_text(encoding="utf-8")
        report = re.sub(r"^(# Graph Report - [^\n(]*?)\s*\(\d{4}-\d{2}-\d{2}\)", r"\1", report, count=1, flags=re.M)
        (target / "GRAPH_REPORT.md").write_text(report.replace(temp, "."), encoding="utf-8")
    return root / folder / GRAPH_SVG


def main(argv: List[str]) -> int:
    if not argv or argv[0] not in ("folders", "graph", "check"):
        print(USAGE, file=sys.stderr)
        return 2
    chosen = [argv[index + 1].rstrip("/") for index, value in enumerate(argv) if value == "--folder"]
    folders = chosen or readme_folders()
    if argv[0] == "folders":
        print("\n".join(folders))
        return 0
    if argv[0] == "graph":
        for folder in folders:
            svg = draw(folder)
            print(f"{folder}: {svg.relative_to(ROOT) if svg else 'no code, no graph'}")
        return 0
    problems = check(folders)
    print("\n".join(problems)) if problems else None
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
