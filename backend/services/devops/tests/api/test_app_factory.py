from __future__ import annotations

import os
import shutil
import signal
import socket
import subprocess
import time
from pathlib import Path
from typing import ClassVar, List

import httpx
import pytest
from fastapi import FastAPI

from erp_devops.api.app_factory import AppFactory


class TestAppFactory:
    SERVICE_FOLDER: ClassVar[Path] = Path(__file__).resolve().parents[2]
    WAIT_S: ClassVar[float] = 40.0
    CANARY: ClassVar[str] = "canary-9d1c7e52-do-not-print"

    def free_port(self) -> int:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.bind(("127.0.0.1", 0))
            return int(sock.getsockname()[1])

    def command(self, port: int) -> List[str]:
        return [
            "uv",
            "run",
            "--package",
            "devops",
            "uvicorn",
            "--factory",
            "erp_devops.api.app_factory:AppFactory.create",
            "--host",
            "127.0.0.1",
            "--port",
            str(port),
        ]

    def launch(self, folder: Path, port: int) -> subprocess.Popen[str]:
        return subprocess.Popen(
            self.command(port),
            cwd=folder,
            env={**os.environ},
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
        )

    def wait_for_health(self, child: subprocess.Popen[str], port: int) -> httpx.Response:
        limit = time.monotonic() + self.WAIT_S
        while time.monotonic() < limit:
            assert child.poll() is None, "The server stopped before it answered."
            try:
                return httpx.get(f"http://127.0.0.1:{port}/v1/health", timeout=2.0)
            except httpx.TransportError:
                time.sleep(0.25)
        raise AssertionError("The server never answered /v1/health.")

    def reap(self, child: subprocess.Popen[str]) -> str:
        if child.poll() is None:
            child.kill()
        output, _ = child.communicate(timeout=self.WAIT_S)
        return output

    def test_create_returns_a_fastapi_application(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.chdir(self.SERVICE_FOLDER)
        assert isinstance(AppFactory.create(), FastAPI)

    def test_uvicorn_serves_the_factory_and_exits_cleanly_on_sigterm(self) -> None:
        port = self.free_port()
        child = self.launch(self.SERVICE_FOLDER, port)
        try:
            reply = self.wait_for_health(child, port)
            assert reply.status_code == 200
            assert reply.json() == {"status": "ok"}
            child.send_signal(signal.SIGTERM)
            code = child.wait(timeout=self.WAIT_S)
            assert code in (0, -signal.SIGTERM, 128 + signal.SIGTERM)
        finally:
            self.reap(child)

    def test_an_unknown_configuration_key_stops_the_service_before_it_listens(self, tmp_path: Path) -> None:
        shutil.copytree(self.SERVICE_FOLDER / "conf", tmp_path / "conf")
        (tmp_path / "conf" / "app.yaml").write_text(f"unexpected_key: {self.CANARY}\n", encoding="utf-8")
        child = self.launch(tmp_path, self.free_port())
        try:
            child.wait(timeout=self.WAIT_S)
        finally:
            output = self.reap(child)
        assert child.returncode != 0
        assert "Uvicorn running on" not in output
        assert self.CANARY not in output

    async def test_the_created_application_reports_ok_over_asgi(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.chdir(self.SERVICE_FOLDER)
        application = AppFactory.create()
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=application), base_url="http://x") as client:
            reply = await client.get("/v1/health")
        assert reply.status_code == 200
        assert reply.json() == {"status": "ok"}
