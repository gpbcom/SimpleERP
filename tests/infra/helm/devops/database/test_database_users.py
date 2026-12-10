from __future__ import annotations

import secrets
import shutil
import subprocess
import time
import uuid
from pathlib import Path
from typing import ClassVar, Dict, Iterator, List, Optional

import pytest
import yaml


class TestDatabaseUsers:
    CHART: ClassVar[Path] = Path(__file__).resolve().parents[5] / "infra" / "helm" / "charts" / "devops"
    READY_TIMEOUT_S: ClassVar[int] = 120
    COMMAND_TIMEOUT_S: ClassVar[int] = 120
    PULL_TIMEOUT_S: ClassVar[int] = 240

    @classmethod
    def _run(
        cls, arguments: List[str], timeout_s: int = 120, stdin: Optional[str] = None
    ) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            arguments,
            input=stdin,
            capture_output=True,
            text=True,
            timeout=timeout_s,
            check=False,
        )

    @classmethod
    def _write_readable(cls, path: Path, content: str) -> None:
        path.write_text(content, encoding="utf-8")
        path.chmod(0o644)

    @classmethod
    def _query(cls, name: str, owner: str, database: str, sql: str) -> subprocess.CompletedProcess[str]:
        return cls._run(
            ["docker", "exec", name, "psql", "-U", owner, "-d", database, "-v", "ON_ERROR_STOP=1", "-tA", "-c", sql],
            cls.COMMAND_TIMEOUT_S,
        )

    @classmethod
    def _skip_without_tools(cls, image: str) -> None:
        if shutil.which("helm") is None or shutil.which("docker") is None:
            pytest.skip("helm or docker is not on the PATH.")
        if cls._run(["docker", "info"], 60).returncode != 0:
            pytest.skip("docker info fails, so no container can run.")
        missing = cls._run(["docker", "image", "inspect", image], 60).returncode != 0
        if missing and cls._run(["docker", "pull", image], cls.PULL_TIMEOUT_S).returncode != 0:
            pytest.skip(f"The image {image} is neither present nor pullable.")

    @pytest.fixture(scope="class")
    @classmethod
    def database(cls, tmp_path_factory: pytest.TempPathFactory) -> Iterator[Dict[str, str]]:
        values = yaml.safe_load((cls.CHART / "values.yaml").read_text(encoding="utf-8"))["database"]
        image = values["image"]
        cls._skip_without_tools(image)
        rendered = cls._run(
            ["helm", "template", "simpleerp", str(cls.CHART), "--show-only", "templates/database-configmap.yaml"], 120
        )
        assert rendered.returncode == 0, rendered.stderr
        script = yaml.safe_load(rendered.stdout)["data"]["create-users.sh"]

        name = f"t152-users-{uuid.uuid4().hex[:12]}"
        info = {
            "name": name,
            "database": values["name"],
            "owner": values["users"]["owner"],
            "service": values["users"]["service"],
            "loader": values["users"]["loader"],
        }
        scripts = tmp_path_factory.mktemp("scripts")
        secrets_dir = tmp_path_factory.mktemp("secrets")
        for folder in (scripts, secrets_dir):
            folder.chmod(0o755)
        cls._write_readable(scripts / "create-users.sh", script)
        for entry in ("owner-password", "service-password", "loader-password"):
            cls._write_readable(secrets_dir / entry, secrets.token_urlsafe(24))
        try:
            started = cls._run(
                [
                    "docker",
                    "run",
                    "--detach",
                    "--name",
                    name,
                    "--network",
                    "none",
                    "--memory",
                    "512m",
                    "--user",
                    "70:70",
                    "--cap-drop",
                    "ALL",
                    "--tmpfs",
                    "/var/lib/postgresql:uid=70,gid=70",
                    "-e",
                    f"POSTGRES_DB={info['database']}",
                    "-e",
                    f"POSTGRES_USER={info['owner']}",
                    "-e",
                    "POSTGRES_PASSWORD_FILE=/run/secrets/database/owner-password",
                    "-e",
                    f"PGPORT={values['port']}",
                    "-e",
                    f"DATABASE_SERVICE_USER={info['service']}",
                    "-e",
                    f"DATABASE_LOADER_USER={info['loader']}",
                    "-v",
                    f"{secrets_dir}:/run/secrets/database:ro",
                    "-v",
                    f"{scripts}:/docker-entrypoint-initdb.d:ro",
                    image,
                ],
                cls.COMMAND_TIMEOUT_S,
            )
            assert started.returncode == 0, started.stderr
            deadline = time.monotonic() + cls.READY_TIMEOUT_S
            while True:
                ready = cls._run(
                    ["docker", "exec", name, "pg_isready", "-h", "127.0.0.1", "-p", str(values["port"])], 30
                )
                if ready.returncode == 0:
                    break
                if time.monotonic() > deadline:
                    logs = cls._run(["docker", "logs", name], 60)
                    pytest.fail(f"PostgreSQL was not ready in time.\n{logs.stdout}\n{logs.stderr}")
                time.sleep(1)
            yield info
        finally:
            cls._run(["docker", "rm", "--force", "--volumes", name], 120)
            shutil.rmtree(scripts, ignore_errors=True)
            shutil.rmtree(secrets_dir, ignore_errors=True)

    def _admin(self, database: Dict[str, str], sql: str) -> str:
        result = self._query(database["name"], database["owner"], database["database"], sql)
        assert result.returncode == 0, result.stderr
        return result.stdout.strip()

    @pytest.mark.parametrize("kind", ["service", "loader"])
    def test_the_limited_user_exists_and_can_log_in(self, database: Dict[str, str], kind: str) -> None:
        sql = f"select rolcanlogin from pg_roles where rolname = '{database[kind]}'"
        assert self._admin(database, sql) == "t"

    @pytest.mark.parametrize("kind", ["service", "loader"])
    def test_the_limited_user_has_a_scram_password(self, database: Dict[str, str], kind: str) -> None:
        sql = f"select left(rolpassword, 14) from pg_authid where rolname = '{database[kind]}'"
        assert self._admin(database, sql) == "SCRAM-SHA-256$"

    @pytest.mark.parametrize("kind", ["service", "loader"])
    def test_the_limited_user_has_no_privileged_attribute(self, database: Dict[str, str], kind: str) -> None:
        sql = (
            "select rolsuper, rolcreatedb, rolcreaterole, rolreplication, rolbypassrls "
            f"from pg_roles where rolname = '{database[kind]}'"
        )
        assert self._admin(database, sql) == "f|f|f|f|f"

    @pytest.mark.parametrize("kind", ["service", "loader"])
    def test_the_limited_user_may_connect_but_not_create_on_the_database(
        self, database: Dict[str, str], kind: str
    ) -> None:
        user, name = database[kind], database["database"]
        sql = (
            f"select has_database_privilege('{user}', '{name}', 'CONNECT'), "
            f"has_database_privilege('{user}', '{name}', 'CREATE'), "
            f"has_database_privilege('{user}', '{name}', 'TEMPORARY')"
        )
        assert self._admin(database, sql) == "t|f|f"

    @pytest.mark.parametrize("kind", ["service", "loader"])
    def test_the_limited_user_cannot_create_in_the_public_schema(self, database: Dict[str, str], kind: str) -> None:
        sql = f"select has_schema_privilege('{database[kind]}', 'public', 'CREATE')"
        assert self._admin(database, sql) == "f"

    def test_public_has_no_right_on_the_database(self, database: Dict[str, str]) -> None:
        sql = (
            "select count(*) from pg_database d, aclexplode(d.datacl) a "
            f"where d.datname = '{database['database']}' and a.grantee = 0"
        )
        assert self._admin(database, sql) == "0"

    @pytest.mark.parametrize("kind", ["service", "loader"])
    def test_a_table_cannot_be_created_as_the_limited_user(self, database: Dict[str, str], kind: str) -> None:
        sql = f'set role "{database[kind]}"; create table refused_table (id integer)'
        result = self._query(database["name"], database["owner"], database["database"], sql)
        assert result.returncode != 0
        assert "permission denied" in result.stderr

    def test_the_owner_can_create_and_drop_a_table(self, database: Dict[str, str]) -> None:
        self._admin(database, "create table owner_table (id integer)")
        self._admin(database, "drop table owner_table")
