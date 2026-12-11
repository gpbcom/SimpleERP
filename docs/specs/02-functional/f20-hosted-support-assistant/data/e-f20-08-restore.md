🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🛟 [F20 Hosted support assistant (hosted edition)](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F20-08 Restore

# 🗃️ E-F20-08 Restore

**Status:** ✅ specified

## Purpose

A data restore.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| company, backup, target, approved by | records | yes | BR-F20-04 | - | Acme, 02:00 backup, copy, maintainer M | no | no |

## Relations

Its table is
[`support_assistant.restore`](../../../03-technical/data-model/tables/support-assistant.md#support_assistantrestore).

- **Refers to:** [E-F1-03 User](../../f01-administration/data/e-f01-03-user.md),
  [E-T09-02 Restore point](../../../03-technical/t09-install-backups-and-updates/data/e-t09-02-restore-point.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : BR-F20-04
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

- [UC-F20-13](../use-cases/02-diagnose-and-fix/uc-f20-13-restore-data-from-a-backup.md)

## Open questions

None.

---

⬅️ [E-F20-07 Service incident](e-f20-07-service-incident.md) · ⬆️ [Up](README.md) ·
➡️ [E-F20-09 Breach record](e-f20-09-breach-record.md)
