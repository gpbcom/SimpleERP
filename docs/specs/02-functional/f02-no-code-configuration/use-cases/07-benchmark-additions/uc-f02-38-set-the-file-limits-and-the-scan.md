🏠 [Specs](../../../../README.md) › 🧩 [Functional capabilities](../../../README.md) ›
🔧 [F2 No-code configuration](../../README.md) › 📝 [Use cases](../README.md) ›
📝 [Use cases: FL-F2-07 Benchmark additions](README.md) › 📝 UC-F2-38 Set the file limits and the scan

# 📝 UC-F2-38 Set the file limits and the scan

**Status:** ✅ specified

## Summary

The administrator lowers the size limits of files, switches the virus scan, and sees how much storage the company uses
([D597](../../../../06-decisions/technical/d597-files-in-the-company-s-s3-bucket.md)).

## Personas

- [U07 Administrator](../../../../01-users/personas/u07-administrator.md)

## Goal

Files of a size and a kind the company accepts, scanned as it chooses within what the installation allows.

## Trigger

The administrator opens File settings, or a storage warning reaches them.

## Frequency

Rarely: at set-up, and when storage runs high.

## Preconditions

The person is an administrator. The company's file setting exists, created with the company with its defaults.

## Postconditions

- **Succeeded:** the setting is saved and applies to every file added from then on. Files already stored are not
  touched.
- **Failed:** the setting is unchanged.

## Main flow

1. The administrator opens File settings ([S-F2-37](../../screens/07-benchmark-additions/s-f02-37-file-settings.md)).
2. The screen shows the limits (100 MB for a document, 5 GB for media), the scan, and the storage used.
3. The administrator lowers the document limit to 50 MB and the media limit to 2 GB.
4. The administrator saves. The service checks that neither limit is above the maximum
   ([BR-F2-33](../../business-rules/br-f02-33-a-file-stays-within-the-size-limits.md)).
5. The change is audited and applies to the next file added.

## Alternative flows

- 3a. **Scan:** on the laptop profile, the administrator may turn the scan off, since it needs 1 to 2 GB of memory; the
  screen warns that new files are then opened without a check.
- 3b. **Hosted edition:** the screen shows the storage included in the offer, the storage used and the warnings at 80 %
  and 100 % ([D599](../../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md)).
- 3c. **Back to the defaults:** one click restores 100 MB and 5 GB.

## Error flows

- 4e. **Limit raised:** a document limit of 200 MB, or a media limit of 10 GB, is refused: "Invalid limit: 200 MB. Must
  be at most 100 MB."
- 4f. **Scan off on a server:** refused: "The scan can be turned off only on the laptop profile."
- 4g. **Limit below 1 MB:** refused with the allowed range.
- 5e. **Storage over 100 % (hosted):** a warning only: no file is refused or deleted for that reason, and the excess is
  billed at the published price.

## Business rules

- [BR-F2-33 A file stays within the size limits](../../business-rules/br-f02-33-a-file-stays-within-the-size-limits.md)
- [BR-F2-34 No file is opened before it is
  scanned](../../business-rules/br-f02-34-no-file-is-opened-before-it-is-scanned.md)

## Entities

- [E-F2-36 File setting](../../data/e-f02-36-file-setting.md)
- [E-F2-13 Document](../../data/e-f02-13-document.md) (its sizes make the storage used)

## Permissions

Administrators only (see [Permissions](../../permissions.md)).

## Notifications

The administrators: storage at 80 % and at 100 % of the included amount (hosted edition).

## Audit events

File setting changed (old and new values), scan switched, storage warning sent.

## AI involvement

None.

## API, MCP and A2A exposure

T5 settings operations, behind the administrator right.

## Screens

- [S-F2-37 File settings](../../screens/07-benchmark-additions/s-f02-37-file-settings.md)

## Flowchart

See [FL-F2-07 Benchmark additions](../../flows/fl-f02-07-benchmark-additions.md#flowchart).

## Sequence diagram

```mermaid
sequenceDiagram
  actor A as Administrator
  participant S as File settings
  participant W as Documents
  A->>S: Open
  S-->>A: 100 MB, 5 GB, scan on, 18.4 GB used
  A->>S: Document limit 50 MB, media limit 2 GB
  S->>S: Both are at most 100 MB and 5 GB
  S-->>A: Saved
  W->>S: Next upload checks 50 MB and 2 GB
```

## Acceptance criteria

1. **Given** the defaults **when** the administrator sets 50 MB and 2 GB **then** a 60 MB document is refused and a
   1.5 GB video is accepted.
2. **Given** a limit of 100 MB **when** the administrator enters 200 MB **then** it is refused with the 100 MB maximum.
3. **Given** a server installation **when** the administrator turns the scan off **then** it is refused.
4. **Given** the laptop profile **when** the administrator turns the scan off **then** the next file has the scan result
   "skipped".
5. **Given** a stored document of 80 MB **when** the limit is lowered to 50 MB **then** the document stays and opens.
6. **Given** the hosted edition with 50 GB included and 40 GB used **when** the use reaches 40 GB **then** the
   administrators receive the 80 % warning.

## Non-functional notes

D408's targets ([Performance](../../../../05-non-functional/performance.md)): 95 % of screens within 1 second; lists
paged on the server, the first page within 1 second; reports within 5 seconds or in the background.

## Regulatory references

None.

## Related use cases

- [UC-F2-36 Add and open a file](uc-f02-36-add-and-open-a-file.md)
- [UC-F2-37 Delete a document and restore it from the bin](uc-f02-37-delete-a-document-and-restore-it-from-the-bin.md)

## Open questions

None.

---

⬅️ [UC-F2-37 Delete a document and restore it from the bin](uc-f02-37-delete-a-document-and-restore-it-from-the-bin.md) ·
⬆️ [Up](README.md)
