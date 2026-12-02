# CI/CD and stages

SimpleERP is built, tested and released by GitHub Actions. Branches follow GitFlow, every pull request is merged by
the `automerge` workflow once its checks pass, and every commit can be tried on two ephemeral stages, dev and QA,
before it is released.

## Branches (GitFlow, rule TKT-15)

```mermaid
gitGraph
    commit id: "v0.1.0" tag: "v0.1.0"
    branch develop
    checkout develop
    branch feature/tickets
    commit id: "T2.04"
    commit id: "T2.05"
    checkout develop
    merge feature/tickets
    branch release/0.2.0
    commit id: "changelog, notes, reports"
    checkout master
    merge release/0.2.0 tag: "v0.2.0"
    checkout develop
    merge release/0.2.0
```

| Branch | From | Into | Name |
|---|---|---|---|
| tickets | `develop` | `develop`, one pull request per ticket | `feature/tickets`, shared by every running roadmap ticket (TKT-16) |
| feature, bugfix | `develop` | `develop` | `feature/<name>` (`feature/harness-<name>` for the harness), `bugfix/<name>` |
| release | `develop` | `master`, then back into `develop` | `release/<version>`, written by `release.yml` (TKT-26) |
| hotfix | `master` | `master`, then back into `develop` | `hotfix/<name>` |

- `develop` is the default branch, so `Closes #<n>` in a pull request closes its issue when it merges. Each finished
  ticket is one commit with its own `Closes #<issue>`, titled with its ID (`T2.04: <title>`).
- `develop` and `master` change only through pull requests, merged with a merge commit. The git hooks of `.githooks/`
  (`python3 .claude/scripts/tickets/tickets.py setup`) refuse a commit or a push on them, a branch outside GitFlow and a
  ticket commit without its ID.
- A branch lives as long as its work: `tickets.py branches` gives each branch its verdict, only a live branch is
  rebased onto `develop`, and `tickets.py prune` deletes the merged ones after a backup bundle (TKT-25).

## GitHub Apps and branch protection

The DevOps agents act on the repository through a GitHub App of their own, and the intake of customer issues through a
second one. Their rules are [D433](../../specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md),
[D434](../../specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md),
[D435](../../specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md) and
[D441](../../specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md), the business rules
[BR-F25-05](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md) and
[BR-F25-07](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md), and the
requirement [REQ-T06-07](../../specs/03-technical/t06-mcp-and-a2a-gateway/requirements/req-t06-07-github-tools.md). The
build study is in [build-study](../../specs/02-functional/f25-devops-agents/build-study.md).

| App | Manifest | Permissions | Used for |
|---|---|---|---|
| SimpleERP DevOps agents | [`agents.json`](../../../.github/apps/agents.json) | Contents, Issues and Pull requests in write | The agents' token, minted per job by the composite action below |
| SimpleERP intake | [`intake.json`](../../../.github/apps/intake.json) | Issues in write | Opening the issues of customers |

- [`allowed-bots.json`](../../../.github/apps/allowed-bots.json) lists only the intake App (`simpleerp-intake[bot]`) as a
  bot allowed to open issues. The agents' App is not on it.
- The composite action [`.github/actions/agents-token/`](../../../.github/actions/agents-token/action.yml) mints an
  installation token for the agents' App inside a job, with the three permissions of the table and nothing else. The
  token is revoked when the job ends, so it never outlives the job.
- The ruleset [`protected-branches.json`](../../../.github/rulesets/protected-branches.json) protects `develop` and
  `master`: one approving review from a maintainer before any merge, no bypass actor, no deletion and no force push.
  Once it is applied, every pull request, including those that `automerge.yml` merges, waits for a maintainer's
  approving review. The agents' token can write a branch, an issue and a pull request, but it cannot approve, merge or
  push to these branches.

```mermaid
sequenceDiagram
    autonumber
    participant Job as Agent job
    participant Action as agents-token action
    participant GH as GitHub
    participant Maint as Maintainer
    Job->>Action: Mint a token from AGENTS_APP_ID and the agents' key
    Action-->>Job: Installation token, valid for this job only
    Job->>GH: Write a branch, an issue and a pull request
    GH-->>Job: Created
    Job->>GH: Approve the pull request
    GH-->>Job: Refused, an approval from a maintainer is required
    Job->>GH: Merge into develop, or push to develop or master
    GH-->>Job: Refused by the ruleset
    Maint->>GH: Approving review
    GH-->>Maint: Pull request can merge once CI passes
    Job->>Action: Job ends
    Action->>GH: Token revoked
```

