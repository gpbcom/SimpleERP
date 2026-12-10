🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🩺 [SC09 Health practices](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC09-01 Appointment

# 🗃️ E-SC09-01 Appointment

**Status:** ✅ specified

## Purpose

A patient's appointment: a booking of the shared booking engine
([E-F2-18 Resource booking](../../../02-functional/f02-no-code-configuration/data/e-f02-18-resource-booking.md)) on a
practitioner and a room, with what health practices add: the reason and the patient.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| patient, practitioner, slot | records | yes | - | - | J. Martin, Dr B., Mon 09:00 | yes | no |
| kind, place | in person or video, room | yes | - | in person | room 2 | no | no |
| state | booked, confirmed, done, no-show, cancelled | yes | - | booked | done | no | no |

## Relations

Its table is [`config.resource_booking`](../../../03-technical/data-model/tables/config.md#configresource_booking).

- **Refers to:**
  [E-F2-17 Bookable resource setting](../../../02-functional/f02-no-code-configuration/data/e-f02-17-bookable-resource-setting.md)
  (optional), [E-F2-05 Record type](../../../02-functional/f02-no-code-configuration/data/e-f02-05-record-type.md)
  (optional), [E-F1-03 User](../../../02-functional/f01-administration/data/e-f01-03-user.md) (optional),
  [E-F5-18 Contact](../../../02-functional/f05-social-media/data/e-f05-18-contact.md) (optional)
- **Lists it holds:** resource
- **Referred to by:** [E-SC01-03 Site phase](../../sc01-construction/data/e-sc01-03-site-phase.md),
  [E-SC17-02 Salon booking](../../sc17-beauty-and-wellness/data/e-sc17-02-salon-booking.md),
  [E-SC18-13 Court booking](../../sc18-sports-and-fitness/data/e-sc18-13-court-booking.md),
  [E-SC20-09 Hall booking](../../sc20-public-bodies/data/e-sc20-09-hall-booking.md)

## Lifecycle

```mermaid
stateDiagram-v2
  state "No-show" as NoShow
  [*] --> Booked : UC-SC09-01
  Booked --> Confirmed : UC-SC09-01
  Confirmed --> Done : UC-SC09-11
  Confirmed --> NoShow : UC-SC09-01
  Booked --> Cancelled : UC-SC09-02
  Confirmed --> Cancelled : UC-SC09-02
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

- [UC-SC09-01](../use-cases/01-appointments/uc-sc09-01-book-appointments-online-and-at-the-desk.md)
- [UC-SC09-02](../use-cases/01-appointments/uc-sc09-02-remind-patients-and-handle-no-shows.md)
- [UC-SC09-11](../use-cases/04-health-exchanges/uc-sc09-11-teleconsult.md)
- [UC-SC09-12](../use-cases/05-practice-organisation/uc-sc09-12-manage-schedules-rooms-and-equipment.md)
- [UC-SC09-20](../use-cases/01-appointments/uc-sc09-20-ask-the-assistant-about-the-practice.md)

## Open questions

None.

---

⬆️ [Up](README.md) · ➡️ [E-SC09-02 Patient](e-sc09-02-patient.md)
