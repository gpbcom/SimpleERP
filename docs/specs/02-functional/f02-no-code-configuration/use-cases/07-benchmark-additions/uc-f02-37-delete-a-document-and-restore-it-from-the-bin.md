🏠 [Specs](../../../../README.md) › 🧩 [Functional capabilities](../../../README.md) ›
🔧 [F2 No-code configuration](../../README.md) › 📝 [Use cases](../README.md) ›
📝 [Use cases: FL-F2-07 Benchmark additions](README.md) › 📝 UC-F2-37 Delete a document and restore it from the bin

# 📝 UC-F2-37 Delete a document and restore it from the bin

**Status:** ✅ specified

## Summary

A deleted document goes to a bin for 30 days, where its owner or an administrator can restore it. After 30 days it is
erased with its file. A legal document is refused deletion until its legal period ends, and an erasure asked under the
GDPR skips the bin ([D597](../../../../06-decisions/technical/d597-files-in-the-company-s-s3-bucket.md)).

## Personas

- [U16 Office worker](../../../../01-users/personas/u16-office-worker.md)
- [U05 Accounting](../../../../01-users/personas/u05-accounting.md)
- [U07 Administrator](../../../../01-users/personas/u07-administrator.md)

## Goal

A mistaken deletion can be undone, and what must be kept is never lost.

## Trigger

A person clicks Delete on a document, opens the Bin, or an erasure request under the GDPR is carried out.

## Frequency

Weekly for deletions; the erasure job runs daily.

## Preconditions

- The person owns the document, or is an administrator.
- For a restore: the document is in the bin and 30 days have not passed.

## Postconditions

- **Succeeded (delete):** the document leaves its folder and appears in the Bin with "deleted at" and "deleted by". Its
  file stays in the bucket.
- **Succeeded (restore):** the document is back in its folder, in the state it had, with its tags and links.
- **Succeeded (erase):** after 30 days the row and the file are gone; only the audit entry remains, with no content.
- **Failed:** a legal document is not deleted and nothing changes.

## Main flow

1. The owner selects a document and clicks Delete on
   [S-F2-13](../../screens/07-benchmark-additions/s-f02-13-documents-workspace.md).
2. The service checks the document's "kept until" date: none, or in the past, so it goes on
   ([BR-F2-35](../../business-rules/br-f02-35-a-deleted-document-stays-30-days-in-the-bin.md)).
3. The document gets "deleted at" and "deleted by" and leaves every list but the Bin. Links to it from records show
   "In the bin".
4. Later, the owner opens the Bin ([S-F2-36](../../screens/07-benchmark-additions/s-f02-36-bin.md)), selects the
   document and clicks Restore.
5. The document returns to its folder, with "deleted at" and "deleted by" emptied.
6. A daily job erases each document whose "deleted at" is 30 days old: the file is removed from the bucket, then the
   row.

## Alternative flows

- 1a. **Several documents:** Delete works on a selection; each is checked on its own.
- 4a. **Administrator:** sees the whole company's bin and restores any document; the owner sees only their own.
- 4b. **The folder was archived:** the document is restored to the Inbox folder and the person is told.
- 6a. **Empty the bin now:** the administrator erases the selected documents at once; this asks for a confirmation that
  says the erasure cannot be undone.
- 6b. **GDPR erasure:** a person's erasure request
  ([UC-F1-25](../../../f01-administration/use-cases/15-security-and-group-data/uc-f01-25-set-retention-and-purge-personal-data.md))
  erases their documents at once, without the bin, but for those still within a legal period, which are kept and listed
  in the answer to the person.

## Error flows

- 2e. **Legal document:** an issued invoice, a payslip or any document with a "kept until" date in the future is
  refused: "Kept by law until 31 December 2035. It cannot be deleted before." Nothing changes.
- 2f. **Legal hold:** a document under a legal hold is refused the same way, with the reason of the hold.
- 4e. **Not the owner:** a person who is neither the owner nor an administrator does not see the document in the Bin.
- 5e. **Past 30 days:** the document is already erased and cannot be restored.
- 6e. **File missing in the bucket:** the row is kept, the failure is logged and retried the next day, and the
  administrators are told after three failures.

