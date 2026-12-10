🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) ›
🚀 [T9 Install, backups and updates](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-T09-04 Namespace access grant

# 🗃️ E-T09-04 Namespace access grant

**Status:** ✅ specified

## Purpose

A read-only grant.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| namespace, grantee, expires | records | yes | REQ-T09-07 | - | acme, devops-agent, 1 h | no | no |

The main fields only; the rest is generated from the code (D406).

## Relations

Its table is [`platform.namespace_access_grant`](../../data-model/tables/platform.md#platformnamespace_access_grant).

- **Refers to:** [E-T02-03 Service account](../../t02-identity-and-access/data/e-t02-03-service-account.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : REQ-T09-07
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

- [T9 requirements](../requirements/README.md)

## Open questions

None.

---

⬅️ [E-T09-03 Upgrade run](e-t09-03-upgrade-run.md) · ⬆️ [Up](README.md)
