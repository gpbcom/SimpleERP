🏠 [Specs](../../README.md) › 📜 [Decisions](../README.md) › ⚙️ [Decisions: Technical](README.md) ›
📜 D606 A planning service for planning, calculation and scheduling

# 📜 D606 A planning service for planning, calculation and scheduling

**Status:** ✅ decided

## Context

The roadmap put the planning and calculation workers of T2.71
([REQ-T04-08](../../03-technical/t04-plugin-runtime/requirements/req-t04-08-planning-and-calculation-workers.md)) in
`backend/shared/planning` and `backend/shared/rules`, and the scheduling engine of T2.88
([REQ-T13-07](../../03-technical/t13-maps-and-geodata/requirements/req-t13-07-scheduling-engine.md)) in
`backend/maps` and `backend/shared/planning`. `AGENT.md` says that `backend/shared/` holds no business rules, and
payroll, tax and surcharge calculations and the ranking of people for a work request are business rules; a worker
also needs an image and a lifespan, which a library does not have.
[Q22](../../07-questions/q22-where-the-planning-and-calculation-workers-run.md) asked where they run.

## Options

- **A:** a `planning` service of its own runs the planning and calculation workers and holds the scheduling core;
  the shared libraries keep only what holds no business rule.
- **B:** the workers in `backend/plugins`, the service of their epic E2.4, and the scheduling engine in
  `backend/maps`, the service of its epic E2.13.
- **C:** the roadmap as it was, with business rules in two shared libraries as an exception to `AGENT.md`.

## Choice

Option A: a `backend/planning` service runs the planning workers, the payroll, tax and surcharge calculations and the
scheduling engine.

1. **The service.** `backend/planning` is a regular service of [The back-end services](../../../technical/architecture/services.md):
   its own image, the layers of `AGENT.md`, stateless
   ([D405](d405-architecture-and-scalability.md)). Its long runs (a plan on the constraint solver) run on the durable
   workflow engine with a time limit, the best plan so far, progress and a Stop button.
2. **What it holds.** The planning workers and the calculation modules of T2.71, versioned and exact to the cent,
   and the scheduling engine of T2.88: the exclusions, the ranking by weights, the proposal with its reasons, the
   automatic mode and the re-planning.
3. **What stays shared.** `backend/shared/` keeps only what holds no business rule: the rules library that reads a
   value by the date of the fact (T2.15), which the calculation modules call, and the solver client.
4. **Maps.** `backend/maps` keeps the geography: it gives the scheduling engine its travel times and distances
   through its API (T2.34), and holds no scheduling rule.
5. **The roadmap.** T2.71 is built in `backend/planning`, `infra/compose` and `infra/helm`, and T2.88 in
   `backend/planning`; both keep their epics (E2.4 and E2.13), their prerequisites and their sprints. The tickets of
   the later phases that use planning, payroll or scheduling call this service through its API.

## Decided by

The owner of SimpleERP, 2026-12-10 ("Go for A", answering Q22).

## Consequences

- P2 builds eleven new services instead of ten; `backend/planning` is the pilot of its kind, rehearsed alone like
  the other new services.
- No business rule enters `backend/shared/`, and the conventions rule of `AGENT.md` stays without exception.
- Payroll (F9 in P7), the rounds, crews, production and deliveries of the later phases find one place for their
  plans and calculations.
- The board issues of T2.71 and T2.88 are refreshed from the phase page by `board.py sync`.

## Related

[Q22](../../07-questions/q22-where-the-planning-and-calculation-workers-run.md),
[P2 Platform core](../../00-vision/roadmap/phases/03-p2-platform-core.md),
[The back-end services](../../../technical/architecture/services.md),
[D405](d405-architecture-and-scalability.md), [REQ-T04-08](../../03-technical/t04-plugin-runtime/requirements/req-t04-08-planning-and-calculation-workers.md),
[REQ-T13-07](../../03-technical/t13-maps-and-geodata/requirements/req-t13-07-scheduling-engine.md), TC-14.

---

⬅️ [D605 The product's feature replaces the factory plugin](../f19-feature-factory/d605-the-product-feature-replaces-the-factory-plugin.md) ·
⬆️ [Up](README.md)
