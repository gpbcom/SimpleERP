🏠 [Specs](../../README.md) › 📜 [Decisions](../README.md) › ⚙️ [Decisions: Technical](README.md) ›
📜 D438 Repository layout

# 📜 D438 Repository layout

**Status:** ✅ decided

## Context

Step 19zb of the technical interview (PLAN D39).

## Options

- backend/ and frontend/, or AGENT.md's services/, frontends/ and packages/.
- Shared models in one library, or every model shared.
- Plugins and the SDK together, or apart.
- Deployment files under deploy/ or infra/.

## Choice

Confirmed by the owner on 2026-11-12: "I want a mono-repo: with backend and frontend separated"; each back-end
micro-service layered (models, storage with the repositories, service with the business logic, api); shared components
as libraries under backend/shared/; the shared Pydantic models directly under backend/models/, used by the services,
plugins/ and sdk/; plugins/ and sdk/ separate; infra/ for Compose, Helm and Terraform.

## Decided by

The owner, on 2026-11-12, in the specification interview.

## Consequences

The repository layout chapter; AGENT.md and the conventions tests follow in a harness ticket.

Revised by [D576](d576-repository-layout-after-mega-trends.md) on 2026-11-29: every micro-service sits directly under
`backend/` (`backend/<service>/`) with the layers `api`, `service` and `storage`; every model of the open product is
in `erp_models`, organised by kind; one `enums.py` per folder and one exception file per model; one `<Entity>Service` and
one `<Entity>Repository` per entity, on the bases of `erp-entities`. The closed `devops` service keeps its own models
([D388](../vision/d388-hosted-edition-open-core.md)).

## Related

- [Repository layout](../../../technical/architecture/repository-layout.md)
- [D576 Repository layout after mega-trends](d576-repository-layout-after-mega-trends.md)

---

⬅️ [D437 DevOps agents live in the CI](../f25-devops-agents/d437-devops-agents-in-the-ci.md) · ⬆️ [Up](README.md) ·
➡️ [D439 AI autonomy tiers per feature](../f03-assistant/d439-ai-autonomy-tiers.md)
