🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 🎙️ [F4 Meetings](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F4-11 Appointment type

# 🗃️ E-F4-11 Appointment type

**Status:** ✅ specified

## Purpose

What customers can book.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| name | text | yes | - | - | Boiler visit | no | no |
| with | people or resources | yes | BR-F4-23 | - | Technicians | no | no |
| duration, notice | minutes, hours | yes | - | 60, 24 | 90, 48 | no | no |
| payment | none, deposit, full | yes | - | none | deposit | no | no |

## Relations

Its table is
[`meetings.appointment_type`](../../../03-technical/data-model/tables/meetings.md#meetingsappointment_type).

- **Refers to:**
  [E-F2-17 Bookable resource setting](../../f02-no-code-configuration/data/e-f02-17-bookable-resource-setting.md)
  (optional)
- **Referred to by:**
  [E-SC17-06 Gift voucher](../../../08-sectors/sc17-beauty-and-wellness/data/e-sc17-06-gift-voucher.md),
  [E-SC17-02 Salon booking](../../../08-sectors/sc17-beauty-and-wellness/data/e-sc17-02-salon-booking.md),
  [E-SC17-04 Session package](../../../08-sectors/sc17-beauty-and-wellness/data/e-sc17-04-session-package.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : BR-F4-23
```

## Indexes and search

By name, date, owner.

## Retention

Kept for the period of its kind of record in the country pack (D293), or else its kind's default in the
[retention schedule](../../../05-non-functional/data-retention.md).

## Audit

Every change.

## Import and export

CSV.

## Used by

- [UC-F4-18](../use-cases/10-benchmark-additions/uc-f04-18-let-customers-book-appointments.md)

## Open questions

None.

---

⬅️ [E-F4-10 Chat channel](e-f04-10-chat-channel.md) · ⬆️ [Up](README.md) ·
➡️ [E-F4-12 Call route](e-f04-12-call-route.md)
