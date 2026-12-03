"""The checks start the stack of compose.e2e.yaml and run Playwright before the push, as CI's e2e job does (TKT-6).

Three pull requests of P0 failed a check only after the push (#888, #894, #900): the local checks built and scanned
the changed images, but never started the stack nor ran the front ends' Playwright tests (LV-P0-11). ``docker`` and
``pnpm`` are stand-ins on the ``PATH`` here, small scripts that log their arguments.
"""

from __future__ import annotations

# Standard library imports
import re
from pathlib import Path
from typing import Dict, List, Optional, Tuple

# Third-party imports
import pytest

# First-party imports
from erp_harness.checks.kinds.infra.e2e_checks import E2eChecks
from erp_harness.checks.ticket_checks import TicketChecks
from erp_harness.models.json_types import JsonTypes
from tests.harness.checks.pre_push.helpers import read_log, stand_in
from tests.harness.checks.pre_push.path_commands import PathCommands

COMPOSE = """services:
  platform:
    image: ${ERP_IMAGE_PREFIX}-platform:${ERP_IMAGE_TAG}
    ports:
      - "${ERP_PLATFORM_PORT:-8000}:8000"
  backoffice:
    image: ${ERP_IMAGE_PREFIX}-backoffice:${ERP_IMAGE_TAG}
    ports:
      - "${ERP_BACKOFFICE_PORT:-8080}:8080"
"""
APP = "frontend/backoffice"
SERVICE_SOURCE = "backend/platform/src/erp_platform/app.py"
SCREEN = f"{APP}/src/App.vue"
SPEC = f"{APP}/e2e/shell/shell.e2e.ts"
IMAGES = "{prefix}-platform:e2e\n{prefix}-backoffice:e2e\npostgres:18-alpine"
PREFIX = re.compile(r"erp-checks-\d+")


def a_repository(tmp_path: Path, compose: bool = True) -> Path:
    root = tmp_path / "root"
    files = [
        "backend/platform/Dockerfile",
        SERVICE_SOURCE,
        f"{APP}/Dockerfile",
        SCREEN,
        f"{APP}/e2e/playwright.config.ts",
        SPEC,
    ]
    for name in files:
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text("x\n", encoding="utf-8")
    if compose:
        (root / "compose.e2e.yaml").write_text(COMPOSE, encoding="utf-8")
    return root


def e2e(
    tmp_path: Path,
    changed: List[str],
    tools: Tuple[str, ...] = ("docker", "pnpm"),
    fail_on: Optional[Dict[str, str]] = None,
    outputs: Optional[Dict[str, str]] = None,
    compose: bool = True,
) -> Tuple[JsonTypes.Object, List[JsonTypes.Object]]:
    """Run the end-to-end checks on ``changed`` with stand-ins for ``tools``, and return the verdict and their log."""
    root = a_repository(tmp_path, compose)
    folder = tmp_path / "bin"
    folder.mkdir()
    log = tmp_path / "tools.log"
    for tool in tools:
        stand_in(folder, tool, log, (fail_on or {}).get(tool, ""), (outputs or {"docker": IMAGES}).get(tool, ""))
    checks = TicketChecks("T9.06", root, changed, PathCommands(folder), repository=root)
    E2eChecks().apply(checks, changed)
    verdict: JsonTypes.Object = {
        "failures": checks.failures,
        "not_applicable": checks.not_applicable,
        "passed": checks.passed,
    }
    return verdict, read_log(log)


def commands(log: List[JsonTypes.Object]) -> List[List[str]]:
    return [[str(part) for part in entry["argv"]] for entry in log]  # type: ignore[union-attr]


