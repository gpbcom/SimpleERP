🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🛟 [F20 Hosted support assistant (hosted edition)](../README.md) › 📏 [Business rules](README.md) ›
📏 BR-F20-14 Maintenance announced ahead

# 📏 BR-F20-14 Maintenance announced ahead

**Status:** ✅ specified

## Statement

Planned maintenance that may interrupt a customer's service is announced at least 7 days ahead with its window, expected
effect and contact, and runs only on Sunday from 2:00 to 6:00, Paris time. Planned maintenance is not counted in the
month's availability ([D599](../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md),
point 10). Urgent security maintenance is not planned maintenance: it follows the incident rules and is counted.

## Why

Customers plan around interruptions (D477). One fixed window, Sunday 2:00 to 6:00 Paris time, lets every customer
know when the service may stop, and the 99.5 % monthly availability promise leaves it out of the count.

## Examples

| Case | Result |
|---|---|
| Maintenance on Sunday 2026-11-22 from 2:00 to 4:00 announced on 2026-11-14 | passes: announced 8 days ahead, inside the window, not counted |
| Maintenance on Tuesday 2026-11-24 at 22:00 | fails: refused, outside the Sunday window |
| Maintenance on Sunday 2026-11-22 announced on 2026-11-18 | fails: refused, 4 days ahead |
| Security patch needed at once | passes: announced as urgent, status page open, downtime counted |

## Applies to

- [UC-F20-21 Announce planned maintenance](../use-cases/05-maintenance-and-releases/uc-f20-21-announce-planned-maintenance.md)

## Exceptions

Urgent security fixes follow the incident rules.

## Configurable

No: the 7 days and the Sunday window are the published promise of the hosted offer
([E-F20-12 Hosted offer](../data/e-f20-12-support-plan.md)).

## Open questions

None.

---

⬅️ [BR-F20-13 Health data out of the models' reach](br-f20-13-health-data-out-of-reach.md) · ⬆️ [Up](README.md) ·
➡️ [BR-F20-15 Release notes before each upgrade](br-f20-15-release-notes-before-each-upgrade.md)
