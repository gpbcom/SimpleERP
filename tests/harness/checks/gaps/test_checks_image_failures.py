"""A failed image test goes to the owner of its package's Dockerfile too, not only to the test's (TKT-6).

An image test builds the image and starts it: in T0.14 the service crashed in its container, and every fix round went
to the test, whose owner could not change the Dockerfile.
"""

from __future__ import annotations

# Standard library imports
from pathlib import Path
from typing import List

# Third-party imports
import pytest

# First-party imports
from erp_harness.checks.ticket_checks import TicketChecks
from erp_harness.models.json_types import JsonTypes
from tests.harness.checks.recording_commands import RecordingCommands

PACKAGE = "backend/sales"
DOCKERFILE = f"{PACKAGE}/Dockerfile"
IMAGE_TEST = f"{PACKAGE}/tests/image/test_image.py"
SERVICE_TEST = f"{PACKAGE}/tests/service/test_orders.py"


def a_package(tmp_path: Path, dockerfile: bool = True) -> Path:
    root = tmp_path / "root"
    for name in (IMAGE_TEST, SERVICE_TEST, *([DOCKERFILE] if dockerfile else [])):
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text("x\n", encoding="utf-8")
    return root


def failures(root: Path, changed: List[str], out: str) -> List[JsonTypes.Object]:
    """Run a pytest check of the package that fails with ``out``, and return the failures it records."""
    checks = TicketChecks("T9.06", root, changed, RecordingCommands(1, out), repository=root)
    checks.check(f"pytest {PACKAGE}", ["uv", "run", "pytest", f"{PACKAGE}/tests"], f"{PACKAGE}/tests")
    return [dict(failure) for failure in checks.failures]


class TestChecksImageFailures:
    def test_a_failed_image_test_goes_to_the_test_and_to_the_dockerfile(self, tmp_path: Path) -> None:
        out = f"FAILED {IMAGE_TEST}::TestImage::test_the_service_answers - AssertionError: exited with 3"
        found = failures(a_package(tmp_path), [IMAGE_TEST, DOCKERFILE], out)
        assert [f["file"] for f in found] == [IMAGE_TEST, DOCKERFILE]
        assert all(set(f) == {"check", "file", "detail", "environment"} for f in found)
        assert all(f["check"] == f"pytest {PACKAGE}" and f["environment"] is False for f in found)
        assert "exited with 3" in str(found[1]["detail"])

    def test_an_image_test_the_ticket_did_not_change_still_sends_the_failure_to_the_dockerfile(
        self, tmp_path: Path
    ) -> None:
        out = f"FAILED {IMAGE_TEST}::TestImage::test_the_service_answers - AssertionError"
        found = failures(a_package(tmp_path), [DOCKERFILE], out)
        assert [f["file"] for f in found] == [f"{PACKAGE}/tests", DOCKERFILE]

    def test_an_absolute_path_in_a_traceback_names_the_image_test(self, tmp_path: Path) -> None:
        out = f"/home/me/.repo-erp-checks/erp-checks-12-ab/{IMAGE_TEST}:31: AssertionError"
        found = failures(a_package(tmp_path), [IMAGE_TEST], out)
        assert [f["file"] for f in found] == [IMAGE_TEST, DOCKERFILE]

    @pytest.mark.parametrize("dockerfile", [True, False])
    def test_no_dockerfile_is_added_for_another_test_or_a_package_without_an_image(
        self, tmp_path: Path, dockerfile: bool
    ) -> None:
        test = SERVICE_TEST if dockerfile else IMAGE_TEST
        found = failures(a_package(tmp_path, dockerfile), [test], f"FAILED {test}::TestOrders::test_x")
        assert [f["file"] for f in found] == [test]
