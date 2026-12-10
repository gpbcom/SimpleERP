🏠 [Specs](../README.md) › 📏 [Non-functional requirements](README.md) › 🟢 Availability

# 🟢 Availability

**Status:** ✅ specified

## Requirement

- Field tasks (today's schedule, time and intervention records) work offline on the phone and sync when the network is
  back. See [D38](../06-decisions/ux/d38-offline-field-tasks.md).

## Hosted edition

**99.5 % available each month**
([D599](../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point 10), about 3 hours 36
minutes of unplanned stop in a 30-day month.

- **Planned maintenance** is on Sunday from 2:00 to 6:00, Paris time, announced 7 days before, and is not counted.
- **A self-hosted company has no promise**, only the tools to measure its own availability: the service level
  objectives, the status of each service and the alerts of [Observability](observability.md).

## Measures

- **Availability** is the share of minutes of the month in which the sign-in, a read and a write of one test company
  answer, measured every minute from outside the cluster; its service level objective and its error budget are those of
  [Observability](observability.md) ([D416](../06-decisions/technical/d416-observability-design.md)).
- **Recovery:** at most 15 minutes of data lost (RPO) and recovery within 4 hours (RTO), tested every month
  ([D422](../06-decisions/technical/d422-backups-and-recovery.md),
  [REQ-T09-04](../03-technical/t09-install-backups-and-updates/requirements/req-t09-04-backups-targets.md)).
- **Updates** never block: a migration expands first and contracts later, and an upgrade that fails is rolled back
  ([Updates](updates.md),
  [REQ-T09-05](../03-technical/t09-install-backups-and-updates/requirements/req-t09-05-safe-upgrades.md)).
- **Offline:** the field tasks of the phone keep working without a network and synchronise afterwards
  ([D38](../06-decisions/ux/d38-offline-field-tasks.md)).
- **Customers see it:** the public status page and each company's own service health
  ([UC-F20-10](../02-functional/f20-hosted-support-assistant/use-cases/03-incidents/uc-f20-10-handle-a-wide-incident-with-a-status-page.md)).
- **Test:** failure tests in staging at each release ([D426](../06-decisions/technical/d426-testing-strategy.md)).

## Open questions

None.

---

⬅️ [Scalability](scalability.md) · ⬆️ [Up](README.md) · ➡️ [Backups](backups.md)
