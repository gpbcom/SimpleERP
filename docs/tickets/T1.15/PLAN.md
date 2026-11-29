# T1.15: Draft pull request and run checkpoints, plan

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [UC-F25-36](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md)
- [E-F25-23](../../specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md)
- [UC-F25-37](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md)
- [🔀 FL-F25-08 The agent team builds an approved ticket](../../specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md)
- [📏 BR-F25-29 A draft pull request carries its evidence and screenshots](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-29-a-draft-pull-request-carries-its-evidence-and-screenshots.md)
- [📏 BR-F25-05 Agents never merge or deploy](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md)
- [📏 BR-F25-30 One active run per repository, resumed from its checkpoint](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md)
- [🗃️ E-F25-22 Verification](../../specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md)
- [📜 D567 The agent team: roles, contract, worktrees, one-commit verification](../../specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)
- [📜 D437 DevOps agents live in the CI](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md)
- [🏗️ DevOps](../../technical/operations/devops.md)
- [S-F25-36](../../specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-36-draft-pull-request.md)
- [S-F25-37](../../specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-37-run-resume.md)
<!-- /ticket:specs -->

## Summary

T1.15 is planned as 11 tasks in 4 waves. All the code is stdlib Python scripts in `.github/scripts/`, one reusable workflow, two composite actions and a body template in `.claude/`, each with its tests in `tests/ci/`. Wave 1 has five test-writer tasks. K01 tests the draft pull request script (acceptance criteria 1 to 5 and 8). K02 tests the checkpoint store on GitHub (criteria 6 to 8). K03 tests the resume decision against real git repositories (criteria 7 and 9). K04 tests the reusable workflow and the two composite actions statically, and adds the new workflow to the workflow-security list. K05 tests that `automerge.yml` never merges a draft. Wave 2 has four implementer tasks, each depending on its own tests. K06 writes `draft_pull_request.py` and the `DRAFT_PULL_REQUEST.md` body template. K07 writes `run_checkpoint.py`, which saves, marks and loads one comment per run on the ticket's issue. K08 writes `resume_run.py`. K10 changes `automerge.yml` to skip drafts. Wave 3: K09 writes `agent-draft-pull-request.yml` and the composite actions `run-checkpoint` and `run-resume`. It depends on K04 and on the three scripts. Wave 4: K11 (doc-writer) updates `docs/technical/delivery/ci-cd-and-stages.md`. Every brief fixes the shared contracts (command lines, exit codes, gh calls, the JSON of the verification, the release engineer's summary and the checkpoint), so the waves can run in parallel. No README task is needed: TKT-29 excludes the READMEs of `.claude/` and `.github/`, and no folder with a README changes. No front end changes, so there is no Playwright task (S-F25-36 and S-F25-37 are built by T1.34). Nothing in this task asked me to change any file outside the plan, and I wrote no file.

## Assumptions

