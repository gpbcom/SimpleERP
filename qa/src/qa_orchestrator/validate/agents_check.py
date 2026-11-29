from __future__ import annotations

from typing import ClassVar, Set

import yaml

from qa_orchestrator.agentfile import AgentFileReader, SEAgentFileError
from qa_orchestrator.validate.issues import Check, CheckReport


class AgentFilesCheck(Check):
    """Check every agent definition of ``.claude/agents/`` (QA-003): it parses, and its model is one of §11.2.

    Attributes:
        name (str): ``agents``.
        AGENTS (str): The folder of the agent files, relative to the QA root.
        MODELS (str): The model IDs by role, relative to the QA root.
    """

    name: ClassVar[str] = "agents"
    AGENTS: ClassVar[str] = ".claude/agents"
    MODELS: ClassVar[str] = "config/models.yaml"

    def models(self, report: CheckReport) -> Set[str]:
        """Return the model IDs of ``config/models.yaml``, reporting the file when it is missing or wrong.

        Args:
            report (CheckReport): Where a problem is recorded.

        Returns:
            Set[str]: The model IDs.
        """
        path = self.root / self.MODELS
        if not path.is_file():
            report.add(self.MODELS, "$", "The model IDs file is missing.")
            return set()
        loaded = yaml.safe_load(path.read_text(encoding="utf-8"))
        if not isinstance(loaded, dict) or not all(isinstance(value, str) for value in loaded.values()):
            report.add(self.MODELS, "$", "The file must map each role to one model ID.")
            return set()
        return {str(value) for value in loaded.values()}

    def run(self) -> CheckReport:
        """Parse every agent file and check its model.

        Returns:
            CheckReport: The files that don't parse or use another model.
        """
        report = CheckReport(self.name)
        models = self.models(report)
        reader = AgentFileReader(self.root / self.AGENTS)
        for path in sorted((self.root / self.AGENTS).glob("*.md")):
            file = self.relative(path)
            try:
                spec = reader.parse(path)
            except SEAgentFileError as error:
                report.add(file, "frontmatter", str(error))
                continue
            report.count("agents")
            if models and spec.model not in models:
                report.add(file, "frontmatter.model", f"The model {spec.model!r} is not in {self.MODELS}.")
        return report
