🏠 [Specs](../README.md) › 📏 [Non-functional requirements](README.md) › 🔄 Updates

# 🔄 Updates

**Status:** ✅ specified

## Requirement

- An update may stop the service for a few minutes. See [D24](../06-decisions/foundations/d24-backups-and-updates.md).

## Measures

- **Release train** ([D423](../06-decisions/technical/d423-release-train-and-lts.md)): semantic versions; a minor
  version every month; a long-term support (LTS) version every year, supported 24 months; packs and plugins versioned
  apart.
- **Upgrades** are supported from any version of the last 12 months.
- **Migrations never block:** each follows expand, then contract. The old and the new version run against the same
  database during the update, so that nothing waits for a long migration.
- **An upgrade runs on a copy first and rolls back by itself on failure**
  ([REQ-T09-05](../03-technical/t09-install-backups-and-updates/requirements/req-t09-05-safe-upgrades.md)).
- **Stop:** an update may stop the service for a few minutes at most
  ([D24](../06-decisions/foundations/d24-backups-and-updates.md)); in the hosted edition it is done in the
  maintenance window of [Availability](availability.md) when it stops anything.
- **Checked by:** the upgrade tests of each release, from the oldest supported version and from the last LTS, on seeded
  data ([D426](../06-decisions/technical/d426-testing-strategy.md)).

## Open questions

None.

---

⬅️ [Backups](backups.md) · ⬆️ [Up](README.md) · ➡️ [Installation](installation.md)
