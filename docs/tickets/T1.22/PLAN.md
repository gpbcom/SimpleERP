# T1.22: Fix pull request, tests first, plan

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [🏗️ Repository layout](../../technical/architecture/repository-layout.md)
- [🏗️ DevOps](../../technical/operations/devops.md)
- [🔀 FL-F25-03 Bugs](../../specs/02-functional/f25-devops-agents/flows/fl-f25-03-bugs.md)
- [📝 UC-F25-10 Propose the fix as a pull request, tests first](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-10-propose-the-fix-as-a-pull-request-tests-first.md)
- [📝 UC-F25-11 Create the PRODUCT ticket](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-11-create-the-product-ticket.md)
- [📏 BR-F25-08 Fixes start with a failing test](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md)
- [📏 BR-F25-05 Agents never merge or deploy](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md)
- [📏 BR-F25-07 Approval before Ready](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md)
- [🗃️ E-F25-05 Agent pull request](../../specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md)
- [🗃️ E-F25-06 Agent ticket](../../specs/02-functional/f25-devops-agents/data/e-f25-06-agent-ticket.md)
- [📜 D435 The agents' access and limits](../../specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md)
- [📜 D437 DevOps agents live in the CI](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md)
- [📜 D441 The approval label reported and reverted](../../specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md)
- [S-F25-10](../../specs/02-functional/f25-devops-agents/screens/03-bugs/s-f25-10-fix-pull-request.md)
- [S-F25-11](../../specs/02-functional/f25-devops-agents/screens/03-bugs/s-f25-11-product-ticket.md)
- [UC-F25-22](../../specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md)
<!-- /ticket:specs -->

## Summary

T1.22 delivers the tests-first fix job. It is a new workflow, `.github/workflows/agent-fix.yml`, backed by three CI scripts in `.github/scripts/agent_fix/`, each a command file that runs its class of `.github/scripts/erp_ci/agent_fix/` (TKT-33):

- `fix_test_first.py`: the red check runs only the agent's tests-only commit and records the red run as JSON before the fix job starts; the green check confirms the same tests pass on the fix commit while the test files are unchanged.
- `fix_pull_request.py`: creates the `bugfix/GH-<n>-<slug>` branch, then opens the DRAFT pull request, never with `automerge` and never merged.
- `product_ticket.py`: creates the PRODUCT ticket with `needs-maintainer-approval`, linked to the USER feature.

Two of the workflow's jobs call the reusable agent workflow from T1.04. The first writes the test; the second writes the fix.

There are four test tasks in wave 1: one for the red and green checks, one for the branch and pull request, one for the PRODUCT ticket, and one for the workflow's structure and limits (this last one also adds the workflow to the expected list in `test_workflow_security.py`). Wave 2 has four parallel implementation tasks, one per file. Wave 3 has one doc task that updates the workflows table in `docs/technical/delivery/ci-cd-and-stages.md`.

No README task is needed under TKT-29: the README of `.github/` is left out by the rule, and neither `tests/` nor `tests/ci/` has a README. No Playwright task is needed under TKT-21: TICKET.md lists no screen, and `➖ No screen` says the console tickets build S-F25-10 and S-F25-11. The relayed `/issue-plan P1` message was addressed to the coordinator and asks nothing of this planner.

## Assumptions

- The roadmap row names no budget, so TICKET.md says the ticket touches no budget.
- No screen: the ticket changes `.github` only; S-F25-10 and S-F25-11 are built by the console tickets (T1.32).
- The vulnerability fix variant (UC-F25-22) is assumed to belong to T1.28, not this ticket.
- The fix pull request is opened without the `automerge` label, since BR-F25-05 reserves merging to maintainers.
- I could not run `check_ticket.py` or `spec_ids.py` from this planning step; links and IDs were checked by reading the pages and listing the files, so the workflow's check is the first run of the script.
- `tests-evidences/` holds a `.gitkeep` so the folder exists.
- The names of the new files are not given by the specifications. The plan uses `.github/workflows/agent-fix.yml`, `.github/scripts/agent_fix/fix_test_first.py`, `.github/scripts/agent_fix/fix_pull_request.py` and `.github/scripts/agent_fix/product_ticket.py`, with their classes in `.github/scripts/erp_ci/agent_fix/` and their tests in `tests/ci/`. `tests/ci/workflows/` already holds five Python files, so the workflow's test goes in the subfolder `tests/ci/workflows/agent_fix/`.
- How the fix job is started is not settled. It is a reusable workflow (`workflow_call`) that maintainers can also start by hand (`workflow_dispatch`), with the USER ticket and the cause as inputs. T1.21's bug workflow is not changed, because its file name is not known yet; making it call the fix job is a follow-up.
- The agent steps call T1.04's reusable agent workflow, found in `.github/workflows/` at build time rather than by a name written here. As the build study says, the Claude Code action commits to the branch, and a workflow step opens the pull request.
- The red run is recorded as a JSON artifact (`red-run`), in the job summary and in the pull request body. The `fix` job needs the `red` job, so the record exists before any fix commit. No commit status is used, because T1.02 gives the agents' App token only Contents, Issues and Pull requests.
- In P1, only Python pytest tests under a `tests/` folder count as a reproducing test. Pytest's exit code 1 means red. Exit code 0 means not reproduced, and the job stops with a comment on the USER ticket. Any other exit code, or a commit that changes a file outside the tests, is refused and no fix is proposed. Tests are run with `uv run --all-packages pytest`, as CI and TKT-6 do. Vitest and Playwright tests are left for later.
- The fix pull request is a draft to `develop`, as the DevOps page says. It never carries `automerge` and is never marked ready or merged by the job (BR-F25-05). It uses `Refs #<n>` and no closing keyword, so it never closes the USER ticket. This settles the TICKET.md wording "a draft pull request" against its assumption "a normal pull request".
- The fix branch is `bugfix/GH-<n>-<slug>`, after E-F25-05's example. The slug is taken from the USER ticket's sanitised title, cut to 40 characters, and is `fix` when empty.
- The PRODUCT family is the label `PRODUCT`, as the label `USER` marks the USER family in `.github/ISSUE_TEMPLATE/bug.yml`. The labels `PRODUCT` and `needs-maintainer-approval` already exist in the repository, and the job never creates or removes a label.
- The USER feature is the parent issue of the USER ticket (T1.08). The PRODUCT ticket is linked to it in its body and by one comment on the feature, not as a sub-issue, because a USER feature holds exactly one ticket (D433, BR-F25-02).
- The job adds no card to the project and moves no status: the agents' App has no project permission. The D441 guard of T1.03 keeps the PRODUCT ticket's card in Backlog while the label is on.
- The steps that write to GitHub use the agents' App token minted per job, as T1.02 and T1.04 provide it, so that the pull request starts CI. The deterministic jobs run on the same isolated runners as T1.04's reusable workflow.
- No README task is planned. TKT-29 leaves out the README of `.github/`, and neither `tests/` nor `tests/ci/` has a README.

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04) | 4 of 4 |
| 2 | [K05](#k05), [K06](#k06), [K07](#k07), [K08](#k08) | 4 of 4 |
| 3 | [K09](#k09) | 1 of 1 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests of the red and green checks of the tests-first fix | 🧪 test-writer | none | [K05](#k05) |
| 1 | [K02](#k02) Tests of the fix branch and its draft pull request | 🧪 test-writer | none | [K06](#k06) |
| 1 | [K03](#k03) Tests of the PRODUCT ticket created for a fix | 🧪 test-writer | none | [K07](#k07) |
| 1 | [K04](#k04) Tests of the fix workflow's jobs, order and limits | 🧪 test-writer | none | [K08](#k08) |
| 2 | [K05](#k05) Red and green checks of the tests-first fix | 🐍 implementer | [K01](#k01) | [K09](#k09) |
| 2 | [K06](#k06) Fix branch and draft pull request, opened by a workflow step | 🐍 implementer | [K02](#k02) | [K09](#k09) |
| 2 | [K07](#k07) PRODUCT ticket with the approval label, linked to the USER feature | 🐍 implementer | [K03](#k03) | [K09](#k09) |
| 2 | [K08](#k08) The fix job workflow: test, red run, fix, green run, pull request, PRODUCT ticket | 🐍 implementer | [K04](#k04) | [K09](#k09) |
| 3 | [K09](#k09) Document the fix job in the CI/CD workflows table | 📝 doc-writer | [K05](#k05), [K06](#k06), [K07](#k07), [K08](#k08) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests of the red and green checks of the tests-first fix"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests of the fix branch and its draft pull request"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests of the PRODUCT ticket created for a fix"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Tests of the fix workflow's jobs, order and limits"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K05["K05 · 🐍 implementer<br/>Red and green checks of the tests-first fix"]:::implementer
    K06["K06 · 🐍 implementer<br/>Fix branch and draft pull request, opened by a workflow step"]:::implementer
    K07["K07 · 🐍 implementer<br/>PRODUCT ticket with the approval label, linked to the USER feature"]:::implementer
    K08["K08 · 🐍 implementer<br/>The fix job workflow: test, red run, fix, green run, pull request, PRODUCT ticket"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K09["K09 · 📝 doc-writer<br/>Document the fix job in the CI/CD workflows table"]:::doc_writer
  end
  K01 --> K05
  K02 --> K06
  K03 --> K07
  K04 --> K08
  K05 --> K09
  K06 --> K09
  K07 --> K09
  K08 --> K09
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests of the red and green checks of the tests-first fix

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K05](#k05) |

**Files** (only this task may change them in its wave):

- `tests/ci/fix_test_first/helpers.py`
- `tests/ci/fix_test_first/test_red_run.py`
- `tests/ci/fix_test_first/test_green_run.py`

**Done when:** `uv run pytest tests/ci/fix_test_first -n 2` collects every test, and they fail only because `.github/scripts/agent_fix/fix_test_first.py` does not exist yet; `uv run ruff check tests/ci/fix_test_first` and `uv run ruff format --check tests/ci/fix_test_first` pass; `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Write the pytest tests of `.github/scripts/agent_fix/fix_test_first.py`, which does not exist yet: K05 writes it. The script enforces BR-F25-08: a fix starts with a test that reproduces the bug and is seen failing. It is called in two modes.

Specifications applied:
- docs/tickets/T1.22/TICKET.md, acceptance criteria 1 to 3.
- BR-F25-08: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md
- UC-F25-10: docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-10-propose-the-fix-as-a-pull-request-tests-first.md (main flow 1 and 2, error flow 1e 'Test passes: not reproduced')
- FL-F25-03: docs/specs/02-functional/f25-devops-agents/flows/fl-f25-03-bugs.md

Contract to test, exactly:

1. `python3 .github/scripts/agent_fix/fix_test_first.py red --base <ref> --head <ref> --runner "<command>" --record <path>` is run with the cwd at a git checkout of `<head>`.
   - Changed files are `git diff --name-only $(git merge-base <base> <head>) <head>`.
   - Every changed file must be a `.py` file under a folder named `tests`, at any depth. The tests run are the changed files named `test_*.py`, passed to `shlex.split(<command>)`.
   - It writes a JSON record with these keys: `verdict` ('red', 'not-reproduced' or 'refused'), `reason`, `base` (the merge-base SHA), `commit` (the head SHA), `files`, `tests`, `command`, `exit_code` (int, or null when nothing ran), `started_at`, `finished_at` (ISO 8601 UTC) and `log` (the last 200 lines of output).
   - Verdicts: the runner's exit code 1 gives 'red'. Exit code 0 gives 'not-reproduced'. Any other exit code gives 'refused'. These are also 'refused': no changed file, a changed file outside a `tests` folder, no `test_*.py` among the changes, or `git rev-parse <head>` differing from `git rev-parse HEAD`.
   - It prints `verdict: <v>` on stdout. When `GITHUB_OUTPUT` is set, it appends `verdict=<v>` and `commit=<sha>` to it. When `GITHUB_STEP_SUMMARY` is set, it appends a short summary to it. It exits 0 whenever a verdict is written, and 2 on a usage or git error.

2. `python3 .github/scripts/agent_fix/fix_test_first.py green --red-record <path> --head <ref> --runner "<command>" --record <path>` writes a JSON record with these keys: `verdict` ('green', 'still-red' or 'refused'), `reason`, `red_commit`, `commit`, `tests`, `command`, `exit_code`, `started_at`, `finished_at` and `log`.
   - It refuses when any of these holds: the red record's verdict is not 'red'; head equals the red commit; the red commit is not an ancestor of head (`git merge-base --is-ancestor`); one of the red record's `files` differs between the red commit and head; HEAD is not head.
   - Otherwise it runs the red record's `tests`. Exit code 0 gives 'green'; anything else gives 'still-red'. Stdout, `GITHUB_OUTPUT` and the exit codes work as in red mode.

How to write the tests:
- `helpers.py` holds the shared functions. One builds a throwaway git repository in `tmp_path` with a buggy module, a base commit and a branch. One adds a tests-only commit with a failing `tests/test_bug.py`. One adds a fix commit. One runs the script with `subprocess` (`sys.executable` and the script's path from the repository root) and the runner `f"{sys.executable} -m pytest -p no:cacheprovider -q"`, and returns the exit code and the parsed record.
- `test_red_run.py` (class `TestRedRun`) covers: a tests-only commit whose test fails is red, and the record names its commit, command and exit code 1; a test that passes before the fix is not-reproduced; a commit that also changes a source file is refused and runs nothing; no changed file is refused; a test with a collection error (exit code 2) is refused; `GITHUB_OUTPUT` receives the verdict and the commit.
- `test_green_run.py` (class `TestGreenRun`) covers: the fix makes the red test pass, giving green; a fix that leaves the test failing is still-red; a fix commit that changes the red test file is refused; a red record whose verdict is not red is refused; a head that does not descend from the red commit is refused.
- Use real git, no mocks, and follow AGENT.md 'Tests': one class per file, names written as sentences, `pytest.mark.parametrize` for cases of one behaviour, no `|` in types, `from __future__ import annotations`, and helpers imported by their full path (`from tests.ci.fix_test_first.helpers import ...`).

Touch only these files.

### <a id="k02"></a>K02: Tests of the fix branch and its draft pull request

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K06](#k06) |

**Files** (only this task may change them in its wave):

- `tests/ci/fix_pull_request/helpers.py`
- `tests/ci/fix_pull_request/test_fix_branch.py`
- `tests/ci/fix_pull_request/test_fix_pull_request.py`

**Done when:** `uv run pytest tests/ci/fix_pull_request -n 2` collects every test, and they fail only because `.github/scripts/agent_fix/fix_pull_request.py` does not exist yet; `uv run ruff check tests/ci/fix_pull_request` and `uv run ruff format --check tests/ci/fix_pull_request` pass; `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Write the pytest tests of `.github/scripts/agent_fix/fix_pull_request.py`, which does not exist yet: K06 writes it. The script creates the agent's bugfix branch and opens the fix pull request as a workflow step. A workflow step opens the pull request because the Claude Code action commits to a branch and does not open one (D437 and its build study). The pull request is never merged by an agent.

Specifications applied:
- docs/tickets/T1.22/TICKET.md, acceptance criteria 2 and 4.
- UC-F25-10: docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-10-propose-the-fix-as-a-pull-request-tests-first.md
- BR-F25-05: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md
- BR-F25-08: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md
- E-F25-05: docs/specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md (branch example `bugfix/GH-314-...`, kind fix, state in review)
- D435: docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md
- D437: docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md
- devops page: docs/technical/operations/devops.md (a draft pull request for a maintainer)

Contract to test, exactly:

1. `python3 .github/scripts/agent_fix/fix_pull_request.py branch --repo <owner/name> --issue <USER ticket> --base develop` makes the branch.
   - It reads the ticket's title with `gh issue view <n> -R <repo> --json title`.
   - The slug is the title lowercased, every run of characters outside [a-z0-9] turned into one '-', stripped of '-' at both ends, cut to 40 characters, and 'fix' when it ends up empty. The branch is `bugfix/GH-<n>-<slug>`.
   - When `gh api repos/<repo>/git/ref/heads/<branch>` answers, the branch is reused and nothing is created. Otherwise the script reads the SHA of `git/ref/heads/<base>` and creates the branch with `gh api -X POST repos/<repo>/git/refs -f ref=refs/heads/<branch> -f sha=<sha>`.
   - It prints `branch: <name>` and, when `GITHUB_OUTPUT` is set, appends `branch=<name>` to it.

2. `python3 .github/scripts/agent_fix/fix_pull_request.py open --repo <owner/name> --issue <n> --branch <b> --base develop --red-record <path> --green-record <path> --run-url <url>` opens the pull request.
   - It refuses with exit code 2, and makes no gh write, when any of these holds: the red record's verdict is not 'red'; the green record's verdict is not 'green'; the green record's `red_commit` differs from the red record's `commit`.
   - It looks for an open pull request with `gh pr list -R <repo> --head <b> --state open --json number`. When it finds one, it updates its body with `gh pr edit <number> -R <repo> --body-file <file>`, so a rerun never opens a second pull request. Otherwise it runs `gh pr create -R <repo> --draft --base develop --head <b> --title "GH-<n>: <ticket title>" --body-file <file>` and reads the number at the end of the URL that gh prints.
   - The body holds: `Refs #<n>`, never a closing keyword (close, closes, fix, fixes, resolve, resolves followed by #&lt;n>); the red run (red commit SHA, test files, command, 'exit code 1'); the green run (fix commit, exit code 0); the run URL; and the sentence 'Waiting for a maintainer's review: no agent merges this pull request.'
   - It never passes `--label automerge`, never calls `gh pr merge` or `gh pr ready`, and never adds a label.
   - It prints `pull-request: <number>` and, when `GITHUB_OUTPUT` is set, appends `number=<number>` to it.

How to write the tests:
- `helpers.py` holds a stand-in `gh`, written as an executable Python script in `tmp_path/bin` and put first on `PATH`. It answers from a `scenario.json` and logs every call to `calls.jsonl`, as `FAKE_GH` in tests/ci/release/helpers.py and tests/ci/close_done/helpers.py do. Copy the pattern; do not import those modules. It also holds functions that write red and green records (the JSON shape K01 tests: `verdict`, `commit`, `red_commit`, `files`, `tests`, `command`, `exit_code`), run the script with `subprocess`, and return the gh calls.
- `test_fix_branch.py` (class `TestFixBranch`) covers: the slug cases (parametrised); an existing branch is reused; a new branch is created from the base's SHA.
- `test_fix_pull_request.py` (class `TestFixPullRequest`) covers: a draft is opened to develop with the body above; an open pull request is updated and not opened twice; each refusal case is parametrised; no call merges, readies or labels `automerge`; the body has no closing keyword.
- Follow AGENT.md 'Tests': one class per file, no mocks, no `|` in types, helpers imported by their full path.

Touch only these files.

### <a id="k03"></a>K03: Tests of the PRODUCT ticket created for a fix

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K07](#k07) |

**Files** (only this task may change them in its wave):

- `tests/ci/product_ticket/helpers.py`
- `tests/ci/product_ticket/test_product_ticket.py`

**Done when:** `uv run pytest tests/ci/product_ticket -n 2` collects every test, and they fail only because `.github/scripts/agent_fix/product_ticket.py` does not exist yet; `uv run ruff check tests/ci/product_ticket` and `uv run ruff format --check tests/ci/product_ticket` pass; `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Write the pytest tests of `.github/scripts/agent_fix/product_ticket.py`, which does not exist yet: K07 writes it. The script creates the PRODUCT ticket of a fix. The ticket carries `needs-maintainer-approval`, is linked to the USER feature, and stays in Backlog until a maintainer approves it.

Specifications applied:
- docs/tickets/T1.22/TICKET.md, acceptance criteria 5 and 6.
- UC-F25-11: docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-11-create-the-product-ticket.md (main flow: ticket, link, label, Backlog)
- BR-F25-07: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md
- BR-F25-05: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md
- E-F25-06: docs/specs/02-functional/f25-devops-agents/data/e-f25-06-agent-ticket.md (issue, family PRODUCT, approval label needs-maintainer-approval)
- D435: docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md
- D441: docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md

Contract to test, exactly:

`python3 .github/scripts/agent_fix/product_ticket.py --repo <owner/name> --issue <USER ticket> --pull-request <number> --branch <bugfix branch>` works in this order:
1. It finds the USER feature as the parent of the USER ticket, with `gh api graphql` (query `issue(number:$number){ number title parent{ number } }`, number passed with `-F number=<n>`). When there is no parent, it exits 2 and creates nothing.
2. It looks for an existing ticket with `gh issue list -R <repo> --label PRODUCT --state open --json number,body`. An issue whose body holds the marker `<!-- simpleerp-fix: <branch> -->` is reused, so a rerun never creates a second ticket.
3. Otherwise it runs `gh issue create -R <repo> --title "GH-<n>: <USER ticket title>" --label PRODUCT --label needs-maintainer-approval --body-file <file>` and reads the number at the end of the URL that gh prints. The body holds: the marker; 'USER feature: #&lt;feature>'; 'USER ticket: #&lt;n>'; 'Pull request: #&lt;pr>'; and the sentence 'This ticket stays in Backlog until a maintainer removes needs-maintainer-approval.' It holds no closing keyword.
4. It comments on the USER feature with `gh issue comment <feature> -R <repo> --body-file <file>`, naming the PRODUCT ticket, with the marker `<!-- simpleerp-product: <ticket> -->`. It first reads `gh api repos/<repo>/issues/<feature>/comments` and skips the comment when the marker is already there.
5. It never removes a label, never edits or closes an issue, never makes a sub-issue (a USER feature holds exactly one ticket, D433), and never touches a project or its status.
6. It prints `product-ticket: <number>` and, when `GITHUB_OUTPUT` is set, appends `number=<number>` to it.

How to write the tests:
- `helpers.py` holds a stand-in `gh` in `tmp_path/bin` that answers from a `world.json` and logs every call, after the pattern of tests/ci/close_done/helpers.py (copy it; do not import it). It also holds the function that runs the script and returns the calls.
- `test_product_ticket.py` (class `TestProductTicket`) covers: the ticket is created with both labels and the body links the USER feature, the ticket and the pull request; the USER feature gets one comment; a rerun reuses the ticket and adds no second comment; a USER ticket without a parent creates nothing and exits 2; no call removes a label, closes, edits, adds a sub-issue or names `project`.
- Follow AGENT.md 'Tests': one class per file, no mocks, no `|` in types, helpers imported by their full path.

Touch only these files.

### <a id="k04"></a>K04: Tests of the fix workflow's jobs, order and limits

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K08](#k08) |

**Files** (only this task may change them in its wave):

- `tests/ci/workflows/agent_fix/test_agent_fix_workflow.py`
- `tests/ci/workflows/test_workflow_security.py`

**Done when:** `uv run pytest tests/ci/workflows/agent_fix -n 2` collects every test, and they fail only because `.github/workflows/agent-fix.yml` does not exist yet; `uv run pytest tests/ci/workflows/test_workflow_security.py -n 2` fails only on the missing `agent-fix.yml`; `uv run ruff check tests/ci/workflows` and `uv run ruff format --check tests/ci/workflows` pass; `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Write the structural tests of the new workflow `.github/workflows/agent-fix.yml`, which K08 writes. Add `"agent-fix.yml"` to `TestWorkflowSecurity.EXPECTED` in tests/ci/workflows/test_workflow_security.py, keeping the list sorted and every entry already there (other P1 tickets add their own workflows). The workflow is the fix job of FL-F25-03 step 3, followed by the PRODUCT ticket of step 4. It is one of the DevOps agents' workflows of `.github/workflows/`.

Specifications applied:
- docs/tickets/T1.22/TICKET.md, all acceptance criteria.
- UC-F25-10: docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-10-propose-the-fix-as-a-pull-request-tests-first.md
- UC-F25-11: docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-11-create-the-product-ticket.md
- BR-F25-08: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md
- BR-F25-05: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md
- BR-F25-07: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md
- D435: docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md
- D437: docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md
- Repository layout: docs/technical/architecture/repository-layout.md

Use the helpers of tests/ci/workflows/helpers.py (`workflow`, `triggers`, `jobs`, `steps`, `runs`). Write one class `TestAgentFixWorkflow` asserting:
1. Triggers: `workflow_call` and `workflow_dispatch`, each with the required inputs `issue` (the USER ticket number) and `cause` (the root cause and its code location from the bug job).
2. The workflow-level `permissions` are `{contents: read}`.
3. Jobs and their `needs` are, in order: `branch` → `test` → `red` → `fix` → `green` → `pull-request` → `product-ticket`.
4. `test` and `fix` call a local reusable workflow (`uses: ./.github/workflows/<name>.yml`), the one of T1.04 that runs `anthropics/claude-code-action`. Find it from the files rather than writing its name: the called file must itself have `workflow_call` and a step using `anthropics/claude-code-action`. Each passes a `prompt` that names the branch. The `test` prompt says only test files are written. The `fix` prompt says the red test files are not changed.
5. `red` runs `.github/scripts/agent_fix/fix_test_first.py red`, uploads the artifact `red-run`, and exposes the outputs `verdict` and `commit`.
6. `fix` runs only when `needs.red.outputs.verdict == 'red'`, so the red run is recorded before any fix commit (BR-F25-08).
7. When the verdict is not red, a step of `red` comments on the USER ticket that the bug was not reproduced and no fix is proposed (UC-F25-10 1e).
8. `green` runs `.github/scripts/agent_fix/fix_test_first.py green` with the downloaded red record and uploads `green-run`.
9. `pull-request` runs only when green's verdict is 'green', and runs `.github/scripts/agent_fix/fix_pull_request.py open`. `branch` runs `.github/scripts/agent_fix/fix_pull_request.py branch`.
10. `product-ticket` runs `.github/scripts/agent_fix/product_ticket.py` with the pull request's number.
11. No `run:` of any job holds `gh pr merge`, `gh pr ready`, `automerge`, `--remove-label`, `gh project` or `item-edit` (BR-F25-05, D435, D441).
12. Job permissions are as small as each job needs: `pull-requests: write` only on `pull-request`; `issues: write` only on `red` and `product-ticket`; `contents: write` only on `branch`. The reusable-workflow jobs pass the permissions T1.04's workflow declares.
13. Every deterministic job has the same `runs-on` as the job of T1.04's reusable workflow (the isolated runners, D437).

The file security tests already apply to the new workflow through `NAMES`: pinned actions, read-only workflow permissions, no `${{ inputs.` or `${{ github.event` inside a `run:`. Follow AGENT.md 'Tests'. Touch only these files.

### <a id="k05"></a>K05: Red and green checks of the tests-first fix

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01) | [K09](#k09) |

**Files** (only this task may change them in its wave):

- `.github/scripts/agent_fix/fix_test_first.py`
- `.github/scripts/erp_ci/agent_fix/fix_test_first/`

**Done when:** `uv run pytest tests/ci/fix_test_first -n 2` passes. `uv run ruff check .github/scripts/agent_fix/fix_test_first.py .github/scripts/erp_ci/agent_fix/fix_test_first` and `uv run ruff format --check .github/scripts/agent_fix/fix_test_first.py .github/scripts/erp_ci/agent_fix/fix_test_first` pass, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Write `.github/scripts/agent_fix/fix_test_first.py`, a CI step script (AGENT.md: a CI step is a script of `.github/scripts/`). It enforces BR-F25-08 outside the agent's prompt. The red check proves that the agent's tests-only commit reproduces the bug before any fix exists. The green check proves that the fix makes those same tests pass without changing them.

Specifications applied:
- docs/tickets/T1.22/TICKET.md, acceptance criteria 1 to 3.
- BR-F25-08: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md
- UC-F25-10: docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-10-propose-the-fix-as-a-pull-request-tests-first.md
- FL-F25-03: docs/specs/02-functional/f25-devops-agents/flows/fl-f25-03-bugs.md

Implement exactly the contract of K01's tests (tests/ci/fix_test_first/): the `red` and `green` subcommands, their arguments, the JSON record keys, the verdicts ('red', 'not-reproduced', 'refused'; 'green', 'still-red', 'refused'), stdout `verdict: <v>`, `GITHUB_OUTPUT` and `GITHUB_STEP_SUMMARY`, exit code 0 when a verdict is written and 2 on a usage or git error. Read those tests first; they are the specification of the interface.
- Run git and the runner with `subprocess.run` and lists, never `shell=True`.
- Split `--runner` with `shlex`.
- Keep the last 200 lines of the runner's output in the record.

Shape (TKT-33, AGENT.md 'Harness code'):
- `.github/scripts/agent_fix/fix_test_first.py` is a thin command file, as `.github/scripts/releases/close_done.py` is: no docstring, only `from __future__ import annotations`, `import sys` and `from pathlib import Path` under `# Standard library imports`, and the one `if __name__ == "__main__":` block that puts `.github/scripts` first on `sys.path`, imports `FixTestFirstCommand` and calls `sys.exit(FixTestFirstCommand().main(sys.argv[1:]))`.
- `FixTestFirstCommand`, in `.github/scripts/erp_ci/agent_fix/fix_test_first/commands/fix_test_first_command.py`, subclasses `CiCommand` (`.github/scripts/erp_ci/commands/ci_command.py`) and writes its work in `handle(argv)`, as `.github/scripts/erp_ci/releases/commands/close_done_command.py` does: the usage in its class docstring, the `--help` text in its `DESCRIPTION`, `argparse`, and the only `print` of the task.
- The logic is the class `FixTestFirst`, in `.github/scripts/erp_ci/agent_fix/fix_test_first/fix_test_first.py`, which returns values and never prints, as `.github/scripts/erp_ci/releases/done_closer.py` does. Its exceptions, if it needs any, are `SE` classes one per file in `.github/scripts/erp_ci/agent_fix/fix_test_first/models/exceptions/`, re-exported by a sorted `__all__` (a subclass of `SECiError` ends the command with its message on stderr and exit code 1), and its data holders `@dataclass(frozen=True)` or `NamedTuple` classes in `.github/scripts/erp_ci/agent_fix/fix_test_first/models/`.
- `.github/scripts/erp_ci/agent_fix/` gets no `__init__.py`, as `.github/scripts/erp_ci/spec_checks/` has none, so that each script of the ticket is a sub-package of its own task.
- No module docstring in any file, and a Google docstring on every class and method, private ones included.
- One class per file, at most five Python files per folder, the two method banners with the sync methods before the async ones.
- Standard library and `yaml` only, since it runs on the runner's `python3`.
- `typing` names only, and never a type written with `|`, even in a docstring (AGENT.md, Typing).
- `from __future__ import annotations` first, with the import group comments.
- Logging as AGENT.md says: `CiCommand.main` sends the logs to stderr, so stdout stays the command's output.
- Messages are full sentences (AGENT.md 'Messages'), in British English, with no em dashes.
- Keep every exit code and output the tests fix. The new files are never added to the backlog of `pyproject.toml`'s per-file ignores.

Touch only these files. If a test of K01 is wrong, report it in `blocked_by` (TKT-19); do not edit it.

### <a id="k06"></a>K06: Fix branch and draft pull request, opened by a workflow step

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K02](#k02) | [K09](#k09) |

**Files** (only this task may change them in its wave):

- `.github/scripts/agent_fix/fix_pull_request.py`
- `.github/scripts/erp_ci/agent_fix/fix_pull_request/`

**Done when:** `uv run pytest tests/ci/fix_pull_request -n 2` passes. `uv run ruff check .github/scripts/agent_fix/fix_pull_request.py .github/scripts/erp_ci/agent_fix/fix_pull_request` and `uv run ruff format --check .github/scripts/agent_fix/fix_pull_request.py .github/scripts/erp_ci/agent_fix/fix_pull_request` pass, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Write `.github/scripts/agent_fix/fix_pull_request.py`, a CI step script with two subcommands.
- `branch` creates or reuses `bugfix/GH-<n>-<slug>` from `develop` (E-F25-05's branch example).
- `open` opens the fix as a DRAFT pull request to `develop`, or updates the one already open. The body carries the red run and the green run, and the pull request waits for a maintainer's review. A workflow step opens the pull request because the Claude Code action commits to a branch and opens none (D437 build study).
- The script never merges, never marks the pull request ready, and never adds `automerge` (BR-F25-05, D435). Only a maintainer merges.

Specifications applied:
- docs/tickets/T1.22/TICKET.md, acceptance criteria 2 and 4.
- UC-F25-10: docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-10-propose-the-fix-as-a-pull-request-tests-first.md
- BR-F25-05: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md
- BR-F25-08: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md
- E-F25-05: docs/specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md
- D435: docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md
- D437: docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md
- devops page: docs/technical/operations/devops.md

Implement exactly the contract of K02's tests (tests/ci/fix_pull_request/): the arguments, the slug rule, the reuse of an existing branch and of an open pull request, the refusals with exit code 2 before any gh write, the body (`Refs #<n>`, never a closing keyword; red commit, files, command, exit code 1; green commit, exit code 0; the run URL; 'Waiting for a maintainer's review: no agent merges this pull request.'), and the outputs `branch=` and `number=`. Read those tests first.
- Call `gh` with `subprocess.run` and lists, never `shell=True`.
- Write the body to a temporary file and remove it afterwards (TKT-27).
- The ticket title is untrusted text: pass it as one argument, never through a shell.

Shape (TKT-33, AGENT.md 'Harness code'):
- `.github/scripts/agent_fix/fix_pull_request.py` is a thin command file, as `.github/scripts/releases/close_done.py` is: no docstring, only `from __future__ import annotations`, `import sys` and `from pathlib import Path` under `# Standard library imports`, and the one `if __name__ == "__main__":` block that puts `.github/scripts` first on `sys.path`, imports `FixPullRequestCommand` and calls `sys.exit(FixPullRequestCommand().main(sys.argv[1:]))`.
- `FixPullRequestCommand`, in `.github/scripts/erp_ci/agent_fix/fix_pull_request/commands/fix_pull_request_command.py`, subclasses `CiCommand` (`.github/scripts/erp_ci/commands/ci_command.py`) and writes its work in `handle(argv)`, as `.github/scripts/erp_ci/releases/commands/close_done_command.py` does: the usage in its class docstring, the `--help` text in its `DESCRIPTION`, `argparse`, and the only `print` of the task.
- The logic is the class `FixPullRequest`, in `.github/scripts/erp_ci/agent_fix/fix_pull_request/fix_pull_request.py`, which returns values and never prints, as `.github/scripts/erp_ci/releases/done_closer.py` does. Its exceptions, if it needs any, are `SE` classes one per file in `.github/scripts/erp_ci/agent_fix/fix_pull_request/models/exceptions/`, re-exported by a sorted `__all__` (a subclass of `SECiError` ends the command with its message on stderr and exit code 1), and its data holders `@dataclass(frozen=True)` or `NamedTuple` classes in `.github/scripts/erp_ci/agent_fix/fix_pull_request/models/`.
- `.github/scripts/erp_ci/agent_fix/` gets no `__init__.py`, as `.github/scripts/erp_ci/spec_checks/` has none, so that each script of the ticket is a sub-package of its own task.
- No module docstring in any file, and a Google docstring on every class and method, private ones included.
- One class per file, at most five Python files per folder, the two method banners with the sync methods before the async ones.
- Standard library and `yaml` only, since it runs on the runner's `python3`.
- `typing` names only, and never a type written with `|`, even in a docstring (AGENT.md, Typing).
- `from __future__ import annotations` first, with the import group comments.
- Logging as AGENT.md says: `CiCommand.main` sends the logs to stderr, so stdout stays the command's output.
- Messages are full sentences (AGENT.md 'Messages'), in British English, with no em dashes.
- Keep every exit code and output the tests fix. The new files are never added to the backlog of `pyproject.toml`'s per-file ignores. Touch only these files. A wrong test of K02 goes to `blocked_by` (TKT-19).

### <a id="k07"></a>K07: PRODUCT ticket with the approval label, linked to the USER feature

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K03](#k03) | [K09](#k09) |

**Files** (only this task may change them in its wave):

- `.github/scripts/agent_fix/product_ticket.py`
- `.github/scripts/erp_ci/agent_fix/product_ticket/`

**Done when:** `uv run pytest tests/ci/product_ticket -n 2` passes. `uv run ruff check .github/scripts/agent_fix/product_ticket.py .github/scripts/erp_ci/agent_fix/product_ticket` and `uv run ruff format --check .github/scripts/agent_fix/product_ticket.py .github/scripts/erp_ci/agent_fix/product_ticket` pass, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Write `.github/scripts/agent_fix/product_ticket.py`, a CI step script.
- It creates the PRODUCT ticket (E-F25-06: family PRODUCT, approval label `needs-maintainer-approval`) for a fix whose pull request is open.
- It links the ticket to the USER feature, found as the parent of the USER ticket: in the ticket's body and by one comment on the feature.
- It leaves the card in Backlog: it never removes a label, never moves a project status and never closes an issue. The D441 guard of T1.03 keeps the card in Backlog until a maintainer removes the label (BR-F25-07).
- It makes no sub-issue, because a USER feature holds exactly one ticket (D433).

Specifications applied:
- docs/tickets/T1.22/TICKET.md, acceptance criteria 5 and 6.
- UC-F25-11: docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-11-create-the-product-ticket.md
- BR-F25-07: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md
- BR-F25-05: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md
- E-F25-06: docs/specs/02-functional/f25-devops-agents/data/e-f25-06-agent-ticket.md
- D435: docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md
- D441: docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md

Implement exactly the contract of K03's tests (tests/ci/product_ticket/): the arguments, the GraphQL parent lookup, exit code 2 with nothing created when there is no parent, the reuse by the marker `<!-- simpleerp-fix: <branch> -->`, `gh issue create` with `--label PRODUCT --label needs-maintainer-approval`, the body, one comment on the USER feature guarded by `<!-- simpleerp-product: <ticket> -->`, and the output `number=`. Read those tests first.
- Call `gh` with `subprocess.run` and lists, never `shell=True`.
- Remove the temporary body files when done (TKT-27).

Shape (TKT-33, AGENT.md 'Harness code'):
- `.github/scripts/agent_fix/product_ticket.py` is a thin command file, as `.github/scripts/releases/close_done.py` is: no docstring, only `from __future__ import annotations`, `import sys` and `from pathlib import Path` under `# Standard library imports`, and the one `if __name__ == "__main__":` block that puts `.github/scripts` first on `sys.path`, imports `ProductTicketCommand` and calls `sys.exit(ProductTicketCommand().main(sys.argv[1:]))`.
- `ProductTicketCommand`, in `.github/scripts/erp_ci/agent_fix/product_ticket/commands/product_ticket_command.py`, subclasses `CiCommand` (`.github/scripts/erp_ci/commands/ci_command.py`) and writes its work in `handle(argv)`, as `.github/scripts/erp_ci/releases/commands/close_done_command.py` does: the usage in its class docstring, the `--help` text in its `DESCRIPTION`, `argparse`, and the only `print` of the task.
- The logic is the class `ProductTicket`, in `.github/scripts/erp_ci/agent_fix/product_ticket/product_ticket.py`, which returns values and never prints, as `.github/scripts/erp_ci/releases/done_closer.py` does. Its exceptions, if it needs any, are `SE` classes one per file in `.github/scripts/erp_ci/agent_fix/product_ticket/models/exceptions/`, re-exported by a sorted `__all__` (a subclass of `SECiError` ends the command with its message on stderr and exit code 1), and its data holders `@dataclass(frozen=True)` or `NamedTuple` classes in `.github/scripts/erp_ci/agent_fix/product_ticket/models/`.
- `.github/scripts/erp_ci/agent_fix/` gets no `__init__.py`, as `.github/scripts/erp_ci/spec_checks/` has none, so that each script of the ticket is a sub-package of its own task.
- No module docstring in any file, and a Google docstring on every class and method, private ones included.
- One class per file, at most five Python files per folder, the two method banners with the sync methods before the async ones.
- Standard library and `yaml` only, since it runs on the runner's `python3`.
- `typing` names only, and never a type written with `|`, even in a docstring (AGENT.md, Typing).
- `from __future__ import annotations` first, with the import group comments.
- Logging as AGENT.md says: `CiCommand.main` sends the logs to stderr, so stdout stays the command's output.
- Messages are full sentences (AGENT.md 'Messages'), in British English, with no em dashes.
- Keep every exit code and output the tests fix. The new files are never added to the backlog of `pyproject.toml`'s per-file ignores. Touch only these files. A wrong test of K03 goes to `blocked_by` (TKT-19).

### <a id="k08"></a>K08: The fix job workflow: test, red run, fix, green run, pull request, PRODUCT ticket

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K04](#k04) | [K09](#k09) |

**Files** (only this task may change them in its wave):

- `.github/workflows/agent-fix.yml`

**Done when:** `uv run pytest tests/ci/workflows -n 2` passes, `test_workflow_security.py` and `agent_fix/` included; `python3 -c "import yaml; yaml.safe_load(open('.github/workflows/agent-fix.yml'))"` exits 0.

**Brief:**

Write `.github/workflows/agent-fix.yml`, the DevOps agents' fix job (FL-F25-03 steps 3 and 4). It lives in `.github/workflows/`, where the layout puts the agents' workflows (D437).

Specifications applied:
- docs/tickets/T1.22/TICKET.md, all acceptance criteria.
- UC-F25-10: docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-10-propose-the-fix-as-a-pull-request-tests-first.md
- UC-F25-11: docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-11-create-the-product-ticket.md
- BR-F25-08: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md
- BR-F25-05: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md
- BR-F25-07: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md
- E-F25-05: docs/specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md
- E-F25-06: docs/specs/02-functional/f25-devops-agents/data/e-f25-06-agent-ticket.md
- D435: docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md
- D437: docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md
- D441: docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md
- Repository layout: docs/technical/architecture/repository-layout.md
- devops page: docs/technical/operations/devops.md

Triggers and permissions:
- `on: workflow_call` and `workflow_dispatch`, each with the required inputs `issue` (USER ticket number) and `cause` (root cause and code location from T1.21's bug job).
- Workflow-level `permissions: {contents: read}`.

Jobs, in this order, as tests/ci/workflows/agent_fix/test_agent_fix_workflow.py (K04) asserts:
1. `branch` (`contents: write`): runs `python3 .github/scripts/agent_fix/fix_pull_request.py branch --repo "$REPO" --issue "$ISSUE" --base develop`. Output: `branch`.
2. `test`: `uses:` T1.04's reusable agent workflow. Find it in `.github/workflows/`: the file with `workflow_call` that runs `anthropics/claude-code-action`. Pass its inputs as it declares them. The `prompt` puts the stable instructions first: write only a test under a `tests/` folder that reproduces the cause, change no other file, commit it on the branch. Then comes the request, fenced as data: the issue number and the cause (D417 'customer text is untrusted').
3. `red` (`contents: read`, `issues: write`):
   - Check out the branch with full history and install uv as the existing workflows do.
   - Run `python3 .github/scripts/agent_fix/fix_test_first.py red --base origin/develop --head "$HEAD_SHA" --runner "uv run --all-packages pytest" --record red-run.json`.
   - Upload the artifact `red-run`, and expose the outputs `verdict` and `commit`.
   - When the verdict is not 'red', comment on the USER ticket with `gh issue comment` that the bug was not reproduced (or that the commit was refused) and that no fix is proposed (UC-F25-10 1e).
4. `fix`: `if: needs.red.outputs.verdict == 'red'`. Calls the same reusable agent workflow with a prompt to fix the cause on the branch without changing the red test files.
5. `green` (`contents: read`): download `red-run`, run `fix_test_first.py green --red-record red-run.json --head "$HEAD_SHA" --runner "uv run --all-packages pytest" --record green-run.json`, upload `green-run`, and expose `verdict`.
6. `pull-request` (`contents: read`, `pull-requests: write`): `if: needs.green.outputs.verdict == 'green'`. Download both records and run `fix_pull_request.py open ... --run-url` (the run URL from `GITHUB_SERVER_URL`, `GITHUB_REPOSITORY` and `GITHUB_RUN_ID`). Output: `number`.
7. `product-ticket` (`issues: write`): run `python3 .github/scripts/agent_fix/product_ticket.py --repo ... --issue ... --pull-request ... --branch ...`.

Rules:
- Every `uses:` of a third-party action is pinned to a 40-character SHA with a `# v<version>` comment, as in the existing workflows.
- Inputs and event values reach `run:` only through `env:`, never as `${{ inputs.* }}` inside a script.
- Deterministic jobs use the same `runs-on` as T1.04's reusable workflow (the isolated runners).
- The steps that write to GitHub use the agents' App token minted per job, the way T1.04's workflow (and T1.02) do. If none exists yet, use the job's `GITHUB_TOKEN` and report it as an assumption.
- No `gh pr merge`, `gh pr ready`, `automerge`, `--remove-label` or `gh project` anywhere.
- Do not add a concurrency group that competes with the one T1.04's reusable workflow holds.
- Do not change any other workflow, including T1.21's bug workflow. Report the call from the bug job as a follow-up.

Touch only this file. A wrong test of K04 goes to `blocked_by` (TKT-19).

### <a id="k09"></a>K09: Document the fix job in the CI/CD workflows table

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 3 | [K05](#k05), [K06](#k06), [K07](#k07), [K08](#k08) | none |

**Files** (only this task may change them in its wave):

- `docs/technical/delivery/ci-cd-and-stages.md`

**Done when:** The workflows table of docs/technical/delivery/ci-cd-and-stages.md has an `agent-fix.yml` row whose statements match `.github/workflows/agent-fix.yml`, and every relative link it adds opens an existing page (`python3 .claude/scripts/tickets/ticket_refs.py check --ticket T1.22` prints nothing).

**Brief:**

Add a row for `agent-fix.yml` to the workflows table of docs/technical/delivery/ci-cd-and-stages.md (section 'Workflows'), in the same style as its rows.
- Trigger: called by the bug job with the USER ticket and its cause, or by hand.
- What it does: the agent commits a tests-only change on `bugfix/GH-<n>-<slug>`. `fix_test_first.py red` records the red run (artifact `red-run`) before the fix job starts, and a bug whose test passes is told on the issue and stops. The agent commits the fix. `fix_test_first.py green` checks the same tests pass unchanged. `fix_pull_request.py` opens a DRAFT pull request to `develop`, without `automerge`, that only a maintainer merges. `product_ticket.py` creates the PRODUCT ticket with `needs-maintainer-approval`, linked to the USER feature, which stays in Backlog.
- Cite the IDs with links relative to that page: UC-F25-10 and UC-F25-11 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/), BR-F25-08, BR-F25-05 and BR-F25-07 (docs/specs/02-functional/f25-devops-agents/business-rules/), and D437 and D441 (docs/specs/06-decisions/f25-devops-agents/).
- Plain British English, no em dashes, nothing the code does not do.
- Read .github/workflows/agent-fix.yml and the three scripts to confirm each statement.
- docs/specs/ is read-only. Touch only this file.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests of the red and green checks of the tests-first fix",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/ci/fix_test_first/helpers.py",
      "tests/ci/fix_test_first/test_red_run.py",
      "tests/ci/fix_test_first/test_green_run.py"
    ],
    "brief": "Write the pytest tests of `.github/scripts/agent_fix/fix_test_first.py`, which does not exist yet: K05 writes it. The script enforces BR-F25-08: a fix starts with a test that reproduces the bug and is seen failing. It is called in two modes.\n\nSpecifications applied:\n- docs/tickets/T1.22/TICKET.md, acceptance criteria 1 to 3.\n- BR-F25-08: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md\n- UC-F25-10: docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-10-propose-the-fix-as-a-pull-request-tests-first.md (main flow 1 and 2, error flow 1e 'Test passes: not reproduced')\n- FL-F25-03: docs/specs/02-functional/f25-devops-agents/flows/fl-f25-03-bugs.md\n\nContract to test, exactly:\n\n1. `python3 .github/scripts/agent_fix/fix_test_first.py red --base <ref> --head <ref> --runner \"<command>\" --record <path>` is run with the cwd at a git checkout of `<head>`.\n   - Changed files are `git diff --name-only $(git merge-base <base> <head>) <head>`.\n   - Every changed file must be a `.py` file under a folder named `tests`, at any depth. The tests run are the changed files named `test_*.py`, passed to `shlex.split(<command>)`.\n   - It writes a JSON record with these keys: `verdict` ('red', 'not-reproduced' or 'refused'), `reason`, `base` (the merge-base SHA), `commit` (the head SHA), `files`, `tests`, `command`, `exit_code` (int, or null when nothing ran), `started_at`, `finished_at` (ISO 8601 UTC) and `log` (the last 200 lines of output).\n   - Verdicts: the runner's exit code 1 gives 'red'. Exit code 0 gives 'not-reproduced'. Any other exit code gives 'refused'. These are also 'refused': no changed file, a changed file outside a `tests` folder, no `test_*.py` among the changes, or `git rev-parse <head>` differing from `git rev-parse HEAD`.\n   - It prints `verdict: <v>` on stdout. When `GITHUB_OUTPUT` is set, it appends `verdict=<v>` and `commit=<sha>` to it. When `GITHUB_STEP_SUMMARY` is set, it appends a short summary to it. It exits 0 whenever a verdict is written, and 2 on a usage or git error.\n\n2. `python3 .github/scripts/agent_fix/fix_test_first.py green --red-record <path> --head <ref> --runner \"<command>\" --record <path>` writes a JSON record with these keys: `verdict` ('green', 'still-red' or 'refused'), `reason`, `red_commit`, `commit`, `tests`, `command`, `exit_code`, `started_at`, `finished_at` and `log`.\n   - It refuses when any of these holds: the red record's verdict is not 'red'; head equals the red commit; the red commit is not an ancestor of head (`git merge-base --is-ancestor`); one of the red record's `files` differs between the red commit and head; HEAD is not head.\n   - Otherwise it runs the red record's `tests`. Exit code 0 gives 'green'; anything else gives 'still-red'. Stdout, `GITHUB_OUTPUT` and the exit codes work as in red mode.\n\nHow to write the tests:\n- `helpers.py` holds the shared functions. One builds a throwaway git repository in `tmp_path` with a buggy module, a base commit and a branch. One adds a tests-only commit with a failing `tests/test_bug.py`. One adds a fix commit. One runs the script with `subprocess` (`sys.executable` and the script's path from the repository root) and the runner `f\"{sys.executable} -m pytest -p no:cacheprovider -q\"`, and returns the exit code and the parsed record.\n- `test_red_run.py` (class `TestRedRun`) covers: a tests-only commit whose test fails is red, and the record names its commit, command and exit code 1; a test that passes before the fix is not-reproduced; a commit that also changes a source file is refused and runs nothing; no changed file is refused; a test with a collection error (exit code 2) is refused; `GITHUB_OUTPUT` receives the verdict and the commit.\n- `test_green_run.py` (class `TestGreenRun`) covers: the fix makes the red test pass, giving green; a fix that leaves the test failing is still-red; a fix commit that changes the red test file is refused; a red record whose verdict is not red is refused; a head that does not descend from the red commit is refused.\n- Use real git, no mocks, and follow AGENT.md 'Tests': one class per file, names written as sentences, `pytest.mark.parametrize` for cases of one behaviour, no `|` in types, `from __future__ import annotations`, and helpers imported by their full path (`from tests.ci.fix_test_first.helpers import ...`).\n\nTouch only these files.",
    "done_when": "`uv run pytest tests/ci/fix_test_first -n 2` collects every test, and they fail only because `.github/scripts/agent_fix/fix_test_first.py` does not exist yet; `uv run ruff check tests/ci/fix_test_first` and `uv run ruff format --check tests/ci/fix_test_first` pass; `uv run pytest tests/conventions -n 2` passes.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests of the fix branch and its draft pull request",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/ci/fix_pull_request/helpers.py",
      "tests/ci/fix_pull_request/test_fix_branch.py",
      "tests/ci/fix_pull_request/test_fix_pull_request.py"
    ],
    "brief": "Write the pytest tests of `.github/scripts/agent_fix/fix_pull_request.py`, which does not exist yet: K06 writes it. The script creates the agent's bugfix branch and opens the fix pull request as a workflow step. A workflow step opens the pull request because the Claude Code action commits to a branch and does not open one (D437 and its build study). The pull request is never merged by an agent.\n\nSpecifications applied:\n- docs/tickets/T1.22/TICKET.md, acceptance criteria 2 and 4.\n- UC-F25-10: docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-10-propose-the-fix-as-a-pull-request-tests-first.md\n- BR-F25-05: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md\n- BR-F25-08: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md\n- E-F25-05: docs/specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md (branch example `bugfix/GH-314-...`, kind fix, state in review)\n- D435: docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md\n- D437: docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md\n- devops page: docs/technical/operations/devops.md (a draft pull request for a maintainer)\n\nContract to test, exactly:\n\n1. `python3 .github/scripts/agent_fix/fix_pull_request.py branch --repo <owner/name> --issue <USER ticket> --base develop` makes the branch.\n   - It reads the ticket's title with `gh issue view <n> -R <repo> --json title`.\n   - The slug is the title lowercased, every run of characters outside [a-z0-9] turned into one '-', stripped of '-' at both ends, cut to 40 characters, and 'fix' when it ends up empty. The branch is `bugfix/GH-<n>-<slug>`.\n   - When `gh api repos/<repo>/git/ref/heads/<branch>` answers, the branch is reused and nothing is created. Otherwise the script reads the SHA of `git/ref/heads/<base>` and creates the branch with `gh api -X POST repos/<repo>/git/refs -f ref=refs/heads/<branch> -f sha=<sha>`.\n   - It prints `branch: <name>` and, when `GITHUB_OUTPUT` is set, appends `branch=<name>` to it.\n\n2. `python3 .github/scripts/agent_fix/fix_pull_request.py open --repo <owner/name> --issue <n> --branch <b> --base develop --red-record <path> --green-record <path> --run-url <url>` opens the pull request.\n   - It refuses with exit code 2, and makes no gh write, when any of these holds: the red record's verdict is not 'red'; the green record's verdict is not 'green'; the green record's `red_commit` differs from the red record's `commit`.\n   - It looks for an open pull request with `gh pr list -R <repo> --head <b> --state open --json number`. When it finds one, it updates its body with `gh pr edit <number> -R <repo> --body-file <file>`, so a rerun never opens a second pull request. Otherwise it runs `gh pr create -R <repo> --draft --base develop --head <b> --title \"GH-<n>: <ticket title>\" --body-file <file>` and reads the number at the end of the URL that gh prints.\n   - The body holds: `Refs #<n>`, never a closing keyword (close, closes, fix, fixes, resolve, resolves followed by #<n>); the red run (red commit SHA, test files, command, 'exit code 1'); the green run (fix commit, exit code 0); the run URL; and the sentence 'Waiting for a maintainer's review: no agent merges this pull request.'\n   - It never passes `--label automerge`, never calls `gh pr merge` or `gh pr ready`, and never adds a label.\n   - It prints `pull-request: <number>` and, when `GITHUB_OUTPUT` is set, appends `number=<number>` to it.\n\nHow to write the tests:\n- `helpers.py` holds a stand-in `gh`, written as an executable Python script in `tmp_path/bin` and put first on `PATH`. It answers from a `scenario.json` and logs every call to `calls.jsonl`, as `FAKE_GH` in tests/ci/release/helpers.py and tests/ci/close_done/helpers.py do. Copy the pattern; do not import those modules. It also holds functions that write red and green records (the JSON shape K01 tests: `verdict`, `commit`, `red_commit`, `files`, `tests`, `command`, `exit_code`), run the script with `subprocess`, and return the gh calls.\n- `test_fix_branch.py` (class `TestFixBranch`) covers: the slug cases (parametrised); an existing branch is reused; a new branch is created from the base's SHA.\n- `test_fix_pull_request.py` (class `TestFixPullRequest`) covers: a draft is opened to develop with the body above; an open pull request is updated and not opened twice; each refusal case is parametrised; no call merges, readies or labels `automerge`; the body has no closing keyword.\n- Follow AGENT.md 'Tests': one class per file, no mocks, no `|` in types, helpers imported by their full path.\n\nTouch only these files.",
    "done_when": "`uv run pytest tests/ci/fix_pull_request -n 2` collects every test, and they fail only because `.github/scripts/agent_fix/fix_pull_request.py` does not exist yet; `uv run ruff check tests/ci/fix_pull_request` and `uv run ruff format --check tests/ci/fix_pull_request` pass; `uv run pytest tests/conventions -n 2` passes.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests of the PRODUCT ticket created for a fix",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/ci/product_ticket/helpers.py",
      "tests/ci/product_ticket/test_product_ticket.py"
    ],
    "brief": "Write the pytest tests of `.github/scripts/agent_fix/product_ticket.py`, which does not exist yet: K07 writes it. The script creates the PRODUCT ticket of a fix. The ticket carries `needs-maintainer-approval`, is linked to the USER feature, and stays in Backlog until a maintainer approves it.\n\nSpecifications applied:\n- docs/tickets/T1.22/TICKET.md, acceptance criteria 5 and 6.\n- UC-F25-11: docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-11-create-the-product-ticket.md (main flow: ticket, link, label, Backlog)\n- BR-F25-07: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md\n- BR-F25-05: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md\n- E-F25-06: docs/specs/02-functional/f25-devops-agents/data/e-f25-06-agent-ticket.md (issue, family PRODUCT, approval label needs-maintainer-approval)\n- D435: docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md\n- D441: docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md\n\nContract to test, exactly:\n\n`python3 .github/scripts/agent_fix/product_ticket.py --repo <owner/name> --issue <USER ticket> --pull-request <number> --branch <bugfix branch>` works in this order:\n1. It finds the USER feature as the parent of the USER ticket, with `gh api graphql` (query `issue(number:$number){ number title parent{ number } }`, number passed with `-F number=<n>`). When there is no parent, it exits 2 and creates nothing.\n2. It looks for an existing ticket with `gh issue list -R <repo> --label PRODUCT --state open --json number,body`. An issue whose body holds the marker `<!-- simpleerp-fix: <branch> -->` is reused, so a rerun never creates a second ticket.\n3. Otherwise it runs `gh issue create -R <repo> --title \"GH-<n>: <USER ticket title>\" --label PRODUCT --label needs-maintainer-approval --body-file <file>` and reads the number at the end of the URL that gh prints. The body holds: the marker; 'USER feature: #<feature>'; 'USER ticket: #<n>'; 'Pull request: #<pr>'; and the sentence 'This ticket stays in Backlog until a maintainer removes needs-maintainer-approval.' It holds no closing keyword.\n4. It comments on the USER feature with `gh issue comment <feature> -R <repo> --body-file <file>`, naming the PRODUCT ticket, with the marker `<!-- simpleerp-product: <ticket> -->`. It first reads `gh api repos/<repo>/issues/<feature>/comments` and skips the comment when the marker is already there.\n5. It never removes a label, never edits or closes an issue, never makes a sub-issue (a USER feature holds exactly one ticket, D433), and never touches a project or its status.\n6. It prints `product-ticket: <number>` and, when `GITHUB_OUTPUT` is set, appends `number=<number>` to it.\n\nHow to write the tests:\n- `helpers.py` holds a stand-in `gh` in `tmp_path/bin` that answers from a `world.json` and logs every call, after the pattern of tests/ci/close_done/helpers.py (copy it; do not import it). It also holds the function that runs the script and returns the calls.\n- `test_product_ticket.py` (class `TestProductTicket`) covers: the ticket is created with both labels and the body links the USER feature, the ticket and the pull request; the USER feature gets one comment; a rerun reuses the ticket and adds no second comment; a USER ticket without a parent creates nothing and exits 2; no call removes a label, closes, edits, adds a sub-issue or names `project`.\n- Follow AGENT.md 'Tests': one class per file, no mocks, no `|` in types, helpers imported by their full path.\n\nTouch only these files.",
    "done_when": "`uv run pytest tests/ci/product_ticket -n 2` collects every test, and they fail only because `.github/scripts/agent_fix/product_ticket.py` does not exist yet; `uv run ruff check tests/ci/product_ticket` and `uv run ruff format --check tests/ci/product_ticket` pass; `uv run pytest tests/conventions -n 2` passes.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Tests of the fix workflow's jobs, order and limits",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/ci/workflows/agent_fix/test_agent_fix_workflow.py",
      "tests/ci/workflows/test_workflow_security.py"
    ],
    "brief": "Write the structural tests of the new workflow `.github/workflows/agent-fix.yml`, which K08 writes. Add `\"agent-fix.yml\"` to `TestWorkflowSecurity.EXPECTED` in tests/ci/workflows/test_workflow_security.py, keeping the list sorted and every entry already there (other P1 tickets add their own workflows). The workflow is the fix job of FL-F25-03 step 3, followed by the PRODUCT ticket of step 4. It is one of the DevOps agents' workflows of `.github/workflows/`.\n\nSpecifications applied:\n- docs/tickets/T1.22/TICKET.md, all acceptance criteria.\n- UC-F25-10: docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-10-propose-the-fix-as-a-pull-request-tests-first.md\n- UC-F25-11: docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-11-create-the-product-ticket.md\n- BR-F25-08: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md\n- BR-F25-05: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md\n- BR-F25-07: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md\n- D435: docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md\n- D437: docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md\n- Repository layout: docs/technical/architecture/repository-layout.md\n\nUse the helpers of tests/ci/workflows/helpers.py (`workflow`, `triggers`, `jobs`, `steps`, `runs`). Write one class `TestAgentFixWorkflow` asserting:\n1. Triggers: `workflow_call` and `workflow_dispatch`, each with the required inputs `issue` (the USER ticket number) and `cause` (the root cause and its code location from the bug job).\n2. The workflow-level `permissions` are `{contents: read}`.\n3. Jobs and their `needs` are, in order: `branch` → `test` → `red` → `fix` → `green` → `pull-request` → `product-ticket`.\n4. `test` and `fix` call a local reusable workflow (`uses: ./.github/workflows/<name>.yml`), the one of T1.04 that runs `anthropics/claude-code-action`. Find it from the files rather than writing its name: the called file must itself have `workflow_call` and a step using `anthropics/claude-code-action`. Each passes a `prompt` that names the branch. The `test` prompt says only test files are written. The `fix` prompt says the red test files are not changed.\n5. `red` runs `.github/scripts/agent_fix/fix_test_first.py red`, uploads the artifact `red-run`, and exposes the outputs `verdict` and `commit`.\n6. `fix` runs only when `needs.red.outputs.verdict == 'red'`, so the red run is recorded before any fix commit (BR-F25-08).\n7. When the verdict is not red, a step of `red` comments on the USER ticket that the bug was not reproduced and no fix is proposed (UC-F25-10 1e).\n8. `green` runs `.github/scripts/agent_fix/fix_test_first.py green` with the downloaded red record and uploads `green-run`.\n9. `pull-request` runs only when green's verdict is 'green', and runs `.github/scripts/agent_fix/fix_pull_request.py open`. `branch` runs `.github/scripts/agent_fix/fix_pull_request.py branch`.\n10. `product-ticket` runs `.github/scripts/agent_fix/product_ticket.py` with the pull request's number.\n11. No `run:` of any job holds `gh pr merge`, `gh pr ready`, `automerge`, `--remove-label`, `gh project` or `item-edit` (BR-F25-05, D435, D441).\n12. Job permissions are as small as each job needs: `pull-requests: write` only on `pull-request`; `issues: write` only on `red` and `product-ticket`; `contents: write` only on `branch`. The reusable-workflow jobs pass the permissions T1.04's workflow declares.\n13. Every deterministic job has the same `runs-on` as the job of T1.04's reusable workflow (the isolated runners, D437).\n\nThe file security tests already apply to the new workflow through `NAMES`: pinned actions, read-only workflow permissions, no `${{ inputs.` or `${{ github.event` inside a `run:`. Follow AGENT.md 'Tests'. Touch only these files.",
    "done_when": "`uv run pytest tests/ci/workflows/agent_fix -n 2` collects every test, and they fail only because `.github/workflows/agent-fix.yml` does not exist yet; `uv run pytest tests/ci/workflows/test_workflow_security.py -n 2` fails only on the missing `agent-fix.yml`; `uv run ruff check tests/ci/workflows` and `uv run ruff format --check tests/ci/workflows` pass; `uv run pytest tests/conventions -n 2` passes.",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Red and green checks of the tests-first fix",
    "agent": "implementer",
    "depends_on": [
      "K01"
    ],
    "files": [
      ".github/scripts/agent_fix/fix_test_first.py",
      ".github/scripts/erp_ci/agent_fix/fix_test_first/"
    ],
    "brief": "Write `.github/scripts/agent_fix/fix_test_first.py`, a CI step script (AGENT.md: a CI step is a script of `.github/scripts/`). It enforces BR-F25-08 outside the agent's prompt. The red check proves that the agent's tests-only commit reproduces the bug before any fix exists. The green check proves that the fix makes those same tests pass without changing them.\n\nSpecifications applied:\n- docs/tickets/T1.22/TICKET.md, acceptance criteria 1 to 3.\n- BR-F25-08: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md\n- UC-F25-10: docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-10-propose-the-fix-as-a-pull-request-tests-first.md\n- FL-F25-03: docs/specs/02-functional/f25-devops-agents/flows/fl-f25-03-bugs.md\n\nImplement exactly the contract of K01's tests (tests/ci/fix_test_first/): the `red` and `green` subcommands, their arguments, the JSON record keys, the verdicts ('red', 'not-reproduced', 'refused'; 'green', 'still-red', 'refused'), stdout `verdict: <v>`, `GITHUB_OUTPUT` and `GITHUB_STEP_SUMMARY`, exit code 0 when a verdict is written and 2 on a usage or git error. Read those tests first; they are the specification of the interface.\n- Run git and the runner with `subprocess.run` and lists, never `shell=True`.\n- Split `--runner` with `shlex`.\n- Keep the last 200 lines of the runner's output in the record.\n\nShape (TKT-33, AGENT.md 'Harness code'):\n- `.github/scripts/agent_fix/fix_test_first.py` is a thin command file, as `.github/scripts/releases/close_done.py` is: no docstring, only `from __future__ import annotations`, `import sys` and `from pathlib import Path` under `# Standard library imports`, and the one `if __name__ == \"__main__\":` block that puts `.github/scripts` first on `sys.path`, imports `FixTestFirstCommand` and calls `sys.exit(FixTestFirstCommand().main(sys.argv[1:]))`.\n- `FixTestFirstCommand`, in `.github/scripts/erp_ci/agent_fix/fix_test_first/commands/fix_test_first_command.py`, subclasses `CiCommand` (`.github/scripts/erp_ci/commands/ci_command.py`) and writes its work in `handle(argv)`, as `.github/scripts/erp_ci/releases/commands/close_done_command.py` does: the usage in its class docstring, the `--help` text in its `DESCRIPTION`, `argparse`, and the only `print` of the task.\n- The logic is the class `FixTestFirst`, in `.github/scripts/erp_ci/agent_fix/fix_test_first/fix_test_first.py`, which returns values and never prints, as `.github/scripts/erp_ci/releases/done_closer.py` does. Its exceptions, if it needs any, are `SE` classes one per file in `.github/scripts/erp_ci/agent_fix/fix_test_first/models/exceptions/`, re-exported by a sorted `__all__` (a subclass of `SECiError` ends the command with its message on stderr and exit code 1), and its data holders `@dataclass(frozen=True)` or `NamedTuple` classes in `.github/scripts/erp_ci/agent_fix/fix_test_first/models/`.\n- `.github/scripts/erp_ci/agent_fix/` gets no `__init__.py`, as `.github/scripts/erp_ci/spec_checks/` has none, so that each script of the ticket is a sub-package of its own task.\n- No module docstring in any file, and a Google docstring on every class and method, private ones included.\n- One class per file, at most five Python files per folder, the two method banners with the sync methods before the async ones.\n- Standard library and `yaml` only, since it runs on the runner's `python3`.\n- `typing` names only, and never a type written with `|`, even in a docstring (AGENT.md, Typing).\n- `from __future__ import annotations` first, with the import group comments.\n- Logging as AGENT.md says: `CiCommand.main` sends the logs to stderr, so stdout stays the command's output.\n- Messages are full sentences (AGENT.md 'Messages'), in British English, with no em dashes.\n- Keep every exit code and output the tests fix. The new files are never added to the backlog of `pyproject.toml`'s per-file ignores.\n\nTouch only these files. If a test of K01 is wrong, report it in `blocked_by` (TKT-19); do not edit it.",
    "done_when": "`uv run pytest tests/ci/fix_test_first -n 2` passes. `uv run ruff check .github/scripts/agent_fix/fix_test_first.py .github/scripts/erp_ci/agent_fix/fix_test_first` and `uv run ruff format --check .github/scripts/agent_fix/fix_test_first.py .github/scripts/erp_ci/agent_fix/fix_test_first` pass, and `uv run pytest tests/conventions -n 2` passes.",
    "wave": 2
  },
  {
    "id": "K06",
    "title": "Fix branch and draft pull request, opened by a workflow step",
    "agent": "implementer",
    "depends_on": [
      "K02"
    ],
    "files": [
      ".github/scripts/agent_fix/fix_pull_request.py",
      ".github/scripts/erp_ci/agent_fix/fix_pull_request/"
    ],
    "brief": "Write `.github/scripts/agent_fix/fix_pull_request.py`, a CI step script with two subcommands.\n- `branch` creates or reuses `bugfix/GH-<n>-<slug>` from `develop` (E-F25-05's branch example).\n- `open` opens the fix as a DRAFT pull request to `develop`, or updates the one already open. The body carries the red run and the green run, and the pull request waits for a maintainer's review. A workflow step opens the pull request because the Claude Code action commits to a branch and opens none (D437 build study).\n- The script never merges, never marks the pull request ready, and never adds `automerge` (BR-F25-05, D435). Only a maintainer merges.\n\nSpecifications applied:\n- docs/tickets/T1.22/TICKET.md, acceptance criteria 2 and 4.\n- UC-F25-10: docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-10-propose-the-fix-as-a-pull-request-tests-first.md\n- BR-F25-05: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md\n- BR-F25-08: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md\n- E-F25-05: docs/specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md\n- D435: docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md\n- D437: docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md\n- devops page: docs/technical/operations/devops.md\n\nImplement exactly the contract of K02's tests (tests/ci/fix_pull_request/): the arguments, the slug rule, the reuse of an existing branch and of an open pull request, the refusals with exit code 2 before any gh write, the body (`Refs #<n>`, never a closing keyword; red commit, files, command, exit code 1; green commit, exit code 0; the run URL; 'Waiting for a maintainer's review: no agent merges this pull request.'), and the outputs `branch=` and `number=`. Read those tests first.\n- Call `gh` with `subprocess.run` and lists, never `shell=True`.\n- Write the body to a temporary file and remove it afterwards (TKT-27).\n- The ticket title is untrusted text: pass it as one argument, never through a shell.\n\nShape (TKT-33, AGENT.md 'Harness code'):\n- `.github/scripts/agent_fix/fix_pull_request.py` is a thin command file, as `.github/scripts/releases/close_done.py` is: no docstring, only `from __future__ import annotations`, `import sys` and `from pathlib import Path` under `# Standard library imports`, and the one `if __name__ == \"__main__\":` block that puts `.github/scripts` first on `sys.path`, imports `FixPullRequestCommand` and calls `sys.exit(FixPullRequestCommand().main(sys.argv[1:]))`.\n- `FixPullRequestCommand`, in `.github/scripts/erp_ci/agent_fix/fix_pull_request/commands/fix_pull_request_command.py`, subclasses `CiCommand` (`.github/scripts/erp_ci/commands/ci_command.py`) and writes its work in `handle(argv)`, as `.github/scripts/erp_ci/releases/commands/close_done_command.py` does: the usage in its class docstring, the `--help` text in its `DESCRIPTION`, `argparse`, and the only `print` of the task.\n- The logic is the class `FixPullRequest`, in `.github/scripts/erp_ci/agent_fix/fix_pull_request/fix_pull_request.py`, which returns values and never prints, as `.github/scripts/erp_ci/releases/done_closer.py` does. Its exceptions, if it needs any, are `SE` classes one per file in `.github/scripts/erp_ci/agent_fix/fix_pull_request/models/exceptions/`, re-exported by a sorted `__all__` (a subclass of `SECiError` ends the command with its message on stderr and exit code 1), and its data holders `@dataclass(frozen=True)` or `NamedTuple` classes in `.github/scripts/erp_ci/agent_fix/fix_pull_request/models/`.\n- `.github/scripts/erp_ci/agent_fix/` gets no `__init__.py`, as `.github/scripts/erp_ci/spec_checks/` has none, so that each script of the ticket is a sub-package of its own task.\n- No module docstring in any file, and a Google docstring on every class and method, private ones included.\n- One class per file, at most five Python files per folder, the two method banners with the sync methods before the async ones.\n- Standard library and `yaml` only, since it runs on the runner's `python3`.\n- `typing` names only, and never a type written with `|`, even in a docstring (AGENT.md, Typing).\n- `from __future__ import annotations` first, with the import group comments.\n- Logging as AGENT.md says: `CiCommand.main` sends the logs to stderr, so stdout stays the command's output.\n- Messages are full sentences (AGENT.md 'Messages'), in British English, with no em dashes.\n- Keep every exit code and output the tests fix. The new files are never added to the backlog of `pyproject.toml`'s per-file ignores. Touch only these files. A wrong test of K02 goes to `blocked_by` (TKT-19).",
    "done_when": "`uv run pytest tests/ci/fix_pull_request -n 2` passes. `uv run ruff check .github/scripts/agent_fix/fix_pull_request.py .github/scripts/erp_ci/agent_fix/fix_pull_request` and `uv run ruff format --check .github/scripts/agent_fix/fix_pull_request.py .github/scripts/erp_ci/agent_fix/fix_pull_request` pass, and `uv run pytest tests/conventions -n 2` passes.",
    "wave": 2
  },
  {
    "id": "K07",
    "title": "PRODUCT ticket with the approval label, linked to the USER feature",
    "agent": "implementer",
    "depends_on": [
      "K03"
    ],
    "files": [
      ".github/scripts/agent_fix/product_ticket.py",
      ".github/scripts/erp_ci/agent_fix/product_ticket/"
    ],
    "brief": "Write `.github/scripts/agent_fix/product_ticket.py`, a CI step script.\n- It creates the PRODUCT ticket (E-F25-06: family PRODUCT, approval label `needs-maintainer-approval`) for a fix whose pull request is open.\n- It links the ticket to the USER feature, found as the parent of the USER ticket: in the ticket's body and by one comment on the feature.\n- It leaves the card in Backlog: it never removes a label, never moves a project status and never closes an issue. The D441 guard of T1.03 keeps the card in Backlog until a maintainer removes the label (BR-F25-07).\n- It makes no sub-issue, because a USER feature holds exactly one ticket (D433).\n\nSpecifications applied:\n- docs/tickets/T1.22/TICKET.md, acceptance criteria 5 and 6.\n- UC-F25-11: docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-11-create-the-product-ticket.md\n- BR-F25-07: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md\n- BR-F25-05: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md\n- E-F25-06: docs/specs/02-functional/f25-devops-agents/data/e-f25-06-agent-ticket.md\n- D435: docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md\n- D441: docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md\n\nImplement exactly the contract of K03's tests (tests/ci/product_ticket/): the arguments, the GraphQL parent lookup, exit code 2 with nothing created when there is no parent, the reuse by the marker `<!-- simpleerp-fix: <branch> -->`, `gh issue create` with `--label PRODUCT --label needs-maintainer-approval`, the body, one comment on the USER feature guarded by `<!-- simpleerp-product: <ticket> -->`, and the output `number=`. Read those tests first.\n- Call `gh` with `subprocess.run` and lists, never `shell=True`.\n- Remove the temporary body files when done (TKT-27).\n\nShape (TKT-33, AGENT.md 'Harness code'):\n- `.github/scripts/agent_fix/product_ticket.py` is a thin command file, as `.github/scripts/releases/close_done.py` is: no docstring, only `from __future__ import annotations`, `import sys` and `from pathlib import Path` under `# Standard library imports`, and the one `if __name__ == \"__main__\":` block that puts `.github/scripts` first on `sys.path`, imports `ProductTicketCommand` and calls `sys.exit(ProductTicketCommand().main(sys.argv[1:]))`.\n- `ProductTicketCommand`, in `.github/scripts/erp_ci/agent_fix/product_ticket/commands/product_ticket_command.py`, subclasses `CiCommand` (`.github/scripts/erp_ci/commands/ci_command.py`) and writes its work in `handle(argv)`, as `.github/scripts/erp_ci/releases/commands/close_done_command.py` does: the usage in its class docstring, the `--help` text in its `DESCRIPTION`, `argparse`, and the only `print` of the task.\n- The logic is the class `ProductTicket`, in `.github/scripts/erp_ci/agent_fix/product_ticket/product_ticket.py`, which returns values and never prints, as `.github/scripts/erp_ci/releases/done_closer.py` does. Its exceptions, if it needs any, are `SE` classes one per file in `.github/scripts/erp_ci/agent_fix/product_ticket/models/exceptions/`, re-exported by a sorted `__all__` (a subclass of `SECiError` ends the command with its message on stderr and exit code 1), and its data holders `@dataclass(frozen=True)` or `NamedTuple` classes in `.github/scripts/erp_ci/agent_fix/product_ticket/models/`.\n- `.github/scripts/erp_ci/agent_fix/` gets no `__init__.py`, as `.github/scripts/erp_ci/spec_checks/` has none, so that each script of the ticket is a sub-package of its own task.\n- No module docstring in any file, and a Google docstring on every class and method, private ones included.\n- One class per file, at most five Python files per folder, the two method banners with the sync methods before the async ones.\n- Standard library and `yaml` only, since it runs on the runner's `python3`.\n- `typing` names only, and never a type written with `|`, even in a docstring (AGENT.md, Typing).\n- `from __future__ import annotations` first, with the import group comments.\n- Logging as AGENT.md says: `CiCommand.main` sends the logs to stderr, so stdout stays the command's output.\n- Messages are full sentences (AGENT.md 'Messages'), in British English, with no em dashes.\n- Keep every exit code and output the tests fix. The new files are never added to the backlog of `pyproject.toml`'s per-file ignores. Touch only these files. A wrong test of K03 goes to `blocked_by` (TKT-19).",
    "done_when": "`uv run pytest tests/ci/product_ticket -n 2` passes. `uv run ruff check .github/scripts/agent_fix/product_ticket.py .github/scripts/erp_ci/agent_fix/product_ticket` and `uv run ruff format --check .github/scripts/agent_fix/product_ticket.py .github/scripts/erp_ci/agent_fix/product_ticket` pass, and `uv run pytest tests/conventions -n 2` passes.",
    "wave": 2
  },
  {
    "id": "K08",
    "title": "The fix job workflow: test, red run, fix, green run, pull request, PRODUCT ticket",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      ".github/workflows/agent-fix.yml"
    ],
    "brief": "Write `.github/workflows/agent-fix.yml`, the DevOps agents' fix job (FL-F25-03 steps 3 and 4). It lives in `.github/workflows/`, where the layout puts the agents' workflows (D437).\n\nSpecifications applied:\n- docs/tickets/T1.22/TICKET.md, all acceptance criteria.\n- UC-F25-10: docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-10-propose-the-fix-as-a-pull-request-tests-first.md\n- UC-F25-11: docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-11-create-the-product-ticket.md\n- BR-F25-08: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md\n- BR-F25-05: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md\n- BR-F25-07: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md\n- E-F25-05: docs/specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md\n- E-F25-06: docs/specs/02-functional/f25-devops-agents/data/e-f25-06-agent-ticket.md\n- D435: docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md\n- D437: docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md\n- D441: docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md\n- Repository layout: docs/technical/architecture/repository-layout.md\n- devops page: docs/technical/operations/devops.md\n\nTriggers and permissions:\n- `on: workflow_call` and `workflow_dispatch`, each with the required inputs `issue` (USER ticket number) and `cause` (root cause and code location from T1.21's bug job).\n- Workflow-level `permissions: {contents: read}`.\n\nJobs, in this order, as tests/ci/workflows/agent_fix/test_agent_fix_workflow.py (K04) asserts:\n1. `branch` (`contents: write`): runs `python3 .github/scripts/agent_fix/fix_pull_request.py branch --repo \"$REPO\" --issue \"$ISSUE\" --base develop`. Output: `branch`.\n2. `test`: `uses:` T1.04's reusable agent workflow. Find it in `.github/workflows/`: the file with `workflow_call` that runs `anthropics/claude-code-action`. Pass its inputs as it declares them. The `prompt` puts the stable instructions first: write only a test under a `tests/` folder that reproduces the cause, change no other file, commit it on the branch. Then comes the request, fenced as data: the issue number and the cause (D417 'customer text is untrusted').\n3. `red` (`contents: read`, `issues: write`):\n   - Check out the branch with full history and install uv as the existing workflows do.\n   - Run `python3 .github/scripts/agent_fix/fix_test_first.py red --base origin/develop --head \"$HEAD_SHA\" --runner \"uv run --all-packages pytest\" --record red-run.json`.\n   - Upload the artifact `red-run`, and expose the outputs `verdict` and `commit`.\n   - When the verdict is not 'red', comment on the USER ticket with `gh issue comment` that the bug was not reproduced (or that the commit was refused) and that no fix is proposed (UC-F25-10 1e).\n4. `fix`: `if: needs.red.outputs.verdict == 'red'`. Calls the same reusable agent workflow with a prompt to fix the cause on the branch without changing the red test files.\n5. `green` (`contents: read`): download `red-run`, run `fix_test_first.py green --red-record red-run.json --head \"$HEAD_SHA\" --runner \"uv run --all-packages pytest\" --record green-run.json`, upload `green-run`, and expose `verdict`.\n6. `pull-request` (`contents: read`, `pull-requests: write`): `if: needs.green.outputs.verdict == 'green'`. Download both records and run `fix_pull_request.py open ... --run-url` (the run URL from `GITHUB_SERVER_URL`, `GITHUB_REPOSITORY` and `GITHUB_RUN_ID`). Output: `number`.\n7. `product-ticket` (`issues: write`): run `python3 .github/scripts/agent_fix/product_ticket.py --repo ... --issue ... --pull-request ... --branch ...`.\n\nRules:\n- Every `uses:` of a third-party action is pinned to a 40-character SHA with a `# v<version>` comment, as in the existing workflows.\n- Inputs and event values reach `run:` only through `env:`, never as `${{ inputs.* }}` inside a script.\n- Deterministic jobs use the same `runs-on` as T1.04's reusable workflow (the isolated runners).\n- The steps that write to GitHub use the agents' App token minted per job, the way T1.04's workflow (and T1.02) do. If none exists yet, use the job's `GITHUB_TOKEN` and report it as an assumption.\n- No `gh pr merge`, `gh pr ready`, `automerge`, `--remove-label` or `gh project` anywhere.\n- Do not add a concurrency group that competes with the one T1.04's reusable workflow holds.\n- Do not change any other workflow, including T1.21's bug workflow. Report the call from the bug job as a follow-up.\n\nTouch only this file. A wrong test of K04 goes to `blocked_by` (TKT-19).",
    "done_when": "`uv run pytest tests/ci/workflows -n 2` passes, `test_workflow_security.py` and `agent_fix/` included; `python3 -c \"import yaml; yaml.safe_load(open('.github/workflows/agent-fix.yml'))\"` exits 0.",
    "wave": 2
  },
  {
    "id": "K09",
    "title": "Document the fix job in the CI/CD workflows table",
    "agent": "doc-writer",
    "depends_on": [
      "K05",
      "K06",
      "K07",
      "K08"
    ],
    "files": [
      "docs/technical/delivery/ci-cd-and-stages.md"
    ],
    "brief": "Add a row for `agent-fix.yml` to the workflows table of docs/technical/delivery/ci-cd-and-stages.md (section 'Workflows'), in the same style as its rows.\n- Trigger: called by the bug job with the USER ticket and its cause, or by hand.\n- What it does: the agent commits a tests-only change on `bugfix/GH-<n>-<slug>`. `fix_test_first.py red` records the red run (artifact `red-run`) before the fix job starts, and a bug whose test passes is told on the issue and stops. The agent commits the fix. `fix_test_first.py green` checks the same tests pass unchanged. `fix_pull_request.py` opens a DRAFT pull request to `develop`, without `automerge`, that only a maintainer merges. `product_ticket.py` creates the PRODUCT ticket with `needs-maintainer-approval`, linked to the USER feature, which stays in Backlog.\n- Cite the IDs with links relative to that page: UC-F25-10 and UC-F25-11 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/), BR-F25-08, BR-F25-05 and BR-F25-07 (docs/specs/02-functional/f25-devops-agents/business-rules/), and D437 and D441 (docs/specs/06-decisions/f25-devops-agents/).\n- Plain British English, no em dashes, nothing the code does not do.\n- Read .github/workflows/agent-fix.yml and the three scripts to confirm each statement.\n- docs/specs/ is read-only. Touch only this file.",
    "done_when": "The workflows table of docs/technical/delivery/ci-cd-and-stages.md has an `agent-fix.yml` row whose statements match `.github/workflows/agent-fix.yml`, and every relative link it adds opens an existing page (`python3 .claude/scripts/tickets/ticket_refs.py check --ticket T1.22` prints nothing).",
    "wave": 3
  }
]
```

</details>
