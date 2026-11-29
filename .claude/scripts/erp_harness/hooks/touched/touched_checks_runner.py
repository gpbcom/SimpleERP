from __future__ import annotations

# Standard library imports
import os
import subprocess
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Tuple

# First-party imports
from erp_harness.checks.check_tools import CheckTools
from erp_harness.hooks.touched.builtin_checks import BuiltinChecks
from erp_harness.hooks.touched.failure_classifier import FailureClassifier
from erp_harness.hooks.touched.selection.check_planner import CheckPlanner
from erp_harness.hooks.touched.worker_changes import WorkerChanges


class TouchedChecksRunner:
    """The run of every check a worker's own files call for, in a clean tree, when the worker stops (TKT-13).

    Attributes:
        TIMEOUT_S (int): How long one check may run.
        TAIL_LINES (int): How many lines of a failed check's output are sent back.
        NOT_FOUND_CODE (int): The exit code given when a check's program is not installed.
        TIMED_OUT_CODE (int): The exit code given when a check runs too long.
        PYTEST_EXIT_NO_TESTS (int): pytest's exit code when it collects no test.
        changes (WorkerChanges): Reads the worker's worktree.
        planner (CheckPlanner): Plans the checks.
        classifier (FailureClassifier): Judges a failed check.
        builtins (BuiltinChecks): The checks the hook makes itself.
        notes (List[str]): The notes for the person, in the order they arise: the hook prints them on stderr.
        logger (Logger): Logger instance.

    Notes:
        - The checks run in a clean worktree of ``HEAD`` holding the worker's tree without its ignored files (no
          built output, no ``node_modules``), made and removed by the verifier's ``CleanTrees.isolated_tree`` and
          ``remove_tree`` (TKT-6, TKT-27): what fails in the verifier's clean tree fails here first.
        - **The clean tree is always removed**, whether the checks pass, fail or raise.
    """

    TIMEOUT_S: ClassVar[int] = 600
    TAIL_LINES: ClassVar[int] = 20
    NOT_FOUND_CODE: ClassVar[int] = 127
    TIMED_OUT_CODE: ClassVar[int] = 124
    PYTEST_EXIT_NO_TESTS: ClassVar[int] = 5

    def __init__(
        self,
        changes: WorkerChanges,
        planner: CheckPlanner,
        classifier: FailureClassifier,
        builtins: BuiltinChecks,
        notes: List[str],
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the runner.

        Args:
            changes (WorkerChanges): Reads the worker's worktree.
            planner (CheckPlanner): Plans the checks.
            classifier (FailureClassifier): Judges a failed check.
            builtins (BuiltinChecks): The checks the hook makes itself.
            notes (List[str]): The notes for the person, shared with the other parts of the hook.
            logger (Optional[Logger]): Logger instance.
        """
        self.changes = changes
        self.planner = planner
        self.classifier = classifier
        self.builtins = builtins
        self.notes = notes
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _run_command(self, root: Path, argv: List[str], env: Dict[str, str]) -> Tuple[int, str]:
        """Run one check from the tree checked.

        Args:
            root (Path): The tree checked.
            argv (List[str]): The command line.
            env (Dict[str, str]): The variables it adds to the environment.

        Returns:
            Tuple[int, str]: Its exit code and its output.
        """
        try:
            result = subprocess.run(
                argv,
                cwd=root,
                capture_output=True,
                text=True,
                timeout=self.TIMEOUT_S,
                check=False,
                env={**os.environ, **env} if env else None,
            )
        except FileNotFoundError:
            return self.NOT_FOUND_CODE, f"command not found: {argv[0]}"
        except subprocess.TimeoutExpired:
            return self.TIMED_OUT_CODE, f"timed out after {self.TIMEOUT_S} s"
        return result.returncode, (result.stdout + result.stderr).strip()

    def _clean_tree(self, top: Path, checks: Optional[CheckTools]) -> Path:
        """Return a clean worktree holding the worker's tree without its ignored files.

        Args:
            top (Path): The worker's worktree.
            checks (Optional[CheckTools]): The parts of the verifier's checks, when given.

        Returns:
            Path: The clean tree, or ``top`` when none can be made.
        """
        if checks is None:
            return top
        try:
            checks.trees.sweep_stale_trees(top)
            return Path(checks.trees.isolated_tree(self.changes.tree_changes(top), top))
        except (RuntimeError, OSError) as error:
            self.logger.info("No clean tree for the checks (%s).", type(error).__name__)
            self.notes.append(f"note: no clean tree for the checks ({type(error).__name__}), they run in the worktree.")
            return top

    def _builtin_names(self, rules: List[Dict[str, object]]) -> Dict[str, str]:
        """Return the built-in rules the catalogue lists, by kind, with their names.

        Args:
            rules (List[Dict[str, object]]): The rules of the catalogue.

        Returns:
            Dict[str, str]: For each built-in kind, the name of its rule.
        """
        return {str(rule["builtin"]): str(rule.get("name", rule["builtin"])) for rule in rules if rule.get("builtin")}

    ############################
    # Publicly Exposed Methods #
    ############################

    def run_checks(
        self,
        top: Path,
        git_dir: Path,
        rules: List[Dict[str, object]],
        own: List[str],
        checks: Optional[CheckTools],
    ) -> List[Tuple[str, str]]:
        """Run every check the worker's own files call for.

        Args:
            top (Path): The worker's worktree.
            git_dir (Path): Its git directory.
            rules (List[Dict[str, object]]): The rules of the catalogue.
            own (List[str]): The worker's own files.
            checks (Optional[CheckTools]): The parts of the verifier's checks, when given.

        Returns:
            List[Tuple[str, str]]: The blocking failures, each with the name of its check and the tail of its output.
        """
        ticket = self.changes.worker_ticket(git_dir)
        failures: List[Tuple[str, str]] = []
        builtins = self._builtin_names(rules) if ticket else {}
        for kind, problems in (
            ("ownership", self.builtins.ownership_problems(top, ticket, own) if "ownership" in builtins else []),
            (
                "structure",
                self.builtins.structure_problems(top, ticket, own, checks) if "structure" in builtins else [],
            ),
        ):
            if problems:
                failures.append((builtins[kind], "\n".join(sorted({text for _, text in problems}))))
        if not self.planner.plan_commands(top, rules, own, checks):
            return failures
        tests_only = self.planner.only_tests(own)
        others = self.changes.other_task_tests(top, git_dir, own)
        root = self._clean_tree(top, checks)
        try:
            for name, argv, env, kind in self.planner.plan_commands(root, rules, own, checks):
                code, output = self._run_command(root, argv, env)
                output = output.replace(str(root), str(top)) if root != top else output
                if code == 0 or (kind == "pytest-collect" and code == self.PYTEST_EXIT_NO_TESTS):
                    continue
                if self.classifier.missing_tool(code, output, root, checks):
                    self.notes.append(f"note: {name} skipped, a tool or a third-party module is missing.")
                    continue
                blocking, note = self.classifier.classify(kind, output, root, tests_only, others, checks)
                if not blocking:
                    self.notes.append(f"note: {name}: {note}")
                    continue
                self.logger.info("The check %s failed with exit code %d.", name, code)
                failures.append((name, "\n".join(output.splitlines()[-self.TAIL_LINES :])))
        finally:
            if root != top and checks is not None:
                checks.trees.remove_tree(root, top)
        return failures
