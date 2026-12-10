🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🍽️ [SC06 Restaurant and hospitality](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC06-10 Housekeeping task

# 🗃️ E-SC06-10 Housekeeping task

**Status:** ✅ specified

## Purpose

A cleaning or check of a room.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| room, date | records | yes | - | - | 214, 11 Nov | no | no |
| kind, state | clean, inspect | yes | - | - | done | no | no |

## Relations

Its table is [`sc06.housekeeping_task`](../../../03-technical/data-model/tables/sc06.md#sc06housekeeping_task).

- **Refers to:** [E-SC06-06 Hotel room](e-sc06-06-hotel-room.md)

## Lifecycle

```mermaid
stateDiagram-v2
  state "To do" as ToDo
  [*] --> ToDo : a room to clean or to inspect, UC-SC06-10
  ToDo --> Done : UC-SC06-10
```

Cleaning and inspecting are two kinds of task, not two states: the inspection of a room follows its cleaning.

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

- [UC-SC06-10](../use-cases/04-stay-and-folio/uc-sc06-10-run-housekeeping.md)

## Open questions

None.

---

⬅️ [E-SC06-09 Folio](e-sc06-09-folio.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC06-11 Tourist tax line](e-sc06-11-tourist-tax-line.md)
