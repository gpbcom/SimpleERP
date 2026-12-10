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

⬜ The rest is to be specified.

## Open questions

⬜ To be specified.

---

⬅️ [Performance](performance.md) · ⬆️ [Up](README.md) · ➡️ [Availability](availability.md)
