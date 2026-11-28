# DevOps

How the platform is operated day to day: environments, infrastructure as code, GitOps, secrets, on-call, runbooks.
Nothing of the target is built yet.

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
`.github/scripts/agent_run_report.py` reports the stop reason, the turns and the cost of each run
([BR-F25-11](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md)).
`.github/workflows/agent-check.yml` is the first check: a manual run that checks once, on one runner pod, that the action
runs on a self-hosted runner. If it fails, the Claude Agent SDK in workflow steps is the fallback that D437 kept, which is
not built. Not built yet: the agent run record sent to the closed service comes with T1.12, the agent roles and the
harness's CI mode with T1.05, and run checkpoints and resume with T1.15.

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
rerun resumes.

Last reviewed: 2026-11-28 (T1.04)
