from __future__ import annotations

# Standard library imports
import json
import os
import re
import subprocess
import tempfile
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional

# First-party imports
from erp_harness.docs.models.exceptions import SEReadmeGraphifyFailed
from erp_harness.docs.readme_checker import ReadmeChecker
from erp_harness.docs.readme_sources import ReadmeSources


class GraphDrawer:
    """Draws the graphify graph of a folder's code into ``<folder>/.graphify/`` (TKT-29).

    Attributes:
        MATPLOTLIB (str): The pinned matplotlib that draws the SVG.
        SCIPY (str): The pinned SciPy: ``spring_layout`` needs it past 500 nodes.
        NETWORKX (str): The pinned NetworkX that draws the layout.
        GRAPH_REPORT (str): The report graphify writes with the graph, relative to its folder.
        MATPLOTLIBRC (str): The matplotlib settings that make a graph drawn twice the same.
        sources (ReadmeSources): The folders and the code files of the tree.
        logger (Logger): Logger instance.

    Notes:
        - **A graph drawn twice is the same**: the tools are pinned, the date of the SVG and of the report are removed
          and the SVG carries the digest of its sources, so that a graph tells when it has gone stale.
        - The code is copied to a temporary folder without its tests, drawn there and removed with it (TKT-27). Each
          file is copied as ``ReadmeSources.content`` gives it, the bytes its digest is made of, so that the graph
          is drawn from exactly what the stamp covers.
    """

    MATPLOTLIB: ClassVar[str] = "matplotlib==3.10.7"
    SCIPY: ClassVar[str] = "scipy==1.18.1"
    NETWORKX: ClassVar[str] = "networkx==3.7"
    GRAPH_REPORT: ClassVar[str] = f"{ReadmeSources.GRAPH_FOLDER}/GRAPH_REPORT.md"
    MATPLOTLIBRC: ClassVar[str] = "svg.hashsalt: simpleerp\nsvg.fonttype: none\n"

    def __init__(self, sources: Optional[ReadmeSources] = None, logger: Optional[Logger] = None) -> None:
        """Create the drawer.

        Args:
            sources (Optional[ReadmeSources]): The tree to draw from. Defaults to the repository that holds the harness.
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)
        self.sources = sources if sources else ReadmeSources(logger=self.logger)

    ############################
    # Internal Helpers Methods #
    ############################

    def _graphify(self, arguments: List[str], cwd: Path, env: Dict[str, str]) -> None:
        """Run graphify with its pinned tools.

        Args:
            arguments (List[str]): The graphify command line arguments.
            cwd (Path): The folder graphify runs in.
            env (Dict[str, str]): The environment variables graphify runs with.

        Raises:
            SEReadmeGraphifyFailed: When graphify exits with an error.
        """
        command = [
            "uvx",
            "--quiet",
            "--from",
            ReadmeSources.GRAPHIFY,
            "--with",
            self.MATPLOTLIB,
            "--with",
            self.SCIPY,
            "--with",
            self.NETWORKX,
            "graphify",
        ]
        command += arguments
        result = subprocess.run(command, cwd=cwd, env=env, capture_output=True, text=True, check=False)
        if result.returncode != 0:
            self.logger.error("graphify %s exited with %d.", " ".join(arguments), result.returncode)
            raise SEReadmeGraphifyFailed(
                f"graphify {' '.join(arguments)} failed:\n{result.stdout[-2000:]}\n{result.stderr[-2000:]}"
            )

    def _write_svg(self, folder: str, files: List[str], out: Path, target: Path) -> None:
        """Write the graph of a folder, stamped with the digest of its sources and its node count.

        Args:
            folder (str): The folder whose graph is drawn.
            files (List[str]): The source files of the folder, without their tests.
            out (Path): The folder graphify wrote its output to.
            target (Path): The path of the SVG to write.
        """
        svg = (out / "graph.svg").read_text(encoding="utf-8")
        svg = re.sub(r"\s*<dc:date>[^<]*</dc:date>", "", svg)
        nodes = len(json.loads((out / "graph.json").read_text(encoding="utf-8")).get("nodes", []))
        stamp = f"<!-- graphify sources sha256:{self.sources.digest(folder, files)} nodes:{nodes} -->"
        svg = re.sub(r"^(<\?xml[^>]*\?>\n)", lambda match: f"{match.group(1)}{stamp}\n", svg, count=1)
        if not ReadmeChecker.STAMP.search(svg[: ReadmeChecker.STAMP_WINDOW]):
            svg = f"{stamp}\n{svg}"
        (target / "graph.svg").write_text(svg, encoding="utf-8")

    def _write_report(self, out: Path, target: Path, temp: str) -> None:
        """Write graphify's report of a folder, without its date or its temporary path.

        Args:
            out (Path): The folder graphify wrote its output to.
            target (Path): The path of the report to write.
            temp (str): The temporary path to remove from the report.
        """
        report = (out / "GRAPH_REPORT.md").read_text(encoding="utf-8")
        report = re.sub(r"^(# Graph Report - [^\n(]*?)\s*\(\d{4}-\d{2}-\d{2}\)", r"\1", report, count=1, flags=re.M)
        (target / "GRAPH_REPORT.md").write_text(report.replace(temp, "."), encoding="utf-8")

    ############################
    # Publicly Exposed Methods #
    ############################

    def draw(self, folder: str) -> Optional[Path]:
        """Draw the graph of a folder into ``<folder>/.graphify/``.

        Args:
            folder (str): The folder, relative to the root.

        Returns:
            Optional[Path]: The SVG, ``None`` when the folder holds no code.

        Raises:
            SEReadmeGraphifyFailed: When graphify exits with an error.
        """
        files = self.sources.sources(folder)
        if not files:
            self.logger.debug("No code to draw in %s.", folder)
            return None
        root = self.sources.root
        with tempfile.TemporaryDirectory(prefix="erp-readme-graph-") as temp:
            corpus = Path(temp) / (Path(folder).name or "repository")
            for name in files:
                target = corpus / name[len(folder) + 1 :]
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(self.sources.content(name))
            config = Path(temp) / "matplotlib"
            config.mkdir()
            (config / "matplotlibrc").write_text(self.MATPLOTLIBRC, encoding="utf-8")
            env = {**os.environ, "MPLCONFIGDIR": str(config)}
            self._graphify(["update", str(corpus), "--force"], Path(temp), env)
            out = corpus / "graphify-out"
            self._graphify(["export", "svg", "--graph", str(out / "graph.json")], Path(temp), env)
            target = root / folder / ReadmeSources.GRAPH_FOLDER
            target.mkdir(parents=True, exist_ok=True)
            self._write_svg(folder, files, out, target)
            self._write_report(out, target, temp)
        self.logger.info("Drew the graph of %s.", folder)
        return root / folder / ReadmeSources.GRAPH_SVG
