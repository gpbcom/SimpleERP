# T1.18: Spec pull request and SPECS feature

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.18](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-18) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S06](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s06), 1 to 12 March 2027: the team turns an approved ticket into a verified draft pull request; features and bugs are prepared end to end
- **Epic:** [E1.4 Feature requests](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the study of a feature, its spec pull request and its SPECS feature with tickets, in `.github`

## What it delivers

- The agents draft the spec changes on a spec branch, and a workflow step (never an agent's merge) opens the pull request on `docs/specs`, as [UC-F25-06](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-06-draft-the-spec-changes-as-a-pull-request.md) (branch, edit specs, pull request, spec checks).
- The agents create the SPECS feature with its agent tickets in the ticket format, as sub-issues linked to the USER feature, each with `needs-maintainer-approval` and left in Backlog, as [UC-F25-07](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-07-create-the-specs-feature-and-its-tickets.md) and [E-F25-15](../../specs/02-functional/f25-devops-agents/data/e-f25-15-specs-feature.md).
- The work lives in `.github` (the roadmap row's Where), as the DevOps agents' workflows of [DevOps](../../technical/operations/devops.md).

## Features, use cases and business rules

- [🤖 F25 DevOps agents (hosted edition)](../../specs/02-functional/f25-devops-agents/README.md)
- [🔀 FL-F25-02 Feature requests](../../specs/02-functional/f25-devops-agents/flows/fl-f25-02-feature-requests.md)
- [📝 UC-F25-06 Draft the spec changes as a pull request](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-06-draft-the-spec-changes-as-a-pull-request.md)
- [📝 UC-F25-07 Create the SPECS feature and its tickets](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-07-create-the-specs-feature-and-its-tickets.md)
- [📏 BR-F25-05 Agents never merge or deploy](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md)
- [📏 BR-F25-07 Approval before Ready](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md)
- [🗃️ E-F25-05 Agent pull request](../../specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md)
- [🗃️ E-F25-06 Agent ticket](../../specs/02-functional/f25-devops-agents/data/e-f25-06-agent-ticket.md)
- [🗃️ E-F25-15 SPECS feature](../../specs/02-functional/f25-devops-agents/data/e-f25-15-specs-feature.md)
- [D434](../../specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md)
- [D435](../../specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md)

## Technical pages it builds on

- [🏗️ DevOps](../../technical/operations/devops.md): the agents' workflows run in the CI and the agents write branches, pull requests, issues and comments only.

## Screens touched

- ➖ No screen: the ticket changes `.github` only and builds no front end; the screens [S-F25-06](../../specs/02-functional/f25-devops-agents/screens/02-feature-requests/s-f25-06-spec-pull-request.md) and [S-F25-07](../../specs/02-functional/f25-devops-agents/screens/02-feature-requests/s-f25-07-specs-feature.md) belong to the work screens of the console, ticket T1.32 of the same phase page.

## Budgets touched

- The ticket touches no budget: the roadmap row and the specifications it cites give it no measure.

## Acceptance criteria

1. **Given** the agents have edited the specs on a spec branch, **when** the branch is pushed, **then** the workflow step opens the pull request on `docs/specs` and no agent merges it. ([📏 BR-F25-05](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), [📝 UC-F25-06](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-06-draft-the-spec-changes-as-a-pull-request.md))
2. **Given** the spec pull request is approved, **when** the agents create the SPECS feature, **then** the feature and each of its tickets are created in the ticket format as sub-issues, labelled `needs-maintainer-approval`. ([📏 BR-F25-07](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md), [📝 UC-F25-07](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-07-create-the-specs-feature-and-its-tickets.md))
3. **Given** the issues are created, **when** the label is on, **then** every created issue stays in Backlog and is not Ready. ([📏 BR-F25-07](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md), [📝 UC-F25-07](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-07-create-the-specs-feature-and-its-tickets.md))
4. **Given** the SPECS feature is created, **when** it is read, **then** the USER feature links it. ([📝 UC-F25-07](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-07-create-the-specs-feature-and-its-tickets.md), [🗃️ E-F25-15](../../specs/02-functional/f25-devops-agents/data/e-f25-15-specs-feature.md))
5. **Given** a maintainer removes the label from a ticket, **when** it is moved, **then** it may go to Ready. ([📏 BR-F25-07](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md), [📝 UC-F25-07](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-07-create-the-specs-feature-and-its-tickets.md))

## Out of scope

- The study note that precedes the pull request, see [T1.17](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-17).
- The spec checks run on the agent's pull request, see [T1.19](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-19).
- The reverting of a label removed by someone who is not a maintainer, see [T1.03](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-03).
- The screens S-F25-06 and S-F25-07, see [T1.32](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07).

## Assumptions

- The roadmap names no design page for this ticket; [DevOps](../../technical/operations/devops.md) is linked as the page that settles the agents' workflows, and it is marked Proposed for the agent team.
- Criterion 4 reads "the USER feature links the SPECS feature" from the roadmap's "Done when"; the specifications give no further measure.
- The use cases' acceptance criteria are terse ("Given edits when pushed then PR"); criteria 1 to 5 expand them with the roadmap's wording, nothing more.
- The workflow's file names and the way the agents get the issue format are not stated; the plan settles them with the existing `.github` workflows of T1.04.
