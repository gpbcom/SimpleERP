# T1.07: Work contract and its approval

**Status:** ✅ Done · **Ticket:** [TICKET.md](TICKET.md) · **Choices and trade-offs:** [IMPLEMENTATION.md](IMPLEMENTATION.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🔭 What it does

- Builds the work contract of a ticket from the Architect's task graph: the tooling, not the agent, maps roles, gives each role its files and, for a bug, puts the failing test first.
- Checks the contract: a file owned by two roles, a file with no owner, a criterion with no task or no check, or a fix that does not follow the failing test is flagged.
- Runs the approval lifecycle: a maintainer approves, revises, refuses or accepts a gap with a `/contract` comment. An approval holds for one version and one digest. An agent or a non-maintainer is refused and audited.
- Refuses to start while the approval label is on, and gives worker jobs a reusable gate that stays closed until a valid approval exists.

## ⚙️ How it works

1. **Start:** `work-contract.yml` is dispatched for an issue. The `start` job runs `start` of the GitHub script, which refuses a ticket with the approval label or outside Ready and writes no contract: [`.github/workflows/work-contract.yml:19`](../../../.github/workflows/work-contract.yml#L19), [`.github/scripts/work_contract_github.py:182`](../../../.github/scripts/work_contract_github.py#L182).
2. **Architect:** the `architect` job calls the reusable agent workflow with `artifact_name` and `artifact_paths`, so the graph, the ticket terms and the study note are uploaded: [`.github/workflows/work-contract.yml:48`](../../../.github/workflows/work-contract.yml#L48), [`.github/workflows/agent.yml:144-150`](../../../.github/workflows/agent.yml#L144-L150).
3. **Build:** `propose` downloads the artifacts and builds the Draft contract. Roles come from the agents, files from the tasks, and a bug ticket gets its failing test first: [`.github/workflows/work-contract.yml:77`](../../../.github/workflows/work-contract.yml#L77), [`.claude/scripts/contracts/contract_build.py:100`](../../../.claude/scripts/contracts/contract_build.py#L100), [`.claude/scripts/contracts/contract_build.py:69`](../../../.claude/scripts/contracts/contract_build.py#L69).
4. **Check:** overlaps, unowned files, criterion gaps and test-first flags are collected by [`.claude/scripts/contracts/contract_check.py:195`](../../../.claude/scripts/contracts/contract_check.py#L195).
5. **Propose and post:** the contract moves to Proposed ([`.claude/scripts/contracts/contract_lifecycle.py:161`](../../../.claude/scripts/contracts/contract_lifecycle.py#L161)), is rendered as a comment ([`.claude/scripts/contracts/contract_render.py:120`](../../../.claude/scripts/contracts/contract_render.py#L120)) and posted ([`.github/scripts/work_contract_github.py:214`](../../../.github/scripts/work_contract_github.py#L214)). Only the bot's latest marker comment counts ([`.github/scripts/work_contract_github.py:106`](../../../.github/scripts/work_contract_github.py#L106)).
6. **Decide:** a `/contract` comment starts `decide`, one at a time per issue, the only job with `statuses: write`: [`.github/workflows/work-contract.yml:107-116`](../../../.github/workflows/work-contract.yml#L107-L116). The script checks the maintainer role ([`.github/scripts/work_contract_github.py:96`](../../../.github/scripts/work_contract_github.py#L96)), then [`.github/scripts/work_contract_github.py:227`](../../../.github/scripts/work_contract_github.py#L227) calls the lifecycle. The refusals run in order: actor, label and status (stops the run), state, version, comment, then overlap before open gaps ([`.claude/scripts/contracts/contract_lifecycle.py:179`](../../../.claude/scripts/contracts/contract_lifecycle.py#L179), [`.claude/scripts/contracts/contract_lifecycle.py:140`](../../../.claude/scripts/contracts/contract_lifecycle.py#L140)).
7. **Record:** an approval writes the commit status `work-contract/#<issue>` with version and digest: [`.github/scripts/work_contract_github.py:172`](../../../.github/scripts/work_contract_github.py#L172).
8. **Gate:** worker jobs call `work-contract-gate.yml`. It checks the status was created by the bot and matches ([`.github/scripts/work_contract_github.py:158`](../../../.github/scripts/work_contract_github.py#L158), [`.github/scripts/work_contract_github.py:263`](../../../.github/scripts/work_contract_github.py#L263)), then the digest, version, label and Ready ([`.claude/scripts/contracts/contract_lifecycle.py:246`](../../../.claude/scripts/contracts/contract_lifecycle.py#L246)). A change after approval returns the contract to Draft ([`.claude/scripts/contracts/contract_lifecycle.py:216`](../../../.claude/scripts/contracts/contract_lifecycle.py#L216)).

The command line over the scripts is [`.claude/scripts/contracts/work_contract.py:210`](../../../.claude/scripts/contracts/work_contract.py#L210).

```mermaid
flowchart LR
  S[start] --> A[architect] --> P[propose] --> D{decide}
  D -->|approve| ST[commit status] --> G[gate] --> W[worker jobs]
  D -->|revise| P
```

## 🧱 Files and lines changed

<!-- changes -->
| File | Change | Lines in the new version | Added | Removed |
| --- | --- | --- | --- | --- |
| [`.claude/scripts/contracts/contract_build.py`](../../../.claude/scripts/contracts/contract_build.py) | Added | [1-152](../../../.claude/scripts/contracts/contract_build.py#L1) | +152 | −0 |
| [`.claude/scripts/contracts/contract_check.py`](../../../.claude/scripts/contracts/contract_check.py) | Added | [1-219](../../../.claude/scripts/contracts/contract_check.py#L1) | +219 | −0 |
| [`.claude/scripts/contracts/contract_lifecycle.py`](../../../.claude/scripts/contracts/contract_lifecycle.py) | Added | [1-273](../../../.claude/scripts/contracts/contract_lifecycle.py#L1) | +273 | −0 |
| [`.claude/scripts/contracts/contract_render.py`](../../../.claude/scripts/contracts/contract_render.py) | Added | [1-197](../../../.claude/scripts/contracts/contract_render.py#L1) | +197 | −0 |
| [`.claude/scripts/contracts/work_contract.py`](../../../.claude/scripts/contracts/work_contract.py) | Added | [1-239](../../../.claude/scripts/contracts/work_contract.py#L1) | +239 | −0 |
| [`.github/scripts/work_contract_github.py`](../../../.github/scripts/work_contract_github.py) | Added | [1-320](../../../.github/scripts/work_contract_github.py#L1) | +320 | −0 |
| [`.github/workflows/agent.yml`](../../../.github/workflows/agent.yml) | Modified | [27-36](../../../.github/workflows/agent.yml#L27), [144-150](../../../.github/workflows/agent.yml#L144) | +17 | −0 |
| [`.github/workflows/work-contract-gate.yml`](../../../.github/workflows/work-contract-gate.yml) | Added | [1-38](../../../.github/workflows/work-contract-gate.yml#L1) | +38 | −0 |
| [`.github/workflows/work-contract.yml`](../../../.github/workflows/work-contract.yml) | Added | [1-128](../../../.github/workflows/work-contract.yml#L1) | +128 | −0 |
| [`docs/technical/operations/devops.md`](../../../docs/technical/operations/devops.md) | Modified | [25-60](../../../docs/technical/operations/devops.md#L25), [83](../../../docs/technical/operations/devops.md#L83) | +37 | −1 |
| [`tests/ci/work_contract/gh_world.py`](../../../tests/ci/work_contract/gh_world.py) | Added | [1-72](../../../tests/ci/work_contract/gh_world.py#L1) | +72 | −0 |
| [`tests/ci/work_contract/helpers.py`](../../../tests/ci/work_contract/helpers.py) | Added | [1-238](../../../tests/ci/work_contract/helpers.py#L1) | +238 | −0 |
| [`tests/ci/work_contract/test_contract_decide.py`](../../../tests/ci/work_contract/test_contract_decide.py) | Added | [1-123](../../../tests/ci/work_contract/test_contract_decide.py#L1) | +123 | −0 |
| [`tests/ci/work_contract/test_contract_github_gate.py`](../../../tests/ci/work_contract/test_contract_github_gate.py) | Added | [1-112](../../../tests/ci/work_contract/test_contract_github_gate.py#L1) | +112 | −0 |
| [`tests/ci/work_contract/test_contract_start.py`](../../../tests/ci/work_contract/test_contract_start.py) | Added | [1-83](../../../tests/ci/work_contract/test_contract_start.py#L1) | +83 | −0 |
| [`tests/ci/workflows/agent/test_agent_workflow.py`](../../../tests/ci/workflows/agent/test_agent_workflow.py) | Modified | [11](../../../tests/ci/workflows/agent/test_agent_workflow.py#L11), [45-53](../../../tests/ci/workflows/agent/test_agent_workflow.py#L45), [56-70](../../../tests/ci/workflows/agent/test_agent_workflow.py#L56) | +25 | −2 |
| [`tests/ci/workflows/test_workflow_security.py`](../../../tests/ci/workflows/test_workflow_security.py) | Modified | [36-37](../../../tests/ci/workflows/test_workflow_security.py#L36) | +2 | −0 |
| [`tests/ci/workflows/work_contract/test_work_contract_gate_workflow.py`](../../../tests/ci/workflows/work_contract/test_work_contract_gate_workflow.py) | Added | [1-53](../../../tests/ci/workflows/work_contract/test_work_contract_gate_workflow.py#L1) | +53 | −0 |
| [`tests/ci/workflows/work_contract/test_work_contract_workflow.py`](../../../tests/ci/workflows/work_contract/test_work_contract_workflow.py) | Added | [1-120](../../../tests/ci/workflows/work_contract/test_work_contract_workflow.py#L1) | +120 | −0 |
| [`tests/harness/work_contract/build/helpers.py`](../../../tests/harness/work_contract/build/helpers.py) | Added | [1-106](../../../tests/harness/work_contract/build/helpers.py#L1) | +106 | −0 |
| [`tests/harness/work_contract/build/test_contract_build.py`](../../../tests/harness/work_contract/build/test_contract_build.py) | Added | [1-111](../../../tests/harness/work_contract/build/test_contract_build.py#L1) | +111 | −0 |
| [`tests/harness/work_contract/build/test_contract_build_bug.py`](../../../tests/harness/work_contract/build/test_contract_build_bug.py) | Added | [1-36](../../../tests/harness/work_contract/build/test_contract_build_bug.py#L1) | +36 | −0 |
| [`tests/harness/work_contract/build/test_contract_build_refusals.py`](../../../tests/harness/work_contract/build/test_contract_build_refusals.py) | Added | [1-42](../../../tests/harness/work_contract/build/test_contract_build_refusals.py#L1) | +42 | −0 |
| [`tests/harness/work_contract/check/helpers.py`](../../../tests/harness/work_contract/check/helpers.py) | Added | [1-91](../../../tests/harness/work_contract/check/helpers.py#L1) | +91 | −0 |
| [`tests/harness/work_contract/check/test_contract_fields.py`](../../../tests/harness/work_contract/check/test_contract_fields.py) | Added | [1-83](../../../tests/harness/work_contract/check/test_contract_fields.py#L1) | +83 | −0 |
| [`tests/harness/work_contract/check/test_contract_gaps.py`](../../../tests/harness/work_contract/check/test_contract_gaps.py) | Added | [1-112](../../../tests/harness/work_contract/check/test_contract_gaps.py#L1) | +112 | −0 |
| [`tests/harness/work_contract/check/test_contract_overlaps.py`](../../../tests/harness/work_contract/check/test_contract_overlaps.py) | Added | [1-55](../../../tests/harness/work_contract/check/test_contract_overlaps.py#L1) | +55 | −0 |
| [`tests/harness/work_contract/cli/helpers.py`](../../../tests/harness/work_contract/cli/helpers.py) | Added | [1-137](../../../tests/harness/work_contract/cli/helpers.py#L1) | +137 | −0 |
| [`tests/harness/work_contract/cli/test_work_contract_cli.py`](../../../tests/harness/work_contract/cli/test_work_contract_cli.py) | Added | [1-243](../../../tests/harness/work_contract/cli/test_work_contract_cli.py#L1) | +243 | −0 |
| [`tests/harness/work_contract/cli/test_work_contract_roles.py`](../../../tests/harness/work_contract/cli/test_work_contract_roles.py) | Added | [1-60](../../../tests/harness/work_contract/cli/test_work_contract_roles.py#L1) | +60 | −0 |
| [`tests/harness/work_contract/lifecycle/helpers.py`](../../../tests/harness/work_contract/lifecycle/helpers.py) | Added | [1-131](../../../tests/harness/work_contract/lifecycle/helpers.py#L1) | +131 | −0 |
| [`tests/harness/work_contract/lifecycle/test_contract_approval.py`](../../../tests/harness/work_contract/lifecycle/test_contract_approval.py) | Added | [1-121](../../../tests/harness/work_contract/lifecycle/test_contract_approval.py#L1) | +121 | −0 |
| [`tests/harness/work_contract/lifecycle/test_contract_approval_refusals.py`](../../../tests/harness/work_contract/lifecycle/test_contract_approval_refusals.py) | Added | [1-100](../../../tests/harness/work_contract/lifecycle/test_contract_approval_refusals.py#L1) | +100 | −0 |
| [`tests/harness/work_contract/lifecycle/test_contract_gate.py`](../../../tests/harness/work_contract/lifecycle/test_contract_gate.py) | Added | [1-94](../../../tests/harness/work_contract/lifecycle/test_contract_gate.py#L1) | +94 | −0 |
| [`tests/harness/work_contract/lifecycle/test_contract_revision.py`](../../../tests/harness/work_contract/lifecycle/test_contract_revision.py) | Added | [1-78](../../../tests/harness/work_contract/lifecycle/test_contract_revision.py#L1) | +78 | −0 |
| [`tests/harness/work_contract/render/helpers.py`](../../../tests/harness/work_contract/render/helpers.py) | Added | [1-103](../../../tests/harness/work_contract/render/helpers.py#L1) | +103 | −0 |
| [`tests/harness/work_contract/render/test_contract_render.py`](../../../tests/harness/work_contract/render/test_contract_render.py) | Added | [1-104](../../../tests/harness/work_contract/render/test_contract_render.py#L1) | +104 | −0 |
| **37 files** | | | **+4255** | **−3** |
<!-- /changes -->

- [`.claude/scripts/contracts/`](../../../.claude/scripts/contracts/work_contract.py): build, check, lifecycle, render and the command line, in the order of the steps above.
- [`.github/scripts/work_contract_github.py`](../../../.github/scripts/work_contract_github.py), lines [`35-320`](../../../.github/scripts/work_contract_github.py#L35-L320): the GitHub side through `gh`: start, post, decide and gate.
- [`.github/workflows/work-contract.yml`](../../../.github/workflows/work-contract.yml) and [`.github/workflows/work-contract-gate.yml`](../../../.github/workflows/work-contract-gate.yml): the four jobs and the reusable gate.
- [`.github/workflows/agent.yml`](../../../.github/workflows/agent.yml), lines [`27-36`](../../../.github/workflows/agent.yml#L27-L36) and [`144-150`](../../../.github/workflows/agent.yml#L144-L150): an optional artifact upload for T1.04's workflow, so the Architect's files reach `propose`. Callers that pass no artifact are unchanged.
- [`docs/technical/operations/devops.md`](../../../docs/technical/operations/devops.md), lines [`25-60`](../../../docs/technical/operations/devops.md#L25-L60): the work contract section.
- [`tests/ci/workflows/test_workflow_security.py`](../../../tests/ci/workflows/test_workflow_security.py), lines [`36-37`](../../../tests/ci/workflows/test_workflow_security.py#L36-L37): the two new workflows join the expected list.
- [`tests/ci/workflows/agent/test_agent_workflow.py`](../../../tests/ci/workflows/agent/test_agent_workflow.py), lines [`56-70`](../../../tests/ci/workflows/agent/test_agent_workflow.py#L56-L70): the upload step.
- Tests: [`tests/harness/work_contract/`](../../../tests/harness/work_contract/build/test_contract_build.py), [`tests/ci/work_contract/`](../../../tests/ci/work_contract/test_contract_decide.py) and [`tests/ci/workflows/work_contract/`](../../../tests/ci/workflows/work_contract/test_work_contract_workflow.py) cover the ten acceptance criteria.

## 🧪 How to test it

```bash
uv run pytest tests/harness/work_contract -n 2
uv run pytest tests/ci/work_contract -n 2
uv run pytest tests/ci/workflows -n 2
uv run ruff check backend plugins sdk tests
```

## 🔗 Evidence

- [pytest](tests-evidences/pytest.txt): 2806 passed, 4 skipped.
- [ruff check](tests-evidences/ruff-check.txt), [ruff format](tests-evidences/ruff-format.txt) and [mypy](tests-evidences/mypy.txt): clean.
- [Folder structure with open tickets](tests-evidences/structure-with-open-tickets.txt), [ticket references](tests-evidences/ticket-refs.txt) and [plan view](tests-evidences/plan-view.txt): clean.

## 📝 Assumptions accepted

- K15: the upload step uses the same pinned `actions/upload-artifact` SHA (v7.0.2) as the other workflows.
- K15: the artifact is named `work-contract-architect`; `propose` downloads every artifact with merge-multiple, so the name is only a label.
- DevOps design page is linked although the roadmap row names none: it describes the team under a maintainer-approved contract.
- Criteria are the roadmap's "done when" plus those of UC-F25-29 and UC-F25-30 that fit `.claude` and `.github`; the screens go to T1.34.
- The start is refused in the `.github` workflow while the approval label is on, because BR-F25-23 asks the tooling to enforce it.

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| [`.github/workflows/work-contract.yml`](../../../.github/workflows/work-contract.yml), [`tests/ci/workflows/work_contract/test_work_contract_workflow.py`](../../../tests/ci/workflows/work_contract/test_work_contract_workflow.py) | The Architect gets only the issue number and cannot read the ticket (no `gh`, and `ticket.json` is never handed over). Download `work-contract-ticket` in the agent job, or pass the title and body in `prompt` marked as data (D417), and test it. |
| [`docs/technical/operations/devops.md`](../../../docs/technical/operations/devops.md) | The "Writing" bullet says the script refuses overlaps and gaps. In the code, `check` and `propose` flag them and the approval refuses them. Reword it. |
| [`.github/scripts/work_contract_github.py`](../../../.github/scripts/work_contract_github.py), [`tests/ci/work_contract/test_contract_decide.py`](../../../tests/ci/work_contract/test_contract_decide.py) | `/contract approve` with no version is refused as "version None". Say the version is missing and give the form `/contract approve <version>`. |
