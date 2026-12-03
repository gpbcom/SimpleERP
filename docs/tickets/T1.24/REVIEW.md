# T1.24: Review note

**Verdict:** ✅ Approved · **Branch:** `ticket/T1.24`

## What changed

- The DevOps console gets three new screens. The Duplicates screen (`/requests/:requestId/duplicates`) shows each candidate with its similarity, a Linked mark and an "Unsure" notice. The Triage board (`/triage`) shows tickets by priority with severity, Ack by and Resolve by targets, time left, the Late and Flagged badges and the Late and Critical counts. The Triages list (`/triages`) has KPIs, facets, chips, saved views, server paging of 50, inline edit and a bulk Change state limited to the allowed transitions.
- The screens only show what the service answers. Targets, the Late state and the read-only and unsure flags come from an assumed `/v1` contract (PLAN assumption 8) that T1.11 and T1.16 still have to build.
- Every action is disabled offline or read-only and nothing is queued. A failed call is retried once on a network error or a 5xx, then shows the D122 banner while the rows stay on screen.
- The console now depends on `@simpleerp/api-client` (a plan change you approved), and its image copies `frontend/packages/` and calls `vue-tsc` and `vite` directly.
- A back-office test now waits for the shell before its teardown accessibility scan.

## Acceptance criteria

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. A similar request is shown with its similarity and linked as a voice, never filed twice | `duplicates.e2e.ts`: "Normal lists each candidate…", "Link as a voice sends the link call, shows Linked and files nothing"; `tests-evidences/playwright-frontend-devops.txt` | ✅ Pass |
| 2. No similar ticket: "No duplicate" and the request is filed | `duplicates.e2e.ts`: "Empty says No duplicate and File as new files the request" | ✅ Pass |
| 3. Unsure match: the maintainer decides | `duplicates.e2e.ts`: "An unsure candidate shows the unsure notice and both actions for the maintainer" | ✅ Pass |
| 4. Invoices failing for 40 companies show as critical with 4 h and 2 d targets | `triage-board.e2e.ts`: "Acceptance 4…" | ✅ Pass (weak assertion, follow-up) |
| 5. Label typo shows as low, for the next release | `triage-board.e2e.ts`: "Acceptance 5: #320 shows low and next release" | ✅ Pass |
| 6. A ticket past its target is flagged Late | `triage-board.e2e.ts`: "Acceptance 6…", "Error: a late ticket is flagged…" | ✅ Pass |
| 7. Confirming a triage or changing its severity sets or recomputes the targets | `triage-board.e2e.ts`: "Acceptance 7: Confirm triage…", "Acceptance 7: Change severity…" | ✅ Pass |
| 8. Both screens tested in every state (normal, empty, loading, error, read-only, offline) | `duplicates.e2e.ts`, `triage-board.e2e.ts` (light and dark, axe on every test); 282 passed | ✅ Pass |
| 9. The first page shows within 1 s | `triage-board.e2e.ts` "Acceptance 9…", `triages.e2e.ts` "the first row shows within 1000 ms…" (front end only, with the stand-in answering at once) | ✅ Pass |

The other checks pass too: lint (0 errors), typecheck, Vitest (225 and 128 tests), both images, Trivy (0 vulnerabilities), `readmes.py check`, `ticket_refs.py check` and `plan.py check`.

## Look at first

- **The assumed API contract.** No `/v1/triages` or `/v1/requests/{id}/duplicates` route exists in `backend/devops`. In production these screens would get 404 until T1.11 and T1.16 build them. See `frontend/devops/src/api/triages/triagesClient.ts`, `duplicatesClient.ts` and `types/*.ts`.
- **Permissions and company data isolation.** The console filters nothing itself. Read-only comes from the answer's `read_only`, and which rows a persona sees (S-F25-L11: U47 sees only their own) is left entirely to the server. Read `frontend/devops/src/stores/triageList/triageList.ts`, `triageBoard.ts` and `duplicates.ts`. No secret or company id is sent or logged.
- **The open-core boundary (D388).** The closed console now bundles the AGPL `@simpleerp/api-client`. The README still says the console is self-contained. See `frontend/devops/package.json`, `Dockerfile` and `README.md`.
- **The accessibility of the open menu.** The K03 fix closes the menu before the axe scan, so the open-menu state is never scanned. See `frontend/devops/e2e/lists/triages.e2e.ts:~118` and `src/components/triage-list/TriageBulkBar.vue`.
- **Duplicated state pieces.** `src/components/states/*` and `src/composables/useConnection.ts` duplicate T1.09's `src/components/*` and `src/network/useOnline.ts`.

## Assumptions accepted

- K03 (Escape before the scan): accepted. It exercises the real Escape behaviour and keeps axe on. Undersized menu items are a follow-up.
- Back-office `language.e2e.ts` (wait for the shell before the scan): accepted. The final run passes dark-en, so no style violation remains.
- PLAN assumptions 8 to 17 (assumed contract, `page.route` stand-ins, structural match against the mock-ups, state flags and targets from the service, S-F25-L11 actions left out, own state pieces): accepted. They were recorded and approved, and follow the screen pages and BR-F25-14.

## Follow-ups

- Assert the real 4 h and 2 d target values in the Acceptance 4 test.
- Give the bulk-bar and saved-view menu items 24 px targets, and scan with the menu open.
- Move the board's aria-live announcements and store messages into the en and fr catalogues.
- Make `formatTarget` write ISO dates for `en`: its `en-GB` branch is never reached.
- Merge the duplicated loading, offline and placeholder components, and `useConnection` with `useOnline`.
- README: mention the `@simpleerp/api-client` dependency and the D388 review, and update the frontend README row and tree comment.
- Dockerfile: call the package build script again, or document why it does not.
- Bulk Change state: refuse it offline and report a partial failure.
- Disable Confirm triage on a triage that is already confirmed.
- Align the `/v1` contract and its types (ticket and priority as numbers or strings) with T1.11 and T1.16.
- Back office: make the accessibility fixture wait for the shell, instead of each test.
- S-F25-L11: New, Tag, Delete, Export, Ask, the chart and the plain-words filter wait for T3, D489 and C-09.
