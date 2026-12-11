🏠 [Specs](../../README.md) › 🧩 [Functional capabilities](../README.md) › 🔧 [No-code configuration](README.md) ›
🔑 Permissions

# 🔑 Permissions

**Status:** ✅ specified

## Persona × action matrix

| Action | U07 Administrator | Configurator (U02, U16, U13, U12) | Every user |
|---|---|---|---|
| Custom fields, statuses, forms, record types (UC-F2-01 to 04) | yes | on record types their roles see | no |
| Personal list views (UC-F2-03) | yes | yes | yes |
| Document and email templates (UC-F2-05, 06) | yes | yes | no |
| Sender address (UC-F2-06) | yes | no | no |
| Rules and workflows (UC-F2-07, 08) | yes | yes, within their own rights | no |
| Publish (UC-F2-09) | yes | their own drafts | no |
| Roll back (UC-F2-10) | yes | no | no |
| Export a pack (UC-F2-11) | yes | yes | no |
| Import, publish to the store (UC-F2-11) | yes | no | no |
| Request types (UC-F2-30) | yes | on record types their roles see | no |
| Add and open files, in the folders they have the right on (UC-F2-36) | yes | yes | yes, within the folder's access right |
| Delete and restore their own documents (UC-F2-37) | yes | yes | yes, the owner only |
| Delete and restore any document, erase from the Bin (UC-F2-37) | yes | no | no |
| File limits, virus scan, storage used (UC-F2-38) | yes | no | no |

## Record rules

Configurators act only on the record types their other roles can see
([D96](../../06-decisions/f02-no-code-configuration/d96-configurator-role.md)); rule and workflow accounts never exceed
their author (BR-F2-12).

A document kept by law (a "kept until" date in the future) cannot be deleted by anyone, administrators included
([BR-F2-35](business-rules/br-f02-35-a-deleted-document-stays-30-days-in-the-bin.md)). A folder's access rights
([E-F2-35](data/e-f02-35-document-folder.md)) decide who reads, adds and manages.

## Open questions

None.

---

⬅️ [Screens](screens/README.md) · ⬆️ [Up](README.md) · ➡️ [Notifications](notifications.md)
