from __future__ import annotations

# Standard library imports
import shlex
import subprocess
from datetime import UTC, datetime
from logging import Logger, getLogger
from pathlib import PurePosixPath
from typing import ClassVar, List, Optional, Tuple

# First-party imports
from erp_ci.agent_fix.fix_test_first.fix_git import FixGit
from erp_ci.agent_fix.fix_test_first.models.exceptions import SEFixTestFirstGitFailed
from erp_ci.agent_fix.fix_test_first.models.fix_record import FixRecord


class FixTestFirst:
    """The red and green checks of a tests-first fix (BR-F25-08), made outside the agent's prompt.

    Attributes:
        LOG_LINES (int): How many of the last lines of the runner's output a record keeps.
        TESTS_FOLDER (str): The name of a folder that holds tests.
        TEST_PREFIX (str): The start of the name of a test file.
        TEST_SUFFIX (str): The end of the name of a test file.
        git (FixGit): The reader of the repository.
        runner (str): The runner command line, split with ``shlex`` and given the test files.
        logger (Logger): Logger instance.

    Notes:
        - The red check proves that the agent's tests-only commit reproduces the bug before any fix exists.
          The green check proves that the fix makes those same tests pass without changing them.
        - **A refusal is a verdict, not an error**: the record says why nothing ran, and the command still exits 0.
        - The runner is never started through a shell.
    """

    LOG_LINES: ClassVar[int] = 200
    TESTS_FOLDER: ClassVar[str] = "tests"
    TEST_PREFIX: ClassVar[str] = "test_"
    TEST_SUFFIX: ClassVar[str] = "_test.py"

    def __init__(self, git: FixGit, runner: str, logger: Optional[Logger] = None) -> None:
        """Create the checks of one repository.

        Args:
            git (FixGit): The reader of the repository.
            runner (str): The runner command line, to which the test files are appended.
            logger (Optional[Logger]): Logger instance.
        """
        self.git = git
        self.runner = runner
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _now(self) -> str:
        """Return the current time in ISO 8601 and UTC.

        Returns:
            str: The time.
        """
        return datetime.now(UTC).isoformat()

    def _is_test_file(self, path: str) -> bool:
        """Tell whether a path is a test file of a tests folder.

        Args:
            path (str): The path, relative to the repository.

        Returns:
            bool: ``True`` for a Python file named ``test_*.py`` or ``*_test.py`` under a folder named ``tests``.
        """
        pure = PurePosixPath(path)
        named = pure.name.startswith(self.TEST_PREFIX) or pure.name.endswith(self.TEST_SUFFIX)
        self.logger.debug("Checked whether %s is a test file.", path)
        return pure.suffix == ".py" and named and self.TESTS_FOLDER in pure.parent.parts

    def _is_test_support(self, path: str) -> bool:
        """Tell whether a path is a Python file of a tests folder.

        Args:
            path (str): The path, relative to the repository.

        Returns:
            bool: ``True`` for a ``.py`` file under a folder named ``tests``.
        """
        pure = PurePosixPath(path)
        self.logger.debug("Checked whether %s is a test support file.", path)
        return pure.suffix == ".py" and self.TESTS_FOLDER in pure.parent.parts

    def _tail(self, text: str) -> str:
        """Keep the last lines of the runner's output.

        Args:
            text (str): The whole output.

        Returns:
            str: The last ``LOG_LINES`` lines.
        """
        return "\n".join(text.splitlines()[-self.LOG_LINES :])

    def _run(self, tests: List[str]) -> Tuple[int, str]:
        """Run the runner on the test files, without a shell.

        Args:
            tests (List[str]): The test files.

        Returns:
            Tuple[int, str]: The exit code and the last lines of the output, standard error included.

        Raises:
            SEFixTestFirstGitFailed: When the runner cannot be started.
        """
        command = [*shlex.split(self.runner), *tests]
        self.logger.debug("Running the runner on %d test files.", len(tests))
        try:
            result = subprocess.run(
                command, cwd=self.git.root, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, check=False
            )
        except (OSError, ValueError) as error:
            self.logger.error("Cannot run the runner: %s.", type(error).__name__)
            raise SEFixTestFirstGitFailed(f"Cannot run the runner: {type(error).__name__}.") from error
        return result.returncode, self._tail(result.stdout)

    def _record(
        self,
        verdict: str,
        reason: str,
        commit: str,
        started_at: str,
        files: List[str],
        tests: List[str],
        exit_code: Optional[int] = None,
        log: str = "",
        base: Optional[str] = None,
        red_commit: Optional[str] = None,
    ) -> FixRecord:
        """Build a record that ends now.

        Args:
            verdict (str): The verdict.
            reason (str): The sentence that says why.
            commit (str): The commit checked.
            started_at (str): When the check started.
            files (List[str]): The files of the tests-only commit.
            tests (List[str]): The test files among them.
            exit_code (Optional[int]): The runner's exit code, ``None`` when it did not run.
            log (str): The last lines of the runner's output.
            base (Optional[str]): The base commit of a red check.
            red_commit (Optional[str]): The commit of the red check, for a green check.

        Returns:
            FixRecord: The record.
        """
        self.logger.info("Verdict %s: %s", verdict, reason)
        return FixRecord(
            verdict=verdict,
            reason=reason,
            commit=commit,
            command=self.runner,
            exit_code=exit_code,
            files=files,
            tests=tests,
            started_at=started_at,
            finished_at=self._now(),
            log=log,
            base=base,
            red_commit=red_commit,
        )

    ############################
    # Publicly Exposed Methods #
    ############################

    def red(self, base: str, head: str) -> FixRecord:
        """Check that a tests-only commit reproduces the bug.

        Args:
            base (str): The branch the fix started from.
            head (str): The commit of the agent's tests.

        Returns:
            FixRecord: ``red`` when the tests fail, ``not-reproduced`` when they pass, and ``refused`` when the
                commit is not a tests-only change, is not the checkout, or its tests do not even run.

        Raises:
            SEFixTestFirstGitFailed: When the base or the head is unknown, or git or the runner cannot run.
        """
        started_at = self._now()
        self.logger.debug("Checking the red run of %s against %s.", head, base)
        base_sha = self.git.resolve(base)
        head_sha = self.git.resolve(head)
        files = self.git.changed_files(base_sha, head_sha)
        tests = [name for name in files if self._is_test_file(name)]
        if head_sha != self.git.resolve("HEAD"):
            reason = "The head is not the commit that is checked out, so the tests would not be the ones named."
            return self._record("refused", reason, head_sha, started_at, files, tests, base=base_sha)
        if not files:
            reason = "The head changes no file since the base, so there is no test to run."
            return self._record("refused", reason, head_sha, started_at, files, tests, base=base_sha)
        others = [name for name in files if not self._is_test_support(name)]
        if others:
            reason = f"The commit changes files that are not Python files of a tests folder: {', '.join(others)}."
            return self._record("refused", reason, head_sha, started_at, files, tests, base=base_sha)
        if not tests:
            reason = "The commit changes no test file, only the support files of the tests."
            return self._record("refused", reason, head_sha, started_at, files, tests, base=base_sha)
        exit_code, log = self._run(tests)
        if exit_code == 1:
            reason = "The tests fail on the commit before any fix, so they reproduce the bug."
            verdict = "red"
        elif exit_code == 0:
            reason = "The tests pass on the commit before any fix, so they do not reproduce the bug."
            verdict = "not-reproduced"
        else:
            reason = f"The runner ended with the exit code {exit_code}, so the tests did not run to a result."
            verdict = "refused"
        return self._record(verdict, reason, head_sha, started_at, files, tests, exit_code, log, base=base_sha)

    def green(self, red: FixRecord, head: str) -> FixRecord:
        """Check that a fix makes the red tests pass without changing them.

        Args:
            red (FixRecord): The record of the red check.
            head (str): The commit of the fix.

        Returns:
            FixRecord: ``green`` when the tests pass, ``still-red`` when they do not, and ``refused`` when the red
                record is not red, the head is not a later commit of the checkout, or the fix changes a test file.

        Raises:
            SEFixTestFirstGitFailed: When the head is unknown, or git or the runner cannot run.
        """
        started_at = self._now()
        self.logger.debug("Checking the green run of %s.", head)
        head_sha = self.git.resolve(head)
        args = (head_sha, started_at, red.files, red.tests)
        if red.verdict != "red":
            reason = f"The red record says {red.verdict!r}, not 'red', so there is no reproduction to fix."
            return self._record("refused", reason, *args, red_commit=red.commit)
        if head_sha != self.git.resolve("HEAD"):
            reason = "The head is not the commit that is checked out, so the tests would not be the ones named."
            return self._record("refused", reason, *args, red_commit=red.commit)
        if head_sha == red.commit:
            reason = "The head is the commit of the red check, so there is no fix on top of it."
            return self._record("refused", reason, *args, red_commit=red.commit)
        try:
            descends = self.git.is_ancestor(red.commit, head_sha)
        except SEFixTestFirstGitFailed:
            self.logger.warning("Cannot tell whether the head descends from the red commit.")
            descends = False
        if not descends:
            reason = "The head does not descend from the commit of the red check."
            return self._record("refused", reason, *args, red_commit=red.commit)
        changed = self.git.changed_files(red.commit, head_sha)
        touched = [name for name in changed if name in red.files]
        if touched:
            reason = f"The fix changes the files of the red commit: {', '.join(touched)}."
            return self._record("refused", reason, *args, red_commit=red.commit)
        exit_code, log = self._run(red.tests)
        if exit_code == 0:
            reason = "The tests of the red commit pass on the fix, unchanged."
            verdict = "green"
        else:
            reason = f"The tests of the red commit still fail on the fix, with the exit code {exit_code}."
            verdict = "still-red"
        return self._record(verdict, reason, *args, exit_code, log, red_commit=red.commit)
