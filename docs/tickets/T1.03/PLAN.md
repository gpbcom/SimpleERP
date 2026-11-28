# T1.03: Plan

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [D441](../../specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md)
- [BR-F25-07](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md)
- [📜 D434: Maintainers approve agents' work](../../specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md)
- [📜 D452: Repository maintainers apart from hosting engineers](../../specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md)
- [📝 UC-F25-12: Approve or refuse agents' tickets](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md)
- [🏗️ Development process](../../technical/delivery/development-process.md)
<!-- /ticket:specs -->

## Summary

T1.03 builds the approval label guard in `.github`. It is a Python script, `.github/scripts/approval_guard.py`, tested with a stand-in `gh` the way close_done.py is tested, plus a workflow, `.github/workflows/approval-guard.yml`, that runs the script on four triggers: the label events (`issues` labeled/unlabeled), the project-status event (`repository_dispatch` of type `projects_v2_item`), a scheduled sweep and `workflow_dispatch`. Whenever someone who is not a maintainer removes `needs-maintainer-approval`, the script puts it back and reports it (D441, BR-F25-07). Whenever the label is on and a card is outside 📥 Backlog, it moves the card back. A maintainer (U47) can remove the label, and the card is then free to go to Ready (UC-F25-12, D452). The plan has five tasks in three waves. Wave 1 has two test-writer tasks: K01 writes the script's behaviour tests for both events, and K02 writes the workflow-file tests and adds the new workflow to the expected list in test_workflow_security.py. Wave 2 has two implementer tasks that run in parallel: K03 writes the script and K04 writes the workflow. Their shared interface is fixed in the briefs. Wave 3 has one doc-writer task, K05, that documents the guard in the development-process design page. No folder with a README changes: `.github` READMEs are excluded by TKT-29 and `tests/` has none. So no README task is needed. No screen is touched.

## Assumptions

- The roadmap's 'put back within a minute' is read as a target for the workflow's reaction time, not a budget page; no budget is touched.
- D441 names harness ticket GH-23 (PR #24) as the builder of this workflow, pending until merged; this ticket is taken as that work and no earlier implementation is assumed.
- How the workflow tells a maintainer from another actor is not settled by the specs; the conservative option is taken: only repository maintainers (U47) count, every App and other actor is reverted.
- The ticket changes `.github` only, so it builds no screen (TKT-21 not triggered).
- The epic row has no own anchor in the phase page, so the epic link points to #epics.
- A .gitkeep was added in tests-evidences/ so the folder exists in git; no shell was available to run check_ticket.py or spec_ids.py, so link paths were checked by reading the pages.
- GitHub Actions has no trigger for Projects v2 item events. So the 'project-status event' of D441 reaches the workflow as `repository_dispatch` of type `projects_v2_item`, carrying the webhook payload as client_payload. A scheduled sweep every 5 minutes (the shortest cron GitHub runs) and `workflow_dispatch` catch every move no event reports. The webhook forwarder belongs to the Apps of T1.02 and is out of scope here.
- A maintainer (U47, D452) is a sender of type User whose repository collaborator role is admin or maintain. Every Bot sender is never a maintainer, the agents' and the intake's Apps included, as are a write collaborator and a non-collaborator. This is the conservative option the TICKET.md assumption takes.
- While the label is on, any status other than 📥 Backlog is reverted, whoever moved the card, a maintainer included. BR-F25-07 says 'Backlog is the only status allowed while the label is on'. A maintainer approves by removing the label first (UC-F25-12), and the card may then go to Ready.
- Adding the label to an issue whose card is outside Backlog moves the card to Backlog, for the same reason.
- 'Reports it' is read as a comment on the issue naming the actor and what was reverted, citing BR-F25-07 and D441, plus a line in the job summary.
- The workflow's GITHUB_TOKEN cannot reach a user-owned Projects v2 board. So the board is read and moved with a repository secret named PROJECT_TOKEN, a name the specifications do not give. Without it, the label is still put back, and the run prints an error naming the secret and fails.
- The board is the project of .claude/harness.json (owner gpbcom, owner_type user, 'SimpleERP roadmap'), its field `Status` and its option `📥 Backlog`, as .claude/scripts/github/board.py names them.
- The guard covers issues only, not pull requests: D434 and BR-F25-07 speak of agent-created features and tickets.
- The App logins used in the tests (`simpleerp-agents[bot]`, `simpleerp-intake[bot]`) are fixtures only. The script never names an App and judges every Bot alike.
- The roadmap's 'put back within a minute' (S05) applies to the label path, which reacts on the event itself, with a job timeout of 5 minutes. A status move with no forwarded event is reverted within one sweep interval.
- No README task is planned (TKT-29). The ticket changes `.github`, whose READMEs are excluded, and `tests/ci/`, which has no README. The only page documented is the design page docs/technical/delivery/development-process.md.

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02) | 2 of 2 |
| 2 | [K03](#k03), [K04](#k04) | 2 of 2 |
| 3 | [K05](#k05) | 1 of 1 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests of approval_guard.py: the label event and the project-status event | 🧪 test-writer | none | [K03](#k03) |
| 1 | [K02](#k02) Tests of the approval-guard.yml workflow file | 🧪 test-writer | none | [K04](#k04) |
| 2 | [K03](#k03) approval_guard.py: report and revert label removals and status moves | 🐍 implementer | [K01](#k01) | [K05](#k05) |
| 2 | [K04](#k04) approval-guard.yml: the workflow on label and project-status events | 🐍 implementer | [K02](#k02) | [K05](#k05) |
| 3 | [K05](#k05) Document the approval label guard in the development process page | 📝 doc-writer | [K03](#k03), [K04](#k04) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests of approval_guard.py: the label event and the project-status event"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests of the approval-guard.yml workflow file"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K03["K03 · 🐍 implementer<br/>approval_guard.py: report and revert label removals and status moves"]:::implementer
    K04["K04 · 🐍 implementer<br/>approval-guard.yml: the workflow on label and project-status events"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K05["K05 · 📝 doc-writer<br/>Document the approval label guard in the development process page"]:::doc_writer
  end
  K01 --> K03
  K02 --> K04
  K03 --> K05
  K04 --> K05
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests of approval_guard.py: the label event and the project-status event

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K03](#k03) |

**Files** (only this task may change them in its wave):

- `tests/ci/approval_guard/helpers.py`
- `tests/ci/approval_guard/guarding.py`
- `tests/ci/approval_guard/test_label_event.py`
- `tests/ci/approval_guard/test_status_event.py`

**Done when:** `uv run pytest tests/ci/approval_guard/test_label_event.py tests/ci/approval_guard/test_status_event.py --collect-only -q` exits 0, `uv run ruff check` and `uv run ruff format --check` pass on the four files, and the tests fail only because .github/scripts/approval_guard.py does not exist yet.

**Brief:**

Write the tests of `.github/scripts/approval_guard.py`, which K03 writes later. The script reports and reverts any removal of `needs-maintainer-approval`, and any status move made while the label is on.

Specifications applied: D441 (docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md), BR-F25-07 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md), D434 (docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md), D452 (docs/specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md), UC-F25-12 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md), and the design page docs/technical/delivery/development-process.md. The layout follows D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). Acceptance criteria 1 to 5 of docs/tickets/T1.03/TICKET.md apply.

Model the tests on tests/ci/close_done/ (helpers.py, closing.py, test_close_done.py). helpers.py holds a FAKE_GH stand-in written to tmp_path/bin/gh over a world.json: issues with state, labels and node_id; project cards with issue, project and status; projects with title, Status field id and options; collaborator roles. It logs every call with its GH_TOKEN, as tests/ci/release/helpers.py does. helpers.py also holds a `run_guard(tmp_path, world, event_name, event, env)` function. It writes the event JSON to a file and runs `sys.executable .github/scripts/approval_guard.py --repo gpbcom/SimpleERP --event-name <name> --event-path <file>` with PATH, GH_TOKEN=github-token, PROJECT_TOKEN=project-token (overridable, may be empty) and an optional GITHUB_STEP_SUMMARY. It returns a `Guarding` result (guarding.py, one class: result, world after, calls). You may change at most these 4 files. tests/ci/approval_guard/ holds 5 Python files in total with K02's file, so add none.

The script's protocol is fixed here, so that the tests and the script can be written apart:
- Board: read from .claude/harness.json (owner gpbcom, owner_type user, project_title "SimpleERP roadmap"). The field is `Status` and the only allowed option is `📥 Backlog`.
- Maintainer: the sender has `type` User and `api repos/<repo>/collaborators/<login>/permission` answers `role_name` admin or maintain. A non-zero exit (not a collaborator) or any other role means not a maintainer. Every Bot sender is never a maintainer, and the script makes no permission call for it.
- Every call is `gh api ...`. The script parses the JSON itself and never passes --jq or --paginate.
- Calls made with GH_TOKEN: (a) the permission call above; (b) `api -X POST repos/<repo>/issues/<n>/labels -f labels[]=needs-maintainer-approval --silent`; (c) `api -X POST repos/<repo>/issues/<n>/comments -f body=<report> --silent`; (d) the sweep, `api graphql` with a query holding `issues(first:100` filtered on the label and OPEN, returning `data.repository.issues{nodes{number} pageInfo{hasNextPage endCursor}}`.
- Calls made with GH_TOKEN set to PROJECT_TOKEN: (e) a query holding `projectItems(` (vars owner, name, -F number) returning `data.repository.issue{number state labels{nodes{name}} projectItems{nodes{id project{id title} fieldValueByName{name optionId}}}}`; (f) a query holding `node(id:` (var item) returning `data.node{id project{id title} fieldValueByName{name optionId} content{number state repository{nameWithOwner} labels{nodes{name}}}}`; (g) a query holding `projectsV2(` (vars owner, title) returning `data.user.projectsV2.nodes[]{id title field{id options{id name}}}`; (h) a mutation holding `updateProjectV2ItemFieldValue` (vars project, item, field, option).

Test cases (names as sentences, one Test class per file):

test_label_event.py, class TestLabelEvent:
- The agents' App (sender `simpleerp-agents[bot]`, type Bot) removes the label: the label is put back with GH_TOKEN, and a comment names the sender and the label (AC1).
- The intake App (`simpleerp-intake[bot]`) gets the same (AC3).
- A write collaborator, or someone who is not a collaborator, is reverted.
- A maintainer, role maintain or admin (parametrize), removes it: no write call (AC4).
- Removing another label makes no gh call.
- A label removal whose card was moved meanwhile also moves the card back to Backlog.
- Adding the label while the card is in ✅ Ready moves it to Backlog and reports it.
- A Bot gets no permission call.
- An empty PROJECT_TOKEN still puts the label back, exits 1 and names PROJECT_TOKEN.
- The report is appended to GITHUB_STEP_SUMMARY.

test_status_event.py, class TestStatusEvent. Events are `repository_dispatch` with action `projects_v2_item` and client_payload holding projects_v2_item.node_id, content_type Issue and sender:
- The agents' App, the intake App or a non-maintainer moves a labelled card to Ready: it goes back to 📥 Backlog with PROJECT_TOKEN, and a comment names the sender (AC2, AC3).
- A maintainer's move while the label is on is reverted too, because Backlog is the only status allowed.
- Once the label is removed, a move to Ready is left alone (AC4).
- A card already in Backlog, a card of another project, an issue of another repository, a DraftIssue and a deleted card are left alone.
- The sweep (event `schedule`, and `workflow_dispatch`) moves back only the labelled cards outside Backlog, and running it again writes nothing.
- An empty PROJECT_TOKEN exits 1 and moves nothing.

Together the two files cover both events (AC5). Follow AGENT.md, "Tests" and "Typing": no `|` unions, no Any, one class per file, no mocks, a real subprocess with the stand-in gh. Tests come first (TKT-4).

### <a id="k02"></a>K02: Tests of the approval-guard.yml workflow file

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K04](#k04) |

**Files** (only this task may change them in its wave):

- `tests/ci/approval_guard/test_approval_guard_workflow.py`
- `tests/ci/workflows/test_workflow_security.py`

**Done when:** `uv run pytest tests/ci/approval_guard/test_approval_guard_workflow.py tests/ci/workflows/test_workflow_security.py --collect-only -q` exits 0, ruff check and ruff format --check pass on both files, and the tests fail only because .github/workflows/approval-guard.yml does not exist yet.

**Brief:**

Write the tests of the workflow file `.github/workflows/approval-guard.yml`, which K04 writes later. It runs on the label events and the project-status events and calls `.github/scripts/approval_guard.py`.

Specifications applied: D441 (docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md), BR-F25-07 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md), D434 (docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md), and the design page docs/technical/delivery/development-process.md. The layout follows D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). AC5 of docs/tickets/T1.03/TICKET.md says the tests cover both events.

In tests/ci/approval_guard/test_approval_guard_workflow.py, write one class TestApprovalGuardWorkflow that uses the helpers of tests/ci/workflows/helpers.py (workflow, triggers, jobs, steps, runs), as tests/ci/workflows/test_gitflow_workflows.py does. Assert that:
- `issues` types hold labeled and unlabeled (the label event).
- `repository_dispatch` types == ["projects_v2_item"] (the project-status event). GitHub Actions has no Projects v2 trigger.
- `schedule` has one cron and `workflow_dispatch` is present (the sweep).
- The job `guard` has permissions == {"contents": "read", "issues": "write"}.
- Its `if` names `needs-maintainer-approval` and `github.event_name`.
- Its timeout-minutes is at most 5.
- The workflow's concurrency has cancel-in-progress False.
- Its checkout step uses actions/checkout with persist-credentials false.
- The step env has GH_TOKEN == "${{ secrets.GITHUB_TOKEN }}", PROJECT_TOKEN == "${{ secrets.PROJECT_TOKEN }}" and REPO == "${{ github.repository }}".
- The run calls `.github/scripts/approval_guard.py` with `--repo "$REPO" --event-name "$GITHUB_EVENT_NAME" --event-path "$GITHUB_EVENT_PATH"`.
- No `${{` appears in any run.

In tests/ci/workflows/test_workflow_security.py, add "approval-guard.yml" to EXPECTED and keep the list sorted, so it goes first, before automerge.yml. The existing pinning, version-comment, read-only and injection tests then cover the new workflow. Do not add a file to tests/ci/workflows/: it already holds 5 Python files. Follow AGENT.md, "Tests" and "Typing". Tests come first (TKT-4).

### <a id="k03"></a>K03: approval_guard.py: report and revert label removals and status moves

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01) | [K05](#k05) |

**Files** (only this task may change them in its wave):

- `.github/scripts/approval_guard.py`

**Done when:** `uv run pytest tests/ci/approval_guard/test_label_event.py tests/ci/approval_guard/test_status_event.py -n 2` passes, `uv run ruff check .github/scripts/approval_guard.py` and `uv run ruff format --check .github/scripts/approval_guard.py` pass, and `uv run pytest tests/conventions -n 2` still passes.

**Brief:**

Write `.github/scripts/approval_guard.py`. Model its shape on .github/scripts/close_done.py: a module docstring, a USAGE text, one class ApprovalGuard with banners and Google docstrings, and a `main(argv)` with argparse, which is allowed in .github.

Specifications applied: D441 (docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md), BR-F25-07 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md), D434 (docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md), D452 (docs/specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md), UC-F25-12 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md), and docs/technical/delivery/development-process.md. The layout follows D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

Command: `python3 .github/scripts/approval_guard.py --repo <owner/name> --event-name <issues|repository_dispatch|schedule|workflow_dispatch> --event-path <webhook payload file>`. Environment: GH_TOKEN, PROJECT_TOKEN, and GITHUB_STEP_SUMMARY when set.

Make the tests of K01 pass. Follow the protocol their stand-in gh in tests/ci/approval_guard/helpers.py implements, and do not change the tests:
- Board: read .claude/harness.json from the repository root (parents[2] of the script): owner, owner_type (user or organization, choosing `user(login:)` or `organization(login:)`) and project_title. The field is `Status` and the only allowed option is `📥 Backlog`, as in .claude/scripts/github/board.py STATUSES.
- Maintainer: sender type User and collaborator `role_name` admin or maintain. A Bot is never a maintainer, and the script makes no permission call for it.
- Calls: (a) to (d) with GH_TOKEN, and (e) to (h) with GH_TOKEN set to PROJECT_TOKEN, exactly as K01's brief lists them. Never --jq or --paginate. Page the GraphQL sweep through pageInfo.

Behaviour:
1. issues/unlabeled of the label by a non-maintainer: put the label back, comment a report (actor login in backticks, what was reverted, BR-F25-07 and D441 cited), then move any card of the board that is outside Backlog back to it. A maintainer: write nothing.
2. issues/labeled with the label: move any card outside Backlog back and report it.
3. Any other label or action: no gh call.
4. repository_dispatch with action projects_v2_item: client_payload is the projects_v2_item webhook payload. Ignore non-Issue content and the deleted action. Read the card with (f). If the card is on the board, the issue is open in this repository, the label is on and the status is not Backlog: read the field with (g), move it with (h) and report it, whoever the sender is, because Backlog is the only status allowed while the label is on.
5. schedule or workflow_dispatch: sweep every open labelled issue the same way, the report saying the sweep found it.
6. An empty PROJECT_TOKEN: skip the project calls, still put the label back, print a `::error::` line naming PROJECT_TOKEN and exit 1.
7. Running again writes nothing twice.
8. Append each report to GITHUB_STEP_SUMMARY when set.
9. Any other failed gh call: exit non-zero with its stderr.

Rules: AGENT.md "Typing" (no `|` unions anywhere, as in tests/conventions; no Any; JSON typed as close_done.py does), "Imports" (group comments), constants as ClassVar, sync methods before async ones, British English and no em dashes. Report each choice where a real alternative existed (TKT-14).

### <a id="k04"></a>K04: approval-guard.yml: the workflow on label and project-status events

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K02](#k02) | [K05](#k05) |

**Files** (only this task may change them in its wave):

- `.github/workflows/approval-guard.yml`

**Done when:** `uv run pytest tests/ci/approval_guard/test_approval_guard_workflow.py tests/ci/workflows/test_workflow_security.py -n 2` passes.

**Brief:**

Write `.github/workflows/approval-guard.yml`, named `approval-guard`. Open it with a header comment citing D441 and BR-F25-07, as automerge.yml cites its rules.

Specifications applied: D441 (docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md), BR-F25-07 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md), D434 (docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md), and docs/technical/delivery/development-process.md. The layout follows D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

Triggers:
- `issues: types [labeled, unlabeled]` (the label event).
- `repository_dispatch: types [projects_v2_item]`: the project-status event, forwarded with the webhook payload as client_payload, since GitHub Actions has no Projects v2 trigger.
- `schedule` cron "*/5 * * * *" and `workflow_dispatch`: the sweep that catches any move no event reported.

Top-level permissions: `contents: read`. Concurrency: group `approval-guard-${{ github.event.issue.number || github.run_id }}`, cancel-in-progress false.

One job `guard`:
- `if: github.event_name != 'issues' || github.event.label.name == 'needs-maintainer-approval'`
- runs-on ubuntu-latest, timeout-minutes 5
- permissions {contents: read, issues: write}
- Steps: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1 with persist-credentials false, the same pin as automerge.yml. Then one step with env GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}, PROJECT_TOKEN: ${{ secrets.PROJECT_TOKEN }} and REPO: ${{ github.repository }}, whose run is `python3 "${GITHUB_WORKSPACE:-.}/.github/scripts/approval_guard.py" --repo "$REPO" --event-name "$GITHUB_EVENT_NAME" --event-path "$GITHUB_EVENT_PATH"`.
- Never write `${{` inside a run.

