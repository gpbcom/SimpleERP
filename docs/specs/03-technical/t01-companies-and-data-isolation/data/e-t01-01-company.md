🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) ›
🏢 [T1 Companies and data isolation](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-T01-01 Company

# 🗃️ E-T01-01 Company

**Status:** ✅ specified

## Purpose

A company served by SimpleERP.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| id, name, country, plan, placement | records | yes | REQ-T01-01 | - | C-12, Acme, FR, business, shared | no | no |

The main fields only; the rest is generated from the code (D406).

## Relations

Its table is [`platform.company`](../../data-model/tables/platform.md#platformcompany).

- **Referred to by:**
  [E-F8-11 Consolidation group](../../../02-functional/f08-accounting/data/e-f08-11-consolidation-group.md),
  [E-F8-45 Sharing consent](../../../02-functional/f08-accounting/data/e-f08-45-sharing-consent.md),
  [E-F1-22 Record of processing activities](../../../02-functional/f01-administration/data/e-f01-22-record-of-processing-activities.md),
  [E-F1-25 Sharing rule](../../../02-functional/f01-administration/data/e-f01-25-sharing-rule.md),
  [E-F22-05 Hosted quota](../../../02-functional/f22-unified-cost-management/data/e-f22-05-hosted-quota.md),
  [E-F22-17 Re-billing rule](../../../02-functional/f22-unified-cost-management/data/e-f22-17-re-billing-rule.md),
  [E-F15-17 Funding round](../../../02-functional/f15-legal-assistant/data/e-f15-17-funding-round.md),
  [E-F15-20 IP right](../../../02-functional/f15-legal-assistant/data/e-f15-20-ip-right.md),
  [E-F21-12 Provider set-up](../../../02-functional/f21-onboarding-and-modules/data/e-f21-12-provider-set-up.md),
  [E-F1-12 Provider session](../../../02-functional/f01-administration/data/e-f01-12-provider-session.md),
  [E-F14-02 Plugin installation](../../../02-functional/f14-plugin-store/data/e-f14-02-plugin-installation.md),
  [E-F14-10 Private store](../../../02-functional/f14-plugin-store/data/e-f14-10-private-store.md) and 1 others, shown
  on the [interactive page](../../data-model/data-model.html)

The same item as [E-F1-01 Company](../../../02-functional/f01-administration/data/e-f01-01-company.md)
([D516](../../../06-decisions/foundations/d516-naming-rules-and-the-seven-classes-of-names.md), rule 4).

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : REQ-T01-01
```

## Indexes and search

By company and id.

## Retention

Kept for the period of its kind of record in the country pack (D293), or else its kind's default in the
[retention schedule](../../../05-non-functional/data-retention.md).

## Audit

Every change (T3).

## Import and export

With the company's export (T1).

## Used by

- [T1 requirements](../requirements/README.md)

## Open questions

None.

---

⬆️ [Up](README.md) · ➡️ [E-T01-02 Company stores](e-t01-02-company-stores.md)
