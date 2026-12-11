🏠 [Specs](../README.md) › 📏 [Non-functional requirements](README.md) › 📈 Scalability

# 📈 Scalability

**Status:** ✅ specified

## Requirement

SimpleERP is built for small and medium companies, but sets no size limit: nothing in its design may stop a larger
company from using it. See [D20](../06-decisions/foundations/d20-no-size-limit.md). The first version must reach, for
one company on one install:

- 250 users working at once;
- a million documents over ten years;
- 95 % of screens answering within 1 second. See [D25](../06-decisions/foundations/d25-first-version-targets.md).

## Measures

For the data, the rules of [Speed and scale](../03-technical/data-model/README.md#speed-and-scale)
([D596](../06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md)).

- **Reference sizes:** 250 users at once and a million documents over ten years for one company on one install; the
  three reference sizes of the performance tests, the laptop profile included
  ([D408](../06-decisions/technical/d408-performance-and-profiles.md), [Performance](performance.md)).
- **Lists never load everything:** paged on the server, the first page within 1 second whatever the size.
- **No size limit in the design** ([D20](../06-decisions/foundations/d20-no-size-limit.md)): a company that needs more
  gets a dedicated namespace or cluster
  ([REQ-T01-04](../03-technical/t01-companies-and-data-isolation/requirements/req-t01-04-dedicated-plans.md)), and many
  companies share one cluster, each with its own database ([Data isolation](data-isolation.md)).
- **Reference sizes and services:** about 29 back-end services by business domain, each listed in
  [The back-end services](../../technical/architecture/services.md), and three reference sizes
  ([D405](../06-decisions/technical/d405-architecture-and-scalability.md)).
- **Read models** with an optional columnar store, and a shared cache keyed per company
  ([D408](../06-decisions/technical/d408-performance-and-profiles.md)).
- **Test:** the k6 load tests of [Performance](performance.md), at each release, on seeded data of the three sizes
  ([D426](../06-decisions/technical/d426-testing-strategy.md)).

## Open questions

None.

---

⬅️ [Performance](performance.md) · ⬆️ [Up](README.md) · ➡️ [Availability](availability.md)
