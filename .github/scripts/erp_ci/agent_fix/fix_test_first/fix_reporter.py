from __future__ import annotations

# Standard library imports
import json
import os
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, Optional

# First-party imports
from erp_ci.agent_fix.fix_test_first.models.exceptions import SEFixTestFirstRecordUnreadable
from erp_ci.agent_fix.fix_test_first.models.fix_record import FixRecord


class FixReporter:
    """Where the tests-first checks write what they found: the record, the step output and the step summary.

    Attributes:
        OUTPUT_VARIABLE (str): The environment variable naming the file of the step's outputs.
        SUMMARY_VARIABLE (str): The environment variable naming the file of the step's summary.
        logger (Logger): Logger instance.
    """

    OUTPUT_VARIABLE: ClassVar[str] = "GITHUB_OUTPUT"
    SUMMARY_VARIABLE: ClassVar[str] = "GITHUB_STEP_SUMMARY"

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the reporter.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def read(self, path: Path) -> FixRecord:
        """Read a record written by an earlier check.

        Args:
            path (Path): The JSON file.

        Returns:
            FixRecord: The record.

        Raises:
            SEFixTestFirstRecordUnreadable: When the file is missing, is not JSON or is not a record.
        """
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as error:
            self.logger.error("Cannot read the record %s: %s.", path, type(error).__name__)
            raise SEFixTestFirstRecordUnreadable(f"Cannot read the record {str(path)!r}.") from error
        if not isinstance(data, dict):
            self.logger.error("The record %s is not a JSON object.", path)
            raise SEFixTestFirstRecordUnreadable(f"The record {str(path)!r} is not a JSON object.")
        return FixRecord.from_dict(data)

    def write(self, record: FixRecord, path: Path) -> None:
        """Write the record, its step output and its step summary.

        Args:
            record (FixRecord): The record to write.
            path (Path): The JSON file of the record.
        """
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(record.as_dict(), indent=2) + "\n", encoding="utf-8")
        self.logger.info("Wrote the record %s with the verdict %s.", path, record.verdict)
        self.append(os.environ.get(self.OUTPUT_VARIABLE), f"verdict={record.verdict}\ncommit={record.commit}\n")
        self.append(os.environ.get(self.SUMMARY_VARIABLE), self.summary(record))

    def append(self, target: Optional[str], text: str) -> None:
        """Append a text to a file named by the environment, when it is named.

        Args:
            target (Optional[str]): The path, or ``None`` or empty when the variable is unset.
            text (str): The text to append.
        """
        if not target:
            self.logger.debug("No file to append to.")
            return
        with open(target, "a", encoding="utf-8") as handle:
            handle.write(text)

    def summary(self, record: FixRecord) -> str:
        """Render the record as the markdown of the step summary.

        Args:
            record (FixRecord): The record.

        Returns:
            str: The markdown.
        """
        fields: Dict[str, str] = {
            "Verdict": record.verdict,
            "Reason": record.reason,
            "Commit": record.commit,
            "Tests": ", ".join(record.tests) or "none",
            "Exit code": "none" if record.exit_code is None else str(record.exit_code),
        }
        lines = ["### Tests-first fix", ""]
        lines.extend(f"- **{name}:** {value}" for name, value in fields.items())
        self.logger.debug("Rendered the summary of the verdict %s.", record.verdict)
        return "\n".join(lines) + "\n"
