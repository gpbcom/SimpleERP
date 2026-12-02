# T1.21: Bug reproduction and root cause

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.21](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-21) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S06](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s06), 1 to 12 Mar 2027: The team turns an approved ticket into a verified draft pull request; features and bugs are prepared end to end
- **Epic:** [E1.5 Bugs on a masked copy](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): Masking and refresh job; MCP server and its tools; reproduction workflow; tests-first fix workflow

## What it delivers

- The bug job on a USER-REPORTED-BUG, a workflow of `.github/`: the agents reproduce the bug on the masked copy of the reporting customer's company and keep the [E-F25-07](../../specs/02-functional/f25-devops-agents/data/e-f25-07-reproduction.md) reproduction (steps and evidence), as the build study says: "a custom MCP server (`--mcp-config`) exposing status, logs, events and metrics of a masked copy of the reporting customer's company, and a browser on that copy (D442)" ([build study](../../specs/02-functional/f25-devops-agents/build-study.md)).
- The root cause: from the reproduction, the agents find the cause in the code and give its code location ([UC-F25-09](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-09-find-the-cause-in-the-code.md)).
- A bug that does not reproduce is told to the maintainer and the hosting engineer, and nothing is written to the copy.

## Features, use cases and business rules

- [🤖 F25 DevOps agents (hosted edition)](../../specs/02-functional/f25-devops-agents/README.md)
- [🔀 FL-F25-03 Bugs](../../specs/02-functional/f25-devops-agents/flows/fl-f25-03-bugs.md): steps 1 and 2, "Reproduce" then "Root cause".
- [📝 UC-F25-08 Reproduce a bug on the managed SimpleERP](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md)
- [📝 UC-F25-09 Find the cause in the code](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-09-find-the-cause-in-the-code.md)
- [🗃️ E-F25-07 Reproduction](../../specs/02-functional/f25-devops-agents/data/e-f25-07-reproduction.md)
- [📏 BR-F25-04 Read-only on production](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md)
- [📏 BR-F25-13 Health data out of the agents' reach](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md)
- [📏 BR-F25-01 Agents follow the country pack](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md)
- [📏 BR-F25-06 Specs and code studied first](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-06-specs-and-code-studied-first.md)
- [📜 D442 The DevOps agents' runners in an isolated cluster](../../specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md): "production is read only from a masked copy of the reporting customer's company, never from the live namespace".
- [📜 D437 DevOps agents live in the CI](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md): the workflows run the Claude Code GitHub Action.

## Technical pages it builds on

- [📌 REQ-T09-07 Read-only namespace access](../../specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md): F25 reads only a masked copy of the customer's company, from its isolated cluster.
- [🏗️ DevOps](../../technical/operations/devops.md): the DevOps agents' target design, run in CI.
- [🏗️ Repository layout](../../technical/architecture/repository-layout.md): the agents' workflows are in `.github/workflows/`.

## Screens touched

- ➖ No screen: the ticket is a workflow of `.github/` and builds no front end; the screens [S-F25-08 Reproduce](../../specs/02-functional/f25-devops-agents/screens/03-bugs/s-f25-08-reproduce.md) and [S-F25-09 Root cause](../../specs/02-functional/f25-devops-agents/screens/03-bugs/s-f25-09-root-cause.md) are built by T1.32.

## Budgets touched

- The ticket touches no budget: the roadmap row and its use cases name none.

## Acceptance criteria

1. **Given** a USER-REPORTED-BUG, **when** the bug job runs, **then** the agents reproduce it on the masked copy and the reproduction has its steps and its evidence. ([📏 BR-F25-04](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), [📝 UC-F25-08](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md))
2. **Given** logs read for the reproduction, **when** they are read, **then** they are masked. ([📏 BR-F25-04](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), [📝 UC-F25-08](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md))
3. **Given** the job, **when** it runs, **then** it reads only the copy and writes nothing to it. ([📏 BR-F25-04](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), [📝 UC-F25-08](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md))
4. **Given** a company holding health data, **when** it is found, **then** it is excluded and the request goes to a person. ([📏 BR-F25-13](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), [📝 UC-F25-08](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md))
5. **Given** a bug that does not reproduce, **when** the job ends, **then** it is told to the maintainer and the hosting engineer, who are asked for more information. ([📝 UC-F25-08](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md))
6. **Given** a reproduced bug, **when** the trace is done, **then** the cause is found, located in the code and linked to the reproduction. ([📏 BR-F25-06](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-06-specs-and-code-studied-first.md), [📝 UC-F25-09](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-09-find-the-cause-in-the-code.md))
7. **Given** a cause that is unknown, **when** the trace ends, **then** the maintainer is told. ([📝 UC-F25-09](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-09-find-the-cause-in-the-code.md))
8. **Given** the personal data read while reproducing, **when** they are handled, **then** they follow the country pack. ([📏 BR-F25-01](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md), [📝 UC-F25-08](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md))

## Out of scope

- The masked copy and its MCP server, see [T1.20](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-20).
- The test that reproduces the bug, the fix and its pull request, and the PRODUCT ticket, see [T1.22](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-22).
- The screens S-F25-08 and S-F25-09, see [T1.32](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-32).

## Assumptions

- The workflow is built in `.github/` only, on the isolated runners of T1.04 and the masked copy of T1.20, its two prerequisites in the ticket graph; the roadmap names no other area.
- How the maintainer and the hosting engineer are told of a bug that does not reproduce (a comment on the issue, for instance) is not settled: the most conservative option, a comment on the USER issue, is taken.
- Where the E-F25-07 reproduction record is kept while the closed service of the private repository does not exist is not settled: the workflow keeps it with the run's results and the issue comment.
- Until hosted companies exist, the tests run on a seeded company of the laptop profile, as T1.20 says.
