🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🔧 [F2 No-code configuration](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F2-35 Document folder

# 🗃️ E-F2-35 Document folder

**Status:** ✅ specified

## Purpose

A folder of the documents workspace: a real object with a name, a parent and its own access rights, that holds
[E-F2-13 Documents](e-f02-13-document.md) and other folders.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| id | folder id (`RecordId`) | yes | generated | - | fld-21c4 | no | no |
| name | text | yes | 1 to 100 characters, trimmed, no slash; unique among the folders of the same parent | - | Supplier bills | no | no |
| parent | [E-F2-35 Document folder](e-f02-35-document-folder.md) | no | empty for a top-level folder; never itself or one of its own sub-folders | - | Accounting | no | no |
| access right: holder kind | role, user | yes, per right | one line per right (`document_folder_access`) | - | role | no | no |
| access right: holder | role or user | yes, per right | an existing role or active user | - | Accounting | no | no |
| access right: level | read, add, manage | yes, per right | `read` opens, `add` also adds and deletes own documents, `manage` also changes the folder and its rights | read | add | no | no |
| inherit rights | yes, no | yes | when yes, the parent's rights apply too | yes | yes | no | no |
| state | active, archived | yes | - | active | active | no | no |
| created by | user | yes | generated | the person | Léa Martin | yes | no |
| created at | date and time | yes | generated | now | 2026-11-02 10:00 | no | no |

The folder "Inbox" exists in every company and cannot be archived: it is where new files and restored documents go.

## Relations

Its table is [`config.document_folder`](../../../03-technical/data-model/tables/config.md#configdocument_folder).

```mermaid
erDiagram
  FOLDER ||--o{ FOLDER : contains
  FOLDER ||--o{ DOCUMENT : holds
  FOLDER ||--|{ FOLDER_ACCESS : "grants"
  ROLE ||--o{ FOLDER_ACCESS : "is granted"
```

A folder has one parent at most and any number of documents and sub-folders. The access rights are child lines of the
folder. A document is visible only to the people who have at least `read` on its folder, the administrators excepted
(they see every folder).

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : an office worker creates it, UC-F2-13
  Active --> Archived : a manager of the folder archives it when it holds no listed document, UC-F2-13
  Archived --> Active : a manager of the folder restores it, UC-F2-13
```

A folder is archived, never deleted ([BR-F2-01](../business-rules/br-f02-01-archive-never-delete.md)). A document in the
bin keeps its folder; if that folder was archived, a restore goes to Inbox
([UC-F2-37](../use-cases/07-benchmark-additions/uc-f02-37-delete-a-document-and-restore-it-from-the-bin.md)).

## Indexes and search

By name, parent and state.

## Retention

As the configuration versions: a folder is kept while the company uses it.

## Audit

Every change, the rights included: who gave which level to whom.

## Import and export

CSV, with the tree as the path of each folder.

## Used by

- [UC-F2-13 Manage documents in a
  workspace](../use-cases/07-benchmark-additions/uc-f02-13-manage-documents-in-a-workspace.md)
- [UC-F2-36 Add and open a file](../use-cases/07-benchmark-additions/uc-f02-36-add-and-open-a-file.md)

## Open questions

None.

---

⬅️ [E-F2-34 Cleaning rule](e-f02-34-cleaning-rule.md) · ⬆️ [Up](page-2.md) ·
➡️ [E-F2-36 File setting](e-f02-36-file-setting.md)
