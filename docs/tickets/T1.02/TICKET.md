# T1.02: GitHub Apps and branch protection

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.02](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-02) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S05](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s05), 15 to 26 Feb 2027: the agents run in the isolated cluster, nothing passes without a maintainer, and a request becomes a USER feature
- **Epic:** [E1.1: Runners, access and approval gates](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the isolated runners, the agents' access limited to branches, issues and pull requests, and the approval gates that keep every merge with a maintainer (area `.github`)

## What it delivers

- The agents' GitHub App with the Contents, Issues and Pull requests permissions only, and a token minted for each job, as the [build study](../../specs/02-functional/f25-devops-agents/build-study.md) states ("A GitHub App token minted per job with Contents, Issues and Pull requests only").
- The intake service's own GitHub App, and `allowed_bots` listing it as the only bot that may start a workflow ([build study](../../specs/02-functional/f25-devops-agents/build-study.md): "Bots trigger the action only when listed in `allowed_bots`, so only the intake App is listed").
- Branch protection that requires a maintainer's review on `develop` and `master`, so that the agents' App cannot approve or merge ([build study](../../specs/02-functional/f25-devops-agents/build-study.md): "branch protection requires a maintainer's review; the action itself cannot approve or merge").
- Where it lives: `.github` of this repository, as the roadmap row states.

## Features, use cases and business rules

- [📜 D434 Maintainers approve agents' work](../../specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md): only a maintainer (U47) removes the approval label and moves a ticket to Ready.
- [📜 D435 The agents' access and limits](../../specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md): the agents "write only branches, pull requests, issues and comments; they never merge, deploy, change labels reserved to maintainers".
- [📜 D433 The USER family and its labels](../../specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md): the USER feature's ticket is filed through the intake App with USER-FEATURE-REQUEST or USER-REPORTED-BUG.
- [📜 D441 The approval label reported and reverted](../../specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md): "branch protection requires a maintainer's review before any merge".
- [📏 BR-F25-05 Agents never merge or deploy](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md): the agents write branches, pull requests, issues and comments only.
- [📏 BR-F25-07 Approval before Ready](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md): branch protection is part of what keeps agent-created tickets from moving without a maintainer.
- [📌 REQ-T06-07 GitHub tools for the DevOps agents](../../specs/03-technical/t06-mcp-and-a2a-gateway/requirements/req-t06-07-github-tools.md): the agents use GitHub tools "with the GitHub App's scopes only".

## Technical pages it builds on

- [🏗️ DevOps](../../technical/operations/devops.md#target-design-specified-in-gh-2-not-built-yet): the DevOps agents as a team, whose work reaches a draft pull request that a maintainer reviews.
- [🏗️ CI/CD and stages](../../technical/delivery/ci-cd-and-stages.md#branches-gitflow-rule-tkt-15): the branches `develop` and `master` that the protection covers, and the GitHub Actions pipeline.

## Screens touched

- ➖ No screen: the ticket changes only `.github` and GitHub settings, and no front end.

## Budgets touched

- The ticket touches no budget: neither the roadmap row nor the specifications give it a measure.

## Acceptance criteria

1. **Given** a job's token minted for the agents' App, **when** it writes a branch, an issue and a pull request, **then** each succeeds. ([📌 REQ-T06-07](../../specs/03-technical/t06-mcp-and-a2a-gateway/requirements/req-t06-07-github-tools.md), [📏 BR-F25-05](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md))
2. **Given** a job's token minted for the agents' App, **when** it tries to approve, merge or change a protected branch, **then** GitHub refuses it. ([📌 REQ-T06-07](../../specs/03-technical/t06-mcp-and-a2a-gateway/requirements/req-t06-07-github-tools.md), [📏 BR-F25-05](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md))
3. **Given** a pull request to `develop` or `master` without a maintainer's review, **when** it is merged, **then** the merge is refused. ([📜 D441](../../specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md), [📏 BR-F25-07](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md))
4. **Given** a bot that is not listed in `allowed_bots`, **when** it acts on the repository, **then** it does not start a workflow, and only the intake service's App is listed. ([📜 D433](../../specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md))

## Out of scope

- The runners' cluster, see [T1.01](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-01).
- The workflow that reports and reverts a removal of the approval label or a status move, see [T1.03](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-03).
- The reusable workflow that runs the Claude Code action with the per-job token, see [T1.04](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-04).
- The intake service itself and its use of its App, see [T1.08](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-08).

## Assumptions

- The roadmap names `.github` as the place, so the Apps' manifests and the branch protection are kept as files of `.github`; how the settings are applied to GitHub is not specified, and is left to the plan.
- The specifications leave open which GitHub App permissions exactly, beyond Contents, Issues and Pull requests ([build study](../../specs/02-functional/f25-devops-agents/build-study.md), "T6: which GitHub App permissions exactly"); none other is granted.
- The Apps' private keys are secrets: they are never written to the repository (`AGENT.md`, "Secrets live in a secret store").
- The roadmap row gives no measure, so no budget is touched.
