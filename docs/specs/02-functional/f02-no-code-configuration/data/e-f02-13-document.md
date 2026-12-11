🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🔧 [F2 No-code configuration](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F2-13 Document

# 🗃️ E-F2-13 Document

**Status:** ✅ specified

## Purpose

A file in the documents workspace, with its place, its state and its scan. The file itself is in the object-storage
bucket of the company, and this row is the only description of it
([D597](../../../06-decisions/technical/d597-files-in-the-company-s-s3-bucket.md)). A deleted document is the same row
with "deleted at" filled: the bin is not a second entity.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| id | document id (`RecordId`) | yes | generated | - | doc-8f3a | no | no |
| name | text | yes | 1 to 255 characters, trimmed, no slash | the file's name | Lemoine bill 2026-118.pdf | no | no |
| folder | [E-F2-35 Document folder](e-f02-35-document-folder.md) | yes | an active folder the person may add to | Inbox | Supplier bills | no | no |
| tags | list of text | no | each 1 to 40 characters | - | To pay | no | no |
| linked record | record | no | a record the person may see | - | Bill 2026-118 | no | no |
| state | to sort, to validate, done | yes | - | to sort | done | no | no |
| s3_url | text, address in the company's bucket | no | empty until the file has passed its scan, then filled together with size and hash ([BR-F2-34](../business-rules/br-f02-34-no-file-is-opened-before-it-is-scanned.md)); its bucket is the company's own ([E-T01-02](../../../03-technical/t01-companies-and-data-isolation/data/e-t01-02-company-stores.md)); never shown | - | s3://acme/documents/doc-8f3a | no | no |
| size | whole number of bytes | no | filled with `s3_url`; at most the company's limit ([E-F2-36](e-f02-36-file-setting.md)) | - | 41,943,040 | no | no |
| hash | text, SHA-256 in hexadecimal | no | 64 characters, filled with `s3_url` | - | 9f86d081884c7d65... | no | no |
| media type | text | no | a media type, filled with `s3_url` | - | application/pdf | no | no |
| scan result | none, queued, scanning, clean, infected, failed, skipped | yes | `none` until the file is received; `skipped` only when the scan is off | none | clean | no | no |
| owner | user ([E-F1-03 User](../../f01-administration/data/e-f01-03-user.md)) | yes | an active user of the company | the person who added it | Léa Martin | yes | no |
| kept until | date | no | set by the record that needs the file (an issued invoice, a payslip); empty when no legal period applies | - | 2035-12-31 | no | no |
| deleted at | date and time | no | empty while the document is listed; filled with "deleted by" | - | 2026-12-10 09:30 | no | no |
| deleted by | user | no | filled with "deleted at" | - | Léa Martin | yes | no |
| created at | date and time | yes | generated | now | 2026-12-01 14:02 | no | no |

The bin needs no field of its own: a document is in the bin when "deleted at" is filled, and it is erased 30 days
later ([BR-F2-35](../business-rules/br-f02-35-a-deleted-document-stays-30-days-in-the-bin.md)). The folder, the state
and the tags stay as they were, so a restore only empties "deleted at" and "deleted by".

## Relations

Its table is [`config.stored_document`](../../../03-technical/data-model/tables/config.md#configstored_document).

```mermaid
erDiagram
  FOLDER ||--o{ DOCUMENT : holds
  FOLDER ||--o{ FOLDER : contains
  USER ||--o{ DOCUMENT : owns
  DOCUMENT |o--o{ SIGNATURE_REQUEST : "is signed by"
  FILE_SETTING ||--o{ DOCUMENT : "limits the size of"
```

Each document is in one [E-F2-35 Document folder](e-f02-35-document-folder.md), has one owner, and may be linked to one
record. [E-F2-14 Signature request](e-f02-14-signature-request.md) points to it. [E-F2-36 File
setting](e-f02-36-file-setting.md) gives the limits.

## Lifecycle

```mermaid
stateDiagram-v2
  state "To sort" as ToSort
  state "To validate" as ToValidate
  state "In the bin (deleted at filled)" as InBin
  [*] --> ToSort : the file is received, UC-F2-36
  ToSort --> ToValidate : the AI proposes, UC-F2-13
  ToValidate --> Done : a person validates, UC-F2-13
  ToSort --> InBin : the owner deletes it, UC-F2-37
  ToValidate --> InBin : the owner deletes it, UC-F2-37
  Done --> InBin : the owner or the administrator deletes it, UC-F2-37
  InBin --> ToSort : the owner restores it, if it was to sort, UC-F2-37
  InBin --> ToValidate : the owner restores it, if it was to validate, UC-F2-37
  InBin --> Done : the owner restores it, if it was done, UC-F2-37
  InBin --> [*] : erased after 30 days with its file, UC-F2-37
```

The scan result runs beside the state: none, then queued, scanning, then clean, infected or failed
([UC-F2-36](../use-cases/07-benchmark-additions/uc-f02-36-add-and-open-a-file.md)); a failed scan is retried. An
infected document can only be deleted. A document whose "kept until" date is in the future cannot go to the bin.

The bin is no value of the state: a document is in the bin once `deleted_at` is filled.

## Indexes and search

By name, date, owner, folder, tags and linked record; the bin by "deleted at". The file's text is searched only when its
scan result is clean.

## Retention

Kept for the period of its kind of record in the country pack (D293), or else its kind's default in the [retention
schedule](../../../05-non-functional/data-retention.md). A deleted document is erased 30 days after "deleted at", unless
an erasure under the GDPR erases it at once. While "kept until" is in the future, it is neither deleted nor erased.

## Audit

Every change: created, file received, scan result, opened, tagged, validated, deleted, restored and erased (the count,
never the content).

## Import and export

CSV of the rows, without the files; the company's export carries the files themselves with their hash
([REQ-T01-07](../../../03-technical/t01-companies-and-data-isolation/requirements/req-t01-07-company-export-and-deletion.md)).

## Used by

- [UC-F2-13 Manage documents in a
  workspace](../use-cases/07-benchmark-additions/uc-f02-13-manage-documents-in-a-workspace.md)
- [UC-F2-36 Add and open a file](../use-cases/07-benchmark-additions/uc-f02-36-add-and-open-a-file.md)
- [UC-F2-37 Delete a document and restore it from the
  bin](../use-cases/07-benchmark-additions/uc-f02-37-delete-a-document-and-restore-it-from-the-bin.md)
- [UC-F2-38 Set the file limits and the
  scan](../use-cases/07-benchmark-additions/uc-f02-38-set-the-file-limits-and-the-scan.md)

## Open questions

None.

---

⬅️ [E-F2-12 Spreadsheet](e-f02-12-spreadsheet.md) · ⬆️ [Up](README.md) ·
➡️ [E-F2-14 Signature request](e-f02-14-signature-request.md)
