from __future__ import annotations

import re
from pathlib import Path
from typing import List


class TestDockerfile:
    """The tests of the Dockerfile of the service.

    Attributes:
        DOCKERFILE (Path): The Dockerfile of the service.
    """

    DOCKERFILE = Path(__file__).resolve().parents[2] / "Dockerfile"

    def lines(self) -> List[str]:
        """Read the instructions of the Dockerfile, line continuations joined and comments left out.

        Returns:
            List[str]: The non-empty instructions.
        """
        text = self.DOCKERFILE.read_text(encoding="utf-8").replace("\\\n", " ")
        return [line.strip() for line in text.splitlines() if line.strip() and not line.strip().startswith("#")]

    def stages(self) -> List[List[str]]:
        """Split the instructions of the Dockerfile by ``FROM``.

        Returns:
            List[List[str]]: The instructions of each stage.
        """
        stages: List[List[str]] = []
        for line in self.lines():
            if line.upper().startswith("FROM "):
                stages.append([])
            if stages:
                stages[-1].append(line)
        return stages

    def runtime(self) -> List[str]:
        """Select the last stage of the Dockerfile.

        Returns:
            List[str]: The instructions of the runtime stage.
        """
        return self.stages()[-1]

    def first_index(self, lines: List[str], pattern: str) -> int:
        """Find the first instruction that matches a pattern.

        Args:
            lines (List[str]): The instructions searched.
            pattern (str): The regular expression looked for.

        Returns:
            int: The position of the first matching instruction.

        Raises:
            AssertionError: When no instruction matches.
        """
        for index, line in enumerate(lines):
            if re.search(pattern, line):
                return index
        raise AssertionError(f"No line matches {pattern!r}.")

    def test_the_image_is_built_in_at_least_two_stages(self) -> None:
        """Check that the Dockerfile has at least two stages."""
        assert len(self.stages()) >= 2

    def test_the_build_stage_installs_the_locked_service_without_development_tools(self) -> None:
        """Check that the build stage installs the locked service package without development dependencies."""
        build = self.stages()[0]
        assert any("uv sync --locked --no-dev --package devops" in line for line in build)

    def test_the_runtime_stage_refreshes_and_cleans_the_system_packages(self) -> None:
        """Check that the runtime stage upgrades the system packages, removes the apt lists and uninstalls pip."""
        runtime = self.runtime()
        update = self.first_index(runtime, r"apt-get update")
        upgrade = self.first_index(runtime, r"apt-get (-y )?upgrade")
        assert update <= upgrade
        assert any("rm -rf /var/lib/apt/lists/*" in line for line in runtime)
        assert any("uninstall" in line and "pip" in line for line in runtime)

    def test_the_system_work_is_done_before_the_non_root_user_takes_over(self) -> None:
        """Check that the runtime stage does its system work before it switches to a user other than root."""
        runtime = self.runtime()
        user = self.first_index(runtime, r"^USER ")
        assert runtime[user].split()[1] not in {"root", "0"}
        for pattern in (r"apt-get (-y )?upgrade", r"/var/lib/apt/lists", r"uninstall"):
            assert self.first_index(runtime, pattern) < user

    def test_the_image_checks_its_health_on_the_v1_health_route(self) -> None:
        """Check that the runtime stage has a ``HEALTHCHECK`` that calls ``/v1/health``."""
        assert any(line.startswith("HEALTHCHECK") and "/v1/health" in line for line in self.runtime())

    def test_the_image_serves_the_application_factory_on_every_interface(self) -> None:
        """Check that the command runs uvicorn with ``--factory`` on ``AppFactory.create``, bound to ``0.0.0.0``."""
        command = next(line for line in self.runtime() if line.startswith("CMD"))
        assert "uvicorn" in command
        assert "--factory" in command
        assert "erp_devops.api.app:AppFactory.create" in command
        assert "app_factory" not in command
        assert "0.0.0.0" in command

    def test_the_build_stage_copies_the_common_storage_library_before_the_install(self) -> None:
        """Check that the build stage copies ``backend/shared/common-storage-lib/`` before ``uv sync``."""
        build = self.stages()[0]
        copy = self.first_index(build, r"^COPY backend/shared/common-storage-lib/ backend/shared/common-storage-lib/$")
        assert copy < self.first_index(build, r"uv sync --locked --no-dev --package devops --no-editable")

    def test_the_runtime_stage_copies_the_database_settings_beside_its_own_configuration(self) -> None:
        """Check that the runtime stage copies the library ``conf/databases.yaml`` beside ``conf/``."""
        runtime = self.runtime()
        self.first_index(runtime, r"^COPY backend/devops/conf/ conf/$")
        self.first_index(runtime, r"^COPY backend/shared/common-storage-lib/conf/databases\.yaml conf/databases\.yaml$")

    def test_the_runtime_stage_copies_nothing_else_of_the_shared_libraries_or_models(self) -> None:
        """Check that no plain ``COPY`` of the runtime stage brings in ``backend/shared`` or ``backend/models``.

        Notes:
            - The one exception is the ``conf/databases.yaml`` of the common storage library.
        """
        allowed = "COPY backend/shared/common-storage-lib/conf/databases.yaml conf/databases.yaml"
        copies = [line for line in self.runtime() if line.startswith("COPY") and "--from" not in line]
        assert all(
            line == allowed or ("backend/shared" not in line and "backend/models" not in line) for line in copies
        )

    def test_the_image_makes_no_data_folder(self) -> None:
        """Check that no ``RUN`` instruction mentions a ``data`` folder."""
        assert all(not re.search(r"\bdata\b", line) for line in self.lines() if line.startswith("RUN"))