The person's steps, once, to put the Apps and the ruleset in place:

1. Create each App from its manifest, with GitHub's App manifest flow (the `agents.json` and `intake.json` files give the
   name, the permissions and the events).
2. Install each App on this repository only.
3. Store `AGENTS_APP_ID` as a repository variable and the agents' private key as the secret `AGENTS_APP_PRIVATE_KEY`.
   The intake App's key goes to the intake service's secret store (T1.08). No key is ever in the repository.
4. Run `python3 .github/scripts/repository/rulesets.py apply --repo gpbcom/SimpleERP --dry-run`, then the same command without
   `--dry-run`, then `python3 .github/scripts/repository/rulesets.py check --repo gpbcom/SimpleERP`.
5. Run [`.github/scripts/agents/agents_token_probe.py`](../../../.github/scripts/agents/agents_token_probe.py) with an agents' token
   (`GH_TOKEN=<token> python3 .github/scripts/agents/agents_token_probe.py --repo gpbcom/SimpleERP`). It exits 0 only when
   GitHub refuses each approve, merge and push, and it deletes what it made.

Facts of the files:

- GitHub refuses rulesets on a private repository of a free plan. [`rulesets.py`](../../../.github/scripts/repository/rulesets.py)
  stops with GitHub's own message when a call fails, so the refusal is reported, and nothing is written.

## Workflows

The pipeline below comes with the CI/CD change that follows the harness port. Until it is merged,
`.github/workflows/` holds the earlier `ci`, `images`, `stage` and `release` workflows.

