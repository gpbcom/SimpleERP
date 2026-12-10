🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 🧰 [F14 Plugin store](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F14-03 Plugin version

# 🗃️ E-F14-03 Plugin version

**Status:** ✅ specified

## Purpose

A submitted version.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| plugin, version, compatibility | records | yes | BR-F14-03 | - | Gate Booking, 2.3, 3.x | no | no |
| checks, review, signature | states | yes | BR-F14-06, BR-F14-07 | - | passed, approved, signed | no | no |

## Relations

Its table is [`store.plugin_version`](../../../03-technical/data-model/tables/store.md#storeplugin_version).

- **Refers to:** [E-F14-01 Store listing](e-f14-01-store-listing.md)
- **Referred to by:** [E-F14-02 Plugin installation](e-f14-02-plugin-installation.md),
  [E-F14-16 Maintainer transfer](e-f14-16-maintainer-transfer.md),
  [E-F14-07 Plugin check report](e-f14-07-plugin-check-report.md),
  [E-F14-21 Plugin security review](e-f14-21-plugin-security-review.md), [E-F14-17 Rollout](e-f14-17-rollout.md),
  [E-F14-22 Test instance](e-f14-22-test-instance.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> New : UC-F14-08
  New --> Submitted : the publisher submits it, UC-F14-08
  Submitted --> Approved : the store operator approves it and it no longer changes, UC-F14-10
  Approved --> Signed : SimpleERP signs it, BR-F14-07
  Signed --> Published : it is offered in the store, UC-F14-10
  Published --> Running : a company installs it, UC-F14-03
```

## Indexes and search

By number, date, partner.

## Retention

Kept for the period of its kind of record in the country pack (D293), or else its kind's default in the
[retention schedule](../../../05-non-functional/data-retention.md).

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-F14-03](../use-cases/01-find-and-install/uc-f14-03-update-with-compatibility-checks.md)
- [UC-F14-08](../use-cases/03-publish/uc-f14-08-submit-a-plugin.md)
- [UC-F14-09](../use-cases/03-publish/uc-f14-09-pass-automated-checks.md)
- [UC-F14-10](../use-cases/03-publish/uc-f14-10-pass-the-security-review-and-sign.md)
- [UC-F14-11](../use-cases/03-publish/uc-f14-11-publish-versions-and-release-notes.md)

## Open questions

None.

---

⬅️ [E-F14-02 Plugin installation](e-f14-02-plugin-installation.md) · ⬆️ [Up](README.md) ·
➡️ [E-F14-04 Plugin price plan](e-f14-04-plugin-price-plan.md)
