🏠 [Specs](../../../../README.md) › 🧩 [Functional capabilities](../../../README.md) ›
🔧 [F2 No-code configuration](../../README.md) › 📝 [Use cases](../README.md) ›
📝 [Use cases: FL-F2-07 Benchmark additions](README.md) › 📝 UC-F2-36 Add and open a file

# 📝 UC-F2-36 Add and open a file

**Status:** ✅ specified

## Summary

A person adds a file to a folder of the documents workspace, large ones in parts that resume after a cut connection. The
file is scanned for viruses, and nobody can open it before the scan says it is clean. Opening gives a link that expires
quickly, after the rights are checked
([D597](../../../../06-decisions/technical/d597-files-in-the-company-s-s3-bucket.md)).

## Personas

- [U16 Office worker](../../../../01-users/personas/u16-office-worker.md)
- [U05 Accounting](../../../../01-users/personas/u05-accounting.md)
- [U07 Administrator](../../../../01-users/personas/u07-administrator.md)

## Goal

Every file stored safely in the company's own storage, opened only when it is clean, only by those who may.

## Trigger

A person drags a file into a folder, or picks one with Upload.

## Frequency

Daily.

## Preconditions

- The person has the right to add to the folder ([E-F2-35 Document folder](../../data/e-f02-35-document-folder.md)).
- The company's file settings exist ([E-F2-36 File setting](../../data/e-f02-36-file-setting.md)): by default 100 MB for
  a document and 5 GB for media.

## Postconditions

- **Succeeded:** the document exists with its file in the company's bucket, its `s3_url`, size, hash and media type
  filled, and its scan result is clean. It can be opened.
- **Failed:** nothing is filed: a refused or infected file is never opened, and an unfinished upload leaves no document
  that can be opened.

## Main flow

1. The person drops the file on Documents
   ([S-F2-13](../../screens/07-benchmark-additions/s-f02-13-documents-workspace.md)).
2. The application checks the size against the limits of
   [BR-F2-33](../../business-rules/br-f02-33-a-file-stays-within-the-size-limits.md) before it sends anything: 100 MB
   for a document, 5 GB for media (video, audio, CAD files, imports).
3. The document is created with its owner, its folder and no file yet; a file over the part size is sent in parts, each
   checked by its hash, and the screen shows the progress.
4. When the last part is in, the file waits in the quarantine of the company's bucket and its scan is queued. The scan
   result goes from queued to scanning to clean. The file then leaves the quarantine, and the service fills its address,
   its size, its hash and its media type, together.
5. While the scan has not said clean, the row shows "Being checked" and Open is off
   ([BR-F2-34](../../business-rules/br-f02-34-no-file-is-opened-before-it-is-scanned.md)).
6. The AI reads the file as [UC-F2-13](uc-f02-13-manage-documents-in-a-workspace.md) says, only once it is clean.
7. A person clicks Open. The service checks the person's rights on the folder and the document, then gives a link that
   expires after 5 minutes ([BR-F2-36](../../business-rules/br-f02-36-a-file-stays-in-the-bucket-of-its-company.md)).
   The browser downloads or shows the file.

## Alternative flows

- 3a. **Connection cut:** the person reopens Documents and the upload resumes from the last part received, without
  sending the earlier parts again. An unfinished upload is discarded after 7 days.
- 4a. **Scan switched off** (laptop profile only, [UC-F2-38](uc-f02-38-set-the-file-limits-and-the-scan.md)): the scan
  result is "skipped" and the file can be opened at once.
- 7a. **Link expired:** the person clicks Open again and gets a new link; the old one stays refused.
- 7b. **Phone:** the file opens in the phone's viewer; not offline (D38).

## Error flows

- 2e. **Too large:** a document of 150 MB, or media of 6 GB, is refused before sending: "Too large: the limit is 100
  MB". Nothing is stored.
- 3e. **Upload stopped for good** (the person closes the page and does not come back): after 7 days the parts are
  discarded and the empty document is removed.
- 4e. **Scan cannot run:** the scan result is "failed", the file stays closed, the administrators are told, and the scan
  is retried every hour until it runs.
- 5e. **Infected:** the scan result is "infected", the file is blocked for ever, the administrators are told, and the
  owner sees "Blocked: a virus was found". The file can only be deleted
  ([UC-F2-37](uc-f02-37-delete-a-document-and-restore-it-from-the-bin.md)).
- 7e. **No right:** the person has no right on the folder: the document is not listed and a direct link answers
  "not found".

## Business rules

