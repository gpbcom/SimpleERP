🏠 [Specs](../../README.md) › 🧩 [Functional capabilities](../README.md) › 🔧 [No-code configuration](README.md) ›
🔔 Notifications

# 🔔 Notifications

**Status:** ✅ specified

## Notifications

| Event | To | Source |
|---|---|---|
| Configuration published | the administrators, with a summary | D131 |
| A rule or workflow failed, a loop stopped, an AI step out of format | its author and the administrators | D137 |
| A workflow's approval or form | its person, then their manager on escalation | D137 |
| Weekly digest: automation health, unused configuration | configurators | D137 |
| A new record type available | the users of the roles ticked | UC-F2-04 |
| A pack imported | the configurators | UC-F2-11 |
| A rule paused because its author lost a right | its author | BR-F2-12 |
| An infected file, or a scan that failed | the administrators | UC-F2-36, BR-F2-34 |
| A deleted document will be erased in 3 days | its owner | UC-F2-37 |
| An erasure of the Bin that failed three times | the administrators | UC-F2-37 |
| Storage at 80 % and 100 % of the amount included (hosted edition) | the administrators | UC-F2-38, D599 |

## Channels

In-app and email, each user can turn emails off per kind
([D92](../../06-decisions/f01-administration/d92-notification-channels.md)).

## Open questions

None.

---

⬅️ [Permissions](permissions.md) · ⬆️ [Up](README.md) · ➡️ [Reports](reports.md)
