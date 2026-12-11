"""Every offending file of a failed check gets its own failure, however many there are (L-93, TKT-6).

Notes:
    On T1.57 (2026-12-11) ruff named 51 files, mypy 2 and pytest 35 failed tests, yet ``FailingFiles`` kept the first
    ten files of each check, and a failed test whose report named none of the ticket's files went nowhere as soon as
    another test named one. The outputs below have the shapes of T1.57's evidence.
"""

from __future__ import annotations

from pathlib import Path
from typing import List, Tuple

from erp_harness.checks.failures.failing_files import FailingFiles
from erp_harness.checks.ticket_checks import TicketChecks

LIB = "backend/shared/common-storage-lib"
TEST_FILES = [f"{LIB}/tests/adapters/devops/test_adapter_{n:02d}.py" for n in range(80)]
VOTE = "backend/devops/src/erp_devops/storage/request/vote.py"
COPY = "backend/devops/src/erp_devops/storage/copy/copy.py"
OFFENDERS = [f"{LIB}/src/common_storage_lib/adapters/devops/adapter_{n:02d}.py" for n in range(12)]
CONVENTION = "tests/conventions/storage_adapters/test_adapters.py"
PACKAGES_TEST = "tests/layout/dependencies/test_database_packages.py"
ENVIRONMENT_TEST = "backend/devops/tests/service/platform/configuration/test_environment.py"
CONFIGURATION = "backend/devops/src/erp_devops/service/platform/configuration.py"
TREE = "/home/u/.simple-erp-erp-checks/erp-checks-1-abc"
CHANGED = [*TEST_FILES, VOTE, COPY, *OFFENDERS, "uv.lock"]


def ruff_output() -> str:
    """Return a ruff output that finds an unsorted import block in each of the 80 test files.

    Returns:
        str: The output, in the shape of ruff 0.14.
    """
    blocks = [
        f"I001 [*] Import block is un-sorted or un-formatted\n  --> {path}:1:1\n   |\n 1 | from __future__ import x\n"
        for path in TEST_FILES
    ]
    return "\n".join([*blocks, "Found 80 errors.", "[*] 80 fixable with the `--fix` option."])


def mypy_output() -> str:
    """Return a mypy output with five errors in two files.

    Returns:
        str: The output.
    """
    lines = [f'{VOTE}:127: error: "TableBase" has no attribute "{name}"  [attr-defined]' for name in "abcd"]
    lines.append(f'{COPY}:324: error: Argument 1 to "to_model" has incompatible type  [arg-type]')
    return "\n".join([*lines, "Found 5 errors in 2 files (checked 1015 source files)"])


def pytest_output() -> str:
    """Return a pytest output: a convention test listing twelve offenders, then two tests that name none of them.

    Returns:
        str: The output, with the banners and section headers pytest prints.
    """
    offences = ", ".join(repr(f"{path}:12 has no adapter") for path in OFFENDERS)
    return "\n".join(
        [
            "........F..F.F",
            "=================================== FAILURES ===================================",
            "________________ TestAdapters.test_every_table_has_its_adapter _________________",
            "    def test_every_table_has_its_adapter(self) -> None:",
            f"E       AssertionError: assert not [{offences}]",
            "",
            f"{CONVENTION}:20: AssertionError",
            "_ TestDatabasePackages.test_devops_depends_on_no_workspace_project_but_the_models _",
            ">       assert used & workspace == {'erp-models'}",
            "E       AssertionError: assert {'common-storage-lib', 'erp-models'} == {'erp-models'}",
            "",
            f"{PACKAGES_TEST}:75: AssertionError",
            "_ TestConfigurationServiceEnvironment.test_the_database_variables_give_the_database_section _",
            f"{TREE}/{CONFIGURATION}:86: ValidationError",
            "During handling of the above exception, another exception occurred:",
            f"{TREE}/{ENVIRONMENT_TEST}:28: ",
            f"{TREE}/{CONFIGURATION}:89: SEConfigurationInvalidError",
            "=========================== short test summary info ============================",
            f"FAILED {CONVENTION}::TestAdapters::test_every_table_has_its_adapter",
            f"FAILED {PACKAGES_TEST}::TestDatabasePackages::test_devops_depends_on_no_workspace_project_but_the_models",
            f"FAILED {ENVIRONMENT_TEST}::TestConfigurationServiceEnvironment::test_the_database_variables",
            "3 failed, 7162 passed in 302.78s",
        ]
    )


