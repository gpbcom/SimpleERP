from __future__ import annotations

# Standard library imports
from typing import ClassVar, Dict, List, cast

# First-party imports
from tests.ci.workflows.helpers import jobs, runs, step_using, steps, triggers, with_of, workflow


class TestApprovalGuardWorkflow:
    NAME: ClassVar[str] = "approval-guard.yml"
    ENV: ClassVar[Dict[str, str]] = {
        "GH_TOKEN": "${{ secrets.GITHUB_TOKEN }}",
        "PROJECT_TOKEN": "${{ secrets.PROJECT_TOKEN }}",
        "REPO": "${{ github.repository }}",
    }

    def test_the_label_event_starts_it(self) -> None:
        assert set(cast(List[str], triggers(self.NAME)["issues"]["types"])) >= {"labeled", "unlabeled"}

    def test_the_project_status_event_starts_it_as_a_repository_dispatch(self) -> None:
        assert triggers(self.NAME)["repository_dispatch"]["types"] == ["projects_v2_item"]

    def test_a_scheduled_sweep_and_a_manual_run_exist(self) -> None:
        found = triggers(self.NAME)
        assert len(cast(List[object], found["schedule"])) == 1
        assert "cron" in cast(List[Dict[str, str]], found["schedule"])[0]
        assert "workflow_dispatch" in found

    def test_the_sweep_runs_at_most_hourly(self) -> None:
        cron = cast(List[Dict[str, str]], triggers(self.NAME)["schedule"])[0]["cron"]
        minute, hour = cron.split()[:2]
        assert minute.isdigit()
        assert not hour.startswith("*/") or int(hour[2:]) >= 1

    def test_the_guard_job_may_read_contents_and_write_issues_only(self) -> None:
        assert jobs(self.NAME)["guard"]["permissions"] == {"contents": "read", "issues": "write"}

    def test_the_guard_job_names_the_label_and_the_event(self) -> None:
        condition = str(jobs(self.NAME)["guard"]["if"])
        assert "needs-maintainer-approval" in condition
        assert "github.event_name" in condition

    def test_the_guard_job_is_short(self) -> None:
        assert cast(int, jobs(self.NAME)["guard"]["timeout-minutes"]) <= 5

    def test_a_running_guard_is_never_cancelled(self) -> None:
        concurrency = cast(Dict[str, object], workflow(self.NAME)["concurrency"])
        assert concurrency["cancel-in-progress"] is False

    def test_the_checkout_keeps_no_credentials(self) -> None:
        assert with_of(step_using(self.NAME, "guard", "actions/checkout"))["persist-credentials"] is False

    def test_the_script_step_gets_its_tokens_and_the_repository_from_the_environment(self) -> None:
        env = [cast(Dict[str, str], step["env"]) for step in steps(self.NAME, "guard") if "env" in step]
        assert any(all(found.get(key) == value for key, value in self.ENV.items()) for found in env)

    def test_the_run_calls_the_guard_script_with_the_event(self) -> None:
        script = runs(self.NAME, "guard")
        assert ".github/scripts/agents/approval_guard.py" in script
        assert '--repo "$REPO"' in script
        assert '--event-name "$GITHUB_EVENT_NAME"' in script
        assert '--event-path "$GITHUB_EVENT_PATH"' in script

    def test_no_run_interpolates_an_expression(self) -> None:
        assert "${{" not in runs(self.NAME, "guard")
