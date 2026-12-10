🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🔧 [F2 No-code configuration](../README.md) › 📏 [Business rules](README.md) ›
📏 BR-F2-34 No file is opened before it is scanned

# 📏 BR-F2-34 No file is opened before it is scanned

**Status:** ✅ specified

## Statement

Every file is scanned for viruses, and nobody can open it, download it or have the AI read it until its scan result is
clean. An infected file is blocked for ever and the administrators are told. The rule holds for every record with a
file, not only for documents: a received file waits in quarantine, and its record gets the file's address only once the
scan is clean.

## Why

A virus that reaches one person through a portal, a job application or an e-mail must not reach the others. The owner's
answer of 10 December 2026 ([D597](../../../06-decisions/technical/d597-files-in-the-company-s-s3-bucket.md)).

## Examples

| Case | Result |
|---|---|
| File just received, scan queued | row says "Being checked", Open is off |
| Scan clean | the record gets the address of the file, and Open gives a link |
| A job applicant's CV, still in quarantine | the application exists, without its file yet |
| Scan finds a virus | file blocked, administrators told, only Delete is left |
| Scan engine down | result "failed", file stays closed, retried every hour |
| Laptop profile with the scan off | result "skipped", the file opens at once |

## Applies to

- [UC-F2-36 Add and open a file](../use-cases/07-benchmark-additions/uc-f02-36-add-and-open-a-file.md)
- [UC-F2-38 Set the file limits and the
  scan](../use-cases/07-benchmark-additions/uc-f02-38-set-the-file-limits-and-the-scan.md)
- [E-F2-13 Document](../data/e-f02-13-document.md)

## Exceptions

The laptop profile may turn the scan off, because it needs 1 to 2 GB of memory. The setting is refused on every other
profile.

## Configurable

Only the laptop profile can turn it off
([UC-F2-38](../use-cases/07-benchmark-additions/uc-f02-38-set-the-file-limits-and-the-scan.md)).

## Open questions

None.

---

⬅️ [BR-F2-33 A file stays within the size limits](br-f02-33-a-file-stays-within-the-size-limits.md) ·
⬆️ [Up](README.md) ·
➡️ [BR-F2-35 A deleted document stays 30 days in the bin](br-f02-35-a-deleted-document-stays-30-days-in-the-bin.md)
