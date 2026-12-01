# T1.23: Revisions from maintainers' comments

**Status:** ✅ Done · **Ticket:** [TICKET.md](TICKET.md) · **Choices and trade-offs:** [IMPLEMENTATION.md](IMPLEMENTATION.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🔭 What it does

- A maintainer comments `/approve [reason]`, `/refuse <reason>` or `/revise <request>` on the first line of a comment on an agent's issue or pull request.
- An approval or a refusal is kept as a comment that names the maintainer, the decision, the reason and when. A refusal closes the target, so the declined request stays public.
- A revision starts the agents again on the pull request's own branch. When the run ends, the maintainer is asked to review. Nothing is merged.
- A comment from anyone but a maintainer starts nothing. A revision that cannot be made goes back to the maintainer.

## ⚙️ How it works

1. **Trigger:** the workflow runs on each created issue comment, in [`.github/workflows/revisions.yml:8-10`](../../../.github/workflows/revisions.yml#L8-L10).
2. **Gate:** the `gate` job checks out the default branch, so the scripts are the trusted ones, in [`.github/workflows/revisions.yml:36-39`](../../../.github/workflows/revisions.yml#L36-L39). It runs the comment script and exposes its outputs, in [`.github/workflows/revisions.yml:40-51`](../../../.github/workflows/revisions.yml#L40-L51).
3. **Parse:** the first line is matched against the command pattern ([`maintainer_comment.py:38`](../../../.github/scripts/erp_ci/revisions/maintainer_comment/maintainer_comment.py#L38)) by [`maintainer_comment.py:61`](../../../.github/scripts/erp_ci/revisions/maintainer_comment/maintainer_comment.py#L61). The body is only parsed, never passed to a shell.
4. **Scope and author:** [`maintainer_comment.py:120`](../../../.github/scripts/erp_ci/revisions/maintainer_comment/maintainer_comment.py#L120) decides. It ignores a comment on work that is not the agents' ([`maintainer_comment.py:78`](../../../.github/scripts/erp_ci/revisions/maintainer_comment/maintainer_comment.py#L78)). A maintainer is a collaborator with role `admin` or `maintain`, and never a bot, in [`maintainer_gate.py:49`](../../../.github/scripts/erp_ci/revisions/maintainer_comment/maintainer_gate.py#L49).
5. **Target of a revision:** a pull request is read by [`revision_finder.py:74`](../../../.github/scripts/erp_ci/revisions/maintainer_comment/revision_finder.py#L74), an issue by [`revision_finder.py:94`](../../../.github/scripts/erp_ci/revisions/maintainer_comment/revision_finder.py#L94), which needs exactly one open pull request of the agents. A fork, a missing pull request or an empty request makes the decision `stuck`, in [`maintainer_comment.py:90`](../../../.github/scripts/erp_ci/revisions/maintainer_comment/maintainer_comment.py#L90).
6. **Record:** for `approve` and `refuse`, the `record` job in [`.github/workflows/revisions.yml:53-87`](../../../.github/workflows/revisions.yml#L53-L87) runs [`record_approval.py:153`](../../../.github/scripts/erp_ci/revisions/record_approval/record_approval.py#L153). A refusal without a reason is answered by a request for one. A comment already recorded is skipped. Otherwise one comment with a hidden JSON record is posted, and a refusal closes the target ([`record_approval.py:95`](../../../.github/scripts/erp_ci/revisions/record_approval/record_approval.py#L95)).
7. **Revise:** the `revise` job in [`.github/workflows/revisions.yml:89-111`](../../../.github/workflows/revisions.yml#L89-L111) calls [`agent.yml`](../../../.github/workflows/agent.yml). The branch goes in through the new `ref` input ([`agent.yml:47`](../../../.github/workflows/agent.yml#L47)), which the checkout uses ([`agent.yml:126`](../../../.github/workflows/agent.yml#L126)). The agent may only run git status, diff, add, commit and push, in [`.github/workflows/revisions.yml:109`](../../../.github/workflows/revisions.yml#L109).
8. **Report:** the `report` job in [`.github/workflows/revisions.yml:113-157`](../../../.github/workflows/revisions.yml#L113-L157) picks `stuck`, `success` or `failure` in shell ([`.github/workflows/revisions.yml:139-145`](../../../.github/workflows/revisions.yml#L139-L145)), then runs [`report_revision.py:128`](../../../.github/scripts/erp_ci/revisions/report_revision/report_revision.py#L128). If the head moved, it comments and requests the maintainer's review ([`report_revision.py:81`](../../../.github/scripts/erp_ci/revisions/report_revision/report_revision.py#L81)). Otherwise it sends the matter back to the maintainer ([`report_revision.py:107`](../../../.github/scripts/erp_ci/revisions/report_revision/report_revision.py#L107)).

```mermaid
flowchart LR
  C[Comment] --> G[gate]
  G -->|approve or refuse| R[record]
  G -->|revise| V[revise via agent.yml]
  G -->|stuck| P[report]
  V --> P
```

## 🧱 Files and lines changed

<!-- changes -->
| File | Change | Lines in the new version | Added | Removed |
| --- | --- | --- | --- | --- |
| [`.github/scripts/erp_ci/revisions/maintainer_comment/__init__.py`](../../../.github/scripts/erp_ci/revisions/maintainer_comment/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/revisions/maintainer_comment/commands/__init__.py`](../../../.github/scripts/erp_ci/revisions/maintainer_comment/commands/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/revisions/maintainer_comment/commands/maintainer_comment_command.py`](../../../.github/scripts/erp_ci/revisions/maintainer_comment/commands/maintainer_comment_command.py) | Added | [1-97](../../../.github/scripts/erp_ci/revisions/maintainer_comment/commands/maintainer_comment_command.py#L1) | +97 | −0 |
| [`.github/scripts/erp_ci/revisions/maintainer_comment/json_reader.py`](../../../.github/scripts/erp_ci/revisions/maintainer_comment/json_reader.py) | Added | [1-57](../../../.github/scripts/erp_ci/revisions/maintainer_comment/json_reader.py#L1) | +57 | −0 |
| [`.github/scripts/erp_ci/revisions/maintainer_comment/maintainer_comment.py`](../../../.github/scripts/erp_ci/revisions/maintainer_comment/maintainer_comment.py) | Added | [1-152](../../../.github/scripts/erp_ci/revisions/maintainer_comment/maintainer_comment.py#L1) | +152 | −0 |
| [`.github/scripts/erp_ci/revisions/maintainer_comment/maintainer_gate.py`](../../../.github/scripts/erp_ci/revisions/maintainer_comment/maintainer_gate.py) | Added | [1-69](../../../.github/scripts/erp_ci/revisions/maintainer_comment/maintainer_gate.py#L1) | +69 | −0 |
| [`.github/scripts/erp_ci/revisions/maintainer_comment/models/__init__.py`](../../../.github/scripts/erp_ci/revisions/maintainer_comment/models/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/revisions/maintainer_comment/models/comment_decision.py`](../../../.github/scripts/erp_ci/revisions/maintainer_comment/models/comment_decision.py) | Added | [1-63](../../../.github/scripts/erp_ci/revisions/maintainer_comment/models/comment_decision.py#L1) | +63 | −0 |
| [`.github/scripts/erp_ci/revisions/maintainer_comment/models/revision_target.py`](../../../.github/scripts/erp_ci/revisions/maintainer_comment/models/revision_target.py) | Added | [1-20](../../../.github/scripts/erp_ci/revisions/maintainer_comment/models/revision_target.py#L1) | +20 | −0 |
| [`.github/scripts/erp_ci/revisions/maintainer_comment/revision_finder.py`](../../../.github/scripts/erp_ci/revisions/maintainer_comment/revision_finder.py) | Added | [1-125](../../../.github/scripts/erp_ci/revisions/maintainer_comment/revision_finder.py#L1) | +125 | −0 |
| [`.github/scripts/erp_ci/revisions/record_approval/__init__.py`](../../../.github/scripts/erp_ci/revisions/record_approval/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/revisions/record_approval/commands/__init__.py`](../../../.github/scripts/erp_ci/revisions/record_approval/commands/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/revisions/record_approval/commands/record_approval_command.py`](../../../.github/scripts/erp_ci/revisions/record_approval/commands/record_approval_command.py) | Added | [1-66](../../../.github/scripts/erp_ci/revisions/record_approval/commands/record_approval_command.py#L1) | +66 | −0 |
| [`.github/scripts/erp_ci/revisions/record_approval/models/__init__.py`](../../../.github/scripts/erp_ci/revisions/record_approval/models/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/revisions/record_approval/models/approval_record.py`](../../../.github/scripts/erp_ci/revisions/record_approval/models/approval_record.py) | Added | [1-25](../../../.github/scripts/erp_ci/revisions/record_approval/models/approval_record.py#L1) | +25 | −0 |
| [`.github/scripts/erp_ci/revisions/record_approval/record_approval.py`](../../../.github/scripts/erp_ci/revisions/record_approval/record_approval.py) | Added | [1-192](../../../.github/scripts/erp_ci/revisions/record_approval/record_approval.py#L1) | +192 | −0 |
| [`.github/scripts/erp_ci/revisions/report_revision/__init__.py`](../../../.github/scripts/erp_ci/revisions/report_revision/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/revisions/report_revision/commands/__init__.py`](../../../.github/scripts/erp_ci/revisions/report_revision/commands/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/revisions/report_revision/commands/report_revision_command.py`](../../../.github/scripts/erp_ci/revisions/report_revision/commands/report_revision_command.py) | Added | [1-92](../../../.github/scripts/erp_ci/revisions/report_revision/commands/report_revision_command.py#L1) | +92 | −0 |
| [`.github/scripts/erp_ci/revisions/report_revision/models/__init__.py`](../../../.github/scripts/erp_ci/revisions/report_revision/models/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/revisions/report_revision/report_revision.py`](../../../.github/scripts/erp_ci/revisions/report_revision/report_revision.py) | Added | [1-148](../../../.github/scripts/erp_ci/revisions/report_revision/report_revision.py#L1) | +148 | −0 |
| [`.github/scripts/revisions/maintainer_comment.py`](../../../.github/scripts/revisions/maintainer_comment.py) | Added | [1-11](../../../.github/scripts/revisions/maintainer_comment.py#L1) | +11 | −0 |
| [`.github/scripts/revisions/record_approval.py`](../../../.github/scripts/revisions/record_approval.py) | Added | [1-11](../../../.github/scripts/revisions/record_approval.py#L1) | +11 | −0 |
| [`.github/scripts/revisions/report_revision.py`](../../../.github/scripts/revisions/report_revision.py) | Added | [1-11](../../../.github/scripts/revisions/report_revision.py#L1) | +11 | −0 |
| [`.github/workflows/agent.yml`](../../../.github/workflows/agent.yml) | Modified | [47-51](../../../.github/workflows/agent.yml#L47), [126](../../../.github/workflows/agent.yml#L126) | +6 | −0 |
| [`.github/workflows/ci.yml`](../../../.github/workflows/ci.yml) | Modified | [14-15](../../../.github/workflows/ci.yml#L14) | +2 | −0 |
| [`.github/workflows/revisions.yml`](../../../.github/workflows/revisions.yml) | Added | [1-157](../../../.github/workflows/revisions.yml#L1) | +157 | −0 |
| [`docs/technical/delivery/ci-cd-and-stages.md`](../../../docs/technical/delivery/ci-cd-and-stages.md) | Modified | [128](../../../docs/technical/delivery/ci-cd-and-stages.md#L128), [135-136](../../../docs/technical/delivery/ci-cd-and-stages.md#L135) | +3 | −0 |
| [`tests/ci/maintainer_comment/helpers.py`](../../../tests/ci/maintainer_comment/helpers.py) | Added | [1-185](../../../tests/ci/maintainer_comment/helpers.py#L1) | +185 | −0 |
| [`tests/ci/maintainer_comment/test_comment_commands.py`](../../../tests/ci/maintainer_comment/test_comment_commands.py) | Added | [1-94](../../../tests/ci/maintainer_comment/test_comment_commands.py#L1) | +94 | −0 |
| [`tests/ci/maintainer_comment/test_maintainer_recognition.py`](../../../tests/ci/maintainer_comment/test_maintainer_recognition.py) | Added | [1-59](../../../tests/ci/maintainer_comment/test_maintainer_recognition.py#L1) | +59 | −0 |
| [`tests/ci/maintainer_comment/test_revision_branch.py`](../../../tests/ci/maintainer_comment/test_revision_branch.py) | Added | [1-76](../../../tests/ci/maintainer_comment/test_revision_branch.py#L1) | +76 | −0 |
| [`tests/ci/maintainer_comment/world.py`](../../../tests/ci/maintainer_comment/world.py) | Added | [1-17](../../../tests/ci/maintainer_comment/world.py#L1) | +17 | −0 |
| [`tests/ci/record_approval/helpers.py`](../../../tests/ci/record_approval/helpers.py) | Added | [1-113](../../../tests/ci/record_approval/helpers.py#L1) | +113 | −0 |
| [`tests/ci/record_approval/test_approval_record.py`](../../../tests/ci/record_approval/test_approval_record.py) | Added | [1-62](../../../tests/ci/record_approval/test_approval_record.py#L1) | +62 | −0 |
| [`tests/ci/record_approval/test_refusal.py`](../../../tests/ci/record_approval/test_refusal.py) | Added | [1-53](../../../tests/ci/record_approval/test_refusal.py#L1) | +53 | −0 |
| [`tests/ci/record_approval/world.py`](../../../tests/ci/record_approval/world.py) | Added | [1-60](../../../tests/ci/record_approval/world.py#L1) | +60 | −0 |
| [`tests/ci/report_revision/helpers.py`](../../../tests/ci/report_revision/helpers.py) | Added | [1-83](../../../tests/ci/report_revision/helpers.py#L1) | +83 | −0 |
| [`tests/ci/report_revision/test_report_revision.py`](../../../tests/ci/report_revision/test_report_revision.py) | Added | [1-117](../../../tests/ci/report_revision/test_report_revision.py#L1) | +117 | −0 |
| [`tests/ci/report_revision/world.py`](../../../tests/ci/report_revision/world.py) | Added | [1-43](../../../tests/ci/report_revision/world.py#L1) | +43 | −0 |
| [`tests/ci/workflows/agent/test_agent_workflow.py`](../../../tests/ci/workflows/agent/test_agent_workflow.py) | Modified | [55](../../../tests/ci/workflows/agent/test_agent_workflow.py#L55) | +1 | −0 |
| [`tests/ci/workflows/revisions/test_revisions_workflow.py`](../../../tests/ci/workflows/revisions/test_revisions_workflow.py) | Added | [1-198](../../../tests/ci/workflows/revisions/test_revisions_workflow.py#L1) | +198 | −0 |
| [`tests/ci/workflows/test_ci_workflow.py`](../../../tests/ci/workflows/test_ci_workflow.py) | Modified | [29](../../../tests/ci/workflows/test_ci_workflow.py#L29) | +1 | −1 |
| [`tests/ci/workflows/test_workflow_security.py`](../../../tests/ci/workflows/test_workflow_security.py) | Modified | [36](../../../tests/ci/workflows/test_workflow_security.py#L36) | +1 | −0 |
| **44 files** | | | **+2470** | **−1** |
<!-- /changes -->

- [`.github/workflows/revisions.yml`](../../../.github/workflows/revisions.yml), lines [`1-157`](../../../.github/workflows/revisions.yml#L1-L157): the new workflow with its four jobs. Its `revise` job asks for `contents: read` and `id-token: write` only (lines 92-94) and passes only the App key (lines 110-111).
- [`.github/workflows/agent.yml`](../../../.github/workflows/agent.yml), lines [`47-51`](../../../.github/workflows/agent.yml#L47-L51) and [`126`](../../../.github/workflows/agent.yml#L126): the optional `ref` input, empty by default, so other callers keep the default checkout.
- [`.github/workflows/ci.yml`](../../../.github/workflows/ci.yml), lines [`14-15`](../../../.github/workflows/ci.yml#L14-L15): the checks also run on pushes to `feature/**` and `bugfix/**`, so a revised agent branch is checked.
- [`.github/scripts/revisions/`](../../../.github/scripts/revisions/maintainer_comment.py): three thin command files, one per script, that only run a command class.
- [`.github/scripts/erp_ci/revisions/maintainer_comment/`](../../../.github/scripts/erp_ci/revisions/maintainer_comment/maintainer_comment.py): the gate (parse, maintainer test, target finder, JSON reader, decision and target models).
- [`.github/scripts/erp_ci/revisions/record_approval/`](../../../.github/scripts/erp_ci/revisions/record_approval/record_approval.py): the approval record, refusal and closing.
- [`.github/scripts/erp_ci/revisions/report_revision/`](../../../.github/scripts/erp_ci/revisions/report_revision/report_revision.py): the announcement or the hand-back.
- [`docs/technical/delivery/ci-cd-and-stages.md`](../../../docs/technical/delivery/ci-cd-and-stages.md), lines [`128`](../../technical/delivery/ci-cd-and-stages.md#L128) and [`135`](../../technical/delivery/ci-cd-and-stages.md#L135): the workflow's row and the paragraph linking it to its use cases.
- [`tests/ci/maintainer_comment/`](../../../tests/ci/maintainer_comment/test_comment_commands.py), [`tests/ci/record_approval/`](../../../tests/ci/record_approval/test_approval_record.py), [`tests/ci/report_revision/`](../../../tests/ci/report_revision/test_report_revision.py): tests of each script against fake GitHub answers.
- [`tests/ci/workflows/revisions/test_revisions_workflow.py`](../../../tests/ci/workflows/revisions/test_revisions_workflow.py): tests of the workflow's triggers, permissions, secrets, allowed tools and prompt. The edits to [`test_agent_workflow.py`](../../../tests/ci/workflows/agent/test_agent_workflow.py), [`test_ci_workflow.py`](../../../tests/ci/workflows/test_ci_workflow.py) and [`test_workflow_security.py`](../../../tests/ci/workflows/test_workflow_security.py) follow the new input, triggers and workflow.

## 🧪 How to test it

```bash
uv run pytest tests/ci/maintainer_comment tests/ci/record_approval tests/ci/report_revision -n 2
uv run pytest tests/ci/workflows -n 2
```

The first shows the three scripts, the second the workflows' shape.

## 🔗 Evidence

- [pytest](tests-evidences/pytest.txt): 5329 passed, 4 skipped.
- [ruff check](tests-evidences/ruff-check.txt) and [ruff format](tests-evidences/ruff-format.txt): the lint and format checks.
- [mypy](tests-evidences/mypy.txt): the type check.
- [onto develop](tests-evidences/onto-develop.txt): the checks on the ticket's changes merged onto `origin/develop`.
- [ticket refs](tests-evidences/ticket-refs.txt): the ticket's links resolve.

## 📝 Assumptions accepted

None.

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| [`.github/workflows/revisions.yml`](../../../.github/workflows/revisions.yml), [`tests/ci/workflows/revisions/test_revisions_workflow.py`](../../../tests/ci/workflows/revisions/test_revisions_workflow.py) | Add a `problem` output taken from the comment step to the gate outputs. Set `PROBLEM` from that output in the report job. Add `problem` to OUTPUTS in the workflow test. |
| [`.github/workflows/ci.yml`](../../../.github/workflows/ci.yml), [`tests/ci/workflows/test_ci_workflow.py`](../../../tests/ci/workflows/test_ci_workflow.py), [`tests/ci/workflows/revisions/test_revisions_workflow.py`](../../../tests/ci/workflows/revisions/test_revisions_workflow.py) | Drop the `feature/**` and `bugfix/**` push triggers and the matching test changes. Test instead that `ci.yml` runs on `pull_request` to develop, which covers the checks of a revised agent pull request. |
| [`docs/technical/delivery/ci-cd-and-stages.md`](../../../docs/technical/delivery/ci-cd-and-stages.md) | Add a Settings sentence naming `DEVOPS_AGENTS_LOGIN`, and say that the comment commands are `/approve [reason]`, `/refuse <reason>` and `/revise <request>` on the first line of a comment. |
| [`.github/workflows/revisions.yml`](../../../.github/workflows/revisions.yml), [`tests/ci/workflows/revisions/test_revisions_workflow.py`](../../../tests/ci/workflows/revisions/test_revisions_workflow.py) | Keep the stable prompt branch-free ("Commit and push only to the pull request's own branch, named below, never to another one."), move the branch name into `prompt`, and update test_the_revise_prompt_names_the_branch_and_forbids_other_pushes so it reads the branch from `prompt`. |
| [`.github/workflows/revisions.yml`](../../../.github/workflows/revisions.yml) | Narrow the allowed tool to a `git push origin HEAD:<branch>` rule that names the gate's branch, or add a workflow step that checks after the run that only that branch moved. Add a test for whichever is chosen. |
