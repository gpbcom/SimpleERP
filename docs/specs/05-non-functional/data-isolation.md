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

- **One database, one bucket and one vector collection per company**
  ([REQ-T01-01](../03-technical/t01-companies-and-data-isolation/requirements/req-t01-01-company-stores.md)). Test: a
  query of one company never returns a row of another.
- **The company context at every layer:** refused at the gateway when missing, checked in each service and in storage,
  with row-level security as a second guard
  ([REQ-T01-02](../03-technical/t01-companies-and-data-isolation/requirements/req-t01-02-company-context-everywhere.md)).
- **Files:** the address of a file is in the bucket of its company, and the database refuses an address in any other
  bucket; the plugin packages that companies share are in a shared bucket
  ([D597](../06-decisions/technical/d597-files-in-the-company-s-s3-bucket.md)).
- **A provider's session is shown to the client and audited**
  ([REQ-T01-03](../03-technical/t01-companies-and-data-isolation/requirements/req-t01-03-provider-access-visible.md),
  [D90](../06-decisions/f01-administration/d90-provider-sees-everything.md)).
- **Health data (SC09)** runs on the certified profile only, in a dedicated namespace
  ([REQ-T01-04](../03-technical/t01-companies-and-data-isolation/requirements/req-t01-04-dedicated-plans.md)).
- **Copies and scenario overlays** are isolated from live data and from each other
  ([REQ-T01-05](../03-technical/t01-companies-and-data-isolation/requirements/req-t01-05-copies-and-overlays.md)).
- **Export and erasure of one company** leave the others untouched
  ([REQ-T01-07](../03-technical/t01-companies-and-data-isolation/requirements/req-t01-07-company-export-and-deletion.md));
  the analytics store keeps companies apart and is reached by erasure
  ([REQ-T01-08](../03-technical/t01-companies-and-data-isolation/requirements/req-t01-08-analytics-store-isolated.md)).
- **Caches and logs** are keyed or tagged per company, the company as an opaque id
  ([Observability](observability.md)).
- **Test:** the isolation tests of each service and the overlay leak tests, at each release
  ([D426](../06-decisions/technical/d426-testing-strategy.md)).

## Country pack

The legal values this page relies on, from the France country pack (D293):

- [CR-FR-051 Access and erasure requests](../10-country-packs/france/data-protection/cr-fr-051-access-and-erasure.md)

## Open questions

None.

---

⬅️ [Installation](installation.md) · ⬆️ [Up](README.md) · ➡️ [Security](security.md)
