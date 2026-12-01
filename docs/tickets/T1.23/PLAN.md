# T1.23: Revisions from maintainers' comments, plan

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [🗃️ E-F25-08 Approval](../../specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md)
- [📝 UC-F25-12 Approve or refuse agents' tickets](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md)
- [📝 UC-F25-13 Ask the agents for changes](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md)
- [🔀 FL-F25-04 Approve and govern](../../specs/02-functional/f25-devops-agents/flows/fl-f25-04-approve-and-govern.md)
- [🗃️ E-F25-05 Agent pull request](../../specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md)
- [📏 BR-F25-05 Agents never merge or deploy](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md)
- [📏 BR-F25-07 Approval before Ready](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md)
- [📏 BR-F25-17 Declined requests stay public as votes](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md)
- [📜 D434 Maintainers approve agents' work](../../specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md)
- [📜 D437 DevOps agents live in the CI](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md)
- [🏗️ Repository layout](../../technical/architecture/repository-layout.md)
- [S-F25-12](../../specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-12-approvals.md)
- [S-F25-13](../../specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-13-revisions.md)
<!-- /ticket:specs -->

## Summary

T1.23 adds a `.github` workflow, `revisions.yml`, that runs on a new comment on an issue or a pull request. A maintainer (U47) uses it to approve or refuse an agent's ticket, or to ask for changes. Three standard-library scripts in `.github/scripts/revisions/`, each a command file that runs its class of `.github/scripts/erp_ci/revisions/` (TKT-33), do the work. `maintainer_comment.py` checks who wrote the comment and what it asks: a comment from anyone else gives `none`. `record_approval.py` keeps the E-F25-08 approval (ticket, maintainer, decision, reason, when) as a record comment, and on a refusal declines the issue as not planned while keeping it public. `report_revision.py` either leaves a revised pull request for the maintainer's review, never merged, or tells the maintainer when the agents are stuck. The revision itself runs through T1.04's reusable agent workflow, on the same branch. Wave 1 has four test-writer tasks (K01 to K04), one per behaviour. Wave 2 has the three script implementers (K05 to K07), each after its own tests. Wave 3 is the workflow (K08), which needs its test and the three scripts. Wave 4 is a doc-writer row on the CI/CD design page (K09). No front end and no README folder is touched: `.github` READMEs are excluded and `tests/` has none.

## Assumptions

- The specifications do not say how a maintainer is recognised in a comment; the conservative option is that only repository maintainers (U47, D434) count and any other author starts nothing.
- E-F25-08 lists ticket, maintainer, decision and reason only; the time of the decision is taken from the comment's own date.
- Criteria 5 and 6 are read from the generic acceptance criteria and main and error flows of UC-F25-13.
- No budget is given to this ticket; no screen is built (S-F25-12 and S-F25-13 are built by T1.33), so TICKET.md says so.
- Epic E1.6 has no own anchor on the phase page, so it links to the epics section; tests-evidences holds a .gitkeep.
- The specifications give no comment syntax. A maintainer acts with a command on the first non-empty line of a new comment: `/approve [reason]`, `/refuse <reason>` or `/revise <request>`. Any other comment, even a maintainer's, starts nothing.
- A maintainer (U47, D434) is a collaborator whose permission `role_name` is `admin` or `maintain`. Bots, the agents' and the intake's Apps included, are never maintainers. When GitHub cannot be read, the author counts as not a maintainer. The reviewer should check that T1.03's guard uses the same test.
- An agent's work is an issue that carries `needs-maintainer-approval`, or an issue or pull request whose author is the agents' App. The App's login comes from a repository variable `DEVOPS_AGENTS_LOGIN`, set where T1.02's App is installed. That name is not in the specifications.
- Only `issue_comment` `created` events trigger the workflow. Edited comments and pull request review comments start nothing.
- The E-F25-08 approval is kept on GitHub, in this ticket's `.github` area, as a record comment with a hidden JSON marker: ticket, maintainer, decision, reason (`-` when none), decided_at and the source comment. `decided_at` is the comment's `created_at`. Sending it to the closed devops service is not part of this ticket.
- An approval only records. The workflow does not remove `needs-maintainer-approval` and does not move the card to Ready. D434 and BR-F25-05 leave both to the maintainer, and T1.03's guard would revert a removal made by the workflow's bot.
- A refusal closes the issue as `not_planned`, without locking, deleting or transferring it, so it stays public (BR-F25-17). A refused pull request is closed without a merge and keeps its branch. A refusal without a reason records nothing and asks the maintainer for one. The public vote list is E1.7's.
- A revision asked on an issue revises the one open pull request by the agents that closes that issue. If there is none or several, or the pull request comes from a fork (D442), the agents are stuck and the maintainer is told.
- The revision runs through T1.04's reusable agent workflow (`workflow_call` with a `prompt` input), on the pull request's branch. If that workflow takes no branch input, K08 reports blocked (TKT-19) and does not edit T1.04's file.
- A revision counts as stuck when the revision job fails, or when it succeeds but the pull request's head commit did not change. Either way the maintainer is mentioned with the run's link (UC-F25-13 2e).
- The checks of a revised branch are those `ci.yml` already runs on a push to a GitFlow branch. The agents push with their App's token from T1.02, which, unlike `GITHUB_TOKEN`, starts workflows.
- `tests/ci/workflows/test_workflow_security.py` gets `revisions.yml` added to `EXPECTED`, beside the workflows of T1.03 and T1.04. The new workflow tests go in `tests/ci/workflows/revisions/`, because `tests/ci/workflows/` already holds five Python files.
- `.github` READMEs are excluded by TKT-29 and `tests/` has none, so no README task is planned. The documentation task updates the design page `docs/technical/delivery/ci-cd-and-stages.md` only.

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04) | 4 of 4 |
| 2 | [K05](#k05), [K06](#k06), [K07](#k07) | 3 of 3 |
| 3 | [K08](#k08) | 1 of 1 |
| 4 | [K09](#k09) | 1 of 1 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests: who and what a comment asks (maintainer gate, commands, revision branch) | 🧪 test-writer | none | [K05](#k05) |
| 1 | [K02](#k02) Tests: the approval record and the refusal | 🧪 test-writer | none | [K06](#k06) |
| 1 | [K03](#k03) Tests: the revisions workflow and its place among the workflows | 🧪 test-writer | none | [K08](#k08) |
| 1 | [K04](#k04) Tests: the revision outcome, back to the maintainer | 🧪 test-writer | none | [K07](#k07) |
| 2 | [K05](#k05) Script: maintainer_comment.py, the maintainer gate and the command | 🐍 implementer | [K01](#k01) | [K08](#k08) |
| 2 | [K06](#k06) Script: record_approval.py, the E-F25-08 approval and the refusal | 🐍 implementer | [K02](#k02) | [K08](#k08) |
| 2 | [K07](#k07) Script: report_revision.py, the revised pull request left for review or the matter sent back | 🐍 implementer | [K04](#k04) | [K08](#k08) |
| 3 | [K08](#k08) Workflow: revisions.yml, maintainers' comments to approvals and revision runs | 🐍 implementer | [K03](#k03), [K05](#k05), [K06](#k06), [K07](#k07) | [K09](#k09) |
| 4 | [K09](#k09) Docs: the revisions workflow on the CI/CD design page | 📝 doc-writer | [K08](#k08) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests: who and what a comment asks (maintainer gate, commands, revision branch)"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests: the approval record and the refusal"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests: the revisions workflow and its place among the workflows"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Tests: the revision outcome, back to the maintainer"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K05["K05 · 🐍 implementer<br/>Script: maintainer_comment.py, the maintainer gate and the command"]:::implementer
    K06["K06 · 🐍 implementer<br/>Script: record_approval.py, the E-F25-08 approval and the refusal"]:::implementer
    K07["K07 · 🐍 implementer<br/>Script: report_revision.py, the revised pull request left for review or the matter sent back"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K08["K08 · 🐍 implementer<br/>Workflow: revisions.yml, maintainers' comments to approvals and revision runs"]:::implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K09["K09 · 📝 doc-writer<br/>Docs: the revisions workflow on the CI/CD design page"]:::doc_writer
  end
  K01 --> K05
  K02 --> K06
  K04 --> K07
  K03 --> K08
  K05 --> K08
  K06 --> K08
  K07 --> K08
  K08 --> K09
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests: who and what a comment asks (maintainer gate, commands, revision branch)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K05](#k05) |

**Files** (only this task may change them in its wave):

- `tests/ci/maintainer_comment/helpers.py`
- `tests/ci/maintainer_comment/world.py`
- `tests/ci/maintainer_comment/test_maintainer_recognition.py`
- `tests/ci/maintainer_comment/test_comment_commands.py`
- `tests/ci/maintainer_comment/test_revision_branch.py`

**Done when:** `uv run pytest tests/ci/maintainer_comment -n 2` collects every test, and they fail only because `.github/scripts/revisions/maintainer_comment.py` does not exist yet. `uv run ruff check tests/ci/maintainer_comment` and `uv run ruff format --check tests/ci/maintainer_comment` pass, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Write the tests of `.github/scripts/revisions/maintainer_comment.py`, which K05 writes. It reads one `issue_comment` event and decides what a comment asks for. Do not write the script.

Specifications to apply:
- UC-F25-12 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md
- UC-F25-13 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md
- FL-F25-04 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-04-approve-and-govern.md
- BR-F25-07 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md
- D434 docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md (only a repository maintainer U47 counts)
- E-F25-05 docs/specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md
- D437 docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md
- the build study's Trigger row: docs/specs/02-functional/f25-devops-agents/build-study.md ("maintainers' comments start revisions")

Ticket: docs/tickets/T1.23/TICKET.md, criteria 1, 2 and 6.

The script's interface (the contract K05 implements):
- Command: `python3 .github/scripts/revisions/maintainer_comment.py --repo <owner/name> --event <path of the event JSON> --output <file> [--agents-login <login>]`.
- It reads from the payload `comment.body`, `comment.user.login`, `comment.user.type`, `comment.created_at`, `comment.html_url`, `issue.number`, `issue.labels[].name`, `issue.user.login`, and `issue.pull_request`, which is present when the target is a pull request.
- It appends `key=value` lines to `--output`, in the `$GITHUB_OUTPUT` format, with the heredoc form `key<<DELIM ... DELIM` for multi-line values. The keys are:
  - `decision`: `approve`, `refuse`, `revise`, `stuck` or `none`
  - `number`
  - `kind`: `issue` or `pull_request`
  - `maintainer`
  - `decided_at`: the comment's `created_at`
  - `reason`: for an approval or a refusal, the text after the command
  - `request`: for a revision, the text of the request
  - `branch`
  - `pull_request`: the number of the pull request being revised
  - `head_sha`
  - `comment_url`
  - `problem`: why nothing starts, or why the agents are stuck
- It exits 0 in every case, `none` included. It reads GitHub only through `gh`:
  - `gh api repos/<repo>/collaborators/<login>/permission`, which answers `{"role_name":...,"permission":...}`
  - `gh api repos/<repo>/pulls/<n>`, read for `head.ref`, `head.sha`, `head.repo.full_name` and `user.login`
  - `gh api graphql` with `-F number=<n>`, querying `issue(number:){ closedByPullRequestsReferences(first:10, includeClosedPrs:false){ nodes{ number headRefName headRefOid headRepository{ nameWithOwner } author{ login } } } }`

Behaviours to test:
- `test_maintainer_recognition.py`, class `TestMaintainerRecognition` (criterion 2):
  - Only `role_name` `admin` or `maintain` counts as a maintainer.
  - `write`, `triage`, `read` and a user who is not a collaborator give `decision=none`.
  - A `comment.user.type` of `Bot`, or a login ending in `[bot]`, is never a maintainer, the agents' and the intake's Apps included. Assert that no permission call is made for it.
  - A failing `gh` call gives `none` and still exits 0. When the answer is unknown, nothing starts.
- `test_comment_commands.py`, class `TestCommentCommands`:
  - A maintainer's first non-empty line `/approve [reason]`, `/refuse <reason>` or `/revise <request>` gives `approve`, `refuse` or `revise`.
  - The command is case-insensitive and may have leading spaces.
  - The reason and the request are kept, multi-line included, and `decided_at` and `maintainer` are written.
  - Any other comment, even a maintainer's, gives `none`.
  - A target that is not an agent's work gives `none`. Agent's work means that the issue carries `needs-maintainer-approval`, or that its author is `--agents-login`.
- `test_revision_branch.py`, class `TestRevisionBranch` (criteria 1 and 6):
  - A `/revise` on an agent's pull request whose head repository is this repository gives `branch`, `head_sha` and `pull_request`.
  - A `/revise` on a pull request from a fork gives `stuck` with a `problem` (D442: no job from a fork runs on the isolated runners).
  - A `/revise` on an issue takes the branch of the one open pull request by `--agents-login` that closes the issue.
  - No such pull request, or more than one, gives `stuck` with a `problem`.

Layout (AGENT.md, Tests):
- `helpers.py` holds the functions: a stand-in `gh` script, written into `tmp_path` and put first on `PATH`, that answers from a `world.json` and logs every call to `calls.jsonl`, as `tests/ci/close_done/helpers.py` does; builders of event payloads; and a `run_maintainer_comment(tmp_path, world, event, *args)` that runs the script with `sys.executable` and returns the parsed outputs.
- `world.py` holds the one result class, as `tests/ci/close_done/closing.py` does.
- One `Test<Subject>` class per file, test names as sentences, no `__init__.py`, never `unittest.mock`.
- No type written with `|`, at most five Python files in the folder, `from __future__ import annotations` first.

### <a id="k02"></a>K02: Tests: the approval record and the refusal

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K06](#k06) |

**Files** (only this task may change them in its wave):

- `tests/ci/record_approval/helpers.py`
- `tests/ci/record_approval/world.py`
- `tests/ci/record_approval/test_approval_record.py`
- `tests/ci/record_approval/test_refusal.py`

**Done when:** `uv run pytest tests/ci/record_approval -n 2` collects every test, and they fail only because `.github/scripts/revisions/record_approval.py` does not exist yet. `uv run ruff check tests/ci/record_approval` and `uv run ruff format --check tests/ci/record_approval` pass, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Write the tests of `.github/scripts/revisions/record_approval.py`, which K06 writes. It keeps a maintainer's decision as an E-F25-08 approval and carries out a refusal. Do not write the script.

Specifications to apply:
- E-F25-08 docs/specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md (fields ticket, maintainer, decision, reason)
- UC-F25-12 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md
- BR-F25-07 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md
- BR-F25-17 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- BR-F25-05 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md
- D434 docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md

Ticket: docs/tickets/T1.23/TICKET.md, criteria 3 and 4, and its assumption that the time is the comment's own date.

The script's interface (the contract K06 implements):
- Command: `python3 .github/scripts/revisions/record_approval.py --repo <owner/name> --number <n> --kind issue|pull_request --decision approve|refuse --maintainer <login> --decided-at <ISO time> --comment-url <url> [--reason <text>]`.
- It uses `gh` only:
  - list the comments: `gh api repos/<repo>/issues/<n>/comments --paginate`
  - post a comment: `gh api repos/<repo>/issues/<n>/comments -f body=<text>`
  - close an issue: `gh api -X PATCH repos/<repo>/issues/<n> -f state=closed -f state_reason=not_planned`
  - close a pull request: `gh api -X PATCH repos/<repo>/pulls/<n> -f state=closed`
- The record comment holds a sentence for people and a hidden marker on its own line: `<!-- simpleerp-approval: {json} -->`. The JSON keys are:
  - `ticket`: `#<n>`
  - `maintainer`
  - `decision`: `approved` or `refused`
  - `reason`: `-` when none was given, as in E-F25-08's example
  - `decided_at`
  - `comment`: the source comment's URL

Behaviours to test:
- `test_approval_record.py`, class `TestApprovalRecord` (criterion 4):
  - An approval posts one record whose marker parses as JSON, with the maintainer and `decided_at` given and every field above.
  - An approval changes nothing else. It never removes `needs-maintainer-approval`, never closes, merges or moves anything, and makes no `-X PATCH`, `-X DELETE`, label, merge or project call. Only a maintainer removes the label (D434, BR-F25-07, BR-F25-05).
  - Running it again with the same `--comment-url` posts nothing more. Running again is safe.
- `test_refusal.py`, class `TestRefusal` (criterion 3):
  - A refusal of an issue posts the record with its reason, then closes the issue with `state_reason=not_planned`.
  - The issue stays public: no lock, delete or transfer call is made, and no label is removed.
  - A refusal of a pull request posts the record and closes the pull request, never merging it and never deleting its branch.
  - A refusal with an empty or blank reason records nothing and closes nothing. It posts one reply that asks the maintainer, by `@login`, for the reason, and exits 0.

Layout (AGENT.md, Tests):
- `helpers.py` holds the stand-in `gh` on `PATH` over a `world.json`, with every call logged to `calls.jsonl`, as `tests/ci/close_done/helpers.py` does, and a runner that uses `sys.executable`.
- `world.py` holds one result class that reads the final world and the calls.
- One `Test<Subject>` class per file, test names as sentences, no `__init__.py`, no `unittest.mock`, no type written with `|`.

### <a id="k03"></a>K03: Tests: the revisions workflow and its place among the workflows

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K08](#k08) |

**Files** (only this task may change them in its wave):

- `tests/ci/workflows/revisions/test_revisions_workflow.py`
- `tests/ci/workflows/test_workflow_security.py`

**Done when:** `uv run pytest tests/ci/workflows/revisions tests/ci/workflows/test_workflow_security.py -n 2` collects every test, and they fail only because `.github/workflows/revisions.yml` does not exist yet. `uv run ruff check tests/ci/workflows` and `uv run ruff format --check tests/ci/workflows/revisions tests/ci/workflows/test_workflow_security.py` pass, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Write the structural tests of `.github/workflows/revisions.yml`, which K08 writes, and add it to the list of expected workflows. Do not write the workflow.

Specifications to apply:
- UC-F25-13 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md
- UC-F25-12 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md
- FL-F25-04 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-04-approve-and-govern.md
- BR-F25-05 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md
- BR-F25-07 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md
- D437 docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md
- the repository layout page docs/technical/architecture/repository-layout.md (`.github/workflows/` holds the DevOps agents' workflows)

Ticket: docs/tickets/T1.23/TICKET.md, criteria 1, 2, 5 and 6.

1. In `tests/ci/workflows/test_workflow_security.py`, add `"revisions.yml"` to `EXPECTED` in sorted order. Keep every name already there, those the earlier P1 tickets T1.03 and T1.04 added included. Change nothing else.

2. Create `tests/ci/workflows/revisions/test_revisions_workflow.py` with one class, `TestRevisionsWorkflow`. Use the helpers of `tests/ci/workflows/helpers.py` (`workflow`, `triggers`, `jobs`, `steps`, `runs`, `ROOT`, `WORKFLOWS`). The folder `tests/ci/workflows/` already holds five Python files, so the test goes in this sub-folder. Assert that:
- The only trigger is `issue_comment` with `types: [created]`.
- A job `gate` runs on a GitHub-hosted `ubuntu-*` runner, never on the isolated runners.
  - It checks out the default branch and runs `.github/scripts/revisions/maintainer_comment.py` with `--event` and `--output`.
  - It exposes the outputs `decision`, `number`, `kind`, `maintainer`, `decided_at`, `reason`, `request`, `branch`, `pull_request`, `head_sha` and `comment_url`.
  - Its permissions are read-only.
- A job `record` needs `gate`. Its `if` names the decisions `approve` and `refuse`, and it runs `.github/scripts/revisions/record_approval.py`.
- A job `revise` needs `gate`, and its `if` requires `decision == 'revise'`. This is criterion 2: no other decision, so no other author, reaches the agent.
  - It calls a local reusable workflow, `uses: ./.github/workflows/<file>.yml`. That file exists, declares `on.workflow_call` with a `prompt` input (T1.04), and every key of the job's `with` is an input it declares.
  - One `with` value references `needs.gate.outputs.branch`, the same branch (criterion 1).
- A job `report` needs `gate` and `revise`. Its `if` holds `always()` and names the decisions `revise` and `stuck`, and it runs `.github/scripts/revisions/report_revision.py` (criteria 5 and 6).
- No job or step of `revisions.yml` merges or approves:
  - no `gh pr merge`
  - no `pulls/<n>/merge` call
  - no `automerge` label
  - no `--admin`
  - no `gh pr review --approve`
  - no `needs-maintainer-approval` removal
  This is BR-F25-05.
- The value of the comment never reaches a `run:` directly. The security test already checks `${{ github.event`; also check that no `run:` holds `${{ needs.gate.outputs.` and that they pass through `env:` instead.
- `ci.yml`'s push trigger covers `feature/**` and `bugfix/**`, so a revised agent branch gets its checks (criterion 5).

Test names as sentences, no `__init__.py`, no type written with `|`.

### <a id="k04"></a>K04: Tests: the revision outcome, back to the maintainer

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K07](#k07) |

**Files** (only this task may change them in its wave):

- `tests/ci/report_revision/helpers.py`
- `tests/ci/report_revision/world.py`
- `tests/ci/report_revision/test_report_revision.py`

**Done when:** `uv run pytest tests/ci/report_revision -n 2` collects every test, and they fail only because `.github/scripts/revisions/report_revision.py` does not exist yet. `uv run ruff check tests/ci/report_revision` and `uv run ruff format --check tests/ci/report_revision` pass, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Write the tests of `.github/scripts/revisions/report_revision.py`, which K07 writes. It tells the maintainer how a revision ended. Do not write the script.

Specifications to apply:
- UC-F25-13 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md (main flow: revise, checks run, review again; error flow 2e: cannot revise, back to the maintainer; notification: maintainer)
- BR-F25-05 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md
- E-F25-05 docs/specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md
- FL-F25-04 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-04-approve-and-govern.md

Ticket: docs/tickets/T1.23/TICKET.md, criteria 5 and 6.

The script's interface (the contract K07 implements):
- Command: `python3 .github/scripts/revisions/report_revision.py --repo <owner/name> --number <issue or pull request asked on> --maintainer <login> --outcome success|failure|stuck [--pull-request <n>] [--head-before <sha>] [--problem <text>]`.
- It reads the run's address from `GITHUB_SERVER_URL`, `GITHUB_REPOSITORY` and `GITHUB_RUN_ID` when they are set.
- It uses `gh` only:
  - the pull request's current head: `gh api repos/<repo>/pulls/<n>`, read for `head.sha`
  - a comment: `gh api repos/<repo>/issues/<n>/comments -f body=<text>`
  - a review request: `gh api repos/<repo>/pulls/<n>/requested_reviewers -f reviewers[]=<login>`

Behaviours to test, in `test_report_revision.py`, class `TestReportRevision`:
- `success`, with a head that moved from `--head-before`:
  - It posts one comment on the pull request saying it was revised, that its checks run on the new commits and that it waits for `@<maintainer>`'s review.
  - It requests the maintainer's review.
  - It never merges, never approves, never adds a label and makes no `-X PUT` call to a merge path (criterion 5).
- `success`, with a head equal to `--head-before`: no commit was pushed, so it is treated as stuck. It posts the stuck message and requests no review.
- `failure` and `stuck`:
  - It posts one comment on `--number` that mentions `@<maintainer>`, says the agents could not make the revision and that the matter is theirs, and quotes `--problem` when given and the run's URL.
  - It requests no review and changes nothing else (criterion 6).
- It exits 0 after it has reported, and non-zero only when `gh` fails to post.

Layout (AGENT.md, Tests):
- `helpers.py` holds the stand-in `gh` on `PATH` over a `world.json`, with every call logged to `calls.jsonl`, as `tests/ci/close_done/helpers.py` does, and a runner that uses `sys.executable` and sets the `GITHUB_*` variables.
- `world.py` holds one result class.
- Use `pytest.mark.parametrize` for `failure` and `stuck`.
- One class per file, test names as sentences, no `__init__.py`, no `unittest.mock`, no type written with `|`.

### <a id="k05"></a>K05: Script: maintainer_comment.py, the maintainer gate and the command

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01) | [K08](#k08) |

**Files** (only this task may change them in its wave):

- `.github/scripts/revisions/maintainer_comment.py`
- `.github/scripts/erp_ci/revisions/maintainer_comment/`

**Done when:** `uv run pytest tests/ci/maintainer_comment -n 2` passes. `uv run ruff check .github/scripts/revisions/maintainer_comment.py .github/scripts/erp_ci/revisions/maintainer_comment` and `uv run ruff format --check .github/scripts/revisions/maintainer_comment.py .github/scripts/erp_ci/revisions/maintainer_comment` pass, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Write `.github/scripts/revisions/maintainer_comment.py` so that the tests of `tests/ci/maintainer_comment/` (K01) pass. Read them first: they and the interface below are the contract. If a test is wrong, report it in `blocked_by` (TKT-19) and do not change it.

Specifications to apply:
- UC-F25-12 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md
- UC-F25-13 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md
- FL-F25-04 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-04-approve-and-govern.md
- BR-F25-07 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md
- D434 docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md
- D437 docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md
- E-F25-05 docs/specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md
- the build study docs/specs/02-functional/f25-devops-agents/build-study.md (Trigger row; no job from a fork runs on the isolated runners)

Ticket: docs/tickets/T1.23/TICKET.md.

Interface:
- Command: `--repo <owner/name> --event <path> --output <file> [--agents-login <login>]`. The event is an `issue_comment` payload.
- It decides `decision` = `approve`, `refuse`, `revise`, `stuck` or `none`, and appends `decision`, `number`, `kind`, `maintainer`, `decided_at`, `reason`, `request`, `branch`, `pull_request`, `head_sha`, `comment_url` and `problem` to `--output`, in `$GITHUB_OUTPUT` format. Multi-line values use the heredoc form with a random delimiter.
- It exits 0 on every decision.

Rules:
- A maintainer is a collaborator whose `gh api repos/<repo>/collaborators/<login>/permission` gives `role_name` `admin` or `maintain`.
- A Bot user, or a login ending in `[bot]`, is never a maintainer, and the script asks GitHub nothing about it.
- A `gh` failure means not a maintainer.
- The command is the comment's first non-empty line, case-insensitive: `/approve [reason]`, `/refuse <reason>` or `/revise <request>`. The rest of the body joins the reason or the request.
- The target must be an agent's work: the issue carries `needs-maintainer-approval`, or its author is `--agents-login`.
- For `revise`:
  - On a pull request, read `gh api repos/<repo>/pulls/<n>`. A head repository other than `--repo` gives `stuck`.
  - On an issue, read the GraphQL `closedByPullRequestsReferences` and keep the open pull requests by `--agents-login`. Exactly one is needed, else `stuck`.
  - Each `stuck` carries its `problem` sentence.

Shape (TKT-33, AGENT.md 'Harness code'):
- `.github/scripts/revisions/maintainer_comment.py` is a thin command file, as `.github/scripts/releases/close_done.py` is: no docstring, only `from __future__ import annotations`, `import sys` and `from pathlib import Path` under `# Standard library imports`, and the one `if __name__ == "__main__":` block that puts `.github/scripts` first on `sys.path`, imports `MaintainerCommentCommand` and calls `sys.exit(MaintainerCommentCommand().main(sys.argv[1:]))`.
- `MaintainerCommentCommand`, in `.github/scripts/erp_ci/revisions/maintainer_comment/commands/maintainer_comment_command.py`, subclasses `CiCommand` (`.github/scripts/erp_ci/commands/ci_command.py`) and writes its work in `handle(argv)`, as `.github/scripts/erp_ci/releases/commands/close_done_command.py` does: the usage in its class docstring, the `--help` text in its `DESCRIPTION`, `argparse`, and the only `print` of the task.
- The logic is the class `MaintainerComment`, in `.github/scripts/erp_ci/revisions/maintainer_comment/maintainer_comment.py`, which returns values and never prints, as `.github/scripts/erp_ci/releases/done_closer.py` does. Its exceptions, if it needs any, are `SE` classes one per file in `.github/scripts/erp_ci/revisions/maintainer_comment/models/exceptions/`, re-exported by a sorted `__all__` (a subclass of `SECiError` ends the command with its message on stderr and exit code 1), and its data holders `@dataclass(frozen=True)` or `NamedTuple` classes in `.github/scripts/erp_ci/revisions/maintainer_comment/models/`.
- `.github/scripts/erp_ci/revisions/` gets no `__init__.py`, as `.github/scripts/erp_ci/spec_checks/` has none, so that each script of the ticket is a sub-package of its own task.
- No module docstring in any file, and a Google docstring on every class and method, private ones included.
- One class per file, at most five Python files per folder, the two method banners with the sync methods before the async ones.
- Standard library and `yaml` only, since it runs on the runner's `python3`.
- `typing` names only, and never a type written with `|`, even in a docstring (AGENT.md, Typing).
- `from __future__ import annotations` first, with the import group comments.
- Logging as AGENT.md says: `CiCommand.main` sends the logs to stderr, so stdout stays the command's output.
- Messages are full sentences (AGENT.md 'Messages'), in British English, with no em dashes.
- Keep every exit code and output the tests fix. The new files are never added to the backlog of `pyproject.toml`'s per-file ignores.
- The comment body is untrusted: never pass it to a shell.

Report every choice that had a reasonable alternative (TKT-14).

### <a id="k06"></a>K06: Script: record_approval.py, the E-F25-08 approval and the refusal

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K02](#k02) | [K08](#k08) |

**Files** (only this task may change them in its wave):

- `.github/scripts/revisions/record_approval.py`
- `.github/scripts/erp_ci/revisions/record_approval/`

**Done when:** `uv run pytest tests/ci/record_approval -n 2` passes. `uv run ruff check .github/scripts/revisions/record_approval.py .github/scripts/erp_ci/revisions/record_approval` and `uv run ruff format --check .github/scripts/revisions/record_approval.py .github/scripts/erp_ci/revisions/record_approval` pass, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Write `.github/scripts/revisions/record_approval.py` so that the tests of `tests/ci/record_approval/` (K02) pass. Read them first: they and the interface below are the contract. If a test is wrong, report it in `blocked_by` (TKT-19) and do not change it.

Specifications to apply:
- E-F25-08 docs/specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md
- UC-F25-12 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md
- BR-F25-07 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md
- BR-F25-17 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- BR-F25-05 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md
- D434 docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md

Ticket: docs/tickets/T1.23/TICKET.md, criteria 3 and 4.

Interface: `--repo --number --kind issue|pull_request --decision approve|refuse --maintainer --decided-at --comment-url [--reason]`.

Rules:
- Post one record comment: a sentence for people (who decided what, when and why), then the line `<!-- simpleerp-approval: {json} -->`. The JSON keys are `ticket` (`#<n>`), `maintainer`, `decision` (`approved` or `refused`), `reason` (`-` when none), `decided_at` and `comment`.
- Before posting, list the comments (`--paginate`). If a record already names the same `comment` URL, do nothing more, so that a re-run is safe.
- An approval only records. Never touch the label, the status, a merge or a project: the maintainer removes `needs-maintainer-approval` (D434), and T1.03's guard reverts a removal by any bot.
- A refusal with a blank reason records nothing and closes nothing. It replies once, asking `@<maintainer>` for the reason.
- Otherwise a refusal records, then closes the target:
  - an issue with `-X PATCH ... -f state=closed -f state_reason=not_planned`, which keeps it public, with no lock, no delete and no transfer (BR-F25-17);
  - a pull request with `-X PATCH repos/<repo>/pulls/<n> -f state=closed`, never merged and its branch kept.
- A failing `gh` call exits non-zero with a clear message.

Shape (TKT-33, AGENT.md 'Harness code'):
- `.github/scripts/revisions/record_approval.py` is a thin command file, as `.github/scripts/releases/close_done.py` is: no docstring, only `from __future__ import annotations`, `import sys` and `from pathlib import Path` under `# Standard library imports`, and the one `if __name__ == "__main__":` block that puts `.github/scripts` first on `sys.path`, imports `RecordApprovalCommand` and calls `sys.exit(RecordApprovalCommand().main(sys.argv[1:]))`.
- `RecordApprovalCommand`, in `.github/scripts/erp_ci/revisions/record_approval/commands/record_approval_command.py`, subclasses `CiCommand` (`.github/scripts/erp_ci/commands/ci_command.py`) and writes its work in `handle(argv)`, as `.github/scripts/erp_ci/releases/commands/close_done_command.py` does: the usage in its class docstring, the `--help` text in its `DESCRIPTION`, `argparse`, and the only `print` of the task.
- The logic is the class `RecordApproval`, in `.github/scripts/erp_ci/revisions/record_approval/record_approval.py`, which returns values and never prints, as `.github/scripts/erp_ci/releases/done_closer.py` does. Its exceptions, if it needs any, are `SE` classes one per file in `.github/scripts/erp_ci/revisions/record_approval/models/exceptions/`, re-exported by a sorted `__all__` (a subclass of `SECiError` ends the command with its message on stderr and exit code 1), and its data holders `@dataclass(frozen=True)` or `NamedTuple` classes in `.github/scripts/erp_ci/revisions/record_approval/models/`.
- `.github/scripts/erp_ci/revisions/` gets no `__init__.py`, as `.github/scripts/erp_ci/spec_checks/` has none, so that each script of the ticket is a sub-package of its own task.
- No module docstring in any file, and a Google docstring on every class and method, private ones included.
- One class per file, at most five Python files per folder, the two method banners with the sync methods before the async ones.
- Standard library and `yaml` only, since it runs on the runner's `python3`.
- `typing` names only, and never a type written with `|`, even in a docstring (AGENT.md, Typing).
- `from __future__ import annotations` first, with the import group comments.
- Logging as AGENT.md says: `CiCommand.main` sends the logs to stderr, so stdout stays the command's output.
- Messages are full sentences (AGENT.md 'Messages'), in British English, with no em dashes.
- Keep every exit code and output the tests fix. The new files are never added to the backlog of `pyproject.toml`'s per-file ignores.
- The reason is untrusted: pass it as an argument list, never through a shell.

Report every choice that had a reasonable alternative (TKT-14).

### <a id="k07"></a>K07: Script: report_revision.py, the revised pull request left for review or the matter sent back

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K04](#k04) | [K08](#k08) |

**Files** (only this task may change them in its wave):

- `.github/scripts/revisions/report_revision.py`
- `.github/scripts/erp_ci/revisions/report_revision/`

**Done when:** `uv run pytest tests/ci/report_revision -n 2` passes. `uv run ruff check .github/scripts/revisions/report_revision.py .github/scripts/erp_ci/revisions/report_revision` and `uv run ruff format --check .github/scripts/revisions/report_revision.py .github/scripts/erp_ci/revisions/report_revision` pass, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Write `.github/scripts/revisions/report_revision.py` so that the tests of `tests/ci/report_revision/` (K04) pass. Read them first: they and the interface below are the contract. If a test is wrong, report it in `blocked_by` (TKT-19) and do not change it.

Specifications to apply:
- UC-F25-13 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md (revise, checks run, review again; 2e cannot revise: maintainer)
- BR-F25-05 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md
- E-F25-05 docs/specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md
- FL-F25-04 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-04-approve-and-govern.md

Ticket: docs/tickets/T1.23/TICKET.md, criteria 5 and 6.

Interface: `--repo --number --maintainer --outcome success|failure|stuck [--pull-request] [--head-before] [--problem]`. The run's URL is built from `GITHUB_SERVER_URL`, `GITHUB_REPOSITORY` and `GITHUB_RUN_ID` when they are set.

Rules:
- `success` with a pull request whose current `head.sha` (from `gh api repos/<repo>/pulls/<n>`) differs from `--head-before`:
  - Post one comment on the pull request: revised, the checks run on the new commits, waiting for `@<maintainer>`'s review.
  - Request the maintainer's review with `gh api repos/<repo>/pulls/<n>/requested_reviewers -f reviewers[]=<login>`.
- `success` with an unchanged head is stuck.
- `failure` and `stuck`:
  - Post one comment on `--number` that mentions `@<maintainer>`, says the agents could not revise and that the matter is theirs, with `--problem` and the run's URL.
  - Request no review.
- It never merges, approves, labels or closes anything (BR-F25-05).
- It exits non-zero only when `gh` fails to post.

Shape (TKT-33, AGENT.md 'Harness code'):
- `.github/scripts/revisions/report_revision.py` is a thin command file, as `.github/scripts/releases/close_done.py` is: no docstring, only `from __future__ import annotations`, `import sys` and `from pathlib import Path` under `# Standard library imports`, and the one `if __name__ == "__main__":` block that puts `.github/scripts` first on `sys.path`, imports `ReportRevisionCommand` and calls `sys.exit(ReportRevisionCommand().main(sys.argv[1:]))`.
- `ReportRevisionCommand`, in `.github/scripts/erp_ci/revisions/report_revision/commands/report_revision_command.py`, subclasses `CiCommand` (`.github/scripts/erp_ci/commands/ci_command.py`) and writes its work in `handle(argv)`, as `.github/scripts/erp_ci/releases/commands/close_done_command.py` does: the usage in its class docstring, the `--help` text in its `DESCRIPTION`, `argparse`, and the only `print` of the task.
- The logic is the class `ReportRevision`, in `.github/scripts/erp_ci/revisions/report_revision/report_revision.py`, which returns values and never prints, as `.github/scripts/erp_ci/releases/done_closer.py` does. Its exceptions, if it needs any, are `SE` classes one per file in `.github/scripts/erp_ci/revisions/report_revision/models/exceptions/`, re-exported by a sorted `__all__` (a subclass of `SECiError` ends the command with its message on stderr and exit code 1), and its data holders `@dataclass(frozen=True)` or `NamedTuple` classes in `.github/scripts/erp_ci/revisions/report_revision/models/`.
- `.github/scripts/erp_ci/revisions/` gets no `__init__.py`, as `.github/scripts/erp_ci/spec_checks/` has none, so that each script of the ticket is a sub-package of its own task.
- No module docstring in any file, and a Google docstring on every class and method, private ones included.
- One class per file, at most five Python files per folder, the two method banners with the sync methods before the async ones.
- Standard library and `yaml` only, since it runs on the runner's `python3`.
- `typing` names only, and never a type written with `|`, even in a docstring (AGENT.md, Typing).
- `from __future__ import annotations` first, with the import group comments.
- Logging as AGENT.md says: `CiCommand.main` sends the logs to stderr, so stdout stays the command's output.
- Messages are full sentences (AGENT.md 'Messages'), in British English, with no em dashes.
- Keep every exit code and output the tests fix. The new files are never added to the backlog of `pyproject.toml`'s per-file ignores.

Report every choice that had a reasonable alternative (TKT-14).

### <a id="k08"></a>K08: Workflow: revisions.yml, maintainers' comments to approvals and revision runs

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K03](#k03), [K05](#k05), [K06](#k06), [K07](#k07) | [K09](#k09) |

**Files** (only this task may change them in its wave):

- `.github/workflows/revisions.yml`
- `.github/workflows/ci.yml`
- `.github/workflows/agent.yml`
- `tests/ci/workflows/test_ci_workflow.py`
- `tests/ci/workflows/agent/test_agent_workflow.py`

**Done when:** `uv run pytest tests/ci/workflows -n 2` passes, `tests/ci/workflows/revisions` and `test_workflow_security.py` included. `uv run pytest tests/ci/maintainer_comment tests/ci/record_approval tests/ci/report_revision -n 2` passes, and `python3 -c "import yaml,sys; yaml.safe_load(open('.github/workflows/revisions.yml'))"` exits 0. `uv run pytest tests/ci -n 2` passes, including test_the_ci_push_trigger_covers_agent_branches; agent.yml declares the optional `ref` input and its checkout uses it; revisions.yml passes the gate's branch as `ref`.

**Brief:**

Write `.github/workflows/revisions.yml` so that the tests of `tests/ci/workflows/revisions/` and `tests/ci/workflows/test_workflow_security.py` (K03) pass. Read them and the scripts of K05, K06 and K07 first: their arguments are the contract. If a test or a script is wrong, report it in `blocked_by` (TKT-19).

Specifications to apply:
- UC-F25-12 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md
- UC-F25-13 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md
- FL-F25-04 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-04-approve-and-govern.md
- E-F25-08 docs/specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md
- E-F25-05 docs/specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md
- BR-F25-05 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md
- BR-F25-07 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md
- BR-F25-17 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- D434 docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md
- D437 docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md
- the repository layout page docs/technical/architecture/repository-layout.md

Ticket: docs/tickets/T1.23/TICKET.md, every criterion.

Workflow-level settings:
- `on: issue_comment: types: [created]`
- workflow-level `permissions: contents: read`
- a header comment that says what the workflow does

Jobs:
- `gate`:
  - `ubuntu-latest`, permissions `contents: read`, `issues: read`, `pull-requests: read`.
  - `actions/checkout` pinned to the same SHA and `# v<version>` comment as `automerge.yml`.
  - Then `python3 .github/scripts/revisions/maintainer_comment.py --repo "$REPO" --event "$GITHUB_EVENT_PATH" --output "$GITHUB_OUTPUT" --agents-login "$AGENTS_LOGIN"`, with `GH_TOKEN: ${{ github.token }}`, `REPO: ${{ github.repository }}` and `AGENTS_LOGIN: ${{ vars.DEVOPS_AGENTS_LOGIN }}` in `env`.
  - It maps every output of the step to a job output.
- `record`:
  - `needs: gate`, `if` decision is `approve` or `refuse`, permissions `contents: read`, `issues: write`, `pull-requests: write`.
  - It runs `record_approval.py` with every value passed through `env:`, never as `${{ }}` inside `run:`.
- `revise`:
  - `needs: gate`, `if: needs.gate.outputs.decision == 'revise'`.
  - `uses: ./.github/workflows/<T1.04's reusable agent workflow>.yml`. Find the file under `.github/workflows/` that declares `on.workflow_call` with a `prompt` input, and do not change it.
  - `with:` holds the branch `needs.gate.outputs.branch`, in the input T1.04 declares for the ref, and a `prompt` with the stable part first and the request last (T1.04's convention): revise pull request `#<pull_request>` on its own branch as the maintainer asks, commit on that branch, open no new pull request, never merge.
  - `secrets: inherit`, if T1.04 needs secrets.
  - If the reusable workflow declares no input for the branch, report `blocked` and name that file and what it lacks. Do not edit it.
- `report`:
  - `needs: [gate, revise]`, `if: always() && (decision == 'revise' || decision == 'stuck')`, permissions `issues: write`, `pull-requests: write`.
  - It runs `report_revision.py`. `--outcome` is `success` when `needs.revise.result == 'success'`, `stuck` for a gate `stuck`, and `failure` otherwise. It passes `--head-before`, `--pull-request` and `--problem` through `env:`.

Nothing in the workflow merges, approves, adds `automerge`, uses `--admin` or removes `needs-maintainer-approval` (BR-F25-05, D434). Plan change approved by the person on 2026-12-01: K08 also owns .github/workflows/ci.yml and .github/workflows/agent.yml. (1) In ci.yml add 'feature/**' and 'bugfix/**' to on.push.branches, keeping master, develop, release/** and hotfix/**, so that test_the_ci_push_trigger_covers_agent_branches passes; change nothing else in ci.yml. (2) In agent.yml add an optional `ref` string input (default empty, with a description) to on.workflow_call.inputs and pass it to the actions/checkout step as `ref: ${{ inputs.ref }}` (an empty ref keeps today's default checkout); change nothing else, keep every action pinned to its SHA. (3) In revisions.yml pass `ref: ${{ needs.gate.outputs.branch }}` in the revise job's `with:` instead of carrying the branch inside stable_prompt. Follow-up of the same approved change: K08 also owns tests/ci/workflows/test_ci_workflow.py and tests/ci/workflows/agent/test_agent_workflow.py, which pin the old values. In the first, PUSH_BRANCHES becomes ["master", "develop", "release/**", "hotfix/**", "feature/**", "bugfix/**"]; in the second, the expected input set of test_the_inputs_are_exactly_the_agreed_ones gains the optional `ref` input (string, default empty). Change nothing else in those tests.

### <a id="k09"></a>K09: Docs: the revisions workflow on the CI/CD design page

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 4 | [K08](#k08) | none |

**Files** (only this task may change them in its wave):

- `docs/technical/delivery/ci-cd-and-stages.md`

**Done when:** `grep -n 'revisions.yml' docs/technical/delivery/ci-cd-and-stages.md` finds the row in the Workflows table, and every relative link added resolves to an existing file.

**Brief:**

Add `revisions.yml` to the table of the `## Workflows` section of `docs/technical/delivery/ci-cd-and-stages.md`, from what K08 delivered. Read `.github/workflows/revisions.yml` and the three scripts `.github/scripts/revisions/maintainer_comment.py`, `record_approval.py` and `report_revision.py`.

The row:
- Workflow: `revisions.yml`.
- Runs on: a new comment on an issue or a pull request.
- Does:
  - Only a repository maintainer's `/approve`, `/refuse <reason>` or `/revise <request>` on an agent's work does anything. Any other comment starts nothing.
  - An approval or a refusal is kept as an approval record comment naming the maintainer, the decision, the reason and when.
  - A refusal closes the issue as not planned, so it stays public.
  - A revision runs the agents' reusable workflow on the same branch, then leaves the pull request for the maintainer's review, never merged. When the agents are stuck, the matter goes back to the maintainer.

After the table, add one short paragraph that links the specification pages the workflow applies:
- UC-F25-12 ../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md
- UC-F25-13 ../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md
- E-F25-08 ../../specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md
- BR-F25-05 ../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md
- BR-F25-17 ../../specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- D434 ../../specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md

From the repository root, those pages are under docs/specs/. Also see FL-F25-04, docs/specs/02-functional/f25-devops-agents/flows/fl-f25-04-approve-and-govern.md, and D437, docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md.

Say what is not built here: the approval and revision screens come with T1.33, and the public vote list with E1.7 (TKT-8). Plain British English, no em dashes, the page's existing table style. Change no other section, and no page of `docs/specs/`.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests: who and what a comment asks (maintainer gate, commands, revision branch)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/ci/maintainer_comment/helpers.py",
      "tests/ci/maintainer_comment/world.py",
      "tests/ci/maintainer_comment/test_maintainer_recognition.py",
      "tests/ci/maintainer_comment/test_comment_commands.py",
      "tests/ci/maintainer_comment/test_revision_branch.py"
    ],
    "brief": "Write the tests of `.github/scripts/revisions/maintainer_comment.py`, which K05 writes. It reads one `issue_comment` event and decides what a comment asks for. Do not write the script.\n\nSpecifications to apply:\n- UC-F25-12 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md\n- UC-F25-13 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md\n- FL-F25-04 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-04-approve-and-govern.md\n- BR-F25-07 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md\n- D434 docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md (only a repository maintainer U47 counts)\n- E-F25-05 docs/specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md\n- D437 docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md\n- the build study's Trigger row: docs/specs/02-functional/f25-devops-agents/build-study.md (\"maintainers' comments start revisions\")\n\nTicket: docs/tickets/T1.23/TICKET.md, criteria 1, 2 and 6.\n\nThe script's interface (the contract K05 implements):\n- Command: `python3 .github/scripts/revisions/maintainer_comment.py --repo <owner/name> --event <path of the event JSON> --output <file> [--agents-login <login>]`.\n- It reads from the payload `comment.body`, `comment.user.login`, `comment.user.type`, `comment.created_at`, `comment.html_url`, `issue.number`, `issue.labels[].name`, `issue.user.login`, and `issue.pull_request`, which is present when the target is a pull request.\n- It appends `key=value` lines to `--output`, in the `$GITHUB_OUTPUT` format, with the heredoc form `key<<DELIM ... DELIM` for multi-line values. The keys are:\n  - `decision`: `approve`, `refuse`, `revise`, `stuck` or `none`\n  - `number`\n  - `kind`: `issue` or `pull_request`\n  - `maintainer`\n  - `decided_at`: the comment's `created_at`\n  - `reason`: for an approval or a refusal, the text after the command\n  - `request`: for a revision, the text of the request\n  - `branch`\n  - `pull_request`: the number of the pull request being revised\n  - `head_sha`\n  - `comment_url`\n  - `problem`: why nothing starts, or why the agents are stuck\n- It exits 0 in every case, `none` included. It reads GitHub only through `gh`:\n  - `gh api repos/<repo>/collaborators/<login>/permission`, which answers `{\"role_name\":...,\"permission\":...}`\n  - `gh api repos/<repo>/pulls/<n>`, read for `head.ref`, `head.sha`, `head.repo.full_name` and `user.login`\n  - `gh api graphql` with `-F number=<n>`, querying `issue(number:){ closedByPullRequestsReferences(first:10, includeClosedPrs:false){ nodes{ number headRefName headRefOid headRepository{ nameWithOwner } author{ login } } } }`\n\nBehaviours to test:\n- `test_maintainer_recognition.py`, class `TestMaintainerRecognition` (criterion 2):\n  - Only `role_name` `admin` or `maintain` counts as a maintainer.\n  - `write`, `triage`, `read` and a user who is not a collaborator give `decision=none`.\n  - A `comment.user.type` of `Bot`, or a login ending in `[bot]`, is never a maintainer, the agents' and the intake's Apps included. Assert that no permission call is made for it.\n  - A failing `gh` call gives `none` and still exits 0. When the answer is unknown, nothing starts.\n- `test_comment_commands.py`, class `TestCommentCommands`:\n  - A maintainer's first non-empty line `/approve [reason]`, `/refuse <reason>` or `/revise <request>` gives `approve`, `refuse` or `revise`.\n  - The command is case-insensitive and may have leading spaces.\n  - The reason and the request are kept, multi-line included, and `decided_at` and `maintainer` are written.\n  - Any other comment, even a maintainer's, gives `none`.\n  - A target that is not an agent's work gives `none`. Agent's work means that the issue carries `needs-maintainer-approval`, or that its author is `--agents-login`.\n- `test_revision_branch.py`, class `TestRevisionBranch` (criteria 1 and 6):\n  - A `/revise` on an agent's pull request whose head repository is this repository gives `branch`, `head_sha` and `pull_request`.\n  - A `/revise` on a pull request from a fork gives `stuck` with a `problem` (D442: no job from a fork runs on the isolated runners).\n  - A `/revise` on an issue takes the branch of the one open pull request by `--agents-login` that closes the issue.\n  - No such pull request, or more than one, gives `stuck` with a `problem`.\n\nLayout (AGENT.md, Tests):\n- `helpers.py` holds the functions: a stand-in `gh` script, written into `tmp_path` and put first on `PATH`, that answers from a `world.json` and logs every call to `calls.jsonl`, as `tests/ci/close_done/helpers.py` does; builders of event payloads; and a `run_maintainer_comment(tmp_path, world, event, *args)` that runs the script with `sys.executable` and returns the parsed outputs.\n- `world.py` holds the one result class, as `tests/ci/close_done/closing.py` does.\n- One `Test<Subject>` class per file, test names as sentences, no `__init__.py`, never `unittest.mock`.\n- No type written with `|`, at most five Python files in the folder, `from __future__ import annotations` first.",
    "done_when": "`uv run pytest tests/ci/maintainer_comment -n 2` collects every test, and they fail only because `.github/scripts/revisions/maintainer_comment.py` does not exist yet. `uv run ruff check tests/ci/maintainer_comment` and `uv run ruff format --check tests/ci/maintainer_comment` pass, and `uv run pytest tests/conventions -n 2` passes.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests: the approval record and the refusal",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/ci/record_approval/helpers.py",
      "tests/ci/record_approval/world.py",
      "tests/ci/record_approval/test_approval_record.py",
      "tests/ci/record_approval/test_refusal.py"
    ],
    "brief": "Write the tests of `.github/scripts/revisions/record_approval.py`, which K06 writes. It keeps a maintainer's decision as an E-F25-08 approval and carries out a refusal. Do not write the script.\n\nSpecifications to apply:\n- E-F25-08 docs/specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md (fields ticket, maintainer, decision, reason)\n- UC-F25-12 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md\n- BR-F25-07 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md\n- BR-F25-17 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- BR-F25-05 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md\n- D434 docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md\n\nTicket: docs/tickets/T1.23/TICKET.md, criteria 3 and 4, and its assumption that the time is the comment's own date.\n\nThe script's interface (the contract K06 implements):\n- Command: `python3 .github/scripts/revisions/record_approval.py --repo <owner/name> --number <n> --kind issue|pull_request --decision approve|refuse --maintainer <login> --decided-at <ISO time> --comment-url <url> [--reason <text>]`.\n- It uses `gh` only:\n  - list the comments: `gh api repos/<repo>/issues/<n>/comments --paginate`\n  - post a comment: `gh api repos/<repo>/issues/<n>/comments -f body=<text>`\n  - close an issue: `gh api -X PATCH repos/<repo>/issues/<n> -f state=closed -f state_reason=not_planned`\n  - close a pull request: `gh api -X PATCH repos/<repo>/pulls/<n> -f state=closed`\n- The record comment holds a sentence for people and a hidden marker on its own line: `<!-- simpleerp-approval: {json} -->`. The JSON keys are:\n  - `ticket`: `#<n>`\n  - `maintainer`\n  - `decision`: `approved` or `refused`\n  - `reason`: `-` when none was given, as in E-F25-08's example\n  - `decided_at`\n  - `comment`: the source comment's URL\n\nBehaviours to test:\n- `test_approval_record.py`, class `TestApprovalRecord` (criterion 4):\n  - An approval posts one record whose marker parses as JSON, with the maintainer and `decided_at` given and every field above.\n  - An approval changes nothing else. It never removes `needs-maintainer-approval`, never closes, merges or moves anything, and makes no `-X PATCH`, `-X DELETE`, label, merge or project call. Only a maintainer removes the label (D434, BR-F25-07, BR-F25-05).\n  - Running it again with the same `--comment-url` posts nothing more. Running again is safe.\n- `test_refusal.py`, class `TestRefusal` (criterion 3):\n  - A refusal of an issue posts the record with its reason, then closes the issue with `state_reason=not_planned`.\n  - The issue stays public: no lock, delete or transfer call is made, and no label is removed.\n  - A refusal of a pull request posts the record and closes the pull request, never merging it and never deleting its branch.\n  - A refusal with an empty or blank reason records nothing and closes nothing. It posts one reply that asks the maintainer, by `@login`, for the reason, and exits 0.\n\nLayout (AGENT.md, Tests):\n- `helpers.py` holds the stand-in `gh` on `PATH` over a `world.json`, with every call logged to `calls.jsonl`, as `tests/ci/close_done/helpers.py` does, and a runner that uses `sys.executable`.\n- `world.py` holds one result class that reads the final world and the calls.\n- One `Test<Subject>` class per file, test names as sentences, no `__init__.py`, no `unittest.mock`, no type written with `|`.",
    "done_when": "`uv run pytest tests/ci/record_approval -n 2` collects every test, and they fail only because `.github/scripts/revisions/record_approval.py` does not exist yet. `uv run ruff check tests/ci/record_approval` and `uv run ruff format --check tests/ci/record_approval` pass, and `uv run pytest tests/conventions -n 2` passes.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests: the revisions workflow and its place among the workflows",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/ci/workflows/revisions/test_revisions_workflow.py",
      "tests/ci/workflows/test_workflow_security.py"
    ],
    "brief": "Write the structural tests of `.github/workflows/revisions.yml`, which K08 writes, and add it to the list of expected workflows. Do not write the workflow.\n\nSpecifications to apply:\n- UC-F25-13 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md\n- UC-F25-12 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md\n- FL-F25-04 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-04-approve-and-govern.md\n- BR-F25-05 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md\n- BR-F25-07 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md\n- D437 docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md\n- the repository layout page docs/technical/architecture/repository-layout.md (`.github/workflows/` holds the DevOps agents' workflows)\n\nTicket: docs/tickets/T1.23/TICKET.md, criteria 1, 2, 5 and 6.\n\n1. In `tests/ci/workflows/test_workflow_security.py`, add `\"revisions.yml\"` to `EXPECTED` in sorted order. Keep every name already there, those the earlier P1 tickets T1.03 and T1.04 added included. Change nothing else.\n\n2. Create `tests/ci/workflows/revisions/test_revisions_workflow.py` with one class, `TestRevisionsWorkflow`. Use the helpers of `tests/ci/workflows/helpers.py` (`workflow`, `triggers`, `jobs`, `steps`, `runs`, `ROOT`, `WORKFLOWS`). The folder `tests/ci/workflows/` already holds five Python files, so the test goes in this sub-folder. Assert that:\n- The only trigger is `issue_comment` with `types: [created]`.\n- A job `gate` runs on a GitHub-hosted `ubuntu-*` runner, never on the isolated runners.\n  - It checks out the default branch and runs `.github/scripts/revisions/maintainer_comment.py` with `--event` and `--output`.\n  - It exposes the outputs `decision`, `number`, `kind`, `maintainer`, `decided_at`, `reason`, `request`, `branch`, `pull_request`, `head_sha` and `comment_url`.\n  - Its permissions are read-only.\n- A job `record` needs `gate`. Its `if` names the decisions `approve` and `refuse`, and it runs `.github/scripts/revisions/record_approval.py`.\n- A job `revise` needs `gate`, and its `if` requires `decision == 'revise'`. This is criterion 2: no other decision, so no other author, reaches the agent.\n  - It calls a local reusable workflow, `uses: ./.github/workflows/<file>.yml`. That file exists, declares `on.workflow_call` with a `prompt` input (T1.04), and every key of the job's `with` is an input it declares.\n  - One `with` value references `needs.gate.outputs.branch`, the same branch (criterion 1).\n- A job `report` needs `gate` and `revise`. Its `if` holds `always()` and names the decisions `revise` and `stuck`, and it runs `.github/scripts/revisions/report_revision.py` (criteria 5 and 6).\n- No job or step of `revisions.yml` merges or approves:\n  - no `gh pr merge`\n  - no `pulls/<n>/merge` call\n  - no `automerge` label\n  - no `--admin`\n  - no `gh pr review --approve`\n  - no `needs-maintainer-approval` removal\n  This is BR-F25-05.\n- The value of the comment never reaches a `run:` directly. The security test already checks `${{ github.event`; also check that no `run:` holds `${{ needs.gate.outputs.` and that they pass through `env:` instead.\n- `ci.yml`'s push trigger covers `feature/**` and `bugfix/**`, so a revised agent branch gets its checks (criterion 5).\n\nTest names as sentences, no `__init__.py`, no type written with `|`.",
    "done_when": "`uv run pytest tests/ci/workflows/revisions tests/ci/workflows/test_workflow_security.py -n 2` collects every test, and they fail only because `.github/workflows/revisions.yml` does not exist yet. `uv run ruff check tests/ci/workflows` and `uv run ruff format --check tests/ci/workflows/revisions tests/ci/workflows/test_workflow_security.py` pass, and `uv run pytest tests/conventions -n 2` passes.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Tests: the revision outcome, back to the maintainer",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/ci/report_revision/helpers.py",
      "tests/ci/report_revision/world.py",
      "tests/ci/report_revision/test_report_revision.py"
    ],
    "brief": "Write the tests of `.github/scripts/revisions/report_revision.py`, which K07 writes. It tells the maintainer how a revision ended. Do not write the script.\n\nSpecifications to apply:\n- UC-F25-13 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md (main flow: revise, checks run, review again; error flow 2e: cannot revise, back to the maintainer; notification: maintainer)\n- BR-F25-05 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md\n- E-F25-05 docs/specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md\n- FL-F25-04 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-04-approve-and-govern.md\n\nTicket: docs/tickets/T1.23/TICKET.md, criteria 5 and 6.\n\nThe script's interface (the contract K07 implements):\n- Command: `python3 .github/scripts/revisions/report_revision.py --repo <owner/name> --number <issue or pull request asked on> --maintainer <login> --outcome success|failure|stuck [--pull-request <n>] [--head-before <sha>] [--problem <text>]`.\n- It reads the run's address from `GITHUB_SERVER_URL`, `GITHUB_REPOSITORY` and `GITHUB_RUN_ID` when they are set.\n- It uses `gh` only:\n  - the pull request's current head: `gh api repos/<repo>/pulls/<n>`, read for `head.sha`\n  - a comment: `gh api repos/<repo>/issues/<n>/comments -f body=<text>`\n  - a review request: `gh api repos/<repo>/pulls/<n>/requested_reviewers -f reviewers[]=<login>`\n\nBehaviours to test, in `test_report_revision.py`, class `TestReportRevision`:\n- `success`, with a head that moved from `--head-before`:\n  - It posts one comment on the pull request saying it was revised, that its checks run on the new commits and that it waits for `@<maintainer>`'s review.\n  - It requests the maintainer's review.\n  - It never merges, never approves, never adds a label and makes no `-X PUT` call to a merge path (criterion 5).\n- `success`, with a head equal to `--head-before`: no commit was pushed, so it is treated as stuck. It posts the stuck message and requests no review.\n- `failure` and `stuck`:\n  - It posts one comment on `--number` that mentions `@<maintainer>`, says the agents could not make the revision and that the matter is theirs, and quotes `--problem` when given and the run's URL.\n  - It requests no review and changes nothing else (criterion 6).\n- It exits 0 after it has reported, and non-zero only when `gh` fails to post.\n\nLayout (AGENT.md, Tests):\n- `helpers.py` holds the stand-in `gh` on `PATH` over a `world.json`, with every call logged to `calls.jsonl`, as `tests/ci/close_done/helpers.py` does, and a runner that uses `sys.executable` and sets the `GITHUB_*` variables.\n- `world.py` holds one result class.\n- Use `pytest.mark.parametrize` for `failure` and `stuck`.\n- One class per file, test names as sentences, no `__init__.py`, no `unittest.mock`, no type written with `|`.",
    "done_when": "`uv run pytest tests/ci/report_revision -n 2` collects every test, and they fail only because `.github/scripts/revisions/report_revision.py` does not exist yet. `uv run ruff check tests/ci/report_revision` and `uv run ruff format --check tests/ci/report_revision` pass, and `uv run pytest tests/conventions -n 2` passes.",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Script: maintainer_comment.py, the maintainer gate and the command",
    "agent": "implementer",
    "depends_on": [
      "K01"
    ],
    "files": [
      ".github/scripts/revisions/maintainer_comment.py",
      ".github/scripts/erp_ci/revisions/maintainer_comment/"
    ],
    "brief": "Write `.github/scripts/revisions/maintainer_comment.py` so that the tests of `tests/ci/maintainer_comment/` (K01) pass. Read them first: they and the interface below are the contract. If a test is wrong, report it in `blocked_by` (TKT-19) and do not change it.\n\nSpecifications to apply:\n- UC-F25-12 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md\n- UC-F25-13 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md\n- FL-F25-04 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-04-approve-and-govern.md\n- BR-F25-07 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md\n- D434 docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md\n- D437 docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md\n- E-F25-05 docs/specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md\n- the build study docs/specs/02-functional/f25-devops-agents/build-study.md (Trigger row; no job from a fork runs on the isolated runners)\n\nTicket: docs/tickets/T1.23/TICKET.md.\n\nInterface:\n- Command: `--repo <owner/name> --event <path> --output <file> [--agents-login <login>]`. The event is an `issue_comment` payload.\n- It decides `decision` = `approve`, `refuse`, `revise`, `stuck` or `none`, and appends `decision`, `number`, `kind`, `maintainer`, `decided_at`, `reason`, `request`, `branch`, `pull_request`, `head_sha`, `comment_url` and `problem` to `--output`, in `$GITHUB_OUTPUT` format. Multi-line values use the heredoc form with a random delimiter.\n- It exits 0 on every decision.\n\nRules:\n- A maintainer is a collaborator whose `gh api repos/<repo>/collaborators/<login>/permission` gives `role_name` `admin` or `maintain`.\n- A Bot user, or a login ending in `[bot]`, is never a maintainer, and the script asks GitHub nothing about it.\n- A `gh` failure means not a maintainer.\n- The command is the comment's first non-empty line, case-insensitive: `/approve [reason]`, `/refuse <reason>` or `/revise <request>`. The rest of the body joins the reason or the request.\n- The target must be an agent's work: the issue carries `needs-maintainer-approval`, or its author is `--agents-login`.\n- For `revise`:\n  - On a pull request, read `gh api repos/<repo>/pulls/<n>`. A head repository other than `--repo` gives `stuck`.\n  - On an issue, read the GraphQL `closedByPullRequestsReferences` and keep the open pull requests by `--agents-login`. Exactly one is needed, else `stuck`.\n  - Each `stuck` carries its `problem` sentence.\n\nShape (TKT-33, AGENT.md 'Harness code'):\n- `.github/scripts/revisions/maintainer_comment.py` is a thin command file, as `.github/scripts/releases/close_done.py` is: no docstring, only `from __future__ import annotations`, `import sys` and `from pathlib import Path` under `# Standard library imports`, and the one `if __name__ == \"__main__\":` block that puts `.github/scripts` first on `sys.path`, imports `MaintainerCommentCommand` and calls `sys.exit(MaintainerCommentCommand().main(sys.argv[1:]))`.\n- `MaintainerCommentCommand`, in `.github/scripts/erp_ci/revisions/maintainer_comment/commands/maintainer_comment_command.py`, subclasses `CiCommand` (`.github/scripts/erp_ci/commands/ci_command.py`) and writes its work in `handle(argv)`, as `.github/scripts/erp_ci/releases/commands/close_done_command.py` does: the usage in its class docstring, the `--help` text in its `DESCRIPTION`, `argparse`, and the only `print` of the task.\n- The logic is the class `MaintainerComment`, in `.github/scripts/erp_ci/revisions/maintainer_comment/maintainer_comment.py`, which returns values and never prints, as `.github/scripts/erp_ci/releases/done_closer.py` does. Its exceptions, if it needs any, are `SE` classes one per file in `.github/scripts/erp_ci/revisions/maintainer_comment/models/exceptions/`, re-exported by a sorted `__all__` (a subclass of `SECiError` ends the command with its message on stderr and exit code 1), and its data holders `@dataclass(frozen=True)` or `NamedTuple` classes in `.github/scripts/erp_ci/revisions/maintainer_comment/models/`.\n- `.github/scripts/erp_ci/revisions/` gets no `__init__.py`, as `.github/scripts/erp_ci/spec_checks/` has none, so that each script of the ticket is a sub-package of its own task.\n- No module docstring in any file, and a Google docstring on every class and method, private ones included.\n- One class per file, at most five Python files per folder, the two method banners with the sync methods before the async ones.\n- Standard library and `yaml` only, since it runs on the runner's `python3`.\n- `typing` names only, and never a type written with `|`, even in a docstring (AGENT.md, Typing).\n- `from __future__ import annotations` first, with the import group comments.\n- Logging as AGENT.md says: `CiCommand.main` sends the logs to stderr, so stdout stays the command's output.\n- Messages are full sentences (AGENT.md 'Messages'), in British English, with no em dashes.\n- Keep every exit code and output the tests fix. The new files are never added to the backlog of `pyproject.toml`'s per-file ignores.\n- The comment body is untrusted: never pass it to a shell.\n\nReport every choice that had a reasonable alternative (TKT-14).",
    "done_when": "`uv run pytest tests/ci/maintainer_comment -n 2` passes. `uv run ruff check .github/scripts/revisions/maintainer_comment.py .github/scripts/erp_ci/revisions/maintainer_comment` and `uv run ruff format --check .github/scripts/revisions/maintainer_comment.py .github/scripts/erp_ci/revisions/maintainer_comment` pass, and `uv run pytest tests/conventions -n 2` passes.",
    "wave": 2
  },
  {
    "id": "K06",
    "title": "Script: record_approval.py, the E-F25-08 approval and the refusal",
    "agent": "implementer",
    "depends_on": [
      "K02"
    ],
    "files": [
      ".github/scripts/revisions/record_approval.py",
      ".github/scripts/erp_ci/revisions/record_approval/"
    ],
    "brief": "Write `.github/scripts/revisions/record_approval.py` so that the tests of `tests/ci/record_approval/` (K02) pass. Read them first: they and the interface below are the contract. If a test is wrong, report it in `blocked_by` (TKT-19) and do not change it.\n\nSpecifications to apply:\n- E-F25-08 docs/specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md\n- UC-F25-12 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md\n- BR-F25-07 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md\n- BR-F25-17 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- BR-F25-05 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md\n- D434 docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md\n\nTicket: docs/tickets/T1.23/TICKET.md, criteria 3 and 4.\n\nInterface: `--repo --number --kind issue|pull_request --decision approve|refuse --maintainer --decided-at --comment-url [--reason]`.\n\nRules:\n- Post one record comment: a sentence for people (who decided what, when and why), then the line `<!-- simpleerp-approval: {json} -->`. The JSON keys are `ticket` (`#<n>`), `maintainer`, `decision` (`approved` or `refused`), `reason` (`-` when none), `decided_at` and `comment`.\n- Before posting, list the comments (`--paginate`). If a record already names the same `comment` URL, do nothing more, so that a re-run is safe.\n- An approval only records. Never touch the label, the status, a merge or a project: the maintainer removes `needs-maintainer-approval` (D434), and T1.03's guard reverts a removal by any bot.\n- A refusal with a blank reason records nothing and closes nothing. It replies once, asking `@<maintainer>` for the reason.\n- Otherwise a refusal records, then closes the target:\n  - an issue with `-X PATCH ... -f state=closed -f state_reason=not_planned`, which keeps it public, with no lock, no delete and no transfer (BR-F25-17);\n  - a pull request with `-X PATCH repos/<repo>/pulls/<n> -f state=closed`, never merged and its branch kept.\n- A failing `gh` call exits non-zero with a clear message.\n\nShape (TKT-33, AGENT.md 'Harness code'):\n- `.github/scripts/revisions/record_approval.py` is a thin command file, as `.github/scripts/releases/close_done.py` is: no docstring, only `from __future__ import annotations`, `import sys` and `from pathlib import Path` under `# Standard library imports`, and the one `if __name__ == \"__main__\":` block that puts `.github/scripts` first on `sys.path`, imports `RecordApprovalCommand` and calls `sys.exit(RecordApprovalCommand().main(sys.argv[1:]))`.\n- `RecordApprovalCommand`, in `.github/scripts/erp_ci/revisions/record_approval/commands/record_approval_command.py`, subclasses `CiCommand` (`.github/scripts/erp_ci/commands/ci_command.py`) and writes its work in `handle(argv)`, as `.github/scripts/erp_ci/releases/commands/close_done_command.py` does: the usage in its class docstring, the `--help` text in its `DESCRIPTION`, `argparse`, and the only `print` of the task.\n- The logic is the class `RecordApproval`, in `.github/scripts/erp_ci/revisions/record_approval/record_approval.py`, which returns values and never prints, as `.github/scripts/erp_ci/releases/done_closer.py` does. Its exceptions, if it needs any, are `SE` classes one per file in `.github/scripts/erp_ci/revisions/record_approval/models/exceptions/`, re-exported by a sorted `__all__` (a subclass of `SECiError` ends the command with its message on stderr and exit code 1), and its data holders `@dataclass(frozen=True)` or `NamedTuple` classes in `.github/scripts/erp_ci/revisions/record_approval/models/`.\n- `.github/scripts/erp_ci/revisions/` gets no `__init__.py`, as `.github/scripts/erp_ci/spec_checks/` has none, so that each script of the ticket is a sub-package of its own task.\n- No module docstring in any file, and a Google docstring on every class and method, private ones included.\n- One class per file, at most five Python files per folder, the two method banners with the sync methods before the async ones.\n- Standard library and `yaml` only, since it runs on the runner's `python3`.\n- `typing` names only, and never a type written with `|`, even in a docstring (AGENT.md, Typing).\n- `from __future__ import annotations` first, with the import group comments.\n- Logging as AGENT.md says: `CiCommand.main` sends the logs to stderr, so stdout stays the command's output.\n- Messages are full sentences (AGENT.md 'Messages'), in British English, with no em dashes.\n- Keep every exit code and output the tests fix. The new files are never added to the backlog of `pyproject.toml`'s per-file ignores.\n- The reason is untrusted: pass it as an argument list, never through a shell.\n\nReport every choice that had a reasonable alternative (TKT-14).",
    "done_when": "`uv run pytest tests/ci/record_approval -n 2` passes. `uv run ruff check .github/scripts/revisions/record_approval.py .github/scripts/erp_ci/revisions/record_approval` and `uv run ruff format --check .github/scripts/revisions/record_approval.py .github/scripts/erp_ci/revisions/record_approval` pass, and `uv run pytest tests/conventions -n 2` passes.",
    "wave": 2
  },
  {
    "id": "K07",
    "title": "Script: report_revision.py, the revised pull request left for review or the matter sent back",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      ".github/scripts/revisions/report_revision.py",
      ".github/scripts/erp_ci/revisions/report_revision/"
    ],
    "brief": "Write `.github/scripts/revisions/report_revision.py` so that the tests of `tests/ci/report_revision/` (K04) pass. Read them first: they and the interface below are the contract. If a test is wrong, report it in `blocked_by` (TKT-19) and do not change it.\n\nSpecifications to apply:\n- UC-F25-13 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md (revise, checks run, review again; 2e cannot revise: maintainer)\n- BR-F25-05 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md\n- E-F25-05 docs/specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md\n- FL-F25-04 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-04-approve-and-govern.md\n\nTicket: docs/tickets/T1.23/TICKET.md, criteria 5 and 6.\n\nInterface: `--repo --number --maintainer --outcome success|failure|stuck [--pull-request] [--head-before] [--problem]`. The run's URL is built from `GITHUB_SERVER_URL`, `GITHUB_REPOSITORY` and `GITHUB_RUN_ID` when they are set.\n\nRules:\n- `success` with a pull request whose current `head.sha` (from `gh api repos/<repo>/pulls/<n>`) differs from `--head-before`:\n  - Post one comment on the pull request: revised, the checks run on the new commits, waiting for `@<maintainer>`'s review.\n  - Request the maintainer's review with `gh api repos/<repo>/pulls/<n>/requested_reviewers -f reviewers[]=<login>`.\n- `success` with an unchanged head is stuck.\n- `failure` and `stuck`:\n  - Post one comment on `--number` that mentions `@<maintainer>`, says the agents could not revise and that the matter is theirs, with `--problem` and the run's URL.\n  - Request no review.\n- It never merges, approves, labels or closes anything (BR-F25-05).\n- It exits non-zero only when `gh` fails to post.\n\nShape (TKT-33, AGENT.md 'Harness code'):\n- `.github/scripts/revisions/report_revision.py` is a thin command file, as `.github/scripts/releases/close_done.py` is: no docstring, only `from __future__ import annotations`, `import sys` and `from pathlib import Path` under `# Standard library imports`, and the one `if __name__ == \"__main__\":` block that puts `.github/scripts` first on `sys.path`, imports `ReportRevisionCommand` and calls `sys.exit(ReportRevisionCommand().main(sys.argv[1:]))`.\n- `ReportRevisionCommand`, in `.github/scripts/erp_ci/revisions/report_revision/commands/report_revision_command.py`, subclasses `CiCommand` (`.github/scripts/erp_ci/commands/ci_command.py`) and writes its work in `handle(argv)`, as `.github/scripts/erp_ci/releases/commands/close_done_command.py` does: the usage in its class docstring, the `--help` text in its `DESCRIPTION`, `argparse`, and the only `print` of the task.\n- The logic is the class `ReportRevision`, in `.github/scripts/erp_ci/revisions/report_revision/report_revision.py`, which returns values and never prints, as `.github/scripts/erp_ci/releases/done_closer.py` does. Its exceptions, if it needs any, are `SE` classes one per file in `.github/scripts/erp_ci/revisions/report_revision/models/exceptions/`, re-exported by a sorted `__all__` (a subclass of `SECiError` ends the command with its message on stderr and exit code 1), and its data holders `@dataclass(frozen=True)` or `NamedTuple` classes in `.github/scripts/erp_ci/revisions/report_revision/models/`.\n- `.github/scripts/erp_ci/revisions/` gets no `__init__.py`, as `.github/scripts/erp_ci/spec_checks/` has none, so that each script of the ticket is a sub-package of its own task.\n- No module docstring in any file, and a Google docstring on every class and method, private ones included.\n- One class per file, at most five Python files per folder, the two method banners with the sync methods before the async ones.\n- Standard library and `yaml` only, since it runs on the runner's `python3`.\n- `typing` names only, and never a type written with `|`, even in a docstring (AGENT.md, Typing).\n- `from __future__ import annotations` first, with the import group comments.\n- Logging as AGENT.md says: `CiCommand.main` sends the logs to stderr, so stdout stays the command's output.\n- Messages are full sentences (AGENT.md 'Messages'), in British English, with no em dashes.\n- Keep every exit code and output the tests fix. The new files are never added to the backlog of `pyproject.toml`'s per-file ignores.\n\nReport every choice that had a reasonable alternative (TKT-14).",
    "done_when": "`uv run pytest tests/ci/report_revision -n 2` passes. `uv run ruff check .github/scripts/revisions/report_revision.py .github/scripts/erp_ci/revisions/report_revision` and `uv run ruff format --check .github/scripts/revisions/report_revision.py .github/scripts/erp_ci/revisions/report_revision` pass, and `uv run pytest tests/conventions -n 2` passes.",
    "wave": 2
  },
  {
    "id": "K08",
    "title": "Workflow: revisions.yml, maintainers' comments to approvals and revision runs",
    "agent": "implementer",
    "depends_on": [
      "K03",
      "K05",
      "K06",
      "K07"
    ],
    "files": [
      ".github/workflows/revisions.yml",
      ".github/workflows/ci.yml",
      ".github/workflows/agent.yml",
      "tests/ci/workflows/test_ci_workflow.py",
      "tests/ci/workflows/agent/test_agent_workflow.py"
    ],
    "brief": "Write `.github/workflows/revisions.yml` so that the tests of `tests/ci/workflows/revisions/` and `tests/ci/workflows/test_workflow_security.py` (K03) pass. Read them and the scripts of K05, K06 and K07 first: their arguments are the contract. If a test or a script is wrong, report it in `blocked_by` (TKT-19).\n\nSpecifications to apply:\n- UC-F25-12 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md\n- UC-F25-13 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md\n- FL-F25-04 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-04-approve-and-govern.md\n- E-F25-08 docs/specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md\n- E-F25-05 docs/specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md\n- BR-F25-05 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md\n- BR-F25-07 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md\n- BR-F25-17 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- D434 docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md\n- D437 docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md\n- the repository layout page docs/technical/architecture/repository-layout.md\n\nTicket: docs/tickets/T1.23/TICKET.md, every criterion.\n\nWorkflow-level settings:\n- `on: issue_comment: types: [created]`\n- workflow-level `permissions: contents: read`\n- a header comment that says what the workflow does\n\nJobs:\n- `gate`:\n  - `ubuntu-latest`, permissions `contents: read`, `issues: read`, `pull-requests: read`.\n  - `actions/checkout` pinned to the same SHA and `# v<version>` comment as `automerge.yml`.\n  - Then `python3 .github/scripts/revisions/maintainer_comment.py --repo \"$REPO\" --event \"$GITHUB_EVENT_PATH\" --output \"$GITHUB_OUTPUT\" --agents-login \"$AGENTS_LOGIN\"`, with `GH_TOKEN: ${{ github.token }}`, `REPO: ${{ github.repository }}` and `AGENTS_LOGIN: ${{ vars.DEVOPS_AGENTS_LOGIN }}` in `env`.\n  - It maps every output of the step to a job output.\n- `record`:\n  - `needs: gate`, `if` decision is `approve` or `refuse`, permissions `contents: read`, `issues: write`, `pull-requests: write`.\n  - It runs `record_approval.py` with every value passed through `env:`, never as `${{ }}` inside `run:`.\n- `revise`:\n  - `needs: gate`, `if: needs.gate.outputs.decision == 'revise'`.\n  - `uses: ./.github/workflows/<T1.04's reusable agent workflow>.yml`. Find the file under `.github/workflows/` that declares `on.workflow_call` with a `prompt` input, and do not change it.\n  - `with:` holds the branch `needs.gate.outputs.branch`, in the input T1.04 declares for the ref, and a `prompt` with the stable part first and the request last (T1.04's convention): revise pull request `#<pull_request>` on its own branch as the maintainer asks, commit on that branch, open no new pull request, never merge.\n  - `secrets: inherit`, if T1.04 needs secrets.\n  - If the reusable workflow declares no input for the branch, report `blocked` and name that file and what it lacks. Do not edit it.\n- `report`:\n  - `needs: [gate, revise]`, `if: always() && (decision == 'revise' || decision == 'stuck')`, permissions `issues: write`, `pull-requests: write`.\n  - It runs `report_revision.py`. `--outcome` is `success` when `needs.revise.result == 'success'`, `stuck` for a gate `stuck`, and `failure` otherwise. It passes `--head-before`, `--pull-request` and `--problem` through `env:`.\n\nNothing in the workflow merges, approves, adds `automerge`, uses `--admin` or removes `needs-maintainer-approval` (BR-F25-05, D434). Plan change approved by the person on 2026-12-01: K08 also owns .github/workflows/ci.yml and .github/workflows/agent.yml. (1) In ci.yml add 'feature/**' and 'bugfix/**' to on.push.branches, keeping master, develop, release/** and hotfix/**, so that test_the_ci_push_trigger_covers_agent_branches passes; change nothing else in ci.yml. (2) In agent.yml add an optional `ref` string input (default empty, with a description) to on.workflow_call.inputs and pass it to the actions/checkout step as `ref: ${{ inputs.ref }}` (an empty ref keeps today's default checkout); change nothing else, keep every action pinned to its SHA. (3) In revisions.yml pass `ref: ${{ needs.gate.outputs.branch }}` in the revise job's `with:` instead of carrying the branch inside stable_prompt. Follow-up of the same approved change: K08 also owns tests/ci/workflows/test_ci_workflow.py and tests/ci/workflows/agent/test_agent_workflow.py, which pin the old values. In the first, PUSH_BRANCHES becomes [\"master\", \"develop\", \"release/**\", \"hotfix/**\", \"feature/**\", \"bugfix/**\"]; in the second, the expected input set of test_the_inputs_are_exactly_the_agreed_ones gains the optional `ref` input (string, default empty). Change nothing else in those tests.",
    "done_when": "`uv run pytest tests/ci/workflows -n 2` passes, `tests/ci/workflows/revisions` and `test_workflow_security.py` included. `uv run pytest tests/ci/maintainer_comment tests/ci/record_approval tests/ci/report_revision -n 2` passes, and `python3 -c \"import yaml,sys; yaml.safe_load(open('.github/workflows/revisions.yml'))\"` exits 0. `uv run pytest tests/ci -n 2` passes, including test_the_ci_push_trigger_covers_agent_branches; agent.yml declares the optional `ref` input and its checkout uses it; revisions.yml passes the gate's branch as `ref`.",
    "wave": 3
  },
  {
    "id": "K09",
    "title": "Docs: the revisions workflow on the CI/CD design page",
    "agent": "doc-writer",
    "depends_on": [
      "K08"
    ],
    "files": [
      "docs/technical/delivery/ci-cd-and-stages.md"
    ],
    "brief": "Add `revisions.yml` to the table of the `## Workflows` section of `docs/technical/delivery/ci-cd-and-stages.md`, from what K08 delivered. Read `.github/workflows/revisions.yml` and the three scripts `.github/scripts/revisions/maintainer_comment.py`, `record_approval.py` and `report_revision.py`.\n\nThe row:\n- Workflow: `revisions.yml`.\n- Runs on: a new comment on an issue or a pull request.\n- Does:\n  - Only a repository maintainer's `/approve`, `/refuse <reason>` or `/revise <request>` on an agent's work does anything. Any other comment starts nothing.\n  - An approval or a refusal is kept as an approval record comment naming the maintainer, the decision, the reason and when.\n  - A refusal closes the issue as not planned, so it stays public.\n  - A revision runs the agents' reusable workflow on the same branch, then leaves the pull request for the maintainer's review, never merged. When the agents are stuck, the matter goes back to the maintainer.\n\nAfter the table, add one short paragraph that links the specification pages the workflow applies:\n- UC-F25-12 ../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md\n- UC-F25-13 ../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md\n- E-F25-08 ../../specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md\n- BR-F25-05 ../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md\n- BR-F25-17 ../../specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- D434 ../../specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md\n\nFrom the repository root, those pages are under docs/specs/. Also see FL-F25-04, docs/specs/02-functional/f25-devops-agents/flows/fl-f25-04-approve-and-govern.md, and D437, docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md.\n\nSay what is not built here: the approval and revision screens come with T1.33, and the public vote list with E1.7 (TKT-8). Plain British English, no em dashes, the page's existing table style. Change no other section, and no page of `docs/specs/`.",
    "done_when": "`grep -n 'revisions.yml' docs/technical/delivery/ci-cd-and-stages.md` finds the row in the Workflows table, and every relative link added resolves to an existing file.",
    "wave": 4
  }
]
```

</details>