- The roadmap row names no budget, so the ticket touches none.
- The roadmap row says the checkpoint is kept on GitHub, while E-F25-23 says the DevOps agents' service stores it and marks its queue 'to check when building'. The ticket keeps the checkpoint on GitHub and builds no queue beyond one active run per repository.
- The specifications settle no storage format for the checkpoint or the pull request body, so the choice is left to the plan.
- The ticket builds no screen: it changes only .github and .claude, and S-F25-36 and S-F25-37 are built by T1.34.
- The epic row has no anchor of its own, so the Epic link points to the epics section of the phase page (#epics).
- The checkpoint is kept on GitHub, as the roadmap row and TICKET.md say, as one comment per run on the ticket's issue. The comment starts with the marker `<!-- agent-run-checkpoint run=<run> -->` and holds a JSON block, edited in place at each save. That keeps it apart from every tracked file and from any commit, and the API can read it for T1.34. The specifications settle no storage form. A git ref or an Actions artifact were the alternatives: artifacts expire, and a ref lives in the repository.
- The queue of E-F25-23 and BR-F25-30 is not built, as the TICKET.md assumption says. One active run per repository is T1.04's concurrency group. The `queued` state is only validated, and resume_run refuses it.
- E-F25-23 lists the "integration status" (UC-F25-37) but gives it no fields. The checkpoint adds `integration_branch` and `candidate_commit` so that a rerun can check that no integrated commit was lost. It also holds `issue`, the issue its comment lives on.
- The draft step reads the verification as a JSON file with the E-F25-22 field names in snake_case. It reads the release engineer's text as a summary JSON (title, issue, problem, changes, acceptance, known_limits, review). T1.14 is not built yet, so if it merges a different verification format, K06 reports a blocker instead of adapting it silently.
- The checkpoint's `owner` (E-F25-23) is the GitHub login of the actor who started the run, which is already public on GitHub.
- When an agent tries to mark the draft ready, approve it or merge it, GitHub refuses it through the App rights and branch protection of T1.02 and the Bash allow-list of T1.04. This ticket makes sure that its own step never does any of these, never adds `automerge` and removes it if found, and that `automerge.yml` never merges a draft.
- The body's GitHub CI section is written apart from the local checks, saying the results are not reported yet. Filling it in when CI ends (UC-F25-36 step 5 and 5a) is not in the ticket's acceptance criteria and is left as a follow-up.
- Resuming after a budget stop or a turn-limit stop (UC-F25-37 3a, 3b and its criterion 5) is not in the ticket's acceptance criteria, and depends on the budgets of T1.25. The checkpoint records the stop cause so that this can be added later. Telling the hosting engineer and the maintainer about a missing commit is done here by the failed step's message. Notifications and the audit events belong to T1.26 and T1.12.
- The screenshots of a FRONTEND ticket are image paths under `docs/specs/` that exist at the verified commit. The body links each one by its blob URL at that commit.
- The body template is `.claude/skills/ticket/templates/DRAFT_PULL_REQUEST.md`, the `.claude` part of the ticket's Where. Maintainers may reorder or reword its sections (BR-F25-29 Configurable). Each section is a required placeholder, so it cannot be removed. The body refers to the issue as `#<n>` with no closing keyword: the maintainer who merges decides.
- The scripts use only the standard library, because the workflows run them with the runner's `python3`, as `automerge.yml` runs `close_done.py`. The reusable workflow takes the runner labels as a required input, so that no label of T1.01 or T1.04 is invented. Its job timeout is set at 10 minutes, a value the specifications do not give.
- No README task: TKT-29 excludes the READMEs of `.claude/` and `.github/`, and the ticket changes no folder that has a README. The only documentation is `docs/technical/delivery/ci-cd-and-stages.md`. The "Today" section of `docs/technical/operations/devops.md` is left to T1.36, as the roadmap says.
- Adding `agent-draft-pull-request.yml` and changing `automerge.yml` both touch `.github/workflows/`, so `automerge.yml` labels this ticket's pull request `needs-person`, and a person merges it (TKT-15, TKT-28).
- The ticket shares `tests/ci/workflows/test_workflow_security.py` and `docs/technical/delivery/ci-cd-and-stages.md` with other P1 tickets that add workflows (T1.03, T1.04). The start rule's file lock (TKT-16) runs them one after another.

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05) | 5 of 5 |
| 2 | [K06](#k06), [K07](#k07), [K08](#k08), [K10](#k10) | 4 of 4 |
| 3 | [K09](#k09) | 1 of 1 |
| 4 | [K11](#k11) | 1 of 1 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests: the draft pull request step (open, update, body, screenshots, never merged) | 🧪 test-writer | none | [K06](#k06) |
| 1 | [K02](#k02) Tests: the run checkpoint saved on GitHub apart from the code | 🧪 test-writer | none | [K07](#k07) |
| 1 | [K03](#k03) Tests: resuming an interrupted run from its checkpoint | 🧪 test-writer | none | [K08](#k08) |
| 1 | [K04](#k04) Tests: the reusable draft workflow and the checkpoint actions | 🧪 test-writer | none | [K09](#k09) |
| 1 | [K05](#k05) Tests: automerge never merges a draft pull request | 🧪 test-writer | none | [K10](#k10) |
| 2 | [K06](#k06) The draft pull request step and its body template | 🐍 implementer | [K01](#k01) | [K09](#k09) |
| 2 | [K07](#k07) The run checkpoint store on GitHub | 🐍 implementer | [K02](#k02) | [K09](#k09) |
| 2 | [K08](#k08) The resume decision of an interrupted run | 🐍 implementer | [K03](#k03) | [K09](#k09) |
| 2 | [K10](#k10) automerge.yml skips draft pull requests | 🐍 implementer | [K05](#k05) | [K11](#k11) |
| 3 | [K09](#k09) The reusable draft workflow and the checkpoint and resume actions | 🐍 implementer | [K04](#k04), [K06](#k06), [K07](#k07), [K08](#k08) | [K11](#k11) |
| 4 | [K11](#k11) Docs: the draft workflow, the checkpoint actions and automerge in CI/CD and stages | 📝 doc-writer | [K09](#k09), [K10](#k10) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests: the draft pull request step (open, update, body, screenshots, never merged)"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests: the run checkpoint saved on GitHub apart from the code"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests: resuming an interrupted run from its checkpoint"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Tests: the reusable draft workflow and the checkpoint actions"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Tests: automerge never merges a draft pull request"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K06["K06 · 🐍 implementer<br/>The draft pull request step and its body template"]:::implementer
    K07["K07 · 🐍 implementer<br/>The run checkpoint store on GitHub"]:::implementer
    K08["K08 · 🐍 implementer<br/>The resume decision of an interrupted run"]:::implementer
    K10["K10 · 🐍 implementer<br/>automerge.yml skips draft pull requests"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K09["K09 · 🐍 implementer<br/>The reusable draft workflow and the checkpoint and resume actions"]:::implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K11["K11 · 📝 doc-writer<br/>Docs: the draft workflow, the checkpoint actions and automerge in CI/CD and stages"]:::doc_writer
  end
  K01 --> K06
  K02 --> K07
  K03 --> K08
  K05 --> K10
  K04 --> K09
  K06 --> K09
  K07 --> K09
  K08 --> K09
  K09 --> K11
  K10 --> K11
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests: the draft pull request step (open, update, body, screenshots, never merged)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K06](#k06) |

**Files** (only this task may change them in its wave):

- `tests/ci/draft_pull_request/helpers.py`
- `tests/ci/draft_pull_request/drafting.py`
- `tests/ci/draft_pull_request/test_draft_pull_request_open.py`
- `tests/ci/draft_pull_request/test_draft_pull_request_body.py`
- `tests/ci/draft_pull_request/test_draft_pull_request_never_merges.py`

**Done when:** `uv run ruff check tests/ci/draft_pull_request` passes, and `uv run pytest tests/ci/draft_pull_request -n 2` collects every test and fails only because `.github/scripts/draft_pull_request.py` does not exist yet.

**Brief:**

Write the failing tests of `.github/scripts/draft_pull_request.py`. K06 writes that script, so do not create it. It is the workflow step that opens the DRAFT pull request after a PASS. Specifications: [UC-F25-36](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md), [BR-F25-29](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-29-a-draft-pull-request-carries-its-evidence-and-screenshots.md), [BR-F25-05](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), [E-F25-22](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md), [E-F25-23](docs/specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md), [UC-F25-37](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md) (criterion 2), [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md), [D437](docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md). TICKET.md: `docs/tickets/T1.15/TICKET.md`, acceptance criteria 1 to 5 and 8.

The contract to test (fixed, K06 implements it):
`python3 .github/scripts/draft_pull_request.py --repo <owner/name> --branch <head> --base <base> --verification <file> --summary <file> --body-file <path> [--checkpoint <file>] [--frontend] [--screenshot <path> ...] [--template <file>]`, run with the cwd inside the checkout.
- Exit codes: 0 means opened or updated, and the script prints `pull_request=<n>` on stdout. 1 means refused: the reasons go to stderr, and the script makes no `pr create` or `pr edit` call. 2 is a usage error.
- The verification JSON (E-F25-22, snake_case) looks like this: `{"ticket": 314, "candidate_commit": "<40 hex>", "cycle": 0, "state": "Passed", "verdict": "PASS", "checks": [{"name": "tests", "command": "uv run pytest tests -n 2", "exit_code": 0, "evidence": "reports/pytest.xml"}]}`. Anything other than state Passed with verdict PASS is refused.
- The summary JSON, written by the release engineer, looks like this: `{"title": "...", "issue": 314, "problem": "...", "changes": ["..."], "acceptance": [{"criterion": "...", "result": "passed"}], "known_limits": ["..."], "review": "..."}`. Every field is required and non-empty.
- The checkpoint JSON, when given, may name `draft_pull_request` (an int or null).
- gh calls (the stand-in must answer exactly these):
  - `gh api repos/<repo>/git/ref/heads/<branch> --jq .object.sha` returns the remote head.
  - `gh pr view <n> -R <repo> --json number,state,headRefName,isDraft,labels`
  - `gh pr list -R <repo> --head <branch> --state open --json number,isDraft,labels`
  - `gh pr create -R <repo> --draft --base <base> --head <branch> --title <title> --body-file <file>` prints `https://github.com/<repo>/pull/<n>`.
  - `gh pr edit <n> -R <repo> --title <title> --body-file <file>`
  - `gh pr edit <n> -R <repo> --remove-label automerge`

Build the stand-in the way `tests/ci/close_done/helpers.py` and `tests/ci/release/helpers.py` do. In `helpers.py`, write a FAKE_GH script that answers from a world.json, applies `--jq` with jq, logs every call, and copies the content of any `--body-file` into the log at call time. Also put there a `run_draft(tmp_path, world, *args)` function. Run it in a temporary git repository whose HEAD commit is the verified commit and holds a screenshot `docs/specs/02-functional/f99-x/images/s-f99-01.png`. Put the body file and the JSON inputs in a folder outside that repository. `drafting.py` holds the one result class, `Drafting` (the process result, the calls, the bodies), like `tests/ci/close_done/closing.py`.

Tests, one `Test<Subject>` class per file, named as sentences:
- `test_draft_pull_request_open.py`:
  - A Passed verification with a head equal to its commit and no open pull request: one `pr create` with `--draft` and `--head <branch>`, then `pull_request=<n>` is printed (criterion 1).
  - A head that differs from the verified commit: exit 1, both commits named, no create or edit (criterion 2).
  - An open pull request of the branch: `pr edit` of that number and no `pr create` (criterion 3).
  - A checkpoint naming 57, open on the branch: 57 is edited and none is created (criterion 8).
  - A checkpoint naming a pull request that is CLOSED or MERGED: exit 1, nothing created (UC-F25-37 6e).
  - A verification that is not Passed or not PASS: refused.
- `test_draft_pull_request_body.py`:
  - The body holds the issue as `#314`, the problem, each change, each acceptance result, the full 40-character verified commit, each check's command, exit code and evidence copied verbatim, the known limits, the review instructions, and a GitHub CI section apart from the local checks (criterion 1).
  - A summary missing a field, or a check without an integer `exit_code`: exit 1, the missing parts listed, no create (UC-F25-36 3e).
  - `--frontend` without `--screenshot`: refused (criterion 4).
  - `--frontend` with the screenshot: the body links it by its blob URL at the verified commit (`https://github.com/<repo>/blob/<sha>/<path>?raw=true`).
  - A screenshot path that is missing at the verified commit, or outside `docs/specs/`: refused.
  - A `--template` that lacks one of the placeholders `{{issue}} {{problem}} {{changes}} {{acceptance}} {{verified_commit}} {{commands}} {{known_limits}} {{review}} {{screenshots}} {{ci}}`: refused, naming it.
  - A `--body-file` inside the checkout: refused, and nothing is written.
  - After a success, `git status --porcelain` of the checkout is empty and its HEAD is unchanged: the body is kept outside every tracked file.
- `test_draft_pull_request_never_merges.py`:
  - No call is ever `pr merge`, `pr ready`, `pr review` or one that adds the label `automerge`, in every scenario (parametrize).
  - An existing pull request labelled `automerge`: the label is removed with `--remove-label automerge`, and stderr reports it (criterion 5).

Rules: AGENT.md "Tests" and "Typing" (no `|` unions, `typing` generics, one class per file, at most five Python files per folder, no `__init__.py`). Format only your files with `uv run ruff format <files>`.

### <a id="k02"></a>K02: Tests: the run checkpoint saved on GitHub apart from the code

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K07](#k07) |

**Files** (only this task may change them in its wave):

- `tests/ci/run_checkpoint/helpers.py`
- `tests/ci/run_checkpoint/stored.py`
- `tests/ci/run_checkpoint/test_run_checkpoint_save.py`
- `tests/ci/run_checkpoint/test_run_checkpoint_load.py`
- `tests/ci/run_checkpoint/test_run_checkpoint_mark.py`

**Done when:** `uv run ruff check tests/ci/run_checkpoint` passes, and `uv run pytest tests/ci/run_checkpoint -n 2` collects every test and fails only because `.github/scripts/run_checkpoint.py` does not exist yet.

**Brief:**

Write the failing tests of `.github/scripts/run_checkpoint.py`. K07 writes that script, so do not create it. It saves the run checkpoint after each stage, on GitHub and apart from every tracked file. Specifications: [E-F25-23](docs/specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md), [UC-F25-37](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md), [BR-F25-30](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), [UC-F25-36](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md) (the pull request recorded in the checkpoint), [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md), [DevOps](docs/technical/operations/devops.md) ("checkpoints on GitHub so a rerun resumes"). TICKET.md: `docs/tickets/T1.15/TICKET.md`, acceptance criteria 6, 7 and 8.

The contract to test (fixed, K07 implements it):
- The checkpoint JSON has these fields:
  - `run` (a string of digits, the Actions run id), `repository` (`owner/name`, which must equal `--repo`), `issue` (int), `starting_commit` (40 lowercase hex).
  - `worker_branches`: a list of `{role, branch, commits: [40 hex, ...]}`.
  - `integration_branch` (string or null), `candidate_commit` (40 hex or null).
  - `stage`: one of `started`, `workers_done`, `integrated`, `verified`, `pull_request_open`.
  - `verified_commit` (40 hex or null), `draft_pull_request` (int or null).
  - `stop_cause`: one of `none`, `lost_runner`, `timeout`, `turn_limit`, `budget`.
  - `metrics`: `{elapsed_s, ai_cost_usd, repair_cycles, maintainer_interventions}`, numbers of at least 0, with a bool refused.
  - `saved_at`: set by the script, UTC `YYYY-MM-DDTHH:MM:SSZ`.
  - `state`: one of `queued`, `active`, `interrupted`, `finished`, `abandoned`.
  - `owner`: a non-empty GitHub login.
- It is stored as ONE comment per run on the ticket's issue. The comment's first line is `<!-- agent-run-checkpoint run=<run> -->`, then a sentence, then a &#96;&#96;&#96;json block with the checkpoint.
- gh calls (the stand-in must answer exactly these):
  - `gh api "repos/<repo>/issues/<issue>/comments?per_page=100" --paginate --jq '.[] | {id, body}'` (one JSON object per line).
  - `gh api -X POST repos/<repo>/issues/<issue>/comments -f body=<text>`
  - `gh api -X PATCH repos/<repo>/issues/comments/<id> -f body=<text>`
- The subcommands:
  - `save --repo R --issue N --file <checkpoint.json>` validates the checkpoint, then creates the comment or edits the run's comment in place.
  - `mark --repo R --issue N --run RUN --stage S [--state S] [--stop-cause C] [--verified-commit SHA] [--candidate-commit SHA] [--integration-branch B] [--pull-request N]` loads the stored checkpoint, applies the given values (an empty string means not given), then saves under the same rules.
  - `load --repo R --issue N --run RUN --out <file>` writes the checkpoint to `--out`, which must be outside the checkout.
- Exit codes: 0 done; 1 refused (nothing written); 2 usage; 3 unreadable checkpoint (a broken JSON, an invalid field, two comments for one run), with the reason on stderr; 4 no checkpoint for the run.
- Save and mark refuse with exit 1 and write nothing when:
  - the starting commit changes;
  - a recorded worker branch or worker commit disappears (no commit lost);
  - `draft_pull_request` changes once set (no second pull request);
  - a metric decreases (metrics add up across resumes);
  - the stored state is `finished` or `abandoned`.

Build a stand-in gh like `tests/ci/close_done/helpers.py`: it keeps the comments in a world.json, applies `--jq` with jq, and logs the calls. `helpers.py` also holds `a_checkpoint(**changes)` and `run_checkpoint(tmp_path, world, *args)`, which runs the script with the cwd in a temporary git repository with one commit. `stored.py` holds the one result class, `Stored`.

Tests, one class per file, named as sentences:
- `test_run_checkpoint_save.py`:
  - A first save posts one comment with the marker and the JSON (criterion 6).
  - A second save of the same run edits that comment, and no second comment exists.
  - Another run gets its own comment.
  - `saved_at` is set.
  - Invalid values are refused, with exit 1 and no call (parametrize): a short commit, an unknown stage, state or stop cause, a negative metric, a bool metric, an empty owner, a repository other than `--repo`.
  - The five refusals listed above.
  - After any save, `git status --porcelain` is empty, HEAD is unchanged and no git write happened: never in a commit of the branch it describes (criterion 6).
- `test_run_checkpoint_load.py`:
  - A stored checkpoint is written to `--out` as saved.
  - No comment for the run gives exit 4.
  - A broken JSON block, an invalid field or two comments for one run give exit 3 with the reason (UC-F25-37 4f).
  - An `--out` inside the checkout is refused.
- `test_run_checkpoint_mark.py`:
  - Marking `integrated` with a candidate commit and integration branch keeps every worker commit (criterion 7).
  - Marking `pull_request_open` with `--pull-request 57 --state finished` records 57, and a later mark with `--pull-request 58` is refused (criterion 8).
  - Empty-string options change nothing.
  - A mark without a stored checkpoint gives exit 4.

Rules: AGENT.md "Tests" and "Typing" (no `|` unions, one class per file, at most five Python files per folder). Format only your files.

### <a id="k03"></a>K03: Tests: resuming an interrupted run from its checkpoint

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K08](#k08) |

**Files** (only this task may change them in its wave):

- `tests/ci/resume_run/helpers.py`
- `tests/ci/resume_run/test_resume_run.py`
- `tests/ci/resume_run/test_resume_run_refusals.py`

**Done when:** `uv run ruff check tests/ci/resume_run` passes, and `uv run pytest tests/ci/resume_run -n 2` collects every test and fails only because `.github/scripts/resume_run.py` does not exist yet.

**Brief:**

Write the failing tests of `.github/scripts/resume_run.py`. K08 writes that script, so do not create it. It decides, from a run checkpoint and the branches of the checkout, where a rerun resumes. Specifications: [UC-F25-37](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md) (main flow 4 to 6, error flows 4e and 4f), [BR-F25-30](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), [E-F25-23](docs/specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md), [E-F25-22](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md) (a verification belongs to one commit), [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md). TICKET.md: `docs/tickets/T1.15/TICKET.md`, acceptance criteria 7, 8 and 9.

The contract to test (fixed, K08 implements it):
`python3 .github/scripts/resume_run.py --checkpoint <file> [--remote origin]`, run with the cwd in a checkout whose remote branches were fetched (`refs/remotes/<remote>/<branch>`). The checkpoint JSON is the one K02 and K07 define:
- `run`, `repository`, `issue`, `starting_commit`, `worker_branches` (a list of `{role, branch, commits}`), `integration_branch`, `candidate_commit`, `stage`, `verified_commit`, `draft_pull_request`, `stop_cause`, `metrics`, `saved_at`, `state`, `owner`.
- `stage` is one of `started`, `workers_done`, `integrated`, `verified`, `pull_request_open`.
- `state` is one of `queued`, `active`, `interrupted`, `finished`, `abandoned`.

On success, exit 0 and these lines on stdout: `resume_at=<workers|integration|verification|pull_request>`, `pull_request=<n or empty>`, `candidate_commit=<sha or empty>`. The stage maps as follows:
- started → workers;
- workers_done → integration;
- integrated → verification;
- verified → pull_request when `verified_commit` is the head of `<remote>/<integration_branch>`, else verification (BR-F25-27);
- pull_request_open → pull_request.

The script refuses with exit 1 and the reasons on stderr when:
- a recorded worker commit is not an ancestor of the head of `<remote>/<branch>`, or the branch is gone. Each missing commit is named with its role and branch;
- the candidate commit is missing from the integration branch;
- the state is `finished`, `abandoned` or `queued`.

An unreadable checkpoint file (broken JSON, a missing field) gives exit 3 with the reason: the script does not guess.

In `helpers.py`, build real git repositories (no mocks), like `tests/harness/publish/test_publish.py` does: a bare remote and a clone, a starting commit, two worker branches with commits, an integration branch whose head is the candidate. Also put there `a_checkpoint(...)` and `run_resume(tmp_path, checkout, checkpoint)`.

Tests, one class per file, named as sentences:
- `test_resume_run.py`:
  - A run interrupted after the integration resumes at the verification, and every recorded commit is still on its branch (criterion 7).
  - A checkpoint naming draft pull request 57 prints `pull_request=57` (criterion 8).
  - Each stage resumes at the next one (parametrize).
  - A verified commit that is no longer the integration head resumes at the verification.
  - An `active` checkpoint, left by a lost runner, resumes.
- `test_resume_run_refusals.py`:
  - A worker branch force-pushed without a recorded commit: exit 1 and that commit's full sha named (criterion 9).
  - A deleted worker branch: its commits are named.
  - A finished or abandoned run is not resumed.
  - A broken checkpoint file gives exit 3.
  - The checkout is left unchanged (`git status --porcelain` empty, HEAD the same).

Rules: AGENT.md "Tests" and "Typing" (no `|` unions, one class per file). Format only your files.

### <a id="k04"></a>K04: Tests: the reusable draft workflow and the checkpoint actions

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K09](#k09) |

**Files** (only this task may change them in its wave):

- `tests/ci/workflows/agent_team/test_agent_draft_pull_request_workflow.py`
- `tests/ci/workflows/agent_team/test_run_checkpoint_actions.py`
- `tests/ci/workflows/test_workflow_security.py`

**Done when:** `uv run ruff check tests/ci/workflows` passes, and `uv run pytest tests/ci/workflows -n 2` fails only on the new tests and on the expected-workflow list, because the workflow and the actions do not exist yet.

**Brief:**

Write the failing static tests of the reusable workflow `.github/workflows/agent-draft-pull-request.yml` and of the composite actions `.github/actions/run-checkpoint/action.yml` and `.github/actions/run-resume/action.yml`. K09 writes all three, so do not create them. Specifications: [UC-F25-36](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md) ("opened by a workflow step with the per-job App token"), [BR-F25-29](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-29-a-draft-pull-request-carries-its-evidence-and-screenshots.md), [BR-F25-05](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), [BR-F25-30](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), [UC-F25-37](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md), [E-F25-23](docs/specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md), [D437](docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md), [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md). TICKET.md: `docs/tickets/T1.15/TICKET.md`, acceptance criteria 1, 5, 6 and 7.

Use `tests/ci/workflows/helpers.py` (`workflow`, `triggers`, `jobs`, `steps`, `runs`) and `yaml.safe_load` for the actions. Put the new tests in the subfolder `tests/ci/workflows/agent_team/`, because `tests/ci/workflows/` already holds five Python files.

The contract to test (fixed, K09 implements it):
- The workflow:
  - Its only trigger is `workflow_call`, with inputs `issue` (number, required), `branch` (string, required), `base` (string, default `develop`), `run` (string, required), `frontend` (boolean, default false), `screenshots` (string, default empty, one path per line), `artifact` (string, required) and `runs-on` (string, required), and the required secret `agent-token`.
  - Its workflow-level permissions are `contents: read`.
  - It has one job `draft` with `timeout-minutes: 10` and permissions exactly `{contents: read, pull-requests: write, issues: write}`.
  - Its steps run in this order: the pinned `actions/checkout` with `fetch-depth: 0` and `persist-credentials: false`; the pinned `actions/download-artifact`; a run of `.github/scripts/run_checkpoint.py load` with `--out "$RUNNER_TEMP/`; a run of `.github/scripts/draft_pull_request.py` with `--body-file "$RUNNER_TEMP/` and `--checkpoint`; then a run of `.github/scripts/run_checkpoint.py mark` with `--stage pull_request_open` and `--state finished`.
  - `GH_TOKEN` comes from `secrets.agent-token`.
  - No run interpolates `${{ inputs.`: the values go through `env`.
  - Its text never holds `automerge`, `gh pr merge`, `gh pr ready`, `gh pr review`, `git commit` or `git push` (criterion 5, and the body is kept outside tracked files).
- `run-checkpoint/action.yml`:
  - A composite action whose inputs include `repo`, `issue`, `run`, `stage`, `state`, `token`, `verified-commit`, `candidate-commit`, `integration-branch`, `pull-request` and `stop-cause`.
  - Its step runs `run_checkpoint.py mark` through `$GITHUB_ACTION_PATH`, with every input passed through `env` and never `${{ inputs.` inside `run`.
  - It never runs `git commit` or `git push`.
- `run-resume/action.yml`:
  - A composite action that runs `run_checkpoint.py load` then `resume_run.py --checkpoint`, both through `$GITHUB_ACTION_PATH`.
  - It writes the outputs `resume-at`, `pull-request` and `candidate-commit` from `$GITHUB_OUTPUT`.
  - It takes its inputs through `env`.

In `tests/ci/workflows/test_workflow_security.py`, add `"agent-draft-pull-request.yml"` to `EXPECTED`, in sorted order (first), so that every security check covers the new workflow. Change nothing else in that file.

Rules: AGENT.md "Tests" and "Typing" (no `|` unions, one class per file). Format only your files.

### <a id="k05"></a>K05: Tests: automerge never merges a draft pull request

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K10](#k10) |

**Files** (only this task may change them in its wave):

- `tests/ci/release/test_automerge.py`
- `tests/ci/release/helpers.py`

**Done when:** `uv run pytest tests/ci/release -n 2` fails only on the two new tests, and `uv run ruff check tests/ci/release` passes.

**Brief:**

Add the failing test showing that `.github/workflows/automerge.yml` never merges a draft pull request, even one labelled `automerge` whose checks all passed. K10 changes the workflow, so do not touch it. Specifications: [BR-F25-05](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md) (merging stays with maintainers), [BR-F25-29](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-29-a-draft-pull-request-carries-its-evidence-and-screenshots.md) (no agent merges it), [UC-F25-36](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md) (error flow 6e), [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md). TICKET.md: `docs/tickets/T1.15/TICKET.md`, acceptance criterion 5.

In `tests/ci/release/helpers.py`, give `scenario(...)` an optional `is_draft: bool = False` that sets `"isDraft"` on the pull request. Leave the key out when it is False, so that the existing scenarios stay as they are. The stand-in gh already applies `--jq` with jq to `scenario["prs"]`. In `tests/ci/release/test_automerge.py`, add to `TestAutomerge`:
- `test_a_draft_pull_request_is_never_merged`: a `feature/...` head to `develop`, labelled `automerge`, checks green, `is_draft=True`. Expect no `pr merge` call, no label call and no DELETE, and the run exits 0.
- `test_the_pull_request_list_asks_whether_it_is_a_draft`: the `pr list` call's `--json` fields include `isDraft`.

Every existing test must still pass. Rules: AGENT.md "Tests" and "Typing" (no `|` unions). Format only the files you edited.

### <a id="k06"></a>K06: The draft pull request step and its body template

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01) | [K09](#k09) |

**Files** (only this task may change them in its wave):

- `.github/scripts/draft_pull_request.py`
- `.claude/skills/ticket/templates/DRAFT_PULL_REQUEST.md`

**Done when:** `uv run pytest tests/ci/draft_pull_request -n 2` passes, and `uv run ruff check .github/scripts/draft_pull_request.py` and `uv run ruff format --check .github/scripts/draft_pull_request.py` pass.

**Brief:**

Write `.github/scripts/draft_pull_request.py`, the workflow step that opens or updates the agent team's DRAFT pull request after a PASS, and its body template `.claude/skills/ticket/templates/DRAFT_PULL_REQUEST.md`. Specifications: [UC-F25-36](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md), [BR-F25-29](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-29-a-draft-pull-request-carries-its-evidence-and-screenshots.md) (the sections, their order and wording configurable by maintainers, none removable), [BR-F25-05](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), [E-F25-22](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md), [E-F25-23](docs/specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md), [UC-F25-37](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md) (6e), [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md), [D437](docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md). TICKET.md: `docs/tickets/T1.15/TICKET.md`, criteria 1 to 5 and 8. The tests of K01 in `tests/ci/draft_pull_request/` are the specification of the behaviour: make them pass without changing them. A wrong test is reported as `blocked_by` (TKT-19).

The contract:
- Command line: `--repo --branch --base --verification --summary --body-file [--checkpoint] [--frontend] [--screenshot ...] [--template]`. `--template` defaults to `.claude/skills/ticket/templates/DRAFT_PULL_REQUEST.md` at the repository root of the cwd.
- Exit codes: 0, printing `pull_request=<n>`; 1 refused, with the reasons on stderr; 2 usage.
- The gh calls are exactly the ones listed in K01: the remote head through `git/ref/heads`, then `pr view` of the checkpoint's pull request, `pr list`, `pr create --draft ... --body-file` or `pr edit ... --body-file`, and `pr edit --remove-label automerge` when the label is found, reported on stderr.

The order of the work:
1. Validate the inputs and the template. Every placeholder is required: `{{issue}} {{problem}} {{changes}} {{acceptance}} {{verified_commit}} {{commands}} {{known_limits}} {{review}} {{screenshots}} {{ci}}`.
2. Refuse when the verification is not state Passed with verdict PASS, when the remote head differs from `candidate_commit` (name both), when the summary misses a part, when a check has no integer exit code, when `--frontend` comes without a screenshot, or when a screenshot is outside `docs/specs/` or missing at the verified commit (`git cat-file -e <sha>:<path>`).
3. Refuse a `--body-file` inside `git rev-parse --show-toplevel`.
4. Render the body: the issue as `#<n>` without a closing keyword; the commands, exit codes and evidence copied verbatim in a table or code; the full 40-character commit; each screenshot as `![<path>](https://github.com/<repo>/blob/<sha>/<path>?raw=true)`, or a line saying the ticket is not FRONTEND; and the GitHub CI section, apart from the local checks, saying the CI results are not reported yet.
5. Write the body only to `--body-file`.
6. When the checkpoint names a pull request: update it if it is OPEN on the branch, and refuse if it is CLOSED or MERGED (no new one). Else update the open pull request of the branch, else create a draft.
7. Never call `pr merge`, `pr ready` or `pr review`, and never add a label.

The template: a Markdown body with one heading per section, in the order of BR-F25-29 (issue and problem, changes, acceptance results, verified commit, commands with exit codes and evidence, known limits, how to review, screenshots, GitHub CI), each with its placeholder, and a comment saying maintainers may reorder or reword the sections but not remove a placeholder.

Rules:
- **Standard library only:** the workflow runs the script with the runner's `python3`, as `automerge.yml` runs `.github/scripts/close_done.py`.
- Follow the shape of `close_done.py`: a module docstring, `USAGE`, one class with Google docstrings, `ClassVar` constants, banners, sync methods before async ones, and an argparse entry point (allowed in `.github/scripts`).
- No `|` unions: use `Optional`, `List`, `Dict`, `Union`.
- British English and the messages rules of AGENT.md.
- `uv run ruff format` only your file.

If T1.14 has merged a verification record whose format differs from this JSON, report it as a blocker. Do not adapt it silently (TKT-8). Report each choice where a reasonable alternative existed (TKT-14).

### <a id="k07"></a>K07: The run checkpoint store on GitHub

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K02](#k02) | [K09](#k09) |

**Files** (only this task may change them in its wave):

- `.github/scripts/run_checkpoint.py`

**Done when:** `uv run pytest tests/ci/run_checkpoint -n 2` passes, and `uv run ruff check .github/scripts/run_checkpoint.py` and `uv run ruff format --check .github/scripts/run_checkpoint.py` pass.

**Brief:**

Write `.github/scripts/run_checkpoint.py`, which saves, marks and loads the run checkpoint of the agent team. It keeps one comment per run on the ticket's issue, on GitHub and apart from every tracked file, and never in a commit. Specifications: [E-F25-23](docs/specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md) (fields, lifecycle), [UC-F25-37](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md) (main flow 1 and 2, error flow 4f, "No one edits a checkpoint by hand"), [BR-F25-30](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), [UC-F25-36](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md), [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md), [DevOps](docs/technical/operations/devops.md). TICKET.md: `docs/tickets/T1.15/TICKET.md`, criteria 6 to 8 and its assumption that the checkpoint is kept on GitHub. The tests of K02 in `tests/ci/run_checkpoint/` are the specification: make them pass without changing them. Report a wrong test as `blocked_by` (TKT-19).

The contract (the same as in K02):
- The fields `run`, `repository`, `issue`, `starting_commit`, `worker_branches[{role, branch, commits}]`, `integration_branch`, `candidate_commit`, `stage`, `verified_commit`, `draft_pull_request`, `stop_cause`, `metrics{elapsed_s, ai_cost_usd, repair_cycles, maintainer_interventions}`, `saved_at`, `state` and `owner`, with their enums and validations.
- The comment starts with `<!-- agent-run-checkpoint run=<run> -->`, then a sentence, then a &#96;&#96;&#96;json block (indent 2, sorted keys).
- The gh calls: `gh api "repos/<repo>/issues/<issue>/comments?per_page=100" --paginate --jq '.[] | {id, body}'`, `-X POST .../issues/<issue>/comments -f body=<text>` and `-X PATCH .../issues/comments/<id> -f body=<text>`.
- The subcommands `save --file`, `mark` (an empty value means not given) and `load --out`. `--out` must be outside `git rev-parse --show-toplevel`.
- Exit codes: 0, 1 refused with nothing written, 2 usage, 3 unreadable (with the reason; two comments for one run are unreadable), 4 none.
- The invariants checked against the stored checkpoint: the starting commit never changes; no worker branch or commit is lost; `draft_pull_request` is never replaced; metrics never decrease; a finished or abandoned checkpoint is never changed.
- `saved_at` is set at each save, in UTC.
- No git command that writes, and no file written in the checkout.

Rules:
- **Standard library only.** The workflow runs the script with the runner's `python3`.
- Follow the shape of `.github/scripts/close_done.py`: a module docstring, `USAGE`, one class with Google docstrings, `ClassVar` constants (the enums as `ClassVar` tuples), banners, sync before async, argparse.
- No `|` unions.
- British English, and the messages rules of AGENT.md.
- Format only your file.

Report each choice where a reasonable alternative existed (TKT-14).

### <a id="k08"></a>K08: The resume decision of an interrupted run

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K03](#k03) | [K09](#k09) |

**Files** (only this task may change them in its wave):

- `.github/scripts/resume_run.py`

**Done when:** `uv run pytest tests/ci/resume_run -n 2` passes, and `uv run ruff check .github/scripts/resume_run.py` and `uv run ruff format --check .github/scripts/resume_run.py` pass.

**Brief:**

Write `.github/scripts/resume_run.py`. It reads a run checkpoint, checks that every recorded commit is still on its branch, and prints the stage the rerun resumes at, or refuses and names each missing commit. Specifications: [UC-F25-37](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md) (main flow 4 to 6, error flows 4e and 4f), [BR-F25-30](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), [E-F25-23](docs/specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md), [E-F25-22](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md) (a PASS holds for one commit), [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md). TICKET.md: `docs/tickets/T1.15/TICKET.md`, criteria 7 to 9. The tests of K03 in `tests/ci/resume_run/` are the specification: make them pass without changing them. Report a wrong test as `blocked_by` (TKT-19).

The contract:
- Command line: `python3 .github/scripts/resume_run.py --checkpoint <file> [--remote origin]`, run in a checkout whose remote branches are fetched.
- On success, exit 0 and the stdout lines `resume_at=<workers|integration|verification|pull_request>`, `pull_request=<n or empty>` and `candidate_commit=<sha or empty>`.
- The stage map: started → workers; workers_done → integration; integrated → verification; verified → pull_request when `verified_commit` equals the head of `<remote>/<integration_branch>`, else verification; pull_request_open → pull_request.
- Exit 1, with the reasons on stderr, when a worker commit is not an ancestor of `<remote>/<branch>` or its branch is gone (each commit named in full, with its role and branch), when the candidate commit is missing from the integration branch, or when the state is finished, abandoned or queued.
- Exit 3 when the checkpoint file cannot be read or misses a field.
- Use only read-only git commands (`rev-parse --verify`, `merge-base --is-ancestor`), and leave the checkout unchanged.

Rules:
- **Standard library only.** It runs on the runner's `python3`.
- Follow the shape of `.github/scripts/close_done.py`: a module docstring, `USAGE`, one class with Google docstrings, `ClassVar` constants, banners, argparse.
- No `|` unions.
- British English, and the messages rules of AGENT.md.
- Format only your file.

Report each choice where a reasonable alternative existed (TKT-14).

### <a id="k10"></a>K10: automerge.yml skips draft pull requests

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K05](#k05) | [K11](#k11) |

**Files** (only this task may change them in its wave):

- `.github/workflows/automerge.yml`

**Done when:** `uv run pytest tests/ci/release -n 2` passes, and `uv run pytest tests/ci/workflows/test_workflow_security.py -n 2` fails only on the expected-workflow list, which K09 completes.

**Brief:**

Change `.github/workflows/automerge.yml` so that it never merges a draft pull request: a draft of the agent team is merged by a maintainer only. Specifications: [BR-F25-05](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), [BR-F25-29](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-29-a-draft-pull-request-carries-its-evidence-and-screenshots.md), [UC-F25-36](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md) (6e), [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md). TICKET.md: `docs/tickets/T1.15/TICKET.md`, criterion 5. The tests of K05 in `tests/ci/release/` are the specification. Report a wrong test as `blocked_by` (TKT-19).

In the `gh pr list` of the merge step:
- add `isDraft` to `--json`;
- add `and (.isDraft | not)` to the jq `select`, so that a pull request without the key, as in the older scenarios, still counts as not a draft;
- make the "No open pull request" message say that a draft is never merged.

Add one line to the header comment: BR-F25-05, a draft pull request (the agent team's) is never merged by this workflow, only by a maintainer. Change nothing else. Keep every rule of `tests/ci/workflows/test_workflow_security.py` (pins, read-only workflow permissions, no `${{ inputs.` in runs).

### <a id="k09"></a>K09: The reusable draft workflow and the checkpoint and resume actions

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K04](#k04), [K06](#k06), [K07](#k07), [K08](#k08) | [K11](#k11) |

**Files** (only this task may change them in its wave):

- `.github/workflows/agent-draft-pull-request.yml`
- `.github/actions/run-checkpoint/action.yml`
- `.github/actions/run-resume/action.yml`

**Done when:** `uv run pytest tests/ci/workflows -n 2` passes (the new tests and the security checks, with `agent-draft-pull-request.yml` in the expected list), and `uv run pytest tests/ci/draft_pull_request tests/ci/run_checkpoint tests/ci/resume_run tests/ci/release -n 2` still passes.

**Brief:**

Write three files that wire the scripts of K06, K07 and K08 into GitHub Actions: the reusable workflow `.github/workflows/agent-draft-pull-request.yml`, which opens or updates the draft pull request after a PASS and records it in the checkpoint; the composite action `.github/actions/run-checkpoint/action.yml`, the step each stage of the team's run calls to save its checkpoint; and the composite action `.github/actions/run-resume/action.yml`, the first step of a rerun, which says where it resumes. Specifications: [UC-F25-36](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md) (opened by a workflow step with the per-job App token), [UC-F25-37](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md), [BR-F25-29](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-29-a-draft-pull-request-carries-its-evidence-and-screenshots.md), [BR-F25-05](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), [BR-F25-30](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), [E-F25-23](docs/specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md), [D437](docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md), [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md). TICKET.md: `docs/tickets/T1.15/TICKET.md`, criteria 1 and 5 to 8. The tests of K04 in `tests/ci/workflows/agent_team/` and `tests/ci/workflows/test_workflow_security.py` are the specification. Report a wrong test as `blocked_by` (TKT-19).

The workflow:
- Its trigger is `workflow_call`, with inputs `issue` (number, required), `branch` (string, required), `base` (string, default develop), `run` (string, required), `frontend` (boolean, default false), `screenshots` (string, default '', one path per line), `artifact` (string, required: it holds `verification.json` and `summary.json`) and `runs-on` (string, required), and the required secret `agent-token`.
- Its workflow-level permissions are `contents: read`.
- It has one job `draft`, with `runs-on: ${{ inputs.runs-on }}`, `timeout-minutes: 10`, and permissions `contents: read`, `pull-requests: write`, `issues: write`.
- Its steps:
  1. `actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1`, with `fetch-depth: 0` and `persist-credentials: false`.
  2. `actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2`, to `${{ runner.temp }}/agent-run`.
  3. `python3 .github/scripts/run_checkpoint.py load ... --out "$RUNNER_TEMP/checkpoint.json"`.
  4. `python3 .github/scripts/draft_pull_request.py ... --checkpoint "$RUNNER_TEMP/checkpoint.json" --body-file "$RUNNER_TEMP/draft-pull-request-body.md"`, with `--frontend` and one `--screenshot` per line when asked. It writes `pull_request` to `$GITHUB_OUTPUT`.
  5. `python3 .github/scripts/run_checkpoint.py mark ... --stage pull_request_open --state finished --pull-request <n>`.
- `GH_TOKEN` comes from `secrets.agent-token`, and every input goes through `env`. No `${{ inputs.` inside a `run`.
- No `automerge`, `gh pr merge|ready|review`, `git commit` or `git push`.
- A header comment cites BR-F25-29, BR-F25-05 and BR-F25-30.

The two composite actions:
- `run-checkpoint` has the inputs `repo`, `issue`, `run`, `stage`, `state` (default active), `token`, and `verified-commit`, `candidate-commit`, `integration-branch`, `pull-request` and `stop-cause` (default ''). It runs `python3 "$GITHUB_ACTION_PATH/../../scripts/run_checkpoint.py" mark` with the inputs through `env`.
- `run-resume` has the inputs `repo`, `issue`, `run`, `token` and `remote` (default origin). It fetches the remote branches with a read-only `git fetch`, runs `run_checkpoint.py load --out "$RUNNER_TEMP/checkpoint.json"` and then `resume_run.py --checkpoint`, and copies their `key=value` lines to `$GITHUB_OUTPUT` as the outputs `resume-at`, `pull-request` and `candidate-commit`.

Rules: pin every action to its full sha with its `# vX` comment, and keep the rules of `test_workflow_security.py`. Report each choice where a reasonable alternative existed (TKT-14).

### <a id="k11"></a>K11: Docs: the draft workflow, the checkpoint actions and automerge in CI/CD and stages

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 4 | [K09](#k09), [K10](#k10) | none |

**Files** (only this task may change them in its wave):

- `docs/technical/delivery/ci-cd-and-stages.md`

**Done when:** `grep -n 'agent-draft-pull-request.yml' docs/technical/delivery/ci-cd-and-stages.md` and `grep -n 'run-checkpoint' docs/technical/delivery/ci-cd-and-stages.md` each find the new text, and every relative link added in the page resolves to an existing file.

**Brief:**

Update the design page `docs/technical/delivery/ci-cd-and-stages.md` with what T1.15 adds. Read the delivered files first: `.github/workflows/agent-draft-pull-request.yml`, `.github/actions/run-checkpoint/action.yml`, `.github/actions/run-resume/action.yml`, `.github/scripts/draft_pull_request.py`, `.github/scripts/run_checkpoint.py`, `.github/scripts/resume_run.py`, `.github/workflows/automerge.yml` and `.claude/skills/ticket/templates/DRAFT_PULL_REQUEST.md`. Specifications to cite by ID: [UC-F25-36](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md), [UC-F25-37](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md), [BR-F25-29](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-29-a-draft-pull-request-carries-its-evidence-and-screenshots.md), [BR-F25-05](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), [BR-F25-30](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), [E-F25-23](docs/specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md), [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md). TICKET.md: `docs/tickets/T1.15/TICKET.md`.

In the "Workflows" table:
- Add a row for `agent-draft-pull-request.yml`: called by the agent team's run after a PASS. It opens or updates the one draft pull request of the branch, whose head is the verified commit and whose body, rendered from the template, is kept outside every tracked file. It never labels it `automerge`, and records the pull request in the run checkpoint.
- Add to the `automerge.yml` row that a draft pull request is never merged, only by a maintainer.

Below the table, add a short paragraph on the run checkpoint: one comment per run on the ticket's issue, saved after each stage by the `run-checkpoint` action, and read at a rerun by the `run-resume` action, which resumes at the first unfinished stage or names a missing commit.

Write what the files do, nothing more (TKT-8), in plain British English with no em dash. Do not edit `docs/specs/` or `docs/technical/operations/devops.md`, whose "Today" section T1.36 writes.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests: the draft pull request step (open, update, body, screenshots, never merged)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/ci/draft_pull_request/helpers.py",
      "tests/ci/draft_pull_request/drafting.py",
      "tests/ci/draft_pull_request/test_draft_pull_request_open.py",
      "tests/ci/draft_pull_request/test_draft_pull_request_body.py",
      "tests/ci/draft_pull_request/test_draft_pull_request_never_merges.py"
    ],
    "brief": "Write the failing tests of `.github/scripts/draft_pull_request.py`. K06 writes that script, so do not create it. It is the workflow step that opens the DRAFT pull request after a PASS. Specifications: [UC-F25-36](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md), [BR-F25-29](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-29-a-draft-pull-request-carries-its-evidence-and-screenshots.md), [BR-F25-05](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), [E-F25-22](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md), [E-F25-23](docs/specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md), [UC-F25-37](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md) (criterion 2), [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md), [D437](docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md). TICKET.md: `docs/tickets/T1.15/TICKET.md`, acceptance criteria 1 to 5 and 8.\n\nThe contract to test (fixed, K06 implements it):\n`python3 .github/scripts/draft_pull_request.py --repo <owner/name> --branch <head> --base <base> --verification <file> --summary <file> --body-file <path> [--checkpoint <file>] [--frontend] [--screenshot <path> ...] [--template <file>]`, run with the cwd inside the checkout.\n- Exit codes: 0 means opened or updated, and the script prints `pull_request=<n>` on stdout. 1 means refused: the reasons go to stderr, and the script makes no `pr create` or `pr edit` call. 2 is a usage error.\n- The verification JSON (E-F25-22, snake_case) looks like this: `{\"ticket\": 314, \"candidate_commit\": \"<40 hex>\", \"cycle\": 0, \"state\": \"Passed\", \"verdict\": \"PASS\", \"checks\": [{\"name\": \"tests\", \"command\": \"uv run pytest tests -n 2\", \"exit_code\": 0, \"evidence\": \"reports/pytest.xml\"}]}`. Anything other than state Passed with verdict PASS is refused.\n- The summary JSON, written by the release engineer, looks like this: `{\"title\": \"...\", \"issue\": 314, \"problem\": \"...\", \"changes\": [\"...\"], \"acceptance\": [{\"criterion\": \"...\", \"result\": \"passed\"}], \"known_limits\": [\"...\"], \"review\": \"...\"}`. Every field is required and non-empty.\n- The checkpoint JSON, when given, may name `draft_pull_request` (an int or null).\n- gh calls (the stand-in must answer exactly these):\n  - `gh api repos/<repo>/git/ref/heads/<branch> --jq .object.sha` returns the remote head.\n  - `gh pr view <n> -R <repo> --json number,state,headRefName,isDraft,labels`\n  - `gh pr list -R <repo> --head <branch> --state open --json number,isDraft,labels`\n  - `gh pr create -R <repo> --draft --base <base> --head <branch> --title <title> --body-file <file>` prints `https://github.com/<repo>/pull/<n>`.\n  - `gh pr edit <n> -R <repo> --title <title> --body-file <file>`\n  - `gh pr edit <n> -R <repo> --remove-label automerge`\n\nBuild the stand-in the way `tests/ci/close_done/helpers.py` and `tests/ci/release/helpers.py` do. In `helpers.py`, write a FAKE_GH script that answers from a world.json, applies `--jq` with jq, logs every call, and copies the content of any `--body-file` into the log at call time. Also put there a `run_draft(tmp_path, world, *args)` function. Run it in a temporary git repository whose HEAD commit is the verified commit and holds a screenshot `docs/specs/02-functional/f99-x/images/s-f99-01.png`. Put the body file and the JSON inputs in a folder outside that repository. `drafting.py` holds the one result class, `Drafting` (the process result, the calls, the bodies), like `tests/ci/close_done/closing.py`.\n\nTests, one `Test<Subject>` class per file, named as sentences:\n- `test_draft_pull_request_open.py`:\n  - A Passed verification with a head equal to its commit and no open pull request: one `pr create` with `--draft` and `--head <branch>`, then `pull_request=<n>` is printed (criterion 1).\n  - A head that differs from the verified commit: exit 1, both commits named, no create or edit (criterion 2).\n  - An open pull request of the branch: `pr edit` of that number and no `pr create` (criterion 3).\n  - A checkpoint naming 57, open on the branch: 57 is edited and none is created (criterion 8).\n  - A checkpoint naming a pull request that is CLOSED or MERGED: exit 1, nothing created (UC-F25-37 6e).\n  - A verification that is not Passed or not PASS: refused.\n- `test_draft_pull_request_body.py`:\n  - The body holds the issue as `#314`, the problem, each change, each acceptance result, the full 40-character verified commit, each check's command, exit code and evidence copied verbatim, the known limits, the review instructions, and a GitHub CI section apart from the local checks (criterion 1).\n  - A summary missing a field, or a check without an integer `exit_code`: exit 1, the missing parts listed, no create (UC-F25-36 3e).\n  - `--frontend` without `--screenshot`: refused (criterion 4).\n  - `--frontend` with the screenshot: the body links it by its blob URL at the verified commit (`https://github.com/<repo>/blob/<sha>/<path>?raw=true`).\n  - A screenshot path that is missing at the verified commit, or outside `docs/specs/`: refused.\n  - A `--template` that lacks one of the placeholders `{{issue}} {{problem}} {{changes}} {{acceptance}} {{verified_commit}} {{commands}} {{known_limits}} {{review}} {{screenshots}} {{ci}}`: refused, naming it.\n  - A `--body-file` inside the checkout: refused, and nothing is written.\n  - After a success, `git status --porcelain` of the checkout is empty and its HEAD is unchanged: the body is kept outside every tracked file.\n- `test_draft_pull_request_never_merges.py`:\n  - No call is ever `pr merge`, `pr ready`, `pr review` or one that adds the label `automerge`, in every scenario (parametrize).\n  - An existing pull request labelled `automerge`: the label is removed with `--remove-label automerge`, and stderr reports it (criterion 5).\n\nRules: AGENT.md \"Tests\" and \"Typing\" (no `|` unions, `typing` generics, one class per file, at most five Python files per folder, no `__init__.py`). Format only your files with `uv run ruff format <files>`.",
    "done_when": "`uv run ruff check tests/ci/draft_pull_request` passes, and `uv run pytest tests/ci/draft_pull_request -n 2` collects every test and fails only because `.github/scripts/draft_pull_request.py` does not exist yet.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests: the run checkpoint saved on GitHub apart from the code",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/ci/run_checkpoint/helpers.py",
      "tests/ci/run_checkpoint/stored.py",
      "tests/ci/run_checkpoint/test_run_checkpoint_save.py",
      "tests/ci/run_checkpoint/test_run_checkpoint_load.py",
      "tests/ci/run_checkpoint/test_run_checkpoint_mark.py"
    ],
    "brief": "Write the failing tests of `.github/scripts/run_checkpoint.py`. K07 writes that script, so do not create it. It saves the run checkpoint after each stage, on GitHub and apart from every tracked file. Specifications: [E-F25-23](docs/specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md), [UC-F25-37](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md), [BR-F25-30](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), [UC-F25-36](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md) (the pull request recorded in the checkpoint), [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md), [DevOps](docs/technical/operations/devops.md) (\"checkpoints on GitHub so a rerun resumes\"). TICKET.md: `docs/tickets/T1.15/TICKET.md`, acceptance criteria 6, 7 and 8.\n\nThe contract to test (fixed, K07 implements it):\n- The checkpoint JSON has these fields:\n  - `run` (a string of digits, the Actions run id), `repository` (`owner/name`, which must equal `--repo`), `issue` (int), `starting_commit` (40 lowercase hex).\n  - `worker_branches`: a list of `{role, branch, commits: [40 hex, ...]}`.\n  - `integration_branch` (string or null), `candidate_commit` (40 hex or null).\n  - `stage`: one of `started`, `workers_done`, `integrated`, `verified`, `pull_request_open`.\n  - `verified_commit` (40 hex or null), `draft_pull_request` (int or null).\n  - `stop_cause`: one of `none`, `lost_runner`, `timeout`, `turn_limit`, `budget`.\n  - `metrics`: `{elapsed_s, ai_cost_usd, repair_cycles, maintainer_interventions}`, numbers of at least 0, with a bool refused.\n  - `saved_at`: set by the script, UTC `YYYY-MM-DDTHH:MM:SSZ`.\n  - `state`: one of `queued`, `active`, `interrupted`, `finished`, `abandoned`.\n  - `owner`: a non-empty GitHub login.\n- It is stored as ONE comment per run on the ticket's issue. The comment's first line is `<!-- agent-run-checkpoint run=<run> -->`, then a sentence, then a ```json block with the checkpoint.\n- gh calls (the stand-in must answer exactly these):\n  - `gh api \"repos/<repo>/issues/<issue>/comments?per_page=100\" --paginate --jq '.[] | {id, body}'` (one JSON object per line).\n  - `gh api -X POST repos/<repo>/issues/<issue>/comments -f body=<text>`\n  - `gh api -X PATCH repos/<repo>/issues/comments/<id> -f body=<text>`\n- The subcommands:\n  - `save --repo R --issue N --file <checkpoint.json>` validates the checkpoint, then creates the comment or edits the run's comment in place.\n  - `mark --repo R --issue N --run RUN --stage S [--state S] [--stop-cause C] [--verified-commit SHA] [--candidate-commit SHA] [--integration-branch B] [--pull-request N]` loads the stored checkpoint, applies the given values (an empty string means not given), then saves under the same rules.\n  - `load --repo R --issue N --run RUN --out <file>` writes the checkpoint to `--out`, which must be outside the checkout.\n- Exit codes: 0 done; 1 refused (nothing written); 2 usage; 3 unreadable checkpoint (a broken JSON, an invalid field, two comments for one run), with the reason on stderr; 4 no checkpoint for the run.\n- Save and mark refuse with exit 1 and write nothing when:\n  - the starting commit changes;\n  - a recorded worker branch or worker commit disappears (no commit lost);\n  - `draft_pull_request` changes once set (no second pull request);\n  - a metric decreases (metrics add up across resumes);\n  - the stored state is `finished` or `abandoned`.\n\nBuild a stand-in gh like `tests/ci/close_done/helpers.py`: it keeps the comments in a world.json, applies `--jq` with jq, and logs the calls. `helpers.py` also holds `a_checkpoint(**changes)` and `run_checkpoint(tmp_path, world, *args)`, which runs the script with the cwd in a temporary git repository with one commit. `stored.py` holds the one result class, `Stored`.\n\nTests, one class per file, named as sentences:\n- `test_run_checkpoint_save.py`:\n  - A first save posts one comment with the marker and the JSON (criterion 6).\n  - A second save of the same run edits that comment, and no second comment exists.\n  - Another run gets its own comment.\n  - `saved_at` is set.\n  - Invalid values are refused, with exit 1 and no call (parametrize): a short commit, an unknown stage, state or stop cause, a negative metric, a bool metric, an empty owner, a repository other than `--repo`.\n  - The five refusals listed above.\n  - After any save, `git status --porcelain` is empty, HEAD is unchanged and no git write happened: never in a commit of the branch it describes (criterion 6).\n- `test_run_checkpoint_load.py`:\n  - A stored checkpoint is written to `--out` as saved.\n  - No comment for the run gives exit 4.\n  - A broken JSON block, an invalid field or two comments for one run give exit 3 with the reason (UC-F25-37 4f).\n  - An `--out` inside the checkout is refused.\n- `test_run_checkpoint_mark.py`:\n  - Marking `integrated` with a candidate commit and integration branch keeps every worker commit (criterion 7).\n  - Marking `pull_request_open` with `--pull-request 57 --state finished` records 57, and a later mark with `--pull-request 58` is refused (criterion 8).\n  - Empty-string options change nothing.\n  - A mark without a stored checkpoint gives exit 4.\n\nRules: AGENT.md \"Tests\" and \"Typing\" (no `|` unions, one class per file, at most five Python files per folder). Format only your files.",
    "done_when": "`uv run ruff check tests/ci/run_checkpoint` passes, and `uv run pytest tests/ci/run_checkpoint -n 2` collects every test and fails only because `.github/scripts/run_checkpoint.py` does not exist yet.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests: resuming an interrupted run from its checkpoint",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/ci/resume_run/helpers.py",
      "tests/ci/resume_run/test_resume_run.py",
      "tests/ci/resume_run/test_resume_run_refusals.py"
    ],
    "brief": "Write the failing tests of `.github/scripts/resume_run.py`. K08 writes that script, so do not create it. It decides, from a run checkpoint and the branches of the checkout, where a rerun resumes. Specifications: [UC-F25-37](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md) (main flow 4 to 6, error flows 4e and 4f), [BR-F25-30](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), [E-F25-23](docs/specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md), [E-F25-22](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md) (a verification belongs to one commit), [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md). TICKET.md: `docs/tickets/T1.15/TICKET.md`, acceptance criteria 7, 8 and 9.\n\nThe contract to test (fixed, K08 implements it):\n`python3 .github/scripts/resume_run.py --checkpoint <file> [--remote origin]`, run with the cwd in a checkout whose remote branches were fetched (`refs/remotes/<remote>/<branch>`). The checkpoint JSON is the one K02 and K07 define:\n- `run`, `repository`, `issue`, `starting_commit`, `worker_branches` (a list of `{role, branch, commits}`), `integration_branch`, `candidate_commit`, `stage`, `verified_commit`, `draft_pull_request`, `stop_cause`, `metrics`, `saved_at`, `state`, `owner`.\n- `stage` is one of `started`, `workers_done`, `integrated`, `verified`, `pull_request_open`.\n- `state` is one of `queued`, `active`, `interrupted`, `finished`, `abandoned`.\n\nOn success, exit 0 and these lines on stdout: `resume_at=<workers|integration|verification|pull_request>`, `pull_request=<n or empty>`, `candidate_commit=<sha or empty>`. The stage maps as follows:\n- started → workers;\n- workers_done → integration;\n- integrated → verification;\n- verified → pull_request when `verified_commit` is the head of `<remote>/<integration_branch>`, else verification (BR-F25-27);\n- pull_request_open → pull_request.\n\nThe script refuses with exit 1 and the reasons on stderr when:\n- a recorded worker commit is not an ancestor of the head of `<remote>/<branch>`, or the branch is gone. Each missing commit is named with its role and branch;\n- the candidate commit is missing from the integration branch;\n- the state is `finished`, `abandoned` or `queued`.\n\nAn unreadable checkpoint file (broken JSON, a missing field) gives exit 3 with the reason: the script does not guess.\n\nIn `helpers.py`, build real git repositories (no mocks), like `tests/harness/publish/test_publish.py` does: a bare remote and a clone, a starting commit, two worker branches with commits, an integration branch whose head is the candidate. Also put there `a_checkpoint(...)` and `run_resume(tmp_path, checkout, checkpoint)`.\n\nTests, one class per file, named as sentences:\n- `test_resume_run.py`:\n  - A run interrupted after the integration resumes at the verification, and every recorded commit is still on its branch (criterion 7).\n  - A checkpoint naming draft pull request 57 prints `pull_request=57` (criterion 8).\n  - Each stage resumes at the next one (parametrize).\n  - A verified commit that is no longer the integration head resumes at the verification.\n  - An `active` checkpoint, left by a lost runner, resumes.\n- `test_resume_run_refusals.py`:\n  - A worker branch force-pushed without a recorded commit: exit 1 and that commit's full sha named (criterion 9).\n  - A deleted worker branch: its commits are named.\n  - A finished or abandoned run is not resumed.\n  - A broken checkpoint file gives exit 3.\n  - The checkout is left unchanged (`git status --porcelain` empty, HEAD the same).\n\nRules: AGENT.md \"Tests\" and \"Typing\" (no `|` unions, one class per file). Format only your files.",
    "done_when": "`uv run ruff check tests/ci/resume_run` passes, and `uv run pytest tests/ci/resume_run -n 2` collects every test and fails only because `.github/scripts/resume_run.py` does not exist yet.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Tests: the reusable draft workflow and the checkpoint actions",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/ci/workflows/agent_team/test_agent_draft_pull_request_workflow.py",
      "tests/ci/workflows/agent_team/test_run_checkpoint_actions.py",
      "tests/ci/workflows/test_workflow_security.py"
    ],
    "brief": "Write the failing static tests of the reusable workflow `.github/workflows/agent-draft-pull-request.yml` and of the composite actions `.github/actions/run-checkpoint/action.yml` and `.github/actions/run-resume/action.yml`. K09 writes all three, so do not create them. Specifications: [UC-F25-36](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md) (\"opened by a workflow step with the per-job App token\"), [BR-F25-29](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-29-a-draft-pull-request-carries-its-evidence-and-screenshots.md), [BR-F25-05](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), [BR-F25-30](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), [UC-F25-37](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md), [E-F25-23](docs/specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md), [D437](docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md), [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md). TICKET.md: `docs/tickets/T1.15/TICKET.md`, acceptance criteria 1, 5, 6 and 7.\n\nUse `tests/ci/workflows/helpers.py` (`workflow`, `triggers`, `jobs`, `steps`, `runs`) and `yaml.safe_load` for the actions. Put the new tests in the subfolder `tests/ci/workflows/agent_team/`, because `tests/ci/workflows/` already holds five Python files.\n\nThe contract to test (fixed, K09 implements it):\n- The workflow:\n  - Its only trigger is `workflow_call`, with inputs `issue` (number, required), `branch` (string, required), `base` (string, default `develop`), `run` (string, required), `frontend` (boolean, default false), `screenshots` (string, default empty, one path per line), `artifact` (string, required) and `runs-on` (string, required), and the required secret `agent-token`.\n  - Its workflow-level permissions are `contents: read`.\n  - It has one job `draft` with `timeout-minutes: 10` and permissions exactly `{contents: read, pull-requests: write, issues: write}`.\n  - Its steps run in this order: the pinned `actions/checkout` with `fetch-depth: 0` and `persist-credentials: false`; the pinned `actions/download-artifact`; a run of `.github/scripts/run_checkpoint.py load` with `--out \"$RUNNER_TEMP/`; a run of `.github/scripts/draft_pull_request.py` with `--body-file \"$RUNNER_TEMP/` and `--checkpoint`; then a run of `.github/scripts/run_checkpoint.py mark` with `--stage pull_request_open` and `--state finished`.\n  - `GH_TOKEN` comes from `secrets.agent-token`.\n  - No run interpolates `${{ inputs.`: the values go through `env`.\n  - Its text never holds `automerge`, `gh pr merge`, `gh pr ready`, `gh pr review`, `git commit` or `git push` (criterion 5, and the body is kept outside tracked files).\n- `run-checkpoint/action.yml`:\n  - A composite action whose inputs include `repo`, `issue`, `run`, `stage`, `state`, `token`, `verified-commit`, `candidate-commit`, `integration-branch`, `pull-request` and `stop-cause`.\n  - Its step runs `run_checkpoint.py mark` through `$GITHUB_ACTION_PATH`, with every input passed through `env` and never `${{ inputs.` inside `run`.\n  - It never runs `git commit` or `git push`.\n- `run-resume/action.yml`:\n  - A composite action that runs `run_checkpoint.py load` then `resume_run.py --checkpoint`, both through `$GITHUB_ACTION_PATH`.\n  - It writes the outputs `resume-at`, `pull-request` and `candidate-commit` from `$GITHUB_OUTPUT`.\n  - It takes its inputs through `env`.\n\nIn `tests/ci/workflows/test_workflow_security.py`, add `\"agent-draft-pull-request.yml\"` to `EXPECTED`, in sorted order (first), so that every security check covers the new workflow. Change nothing else in that file.\n\nRules: AGENT.md \"Tests\" and \"Typing\" (no `|` unions, one class per file). Format only your files.",
    "done_when": "`uv run ruff check tests/ci/workflows` passes, and `uv run pytest tests/ci/workflows -n 2` fails only on the new tests and on the expected-workflow list, because the workflow and the actions do not exist yet.",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Tests: automerge never merges a draft pull request",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/ci/release/test_automerge.py",
      "tests/ci/release/helpers.py"
    ],
    "brief": "Add the failing test showing that `.github/workflows/automerge.yml` never merges a draft pull request, even one labelled `automerge` whose checks all passed. K10 changes the workflow, so do not touch it. Specifications: [BR-F25-05](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md) (merging stays with maintainers), [BR-F25-29](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-29-a-draft-pull-request-carries-its-evidence-and-screenshots.md) (no agent merges it), [UC-F25-36](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md) (error flow 6e), [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md). TICKET.md: `docs/tickets/T1.15/TICKET.md`, acceptance criterion 5.\n\nIn `tests/ci/release/helpers.py`, give `scenario(...)` an optional `is_draft: bool = False` that sets `\"isDraft\"` on the pull request. Leave the key out when it is False, so that the existing scenarios stay as they are. The stand-in gh already applies `--jq` with jq to `scenario[\"prs\"]`. In `tests/ci/release/test_automerge.py`, add to `TestAutomerge`:\n- `test_a_draft_pull_request_is_never_merged`: a `feature/...` head to `develop`, labelled `automerge`, checks green, `is_draft=True`. Expect no `pr merge` call, no label call and no DELETE, and the run exits 0.\n- `test_the_pull_request_list_asks_whether_it_is_a_draft`: the `pr list` call's `--json` fields include `isDraft`.\n\nEvery existing test must still pass. Rules: AGENT.md \"Tests\" and \"Typing\" (no `|` unions). Format only the files you edited.",
    "done_when": "`uv run pytest tests/ci/release -n 2` fails only on the two new tests, and `uv run ruff check tests/ci/release` passes.",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "The draft pull request step and its body template",
    "agent": "implementer",
    "depends_on": [
      "K01"
    ],
    "files": [
      ".github/scripts/draft_pull_request.py",
      ".claude/skills/ticket/templates/DRAFT_PULL_REQUEST.md"
    ],
    "brief": "Write `.github/scripts/draft_pull_request.py`, the workflow step that opens or updates the agent team's DRAFT pull request after a PASS, and its body template `.claude/skills/ticket/templates/DRAFT_PULL_REQUEST.md`. Specifications: [UC-F25-36](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md), [BR-F25-29](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-29-a-draft-pull-request-carries-its-evidence-and-screenshots.md) (the sections, their order and wording configurable by maintainers, none removable), [BR-F25-05](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), [E-F25-22](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md), [E-F25-23](docs/specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md), [UC-F25-37](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md) (6e), [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md), [D437](docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md). TICKET.md: `docs/tickets/T1.15/TICKET.md`, criteria 1 to 5 and 8. The tests of K01 in `tests/ci/draft_pull_request/` are the specification of the behaviour: make them pass without changing them. A wrong test is reported as `blocked_by` (TKT-19).\n\nThe contract:\n- Command line: `--repo --branch --base --verification --summary --body-file [--checkpoint] [--frontend] [--screenshot ...] [--template]`. `--template` defaults to `.claude/skills/ticket/templates/DRAFT_PULL_REQUEST.md` at the repository root of the cwd.\n- Exit codes: 0, printing `pull_request=<n>`; 1 refused, with the reasons on stderr; 2 usage.\n- The gh calls are exactly the ones listed in K01: the remote head through `git/ref/heads`, then `pr view` of the checkpoint's pull request, `pr list`, `pr create --draft ... --body-file` or `pr edit ... --body-file`, and `pr edit --remove-label automerge` when the label is found, reported on stderr.\n\nThe order of the work:\n1. Validate the inputs and the template. Every placeholder is required: `{{issue}} {{problem}} {{changes}} {{acceptance}} {{verified_commit}} {{commands}} {{known_limits}} {{review}} {{screenshots}} {{ci}}`.\n2. Refuse when the verification is not state Passed with verdict PASS, when the remote head differs from `candidate_commit` (name both), when the summary misses a part, when a check has no integer exit code, when `--frontend` comes without a screenshot, or when a screenshot is outside `docs/specs/` or missing at the verified commit (`git cat-file -e <sha>:<path>`).\n3. Refuse a `--body-file` inside `git rev-parse --show-toplevel`.\n4. Render the body: the issue as `#<n>` without a closing keyword; the commands, exit codes and evidence copied verbatim in a table or code; the full 40-character commit; each screenshot as `![<path>](https://github.com/<repo>/blob/<sha>/<path>?raw=true)`, or a line saying the ticket is not FRONTEND; and the GitHub CI section, apart from the local checks, saying the CI results are not reported yet.\n5. Write the body only to `--body-file`.\n6. When the checkpoint names a pull request: update it if it is OPEN on the branch, and refuse if it is CLOSED or MERGED (no new one). Else update the open pull request of the branch, else create a draft.\n7. Never call `pr merge`, `pr ready` or `pr review`, and never add a label.\n\nThe template: a Markdown body with one heading per section, in the order of BR-F25-29 (issue and problem, changes, acceptance results, verified commit, commands with exit codes and evidence, known limits, how to review, screenshots, GitHub CI), each with its placeholder, and a comment saying maintainers may reorder or reword the sections but not remove a placeholder.\n\nRules:\n- **Standard library only:** the workflow runs the script with the runner's `python3`, as `automerge.yml` runs `.github/scripts/close_done.py`.\n- Follow the shape of `close_done.py`: a module docstring, `USAGE`, one class with Google docstrings, `ClassVar` constants, banners, sync methods before async ones, and an argparse entry point (allowed in `.github/scripts`).\n- No `|` unions: use `Optional`, `List`, `Dict`, `Union`.\n- British English and the messages rules of AGENT.md.\n- `uv run ruff format` only your file.\n\nIf T1.14 has merged a verification record whose format differs from this JSON, report it as a blocker. Do not adapt it silently (TKT-8). Report each choice where a reasonable alternative existed (TKT-14).",
    "done_when": "`uv run pytest tests/ci/draft_pull_request -n 2` passes, and `uv run ruff check .github/scripts/draft_pull_request.py` and `uv run ruff format --check .github/scripts/draft_pull_request.py` pass.",
    "wave": 2
  },
  {
    "id": "K07",
    "title": "The run checkpoint store on GitHub",
    "agent": "implementer",
    "depends_on": [
      "K02"
    ],
    "files": [
      ".github/scripts/run_checkpoint.py"
    ],
    "brief": "Write `.github/scripts/run_checkpoint.py`, which saves, marks and loads the run checkpoint of the agent team. It keeps one comment per run on the ticket's issue, on GitHub and apart from every tracked file, and never in a commit. Specifications: [E-F25-23](docs/specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md) (fields, lifecycle), [UC-F25-37](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md) (main flow 1 and 2, error flow 4f, \"No one edits a checkpoint by hand\"), [BR-F25-30](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), [UC-F25-36](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md), [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md), [DevOps](docs/technical/operations/devops.md). TICKET.md: `docs/tickets/T1.15/TICKET.md`, criteria 6 to 8 and its assumption that the checkpoint is kept on GitHub. The tests of K02 in `tests/ci/run_checkpoint/` are the specification: make them pass without changing them. Report a wrong test as `blocked_by` (TKT-19).\n\nThe contract (the same as in K02):\n- The fields `run`, `repository`, `issue`, `starting_commit`, `worker_branches[{role, branch, commits}]`, `integration_branch`, `candidate_commit`, `stage`, `verified_commit`, `draft_pull_request`, `stop_cause`, `metrics{elapsed_s, ai_cost_usd, repair_cycles, maintainer_interventions}`, `saved_at`, `state` and `owner`, with their enums and validations.\n- The comment starts with `<!-- agent-run-checkpoint run=<run> -->`, then a sentence, then a ```json block (indent 2, sorted keys).\n- The gh calls: `gh api \"repos/<repo>/issues/<issue>/comments?per_page=100\" --paginate --jq '.[] | {id, body}'`, `-X POST .../issues/<issue>/comments -f body=<text>` and `-X PATCH .../issues/comments/<id> -f body=<text>`.\n- The subcommands `save --file`, `mark` (an empty value means not given) and `load --out`. `--out` must be outside `git rev-parse --show-toplevel`.\n- Exit codes: 0, 1 refused with nothing written, 2 usage, 3 unreadable (with the reason; two comments for one run are unreadable), 4 none.\n- The invariants checked against the stored checkpoint: the starting commit never changes; no worker branch or commit is lost; `draft_pull_request` is never replaced; metrics never decrease; a finished or abandoned checkpoint is never changed.\n- `saved_at` is set at each save, in UTC.\n- No git command that writes, and no file written in the checkout.\n\nRules:\n- **Standard library only.** The workflow runs the script with the runner's `python3`.\n- Follow the shape of `.github/scripts/close_done.py`: a module docstring, `USAGE`, one class with Google docstrings, `ClassVar` constants (the enums as `ClassVar` tuples), banners, sync before async, argparse.\n- No `|` unions.\n- British English, and the messages rules of AGENT.md.\n- Format only your file.\n\nReport each choice where a reasonable alternative existed (TKT-14).",
    "done_when": "`uv run pytest tests/ci/run_checkpoint -n 2` passes, and `uv run ruff check .github/scripts/run_checkpoint.py` and `uv run ruff format --check .github/scripts/run_checkpoint.py` pass.",
    "wave": 2
  },
  {
    "id": "K08",
    "title": "The resume decision of an interrupted run",
    "agent": "implementer",
    "depends_on": [
      "K03"
    ],
    "files": [
      ".github/scripts/resume_run.py"
    ],
    "brief": "Write `.github/scripts/resume_run.py`. It reads a run checkpoint, checks that every recorded commit is still on its branch, and prints the stage the rerun resumes at, or refuses and names each missing commit. Specifications: [UC-F25-37](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md) (main flow 4 to 6, error flows 4e and 4f), [BR-F25-30](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), [E-F25-23](docs/specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md), [E-F25-22](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md) (a PASS holds for one commit), [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md). TICKET.md: `docs/tickets/T1.15/TICKET.md`, criteria 7 to 9. The tests of K03 in `tests/ci/resume_run/` are the specification: make them pass without changing them. Report a wrong test as `blocked_by` (TKT-19).\n\nThe contract:\n- Command line: `python3 .github/scripts/resume_run.py --checkpoint <file> [--remote origin]`, run in a checkout whose remote branches are fetched.\n- On success, exit 0 and the stdout lines `resume_at=<workers|integration|verification|pull_request>`, `pull_request=<n or empty>` and `candidate_commit=<sha or empty>`.\n- The stage map: started → workers; workers_done → integration; integrated → verification; verified → pull_request when `verified_commit` equals the head of `<remote>/<integration_branch>`, else verification; pull_request_open → pull_request.\n- Exit 1, with the reasons on stderr, when a worker commit is not an ancestor of `<remote>/<branch>` or its branch is gone (each commit named in full, with its role and branch), when the candidate commit is missing from the integration branch, or when the state is finished, abandoned or queued.\n- Exit 3 when the checkpoint file cannot be read or misses a field.\n- Use only read-only git commands (`rev-parse --verify`, `merge-base --is-ancestor`), and leave the checkout unchanged.\n\nRules:\n- **Standard library only.** It runs on the runner's `python3`.\n- Follow the shape of `.github/scripts/close_done.py`: a module docstring, `USAGE`, one class with Google docstrings, `ClassVar` constants, banners, argparse.\n- No `|` unions.\n- British English, and the messages rules of AGENT.md.\n- Format only your file.\n\nReport each choice where a reasonable alternative existed (TKT-14).",
    "done_when": "`uv run pytest tests/ci/resume_run -n 2` passes, and `uv run ruff check .github/scripts/resume_run.py` and `uv run ruff format --check .github/scripts/resume_run.py` pass.",
    "wave": 2
  },
  {
    "id": "K10",
    "title": "automerge.yml skips draft pull requests",
    "agent": "implementer",
    "depends_on": [
      "K05"
    ],
    "files": [
      ".github/workflows/automerge.yml"
    ],
    "brief": "Change `.github/workflows/automerge.yml` so that it never merges a draft pull request: a draft of the agent team is merged by a maintainer only. Specifications: [BR-F25-05](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), [BR-F25-29](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-29-a-draft-pull-request-carries-its-evidence-and-screenshots.md), [UC-F25-36](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md) (6e), [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md). TICKET.md: `docs/tickets/T1.15/TICKET.md`, criterion 5. The tests of K05 in `tests/ci/release/` are the specification. Report a wrong test as `blocked_by` (TKT-19).\n\nIn the `gh pr list` of the merge step:\n- add `isDraft` to `--json`;\n- add `and (.isDraft | not)` to the jq `select`, so that a pull request without the key, as in the older scenarios, still counts as not a draft;\n- make the \"No open pull request\" message say that a draft is never merged.\n\nAdd one line to the header comment: BR-F25-05, a draft pull request (the agent team's) is never merged by this workflow, only by a maintainer. Change nothing else. Keep every rule of `tests/ci/workflows/test_workflow_security.py` (pins, read-only workflow permissions, no `${{ inputs.` in runs).",
    "done_when": "`uv run pytest tests/ci/release -n 2` passes, and `uv run pytest tests/ci/workflows/test_workflow_security.py -n 2` fails only on the expected-workflow list, which K09 completes.",
    "wave": 2
  },
  {
    "id": "K09",
    "title": "The reusable draft workflow and the checkpoint and resume actions",
    "agent": "implementer",
    "depends_on": [
      "K04",
      "K06",
      "K07",
      "K08"
    ],
    "files": [
      ".github/workflows/agent-draft-pull-request.yml",
      ".github/actions/run-checkpoint/action.yml",
      ".github/actions/run-resume/action.yml"
    ],
    "brief": "Write three files that wire the scripts of K06, K07 and K08 into GitHub Actions: the reusable workflow `.github/workflows/agent-draft-pull-request.yml`, which opens or updates the draft pull request after a PASS and records it in the checkpoint; the composite action `.github/actions/run-checkpoint/action.yml`, the step each stage of the team's run calls to save its checkpoint; and the composite action `.github/actions/run-resume/action.yml`, the first step of a rerun, which says where it resumes. Specifications: [UC-F25-36](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md) (opened by a workflow step with the per-job App token), [UC-F25-37](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md), [BR-F25-29](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-29-a-draft-pull-request-carries-its-evidence-and-screenshots.md), [BR-F25-05](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), [BR-F25-30](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), [E-F25-23](docs/specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md), [D437](docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md), [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md). TICKET.md: `docs/tickets/T1.15/TICKET.md`, criteria 1 and 5 to 8. The tests of K04 in `tests/ci/workflows/agent_team/` and `tests/ci/workflows/test_workflow_security.py` are the specification. Report a wrong test as `blocked_by` (TKT-19).\n\nThe workflow:\n- Its trigger is `workflow_call`, with inputs `issue` (number, required), `branch` (string, required), `base` (string, default develop), `run` (string, required), `frontend` (boolean, default false), `screenshots` (string, default '', one path per line), `artifact` (string, required: it holds `verification.json` and `summary.json`) and `runs-on` (string, required), and the required secret `agent-token`.\n- Its workflow-level permissions are `contents: read`.\n- It has one job `draft`, with `runs-on: ${{ inputs.runs-on }}`, `timeout-minutes: 10`, and permissions `contents: read`, `pull-requests: write`, `issues: write`.\n- Its steps:\n  1. `actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1`, with `fetch-depth: 0` and `persist-credentials: false`.\n  2. `actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2`, to `${{ runner.temp }}/agent-run`.\n  3. `python3 .github/scripts/run_checkpoint.py load ... --out \"$RUNNER_TEMP/checkpoint.json\"`.\n  4. `python3 .github/scripts/draft_pull_request.py ... --checkpoint \"$RUNNER_TEMP/checkpoint.json\" --body-file \"$RUNNER_TEMP/draft-pull-request-body.md\"`, with `--frontend` and one `--screenshot` per line when asked. It writes `pull_request` to `$GITHUB_OUTPUT`.\n  5. `python3 .github/scripts/run_checkpoint.py mark ... --stage pull_request_open --state finished --pull-request <n>`.\n- `GH_TOKEN` comes from `secrets.agent-token`, and every input goes through `env`. No `${{ inputs.` inside a `run`.\n- No `automerge`, `gh pr merge|ready|review`, `git commit` or `git push`.\n- A header comment cites BR-F25-29, BR-F25-05 and BR-F25-30.\n\nThe two composite actions:\n- `run-checkpoint` has the inputs `repo`, `issue`, `run`, `stage`, `state` (default active), `token`, and `verified-commit`, `candidate-commit`, `integration-branch`, `pull-request` and `stop-cause` (default ''). It runs `python3 \"$GITHUB_ACTION_PATH/../../scripts/run_checkpoint.py\" mark` with the inputs through `env`.\n- `run-resume` has the inputs `repo`, `issue`, `run`, `token` and `remote` (default origin). It fetches the remote branches with a read-only `git fetch`, runs `run_checkpoint.py load --out \"$RUNNER_TEMP/checkpoint.json\"` and then `resume_run.py --checkpoint`, and copies their `key=value` lines to `$GITHUB_OUTPUT` as the outputs `resume-at`, `pull-request` and `candidate-commit`.\n\nRules: pin every action to its full sha with its `# vX` comment, and keep the rules of `test_workflow_security.py`. Report each choice where a reasonable alternative existed (TKT-14).",
    "done_when": "`uv run pytest tests/ci/workflows -n 2` passes (the new tests and the security checks, with `agent-draft-pull-request.yml` in the expected list), and `uv run pytest tests/ci/draft_pull_request tests/ci/run_checkpoint tests/ci/resume_run tests/ci/release -n 2` still passes.",
    "wave": 3
  },
  {
    "id": "K11",
    "title": "Docs: the draft workflow, the checkpoint actions and automerge in CI/CD and stages",
    "agent": "doc-writer",
    "depends_on": [
      "K09",
      "K10"
    ],
    "files": [
      "docs/technical/delivery/ci-cd-and-stages.md"
    ],
    "brief": "Update the design page `docs/technical/delivery/ci-cd-and-stages.md` with what T1.15 adds. Read the delivered files first: `.github/workflows/agent-draft-pull-request.yml`, `.github/actions/run-checkpoint/action.yml`, `.github/actions/run-resume/action.yml`, `.github/scripts/draft_pull_request.py`, `.github/scripts/run_checkpoint.py`, `.github/scripts/resume_run.py`, `.github/workflows/automerge.yml` and `.claude/skills/ticket/templates/DRAFT_PULL_REQUEST.md`. Specifications to cite by ID: [UC-F25-36](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md), [UC-F25-37](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md), [BR-F25-29](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-29-a-draft-pull-request-carries-its-evidence-and-screenshots.md), [BR-F25-05](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), [BR-F25-30](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), [E-F25-23](docs/specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md), [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md). TICKET.md: `docs/tickets/T1.15/TICKET.md`.\n\nIn the \"Workflows\" table:\n- Add a row for `agent-draft-pull-request.yml`: called by the agent team's run after a PASS. It opens or updates the one draft pull request of the branch, whose head is the verified commit and whose body, rendered from the template, is kept outside every tracked file. It never labels it `automerge`, and records the pull request in the run checkpoint.\n- Add to the `automerge.yml` row that a draft pull request is never merged, only by a maintainer.\n\nBelow the table, add a short paragraph on the run checkpoint: one comment per run on the ticket's issue, saved after each stage by the `run-checkpoint` action, and read at a rerun by the `run-resume` action, which resumes at the first unfinished stage or names a missing commit.\n\nWrite what the files do, nothing more (TKT-8), in plain British English with no em dash. Do not edit `docs/specs/` or `docs/technical/operations/devops.md`, whose \"Today\" section T1.36 writes.",
    "done_when": "`grep -n 'agent-draft-pull-request.yml' docs/technical/delivery/ci-cd-and-stages.md` and `grep -n 'run-checkpoint' docs/technical/delivery/ci-cd-and-stages.md` each find the new text, and every relative link added in the page resolves to an existing file.",
    "wave": 4
  }
]
```

</details>