class TestChecksE2e:
    @pytest.mark.parametrize("changed", [[SERVICE_SOURCE], [SCREEN], ["compose.e2e.yaml"]])
    def test_a_change_the_stack_holds_starts_it_from_the_tree_runs_playwright_and_removes_it(
        self, tmp_path: Path, changed: List[str]
    ) -> None:
        verdict, log = e2e(tmp_path, changed)
        ran = commands(log)
        project = ran[0][ran[0].index("-p") + 1]
        assert PREFIX.fullmatch(project.removesuffix("-e2e"))
        compose = ["docker", "compose", "-p", project, "-f", "compose.e2e.yaml"]
        assert ran[0] == [*compose, "up", "--build", "--detach", "--wait"]
        assert ran[1] == ["pnpm", "install", "--frozen-lockfile"]
        assert ran[2] == ["pnpm", "--dir", APP, "exec", "playwright", "install", "chromium"]
        assert ran[3] == [
            *["pnpm", "--dir", APP, "exec", "playwright", "test", "--config", "e2e/playwright.config.ts"],
            "--workers=4",
        ]
        assert ran[4] == [*compose, "config", "--images"]
        assert ran[5] == [*compose, "down", "--volumes", "--remove-orphans"]
        prefix = project.removesuffix("-e2e")
        assert ran[6:] == [
            ["docker", "image", "rm", "--force", f"{prefix}-backoffice:e2e"],
            ["docker", "image", "rm", "--force", f"{prefix}-platform:e2e"],
        ]
        assert verdict["failures"] == []
        assert verdict["passed"] == ["compose up", "pnpm install", f"playwright install {APP}", f"playwright {APP}"]

    def test_the_stack_runs_on_free_ports_with_its_own_images_and_playwright_on_the_app_s_port(
        self, tmp_path: Path
    ) -> None:
        _, log = e2e(tmp_path, [SCREEN])
        up, test = log[0]["env"], log[3]["env"]
        assert isinstance(up, dict)
        assert isinstance(test, dict)
        assert PREFIX.fullmatch(str(up["ERP_IMAGE_PREFIX"]))
        assert up["ERP_IMAGE_TAG"] == "e2e"
        assert {up["ERP_PLATFORM_PORT"], up["ERP_BACKOFFICE_PORT"]}.isdisjoint({"8000", "8080"})
        assert test["ERP_E2E_BASE_URL"] == f"http://localhost:{up['ERP_BACKOFFICE_PORT']}"

    def test_a_stack_that_does_not_start_fails_on_compose_e2e_and_is_still_removed(self, tmp_path: Path) -> None:
        verdict, log = e2e(tmp_path, [SERVICE_SOURCE], fail_on={"docker": "up"})
        failures = verdict["failures"]
        assert isinstance(failures, list)
        assert [(f["check"], f["file"]) for f in failures] == [("compose up", "compose.e2e.yaml")]
        ran = commands(log)
        assert not any(command[0] == "pnpm" for command in ran)
        assert ran[-3][-3:] == ["down", "--volumes", "--remove-orphans"]
        assert ran[-1][:4] == ["docker", "image", "rm", "--force"]

    def test_a_failing_screen_goes_to_the_spec_it_names(self, tmp_path: Path) -> None:
        verdict, _ = e2e(
            tmp_path,
            [SCREEN, SPEC],
            fail_on={"pnpm": "test"},
            outputs={"docker": IMAGES, "pnpm": f"{SPEC}:12:5 failed"},
        )
        failures = verdict["failures"]
        assert isinstance(failures, list)
        assert [(f["check"], f["file"]) for f in failures] == [(f"playwright {APP}", SPEC)]

    @pytest.mark.parametrize(
        ("changed", "tools", "compose", "reason"),
        [
            (
                ["docs/x.md"],
                ("docker", "pnpm"),
                True,
                "e2e: CI runs no Playwright for this change: no front end, OpenAPI document or stack changed",
            ),
            ([SCREEN], ("docker", "pnpm"), False, "e2e: no compose.e2e.yaml in the tree yet"),
            ([SCREEN], ("pnpm",), True, "e2e: docker not installed on the PATH"),
        ],
    )
    def test_without_a_change_the_stack_holds_a_compose_file_or_docker_it_is_not_applicable(
        self, tmp_path: Path, changed: List[str], tools: Tuple[str, ...], compose: bool, reason: str
    ) -> None:
        verdict, log = e2e(tmp_path, changed, tools=tools, compose=compose)
        assert verdict["not_applicable"] == [reason]
        assert verdict["failures"] == []
        assert log == []

    def test_without_pnpm_the_stack_is_started_and_removed_but_playwright_is_not_applicable(
        self, tmp_path: Path
    ) -> None:
        verdict, log = e2e(tmp_path, [SERVICE_SOURCE], tools=("docker",))
        assert verdict["not_applicable"] == ["playwright: pnpm is not installed on the PATH"]
        assert verdict["passed"] == ["compose up"]
        assert commands(log)[-3][-3:] == ["down", "--volumes", "--remove-orphans"]
