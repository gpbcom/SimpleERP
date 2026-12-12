from __future__ import annotations

import os
from pathlib import Path
from typing import ClassVar, List, Set

import pytest
from mypy import api

from tests.conventions.helpers import ROOT, source_folders


class TestOptionTyping:
    """Check that mypy types the options of ``DevOpsAgentRepository.list`` (D602).

    Attributes:
        SNIPPET (ClassVar[str]): The code mypy reads: one function for each call, one call a line.
        ACCEPTED (ClassVar[int]): The line of the accepted call.
        MISSING (ClassVar[int]): The line of the call with a missing option.
        WRONG_TYPE (ClassVar[int]): The line of the call with an option of the wrong type.
        UNKNOWN (ClassVar[int]): The line of the call with an unknown option.
    """

    SNIPPET: ClassVar[str] = (
        "from __future__ import annotations\n"
        "\n"
        "from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository\n"
        "from erp_devops.storage.agent.internals.enums import AgentRecord\n"
        "\n"
        "\n"
        "async def accepted(repository: DevOpsAgentRepository) -> None:\n"
        "    await repository.list(record=AgentRecord.RIGHT, repository='gpbcom/SimpleERP')\n"
        "\n"
        "\n"
        "async def missing(repository: DevOpsAgentRepository) -> None:\n"
        "    await repository.list(record=AgentRecord.RIGHT)\n"
        "\n"
        "\n"
        "async def wrong_type(repository: DevOpsAgentRepository) -> None:\n"
        "    await repository.list(record=AgentRecord.RIGHT, repository=1)\n"
        "\n"
        "\n"
        "async def unknown(repository: DevOpsAgentRepository) -> None:\n"
        "    await repository.list(record=AgentRecord.RIGHT, repository='x', colour='red')\n"
    )
    ACCEPTED: ClassVar[int] = 8
    MISSING: ClassVar[int] = 12
    WRONG_TYPE: ClassVar[int] = 16
    UNKNOWN: ClassVar[int] = 20

    def error_lines(self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Set[int]:
        """Run mypy on the snippet and return the lines it reports an error on.

        Args:
            tmp_path (Path): The temporary folder.
            monkeypatch (pytest.MonkeyPatch): The patch of the environment, to set ``MYPYPATH``.

        Returns:
            Set[int]: The lines of the snippet with an error.
        """
        snippet = tmp_path / "snippet.py"
        snippet.write_text(self.SNIPPET, encoding="utf-8")
        monkeypatch.setenv("MYPYPATH", os.pathsep.join(str(source) for source in source_folders(ROOT)))
        stdout, _stderr, _status = api.run(
            [
                "--config-file",
                str(ROOT / "pyproject.toml"),
                "--cache-dir",
                str(tmp_path / "cache"),
                "--follow-imports=silent",
                "--show-error-codes",
                str(snippet),
            ]
        )
        lines: List[str] = [text for text in stdout.splitlines() if text.startswith(f"{snippet}:") and "error:" in text]
        return {int(text.split(":")[1]) for text in lines}

    def test_the_accepted_call_gets_no_error(self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
        """Check that a call with the record and its option has no mypy error.

        Args:
            tmp_path (Path): The temporary folder.
            monkeypatch (pytest.MonkeyPatch): The patch of the environment.
        """
        assert self.ACCEPTED not in self.error_lines(tmp_path, monkeypatch)

    @pytest.mark.parametrize("line", [MISSING, WRONG_TYPE, UNKNOWN])
    def test_a_missing_a_wrong_and_an_unknown_option_each_get_an_error_on_their_line(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, line: int
    ) -> None:
        """Check that mypy refuses a missing option, an option of the wrong type and an unknown option.

        Args:
            tmp_path (Path): The temporary folder.
            monkeypatch (pytest.MonkeyPatch): The patch of the environment.
            line (int): The line of the refused call.
        """
        assert line in self.error_lines(tmp_path, monkeypatch)

    def test_only_the_refused_calls_get_an_error(self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
        """Check that the snippet has an error on the three refused lines and nowhere else.

        Args:
            tmp_path (Path): The temporary folder.
            monkeypatch (pytest.MonkeyPatch): The patch of the environment.
        """
        assert self.error_lines(tmp_path, monkeypatch) == {self.MISSING, self.WRONG_TYPE, self.UNKNOWN}
