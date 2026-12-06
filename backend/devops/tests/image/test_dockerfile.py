from __future__ import annotations

import re
from pathlib import Path
from typing import List


class TestDockerfile:
    DOCKERFILE = Path(__file__).resolve().parents[2] / "Dockerfile"

    def lines(self) -> List[str]:
        text = self.DOCKERFILE.read_text(encoding="utf-8").replace("\\\n", " ")
        return [line.strip() for line in text.splitlines() if line.strip() and not line.strip().startswith("#")]

    def stages(self) -> List[List[str]]:
        stages: List[List[str]] = []
        for line in self.lines():
            if line.upper().startswith("FROM "):
                stages.append([])
            if stages:
                stages[-1].append(line)
        return stages

    def runtime(self) -> List[str]:
        return self.stages()[-1]

    def first_index(self, lines: List[str], pattern: str) -> int:
        for index, line in enumerate(lines):
            if re.search(pattern, line):
                return index
        raise AssertionError(f"No line matches {pattern!r}.")

    def test_the_image_is_built_in_at_least_two_stages(self) -> None:
        assert len(self.stages()) >= 2

    def test_the_build_stage_installs_the_locked_service_without_development_tools(self) -> None:
        build = self.stages()[0]
        assert any("uv sync --locked --no-dev --package devops" in line for line in build)

    def test_the_runtime_stage_refreshes_and_cleans_the_system_packages(self) -> None:
        runtime = self.runtime()
        update = self.first_index(runtime, r"apt-get update")
        upgrade = self.first_index(runtime, r"apt-get (-y )?upgrade")
        assert update <= upgrade
        assert any("rm -rf /var/lib/apt/lists/*" in line for line in runtime)
        assert any("uninstall" in line and "pip" in line for line in runtime)

    def test_the_system_work_is_done_before_the_non_root_user_takes_over(self) -> None:
        runtime = self.runtime()
        user = self.first_index(runtime, r"^USER ")
        assert runtime[user].split()[1] not in {"root", "0"}
        for pattern in (r"apt-get (-y )?upgrade", r"/var/lib/apt/lists", r"uninstall"):
            assert self.first_index(runtime, pattern) < user

    def test_the_image_checks_its_health_on_the_v1_health_route(self) -> None:
        assert any(line.startswith("HEALTHCHECK") and "/v1/health" in line for line in self.runtime())

    def test_the_image_serves_the_application_factory_on_every_interface(self) -> None:
        command = next(line for line in self.runtime() if line.startswith("CMD"))
        assert "uvicorn" in command
        assert "--factory" in command
        assert "erp_devops.api.app:AppFactory.create" in command
        assert "app_factory" not in command
        assert "0.0.0.0" in command

    def test_the_runtime_stage_copies_no_shared_library_and_no_shared_models(self) -> None:
        copies = [line for line in self.runtime() if line.startswith("COPY") and "--from" not in line]
        assert all("backend/shared" not in line and "backend/models" not in line for line in copies)
