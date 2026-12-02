from __future__ import annotations

from typing import List

from erp_devops.lifecycle.runnables.runnable import Runnable


class RecordingRunnable(Runnable):
    def __init__(self, fail_at: str = "") -> None:
        super().__init__()
        self.fail_at = fail_at
        self.calls: List[str] = []

    def step(self, name: str) -> None:
        self.calls.append(name)
        if self.fail_at == name:
            raise RuntimeError(name)

    def initialize(self) -> None:
        self.step("initialize")

    def run(self) -> None:
        self.step("run")

    def close(self) -> None:
        self.step("close")