- [BR-F2-33 A file stays within the size limits](../../business-rules/br-f02-33-a-file-stays-within-the-size-limits.md)
- [BR-F2-34 No file is opened before it is
  scanned](../../business-rules/br-f02-34-no-file-is-opened-before-it-is-scanned.md)
- [BR-F2-36 A file stays in the bucket of its
  company](../../business-rules/br-f02-36-a-file-stays-in-the-bucket-of-its-company.md)

## Entities

- [E-F2-13 Document](../../data/e-f02-13-document.md)
- [E-F2-35 Document folder](../../data/e-f02-35-document-folder.md)
- [E-F2-36 File setting](../../data/e-f02-36-file-setting.md)

## Permissions

Whoever has the right to add to the folder adds; whoever has the right to read the folder opens its clean documents.
Administrators see every folder. A person never sees a document of another company.

## Notifications

- The administrators: an infected file, a scan that failed (in-app and email).
- The owner: the file is clean and can be opened, when the scan took more than a minute.

## Audit events

Document created, file received (size, hash), scan result, file opened (who, when), link refused, upload discarded.

## AI involvement

The AI reads a file only after a clean scan, with the caller's rights
([BR-F2-17](../../business-rules/br-f02-17-ai-built-items-are-drafts.md)).

## API, MCP and A2A exposure

T5 document operations with the caller's rights: create, send parts, complete, open (returns the expiring link). The
address in the bucket is never returned.

## Screens

- [S-F2-13 Documents workspace](../../screens/07-benchmark-additions/s-f02-13-documents-workspace.md)

## Flowchart

See [FL-F2-07 Benchmark additions](../../flows/fl-f02-07-benchmark-additions.md#flowchart).

## Sequence diagram

```mermaid
sequenceDiagram
  actor P as Office worker
  participant W as Documents
  participant S as Object storage (company bucket)
  participant V as Virus scan
  P->>W: Drop Site-video.mp4 (3 GB)
  W->>W: Check 3 GB against the 5 GB media limit
  W->>S: Parts 1 to 120
  Note over P,S: Connection cut after part 80
  P->>W: Reopen Documents
  W->>S: Parts 81 to 120 only
  W->>V: Scan the file in quarantine
  V-->>W: Clean
  W->>W: Fill s3_url, size, hash, media type
  P->>W: Open
  W->>W: Check the rights
  W-->>P: Link valid 5 minutes
```

## Acceptance criteria

1. **Given** a 40 MB PDF **when** the office worker drops it on Supplier bills **then** the document is created, its
   scan result goes to "clean" and Open gives a link that expires after 5 minutes.
2. **Given** a 150 MB PDF **when** she drops it **then** it is refused before sending with "Too large: the limit is
   100 MB", and no document is created.
3. **Given** a 6 GB video and a media limit of 5 GB **when** she sends it **then** it is refused; a 3 GB video is
   accepted.
4. **Given** a 3 GB video cut at part 80 of 120 **when** she reopens Documents **then** only parts 81 to 120 are sent
   and the document is complete.
5. **Given** a file whose scan is still "scanning" **when** anyone clicks Open **then** nothing opens and the row says
   "Being checked".
6. **Given** an infected file **when** the scan ends **then** the file stays closed and the administrators are told.
7. **Given** a link given 6 minutes ago **when** it is used **then** it is refused, and Open gives a new one.
8. **Given** a document of company A **when** a person of company B asks for it **then** it answers "not found".

## Non-functional notes

D408's targets ([Performance](../../../../05-non-functional/performance.md)): 95 % of screens within 1 second; lists
paged on the server, the first page within 1 second; reports within 5 seconds or in the background. The scan of a file
of 40 MB ends within 1 minute; a large file is scanned in the background.

## Regulatory references

None specific: personal data in files follows the retention schedule ([Data
retention](../../../../05-non-functional/data-retention.md)).

## Related use cases

- [UC-F2-13 Manage documents in a workspace](uc-f02-13-manage-documents-in-a-workspace.md)
- [UC-F2-37 Delete a document and restore it from the bin](uc-f02-37-delete-a-document-and-restore-it-from-the-bin.md)
- [UC-F2-38 Set the file limits and the scan](uc-f02-38-set-the-file-limits-and-the-scan.md)

## Open questions

None.

---

⬅️ [UC-F2-35 Clean duplicates and stale records](../13-low-code-bulk-and-cleaning/uc-f02-35-clean-duplicates-and-stale-records.md) ·
⬆️ [Up](README.md) · ➡️ [UC-F2-37 Delete a document and restore it from the bin](uc-f02-37-delete-a-document-and-restore-it-from-the-bin.md)
