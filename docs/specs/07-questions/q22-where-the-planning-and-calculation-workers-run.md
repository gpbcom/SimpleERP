🏠 [Specs](../README.md) › ❓ [Questions](README.md) › ❓ Q22 Where the planning and calculation workers run

# ❓ Q22 Where the planning and calculation workers run

**Status:** ✅ answered

## Question

In which service do the planning workers, the payroll, tax and surcharge calculations of
[REQ-T04-08](../03-technical/t04-plugin-runtime/requirements/req-t04-08-planning-and-calculation-workers.md) and the
scheduling engine of [REQ-T13-07](../03-technical/t13-maps-and-geodata/requirements/req-t13-07-scheduling-engine.md)
run, since the roadmap puts them in `backend/shared/planning` and `backend/shared/rules`?

## Why it matters

The roadmap's tickets T2.71 (planning and calculation workers) and T2.88 (scheduling engine) of
[P2](../00-vision/roadmap/phases/03-p2-platform-core.md) name only shared libraries and Helm, with no service.
`AGENT.md` says that `backend/shared/` holds no business rules, and payroll, tax and surcharge calculations and the
ranking of people for a work request are business rules. A worker is also a runnable that needs an image and a
lifespan, which a library does not have. T2.71 and T2.88 cannot be planned until the answer is known
([The back-end services](../../technical/architecture/services.md)).

## Options

- **A (proposed):** a `planning` service of its own runs the planning and calculation workers on the durable workflow
  engine; the scheduling core goes with it, and `maps` calls it for travel times. The shared libraries keep only what
  holds no business rule: the rules library read by the date of the fact, and the solver client.
- **B:** the workers run in `backend/plugins`, the service of their epic E2.4, and the scheduling engine in
  `backend/maps`, the service of its epic E2.13.
- **C:** keep the roadmap as it is, and allow business rules in these two shared libraries as an exception to
  `AGENT.md`.

## Owner

The owner of SimpleERP.

## Answer

The owner, 2026-12-10: option A, a `backend/planning` service runs the planning workers, the calculations and
the scheduling engine; the shared libraries keep only what holds no business rule
([D606](../06-decisions/technical/d606-a-planning-service-for-planning-calculation-and-scheduling.md)).

---

⬅️ [Q21 A factory feature the product takes up](q21-a-factory-feature-the-product-takes-up.md) · ⬆️ [Up](README.md)
