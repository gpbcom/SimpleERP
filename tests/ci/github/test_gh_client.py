"""The client of ``gh`` that the CI scripts share runs it with the token asked for and names a failed call."""

from __future__ import annotations

# Standard library imports
import json
from pathlib import Path
from typing import ClassVar

# Third-party imports
import pytest

# First-party imports
from erp_ci.github.gh_client import GhClient
from erp_ci.github.models.exceptions import SEGhCallFailed


class TestGhClient:
    FAKE_GH: ClassVar[str] = """#!/usr/bin/env python3
import json, os, sys
if sys.argv[1:2] == ["fail"]:
    sys.stderr.write("boom\\n")
    sys.exit(4)
print(json.dumps({"args": sys.argv[1:], "token": os.environ.get("GH_TOKEN")}))
"""

    @pytest.fixture(autouse=True)
    def fake_gh(self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
        gh = tmp_path / "bin" / "gh"
        gh.parent.mkdir()
        gh.write_text(self.FAKE_GH, encoding="utf-8")
        gh.chmod(0o755)
        monkeypatch.setenv("PATH", f"{gh.parent}:/usr/bin:/bin")
        monkeypatch.setenv("GH_TOKEN", "repository-token")

    def test_the_output_of_a_call_is_returned(self) -> None:
        answer = json.loads(GhClient().output(["api", "repos/a/b"]))
        assert answer == {"args": ["api", "repos/a/b"], "token": "repository-token"}

    def test_a_token_replaces_the_environment_s_for_that_call_only(self) -> None:
        client = GhClient()
        assert json.loads(client.output(["api"], "board-token"))["token"] == "board-token"
        assert json.loads(client.output(["api"]))["token"] == "repository-token"

    def test_an_empty_token_is_a_token(self) -> None:
        assert json.loads(GhClient().output(["api"], ""))["token"] == ""

    def test_a_failed_call_names_its_first_arguments_and_gh_s_message(self) -> None:
        with pytest.raises(SEGhCallFailed) as error:
            GhClient().output(["fail", "two", "three", "four"])
        assert str(error.value) == "gh fail two three failed: boom"

    def test_the_arguments_named_in_a_failure_are_counted_by_words(self) -> None:
        with pytest.raises(SEGhCallFailed) as error:
            GhClient().output(["fail", "two", "three"], words=2)
        assert str(error.value) == "gh fail two failed: boom"

    def test_run_returns_a_failed_process_without_raising(self) -> None:
        result = GhClient().run(["fail"])
        assert (result.returncode, result.stderr) == (4, "boom\n")