## Business rules

- [BR-F2-35 A deleted document stays 30 days in the
  bin](../../business-rules/br-f02-35-a-deleted-document-stays-30-days-in-the-bin.md)
- [BR-F2-36 A file stays in the bucket of its
  company](../../business-rules/br-f02-36-a-file-stays-in-the-bucket-of-its-company.md)

## Entities

- [E-F2-13 Document](../../data/e-f02-13-document.md)

## Permissions

The owner and the administrators delete and restore. Nobody else sees the Bin's documents. Erasing a legal document is
refused to everyone, administrators included.

## Notifications

- The owner: "Your document will be erased in 3 days" (3 days before the 30th).
- The administrators: an erasure that failed three times.

## Audit events

Deleted, restored, erased (counted, never the content), deletion refused (legal period or legal hold), GDPR erasure.

## AI involvement

None: the AI never deletes or restores a document.

## API, MCP and A2A exposure

T5 document operations: delete, list the bin, restore. MCP and A2A tools may delete and restore only with the caller's
rights, and never erase.

## Screens

- [S-F2-13 Documents workspace](../../screens/07-benchmark-additions/s-f02-13-documents-workspace.md)
- [S-F2-36 Bin](../../screens/07-benchmark-additions/s-f02-36-bin.md)

## Flowchart

See [FL-F2-07 Benchmark additions](../../flows/fl-f02-07-benchmark-additions.md#flowchart).

## Sequence diagram

```mermaid
sequenceDiagram
  actor O as Owner
  participant W as Documents
  participant B as Bin
  participant J as Daily erasure job
  O->>W: Delete Quote-2026-044.pdf
  W->>W: Kept until: none
  W->>B: deleted at 2026-12-10, deleted by Lea
  O->>B: Restore (day 12)
  B->>W: Back in Quotes 2026
  Note over B,J: Another document, day 30
  J->>B: Erase file and row
```

## Acceptance criteria

1. **Given** a quote PDF with no "kept until" date **when** its owner deletes it on 10 December 2026 **then** it is in
   the Bin and in no other list, with its file still stored.
2. **Given** that document in the bin since 12 days **when** the owner restores it **then** it is back in its folder
   with its tags.
3. **Given** a document deleted on 10 November 2026 **when** the job runs on 10 December **then** the file and the row
   are erased and the audit shows "erased" without content.
4. **Given** an issued invoice PDF kept until 31 December 2035 **when** anyone, an administrator included, deletes it
   **then** it is refused with that date.
5. **Given** a GDPR erasure for a former employee **when** it is carried out **then** their documents are erased at
   once, and their payslip kept by law is listed as kept.
6. **Given** a colleague who is not the owner **when** she opens the Bin **then** she does not see the document.
7. **Given** a document in the bin for 31 days **when** the owner looks for it **then** it is gone.

## Non-functional notes

D408's targets ([Performance](../../../../05-non-functional/performance.md)): 95 % of screens within 1 second; lists
paged on the server, the first page within 1 second; reports within 5 seconds or in the background. The erasure job
handles 10,000 documents a night within the maintenance window.

## Regulatory references

Legal periods come from the country pack (D293); the schedule is in [Data
retention](../../../../05-non-functional/data-retention.md). Erasure under the GDPR: [Privacy and
GDPR](../../../../05-non-functional/privacy-gdpr.md).

## Related use cases

- [UC-F2-36 Add and open a file](uc-f02-36-add-and-open-a-file.md)
- [UC-F2-38 Set the file limits and the scan](uc-f02-38-set-the-file-limits-and-the-scan.md)

## Open questions

None.

---

⬅️ [UC-F2-36 Add and open a file](uc-f02-36-add-and-open-a-file.md) · ⬆️ [Up](README.md) ·
➡️ [UC-F2-38 Set the file limits and the scan](uc-f02-38-set-the-file-limits-and-the-scan.md)