| Workflow | Runs on | Does |
|---|---|---|
| `ci.yml` | Every push to a GitFlow branch, every pull request to `develop` or `master` | Detects what changed, then calls `python.yml`, `typescript.yml`, `terraform.yml` and `images.yml` for the services, packages, front ends and Terraform folders concerned; one final job fails when any of them failed. Every run keeps its test reports as `test-report-*` artifacts, failed runs included |
| `python.yml` | Called by CI | For each changed Python package: `uv sync --locked`, `ruff check`, `ruff format --check`, `mypy` and `pytest -n 2` with its JUnit report, then the contract check of every service with an `openapi.json` (`.github/scripts/check_contract.sh`, REQ-T05-05): the committed document must equal the generated one, and against the document of the pull request's base or of the push's previous commit, no path, operation, parameter, schema or property may be removed and no type may change. Additions pass, and with no base document only the stale check runs; and the repository-level tests of `tests/`. For each service with a `bruno/<service>/` collection, the job checks that the collection is up to date with the OpenAPI (REQ-T05-05) and fails otherwise |
| `typescript.yml` | Called by CI | For each changed front end and TypeScript package: `pnpm install --frozen-lockfile`, lint, type check and tests |
| `terraform.yml` | Called by CI | For each changed Terraform folder (a root or a module of `infra/terraform/`): `terraform fmt -check -recursive`, `init -backend=false`, `validate` and `terraform test` where the folder has a `tests/` folder, with its JUnit report kept as `test-report-terraform-*` |
| `images.yml` | Called by CI | Builds one image per changed service and front end (repository root as context), runs Playwright against the real images of `compose.e2e.yaml`, then signs and pushes the images tagged with the commit SHA, from `develop` and `master` only |
| `gitflow.yml` | Every pull request | Checks that the branch is a GitFlow branch, that it targets the right base, and that a ticket's title starts with its ID |
| `automerge.yml` | A pull request labelled `automerge` whose checks passed | Merges it with a merge commit once every check passed on its head commit, which closes its issue, then deletes its head branch unless it moved. For a release: tags `v<version>`, publishes the GitHub release and brings the branch back to `develop`. A draft pull request is never merged by it, only by a maintainer ([BR-F25-05](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md)) |
| `release.yml` | By hand on `develop` (`/release`) | Runs every suite of CI, writes the changelog, the release notes and the test reports on `release/<version>`, and opens its pull request to `master` labelled `automerge` |
| `stage.yml` | `develop` (dev), `release/**` and `hotfix/**` (QA), or by hand | The ephemeral stage, below |
| `agent.yml` | Called by the DevOps agents' workflows | Runs the Claude Code GitHub Action on the isolated runners ([D437](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md), [D442](../../specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md)). The prompt puts its stable part first, so that it is cached, then the part that changes. `claude_args` sets the model, the turn and budget limits, and an allow-list of tools in which Bash only runs the test, lint and specs-check commands. The job has one concurrency group per repository, queued and never cancelled in progress ([BR-F25-30](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md)), a 30-minute timeout and the full output switched off. Each job mints its own GitHub App token and reads the model key from the vault. The model route is `AGENTS_MODEL_BASE_URL`, the gateway of [REQ-T07-02](../../specs/03-technical/t07-ai-providers-and-models/requirements/req-t07-02-messages-api.md) once it exists. A report job then says how the run stopped (completed, turn limit, budget, error or timeout) |
| `agent-check.yml` | By hand, once | Runs one agent job on a runner pod, with a fixed one-sentence prompt that changes no file, to check that the action runs on a self-hosted runner ([D437](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md)). It calls `agent.yml` |
| `agent-draft-pull-request.yml` | Called by the agent team's run after a PASS verification | Opens or updates the one draft pull request of the branch ([UC-F25-36](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md)). Its head is the verified commit, and its body is rendered from the [template](../../../.claude/skills/ticket/templates/DRAFT_PULL_REQUEST.md) into a file outside the checkout, so no tracked file holds it. It never labels the pull request `automerge` ([BR-F25-29](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-29-a-draft-pull-request-carries-its-evidence-and-screenshots.md)), and it records the pull request in the run checkpoint |
| `revisions.yml` | A new comment on an issue or a pull request | Only a repository maintainer's `/approve`, `/refuse <reason>` or `/revise <request>` on an agent's work starts anything; any other comment starts nothing. An approval or a refusal is kept as an approval record comment naming the maintainer, the decision, the reason and when. A refusal closes the issue as not planned, so it stays public. A revision runs the agents' reusable workflow [`agent.yml`](../../../.github/workflows/agent.yml) on the same branch, then leaves the pull request for the maintainer's review, never merged. When the agents are stuck, the matter goes back to the maintainer |
| `feature-study.yml` | An issue labelled `USER-FEATURE-REQUEST` | Runs the study agent through `agent.yml` on the isolated runners ([UC-F25-05](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-05-study-the-code-and-the-specs-for-a-feature.md)): the agent reads the specifications and the code the request touches, with Bash limited to the check commands, and writes a study note that cites every page and file it read ([BR-F25-06](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-06-specs-and-code-studied-first.md), [E-F25-04](../../specs/02-functional/f25-devops-agents/data/e-f25-04-study-note.md)). `.github/scripts/feature_study/study_note.py` checks that the note cites existing pages and files, then posts it on the issue. Only after that, when a setting or a plugin already meets the need, the customer is told in plain words and the issue closes ([FL-F25-02](../../specs/02-functional/f25-devops-agents/flows/fl-f25-02-feature-requests.md#errors), [D437](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md)). An unknown area gets a comment for the maintainers and no note |
| [`triage.yml`](../../../.github/workflows/triage.yml) | The `labeled` event of an issue labelled `USER-FEATURE-REQUEST` or `USER-REPORTED-BUG`, while the issue is open | Three jobs. `prepare` builds the prompt from the versioned template [`triage.md`](../../../.github/prompts/triage.md), with the request and the open USER tickets fenced as untrusted data ([D417](../../specs/06-decisions/technical/d417-ai-operations-design.md)). `agent` runs the agent workflow [`agent.yml`](../../../.github/workflows/agent.yml) on `claude-haiku-5-5`, with at most 3 turns, a budget of 0.5 USD and no tool ([build study](../../specs/02-functional/f25-devops-agents/build-study.md)). `apply` checks the answer with [`verdict.py`](../../../.github/scripts/triage/verdict.py). A clear duplicate is linked to the open USER ticket as a new voice, and the request is closed with `Duplicate of #N` ([BR-F25-03](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md), [UC-F25-04](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-04-deduplicate-against-open-issues.md)). An unsure case is left to the maintainer. The proposed severity and priority are posted, and sent to the closed service's triage record for the maintainer to set ([UC-F25-21](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md), [E-F25-11](../../specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md)). Settings: the repository variables `TRIAGE_SIMILARITY_THRESHOLD` (default `0.9`) and `DEVOPS_TRIAGE_URL`, and the secret `DEVOPS_TRIAGE_TOKEN` |
| `bug.yml` | An issue labelled `USER-REPORTED-BUG`, when the label is added | Four jobs. `prepare` runs only for that label. `reproduce` calls the agent workflow [`agent.yml`](../../../.github/workflows/agent.yml) read-only, on the masked copy of the reporting customer's company, through the masked-copy MCP server, with the company of the run given to the agent by the repository variable `MASKED_COPY_COMPANY`; until hosted companies exist, the run (`MASKED_COPY_RUN`) and that company are fixed settings bound to the seeded laptop company, not resolved per issue, because the server resolves no company and refuses any `company_id` other than the run's ([D442](../../specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), [UC-F25-08](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md), [BR-F25-04](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md)). `root-cause` finds the cause in the code, with its file and line, only once the bug reproduces ([UC-F25-09](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-09-find-the-cause-in-the-code.md)). `report` keeps the reproduction ([E-F25-07](../../specs/02-functional/f25-devops-agents/data/e-f25-07-reproduction.md)) as a run artifact and posts it on the issue. When the bug does not reproduce, it tells the SimpleERP maintainer and the hosting engineer; when the cause is unknown, it tells the maintainer. A company holding health data is handed to a person, never reproduced by the agent ([BR-F25-13](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md)) |
| [`agent-fix.yml`](../../../.github/workflows/agent-fix.yml) | Called with the USER ticket and its cause by the bug job, or by hand | The fix job of the DevOps agents, test first. The agent commits a tests-only change on `bugfix/GH-<n>-<slug>`, and `fix_test_first.py red` records the red run as the `red-run` artifact before the fix job starts. A bug whose test passes is not reproduced: the issue is told and the job stops, with no fix proposed. The agent then commits the fix, and `fix_test_first.py green` checks that the same tests pass unchanged. `fix_pull_request.py` opens a draft pull request to `develop` without the `automerge` label, which only a maintainer merges. `product_ticket.py` creates the PRODUCT ticket with `needs-maintainer-approval`, linked to the USER feature, which stays in Backlog ([UC-F25-10](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-10-propose-the-fix-as-a-pull-request-tests-first.md), [UC-F25-11](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-11-create-the-product-ticket.md), [BR-F25-08](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md), [BR-F25-05](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), [BR-F25-07](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md), [D437](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md), [D441](../../specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md)) |
| [`spec-pull-request.yml`](../../../.github/workflows/spec-pull-request.yml) | Started by hand or by another workflow, with the USER feature number | The agents edit `docs/specs/` and hand the folder over as the `spec-changes` artifact. The open job, with an App token that holds `contents: write`, commits only `docs/specs/` to `feature/specs-<issue>`, created from `origin/develop`, and pushes it. Then the step [`spec_pull_request.py`](../../../.github/scripts/specs/spec_pull_request.py) opens the pull request to `develop`. It does so only when every changed file is under `docs/specs/`. It adds no `automerge` label and never merges; only a maintainer merges ([UC-F25-06](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-06-draft-the-spec-changes-as-a-pull-request.md), [BR-F25-05](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md)) |
| [`specs-feature.yml`](../../../.github/workflows/specs-feature.yml) | A maintainer's approving review of a `feature/specs-*` pull request of this repository | The agents post the draft of the SPECS feature and its tickets, then [`specs_feature.py`](../../../.github/scripts/specs/specs_feature.py) creates them with `SPECS` and `needs-maintainer-approval`, as sub-issues of the feature, in Backlog, and links the feature from the USER feature. A re-run creates nothing twice and leaves a maintainer's label removal alone ([UC-F25-07](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-07-create-the-specs-feature-and-its-tickets.md), [BR-F25-07](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md), [E-F25-15](../../specs/02-functional/f25-devops-agents/data/e-f25-15-specs-feature.md)) |
| [`spec-checks.yml`](../../../.github/workflows/spec-checks.yml) | A pull request of this repository whose head is a `feature/specs-*` branch and that changes `docs/specs/**` | Checks an agent's spec pull request before a person reads it. The deterministic tool checks of [`tool_checks.py`](../../../.github/scripts/spec_checks/tool_checks.py) cover the spec IDs, resolved through the ticket skill's [`spec_ids.py`](../../../.claude/skills/ticket/scripts/spec_ids.py), the links and the templates. [`new_statements.py`](../../../.github/scripts/spec_checks/new_statements.py) lists the new statements, then the AI checker runs through the reusable [`agent.yml`](../../../.github/workflows/agent.yml) and looks for unsourced statements and contradictions with the decided decisions. [`report.py`](../../../.github/scripts/spec_checks/report.py) builds the report, kept as one pull-request comment and as the `spec-check-report` artifact. A passed report marks the pull request ready for review; a report that goes back to the agent turns it back to a draft and starts the revision on the same branch, when it lists a finding ([UC-F25-23](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-23-check-an-agents-spec-pull-request.md), [E-F25-13](../../specs/02-functional/f25-devops-agents/data/e-f25-13-spec-check-report.md)) |

`revisions.yml` applies [UC-F25-12](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md) (approve or refuse an agent's ticket) and [UC-F25-13](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md) (ask the agents for changes), with the approval record [E-F25-08](../../specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md), the rules [BR-F25-05](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md) and [BR-F25-17](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md), and the approval label of [D434](../../specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md). The approval and revision screens come with T1.33, and the public vote list with E1.7.

The spec checks run before any maintainer is asked. An agent's spec pull request stays a draft until the checks pass, so
that no maintainer reviews a statement that is unsourced or contradicts a decided decision
([BR-F25-16](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md)).
The flow of the feature requests asks for the same order: the pull request goes back to the agent on a failed check
([FL-F25-02](../../specs/02-functional/f25-devops-agents/flows/fl-f25-02-feature-requests.md#errors)), and the agents
never merge ([D437](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md)).

The run checkpoint is one comment per run on the ticket's issue, starting with `<!-- agent-run-checkpoint run=... -->`
([E-F25-23](../../specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md)). The
[`run-checkpoint`](../../../.github/actions/run-checkpoint/action.yml) action saves the stage the run has reached after
each stage, with its verified and candidate commits, its integration branch and its pull request. The
[`run-resume`](../../../.github/actions/run-resume/action.yml) action reads it at a rerun, first fetches the remote
branches, and resumes the run at the first unfinished stage, or names the commit that is missing from its branch
([UC-F25-37](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md),
[BR-F25-30](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md)).

`agent.yml` reads the repository variables `AGENTS_RUNNER_SET`, `AGENTS_APP_ID`, `VAULT_ADDR`, `AGENTS_VAULT_ROLE`,
`AGENTS_MODEL_KEY_PATH` and `AGENTS_MODEL_BASE_URL`, and the secret `AGENTS_APP_PRIVATE_KEY`. A run with any of the
model-route variables `AGENTS_MODEL_BASE_URL`, `VAULT_ADDR`, `AGENTS_VAULT_ROLE` or `AGENTS_MODEL_KEY_PATH` empty refuses
to start: its first step names each empty variable and fails before the agent runs.


A change in `backend/models/`, `backend/shared/`, `frontend/packages/`, `uv.lock` or `pnpm-lock.yaml` selects every
service and front end (`AGENT.md`, "CI/CD"). Once `backend/models/importers.yaml` exists (T1.42,
[D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)), a change to one module of `erp_models` selects `backend/models`, the packages that import that module
and the packages that depend on those; a change to `base/`, `exceptions/base_exceptions.py` or
`catalogs/yaml_catalog.py` still selects every package. With T1.37 (D576), a service is any folder of `backend/` that
holds a `Dockerfile`, `backend/services/<service>/` becomes `backend/<service>/`, and T1.37 updates the paths of this
page, of `compose.e2e.yaml`, of `python.yml` and of `.github/dependabot.yml` in the same pull request. A change to a service's committed OpenAPI document, `backend/<service>/openapi.json`, selects its service and image, and also every front-end project and front-end image, so that the stale check of the generated client in `frontend/packages/api-client` runs on the regenerated document. A change under `bruno/<service>/` selects that service and the repository-level tests of `tests/`. A change under `infra/terraform/` selects every Terraform folder, because
the modules are shared, and the repository-level tests of `tests/`. `ticket_tree.py finish`, run by `/ticket-run`, labels a ticket's pull request `automerge`,
so a ticket reaches `develop` with no merge by hand; a failing check leaves the pull request open for the person.

## Stages: dev and QA

A stage is one run of `stage.yml`: it checks out the commit, starts its images with `compose.e2e.yaml` on the runner,
runs the tests against them, uploads every report, and records a GitHub Deployment on the `dev` or `qa` environment.
Nothing is hosted, so there is no stage to book and nothing to pay for besides Actions minutes.

The Bruno step runs every collection of `bruno/` headless, with the pinned Bruno CLI on Node 22. It keeps `bruno-<name>.xml` (JUnit) and `bruno-<name>.json` in the stage reports artifact, without headers or bodies, so that no credential can reach the report.

| | dev | QA |
|---|---|---|
| Question | Does this commit work? | Is this commit fit to release? |
| Runs on | Every push to `develop`, and by hand for a branch | Every push to `release/**` and `hotfix/**`, and by hand |
| Tests | Smoke test, unit tests, Bruno, Playwright `@smoke` | The same with the full Playwright suite, the upgrade test from the previous release, and the dependency check |

```bash
gh workflow run stage.yml --ref <branch> -f stage=dev -f ref=<commit>
gh workflow run stage.yml --ref <branch> -f stage=qa -f ref=<commit>
```

**Why both:** they answer different questions. Dev runs on every integration and catches a broken commit in minutes;
QA runs the slow, release-grade checks once per candidate. Both follow GitFlow: `develop` goes to dev, `release/*` to
QA, and a tag on `master` makes the release.

`compose.e2e.yaml` at the repository root is the stack every stage and the end-to-end tests start. It runs `platform`,
`backoffice` and PostgreSQL from the images named `${ERP_IMAGE_PREFIX}-<name>:${ERP_IMAGE_TAG}`, waits for every health
check to pass, publishes the back office and the API for Playwright and Bruno, and keeps the database private to the
stack. To start it locally, set the two variables and run the command:

```bash
ERP_IMAGE_PREFIX=ghcr.io/gpbcom/simpleerp ERP_IMAGE_TAG=<tag> docker compose -f compose.e2e.yaml up --detach --wait
```

It runs the same images as the Compose profiles of `infra/compose/`.

## Releases

A release reaches `master` by itself (TKT-26). The person starts it from Claude Code with `/release`, or from a
terminal:

```bash
gh workflow run release.yml --ref develop                  # the next minor version after the last v* tag
gh workflow run release.yml --ref develop -f version=1.0.0
```

1. `release.yml` runs every suite of CI on the commit of `develop`, with everything selected.
2. Only when all pass, it writes on `release/<version>`: a new section of `CHANGELOG.md`, and in
   `docs/releases/v<version>/` the release notes, the test report and the raw reports. No release is written without
   its test reports.
3. `automerge.yml` merges the release into `master` once every check passed, tags it `v<version>` and publishes the
   GitHub release with its notes.
4. `automerge.yml` brings `release/<version>` back to `develop` by its own pull request, then deletes it.

Nobody commits or merges by hand. The secret `RELEASE_TOKEN`, a token of the repository with contents, pull requests
and workflows in write, lets the release's pull requests start CI and its merge carry `.github/workflows/`; without it
the release stops at once and says so.

## Target design (specified in GH-2, not built yet)

**Pipeline (D419).** GitHub Actions runs the pipeline of `AGENT.md` (changed services only, checks, images, Playwright
against the real images, publish from `develop` or `master`). Images are signed (D415) and pushed to a European
container registry (for example Scaleway's or OVHcloud's), mirrored to GitHub's registry for self-hosters. The dev and
QA stages stay ephemeral runs on runners (`stage.yml`); a long-lived staging and production follow in
[DevOps](../operations/devops.md).

Decided in [D419](../../specs/06-decisions/technical/d419-ci-cd-and-registry.md).

Last reviewed: 2026-11-28 (T1.04)
