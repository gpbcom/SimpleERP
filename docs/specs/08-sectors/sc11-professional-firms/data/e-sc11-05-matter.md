🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › ⚖️ [SC11 Professional firms](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC11-05 Matter

# 🗃️ E-SC11-05 Matter

**Status:** ✅ specified

## Purpose

A client matter.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| reference, client, team | records | yes | BR-SC11-06 | auto | M-221, Acme, 3 | no | no |
| walled | yes, no | yes | - | no | yes | no | no |
| state | open, closed | yes | - | open | open | no | no |

## Relations

Its table is [`sc11.matter`](../../../03-technical/data-model/tables/sc11.md#sc11matter).

- **Refers to:**
  [E-F6-01 Customer record](../../../02-functional/f06-customers-and-sales/data/e-f06-01-customer-record.md),
  [E-F1-03 User](../../../02-functional/f01-administration/data/e-f01-03-user.md) (optional)
- **Lists it holds:** team member
- **Referred to by:** [E-SC11-13 Access wall](e-sc11-13-access-wall.md),
  [E-SC11-03 Conflict check](e-sc11-03-conflict-check.md), [E-SC11-09 Deadline](e-sc11-09-deadline.md),
  [E-SC11-16 Deed](e-sc11-16-deed.md), [E-SC11-04 Engagement letter](e-sc11-04-engagement-letter.md),
  [E-SC11-06 Time entry](e-sc11-06-time-entry.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Open : UC-SC11-04
  Open --> Closed : BR-SC11-06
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

- [UC-SC11-04](../use-cases/02-matters-and-documents/uc-sc11-04-open-and-organise-matters.md)
- [UC-SC11-13](../use-cases/02-matters-and-documents/uc-sc11-13-run-architects-and-engineers-projects-by-phase.md)
- [UC-SC11-20](../use-cases/02-matters-and-documents/uc-sc11-20-ask-the-assistant-about-a-matter.md)

## Open questions

None.

---

⬅️ [E-SC11-04 Engagement letter](e-sc11-04-engagement-letter.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC11-06 Time entry](e-sc11-06-time-entry.md)
