🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🛟 [F20 Hosted support assistant (hosted edition)](../README.md) › 📏 [Business rules](README.md) ›
📏 BR-F20-17 Service credits for missed targets

# 📏 BR-F20-17 Service credits for missed targets

**Status:** ✅ specified

## Statement

When the hosted offer's published promises are missed in a month (availability of 99.5 % a month, or the human answer
times of BR-F20-11), the
customer receives a service credit on the next invoice as a credit note: 10 % of the month's hosted fee per
missed target, up to 50 %. Availability is measured over the month, without the planned maintenance of
BR-F20-14 (Sunday 2:00 to 6:00 Paris time, announced 7 days ahead). A self-hosted company has no such promise.

## Why

Targets with no consequence mean nothing (D477).

## Examples

| Case | Result |
|---|---|
| Availability 99.4 % against the 99.5 % promise | passes: 10 % credit |
| 4 hours of planned maintenance on a Sunday, announced 7 days ahead | not counted: availability stays at 100 % for it |
| Urgent request answered in 2 hours against 1 hour | passes: 10 % credit |
| Three targets missed in March | passes: 30 % credit |
| Six targets missed | passes: capped at 50 % |

## Applies to

- [UC-F20-24 Credit missed service-level targets](../use-cases/06-after-an-incident/uc-f20-24-credit-missed-service-level-targets.md)
- [UC-F20-19 See the hosted offer and its
  times](../use-cases/04-govern-the-assistant/uc-f20-19-choose-a-support-plan-and-see-its-times.md)

## Exceptions

Planned maintenance announced by BR-F20-14 and outages caused by the customer are not counted.

## Configurable

No.

## Open questions

None.

---

⬅️ [BR-F20-16 Written report after a major incident](br-f20-16-written-report-after-a-major-incident.md) ·
⬆️ [Up](README.md) · ➡️ [BR-F20-18 Support in French or English](br-f20-18-support-in-french-or-english.md)
