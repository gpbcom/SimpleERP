from __future__ import annotations

# Standard library imports
from dataclasses import dataclass, field
from typing import List, Optional, cast

# First-party imports
from erp_ci.agent_fix.fix_test_first.models.exceptions import SEFixTestFirstRecordUnreadable
from erp_ci.models.json_types import JsonTypes


@dataclass(frozen=True)
class FixRecord:
    """The record of one check of the tests-first fix, the JSON document the workflow keeps as evidence.

    Attributes:
        verdict (str): ``red``, ``not-reproduced`` or ``refused`` for the red check, ``green``, ``still-red`` or
            ``refused`` for the green check.
        reason (str): The sentence that says why.
        commit (str): The commit the check ran on.
        command (str): The runner command line, as given.
        exit_code (Optional[int]): The exit code of the runner, ``None`` when it did not run.
        files (List[str]): The files the tests-only commit changed.
        tests (List[str]): The test files among them, the ones the runner ran.
        started_at (str): When the check started, in ISO 8601 and UTC.
        finished_at (str): When the check ended, in ISO 8601 and UTC.
        log (str): The last lines of the runner's output.
        base (Optional[str]): The base commit of the red check, ``None`` for the green check.
        red_commit (Optional[str]): The commit of the red check, ``None`` for the red check.
    """

    verdict: str
    reason: str
    commit: str
    command: str
    exit_code: Optional[int]
    files: List[str]
    tests: List[str]
    started_at: str
    finished_at: str
    log: str
    base: Optional[str] = field(default=None)
    red_commit: Optional[str] = field(default=None)

    ############################
    # Publicly Exposed Methods #
    ############################

    @classmethod
    def from_dict(cls, data: JsonTypes.Object) -> FixRecord:
        """Build a record from its JSON document.

        Args:
            data (JsonTypes.Object): The document read.

        Returns:
            FixRecord: The record, with a default for every key the document lacks.

        Raises:
            SEFixTestFirstRecordUnreadable: When ``verdict`` or ``commit`` is not a string, or ``files`` or ``tests``
                is not a list of strings.
        """
        verdict = data.get("verdict")
        commit = data.get("commit")
        files = data.get("files", [])
        tests = data.get("tests", [])
        if not isinstance(verdict, str) or not isinstance(commit, str):
            raise SEFixTestFirstRecordUnreadable("The red record needs a string verdict and a string commit.")
        if not isinstance(files, list) or not isinstance(tests, list):
            raise SEFixTestFirstRecordUnreadable("The red record needs lists of files and of tests.")
        if not all(isinstance(name, str) for name in files + tests):
            raise SEFixTestFirstRecordUnreadable("The red record needs files and tests that are strings.")
        base = data.get("base")
        exit_code = data.get("exit_code")
        red_commit = data.get("red_commit")
        return cls(
            verdict=verdict,
            reason=str(data.get("reason", "")),
            commit=commit,
            command=str(data.get("command", "")),
            exit_code=exit_code if isinstance(exit_code, int) and not isinstance(exit_code, bool) else None,
            files=[str(name) for name in files],
            tests=[str(name) for name in tests],
            started_at=str(data.get("started_at", "")),
            finished_at=str(data.get("finished_at", "")),
            log=str(data.get("log", "")),
            base=base if isinstance(base, str) else None,
            red_commit=red_commit if isinstance(red_commit, str) else None,
        )

    def as_dict(self) -> JsonTypes.Object:
        """Return the JSON document of the record.

        Returns:
            JsonTypes.Object: Every key of the record, with ``base`` for a red check and ``red_commit`` for a green
                one.
        """
        document: JsonTypes.Object = {"verdict": self.verdict, "reason": self.reason}
        if self.base is not None:
            document["base"] = self.base
        if self.red_commit is not None:
            document["red_commit"] = self.red_commit
        document.update(
            {
                "commit": self.commit,
                "command": self.command,
                "exit_code": self.exit_code,
                "files": cast(JsonTypes.Value, self.files),
                "tests": cast(JsonTypes.Value, self.tests),
                "started_at": self.started_at,
                "finished_at": self.finished_at,
                "log": self.log,
            }
        )
        return document
