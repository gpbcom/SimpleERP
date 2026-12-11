🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🏗️ [SC01 Construction](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC01-10 Acceptance record

# 🗃️ E-SC01-10 Acceptance record

**Status:** ✅ specified

## Purpose

The acceptance of the works.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| site, date | site, date | yes | BR-SC01-10 | - | S-14, 12 Dec | no | no |
| reservations | list, photos, state | no | - | - | 3, 1 lifted | no | no |
| signatures | customer, company | yes | - | - | both | yes | no |

## Relations

Its table is [`sc01.acceptance_record`](../../../03-technical/data-model/tables/sc01.md#sc01acceptance_record).

- **Refers to:** [E-F9-18 Project](../../../02-functional/f09-hr-and-projects/data/e-f09-18-project-and-task.md)
- **Lists it holds:** photo, reservation
- **Referred to by:** [E-SC01-13 As-built file](e-sc01-13-as-built-file.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Recorded : UC-SC01-10
```

## Indexes and search

By number, date, partner.

## Retention

Ten years after acceptance at least, the length of the warranties:
[CR-FR-090 Builders' warranties and acceptance](../../../10-country-packs/france/construction/cr-fr-090-builders-warranties.md).

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-SC01-10](../use-cases/05-hand-over-and-follow-up/uc-sc01-10-accept-the-works-with-reservations-and-lift-them.md)

## Open questions

None.

---

⬅️ [E-SC01-09 Works declaration](e-sc01-09-works-declaration.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC01-11 Warranty](e-sc01-11-warranty.md)
