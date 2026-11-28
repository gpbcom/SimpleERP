# T1.04: Agent workflow on the isolated runners

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.04](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-04) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S05](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s05), 15 to 26 February 2027: the agents run in the isolated cluster, nothing passes without a maintainer, and a request becomes a USER feature
- **Epic:** [E1.1 Runners, access and approval gates](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the isolated runners, the agents' access and the approval gates, in `.github`

## What it delivers

- The reusable workflow that runs the Claude Code GitHub Action on the isolated runners, as [📜 D437 DevOps agents live in the CI](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md) and its [build study](../../specs/02-functional/f25-devops-agents/build-study.md).
- A `prompt` input per job and `claude_args` with the model, the allowed tools (only the test, lint and specs-check commands in Bash) and the turn limit, as the build study's "Agent" row.
- One concurrency group per repository, queued and never cancelled in progress, and a 30-minute timeout ([📏 BR-F25-30](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md)).
- The action's full output off, and the stable part of the prompt first so that it is cached, as the build study's "Models and costs".
- Model calls through the AI gateway's Messages API once T7 exists, and until then to the hosted edition's listed provider with a key from the vault ([📌 REQ-T07-02](../../specs/03-technical/t07-ai-providers-and-models/requirements/req-t07-02-messages-api.md), [📜 D440](../../specs/06-decisions/vision/d440-local-by-default-outside-by-choice.md)).
- A first check, on one runner pod, that the Claude Code GitHub Action runs on a self-hosted runner, with the Claude Agent SDK in workflow steps as the option D437 kept (risk of the [phase page](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)).

## Features, use cases and business rules

- [📜 D437 DevOps agents live in the CI](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md)
- [📜 D442 DevOps runners in a separate isolated cluster](../../specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md)
- [📜 D440 Local by default, outside only by an administrator's choice](../../specs/06-decisions/vision/d440-local-by-default-outside-by-choice.md)
- [📏 BR-F25-30 One active run per repository, resumed from its checkpoint](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md)
- [📏 BR-F25-11 Agents are metered and audited](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md)
- [📌 REQ-T07-02 The gateway speaks Claude's Messages API](../../specs/03-technical/t07-ai-providers-and-models/requirements/req-t07-02-messages-api.md)

## Technical pages it builds on

- [🏗️ DevOps](../../technical/operations/devops.md): the agent team runs with one active run per repository and a 30-minute timeout.
- [🏗️ CI/CD and stages](../../technical/delivery/ci-cd-and-stages.md#workflows): the workflows of `.github/workflows/` that the reusable workflow joins.

## Screens touched

- ➖ No screen: the ticket builds a GitHub Actions workflow in `.github` and changes no front end.

## Budgets touched

- The ticket touches no budget of `docs/specs/05-non-functional/`: the roadmap row gives it no measure there. Its limits (30 minutes, turns) are those of BR-F25-30.

## Acceptance criteria

1. **Given** a runner pod of T1.01 and a token of T1.02, **when** the workflow is called, **then** the run starts on that pod. ([📏 BR-F25-30](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md))
2. **Given** a run in progress, **when** a second run is asked, **then** it waits in the queue and the first is not cancelled. ([📏 BR-F25-30](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md))
3. **Given** a run, **when** it passes 30 minutes or its turn limit, **then** it stops and says so. ([📏 BR-F25-30](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), [📏 BR-F25-11](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md))
4. **Given** the workflow, **when** a job calls it, **then** Bash is limited to the test, lint and specs-check commands, the action's full output is off and the stable part of the prompt comes first. ([📜 D437](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md))
5. **Given** the AI gateway exists, **when** a run calls the model, **then** it goes through the gateway's Messages API. Until then it goes to the hosted edition's listed provider with a key from the vault. ([📌 REQ-T07-02](../../specs/03-technical/t07-ai-providers-and-models/requirements/req-t07-02-messages-api.md), [📜 D440](../../specs/06-decisions/vision/d440-local-by-default-outside-by-choice.md))

## Out of scope

- The runners' cluster, see [T1.01](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-01).
- The GitHub Apps and branch protection, see [T1.02](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-02).
- The agent roles and the CI mode of the harness, see [T1.05](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-05).
- The agent run record sent to the closed service, see [T1.12](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-12).

## Assumptions

- The gateway of T7 does not exist in P1, so the model calls go to the hosted edition's listed provider, as the roadmap row says.
- The turn limit and the budget per run are configurable by the maintainers (BR-F25-30); the roadmap gives no value, so the workflow takes them as inputs with no default value invented here.
- Whether the Claude Code GitHub Action (in beta) runs on self-hosted runners is not stated by its documentation; the ticket checks it first, with the Claude Agent SDK as fallback (D437).