The script is written by K03 in the same wave; its command line is fixed as above. Make the tests of K02 pass without changing them.

### <a id="k05"></a>K05: Document the approval label guard in the development process page

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 3 | [K03](#k03), [K04](#k04) | none |

**Files** (only this task may change them in its wave):

- `docs/technical/delivery/development-process.md`

**Done when:** `grep -n 'approval-guard.yml' docs/technical/delivery/development-process.md` finds the new sentences, `grep -n 'PROJECT_TOKEN' docs/technical/delivery/development-process.md` finds the secret, and both new relative links resolve to existing files.

**Brief:**

In docs/technical/delivery/development-process.md, section "Tracking", extend the bullet on customer issues. It already says that one created by an agent carries `needs-maintainer-approval` and stays in Backlog until a maintainer removes the label. Add, in 2 to 4 plain British English sentences, how that is enforced:
- The workflow `.github/workflows/approval-guard.yml` and its script `.github/scripts/approval_guard.py` put the label back and report it (a comment on the issue and the job summary) when anyone but a repository maintainer (U47, a collaborator with the admin or maintain role) removes it. The agents' and the intake's Apps are never maintainers.
- While the label is on, any card moved out of 📥 Backlog is moved back.
- The workflow runs on the label events, on the forwarded `projects_v2_item` event and on a sweep every 5 minutes.
- It needs the secret PROJECT_TOKEN to reach the board, and fails with a message naming it when the secret is missing.

Link D441 (docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md) and BR-F25-07 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md) with paths relative to the page. Also apply D434 (docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md), D452 (docs/specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md) and UC-F25-12 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md). Read the integrated script and workflow first, and write only what they do (TKT-8). No em dashes. Change nothing else in the page, and no page of docs/specs/.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests of approval_guard.py: the label event and the project-status event",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/ci/approval_guard/helpers.py",
      "tests/ci/approval_guard/guarding.py",
      "tests/ci/approval_guard/test_label_event.py",
      "tests/ci/approval_guard/test_status_event.py"
    ],
    "brief": "Write the tests of `.github/scripts/approval_guard.py`, which K03 writes later. The script reports and reverts any removal of `needs-maintainer-approval`, and any status move made while the label is on.\n\nSpecifications applied: D441 (docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md), BR-F25-07 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md), D434 (docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md), D452 (docs/specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md), UC-F25-12 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md), and the design page docs/technical/delivery/development-process.md. The layout follows D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). Acceptance criteria 1 to 5 of docs/tickets/T1.03/TICKET.md apply.\n\nModel the tests on tests/ci/close_done/ (helpers.py, closing.py, test_close_done.py). helpers.py holds a FAKE_GH stand-in written to tmp_path/bin/gh over a world.json: issues with state, labels and node_id; project cards with issue, project and status; projects with title, Status field id and options; collaborator roles. It logs every call with its GH_TOKEN, as tests/ci/release/helpers.py does. helpers.py also holds a `run_guard(tmp_path, world, event_name, event, env)` function. It writes the event JSON to a file and runs `sys.executable .github/scripts/approval_guard.py --repo gpbcom/SimpleERP --event-name <name> --event-path <file>` with PATH, GH_TOKEN=github-token, PROJECT_TOKEN=project-token (overridable, may be empty) and an optional GITHUB_STEP_SUMMARY. It returns a `Guarding` result (guarding.py, one class: result, world after, calls). You may change at most these 4 files. tests/ci/approval_guard/ holds 5 Python files in total with K02's file, so add none.\n\nThe script's protocol is fixed here, so that the tests and the script can be written apart:\n- Board: read from .claude/harness.json (owner gpbcom, owner_type user, project_title \"SimpleERP roadmap\"). The field is `Status` and the only allowed option is `📥 Backlog`.\n- Maintainer: the sender has `type` User and `api repos/<repo>/collaborators/<login>/permission` answers `role_name` admin or maintain. A non-zero exit (not a collaborator) or any other role means not a maintainer. Every Bot sender is never a maintainer, and the script makes no permission call for it.\n- Every call is `gh api ...`. The script parses the JSON itself and never passes --jq or --paginate.\n- Calls made with GH_TOKEN: (a) the permission call above; (b) `api -X POST repos/<repo>/issues/<n>/labels -f labels[]=needs-maintainer-approval --silent`; (c) `api -X POST repos/<repo>/issues/<n>/comments -f body=<report> --silent`; (d) the sweep, `api graphql` with a query holding `issues(first:100` filtered on the label and OPEN, returning `data.repository.issues{nodes{number} pageInfo{hasNextPage endCursor}}`.\n- Calls made with GH_TOKEN set to PROJECT_TOKEN: (e) a query holding `projectItems(` (vars owner, name, -F number) returning `data.repository.issue{number state labels{nodes{name}} projectItems{nodes{id project{id title} fieldValueByName{name optionId}}}}`; (f) a query holding `node(id:` (var item) returning `data.node{id project{id title} fieldValueByName{name optionId} content{number state repository{nameWithOwner} labels{nodes{name}}}}`; (g) a query holding `projectsV2(` (vars owner, title) returning `data.user.projectsV2.nodes[]{id title field{id options{id name}}}`; (h) a mutation holding `updateProjectV2ItemFieldValue` (vars project, item, field, option).\n\nTest cases (names as sentences, one Test class per file):\n\ntest_label_event.py, class TestLabelEvent:\n- The agents' App (sender `simpleerp-agents[bot]`, type Bot) removes the label: the label is put back with GH_TOKEN, and a comment names the sender and the label (AC1).\n- The intake App (`simpleerp-intake[bot]`) gets the same (AC3).\n- A write collaborator, or someone who is not a collaborator, is reverted.\n- A maintainer, role maintain or admin (parametrize), removes it: no write call (AC4).\n- Removing another label makes no gh call.\n- A label removal whose card was moved meanwhile also moves the card back to Backlog.\n- Adding the label while the card is in ✅ Ready moves it to Backlog and reports it.\n- A Bot gets no permission call.\n- An empty PROJECT_TOKEN still puts the label back, exits 1 and names PROJECT_TOKEN.\n- The report is appended to GITHUB_STEP_SUMMARY.\n\ntest_status_event.py, class TestStatusEvent. Events are `repository_dispatch` with action `projects_v2_item` and client_payload holding projects_v2_item.node_id, content_type Issue and sender:\n- The agents' App, the intake App or a non-maintainer moves a labelled card to Ready: it goes back to 📥 Backlog with PROJECT_TOKEN, and a comment names the sender (AC2, AC3).\n- A maintainer's move while the label is on is reverted too, because Backlog is the only status allowed.\n- Once the label is removed, a move to Ready is left alone (AC4).\n- A card already in Backlog, a card of another project, an issue of another repository, a DraftIssue and a deleted card are left alone.\n- The sweep (event `schedule`, and `workflow_dispatch`) moves back only the labelled cards outside Backlog, and running it again writes nothing.\n- An empty PROJECT_TOKEN exits 1 and moves nothing.\n\nTogether the two files cover both events (AC5). Follow AGENT.md, \"Tests\" and \"Typing\": no `|` unions, no Any, one class per file, no mocks, a real subprocess with the stand-in gh. Tests come first (TKT-4).",
    "done_when": "`uv run pytest tests/ci/approval_guard/test_label_event.py tests/ci/approval_guard/test_status_event.py --collect-only -q` exits 0, `uv run ruff check` and `uv run ruff format --check` pass on the four files, and the tests fail only because .github/scripts/approval_guard.py does not exist yet.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests of the approval-guard.yml workflow file",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/ci/approval_guard/test_approval_guard_workflow.py",
      "tests/ci/workflows/test_workflow_security.py"
    ],
    "brief": "Write the tests of the workflow file `.github/workflows/approval-guard.yml`, which K04 writes later. It runs on the label events and the project-status events and calls `.github/scripts/approval_guard.py`.\n\nSpecifications applied: D441 (docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md), BR-F25-07 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md), D434 (docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md), and the design page docs/technical/delivery/development-process.md. The layout follows D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). AC5 of docs/tickets/T1.03/TICKET.md says the tests cover both events.\n\nIn tests/ci/approval_guard/test_approval_guard_workflow.py, write one class TestApprovalGuardWorkflow that uses the helpers of tests/ci/workflows/helpers.py (workflow, triggers, jobs, steps, runs), as tests/ci/workflows/test_gitflow_workflows.py does. Assert that:\n- `issues` types hold labeled and unlabeled (the label event).\n- `repository_dispatch` types == [\"projects_v2_item\"] (the project-status event). GitHub Actions has no Projects v2 trigger.\n- `schedule` has one cron and `workflow_dispatch` is present (the sweep).\n- The job `guard` has permissions == {\"contents\": \"read\", \"issues\": \"write\"}.\n- Its `if` names `needs-maintainer-approval` and `github.event_name`.\n- Its timeout-minutes is at most 5.\n- The workflow's concurrency has cancel-in-progress False.\n- Its checkout step uses actions/checkout with persist-credentials false.\n- The step env has GH_TOKEN == \"${{ secrets.GITHUB_TOKEN }}\", PROJECT_TOKEN == \"${{ secrets.PROJECT_TOKEN }}\" and REPO == \"${{ github.repository }}\".\n- The run calls `.github/scripts/approval_guard.py` with `--repo \"$REPO\" --event-name \"$GITHUB_EVENT_NAME\" --event-path \"$GITHUB_EVENT_PATH\"`.\n- No `${{` appears in any run.\n\nIn tests/ci/workflows/test_workflow_security.py, add \"approval-guard.yml\" to EXPECTED and keep the list sorted, so it goes first, before automerge.yml. The existing pinning, version-comment, read-only and injection tests then cover the new workflow. Do not add a file to tests/ci/workflows/: it already holds 5 Python files. Follow AGENT.md, \"Tests\" and \"Typing\". Tests come first (TKT-4).",
    "done_when": "`uv run pytest tests/ci/approval_guard/test_approval_guard_workflow.py tests/ci/workflows/test_workflow_security.py --collect-only -q` exits 0, ruff check and ruff format --check pass on both files, and the tests fail only because .github/workflows/approval-guard.yml does not exist yet.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "approval_guard.py: report and revert label removals and status moves",
    "agent": "implementer",
    "depends_on": [
      "K01"
    ],
    "files": [
      ".github/scripts/approval_guard.py"
    ],
    "brief": "Write `.github/scripts/approval_guard.py`. Model its shape on .github/scripts/close_done.py: a module docstring, a USAGE text, one class ApprovalGuard with banners and Google docstrings, and a `main(argv)` with argparse, which is allowed in .github.\n\nSpecifications applied: D441 (docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md), BR-F25-07 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md), D434 (docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md), D452 (docs/specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md), UC-F25-12 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md), and docs/technical/delivery/development-process.md. The layout follows D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nCommand: `python3 .github/scripts/approval_guard.py --repo <owner/name> --event-name <issues|repository_dispatch|schedule|workflow_dispatch> --event-path <webhook payload file>`. Environment: GH_TOKEN, PROJECT_TOKEN, and GITHUB_STEP_SUMMARY when set.\n\nMake the tests of K01 pass. Follow the protocol their stand-in gh in tests/ci/approval_guard/helpers.py implements, and do not change the tests:\n- Board: read .claude/harness.json from the repository root (parents[2] of the script): owner, owner_type (user or organization, choosing `user(login:)` or `organization(login:)`) and project_title. The field is `Status` and the only allowed option is `📥 Backlog`, as in .claude/scripts/github/board.py STATUSES.\n- Maintainer: sender type User and collaborator `role_name` admin or maintain. A Bot is never a maintainer, and the script makes no permission call for it.\n- Calls: (a) to (d) with GH_TOKEN, and (e) to (h) with GH_TOKEN set to PROJECT_TOKEN, exactly as K01's brief lists them. Never --jq or --paginate. Page the GraphQL sweep through pageInfo.\n\nBehaviour:\n1. issues/unlabeled of the label by a non-maintainer: put the label back, comment a report (actor login in backticks, what was reverted, BR-F25-07 and D441 cited), then move any card of the board that is outside Backlog back to it. A maintainer: write nothing.\n2. issues/labeled with the label: move any card outside Backlog back and report it.\n3. Any other label or action: no gh call.\n4. repository_dispatch with action projects_v2_item: client_payload is the projects_v2_item webhook payload. Ignore non-Issue content and the deleted action. Read the card with (f). If the card is on the board, the issue is open in this repository, the label is on and the status is not Backlog: read the field with (g), move it with (h) and report it, whoever the sender is, because Backlog is the only status allowed while the label is on.\n5. schedule or workflow_dispatch: sweep every open labelled issue the same way, the report saying the sweep found it.\n6. An empty PROJECT_TOKEN: skip the project calls, still put the label back, print a `::error::` line naming PROJECT_TOKEN and exit 1.\n7. Running again writes nothing twice.\n8. Append each report to GITHUB_STEP_SUMMARY when set.\n9. Any other failed gh call: exit non-zero with its stderr.\n\nRules: AGENT.md \"Typing\" (no `|` unions anywhere, as in tests/conventions; no Any; JSON typed as close_done.py does), \"Imports\" (group comments), constants as ClassVar, sync methods before async ones, British English and no em dashes. Report each choice where a real alternative existed (TKT-14).",
    "done_when": "`uv run pytest tests/ci/approval_guard/test_label_event.py tests/ci/approval_guard/test_status_event.py -n 2` passes, `uv run ruff check .github/scripts/approval_guard.py` and `uv run ruff format --check .github/scripts/approval_guard.py` pass, and `uv run pytest tests/conventions -n 2` still passes.",
    "wave": 2
  },
  {
    "id": "K04",
    "title": "approval-guard.yml: the workflow on label and project-status events",
    "agent": "implementer",
    "depends_on": [
      "K02"
    ],
    "files": [
      ".github/workflows/approval-guard.yml"
    ],
    "brief": "Write `.github/workflows/approval-guard.yml`, named `approval-guard`. Open it with a header comment citing D441 and BR-F25-07, as automerge.yml cites its rules.\n\nSpecifications applied: D441 (docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md), BR-F25-07 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md), D434 (docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md), and docs/technical/delivery/development-process.md. The layout follows D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nTriggers:\n- `issues: types [labeled, unlabeled]` (the label event).\n- `repository_dispatch: types [projects_v2_item]`: the project-status event, forwarded with the webhook payload as client_payload, since GitHub Actions has no Projects v2 trigger.\n- `schedule` cron \"*/5 * * * *\" and `workflow_dispatch`: the sweep that catches any move no event reported.\n\nTop-level permissions: `contents: read`. Concurrency: group `approval-guard-${{ github.event.issue.number || github.run_id }}`, cancel-in-progress false.\n\nOne job `guard`:\n- `if: github.event_name != 'issues' || github.event.label.name == 'needs-maintainer-approval'`\n- runs-on ubuntu-latest, timeout-minutes 5\n- permissions {contents: read, issues: write}\n- Steps: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1 with persist-credentials false, the same pin as automerge.yml. Then one step with env GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}, PROJECT_TOKEN: ${{ secrets.PROJECT_TOKEN }} and REPO: ${{ github.repository }}, whose run is `python3 \"${GITHUB_WORKSPACE:-.}/.github/scripts/approval_guard.py\" --repo \"$REPO\" --event-name \"$GITHUB_EVENT_NAME\" --event-path \"$GITHUB_EVENT_PATH\"`.\n- Never write `${{` inside a run.\n\nThe script is written by K03 in the same wave; its command line is fixed as above. Make the tests of K02 pass without changing them.",
    "done_when": "`uv run pytest tests/ci/approval_guard/test_approval_guard_workflow.py tests/ci/workflows/test_workflow_security.py -n 2` passes.",
    "wave": 2
  },
  {
    "id": "K05",
    "title": "Document the approval label guard in the development process page",
    "agent": "doc-writer",
    "depends_on": [
      "K03",
      "K04"
    ],
    "files": [
      "docs/technical/delivery/development-process.md"
    ],
    "brief": "In docs/technical/delivery/development-process.md, section \"Tracking\", extend the bullet on customer issues. It already says that one created by an agent carries `needs-maintainer-approval` and stays in Backlog until a maintainer removes the label. Add, in 2 to 4 plain British English sentences, how that is enforced:\n- The workflow `.github/workflows/approval-guard.yml` and its script `.github/scripts/approval_guard.py` put the label back and report it (a comment on the issue and the job summary) when anyone but a repository maintainer (U47, a collaborator with the admin or maintain role) removes it. The agents' and the intake's Apps are never maintainers.\n- While the label is on, any card moved out of 📥 Backlog is moved back.\n- The workflow runs on the label events, on the forwarded `projects_v2_item` event and on a sweep every 5 minutes.\n- It needs the secret PROJECT_TOKEN to reach the board, and fails with a message naming it when the secret is missing.\n\nLink D441 (docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md) and BR-F25-07 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md) with paths relative to the page. Also apply D434 (docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md), D452 (docs/specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md) and UC-F25-12 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md). Read the integrated script and workflow first, and write only what they do (TKT-8). No em dashes. Change nothing else in the page, and no page of docs/specs/.",
    "done_when": "`grep -n 'approval-guard.yml' docs/technical/delivery/development-process.md` finds the new sentences, `grep -n 'PROJECT_TOKEN' docs/technical/delivery/development-process.md` finds the secret, and both new relative links resolve to existing files.",
    "wave": 3
  }
]
```

</details>
