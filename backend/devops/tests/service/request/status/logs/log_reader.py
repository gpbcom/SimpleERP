from __future__ import annotations

import logging
from typing import List

import pytest


class LogReader:
    def __init__(self, caplog: pytest.LogCaptureFixture) -> None:
        self.caplog = caplog

    def of(self, module: str, function: str) -> List[logging.LogRecord]:
        return [
            record
            for record in self.caplog.records
            if record.name == module and record.funcName == function and record.levelno >= logging.DEBUG
        ]

    def first(self, module: str, function: str) -> logging.LogRecord:
        records = self.of(module, function)
        assert records, f"{function} of {module} logged nothing"
        return records[0]

    def starts(self, module: str, function: str) -> bool:
        record = self.first(module, function)
        return record.levelno == logging.INFO and record.getMessage().startswith("Start ")

    def starts_in_file(self, suffix: str, function: str) -> bool:
        records = [
            record for record in self.caplog.records if record.pathname.endswith(suffix) and record.funcName == function
        ]
        assert records, f"{function} of {suffix} logged nothing"
        return records[0].levelno == logging.INFO and records[0].getMessage().startswith("Start ")

    def infos(self, module: str) -> List[str]:
        return [
            record.getMessage().lower().replace("-", " ").replace("_", " ")
            for record in self.caplog.records
            if record.name == module and record.levelno == logging.INFO and not record.getMessage().startswith("Start ")
        ]

    def everything(self) -> str:
        return "\n".join(record.getMessage() for record in self.caplog.records if record.name.startswith("erp_devops"))
