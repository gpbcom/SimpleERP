from __future__ import annotations

from tests.harness.work_contract.build.helpers import (
    COMMIT,
    DEFAULT_EVIDENCE,
    ROLES,
    a_task,
    build,
    by_id,
    sample_graph,
    sample_study_note,
    sample_ticket,
    tasks_of,
)


class TestContractBuild:
    def test_the_result_is_a_draft_at_version_one(self) -> None:
        contract = build()
        assert contract["state"] == "Draft"
        assert contract["version"] == 1
        assert contract["flags"] == []
        assert contract["approval"] is None
        assert contract["audit"] == []

    def test_the_contract_has_every_field_of_the_shape(self) -> None:
        assert set(build()) >= {
            "ticket",
            "kind",
            "study_note",
            "starting_commit",
            "base_branch",
            "acceptance_criteria",
            "shared_contracts",
            "file_ownership",
            "tasks",
            "required_checks",
            "handoff_evidence",
            "flags",
            "version",
            "state",
            "proposed_on",
            "approval",
            "owner",
            "history",
            "audit",
        }

    def test_the_ticket_the_commit_and_the_owner_are_recorded(self) -> None:
        contract = build(owner="alice")
        assert contract["ticket"] == "T1.07"
        assert contract["kind"] == "feature"
        assert contract["starting_commit"] == COMMIT
        assert contract["owner"] == "alice"
        assert contract["proposed_on"] is None

    def test_the_base_branch_defaults_to_develop(self) -> None:
        assert build()["base_branch"] == "develop"

    def test_a_given_base_branch_is_recorded(self) -> None:
        assert build(base_branch="release/1.0")["base_branch"] == "release/1.0"

    def test_the_study_note_the_criteria_and_the_shared_contracts_are_kept_unchanged(self) -> None:
        contract = build()
        assert contract["study_note"] == sample_study_note()
        assert contract["acceptance_criteria"] == sample_ticket()["acceptance_criteria"]
        assert contract["shared_contracts"] == sample_ticket()["shared_contracts"]

    def test_each_task_gets_the_role_of_its_agent_and_its_done_when_as_check(self) -> None:
        contract = build()
        for task in sample_graph():
            built = by_id(contract, str(task["id"]))
            assert built["role"] == ROLES[str(task["agent"])]
            assert built["check"] == task["done_when"]
            assert built["title"] == task["title"]
            assert built["depends_on"] == task["depends_on"]
            assert built["files"] == task["files"]
            assert built["failing_test"] is False

    def test_the_tasks_keep_the_order_of_the_graph(self) -> None:
        assert [task["id"] for task in tasks_of(build())] == ["K01", "K02", "K03", "K04"]

    def test_file_ownership_maps_each_role_to_the_sorted_union_of_its_files(self) -> None:
        assert build()["file_ownership"] == {
            "Backend Engineer": ["src/a.py", "src/b.py", "src/c.py"],
            "Frontend Engineer": ["frontend/app/view.vue"],
            "Test Engineer": ["tests/a_test.py", "tests/b_test.py"],
        }

    def test_a_file_in_the_tasks_of_two_roles_stays_under_both(self) -> None:
        graph = [*sample_graph(), a_task("K05", "frontend-implementer", ["src/a.py"], ["K01"])]
        ownership = dict(build(graph=graph)["file_ownership"])  # type: ignore[call-overload]
        assert "src/a.py" in ownership["Backend Engineer"]
        assert "src/a.py" in ownership["Frontend Engineer"]

    def test_a_role_with_no_task_is_absent(self) -> None:
        ownership = dict(build()["file_ownership"])  # type: ignore[call-overload]
        for role in ("Architect", "Code Reviewer", "Release Engineer"):
            assert role not in ownership

    def test_required_checks_hold_the_done_when_in_task_order_without_duplicates(self) -> None:
        assert build()["required_checks"] == ["pytest tests", "pytest src", "pnpm test"]

    def test_handoff_evidence_holds_the_four_default_items(self) -> None:
        evidence = list(build()["handoff_evidence"])  # type: ignore[call-overload]
        assert set(DEFAULT_EVIDENCE) <= set(evidence)

    def test_the_inputs_are_not_changed(self) -> None:
        graph = sample_graph()
        build(graph=graph)
        assert graph == sample_graph()
