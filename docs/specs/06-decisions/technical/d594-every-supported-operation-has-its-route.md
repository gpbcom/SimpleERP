🏠 [Specs](../../README.md) › 📜 [Decisions](../README.md) › ⚙️ [Decisions: Technical](README.md) ›
📜 D594 Every operation an entity supports has its route, and customer data can be deleted

# 📜 D594 Every operation an entity supports has its route, and customer data can be deleted

**Status:** ✅ decided

## Context

Every service and every repository has the five operations create, read, update, delete and list
([D576](d576-repository-layout-after-mega-trends.md)), and an entity refuses those it does not support. On 10 December
2026 a review of the `devops` service, layer by layer, found:

- **Customer data that cannot be deleted.** No layer deletes a customer's request, while the
  [retention schedule](../../05-non-functional/data-retention.md) deletes it with the company, and its personal data on
  request ([D446](../security-and-compliance/d446-privacy-specified.md),
  [REQ-T01-07](../../03-technical/t01-companies-and-data-isolation/requirements/req-t01-07-company-export-and-deletion.md)).
- **Masked copies that pile up.** Nothing lists them or deletes them.
- **Operations with no route.** The triage, its acknowledgement and its resolution work in the service layer, and nothing
  calls them. One vote, one agent right, one audit entry and the list of the budgets cannot be read through the API. The
  log of who read a masked copy is written, and no service reads it.
- **A route that skips its service.** `GET /v1/budget-notices` calls the repository through the service's attribute.

## Options

- **Open the five operations of every entity.** Simple to state, but the audit trail could then be changed, and a
  vulnerability case deleted before its 10 years.
- **Open what each entity supports, and close what must stay history.**
- **Change nothing.** The retention schedule stays out of reach.

## Choice

**Open what each entity supports, and close what must stay history**:

- **The rule.** An operation that a service supports for a caller has its route, and an endpoint calls a service, never a
  repository, not even through a service's attribute.
- **What is added to the `devops` service**:

  | Entity | Added |
  | --- | --- |
  | Customer request | Delete one, and delete all those of a company; triage, acknowledge and resolve |
  | Masked copy | List and delete; list who read one |
  | Vote | Read one |
  | Agent right | Read one |
  | Audit entry | Read one |
  | Budget | List |

- **Deleting a request deletes what belongs to it**: its statuses, comments, rating, offer choice, notices, webhooks and
  votes. Deleting a company's data does so for all its requests, and deletes the votes it cast and its masked copies. Each
  deletion is done whole or not at all.
- **A deletion is audited**: who, when and how many records, never their content.
- **History stays closed.** No audit entry, agent run or past status can be changed, and none is deleted one by one. No
  vulnerability case is deleted.

## Decided by

The owner, on 10 December 2026, during phase P1, after asking whether all the operations are accessible from the service
and API layers, and approving the ticket of the gaps and the fix of the budget notices' route.

## Consequences

- **Completes [D576](d576-repository-layout-after-mega-trends.md)**, which hides the route of an operation that an entity
  does not support.
- [T1.55](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-55) adds the operations, after T1.53, so that each
  deletion is written once, in PostgreSQL ([D593](d593-data-in-postgresql-never-in-files.md)).
- [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53) fixes the budget notices' route, since it already
  changes that code, with a test that fails on such a route.
- **T1.30 waits for T1.55**: ending a beta deletes its copy
  ([BR-F25-19](../../02-functional/f25-devops-agents/business-rules/br-f25-19-betas-run-on-a-sandbox-copy-only.md)).
- Rules out: an operation that only the code can reach when a person needs it, and a route that changes history.
- **Assumptions**, the most conservative option where the owner did not say (TKT-8):
  - **Only a hosting engineer deletes** a request, a company's data or a masked copy. The triage routes are
    for maintainers, the persona of
    [UC-F25-21](../../02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md).
  - **The audit entries, the agent runs and the vulnerability cases stay** when a company's data is deleted: they hold its
    opaque id, and the schedule keeps them.
  - **The GitHub issue of a deleted request stays**: it was sanitised before it was filed.
  - **The company's source data is deleted by the hosting side**, which loads it: the service cannot write it (D593).
  - **Deletion is on request only.** The daily deletion jobs and the legal hold of the retention schedule are not part of
    T1.55.
  - **No screen changes**: these are routes of the API.

## Related

- [D576 Repository layout after the mega-trends](d576-repository-layout-after-mega-trends.md): the five operations.
- [D593 Data is stored in PostgreSQL, never in files](d593-data-in-postgresql-never-in-files.md): the ticket before.
- [D592 The caller comes from a verified token, never from a header](d592-caller-from-a-verified-token-never-a-header.md):
  it will cover the new routes too.
- [E-F25-01](../../02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md),
  [E-F25-11](../../02-functional/f25-devops-agents/data/e-f25-11-triage.md) and
  [E-F25-14](../../02-functional/f25-devops-agents/data/e-f25-14-vote.md): the request, its triage and its votes.
- [P1 DevOps agents](../../00-vision/roadmap/phases/02-p1-devops-agents.md), epic E1.10

---

⬅️ [D593 Data is stored in PostgreSQL, never in files](d593-data-in-postgresql-never-in-files.md) · ⬆️ [Up](README.md) ·
➡️ [D595 Everything runs locally with Docker Compose, from one file with profiles](d595-everything-runs-locally-from-one-compose-file.md)
