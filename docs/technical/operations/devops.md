# DevOps

How the platform is operated day to day: environments, infrastructure as code, GitOps, secrets, on-call, runbooks.
Most of the target is not built yet: the verification and the repair cycles of the agent team are built (T1.14).

## Today

The pipeline and stages of today are in [CI/CD and stages](../delivery/ci-cd-and-stages.md). The GitHub Apps of the
agents and the intake, and the ruleset that protects `develop` and `master`, are in
[GitHub Apps and branch protection](../delivery/ci-cd-and-stages.md#github-apps-and-branch-protection).

The DevOps agents' workflow of today is `.github/workflows/agent.yml`, a reusable workflow that runs the Claude Code
GitHub Action on the isolated runners ([D437](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md),
[D442](../../specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md)), with the runners kept apart
from the hosting cluster as [D440](../../specs/06-decisions/vision/d440-local-by-default-outside-by-choice.md) requires.
One run is active per repository, and a run has a 30-minute timeout, a turn limit and a budget limit
([BR-F25-30](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md)).
`.github/scripts/agents/agent_run_report.py` reports the stop reason, the turns and the cost of each run
([BR-F25-11](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md)).
`.github/workflows/agent-check.yml` is the first check: a manual run that checks once, on one runner pod, that the action
runs on a self-hosted runner. `.github/workflows/bug.yml` is the bug job: its prompts are in `.github/prompts/bugs/`. If it fails, the Claude Agent SDK in workflow steps is the fallback that D437 kept, which is
not built. Not built yet: the agent run record sent to the closed service comes with T1.12, the agent roles and the
harness's CI mode with T1.05, and run checkpoints and resume with T1.15.

### Work contract (T1.07)

The team's work contract is the first step of a ticket built by the agent team
([FL-F25-08](../../specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md)). What is built:

- **Start.** The maintainer starts `.github/workflows/work-contract.yml` for a ticket's issue. The start is refused while
  the issue carries `needs-maintainer-approval` or the ticket is not in Ready
  ([BR-F25-07](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md),
  [D434](../../specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md)). The starting commit is the
  head of `origin/develop` at that moment.
- **Writing.** The Architect agent writes the task graph, the ticket's terms and a study note. The contract is built and
  checked by `.claude/scripts/contracts/work_contract.py` (its `build`, `check` and `propose` commands), which refuses
  an overlap of files between roles and any gap in the acceptance criteria. The proposed contract is posted on the
  ticket by `.github/scripts/work_contract_github.py`
  ([UC-F25-29](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-29-write-the-work-contract-of-a-ticket.md),
  [BR-F25-22](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md),
  [E-F25-19](../../specs/02-functional/f25-devops-agents/data/e-f25-19-work-contract.md)).
- **Decision.** The maintainer decides with a comment on the ticket: `/contract approve <version>`,
  `/contract revise <comment>`, `/contract refuse <reason>` or `/contract accept-gap <subject> <reason>`. The
  `decide` job of `work-contract.yml` applies it through `work_contract.py outcome`: `work_contract_github.py` runs
  `work_contract.py` as a child process and reads its JSON (`terms`, `read`, `outcome`, `verdict`, `digest`), since
  `erp_ci` never imports `erp_harness`. A comment by an agent or by a
  non-maintainer is refused and audited, and an approval is refused while the ticket is not in Ready or still carries
  the approval label
  ([UC-F25-30](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-30-approve-the-work-contract.md),
  [BR-F25-23](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-23-no-worker-starts-before-the-contract-is-approved.md)).
- **Approval record.** An approval holds for one version of the contract only, and is recorded as the commit status
  `work-contract/#<issue>` on the starting commit
  ([BR-F25-27](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md),
  [D567](../../specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)).
- **Gate.** `.github/workflows/work-contract-gate.yml` is a reusable workflow that reads that status and the ticket's
  labels. Every worker job of the team must `needs` it, so that no worker starts before the contract is approved.

Still to come: the worktrees and the hand-offs of the workers with T1.10, the integration of their commits with T1.13,
and the screens of the contract and of its approval, [S-F25-29](../../specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-29-work-contract.md)
and [S-F25-30](../../specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-30-contract-approval.md),
with T1.34.

The feature study is `.github/workflows/feature-study.yml`, which starts when a `USER-FEATURE-REQUEST` label is added to an
issue ([UC-F25-05](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-05-study-the-code-and-the-specs-for-a-feature.md)).
Its study job calls the reusable `agent.yml` workflow with the model `claude-opus-5-5`, so it runs on the isolated runners
under the same one-run-per-repository rule and 30-minute timeout as above. The agent reads the specification pages and the
code that the request touches, and writes a study note that cites each page and file it read
([BR-F25-06](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-06-specs-and-code-studied-first.md)). Its
shape is set by the study note ([E-F25-04](../../specs/02-functional/f25-devops-agents/data/e-f25-04-study-note.md)), and the
flow is [FL-F25-02](../../specs/02-functional/f25-devops-agents/flows/fl-f25-02-feature-requests.md), under
[D437](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md). Before any answer goes out, the
`note` job runs `.github/scripts/feature_study/study_note.py`, which checks the note and that its cited paths exist, then
posts it on the issue. A request the specifications or the code already meet, by a setting or a plugin, is answered to the
customer by the `answer` job, and the issue is closed as not planned. A request in an area no specification page covers
stops with a comment asking a maintainer to say where it belongs. The run record that T1.12 adds is not built yet.

## Target design (specified in GH-2, not built yet)

**GitOps (D420).** Infrastructure in Terraform; cluster contents (Helm charts, versions, settings) declared in a Git
repository and applied by Argo CD; no manual change on a cluster; every change reviewed, and rolled back by a revert.

**Environments.** Ephemeral dev and QA stages per change (as today), a long-lived staging with seeded companies that
mirrors production, then production; releases are promoted from staging with canary rollouts, a few companies first.

**On-call.** An on-call rota of hosting engineers (U48, D452) paged by the SLO alerts
([Observability](observability.md)); every fix kind the hosted support assistant may propose (F20) is a scripted, tested
runbook; incidents get a timeline and a blameless review; the status page is updated from the incident tool.

Decided in [D420](../../specs/06-decisions/technical/d420-devops-practice.md).

**DevOps agents as a team** (Proposed,
[D567](../../specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md),
[FL-F25-08](../../specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md)): an approved ticket is
built by agent roles (architect, back end, front end, tests, read-only reviewer, release) under a work contract the
maintainer approves, in worktrees from one starting commit, verified on one candidate commit and delivered as a draft
pull request; one active run per repository, a 30-minute timeout, two repair cycles at most, checkpoints on GitHub so a
rerun resumes. The harness integrates the workers' commits with `ticket_tree.py integrate-team`
([UC-F25-33](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-33-integrate-the-workers-commits.md)):
it creates `feature/team-<ID>-integration` from the contract's starting commit and cherry-picks the accepted handoffs in
the contract's dependency order; a conflicted pick is aborted and sent back to the architect with its files, roles and
commits, and the contract returns to Draft for a new approval
([BR-F25-26](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-26-a-conflict-goes-back-to-the-architect-never-guessed.md)).
A clean integration runs the contract's required checks once and records its head as the candidate commit, or as a
rejected candidate when a check fails. Nothing is merged or pushed.

The verification of one candidate commit and the repair cycles are built in the harness. The test engineer runs the
contract's required checks on the candidate commit with [`verification.py`](../../../.claude/scripts/verification/verification.py),
and records each check with its command, its exit code and its evidence. A check that cannot run makes the verification
Blocked, never Passed ([UC-F25-34](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md),
[E-F25-22](../../specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md)). The code reviewer's PASS or
CHANGES_REQUESTED holds for that commit only, and a new commit supersedes it
([BR-F25-27](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)).
A rejected candidate goes to [`repair.py`](../../../.claude/scripts/repair/repair.py), which sends each finding to the role
that owns its file, refuses a hand-off that weakens a test, and stops after two repair cycles with the blockers for the
maintainer ([UC-F25-35](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md),
[BR-F25-28](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md)).
The draft pull request and the checkpoints are still to come with T1.15.

The harness side is in `.claude/scripts/team/` (the worktrees, the recorded checks and the handoff check
`worker_handoff.py`, described in [Development process](../delivery/development-process.md#agent-team-ci-mode)), and the
ownership hook `.claude/hooks/guard_ownership.py`, which refuses a worker's write outside its role's files.

Last reviewed: 2026-11-28 (T1.14)
