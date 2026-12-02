from __future__ import annotations

# Standard library imports
import re
from pathlib import Path
from typing import Dict, List

# Third-party imports
import pytest

# First-party imports
from tests.ci.fix_pull_request.helpers import (
    GREEN_SHA,
    RED_SHA,
    REPO,
    RUN_URL,
    SCRIPT,
    a_scenario,
    body_of,
    gh_args,
    green_record,
    red_record,
    run_open,
    writes,
)


class TestFixPullRequest:
    BRANCH = "bugfix/GH-314-invoice-total-is-wrong"

    def test_a_draft_is_opened_to_develop_with_the_title_of_the_ticket(self, tmp_path: Path) -> None:
        result, calls, output = run_open(tmp_path, a_scenario())
        assert result.returncode == 0, result.stderr
        creations = [args for args in gh_args(calls) if args[:2] == ["pr", "create"]]
        assert len(creations) == 1
        args = creations[0]
        assert "--draft" in args
        assert args[args.index("--base") + 1] == "develop"
        assert args[args.index("--head") + 1] == self.BRANCH
        assert args[args.index("--title") + 1] == "GH-314: Invoice total is wrong"
        assert args[args.index("-R") + 1] == REPO
        assert "pull-request: 41" in result.stdout
        assert "number=41" in output

    def test_the_body_states_both_runs_the_run_url_and_the_waiting_sentence(self, tmp_path: Path) -> None:
        _, calls, _ = run_open(tmp_path, a_scenario())
        body = body_of(calls, "create")
        assert "Refs #314" in body
        assert RED_SHA in body
        assert "backend/sales/tests/test_invoice_total.py" in body
        assert "uv run pytest backend/sales/tests/test_invoice_total.py" in body
        assert "exit code 1" in body
        assert GREEN_SHA in body
        assert "exit code 0" in body
        assert RUN_URL in body
        assert "Waiting for a maintainer's review: no agent merges this pull request." in body

    def test_the_body_has_no_closing_keyword(self, tmp_path: Path) -> None:
        _, calls, _ = run_open(tmp_path, a_scenario())
        body = body_of(calls, "create")
        assert "Refs #314" in body
        closing = re.compile(r"\b(close[sd]?|fix(es|ed)?|resolve[sd]?)\b[:\s]+#314", re.IGNORECASE)
        assert closing.search(body) is None

    def test_an_open_pull_request_is_updated_and_not_opened_twice(self, tmp_path: Path) -> None:
        scenario = a_scenario(open_prs={self.BRANCH: 55})
        result, calls, output = run_open(tmp_path, scenario)
        assert result.returncode == 0, result.stderr
        listings = [args for args in gh_args(calls) if args[:2] == ["pr", "list"]]
        assert len(listings) == 1
        assert listings[0][listings[0].index("--head") + 1] == self.BRANCH
        assert [args for args in gh_args(calls) if args[:2] == ["pr", "create"]] == []
        edits = [args for args in gh_args(calls) if args[:2] == ["pr", "edit"]]
        assert len(edits) == 1
        assert "55" in edits[0]
        assert "Refs #314" in body_of(calls, "edit")
        assert "pull-request: 55" in result.stdout
        assert "number=55" in output

    @pytest.mark.parametrize(
        "case",
        ["red record is green", "green record is red", "green record follows another red commit"],
    )
    def test_a_pair_of_records_that_do_not_prove_the_fix_is_refused_without_a_write(
        self, tmp_path: Path, case: str
    ) -> None:
        red = red_record(tmp_path / "red.json", verdict="green" if case == "red record is green" else "red")
        green = green_record(
            tmp_path / "green.json",
            verdict="red" if case == "green record is red" else "green",
            red_commit="0" * 40 if case == "green record follows another red commit" else RED_SHA,
        )
        result, calls, _ = run_open(tmp_path, a_scenario(), red=red, green=green)
        assert SCRIPT.exists()
        assert result.returncode == 2
        assert writes(calls) == []

    @pytest.mark.parametrize("open_prs", [{}, {"bugfix/GH-314-invoice-total-is-wrong": 55}])
    def test_no_call_merges_readies_labels_or_enables_automerge(self, tmp_path: Path, open_prs: Dict[str, int]) -> None:
        result, calls, _ = run_open(tmp_path, a_scenario(open_prs=open_prs))
        assert result.returncode == 0, result.stderr
        flat: List[str] = [word for args in gh_args(calls) for word in args]
        verbs = [args[1] for args in gh_args(calls) if args[0] == "pr" and len(args) > 1]
        assert "merge" not in verbs
        assert "ready" not in verbs
        assert "--label" not in flat
        assert "--add-label" not in flat
        assert "automerge" not in flat
