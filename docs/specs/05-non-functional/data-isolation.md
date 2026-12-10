🏠 [Specs](../README.md) › 📏 [Non-functional requirements](README.md) › 🧱 Data isolation

# 🧱 Data isolation

**Status:** ✅ specified

## Requirement

Each company has its own database. A fault cannot show one company's data to another, and each company is backed
up, restored, moved or deleted on its own, which a GDPR erasure request needs. See
[D19](../06-decisions/foundations/d19-one-database-per-company.md).

## Measures

In the databases, the rules of [Isolation](../03-technical/data-model/README.md#isolation)
([D596](../06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md)).

⬜ The rest is to be specified.

## Country pack

The legal values this page relies on, from the France country pack (D293):

- [CR-FR-051 Access and erasure requests](../10-country-packs/france/data-protection/cr-fr-051-access-and-erasure.md)

## Open questions

⬜ To be specified.

---

⬅️ [Installation](installation.md) · ⬆️ [Up](README.md) · ➡️ [Security](security.md)