def judged(tmp_path: Path, name: str, out: str, changed: List[str]) -> List[Tuple[str, str]]:
    """Judge one failed check as ``checks.py`` does, and return each failure's file and detail.

    Args:
        tmp_path (Path): The repository of the checks, which holds the evidence.
        name (str): The check.
        out (str): Its output.
        changed (List[str]): The files the ticket changed.

    Returns:
        List[Tuple[str, str]]: The file and the detail of each failure.
    """
    checks = TicketChecks("T9.93", root=Path(TREE), changed=changed, repository=tmp_path)
    assert not checks.judge(name, 1, out, "tests")
    return [(str(f["file"]), str(f["detail"])) for f in checks.failures]


class TestChecksEveryOffence:
    """The failures of T1.57's checks, one per offending file."""

    def test_eighty_files_ruff_names_get_eighty_failures(self, tmp_path: Path) -> None:
        """Check that every file ruff names gets its own failure, not only the first ten.

        Args:
            tmp_path (Path): The test's folder.
        """
        files = [path for path, _ in judged(tmp_path, "ruff check", ruff_output(), CHANGED)]
        assert files == TEST_FILES

    def test_each_failure_of_ruff_opens_on_its_own_file(self, tmp_path: Path) -> None:
        """Check that the detail of each ruff failure names the file it is sent to.

        Args:
            tmp_path (Path): The test's folder.
        """
        for path, detail in judged(tmp_path, "ruff check", ruff_output(), CHANGED):
            assert f"{path}:1:1" in detail

    def test_mypy_gives_one_failure_per_file(self, tmp_path: Path) -> None:
        """Check that mypy's five errors in two files make two failures.

        Args:
            tmp_path (Path): The test's folder.
        """
        assert [path for path, _ in judged(tmp_path, "mypy", mypy_output(), CHANGED)] == [VOTE, COPY]

    def test_every_offender_a_convention_test_lists_gets_its_own_failure(self, tmp_path: Path) -> None:
        """Check that a convention test listing twelve offenders makes one failure for each of them.

        Args:
            tmp_path (Path): The test's folder.
        """
        files = [path for path, _ in judged(tmp_path, "pytest", pytest_output(), CHANGED)]
        assert files[: len(OFFENDERS)] == OFFENDERS

    def test_a_failed_test_that_names_no_changed_file_goes_to_its_test_file(self, tmp_path: Path) -> None:
        """Check that a failed test naming none of the ticket's files is not lost behind one that names some.

        Args:
            tmp_path (Path): The test's folder.
        """
        failures = dict(judged(tmp_path, "pytest", pytest_output(), CHANGED))
        assert PACKAGES_TEST in failures
        assert "test_devops_depends_on_no_workspace_project_but_the_models" in failures[PACKAGES_TEST]

    def test_a_chained_traceback_goes_to_the_test_file_not_the_cause(self, tmp_path: Path) -> None:
        """Check that a test whose traceback starts in a source file goes to its test file, from the clean tree.

        Args:
            tmp_path (Path): The test's folder.
        """
        failures = dict(judged(tmp_path, "pytest", pytest_output(), CHANGED))
        assert ENVIRONMENT_TEST in failures
        assert CONFIGURATION not in failures

    def test_every_failed_test_reaches_a_file(self, tmp_path: Path) -> None:
        """Check that the pytest output gives every offender and every failed test a failure, and nothing else.

        Args:
            tmp_path (Path): The test's folder.
        """
        files = [path for path, _ in judged(tmp_path, "pytest", pytest_output(), CHANGED)]
        assert files == [*OFFENDERS, PACKAGES_TEST, ENVIRONMENT_TEST]

    def test_the_routing_keeps_every_named_file(self) -> None:
        """Check that ``failing_files`` returns every changed file an output names, beyond ten."""
        found = FailingFiles().failing_files(ruff_output(), CHANGED)
        assert len(found) == len(TEST_FILES)
