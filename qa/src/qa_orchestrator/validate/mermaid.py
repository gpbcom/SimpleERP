from __future__ import annotations

import json
import os
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import ClassVar, List, Optional, Set, Tuple

from qa_orchestrator.validate.issues import Check, CheckReport
from qa_orchestrator.validate.markdown import MarkdownDocument


@dataclass(frozen=True)
class Diagram:
    """One Mermaid block to parse.

    Attributes:
        file (str): The Markdown file, relative to the QA root.
        line (int): The 1-based line of its opening fence.
        text (str): The diagram.
    """

    file: str
    line: int
    text: str


class MermaidCheck(Check):
    """Parse every Mermaid block of the docs with Node's ``mermaid.parse`` (QA-004).

    Attributes:
        name (str): ``mermaid``.
        GLOBS (Tuple[str, ...]): The Markdown files whose Mermaid blocks are parsed.
        SCRIPT (str): The Node script that parses them, relative to the QA root.
        TIMEOUT_S (int): How long Node may take for all the diagrams.
        node (str): The Node executable.

    Notes:
        - The diagrams go to one Node process as JSON on stdin, so that mermaid loads once for all of them.
        - **A missing Node or a missing ``node_modules`` is an error, never a skip**: a check that cannot run must not
          pass. ``npm ci`` in the QA root installs the pinned mermaid.
    """

    name: ClassVar[str] = "mermaid"
    GLOBS: ClassVar[Tuple[str, ...]] = ("docs/**/*.md", "README.md", "CLAUDE.md")
    SCRIPT: ClassVar[str] = "tools/mermaid/parse.mjs"
    TIMEOUT_S: ClassVar[int] = 300

    def __init__(self, root: Path, node: Optional[str] = None) -> None:
        """Create the check.

        Args:
            root (Path): The QA root.
            node (Optional[str]): The Node executable; ``$QA_NODE``, else ``node`` on the path.
        """
        super().__init__(root)
        self.node = node if node else os.environ.get("QA_NODE", "node")

    def diagrams(self) -> List[Diagram]:
        """Return every Mermaid block of the files of ``GLOBS``, in file order."""
        files: Set[Path] = set()
        for pattern in self.GLOBS:
            files.update(path for path in self.root.glob(pattern) if path.is_file())
        found: List[Diagram] = []
        for path in sorted(files):
            document = MarkdownDocument(path.read_text(encoding="utf-8"))
            found.extend(Diagram(self.relative(path), block.start, block.text) for block in document.blocks("mermaid"))
        return found

    def parse(self, diagrams: List[Diagram], report: CheckReport) -> None:
        """Parse diagrams with Node and record each one that fails.

        Args:
            diagrams (List[Diagram]): The diagrams.
            report (CheckReport): Where the failures are recorded.
        """
        payload = json.dumps([{"id": str(index), "text": diagram.text} for index, diagram in enumerate(diagrams)])
        script = self.root / self.SCRIPT
        try:
            result = subprocess.run(
                [self.node, str(script)],
                input=payload,
                capture_output=True,
                text=True,
                cwd=self.root,
                timeout=self.TIMEOUT_S,
                check=False,
            )
        except FileNotFoundError:
            report.add(self.SCRIPT, "line 1", f"Node is not installed ({self.node!r}): the diagrams can't be parsed.")
            return
        except subprocess.TimeoutExpired:
            report.add(self.SCRIPT, "line 1", f"Node took more than {self.TIMEOUT_S} s to parse the diagrams.")
            return
        if result.returncode != 0:
            detail = result.stderr.strip().splitlines()[-1] if result.stderr.strip() else "no output"
            hint = " Run `npm ci` in the QA root." if "Cannot find" in result.stderr else ""
            report.add(self.SCRIPT, "line 1", f"Node failed: {detail}.{hint}")
            return
        for outcome in json.loads(result.stdout):
            diagram = diagrams[int(outcome["id"])]
            if outcome["ok"]:
                report.count("diagrams")
            else:
                error = " ".join(str(outcome["error"]).split())
                report.add(diagram.file, f"line {diagram.line}", f"Mermaid does not parse: {error}")

    def run(self) -> CheckReport:
        """Parse every Mermaid block of the docs.

        Returns:
            CheckReport: The blocks that don't parse, each with its file and line.
        """
        report = CheckReport(self.name)
        diagrams = self.diagrams()
        if diagrams:
            self.parse(diagrams, report)
        return report
