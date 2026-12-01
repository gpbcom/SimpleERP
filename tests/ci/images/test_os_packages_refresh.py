from __future__ import annotations

# Standard library imports
import os
import re
from pathlib import Path
from typing import ClassVar, Dict, List, Tuple, cast

# Third-party imports
import pytest

# First-party imports
from tests.ci.workflows.helpers import ROOT, runs, step_using, with_of, workflow


class TestOsPackagesRefresh:
    """The OS package upgrade of every image misses the build cache on every CI run.

    images.yml builds with the GitHub Actions layer cache: without a value that changes on every run, the layer of
    ``apk upgrade`` or ``apt-get upgrade`` comes back ``CACHED`` and the security fixes published since it was first
    cached never reach the image, so Trivy fails on a CVE the distribution has already fixed.
    """

    WORKFLOW: ClassVar[str] = "images.yml"
    ARG: ClassVar[str] = "OS_PACKAGES_REFRESH"
    PER_RUN: ClassVar[str] = "${{ github.run_id }}-${{ github.run_attempt }}"
    UPGRADE: ClassVar[re.Pattern[str]] = re.compile(r"\b(apk\s+upgrade|apt-get\s+(-\S+\s+)*upgrade|apt\s+upgrade)\b")
    SKIPPED: ClassVar[Tuple[str, ...]] = ("node_modules", ".venv", "dist", ".git")

    def dockerfiles(self) -> List[Path]:
        found: List[Path] = []
        for top in ("backend", "frontend"):
            for folder, children, files in os.walk(ROOT / top):
                children[:] = [child for child in children if child not in self.SKIPPED]
                found.extend(Path(folder) / name for name in files if name == "Dockerfile")
        return sorted(found)

    def instructions(self, dockerfile: Path) -> List[str]:
        """Return the instructions of a Dockerfile, each on one line, without its comments."""
        joined: List[str] = []
        pending = ""
        for line in dockerfile.read_text(encoding="utf-8").splitlines():
            stripped = line.strip()
            if not stripped or stripped.startswith("#"):
                continue
            if stripped.endswith("\\"):
                pending += stripped[:-1] + " "
                continue
            joined.append(pending + stripped)
            pending = ""
        if pending:
            joined.append(pending)
        return joined

    def upgrades(self, dockerfile: Path) -> List[Tuple[bool, str]]:
        """Return each RUN that upgrades the OS packages, with whether its stage declared the ARG before it."""
        found: List[Tuple[bool, str]] = []
        declared = False
        for instruction in self.instructions(dockerfile):
            keyword, _, rest = instruction.partition(" ")
            match keyword.upper():
                case "FROM":
                    declared = False
                case "ARG":
                    declared = declared or rest.split("=")[0].strip() == self.ARG
                case "RUN" if self.UPGRADE.search(rest):
                    found.append((declared, rest))
        return found

    def test_some_image_upgrades_its_os_packages(self) -> None:
        assert [path for path in self.dockerfiles() if self.upgrades(path)]

    @pytest.mark.parametrize("dockerfile", ["backend/platform/Dockerfile", "frontend/backoffice/Dockerfile"])
    def test_a_known_image_is_found_and_upgrades_its_os_packages(self, dockerfile: str) -> None:
        assert ROOT / dockerfile in self.dockerfiles()
        assert self.upgrades(ROOT / dockerfile)

    def test_every_os_package_upgrade_declares_and_uses_the_refresh_arg(self) -> None:
        missing = [
            f"{path.relative_to(ROOT)}: RUN {run}"
            for path in self.dockerfiles()
            for declared, run in self.upgrades(path)
            if not declared or not re.search(rf"\$\{{?{self.ARG}\b", run)
        ]
        assert not missing, (
            f"Declare ARG {self.ARG} in the stage before its OS package upgrade, and use it in that RUN: {missing}"
        )

    def test_the_workflow_gives_the_refresh_a_new_value_on_every_run(self) -> None:
        env = cast(Dict[str, str], workflow(self.WORKFLOW)["env"])
        assert env[self.ARG] == self.PER_RUN

    def test_the_image_job_passes_the_refresh_to_its_build(self) -> None:
        build = with_of(step_using(self.WORKFLOW, "image", "docker/build-push-action"))
        assert build["build-args"] == f"{self.ARG}=${{{{ env.{self.ARG} }}}}"

    def test_the_e2e_job_passes_the_refresh_to_the_images_it_builds(self) -> None:
        build = runs(self.WORKFLOW, "e2e")
        assert "docker buildx build" in build
        assert f'--build-arg "{self.ARG}=${{{self.ARG}}}"' in build
