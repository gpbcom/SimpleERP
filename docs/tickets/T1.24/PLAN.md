# T1.24: Plan

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [S-F25-04](../../specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-04-duplicates.md)
- [S-F25-21](../../specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-21-triage-board.md)
- [S-F25-L11](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l11-triages.md)
- [the repository layout](../../technical/architecture/repository-layout.md)
- [🔀 FL-F25-01 Intake](../../specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md)
- [📝 UC-F25-04 Deduplicate against open issues](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-04-deduplicate-against-open-issues.md)
- [📝 UC-F25-21 Triage requests by severity and priority](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md)
- [📏 BR-F25-03 Duplicates are merged](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md)
- [📏 BR-F25-14 Triage with severity, priority and target times](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md)
- [🗃️ E-F25-02 USER feature](../../specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md)
- [🗃️ E-F25-03 USER ticket](../../specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md)
- [🗃️ E-F25-11 Triage](../../specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md)
- [📜 D120 PNG mockups of every flow step](../../specs/06-decisions/ux/d120-png-mockups.md)
- [📜 D408 Performance targets and resource profiles](../../specs/06-decisions/technical/d408-performance-and-profiles.md)
- [🏗️ Supply chain and licences](../../technical/security/supply-chain-and-licences.md)
- [⚡ Performance](../../specs/05-non-functional/performance.md#measures)
<!-- /ticket:specs -->

## Summary

T1.24 builds S-F25-04 Duplicates, S-F25-21 Triage board and the list S-F25-L11 Triages in `frontend/devops`. The plan has 19 tasks in 6 waves, all inside `frontend/devops` except the README task, which also updates `frontend/README.md`.

- **Wave 1, tests first (7 test-writer tasks):**
  - K01 to K03: the Playwright tests of the three screens, in `frontend/devops/e2e/`, one test per state on each screen page and in the HTML mock-ups (TKT-21).
  - K04: tests of the two API clients, with a local stand-in server.
  - K05: tests of the three Pinia stores.
  - K06: tests of the target and time-left formatters, with a fixed clock.
  - K07: tests of the connection composable and of the loading and offline components.
- **Wave 2 (4 tasks):** the duplicates client (K08), the triages client (K09), the formatters (K10), and the connection composable with the offline banner, placeholder rows and progress line (K11).
- **Wave 3 (3 tasks):** the stores of the Duplicates screen (K12), the Triage board (K13) and the Triages list (K14).
- **Wave 4 (3 tasks):** one view per screen (K15, K16, K17), each with its own row, field and facet components.
- **Wave 5 (K18):** the routes, the menu entries and the en and fr text catalogues of the app. It is the only task that touches those shared files, and its `done_when` is the full Playwright and Vitest run against the image from `compose.e2e.yaml`.
- **Wave 6 (K19, doc-writer):** the READMEs and graphify graphs of `frontend/devops` and `frontend` (TKT-29).

The briefs share one assumed HTTP contract for the `/v1/requests/{id}/duplicates` and `/v1/triages` calls, one set of catalogue keys and one stand-in server interface, so that the tests, the clients, the views and the catalogues agree. Every brief links the pages of `TICKET.md` it applies by their IDs.

The plan builds on things that do not exist yet, and they need your decision before approval:

- **Where the code goes:** this checkout has no `frontend/devops` folder, and the specifications say this front end belongs to the closed service's private repository. The plan writes it to `frontend/devops/` here anyway, and moving it is your call.
- **The app around the screens:** T1.09 is expected to create the app's skeleton, but it has no plan yet. If its file names end up different, the tasks that touch those files will report themselves blocked.
- **The API:** the screens call a contract the specifications do not define. It has to be matched against the API T1.11 builds.

## Assumptions

1. The ticket graph gives T1.24 the prerequisites T1.09 and T1.16 in area frontend/devops. The row says nothing of its API, so the screens are assumed to read what T1.11 and T1.16 produce.
2. The roadmap row lists the list S-F25-L11 with the two screens; its page names no mock-up states, so only S-F25-04 and S-F25-21 are assumed to have state-by-state Playwright tests, and S-F25-L11 is tested on its listed states.
3. frontend/devops is a folder of the private repository of the closed hosted service (roadmap P1 scope); this repository holds no such folder yet, so where the code lands is for the planner to settle.
4. Acceptance criteria 7 and 9 are drawn from the S-F25-21 actions (Confirm triage, Change severity) and the D408 first-page budget, which the row cites; they are not a use-case criterion verbatim.
5. check_ticket.py was not run by this agent; the workflow runs it next.
6. Where the code lands (TICKET.md, assumption 3): this repository has no frontend/devops folder yet. The plan writes the screens into frontend/devops/ of this checkout, the folder the ticket graph names, laid out as D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and the private repository will have it. The harness and its checks can only work in this checkout. Moving the folder to the closed service's private repository (docs/technical/architecture/repository-layout.md, docs/technical/security/supply-chain-and-licences.md, D388) is for the person to decide before approval.
7. The app skeleton of frontend/devops (package.json in the @simpleerp scope, Vite and Vitest configuration, tests/setup.ts, e2e/playwright.config.ts, e2e/fixtures/test.ts, the app shell, the router at src/router/routes.ts, the menu at src/navigation/items.ts, the catalogues src/locales/en.json and fr.json, the Dockerfile and its compose.e2e.yaml service) comes from the prerequisite T1.09. That ticket has no plan yet, so these paths follow frontend/backoffice. If T1.09 puts them elsewhere, K18 reports blocked with the real paths (TKT-19).
8. The HTTP contract of the screens is not stated by the specifications or the roadmap, and T1.11 and T1.16 have no plan yet. The plan fixes one contract for the tests, the clients and the views: GET /v1/requests/{request_id}/duplicates, POST /v1/requests/{request_id}/duplicates/{ticket}/link, POST /v1/requests/{request_id}/file, GET /v1/triages (view, facets, sort, cursor, limit 50), POST /v1/triages/{ticket}/confirm and PATCH /v1/triages/{ticket}. Its fields follow E-F25-02 and E-F25-11, plus read_only, unsure, flagged, confirmed and the counts. It must be aligned with the service of T1.11 before or during review.
9. The Playwright tests run against the real image of frontend/devops (compose.e2e.yaml) but stub the devops service's /v1 answers with page.route. The loading, error, read-only and offline states need it, and the service's endpoints may not exist yet.
10. 'Matches it against its images and mock-ups' (criterion 8, D120) is read as asserting the content and structure each mock-up shows (titles, columns, badges, banners, disabled actions), not a pixel comparison with the PNG images, which are LFS files and render differently per browser.
11. The read-only state (S-F25-04 'linked ones read-only', S-F25-21 'hosting engineers read') is driven by a read_only field of the API answer and by a linked or resolved record. The screen does not check rights itself, and the server checks them again.
12. An 'unsure' duplicate (UC-F25-04 error flow 2e) is a flag set by the service on a candidate. The screen then shows a notice and offers the maintainer both Link as a voice and File as new.
13. The service computes the targets, the time left and the Late state (T1.11). The front end only formats them: Ack by shows '-' and Resolve by shows 'next release' when the target is null, and the time left is shown in its two largest units from the target and the clock. A past target shows no time left, only the Late badge from the service.
14. The S-F25-21 Error state is read as both what its page says (a late ticket, flagged) and the D122 error pattern of a failed call, which UC-F25-21's error flows require. A failed call is retried once before the error shows (BR-F3-32).
15. The list S-F25-L11 is built with its columns, facets, chips, KPI strip, saved views, sorting, server paging, inline edit, the bulk Change state with allowed transitions, and Open >. New triage, Tag, Delete, Export, Ask about this list and the default chart need capabilities that do not exist yet (record pages, audit T3, the assistant D489, the C-09 chart), so they are left out and listed as a follow-up for the reviewer. The plain-words filter (D486) is left out for the same reason.
16. S-F25-L11 has list mock-ups (lists/s-f25-l11-triages-*) but no state mock-ups, so its Playwright tests cover the states its page lists (Loading, Listed, Filtered, No result, Empty, Selected, Error), as TICKET.md assumption 2 says.
17. The loading, offline and connection pieces (src/components/states/, src/composables/useConnection.ts) are this ticket's own. If T1.09 delivered equivalents, merging them is a follow-up, and K11 reports it rather than change T1.09's files.
18. The catalogue keys are fixed in the briefs, so that the tests written first, the views and the catalogues agree. English texts quoted by the screen pages are kept word for word, and the French texts are their translation.

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07) | 7 of 7 |
| 2 | [K08](#k08), [K09](#k09), [K10](#k10), [K11](#k11) | 4 of 4 |
| 3 | [K12](#k12), [K13](#k13), [K14](#k14) | 3 of 3 |
| 4 | [K15](#k15), [K16](#k16), [K17](#k17) | 3 of 3 |
| 5 | [K18](#k18) | 1 of 1 |
| 6 | [K19](#k19) | 1 of 1 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Playwright tests of S-F25-04 Duplicates in every state | 🧪 test-writer | none | [K15](#k15) |
| 1 | [K02](#k02) Playwright tests of S-F25-21 Triage board in every state | 🧪 test-writer | none | [K16](#k16) |
| 1 | [K03](#k03) Playwright tests of the list S-F25-L11 Triages in its states | 🧪 test-writer | none | [K17](#k17) |
| 1 | [K04](#k04) Vitest tests of the duplicates and triages API clients | 🧪 test-writer | none | [K08](#k08), [K09](#k09) |
| 1 | [K05](#k05) Vitest tests of the duplicates, triage board and triage list stores | 🧪 test-writer | none | [K12](#k12), [K13](#k13), [K14](#k14) |
| 1 | [K06](#k06) Vitest tests of the target and time-left formatters | 🧪 test-writer | none | [K10](#k10) |
| 1 | [K07](#k07) Vitest tests of the connection composable and the loading and offline components | 🧪 test-writer | none | [K11](#k11) |
| 2 | [K08](#k08) Duplicates API client | 🖥️ frontend-implementer | [K04](#k04) | [K12](#k12) |
| 2 | [K09](#k09) Triages API client | 🖥️ frontend-implementer | [K04](#k04) | [K13](#k13), [K14](#k14) |
| 2 | [K10](#k10) Target and time-left formatters | 🖥️ frontend-implementer | [K06](#k06) | [K16](#k16) |
| 2 | [K11](#k11) Connection composable, offline banner, placeholder rows and load progress | 🖥️ frontend-implementer | [K07](#k07) | [K15](#k15), [K16](#k16), [K17](#k17) |
| 3 | [K12](#k12) Duplicates store | 🖥️ frontend-implementer | [K05](#k05), [K08](#k08) | [K15](#k15) |
| 3 | [K13](#k13) Triage board store | 🖥️ frontend-implementer | [K05](#k05), [K09](#k09) | [K16](#k16) |
| 3 | [K14](#k14) Triage list store | 🖥️ frontend-implementer | [K05](#k05), [K09](#k09) | [K17](#k17) |
| 4 | [K15](#k15) Duplicates screen S-F25-04 | 🖥️ frontend-implementer | [K01](#k01), [K11](#k11), [K12](#k12) | [K18](#k18) |
| 4 | [K16](#k16) Triage board screen S-F25-21 | 🖥️ frontend-implementer | [K02](#k02), [K10](#k10), [K11](#k11), [K13](#k13) | [K18](#k18) |
| 4 | [K17](#k17) Triages list S-F25-L11 | 🖥️ frontend-implementer | [K03](#k03), [K11](#k11), [K14](#k14) | [K18](#k18) |
| 5 | [K18](#k18) Routes, menu entries and en and fr catalogues of the three screens | 🖥️ frontend-implementer | [K15](#k15), [K16](#k16), [K17](#k17) | [K19](#k19) |
| 6 | [K19](#k19) READMEs of frontend/devops and frontend | 📝 doc-writer | [K18](#k18) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Playwright tests of S-F25-04 Duplicates in every state"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Playwright tests of S-F25-21 Triage board in every state"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Playwright tests of the list S-F25-L11 Triages in its states"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Vitest tests of the duplicates and triages API clients"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Vitest tests of the duplicates, triage board and triage list stores"]:::test_writer
    K06["K06 · 🧪 test-writer<br/>Vitest tests of the target and time-left formatters"]:::test_writer
    K07["K07 · 🧪 test-writer<br/>Vitest tests of the connection composable and the loading and offline components"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K08["K08 · 🖥️ frontend-implementer<br/>Duplicates API client"]:::frontend_implementer
    K09["K09 · 🖥️ frontend-implementer<br/>Triages API client"]:::frontend_implementer
    K10["K10 · 🖥️ frontend-implementer<br/>Target and time-left formatters"]:::frontend_implementer
    K11["K11 · 🖥️ frontend-implementer<br/>Connection composable, offline banner, placeholder rows and load progress"]:::frontend_implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K12["K12 · 🖥️ frontend-implementer<br/>Duplicates store"]:::frontend_implementer
    K13["K13 · 🖥️ frontend-implementer<br/>Triage board store"]:::frontend_implementer
    K14["K14 · 🖥️ frontend-implementer<br/>Triage list store"]:::frontend_implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K15["K15 · 🖥️ frontend-implementer<br/>Duplicates screen S-F25-04"]:::frontend_implementer
    K16["K16 · 🖥️ frontend-implementer<br/>Triage board screen S-F25-21"]:::frontend_implementer
    K17["K17 · 🖥️ frontend-implementer<br/>Triages list S-F25-L11"]:::frontend_implementer
  end
  subgraph W5["Wave 5"]
    direction TB
    K18["K18 · 🖥️ frontend-implementer<br/>Routes, menu entries and en and fr catalogues of the three screens"]:::frontend_implementer
  end
  subgraph W6["Wave 6"]
    direction TB
    K19["K19 · 📝 doc-writer<br/>READMEs of frontend/devops and frontend"]:::doc_writer
  end
  K04 --> K08
  K04 --> K09
  K06 --> K10
  K07 --> K11
  K05 --> K12
  K08 --> K12
  K05 --> K13
  K09 --> K13
  K05 --> K14
  K09 --> K14
  K01 --> K15
  K11 --> K15
  K12 --> K15
  K02 --> K16
  K10 --> K16
  K11 --> K16
  K13 --> K16
  K03 --> K17
  K11 --> K17
  K14 --> K17
  K15 --> K18
  K16 --> K18
  K17 --> K18
  K18 --> K19
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef frontend_implementer fill:#e0f2f1,stroke:#0f766e,color:#053b36
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Playwright tests of S-F25-04 Duplicates in every state

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K15](#k15) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/intake/duplicates.e2e.ts`
- `frontend/devops/e2e/fixtures/duplicatesApi.ts`
- `frontend/devops/e2e/fixtures/texts.ts`

**Done when:** `pnpm --filter ./frontend/devops exec eslint e2e/intake/duplicates.e2e.ts e2e/fixtures/duplicatesApi.ts e2e/fixtures/texts.ts` passes, and `pnpm --filter ./frontend/devops exec playwright test --config e2e/playwright.config.ts --list e2e/intake/duplicates.e2e.ts` lists at least one test for each of the states normal, empty, loading, error, read-only and offline, and the tests for the link, file and unsure criteria.

**Brief:**

Write the Playwright tests of the screen S-F25-04 Duplicates of the DevOps console (TKT-21, tests first per TKT-4). They are written before the screen exists and must fail until it does.

Specifications applied (relative to the repository root):
- S-F25-04: docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-04-duplicates.md (states: Normal 'candidate duplicates with similarity'; Empty 'No duplicate'; Loading: frame and titles at once with placeholder rows, data within 1 second, a longer load shows a progress line saying what loads; Error: the error message pattern D122; Read-only: linked ones read-only; Offline: a banner says the connection is lost, what is on screen stays visible, every action is disabled and nothing is queued)
- HTML mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/01-intake/u47-simpleerp-maintainer/4-duplicates-desktop.html and 4-duplicates-phone.html, docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-04-duplicates-empty-desktop.html, s-f25-04-duplicates-loading-desktop.html, s-f25-04-duplicates-read-only-desktop.html, s-f25-04-duplicates-offline-phone.html, and the entity state docs/specs/04-ux/mockups/src/f25-devops-agents/states/u47-simpleerp-maintainer/s-f25-04-duplicates-e-f25-02-user-feature-active-desktop.html (badge 'Active')
- UC-F25-04: docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-04-deduplicate-against-open-issues.md (acceptance: similar -> linked; none -> filed; unsure -> maintainer; a service that does not answer is retried first, then D122)
- BR-F25-03: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md (linked as a new voice, not filed twice)
- E-F25-02: docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md
- FL-F25-01: docs/specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md
- D120: docs/specs/06-decisions/ux/d120-png-mockups.md; D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md
- AGENT.md 'Front ends' (tests run against the real image of compose.e2e.yaml, never a dev server).

API contract the tests stub with page.route (assumed, shared by the whole plan): GET /v1/requests/{request_id}/duplicates -> 200 {"request_id": str, "title": str, "read_only": bool, "candidates": [{"ticket": int, "title": str, "similarity": float in [0,1], "state": "active", "linked": bool, "unsure": bool}]}; POST /v1/requests/{request_id}/duplicates/{ticket}/link -> 200 with the same body, that candidate linked; POST /v1/requests/{request_id}/file -> 200 {"ticket": int}. Errors are application/problem+json. The screen's route is /requests/:requestId/duplicates. The client retries a failed call once before it shows the error.

Files:
- e2e/fixtures/duplicatesApi.ts: helpers that stub the calls above (a candidate list such as #313 'Invoices fail to send' at 0.92, an empty list, a delayed answer, a problem answer failing twice, a read-only answer, an unsure candidate) and record the requests sent.
- e2e/fixtures/texts.ts: export function textOf(key: string, values?: Record&lt;string, string | number>): string, which reads frontend/devops/src/locales/en.json or fr.json after the Playwright project's locale and fills {name} placeholders. K02 and K03 import it.
- e2e/intake/duplicates.e2e.ts: import test and expect from the app's e2e/fixtures/test.ts (delivered by T1.09). One test per state: normal (each candidate with its ticket, title and similarity as text, and the badge 'Active'); empty ('No duplicate', and 'File as new' files the request: the POST .../file is sent); loading (placeholder rows at once, then the rows; with a 1.5 s delay the progress line shows); error (the problem answer, after one retry, shows the D122 banner and the page keeps what it showed); read-only (a linked candidate's actions are disabled, and with read_only true no action is enabled); offline (phone viewport 390x844, context.setOffline(true): the banner shows, rows stay visible, every action is disabled and no request is sent). Plus the acceptance criteria: 'Link as a voice' sends the link call and the candidate shows 'Linked', and no file call is sent (BR-F25-03); an unsure candidate shows the 'unsure' notice and both actions for the maintainer to decide.

Catalogue keys to use through textOf (K18 writes them, en and fr): duplicates.title, duplicates.empty ('No duplicate'), duplicates.similarity, duplicates.link ('Link as a voice'), duplicates.file ('File as new'), duplicates.linked ('Linked'), duplicates.unsure, duplicates.loading, userFeature.state.active ('Active'), connection.lost. Find elements by role and accessible name, not by CSS class. The tests compare the content and structure the mock-ups show (titles, columns, badges, banners, disabled actions); no pixel snapshot.

### <a id="k02"></a>K02: Playwright tests of S-F25-21 Triage board in every state

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K16](#k16) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/intake/triage-board.e2e.ts`
- `frontend/devops/e2e/fixtures/triageBoardApi.ts`

**Done when:** `pnpm --filter ./frontend/devops exec eslint e2e/intake/triage-board.e2e.ts e2e/fixtures/triageBoardApi.ts` passes, and `pnpm --filter ./frontend/devops exec playwright test --config e2e/playwright.config.ts --list e2e/intake/triage-board.e2e.ts` lists tests for the states normal, empty, loading, error, read-only and offline, for each entity-state badge, and for the acceptance criteria 4 to 7 and 9 of TICKET.md.

**Brief:**

Write the Playwright tests of the screen S-F25-21 Triage board (TKT-21, tests first per TKT-4). They must fail until the screen exists.

Specifications applied:
- S-F25-21: docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-21-triage-board.md (wireframe: header 'Late: n' and 'Critical: n'; columns Ticket, Title, Severity, Priority, Ack by, Resolve by; actions Confirm triage -> targets set, Change severity -> targets recomputed; states: Normal: tickets with triage and time left; Empty 'No ticket to triage'; Loading: placeholder rows, data within 1 second, a longer load shows a progress line; Error: a ticket late, flagged; Read-only: hosting engineers read; Offline: banner, everything visible, actions disabled, nothing queued; accessibility: status changes announced to screen readers)
- HTML mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/01-intake/u47-simpleerp-maintainer/5-triage-board-desktop.html and 5-triage-board-phone.html; docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-21-triage-board-empty-desktop.html, -loading-desktop.html, -read-only-desktop.html, -offline-phone.html; entity states in docs/specs/04-ux/mockups/src/f25-devops-agents/states/u47-simpleerp-maintainer/: s-f25-21-triage-board-e-f25-03-user-ticket-late-*, -e-f25-03-user-ticket-flagged-*, -e-f25-11-triage-triaged-*, -acknowledged-*, -late-*, -resolved-* (badges Late, Flagged, Triaged, Acknowledged, Resolved; Resolved is read-only)
- UC-F25-21: docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md
- BR-F25-14: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md (critical 4 hours and 2 days; high 1 day and 10 days; normal 5 days and the next release; low: next release; past target: flagged)
- E-F25-03: docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md; E-F25-11: docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md
- D120: docs/specs/06-decisions/ux/d120-png-mockups.md; D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md; performance budget: docs/specs/05-non-functional/performance.md

API contract stubbed with page.route (assumed, shared by the plan): GET /v1/triages?view=open&sort=priority&order=asc&limit=50 (plus cursor) -> 200 {"items": [{"ticket": int, "title": str, "severity": "critical"|"high"|"normal"|"low", "priority": int, "acknowledge_by": ISO 8601 or null, "resolve_by": ISO 8601 or null, "state": "triaged"|"acknowledged"|"late"|"resolved", "flagged": bool, "confirmed": bool}], "total": int, "late_count": int, "critical_count": int, "facets": {}, "next_cursor": str or null, "read_only": bool}; POST /v1/triages/{ticket}/confirm -> 200 one item with its targets set; PATCH /v1/triages/{ticket} {"severity": ...} or {"priority": int} -> 200 one item with its targets recomputed. The screen's route is /triage. The service computes the targets and the state; the screen shows them. A null acknowledge_by shows '-' and a null resolve_by shows 'next release'.

Files: e2e/fixtures/triageBoardApi.ts (stubs and recorded requests: #313 'Invoices fail to send' critical, priority 1, 40 companies, ack by +4 h, resolve by +2 days; #320 'Label typo' low, priority 14, both targets null; a late flagged ticket; empty; delayed; problem answer; read_only) and e2e/intake/triage-board.e2e.ts. Import test and expect from the app's e2e/fixtures/test.ts (T1.09), and textOf from e2e/fixtures/texts.ts (written by K01 in this wave: `textOf(key: string, values?: Record<string, string | number>): string`, which reads src/locales/&lt;lang>.json for the project's locale).

Tests: one per state (normal with the rows sorted by priority, severity, targets and time left; empty; loading with placeholder rows and, after a 1.5 s delay, the progress line; error: a late ticket flagged with the badges Late and Flagged, plus a failed call that shows the D122 banner after one retry; read-only: no Confirm or severity field enabled; offline on a 390x844 viewport: banner, rows visible, actions disabled, no request sent); one per entity-state badge of the mock-ups; and the acceptance criteria: 1) #313 shows critical with the 4-hour and 2-day targets; 2) #320 shows low and 'next release'; 3) a ticket past its target shows Late, and the header counts it; 4) Confirm triage sends the confirm call and shows the returned targets; Change severity sends the PATCH and shows the recomputed targets; the change is announced in an aria-live region; 5) with the stub answering at once, the first rows show within 1000 ms of page.goto (D408).

Catalogue keys (written by K18): triageBoard.title, triageBoard.empty ('No ticket to triage'), triageBoard.lateCount ('Late: {count}'), triageBoard.criticalCount ('Critical: {count}'), triageBoard.column.ticket, .title, .severity, .priority, .acknowledgeBy, .resolveBy, .timeLeft, triageBoard.confirm ('Confirm triage'), triageBoard.changeSeverity ('Change severity'), triageBoard.nextRelease ('next release'), triageBoard.loading, triage.severity.critical, .high, .normal, .low, triage.state.triaged, .acknowledged, .late, .resolved, triage.flagged ('Flagged'), connection.lost. Use roles and accessible names. Compare content and structure with the mock-ups; no pixel snapshot.

### <a id="k03"></a>K03: Playwright tests of the list S-F25-L11 Triages in its states

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K17](#k17) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/lists/triages.e2e.ts`
- `frontend/devops/e2e/fixtures/triageListApi.ts`

**Done when:** `pnpm --filter ./frontend/devops exec eslint e2e/lists/triages.e2e.ts e2e/fixtures/triageListApi.ts` passes, and `pnpm --filter ./frontend/devops exec playwright test --config e2e/playwright.config.ts --list e2e/lists/triages.e2e.ts` lists tests for the states Loading, Listed, Filtered, No result, Empty, Selected and Error, and for saved views, sorting, inline edit, Open >, the phone drawer and the 1-second first page.

**Brief:**

Write the Playwright tests of the aggregated list S-F25-L11 Triages (TKT-21, tests first per TKT-4). They must fail until the list exists.

Specifications applied:
- S-F25-L11: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l11-triages.md (columns Ticket (link), State (badge: Triaged, Acknowledged, Resolved, Late), Severity, Priority (right-aligned), all sortable; facets Ticket, Severity, State counted on the visible rows; KPI strip: count of visible rows and Needs attention = count of Late; saved views All, Open (Triaged, Acknowledged, Late), Needs attention, Recently changed; inline edit of severity and priority unless the state locks it; Open > goes to S-F25-21; states Loading (KPI strip, facets and table as placeholders), Listed (first 50 rows of the saved view with KPI strip and facet counts), Filtered (chips and result count), No result ('Nothing matches these filters', with Clear filters), Empty, Selected (bulk bar with the actions allowed on every selected row), Error (the query failed, with Retry); on a phone the table scrolls sideways and the facet panel becomes a drawer; landmarks named, result count announced, each chip has its remove button)
- HTML mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l11-triages-u47-simpleerp-maintainer-desktop.html and -phone.html, s-f25-l11-triages-u13-owner-desktop.html and -phone.html, s-f25-l11-triages-u07-administrator-desktop.html and -phone.html
- E-F25-11: docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md (lifecycle: Triaged -> Acknowledged -> Resolved, Triaged or Acknowledged -> Late -> Resolved)
- BR-F25-14: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md
- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md, and the budget docs/specs/05-non-functional/performance.md (lists paged on the server, first page within 1 second)
- D120: docs/specs/06-decisions/ux/d120-png-mockups.md

API contract stubbed with page.route (assumed, shared by the plan): GET /v1/triages?view=all|open|needs-attention|recently-changed&severity=&state=&ticket=&sort=ticket|state|severity|priority&order=asc|desc&cursor=&limit=50 -> 200 {"items": [{"ticket", "title", "severity", "priority", "acknowledge_by", "resolve_by", "state", "flagged", "confirmed"}], "total": int, "late_count": int, "critical_count": int, "facets": {"ticket": {value: count}, "severity": {value: count}, "state": {value: count}}, "next_cursor": str or null, "read_only": bool}; PATCH /v1/triages/{ticket} with {"severity"}, {"priority"} or {"state": "acknowledged"|"resolved"} -> 200 one item. The list's route is /triages, and Open > goes to /triage.

Files: e2e/fixtures/triageListApi.ts (stubs with 60 rows over two pages, a filtered answer, an empty answer, a delayed answer, a problem answer, and recorded requests) and e2e/lists/triages.e2e.ts. Import test and expect from the app's e2e/fixtures/test.ts (T1.09), and textOf from e2e/fixtures/texts.ts (written by K01 in this wave: `textOf(key: string, values?: Record<string, string | number>): string`).

Tests: one per state, Loading, Listed (50 rows, KPI count and Needs attention, facet counts, and the request carries limit=50), Filtered (choosing a facet adds a chip with its remove button, sends the filter and shows the result count), No result (with Clear filters, which clears the chips), Empty, Selected (selecting rows shows the bulk bar; Change state offers only the allowed transitions), Error (with Retry, which calls again); plus each saved view sends its view parameter; sorting a column sends sort and order; inline edit of the severity sends the PATCH, and a Resolved row's cells are not editable; Open > navigates to the triage board; on a 390x844 viewport the facet panel opens as a drawer and gives the focus back to its button; with an immediate stub, the first page shows within 1000 ms (D408).

Catalogue keys (written by K18): triages.title, triages.kpi.count, triages.kpi.needsAttention, triages.view.all, .open, .needsAttention, .recentlyChanged, triages.facet.ticket, .severity, .state, triages.column.ticket, .state, .severity, .priority, triages.resultCount ('{count} of {total} results'), triages.noResult ('Nothing matches these filters'), triages.clearFilters ('Clear filters'), triages.empty, triages.retry ('Retry'), triages.open ('Open'), triages.bulk.changeState, triages.filters ('Filter'), triage.severity.*, triage.state.*. Use roles and accessible names; compare content and structure with the mock-ups, no pixel snapshot.

### <a id="k04"></a>K04: Vitest tests of the duplicates and triages API clients

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K08](#k08), [K09](#k09) |

**Files** (only this task may change them in its wave):

- `frontend/devops/tests/api/duplicates/duplicatesClient.test.ts`
- `frontend/devops/tests/api/triages/triagesClient.test.ts`
- `frontend/devops/tests/api/shared/standInDevops.ts`

**Done when:** `pnpm --filter ./frontend/devops exec eslint tests/api/duplicatesClient.test.ts tests/api/triagesClient.test.ts tests/api/standInDevops.ts` passes, and `pnpm --filter ./frontend/devops exec vitest run tests/api/duplicatesClient.test.ts tests/api/triagesClient.test.ts` fails only because src/api/duplicatesClient.ts and src/api/triagesClient.ts do not exist yet.

**Brief:**

Write the Vitest tests of the two API clients of the DevOps console, before they exist (TKT-4). Prefer real things to mocks: the tests talk to a local stand-in HTTP server, as frontend/backoffice/tests/api/platform/standInPlatform.ts does for the back office.

Specifications applied: UC-F25-04 docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-04-deduplicate-against-open-issues.md and UC-F25-21 docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md (a service that does not answer is retried first, then the D122 message), BR-F25-03 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md, BR-F25-14 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md, E-F25-02 docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md, E-F25-11 docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md, and D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md (lists paged on the server).

Modules under test (written by K08 and K09):
- src/api/duplicatesClient.ts: createDuplicatesClient({ baseUrl, fetch? }) with fetchDuplicates(requestId), linkDuplicate(requestId, ticket) and fileRequest(requestId), calling GET /v1/requests/{request_id}/duplicates, POST /v1/requests/{request_id}/duplicates/{ticket}/link and POST /v1/requests/{request_id}/file. The answers are mapped to camelCase types (src/api/types/duplicates.ts): { requestId, title, readOnly, candidates: [{ ticket, title, similarity, state, linked, unsure }] } and { ticket }.
- src/api/triagesClient.ts: createTriagesClient({ baseUrl, fetch? }) with listTriages(query: { view?, severity?, state?, ticket?, sort?, order?, cursor?, limit? }) calling GET /v1/triages (limit 50 by default, only the set parameters sent), confirmTriage(ticket) calling POST /v1/triages/{ticket}/confirm, and updateTriage(ticket, change: { severity? , priority?, state? }) calling PATCH /v1/triages/{ticket}. The answers are mapped to camelCase types (src/api/types/triages.ts): items { ticket, title, severity, priority, acknowledgeBy: string | null, resolveBy: string | null, state, flagged, confirmed } and the page { items, total, lateCount, criticalCount, facets, nextCursor, readOnly }.
- Both clients retry once on a network failure or a 5xx answer, then reject with the error of @simpleerp/api-client's toApiError (ApiProblemError for application/problem+json, ApiUnexpectedResponseError otherwise). A 4xx is never retried.

Files: tests/api/standInDevops.ts exports `startStandInDevops(handlers: Record<string, (request: { method: string; path: string; query: URLSearchParams; body: unknown }) => { status: number; body?: unknown; contentType?: string }>): Promise<{ url: string; requests: { method: string; path: string; query: URLSearchParams; body: unknown }[]; close(): Promise<void> }>`, where the keys are 'METHOD /path'. K05 imports it with this exact interface. tests/api/duplicatesClient.test.ts and tests/api/triagesClient.test.ts each hold one describe per client: the paths and methods, the mapping of each field, the default limit 50 and the parameters sent, the single retry on a 5xx and a closed connection, no retry on a 4xx, the problem error kept with its code. Name the tests as sentences.

### <a id="k05"></a>K05: Vitest tests of the duplicates, triage board and triage list stores

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K12](#k12), [K13](#k13), [K14](#k14) |

**Files** (only this task may change them in its wave):

- `frontend/devops/tests/stores/duplicates/duplicates.test.ts`
- `frontend/devops/tests/stores/triageBoard/triageBoard.test.ts`
- `frontend/devops/tests/stores/triageList/triageList.test.ts`

**Done when:** `pnpm --filter ./frontend/devops exec eslint tests/stores/duplicates.test.ts tests/stores/triageBoard.test.ts tests/stores/triageList.test.ts` passes, and `pnpm --filter ./frontend/devops exec vitest run tests/stores` fails only because the stores (and the clients) do not exist yet.

**Brief:**

Write the Vitest tests of the three Pinia stores behind the screens, before they exist (TKT-4). Each store uses the real client against the stand-in server tests/api/standInDevops.ts, written by K04 in this wave with this exact interface: `startStandInDevops(handlers: Record<string, (request: { method; path; query: URLSearchParams; body }) => { status: number; body?: unknown; contentType?: string }>): Promise<{ url: string; requests: {...}[]; close(): Promise<void> }>`, keyed 'METHOD /path'. The clients are those of K08 and K09: createDuplicatesClient({ baseUrl }) and createTriagesClient({ baseUrl }), on the API GET /v1/requests/{request_id}/duplicates, POST .../duplicates/{ticket}/link, POST /v1/requests/{request_id}/file, GET /v1/triages, POST /v1/triages/{ticket}/confirm and PATCH /v1/triages/{ticket}.

Specifications applied: S-F25-04 docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-04-duplicates.md, S-F25-21 docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-21-triage-board.md, S-F25-L11 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l11-triages.md, UC-F25-04 docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-04-deduplicate-against-open-issues.md, UC-F25-21 docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md, BR-F25-03 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md, BR-F25-14 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md, E-F25-11 docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md, D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md.

Stores under test, each built with defineStore and a client given through an `init(client)` action:
- src/stores/duplicates.ts, useDuplicatesStore: state status ('idle'|'loading'|'ready'|'error'), request, candidates, readOnly, error; actions load(requestId), link(ticket) (the candidate becomes linked; the request is never filed afterwards), file() (sets filedTicket); getters isEmpty, actionsEnabled(online: boolean) (false when offline, readOnly or the candidate is linked).
- src/stores/triageBoard.ts, useTriageBoardStore: load() asks view=open, sort=priority, order=asc, limit=50; rows sorted by priority; lateCount and criticalCount from the answer; confirm(ticket) and changeSeverity(ticket, severity) replace the row with the answer (targets set or recomputed) and set lastAnnouncement to the change for the aria-live region; actions refused while offline (nothing is queued and no call is sent).
- src/stores/triageList.ts, useTriageListStore: view, filters (chips), sort and order, selection; load() sends them with limit 50; loadMore() uses nextCursor; clearFilters(); toggle selection; allowedTransitions(selected) as the lifecycle allows (triaged -> acknowledged; acknowledged -> resolved; late -> resolved; resolved -> none), intersected over the selection; updateCell(ticket, { severity } or { priority }) refused for a resolved row; kpi { count, needsAttention }.
Each file has one describe per store, with tests named as sentences, covering each action, the error status after the client rejects, and the offline refusal.

### <a id="k06"></a>K06: Vitest tests of the target and time-left formatters

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K10](#k10) |

**Files** (only this task may change them in its wave):

- `frontend/devops/tests/format/formatTarget.test.ts`
- `frontend/devops/tests/format/formatTimeLeft.test.ts`

**Done when:** `pnpm --filter ./frontend/devops exec eslint tests/format/formatTarget.test.ts tests/format/formatTimeLeft.test.ts` passes, and `pnpm --filter ./frontend/devops exec vitest run tests/format` fails only because src/format/formatTarget.ts and src/format/formatTimeLeft.ts do not exist yet.

**Brief:**

Write the Vitest tests of two pure formatters of the triage board, before they exist (TKT-4), with a fixed clock: no test reads the real time.

Specifications applied: S-F25-21 docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-21-triage-board.md (wireframe: Ack by '13:00' or '-', Resolve by '2026-11-14' or 'next release'; tickets with triage and time left), BR-F25-14 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md (critical 4 hours and 2 days, high 1 day and 10 days, normal 5 days and the next release, low next release), E-F25-11 docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md (acknowledge by, resolve by: date and time), UC-F25-21 docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md.

Functions under test (written by K10):
- src/format/formatTarget.ts: `formatTarget(target: string | null, kind: 'acknowledge' | 'resolve', now: Date, locale: string): string`: an ISO 8601 target on the same day as now shows the time only (HH:mm, '13:00'); another day shows the date (YYYY-MM-DD in en-GB, the locale's date in fr-FR); a null acknowledge target shows '-', a null resolve target returns the key 'triageBoard.nextRelease' for the caller to translate.
- src/format/formatTimeLeft.ts: `formatTimeLeft(target: string | null, now: Date, locale: string): string | null`: the time between now and the target in its two largest units with Intl ('3 h 20 min', '2 d 4 h' or their fr-FR forms); null for a null target or a past one (the Late badge comes from the service's state, the screen never decides Late itself).
Test the cases of BR-F25-14 (now 2026-11-12 09:00 with targets +4 h and +2 days), a null target of each kind, a past target, the two locales en-GB and fr-FR, and the passage over midnight.

### <a id="k07"></a>K07: Vitest tests of the connection composable and the loading and offline components

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K11](#k11) |

**Files** (only this task may change them in its wave):

- `frontend/devops/tests/composables/connection/useConnection.test.ts`
- `frontend/devops/tests/components/shared/OfflineBanner.spec.ts`
- `frontend/devops/tests/components/shared/PlaceholderRows.spec.ts`
- `frontend/devops/tests/components/shared/LoadProgress.spec.ts`

**Done when:** `pnpm --filter ./frontend/devops exec eslint tests/composables/useConnection.test.ts tests/components/states` passes, and `pnpm --filter ./frontend/devops exec vitest run tests/composables tests/components/states` fails only because the units under test do not exist yet.

**Brief:**

Write the Vitest tests (jsdom, @vue/test-utils) of the pieces the three screens share for their loading and offline states, before they exist (TKT-4).

Specifications applied: S-F25-04 docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-04-duplicates.md and S-F25-21 docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-21-triage-board.md (Loading: the frame and titles show at once with placeholder rows; within 1 second the data replaces them, and a longer load shows a progress line saying what loads. Offline: a banner says the connection is lost; what is on screen stays visible, every action is disabled and nothing is queued until the connection is back), S-F25-L11 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l11-triages.md (Loading: the KPI strip, the facets and the table as placeholders), D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md. Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-04-duplicates-loading-desktop.html, s-f25-04-duplicates-offline-phone.html, s-f25-21-triage-board-loading-desktop.html, s-f25-21-triage-board-offline-phone.html.

Units under test (written by K11):
- src/composables/useConnection.ts: `useConnection(): { online: Readonly<Ref<boolean>> }`, from navigator.onLine, updated by the window's online and offline events, the listeners removed when the component's scope ends.
- src/components/states/OfflineBanner.vue: renders nothing online; offline, a banner with role 'status' and the text of the i18n key connection.lost.
- src/components/states/PlaceholderRows.vue: props rows (number, default 5) and columns (number); renders that many placeholder table rows with aria-hidden, inside a tbody marked aria-busy.
- src/components/states/LoadProgress.vue: props label (string) and delayMs (number, default 1000); renders nothing before delayMs, then a progressbar with the accessible name label (use fake timers).
Mount with a minimal createI18n holding connection.lost. Tests are named as sentences.

### <a id="k08"></a>K08: Duplicates API client

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 2 | [K04](#k04) | [K12](#k12) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/api/duplicates/duplicatesClient.ts`
- `frontend/devops/src/api/duplicates/duplicatesTypes.ts`
- `frontend/devops/package.json`
- `pnpm-lock.yaml`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/api/duplicatesClient.test.ts` passes, and `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` report nothing in these two files.

**Brief:**

Write the API client of the Duplicates screen in frontend/devops, so that tests/api/duplicatesClient.test.ts (K04) passes.

Specifications applied: UC-F25-04 docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-04-deduplicate-against-open-issues.md (search, compare, link as a voice or file; a service that does not answer is retried first, then the D122 message), BR-F25-03 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md, E-F25-02 docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md, and the layout of D438 docs/specs/06-decisions/technical/d438-repository-layout.md and D407 docs/specs/06-decisions/technical/d407-front-end.md (Vue 3, TypeScript, @simpleerp packages).

- src/api/types/duplicates.ts: the types DuplicateCandidate { ticket: number; title: string; similarity: number; state: 'active'; linked: boolean; unsure: boolean }, DuplicatesAnswer { requestId; title; readOnly; candidates }, FiledRequest { ticket }.
- src/api/duplicatesClient.ts: createDuplicatesClient({ baseUrl, fetch? }) returning fetchDuplicates(requestId), linkDuplicate(requestId, ticket), fileRequest(requestId), on GET /v1/requests/{request_id}/duplicates, POST /v1/requests/{request_id}/duplicates/{ticket}/link and POST /v1/requests/{request_id}/file (contract assumed for this ticket; the snake_case answer is mapped to camelCase). It retries once on a network failure or a 5xx, never on a 4xx, then rejects with toApiError of @simpleerp/api-client. The default baseUrl is window.location.origin, where the image proxies /v1/ to the devops service, as the app of T1.09 does.
Each exported function has a TSDoc comment. Write British English and no em dash.

Plan change approved by the person on 2026-11-29 (TKT-11): you also own `frontend/devops/package.json` and `pnpm-lock.yaml`. Add `"@simpleerp/api-client": "workspace:*"` to the dependencies of `frontend/devops/package.json`, as `frontend/backoffice/package.json` has it, and refresh `pnpm-lock.yaml` with `pnpm install` from the repository root, so that both API clients can import `toApiError`. Change nothing else in those files.

### <a id="k09"></a>K09: Triages API client

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 2 | [K04](#k04) | [K13](#k13), [K14](#k14) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/api/triages/triagesClient.ts`
- `frontend/devops/src/api/triages/triagesTypes.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/api/triagesClient.test.ts` passes, and `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` report nothing in these two files.

**Brief:**

Write the API client of the Triage board and the Triages list in frontend/devops, so that tests/api/triagesClient.test.ts (K04) passes.

Specifications applied: UC-F25-21 docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md (confirm or change, targets set; any step retried first then D122), BR-F25-14 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md, E-F25-11 docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md (ticket, severity critical/high/normal/low, priority, acknowledge by, resolve by, state), E-F25-03 docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md, S-F25-L11 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l11-triages.md (saved views, facets, sorting), D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md (lists paged on the server, 50 rows a page), D407 docs/specs/06-decisions/technical/d407-front-end.md.

- src/api/types/triages.ts: Severity, TriageState ('triaged'|'acknowledged'|'late'|'resolved'), TriageView ('all'|'open'|'needs-attention'|'recently-changed'), Triage { ticket; title; severity; priority; acknowledgeBy: string | null; resolveBy: string | null; state; flagged; confirmed }, TriagePage { items; total; lateCount; criticalCount; facets: Record&lt;'ticket'|'severity'|'state', Record&lt;string, number>>; nextCursor: string | null; readOnly }, TriageQuery, TriageChange ({ severity } | { priority } | { state }).
- src/api/triagesClient.ts: createTriagesClient({ baseUrl, fetch? }) returning listTriages(query) on GET /v1/triages (limit 50 by default, only the set parameters sent), confirmTriage(ticket) on POST /v1/triages/{ticket}/confirm and updateTriage(ticket, change) on PATCH /v1/triages/{ticket} (contract assumed for this ticket; snake_case answers mapped to camelCase). It retries once on a network failure or a 5xx, never on a 4xx, then rejects with toApiError of @simpleerp/api-client. The default baseUrl is window.location.origin.
The front end never computes a target or the Late state: it shows what the service returns (T1.11 computes them). Each export has a TSDoc comment; British English, no em dash.

### <a id="k10"></a>K10: Target and time-left formatters

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 2 | [K06](#k06) | [K16](#k16) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/format/formatTarget.ts`
- `frontend/devops/src/format/formatTimeLeft.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/format` passes, and `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` report nothing in these two files.

**Brief:**

Write the two pure formatters of the triage board in frontend/devops, so that tests/format/formatTarget.test.ts and tests/format/formatTimeLeft.test.ts (K06) pass.

Specifications applied: S-F25-21 docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-21-triage-board.md (wireframe 'Ack by 13:00 or -', 'Resolve by 2026-11-14 or next release', the time left), BR-F25-14 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md, E-F25-11 docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md, UC-F25-21 docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md.

- src/format/formatTarget.ts: `formatTarget(target: string | null, kind: 'acknowledge' | 'resolve', now: Date, locale: string): string`: same day as now: HH:mm; another day: the date (YYYY-MM-DD in en-GB, the locale's short date otherwise); null acknowledge: '-'; null resolve: the key 'triageBoard.nextRelease', translated by the caller.
- src/format/formatTimeLeft.ts: `formatTimeLeft(target: string | null, now: Date, locale: string): string | null`: the two largest units (days, hours, minutes) through Intl; null for a null or past target.
Both take the clock as an argument and read no global time. TSDoc on each export; British English, no em dash.

### <a id="k11"></a>K11: Connection composable, offline banner, placeholder rows and load progress

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 2 | [K07](#k07) | [K15](#k15), [K16](#k16), [K17](#k17) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/composables/connection/useConnection.ts`
- `frontend/devops/src/components/shared/OfflineBanner.vue`
- `frontend/devops/src/components/shared/PlaceholderRows.vue`
- `frontend/devops/src/components/shared/LoadProgress.vue`
- `frontend/devops/vite.config.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/composables tests/components/states` passes, and `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` report nothing in these four files.

**Brief:**

Write the pieces the three screens share for their loading and offline states, in frontend/devops, so that the tests of K07 (tests/composables/useConnection.test.ts and tests/components/states/*.spec.ts) pass.

Specifications applied: S-F25-04 docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-04-duplicates.md and S-F25-21 docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-21-triage-board.md (Loading and Offline states, quoted in K07), S-F25-L11 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l11-triages.md (Loading: placeholders), D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md, D407 docs/specs/06-decisions/technical/d407-front-end.md (components built on the design tokens of @simpleerp/tokens). Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-04-duplicates-loading-desktop.html, s-f25-04-duplicates-offline-phone.html, s-f25-21-triage-board-loading-desktop.html, s-f25-21-triage-board-offline-phone.html (the warning banner and the placeholder rows they draw).

- src/composables/useConnection.ts: useConnection() -> { online } from navigator.onLine and the window's online and offline events, the listeners removed with onScopeDispose.
- src/components/states/OfflineBanner.vue: nothing online; offline, a banner with role 'status', a lucide icon and the text t('connection.lost'), coloured with the warning tokens.
- src/components/states/PlaceholderRows.vue: props rows (default 5) and columns; placeholder rows, aria-hidden, in a tbody with aria-busy.
- src/components/states/LoadProgress.vue: props label and delayMs (default 1000); after delayMs, a progressbar named by label.
Use only tokens, no hard-coded colour. If the app of T1.09 already holds the same pieces, report it as a choice in your result (TKT-14) instead of changing its files. British English, no em dash.

Plan change approved by the person on 2026-11-29 (TKT-11): you also own `frontend/devops/vite.config.ts`. Widen vitest's `test.include` from `tests/**/*.test.ts` to `tests/**/*.{test,spec}.ts`, so that K07's three component specs run. Change nothing else in that file.

### <a id="k12"></a>K12: Duplicates store

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K05](#k05), [K08](#k08) | [K15](#k15) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/stores/duplicates/duplicates.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/stores/duplicates.test.ts` passes, and `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` report nothing in src/stores/duplicates.ts.

**Brief:**

Write the Pinia store of the Duplicates screen, useDuplicatesStore in src/stores/duplicates.ts of frontend/devops, so that tests/stores/duplicates.test.ts (K05) passes. It uses the client of K08 (src/api/duplicatesClient.ts, src/api/types/duplicates.ts), given through init(client), and a client made with createDuplicatesClient() by default.

Specifications applied: S-F25-04 docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-04-duplicates.md, UC-F25-04 docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-04-deduplicate-against-open-issues.md (link as a voice or file; unsure: the maintainer decides; any step retried first, then D122 with what was shown kept), BR-F25-03 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md (linked, not filed twice), E-F25-02 docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md.

State: status ('idle'|'loading'|'ready'|'error'), request, candidates, readOnly, error, filedTicket. Actions: load(requestId); link(ticket), after which the request is never filed; file(). Getters: isEmpty; actionsEnabled(online), false when offline, read-only or linked. An error keeps the candidates already shown. Calls made while offline are refused, never queued. TSDoc on the store; British English, no em dash.

### <a id="k13"></a>K13: Triage board store

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K05](#k05), [K09](#k09) | [K16](#k16) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/stores/triageBoard/triageBoard.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/stores/triageBoard.test.ts` passes, and `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` report nothing in src/stores/triageBoard.ts.

**Brief:**

Write the Pinia store of the Triage board, useTriageBoardStore in src/stores/triageBoard.ts of frontend/devops, so that tests/stores/triageBoard.test.ts (K05) passes. It uses the client of K09 (src/api/triagesClient.ts, src/api/types/triages.ts), given through init(client), and createTriagesClient() by default.

Specifications applied: S-F25-21 docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-21-triage-board.md (tickets by priority; Late and Critical counts; Confirm triage -> targets set; Change severity -> targets recomputed; status changes announced), UC-F25-21 docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md, BR-F25-14 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md, E-F25-11 docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md, D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md (first page of 50 within 1 second).

load() asks view 'open', sort 'priority', order 'asc', limit 50; rows sorted by priority; lateCount, criticalCount and readOnly from the answer. confirm(ticket) and changeSeverity(ticket, severity) replace the row with the service's answer and set lastAnnouncement for the aria-live region. Actions are refused offline or read-only, never queued. The store never computes a target or Late. TSDoc; British English, no em dash.

### <a id="k14"></a>K14: Triage list store

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K05](#k05), [K09](#k09) | [K17](#k17) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/stores/triageList/triageList.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/stores/triageList.test.ts` passes, and `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` report nothing in src/stores/triageList.ts.

**Brief:**

Write the Pinia store of the list S-F25-L11 Triages, useTriageListStore in src/stores/triageList.ts of frontend/devops, so that tests/stores/triageList.test.ts (K05) passes. It uses the client of K09 (src/api/triagesClient.ts), given through init(client), and createTriagesClient() by default.

Specifications applied: S-F25-L11 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l11-triages.md (saved views All, Open, Needs attention, Recently changed; facets Ticket, Severity, State; KPI strip count and Needs attention; sortable columns; inline edit of severity and priority unless the state locks it; bulk Change state with allowed transitions only; Clear filters), E-F25-11 docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md (lifecycle), BR-F25-14 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md, D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md and docs/specs/05-non-functional/performance.md (paged on the server, 50 rows).

State: view, filters (chips by facet), sort, order, rows, total, facets, kpi { count, needsAttention }, nextCursor, selection, status, error, readOnly. Actions: load() (sends view, filters, sort, order and limit 50), loadMore() (nextCursor), setView, addFilter, removeFilter, clearFilters, setSort, toggleSelection, changeState(state) for the selection, updateCell(ticket, { severity } or { priority }), refused on a resolved row. Getter allowedTransitions: triaged -> acknowledged, acknowledged -> resolved, late -> resolved, resolved -> none, intersected over the selection. TSDoc; British English, no em dash.

### <a id="k15"></a>K15: Duplicates screen S-F25-04

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 4 | [K01](#k01), [K11](#k11), [K12](#k12) | [K18](#k18) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/duplicates/DuplicatesView.vue`
- `frontend/devops/src/components/duplicates/DuplicateRow.vue`

**Done when:** `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass with the two files, and every role, name and text that e2e/intake/duplicates.e2e.ts looks for is rendered by them (checked by K18's Playwright run).

**Brief:**

Build the screen S-F25-04 Duplicates of frontend/devops, as its screen page and HTML mock-ups show, for the Playwright tests of K01 (e2e/intake/duplicates.e2e.ts and its fixture e2e/fixtures/duplicatesApi.ts).

Specifications applied: S-F25-04 docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-04-duplicates.md (states Normal, Empty 'No duplicate', Loading, Error D122, Read-only: linked ones read-only, Offline; components C-03 Data table, C-02 Form field, C-10 Empty state; labelled controls, states as text; desktop, also on the phone); mock-ups docs/specs/04-ux/mockups/src/f25-devops-agents/01-intake/u47-simpleerp-maintainer/4-duplicates-desktop.html, 4-duplicates-phone.html, docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-04-duplicates-{empty,loading,read-only}-desktop.html, s-f25-04-duplicates-offline-phone.html, states/u47-simpleerp-maintainer/s-f25-04-duplicates-e-f25-02-user-feature-active-desktop.html; UC-F25-04 docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-04-deduplicate-against-open-issues.md; BR-F25-03 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md; E-F25-02 docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md; D120 docs/specs/06-decisions/ux/d120-png-mockups.md; D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md; D407 docs/specs/06-decisions/technical/d407-front-end.md; AGENT.md 'Front ends'.

- src/views/intake/DuplicatesView.vue: reads requestId from the route /requests/:requestId/duplicates (added by K18), uses useDuplicatesStore (K12) and useConnection, OfflineBanner, PlaceholderRows and LoadProgress (K11, label t('duplicates.loading')); the D122 error with the app's error pattern (ErrorBanner of @simpleerp/ui or the app's error outlet, as T1.09 does); an empty state with 'No duplicate' and File as new; the similarity as a percentage text; an unsure candidate with the duplicates.unsure notice and both actions.
- src/components/duplicates/DuplicateRow.vue: one candidate row: ticket, title, similarity, the badge Active, the Link as a voice action or the Linked state, every action disabled offline or read-only.
Use the catalogue keys duplicates.title, duplicates.empty, duplicates.similarity, duplicates.link, duplicates.file, duplicates.linked, duplicates.unsure, duplicates.loading, userFeature.state.active, connection.lost; K18 writes them in en.json and fr.json and adds the route, so the Playwright tests pass only after K18. Tokens only, no hard-coded colour. British English, no em dash.

### <a id="k16"></a>K16: Triage board screen S-F25-21

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 4 | [K02](#k02), [K10](#k10), [K11](#k11), [K13](#k13) | [K18](#k18) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/triageBoard/TriageBoardView.vue`
- `frontend/devops/src/components/triage/TriageRow.vue`
- `frontend/devops/src/components/triage/SeveritySelect.vue`
- `frontend/devops/src/components/triage/TriageBadges.vue`

**Done when:** `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass with the four files, and every role, name and text that e2e/intake/triage-board.e2e.ts looks for is rendered by them (checked by K18's Playwright run).

**Brief:**

Build the screen S-F25-21 Triage board of frontend/devops, as its screen page and HTML mock-ups show, for the Playwright tests of K02 (e2e/intake/triage-board.e2e.ts, e2e/fixtures/triageBoardApi.ts).

Specifications applied: S-F25-21 docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-21-triage-board.md (header Late and Critical counts; columns Ticket, Title, Severity (editable list), Priority, Ack by, Resolve by, time left; row actions Confirm triage and Change severity; states Normal, Empty 'No ticket to triage', Loading, Error: a ticket late, flagged, Read-only: hosting engineers read, Offline; keyboard order follows the reading order, every control labelled, states as text, status changes announced); mock-ups docs/specs/04-ux/mockups/src/f25-devops-agents/01-intake/u47-simpleerp-maintainer/5-triage-board-desktop.html and -phone.html, docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-21-triage-board-{empty,loading,read-only}-desktop.html, -offline-phone.html, and states/u47-simpleerp-maintainer/s-f25-21-triage-board-e-f25-03-user-ticket-{late,flagged}-*.html and -e-f25-11-triage-{triaged,acknowledged,late,resolved}-*.html; UC-F25-21 docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md; BR-F25-14 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md; E-F25-03 docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md; E-F25-11 docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md; D120 docs/specs/06-decisions/ux/d120-png-mockups.md; D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md and docs/specs/05-non-functional/performance.md (first page within 1 second); D407 docs/specs/06-decisions/technical/d407-front-end.md.

- src/views/intake/TriageBoardView.vue: route /triage (added by K18); useTriageBoardStore (K13); header counts; the table; an aria-live region showing the store's lastAnnouncement; OfflineBanner, PlaceholderRows, LoadProgress (K11, label t('triageBoard.loading')); the D122 error pattern for a failed call; the empty state.
- src/components/triage/TriageRow.vue: one row, with targets through formatTarget and formatTimeLeft (K10) and the current clock, Confirm triage, the severity select, all disabled offline, read-only or resolved.
- src/components/triage/SeveritySelect.vue: the labelled select of critical, high, normal, low.
- src/components/triage/TriageBadges.vue: the state badge (Triaged, Acknowledged, Late, Resolved) and Flagged, as text and colour tokens.
The screen shows the service's targets and Late state; it never computes them. Use the catalogue keys triageBoard.*, triage.severity.*, triage.state.*, triage.flagged and connection.lost listed in K02's brief; K18 writes them and the route. Tokens only. British English, no em dash.

### <a id="k17"></a>K17: Triages list S-F25-L11

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 4 | [K03](#k03), [K11](#k11), [K14](#k14) | [K18](#k18) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/triages/TriagesListView.vue`
- `frontend/devops/src/components/triageList/TriageFacets.vue`
- `frontend/devops/src/components/triageList/TriageKpiStrip.vue`
- `frontend/devops/src/components/triageList/TriageBulkBar.vue`
- `frontend/devops/src/components/triageList/TriageListTable.vue`

**Done when:** `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass with the five files, and every role, name and text that e2e/lists/triages.e2e.ts looks for is rendered by them (checked by K18's Playwright run).

**Brief:**

Build the aggregated list S-F25-L11 Triages of frontend/devops, as its page and mock-ups show, for the Playwright tests of K03 (e2e/lists/triages.e2e.ts, e2e/fixtures/triageListApi.ts).

Specifications applied: S-F25-L11 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l11-triages.md (columns, facets, KPI strip, saved views, inline edit, Open > to S-F25-21, states Loading, Listed, Filtered, No result, Empty, Selected, Error; phone: table scrolls sideways, facet panel as a drawer; named landmarks, result count announced, chip remove buttons, the drawer returns the focus to its button; components C-03 Data table, C-15 Facet panel, C-16 KPI strip); mock-ups docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l11-triages-u47-simpleerp-maintainer-{desktop,phone}.html, -u13-owner-*, -u07-administrator-*; E-F25-11 docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md; BR-F25-14 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md; D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md and docs/specs/05-non-functional/performance.md (paged on the server, first page within 1 second); D120 docs/specs/06-decisions/ux/d120-png-mockups.md; D407 docs/specs/06-decisions/technical/d407-front-end.md.

- src/views/lists/TriagesListView.vue: route /triages (added by K18); useTriageListStore (K14); saved-view picker; chips; the result count in an aria-live region; Load more on nextCursor; the D122 error with Retry; No result with Clear filters; Empty; OfflineBanner and placeholders (K11).
- src/components/triage-list/TriageFacets.vue: the facet panel (Ticket, Severity, State with counts), a drawer on a phone that gives the focus back to its button.
- src/components/triage-list/TriageKpiStrip.vue: count and Needs attention.
- src/components/triage-list/TriageBulkBar.vue: the selection count and Change state with the allowed transitions only.
- src/components/triage-list/TriageListTable.vue: sortable columns, row selection, inline severity and priority edit (locked on a resolved row), and Open > to the triage board.
This ticket's list does not build New triage, Tag, Delete, Export, Ask about this list or the default chart: they need capabilities that do not exist yet (record pages, audit T3, the assistant D489, charts C-09). They are a follow-up for the reviewer, not hidden. Use the catalogue keys triages.*, triage.severity.*, triage.state.* listed in K03's brief; K18 writes them and the route. Tokens only. British English, no em dash.

### <a id="k18"></a>K18: Routes, menu entries and en and fr catalogues of the three screens

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 5 | [K15](#k15), [K16](#k16), [K17](#k17) | [K19](#k19) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/router/routes.ts`
- `frontend/devops/src/navigation/items.ts`
- `frontend/devops/src/locales/duplicates/duplicates.en.json`
- `frontend/devops/src/locales/triageBoard/triageBoard.en.json`
- `frontend/devops/src/locales/triages/triages.en.json`
- `frontend/devops/src/locales/shared/common.en.json`
- `frontend/devops/src/locales/duplicates/duplicates.fr.json`
- `frontend/devops/src/locales/triageBoard/triageBoard.fr.json`
- `frontend/devops/src/locales/triages/triages.fr.json`
- `frontend/devops/src/locales/shared/common.fr.json`

**Done when:** `pnpm --filter ./frontend/devops run lint`, `pnpm --filter ./frontend/devops run typecheck` and `pnpm --filter ./frontend/devops run test` pass, and with the images started by `docker compose -f compose.e2e.yaml up -d --build`, `pnpm --filter ./frontend/devops exec playwright test --config e2e/playwright.config.ts e2e/intake/duplicates.e2e.ts e2e/intake/triage-board.e2e.ts e2e/lists/triages.e2e.ts` passes in every project of the config; the stack is stopped afterwards (TKT-27).

**Brief:**

Wire the three screens into the app of frontend/devops delivered by T1.09, and give them their texts, so that every test of the ticket passes.

Specifications applied: S-F25-04 docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-04-duplicates.md (entry: DevOps agents in the menu), S-F25-21 docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-21-triage-board.md (entry: Maintainer space, Triage), S-F25-L11 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l11-triages.md (menu DevOps agents (hosted edition) > Triages; Open > to S-F25-21), FL-F25-01 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md, UC-F25-04 docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-04-deduplicate-against-open-issues.md, UC-F25-21 docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md, BR-F25-03 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md, BR-F25-14 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md, D120 docs/specs/06-decisions/ux/d120-png-mockups.md, D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md.

- src/router/routes.ts: lazy routes /requests/:requestId/duplicates (DuplicatesView, K15), /triage (TriageBoardView, K16) and /triages (TriagesListView, K17), each with its titleKey, before the catch-all.
- src/navigation/items.ts: the menu entries Triage board and Triages, beside T1.09's.
- src/locales/en.json and fr.json: every key the views and the e2e tests use (grep t('...') in src/views/intake, src/views/lists, src/components/duplicates, src/components/triage, src/components/triage-list, src/components/states, and textOf('...') in e2e/), with the same keys in both files: duplicates.*, triageBoard.*, triages.*, triage.severity.*, triage.state.*, triage.flagged, userFeature.state.active, connection.lost, and the nav and title keys. English texts quoted by the specifications are kept word for word ('No duplicate', 'No ticket to triage', 'Nothing matches these filters', 'Clear filters', 'Late', 'Flagged', 'Active', 'Triaged', 'Acknowledged', 'Resolved', 'next release', 'Confirm triage', 'Change severity', 'Late: {count}', 'Critical: {count}'); French texts are their translation. Keep the keys T1.09 wrote.
These are the only files of the app's shared wiring this ticket changes. If they are not where T1.09 put them, report blocked with the real paths (TKT-19) rather than create a second router.

Plan change approved by the person on 2026-11-29 (TKT-11): the catalogues are folders, `frontend/devops/src/locales/en/*.json` and `fr/*.json`, loaded by the glob `../locales/*/*.json` of `src/i18n/createDevopsI18n.ts`; there is no `en.json` or `fr.json`. Write the keys of the three screens into new namespace files `src/locales/{en,fr}/duplicates.json`, `triageBoard.json` and `triages.json`, and add `connection.lost` (en: "The connection is lost", with its French translation) to the existing `src/locales/{en,fr}/common.json`. Keep the key paths the screens already use, and change nothing else in `common.json`.

### <a id="k19"></a>K19: READMEs of frontend/devops and frontend

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 6 | [K18](#k18) | none |

**Files** (only this task may change them in its wave):

- `frontend/devops/README.md`
- `frontend/devops/.graphify/`
- `frontend/README.md`
- `frontend/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder frontend/devops` and `python3 .claude/scripts/docs/readmes.py check --folder frontend` print nothing.

**Brief:**

Update the README of frontend/devops, and the README of the folder above it, frontend/, for the three screens this ticket adds, with the readme skill (.claude/skills/readme/) and TKT-29: the header of the root README, a status callout, the table of contents, 🔭 Overview, 💼 Business logic, ⚙️ How it works (with a Mermaid diagram), 🕸️ Code graph and 📁 Structure in this order, then Usage, Configuration, Testing and Related documentation as they apply.

What to explain, from the code only (TKT-8):
- Business logic: duplicates are linked to an open USER ticket as a new voice, never filed twice, and an unsure match goes to the maintainer (BR-F25-03 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md, UC-F25-04 docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-04-deduplicate-against-open-issues.md). Each USER ticket has a severity, a priority and targets with the time left, and late tickets are flagged (BR-F25-14 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md, UC-F25-21 docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md, E-F25-11 docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md). The screens are S-F25-04 docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-04-duplicates.md, S-F25-21 docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-21-triage-board.md and S-F25-L11 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l11-triages.md. The first page shows within 1 second (D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md).
- How it works, each step linked to its file: route -> view -> Pinia store -> API client -> /v1 of the devops service; the loading, error and offline pieces of src/components/states/; the formatters of src/format/. The service computes the targets and the Late state (T1.11) and the agents propose them (T1.16).
- Structure: the tree of the new folders src/api/, src/stores/, src/format/, src/composables/, src/components/{states,duplicates,triage,triage-list}/, src/views/{intake,lists}/, tests/ and e2e/, one comment per entry.
- Testing: Vitest in tests/ and Playwright in e2e/ against the images of compose.e2e.yaml.
- Where it lives: the repository layout docs/technical/architecture/repository-layout.md ('Outside this repository: the closed hosted services (D388, D415)') and docs/technical/security/supply-chain-and-licences.md. Say plainly that the folder belongs to the closed service's repository, as the ticket says.
Redraw both graphs with `python3 .claude/scripts/docs/readmes.py graph --folder frontend/devops` and `python3 .claude/scripts/docs/readmes.py graph --folder frontend`. Change frontend/README.md only where it describes frontend/devops. British English, no em dash.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Playwright tests of S-F25-04 Duplicates in every state",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/intake/duplicates.e2e.ts",
      "frontend/devops/e2e/fixtures/duplicatesApi.ts",
      "frontend/devops/e2e/fixtures/texts.ts"
    ],
    "brief": "Write the Playwright tests of the screen S-F25-04 Duplicates of the DevOps console (TKT-21, tests first per TKT-4). They are written before the screen exists and must fail until it does.\n\nSpecifications applied (relative to the repository root):\n- S-F25-04: docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-04-duplicates.md (states: Normal 'candidate duplicates with similarity'; Empty 'No duplicate'; Loading: frame and titles at once with placeholder rows, data within 1 second, a longer load shows a progress line saying what loads; Error: the error message pattern D122; Read-only: linked ones read-only; Offline: a banner says the connection is lost, what is on screen stays visible, every action is disabled and nothing is queued)\n- HTML mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/01-intake/u47-simpleerp-maintainer/4-duplicates-desktop.html and 4-duplicates-phone.html, docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-04-duplicates-empty-desktop.html, s-f25-04-duplicates-loading-desktop.html, s-f25-04-duplicates-read-only-desktop.html, s-f25-04-duplicates-offline-phone.html, and the entity state docs/specs/04-ux/mockups/src/f25-devops-agents/states/u47-simpleerp-maintainer/s-f25-04-duplicates-e-f25-02-user-feature-active-desktop.html (badge 'Active')\n- UC-F25-04: docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-04-deduplicate-against-open-issues.md (acceptance: similar -> linked; none -> filed; unsure -> maintainer; a service that does not answer is retried first, then D122)\n- BR-F25-03: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md (linked as a new voice, not filed twice)\n- E-F25-02: docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md\n- FL-F25-01: docs/specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md\n- D120: docs/specs/06-decisions/ux/d120-png-mockups.md; D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md\n- AGENT.md 'Front ends' (tests run against the real image of compose.e2e.yaml, never a dev server).\n\nAPI contract the tests stub with page.route (assumed, shared by the whole plan): GET /v1/requests/{request_id}/duplicates -> 200 {\"request_id\": str, \"title\": str, \"read_only\": bool, \"candidates\": [{\"ticket\": int, \"title\": str, \"similarity\": float in [0,1], \"state\": \"active\", \"linked\": bool, \"unsure\": bool}]}; POST /v1/requests/{request_id}/duplicates/{ticket}/link -> 200 with the same body, that candidate linked; POST /v1/requests/{request_id}/file -> 200 {\"ticket\": int}. Errors are application/problem+json. The screen's route is /requests/:requestId/duplicates. The client retries a failed call once before it shows the error.\n\nFiles:\n- e2e/fixtures/duplicatesApi.ts: helpers that stub the calls above (a candidate list such as #313 'Invoices fail to send' at 0.92, an empty list, a delayed answer, a problem answer failing twice, a read-only answer, an unsure candidate) and record the requests sent.\n- e2e/fixtures/texts.ts: export function textOf(key: string, values?: Record<string, string | number>): string, which reads frontend/devops/src/locales/en.json or fr.json after the Playwright project's locale and fills {name} placeholders. K02 and K03 import it.\n- e2e/intake/duplicates.e2e.ts: import test and expect from the app's e2e/fixtures/test.ts (delivered by T1.09). One test per state: normal (each candidate with its ticket, title and similarity as text, and the badge 'Active'); empty ('No duplicate', and 'File as new' files the request: the POST .../file is sent); loading (placeholder rows at once, then the rows; with a 1.5 s delay the progress line shows); error (the problem answer, after one retry, shows the D122 banner and the page keeps what it showed); read-only (a linked candidate's actions are disabled, and with read_only true no action is enabled); offline (phone viewport 390x844, context.setOffline(true): the banner shows, rows stay visible, every action is disabled and no request is sent). Plus the acceptance criteria: 'Link as a voice' sends the link call and the candidate shows 'Linked', and no file call is sent (BR-F25-03); an unsure candidate shows the 'unsure' notice and both actions for the maintainer to decide.\n\nCatalogue keys to use through textOf (K18 writes them, en and fr): duplicates.title, duplicates.empty ('No duplicate'), duplicates.similarity, duplicates.link ('Link as a voice'), duplicates.file ('File as new'), duplicates.linked ('Linked'), duplicates.unsure, duplicates.loading, userFeature.state.active ('Active'), connection.lost. Find elements by role and accessible name, not by CSS class. The tests compare the content and structure the mock-ups show (titles, columns, badges, banners, disabled actions); no pixel snapshot.",
    "done_when": "`pnpm --filter ./frontend/devops exec eslint e2e/intake/duplicates.e2e.ts e2e/fixtures/duplicatesApi.ts e2e/fixtures/texts.ts` passes, and `pnpm --filter ./frontend/devops exec playwright test --config e2e/playwright.config.ts --list e2e/intake/duplicates.e2e.ts` lists at least one test for each of the states normal, empty, loading, error, read-only and offline, and the tests for the link, file and unsure criteria.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Playwright tests of S-F25-21 Triage board in every state",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/intake/triage-board.e2e.ts",
      "frontend/devops/e2e/fixtures/triageBoardApi.ts"
    ],
    "brief": "Write the Playwright tests of the screen S-F25-21 Triage board (TKT-21, tests first per TKT-4). They must fail until the screen exists.\n\nSpecifications applied:\n- S-F25-21: docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-21-triage-board.md (wireframe: header 'Late: n' and 'Critical: n'; columns Ticket, Title, Severity, Priority, Ack by, Resolve by; actions Confirm triage -> targets set, Change severity -> targets recomputed; states: Normal: tickets with triage and time left; Empty 'No ticket to triage'; Loading: placeholder rows, data within 1 second, a longer load shows a progress line; Error: a ticket late, flagged; Read-only: hosting engineers read; Offline: banner, everything visible, actions disabled, nothing queued; accessibility: status changes announced to screen readers)\n- HTML mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/01-intake/u47-simpleerp-maintainer/5-triage-board-desktop.html and 5-triage-board-phone.html; docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-21-triage-board-empty-desktop.html, -loading-desktop.html, -read-only-desktop.html, -offline-phone.html; entity states in docs/specs/04-ux/mockups/src/f25-devops-agents/states/u47-simpleerp-maintainer/: s-f25-21-triage-board-e-f25-03-user-ticket-late-*, -e-f25-03-user-ticket-flagged-*, -e-f25-11-triage-triaged-*, -acknowledged-*, -late-*, -resolved-* (badges Late, Flagged, Triaged, Acknowledged, Resolved; Resolved is read-only)\n- UC-F25-21: docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md\n- BR-F25-14: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md (critical 4 hours and 2 days; high 1 day and 10 days; normal 5 days and the next release; low: next release; past target: flagged)\n- E-F25-03: docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md; E-F25-11: docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md\n- D120: docs/specs/06-decisions/ux/d120-png-mockups.md; D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md; performance budget: docs/specs/05-non-functional/performance.md\n\nAPI contract stubbed with page.route (assumed, shared by the plan): GET /v1/triages?view=open&sort=priority&order=asc&limit=50 (plus cursor) -> 200 {\"items\": [{\"ticket\": int, \"title\": str, \"severity\": \"critical\"|\"high\"|\"normal\"|\"low\", \"priority\": int, \"acknowledge_by\": ISO 8601 or null, \"resolve_by\": ISO 8601 or null, \"state\": \"triaged\"|\"acknowledged\"|\"late\"|\"resolved\", \"flagged\": bool, \"confirmed\": bool}], \"total\": int, \"late_count\": int, \"critical_count\": int, \"facets\": {}, \"next_cursor\": str or null, \"read_only\": bool}; POST /v1/triages/{ticket}/confirm -> 200 one item with its targets set; PATCH /v1/triages/{ticket} {\"severity\": ...} or {\"priority\": int} -> 200 one item with its targets recomputed. The screen's route is /triage. The service computes the targets and the state; the screen shows them. A null acknowledge_by shows '-' and a null resolve_by shows 'next release'.\n\nFiles: e2e/fixtures/triageBoardApi.ts (stubs and recorded requests: #313 'Invoices fail to send' critical, priority 1, 40 companies, ack by +4 h, resolve by +2 days; #320 'Label typo' low, priority 14, both targets null; a late flagged ticket; empty; delayed; problem answer; read_only) and e2e/intake/triage-board.e2e.ts. Import test and expect from the app's e2e/fixtures/test.ts (T1.09), and textOf from e2e/fixtures/texts.ts (written by K01 in this wave: `textOf(key: string, values?: Record<string, string | number>): string`, which reads src/locales/<lang>.json for the project's locale).\n\nTests: one per state (normal with the rows sorted by priority, severity, targets and time left; empty; loading with placeholder rows and, after a 1.5 s delay, the progress line; error: a late ticket flagged with the badges Late and Flagged, plus a failed call that shows the D122 banner after one retry; read-only: no Confirm or severity field enabled; offline on a 390x844 viewport: banner, rows visible, actions disabled, no request sent); one per entity-state badge of the mock-ups; and the acceptance criteria: 1) #313 shows critical with the 4-hour and 2-day targets; 2) #320 shows low and 'next release'; 3) a ticket past its target shows Late, and the header counts it; 4) Confirm triage sends the confirm call and shows the returned targets; Change severity sends the PATCH and shows the recomputed targets; the change is announced in an aria-live region; 5) with the stub answering at once, the first rows show within 1000 ms of page.goto (D408).\n\nCatalogue keys (written by K18): triageBoard.title, triageBoard.empty ('No ticket to triage'), triageBoard.lateCount ('Late: {count}'), triageBoard.criticalCount ('Critical: {count}'), triageBoard.column.ticket, .title, .severity, .priority, .acknowledgeBy, .resolveBy, .timeLeft, triageBoard.confirm ('Confirm triage'), triageBoard.changeSeverity ('Change severity'), triageBoard.nextRelease ('next release'), triageBoard.loading, triage.severity.critical, .high, .normal, .low, triage.state.triaged, .acknowledged, .late, .resolved, triage.flagged ('Flagged'), connection.lost. Use roles and accessible names. Compare content and structure with the mock-ups; no pixel snapshot.",
    "done_when": "`pnpm --filter ./frontend/devops exec eslint e2e/intake/triage-board.e2e.ts e2e/fixtures/triageBoardApi.ts` passes, and `pnpm --filter ./frontend/devops exec playwright test --config e2e/playwright.config.ts --list e2e/intake/triage-board.e2e.ts` lists tests for the states normal, empty, loading, error, read-only and offline, for each entity-state badge, and for the acceptance criteria 4 to 7 and 9 of TICKET.md.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Playwright tests of the list S-F25-L11 Triages in its states",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/lists/triages.e2e.ts",
      "frontend/devops/e2e/fixtures/triageListApi.ts"
    ],
    "brief": "Write the Playwright tests of the aggregated list S-F25-L11 Triages (TKT-21, tests first per TKT-4). They must fail until the list exists.\n\nSpecifications applied:\n- S-F25-L11: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l11-triages.md (columns Ticket (link), State (badge: Triaged, Acknowledged, Resolved, Late), Severity, Priority (right-aligned), all sortable; facets Ticket, Severity, State counted on the visible rows; KPI strip: count of visible rows and Needs attention = count of Late; saved views All, Open (Triaged, Acknowledged, Late), Needs attention, Recently changed; inline edit of severity and priority unless the state locks it; Open > goes to S-F25-21; states Loading (KPI strip, facets and table as placeholders), Listed (first 50 rows of the saved view with KPI strip and facet counts), Filtered (chips and result count), No result ('Nothing matches these filters', with Clear filters), Empty, Selected (bulk bar with the actions allowed on every selected row), Error (the query failed, with Retry); on a phone the table scrolls sideways and the facet panel becomes a drawer; landmarks named, result count announced, each chip has its remove button)\n- HTML mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l11-triages-u47-simpleerp-maintainer-desktop.html and -phone.html, s-f25-l11-triages-u13-owner-desktop.html and -phone.html, s-f25-l11-triages-u07-administrator-desktop.html and -phone.html\n- E-F25-11: docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md (lifecycle: Triaged -> Acknowledged -> Resolved, Triaged or Acknowledged -> Late -> Resolved)\n- BR-F25-14: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md\n- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md, and the budget docs/specs/05-non-functional/performance.md (lists paged on the server, first page within 1 second)\n- D120: docs/specs/06-decisions/ux/d120-png-mockups.md\n\nAPI contract stubbed with page.route (assumed, shared by the plan): GET /v1/triages?view=all|open|needs-attention|recently-changed&severity=&state=&ticket=&sort=ticket|state|severity|priority&order=asc|desc&cursor=&limit=50 -> 200 {\"items\": [{\"ticket\", \"title\", \"severity\", \"priority\", \"acknowledge_by\", \"resolve_by\", \"state\", \"flagged\", \"confirmed\"}], \"total\": int, \"late_count\": int, \"critical_count\": int, \"facets\": {\"ticket\": {value: count}, \"severity\": {value: count}, \"state\": {value: count}}, \"next_cursor\": str or null, \"read_only\": bool}; PATCH /v1/triages/{ticket} with {\"severity\"}, {\"priority\"} or {\"state\": \"acknowledged\"|\"resolved\"} -> 200 one item. The list's route is /triages, and Open > goes to /triage.\n\nFiles: e2e/fixtures/triageListApi.ts (stubs with 60 rows over two pages, a filtered answer, an empty answer, a delayed answer, a problem answer, and recorded requests) and e2e/lists/triages.e2e.ts. Import test and expect from the app's e2e/fixtures/test.ts (T1.09), and textOf from e2e/fixtures/texts.ts (written by K01 in this wave: `textOf(key: string, values?: Record<string, string | number>): string`).\n\nTests: one per state, Loading, Listed (50 rows, KPI count and Needs attention, facet counts, and the request carries limit=50), Filtered (choosing a facet adds a chip with its remove button, sends the filter and shows the result count), No result (with Clear filters, which clears the chips), Empty, Selected (selecting rows shows the bulk bar; Change state offers only the allowed transitions), Error (with Retry, which calls again); plus each saved view sends its view parameter; sorting a column sends sort and order; inline edit of the severity sends the PATCH, and a Resolved row's cells are not editable; Open > navigates to the triage board; on a 390x844 viewport the facet panel opens as a drawer and gives the focus back to its button; with an immediate stub, the first page shows within 1000 ms (D408).\n\nCatalogue keys (written by K18): triages.title, triages.kpi.count, triages.kpi.needsAttention, triages.view.all, .open, .needsAttention, .recentlyChanged, triages.facet.ticket, .severity, .state, triages.column.ticket, .state, .severity, .priority, triages.resultCount ('{count} of {total} results'), triages.noResult ('Nothing matches these filters'), triages.clearFilters ('Clear filters'), triages.empty, triages.retry ('Retry'), triages.open ('Open'), triages.bulk.changeState, triages.filters ('Filter'), triage.severity.*, triage.state.*. Use roles and accessible names; compare content and structure with the mock-ups, no pixel snapshot.",
    "done_when": "`pnpm --filter ./frontend/devops exec eslint e2e/lists/triages.e2e.ts e2e/fixtures/triageListApi.ts` passes, and `pnpm --filter ./frontend/devops exec playwright test --config e2e/playwright.config.ts --list e2e/lists/triages.e2e.ts` lists tests for the states Loading, Listed, Filtered, No result, Empty, Selected and Error, and for saved views, sorting, inline edit, Open >, the phone drawer and the 1-second first page.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Vitest tests of the duplicates and triages API clients",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/tests/api/duplicates/duplicatesClient.test.ts",
      "frontend/devops/tests/api/triages/triagesClient.test.ts",
      "frontend/devops/tests/api/shared/standInDevops.ts"
    ],
    "brief": "Write the Vitest tests of the two API clients of the DevOps console, before they exist (TKT-4). Prefer real things to mocks: the tests talk to a local stand-in HTTP server, as frontend/backoffice/tests/api/platform/standInPlatform.ts does for the back office.\n\nSpecifications applied: UC-F25-04 docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-04-deduplicate-against-open-issues.md and UC-F25-21 docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md (a service that does not answer is retried first, then the D122 message), BR-F25-03 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md, BR-F25-14 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md, E-F25-02 docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md, E-F25-11 docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md, and D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md (lists paged on the server).\n\nModules under test (written by K08 and K09):\n- src/api/duplicatesClient.ts: createDuplicatesClient({ baseUrl, fetch? }) with fetchDuplicates(requestId), linkDuplicate(requestId, ticket) and fileRequest(requestId), calling GET /v1/requests/{request_id}/duplicates, POST /v1/requests/{request_id}/duplicates/{ticket}/link and POST /v1/requests/{request_id}/file. The answers are mapped to camelCase types (src/api/types/duplicates.ts): { requestId, title, readOnly, candidates: [{ ticket, title, similarity, state, linked, unsure }] } and { ticket }.\n- src/api/triagesClient.ts: createTriagesClient({ baseUrl, fetch? }) with listTriages(query: { view?, severity?, state?, ticket?, sort?, order?, cursor?, limit? }) calling GET /v1/triages (limit 50 by default, only the set parameters sent), confirmTriage(ticket) calling POST /v1/triages/{ticket}/confirm, and updateTriage(ticket, change: { severity? , priority?, state? }) calling PATCH /v1/triages/{ticket}. The answers are mapped to camelCase types (src/api/types/triages.ts): items { ticket, title, severity, priority, acknowledgeBy: string | null, resolveBy: string | null, state, flagged, confirmed } and the page { items, total, lateCount, criticalCount, facets, nextCursor, readOnly }.\n- Both clients retry once on a network failure or a 5xx answer, then reject with the error of @simpleerp/api-client's toApiError (ApiProblemError for application/problem+json, ApiUnexpectedResponseError otherwise). A 4xx is never retried.\n\nFiles: tests/api/standInDevops.ts exports `startStandInDevops(handlers: Record<string, (request: { method: string; path: string; query: URLSearchParams; body: unknown }) => { status: number; body?: unknown; contentType?: string }>): Promise<{ url: string; requests: { method: string; path: string; query: URLSearchParams; body: unknown }[]; close(): Promise<void> }>`, where the keys are 'METHOD /path'. K05 imports it with this exact interface. tests/api/duplicatesClient.test.ts and tests/api/triagesClient.test.ts each hold one describe per client: the paths and methods, the mapping of each field, the default limit 50 and the parameters sent, the single retry on a 5xx and a closed connection, no retry on a 4xx, the problem error kept with its code. Name the tests as sentences.",
    "done_when": "`pnpm --filter ./frontend/devops exec eslint tests/api/duplicatesClient.test.ts tests/api/triagesClient.test.ts tests/api/standInDevops.ts` passes, and `pnpm --filter ./frontend/devops exec vitest run tests/api/duplicatesClient.test.ts tests/api/triagesClient.test.ts` fails only because src/api/duplicatesClient.ts and src/api/triagesClient.ts do not exist yet.",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Vitest tests of the duplicates, triage board and triage list stores",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/tests/stores/duplicates/duplicates.test.ts",
      "frontend/devops/tests/stores/triageBoard/triageBoard.test.ts",
      "frontend/devops/tests/stores/triageList/triageList.test.ts"
    ],
    "brief": "Write the Vitest tests of the three Pinia stores behind the screens, before they exist (TKT-4). Each store uses the real client against the stand-in server tests/api/standInDevops.ts, written by K04 in this wave with this exact interface: `startStandInDevops(handlers: Record<string, (request: { method; path; query: URLSearchParams; body }) => { status: number; body?: unknown; contentType?: string }>): Promise<{ url: string; requests: {...}[]; close(): Promise<void> }>`, keyed 'METHOD /path'. The clients are those of K08 and K09: createDuplicatesClient({ baseUrl }) and createTriagesClient({ baseUrl }), on the API GET /v1/requests/{request_id}/duplicates, POST .../duplicates/{ticket}/link, POST /v1/requests/{request_id}/file, GET /v1/triages, POST /v1/triages/{ticket}/confirm and PATCH /v1/triages/{ticket}.\n\nSpecifications applied: S-F25-04 docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-04-duplicates.md, S-F25-21 docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-21-triage-board.md, S-F25-L11 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l11-triages.md, UC-F25-04 docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-04-deduplicate-against-open-issues.md, UC-F25-21 docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md, BR-F25-03 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md, BR-F25-14 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md, E-F25-11 docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md, D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md.\n\nStores under test, each built with defineStore and a client given through an `init(client)` action:\n- src/stores/duplicates.ts, useDuplicatesStore: state status ('idle'|'loading'|'ready'|'error'), request, candidates, readOnly, error; actions load(requestId), link(ticket) (the candidate becomes linked; the request is never filed afterwards), file() (sets filedTicket); getters isEmpty, actionsEnabled(online: boolean) (false when offline, readOnly or the candidate is linked).\n- src/stores/triageBoard.ts, useTriageBoardStore: load() asks view=open, sort=priority, order=asc, limit=50; rows sorted by priority; lateCount and criticalCount from the answer; confirm(ticket) and changeSeverity(ticket, severity) replace the row with the answer (targets set or recomputed) and set lastAnnouncement to the change for the aria-live region; actions refused while offline (nothing is queued and no call is sent).\n- src/stores/triageList.ts, useTriageListStore: view, filters (chips), sort and order, selection; load() sends them with limit 50; loadMore() uses nextCursor; clearFilters(); toggle selection; allowedTransitions(selected) as the lifecycle allows (triaged -> acknowledged; acknowledged -> resolved; late -> resolved; resolved -> none), intersected over the selection; updateCell(ticket, { severity } or { priority }) refused for a resolved row; kpi { count, needsAttention }.\nEach file has one describe per store, with tests named as sentences, covering each action, the error status after the client rejects, and the offline refusal.",
    "done_when": "`pnpm --filter ./frontend/devops exec eslint tests/stores/duplicates.test.ts tests/stores/triageBoard.test.ts tests/stores/triageList.test.ts` passes, and `pnpm --filter ./frontend/devops exec vitest run tests/stores` fails only because the stores (and the clients) do not exist yet.",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "Vitest tests of the target and time-left formatters",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/tests/format/formatTarget.test.ts",
      "frontend/devops/tests/format/formatTimeLeft.test.ts"
    ],
    "brief": "Write the Vitest tests of two pure formatters of the triage board, before they exist (TKT-4), with a fixed clock: no test reads the real time.\n\nSpecifications applied: S-F25-21 docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-21-triage-board.md (wireframe: Ack by '13:00' or '-', Resolve by '2026-11-14' or 'next release'; tickets with triage and time left), BR-F25-14 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md (critical 4 hours and 2 days, high 1 day and 10 days, normal 5 days and the next release, low next release), E-F25-11 docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md (acknowledge by, resolve by: date and time), UC-F25-21 docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md.\n\nFunctions under test (written by K10):\n- src/format/formatTarget.ts: `formatTarget(target: string | null, kind: 'acknowledge' | 'resolve', now: Date, locale: string): string`: an ISO 8601 target on the same day as now shows the time only (HH:mm, '13:00'); another day shows the date (YYYY-MM-DD in en-GB, the locale's date in fr-FR); a null acknowledge target shows '-', a null resolve target returns the key 'triageBoard.nextRelease' for the caller to translate.\n- src/format/formatTimeLeft.ts: `formatTimeLeft(target: string | null, now: Date, locale: string): string | null`: the time between now and the target in its two largest units with Intl ('3 h 20 min', '2 d 4 h' or their fr-FR forms); null for a null target or a past one (the Late badge comes from the service's state, the screen never decides Late itself).\nTest the cases of BR-F25-14 (now 2026-11-12 09:00 with targets +4 h and +2 days), a null target of each kind, a past target, the two locales en-GB and fr-FR, and the passage over midnight.",
    "done_when": "`pnpm --filter ./frontend/devops exec eslint tests/format/formatTarget.test.ts tests/format/formatTimeLeft.test.ts` passes, and `pnpm --filter ./frontend/devops exec vitest run tests/format` fails only because src/format/formatTarget.ts and src/format/formatTimeLeft.ts do not exist yet.",
    "wave": 1
  },
  {
    "id": "K07",
    "title": "Vitest tests of the connection composable and the loading and offline components",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/tests/composables/connection/useConnection.test.ts",
      "frontend/devops/tests/components/shared/OfflineBanner.spec.ts",
      "frontend/devops/tests/components/shared/PlaceholderRows.spec.ts",
      "frontend/devops/tests/components/shared/LoadProgress.spec.ts"
    ],
    "brief": "Write the Vitest tests (jsdom, @vue/test-utils) of the pieces the three screens share for their loading and offline states, before they exist (TKT-4).\n\nSpecifications applied: S-F25-04 docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-04-duplicates.md and S-F25-21 docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-21-triage-board.md (Loading: the frame and titles show at once with placeholder rows; within 1 second the data replaces them, and a longer load shows a progress line saying what loads. Offline: a banner says the connection is lost; what is on screen stays visible, every action is disabled and nothing is queued until the connection is back), S-F25-L11 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l11-triages.md (Loading: the KPI strip, the facets and the table as placeholders), D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md. Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-04-duplicates-loading-desktop.html, s-f25-04-duplicates-offline-phone.html, s-f25-21-triage-board-loading-desktop.html, s-f25-21-triage-board-offline-phone.html.\n\nUnits under test (written by K11):\n- src/composables/useConnection.ts: `useConnection(): { online: Readonly<Ref<boolean>> }`, from navigator.onLine, updated by the window's online and offline events, the listeners removed when the component's scope ends.\n- src/components/states/OfflineBanner.vue: renders nothing online; offline, a banner with role 'status' and the text of the i18n key connection.lost.\n- src/components/states/PlaceholderRows.vue: props rows (number, default 5) and columns (number); renders that many placeholder table rows with aria-hidden, inside a tbody marked aria-busy.\n- src/components/states/LoadProgress.vue: props label (string) and delayMs (number, default 1000); renders nothing before delayMs, then a progressbar with the accessible name label (use fake timers).\nMount with a minimal createI18n holding connection.lost. Tests are named as sentences.",
    "done_when": "`pnpm --filter ./frontend/devops exec eslint tests/composables/useConnection.test.ts tests/components/states` passes, and `pnpm --filter ./frontend/devops exec vitest run tests/composables tests/components/states` fails only because the units under test do not exist yet.",
    "wave": 1
  },
  {
    "id": "K08",
    "title": "Duplicates API client",
    "agent": "frontend-implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      "frontend/devops/src/api/duplicates/duplicatesClient.ts",
      "frontend/devops/src/api/duplicates/duplicatesTypes.ts",
      "frontend/devops/package.json",
      "pnpm-lock.yaml"
    ],
    "brief": "Write the API client of the Duplicates screen in frontend/devops, so that tests/api/duplicatesClient.test.ts (K04) passes.\n\nSpecifications applied: UC-F25-04 docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-04-deduplicate-against-open-issues.md (search, compare, link as a voice or file; a service that does not answer is retried first, then the D122 message), BR-F25-03 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md, E-F25-02 docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md, and the layout of D438 docs/specs/06-decisions/technical/d438-repository-layout.md and D407 docs/specs/06-decisions/technical/d407-front-end.md (Vue 3, TypeScript, @simpleerp packages).\n\n- src/api/types/duplicates.ts: the types DuplicateCandidate { ticket: number; title: string; similarity: number; state: 'active'; linked: boolean; unsure: boolean }, DuplicatesAnswer { requestId; title; readOnly; candidates }, FiledRequest { ticket }.\n- src/api/duplicatesClient.ts: createDuplicatesClient({ baseUrl, fetch? }) returning fetchDuplicates(requestId), linkDuplicate(requestId, ticket), fileRequest(requestId), on GET /v1/requests/{request_id}/duplicates, POST /v1/requests/{request_id}/duplicates/{ticket}/link and POST /v1/requests/{request_id}/file (contract assumed for this ticket; the snake_case answer is mapped to camelCase). It retries once on a network failure or a 5xx, never on a 4xx, then rejects with toApiError of @simpleerp/api-client. The default baseUrl is window.location.origin, where the image proxies /v1/ to the devops service, as the app of T1.09 does.\nEach exported function has a TSDoc comment. Write British English and no em dash.\n\nPlan change approved by the person on 2026-11-29 (TKT-11): you also own `frontend/devops/package.json` and `pnpm-lock.yaml`. Add `\"@simpleerp/api-client\": \"workspace:*\"` to the dependencies of `frontend/devops/package.json`, as `frontend/backoffice/package.json` has it, and refresh `pnpm-lock.yaml` with `pnpm install` from the repository root, so that both API clients can import `toApiError`. Change nothing else in those files.",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/api/duplicatesClient.test.ts` passes, and `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` report nothing in these two files.",
    "wave": 2
  },
  {
    "id": "K09",
    "title": "Triages API client",
    "agent": "frontend-implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      "frontend/devops/src/api/triages/triagesClient.ts",
      "frontend/devops/src/api/triages/triagesTypes.ts"
    ],
    "brief": "Write the API client of the Triage board and the Triages list in frontend/devops, so that tests/api/triagesClient.test.ts (K04) passes.\n\nSpecifications applied: UC-F25-21 docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md (confirm or change, targets set; any step retried first then D122), BR-F25-14 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md, E-F25-11 docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md (ticket, severity critical/high/normal/low, priority, acknowledge by, resolve by, state), E-F25-03 docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md, S-F25-L11 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l11-triages.md (saved views, facets, sorting), D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md (lists paged on the server, 50 rows a page), D407 docs/specs/06-decisions/technical/d407-front-end.md.\n\n- src/api/types/triages.ts: Severity, TriageState ('triaged'|'acknowledged'|'late'|'resolved'), TriageView ('all'|'open'|'needs-attention'|'recently-changed'), Triage { ticket; title; severity; priority; acknowledgeBy: string | null; resolveBy: string | null; state; flagged; confirmed }, TriagePage { items; total; lateCount; criticalCount; facets: Record<'ticket'|'severity'|'state', Record<string, number>>; nextCursor: string | null; readOnly }, TriageQuery, TriageChange ({ severity } | { priority } | { state }).\n- src/api/triagesClient.ts: createTriagesClient({ baseUrl, fetch? }) returning listTriages(query) on GET /v1/triages (limit 50 by default, only the set parameters sent), confirmTriage(ticket) on POST /v1/triages/{ticket}/confirm and updateTriage(ticket, change) on PATCH /v1/triages/{ticket} (contract assumed for this ticket; snake_case answers mapped to camelCase). It retries once on a network failure or a 5xx, never on a 4xx, then rejects with toApiError of @simpleerp/api-client. The default baseUrl is window.location.origin.\nThe front end never computes a target or the Late state: it shows what the service returns (T1.11 computes them). Each export has a TSDoc comment; British English, no em dash.",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/api/triagesClient.test.ts` passes, and `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` report nothing in these two files.",
    "wave": 2
  },
  {
    "id": "K10",
    "title": "Target and time-left formatters",
    "agent": "frontend-implementer",
    "depends_on": [
      "K06"
    ],
    "files": [
      "frontend/devops/src/format/formatTarget.ts",
      "frontend/devops/src/format/formatTimeLeft.ts"
    ],
    "brief": "Write the two pure formatters of the triage board in frontend/devops, so that tests/format/formatTarget.test.ts and tests/format/formatTimeLeft.test.ts (K06) pass.\n\nSpecifications applied: S-F25-21 docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-21-triage-board.md (wireframe 'Ack by 13:00 or -', 'Resolve by 2026-11-14 or next release', the time left), BR-F25-14 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md, E-F25-11 docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md, UC-F25-21 docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md.\n\n- src/format/formatTarget.ts: `formatTarget(target: string | null, kind: 'acknowledge' | 'resolve', now: Date, locale: string): string`: same day as now: HH:mm; another day: the date (YYYY-MM-DD in en-GB, the locale's short date otherwise); null acknowledge: '-'; null resolve: the key 'triageBoard.nextRelease', translated by the caller.\n- src/format/formatTimeLeft.ts: `formatTimeLeft(target: string | null, now: Date, locale: string): string | null`: the two largest units (days, hours, minutes) through Intl; null for a null or past target.\nBoth take the clock as an argument and read no global time. TSDoc on each export; British English, no em dash.",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/format` passes, and `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` report nothing in these two files.",
    "wave": 2
  },
  {
    "id": "K11",
    "title": "Connection composable, offline banner, placeholder rows and load progress",
    "agent": "frontend-implementer",
    "depends_on": [
      "K07"
    ],
    "files": [
      "frontend/devops/src/composables/connection/useConnection.ts",
      "frontend/devops/src/components/shared/OfflineBanner.vue",
      "frontend/devops/src/components/shared/PlaceholderRows.vue",
      "frontend/devops/src/components/shared/LoadProgress.vue",
      "frontend/devops/vite.config.ts"
    ],
    "brief": "Write the pieces the three screens share for their loading and offline states, in frontend/devops, so that the tests of K07 (tests/composables/useConnection.test.ts and tests/components/states/*.spec.ts) pass.\n\nSpecifications applied: S-F25-04 docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-04-duplicates.md and S-F25-21 docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-21-triage-board.md (Loading and Offline states, quoted in K07), S-F25-L11 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l11-triages.md (Loading: placeholders), D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md, D407 docs/specs/06-decisions/technical/d407-front-end.md (components built on the design tokens of @simpleerp/tokens). Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-04-duplicates-loading-desktop.html, s-f25-04-duplicates-offline-phone.html, s-f25-21-triage-board-loading-desktop.html, s-f25-21-triage-board-offline-phone.html (the warning banner and the placeholder rows they draw).\n\n- src/composables/useConnection.ts: useConnection() -> { online } from navigator.onLine and the window's online and offline events, the listeners removed with onScopeDispose.\n- src/components/states/OfflineBanner.vue: nothing online; offline, a banner with role 'status', a lucide icon and the text t('connection.lost'), coloured with the warning tokens.\n- src/components/states/PlaceholderRows.vue: props rows (default 5) and columns; placeholder rows, aria-hidden, in a tbody with aria-busy.\n- src/components/states/LoadProgress.vue: props label and delayMs (default 1000); after delayMs, a progressbar named by label.\nUse only tokens, no hard-coded colour. If the app of T1.09 already holds the same pieces, report it as a choice in your result (TKT-14) instead of changing its files. British English, no em dash.\n\nPlan change approved by the person on 2026-11-29 (TKT-11): you also own `frontend/devops/vite.config.ts`. Widen vitest's `test.include` from `tests/**/*.test.ts` to `tests/**/*.{test,spec}.ts`, so that K07's three component specs run. Change nothing else in that file.",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/composables tests/components/states` passes, and `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` report nothing in these four files.",
    "wave": 2
  },
  {
    "id": "K12",
    "title": "Duplicates store",
    "agent": "frontend-implementer",
    "depends_on": [
      "K05",
      "K08"
    ],
    "files": [
      "frontend/devops/src/stores/duplicates/duplicates.ts"
    ],
    "brief": "Write the Pinia store of the Duplicates screen, useDuplicatesStore in src/stores/duplicates.ts of frontend/devops, so that tests/stores/duplicates.test.ts (K05) passes. It uses the client of K08 (src/api/duplicatesClient.ts, src/api/types/duplicates.ts), given through init(client), and a client made with createDuplicatesClient() by default.\n\nSpecifications applied: S-F25-04 docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-04-duplicates.md, UC-F25-04 docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-04-deduplicate-against-open-issues.md (link as a voice or file; unsure: the maintainer decides; any step retried first, then D122 with what was shown kept), BR-F25-03 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md (linked, not filed twice), E-F25-02 docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md.\n\nState: status ('idle'|'loading'|'ready'|'error'), request, candidates, readOnly, error, filedTicket. Actions: load(requestId); link(ticket), after which the request is never filed; file(). Getters: isEmpty; actionsEnabled(online), false when offline, read-only or linked. An error keeps the candidates already shown. Calls made while offline are refused, never queued. TSDoc on the store; British English, no em dash.",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/stores/duplicates.test.ts` passes, and `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` report nothing in src/stores/duplicates.ts.",
    "wave": 3
  },
  {
    "id": "K13",
    "title": "Triage board store",
    "agent": "frontend-implementer",
    "depends_on": [
      "K05",
      "K09"
    ],
    "files": [
      "frontend/devops/src/stores/triageBoard/triageBoard.ts"
    ],
    "brief": "Write the Pinia store of the Triage board, useTriageBoardStore in src/stores/triageBoard.ts of frontend/devops, so that tests/stores/triageBoard.test.ts (K05) passes. It uses the client of K09 (src/api/triagesClient.ts, src/api/types/triages.ts), given through init(client), and createTriagesClient() by default.\n\nSpecifications applied: S-F25-21 docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-21-triage-board.md (tickets by priority; Late and Critical counts; Confirm triage -> targets set; Change severity -> targets recomputed; status changes announced), UC-F25-21 docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md, BR-F25-14 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md, E-F25-11 docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md, D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md (first page of 50 within 1 second).\n\nload() asks view 'open', sort 'priority', order 'asc', limit 50; rows sorted by priority; lateCount, criticalCount and readOnly from the answer. confirm(ticket) and changeSeverity(ticket, severity) replace the row with the service's answer and set lastAnnouncement for the aria-live region. Actions are refused offline or read-only, never queued. The store never computes a target or Late. TSDoc; British English, no em dash.",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/stores/triageBoard.test.ts` passes, and `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` report nothing in src/stores/triageBoard.ts.",
    "wave": 3
  },
  {
    "id": "K14",
    "title": "Triage list store",
    "agent": "frontend-implementer",
    "depends_on": [
      "K05",
      "K09"
    ],
    "files": [
      "frontend/devops/src/stores/triageList/triageList.ts"
    ],
    "brief": "Write the Pinia store of the list S-F25-L11 Triages, useTriageListStore in src/stores/triageList.ts of frontend/devops, so that tests/stores/triageList.test.ts (K05) passes. It uses the client of K09 (src/api/triagesClient.ts), given through init(client), and createTriagesClient() by default.\n\nSpecifications applied: S-F25-L11 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l11-triages.md (saved views All, Open, Needs attention, Recently changed; facets Ticket, Severity, State; KPI strip count and Needs attention; sortable columns; inline edit of severity and priority unless the state locks it; bulk Change state with allowed transitions only; Clear filters), E-F25-11 docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md (lifecycle), BR-F25-14 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md, D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md and docs/specs/05-non-functional/performance.md (paged on the server, 50 rows).\n\nState: view, filters (chips by facet), sort, order, rows, total, facets, kpi { count, needsAttention }, nextCursor, selection, status, error, readOnly. Actions: load() (sends view, filters, sort, order and limit 50), loadMore() (nextCursor), setView, addFilter, removeFilter, clearFilters, setSort, toggleSelection, changeState(state) for the selection, updateCell(ticket, { severity } or { priority }), refused on a resolved row. Getter allowedTransitions: triaged -> acknowledged, acknowledged -> resolved, late -> resolved, resolved -> none, intersected over the selection. TSDoc; British English, no em dash.",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/stores/triageList.test.ts` passes, and `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` report nothing in src/stores/triageList.ts.",
    "wave": 3
  },
  {
    "id": "K15",
    "title": "Duplicates screen S-F25-04",
    "agent": "frontend-implementer",
    "depends_on": [
      "K01",
      "K11",
      "K12"
    ],
    "files": [
      "frontend/devops/src/views/duplicates/DuplicatesView.vue",
      "frontend/devops/src/components/duplicates/DuplicateRow.vue"
    ],
    "brief": "Build the screen S-F25-04 Duplicates of frontend/devops, as its screen page and HTML mock-ups show, for the Playwright tests of K01 (e2e/intake/duplicates.e2e.ts and its fixture e2e/fixtures/duplicatesApi.ts).\n\nSpecifications applied: S-F25-04 docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-04-duplicates.md (states Normal, Empty 'No duplicate', Loading, Error D122, Read-only: linked ones read-only, Offline; components C-03 Data table, C-02 Form field, C-10 Empty state; labelled controls, states as text; desktop, also on the phone); mock-ups docs/specs/04-ux/mockups/src/f25-devops-agents/01-intake/u47-simpleerp-maintainer/4-duplicates-desktop.html, 4-duplicates-phone.html, docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-04-duplicates-{empty,loading,read-only}-desktop.html, s-f25-04-duplicates-offline-phone.html, states/u47-simpleerp-maintainer/s-f25-04-duplicates-e-f25-02-user-feature-active-desktop.html; UC-F25-04 docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-04-deduplicate-against-open-issues.md; BR-F25-03 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md; E-F25-02 docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md; D120 docs/specs/06-decisions/ux/d120-png-mockups.md; D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md; D407 docs/specs/06-decisions/technical/d407-front-end.md; AGENT.md 'Front ends'.\n\n- src/views/intake/DuplicatesView.vue: reads requestId from the route /requests/:requestId/duplicates (added by K18), uses useDuplicatesStore (K12) and useConnection, OfflineBanner, PlaceholderRows and LoadProgress (K11, label t('duplicates.loading')); the D122 error with the app's error pattern (ErrorBanner of @simpleerp/ui or the app's error outlet, as T1.09 does); an empty state with 'No duplicate' and File as new; the similarity as a percentage text; an unsure candidate with the duplicates.unsure notice and both actions.\n- src/components/duplicates/DuplicateRow.vue: one candidate row: ticket, title, similarity, the badge Active, the Link as a voice action or the Linked state, every action disabled offline or read-only.\nUse the catalogue keys duplicates.title, duplicates.empty, duplicates.similarity, duplicates.link, duplicates.file, duplicates.linked, duplicates.unsure, duplicates.loading, userFeature.state.active, connection.lost; K18 writes them in en.json and fr.json and adds the route, so the Playwright tests pass only after K18. Tokens only, no hard-coded colour. British English, no em dash.",
    "done_when": "`pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass with the two files, and every role, name and text that e2e/intake/duplicates.e2e.ts looks for is rendered by them (checked by K18's Playwright run).",
    "wave": 4
  },
  {
    "id": "K16",
    "title": "Triage board screen S-F25-21",
    "agent": "frontend-implementer",
    "depends_on": [
      "K02",
      "K10",
      "K11",
      "K13"
    ],
    "files": [
      "frontend/devops/src/views/triageBoard/TriageBoardView.vue",
      "frontend/devops/src/components/triage/TriageRow.vue",
      "frontend/devops/src/components/triage/SeveritySelect.vue",
      "frontend/devops/src/components/triage/TriageBadges.vue"
    ],
    "brief": "Build the screen S-F25-21 Triage board of frontend/devops, as its screen page and HTML mock-ups show, for the Playwright tests of K02 (e2e/intake/triage-board.e2e.ts, e2e/fixtures/triageBoardApi.ts).\n\nSpecifications applied: S-F25-21 docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-21-triage-board.md (header Late and Critical counts; columns Ticket, Title, Severity (editable list), Priority, Ack by, Resolve by, time left; row actions Confirm triage and Change severity; states Normal, Empty 'No ticket to triage', Loading, Error: a ticket late, flagged, Read-only: hosting engineers read, Offline; keyboard order follows the reading order, every control labelled, states as text, status changes announced); mock-ups docs/specs/04-ux/mockups/src/f25-devops-agents/01-intake/u47-simpleerp-maintainer/5-triage-board-desktop.html and -phone.html, docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-21-triage-board-{empty,loading,read-only}-desktop.html, -offline-phone.html, and states/u47-simpleerp-maintainer/s-f25-21-triage-board-e-f25-03-user-ticket-{late,flagged}-*.html and -e-f25-11-triage-{triaged,acknowledged,late,resolved}-*.html; UC-F25-21 docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md; BR-F25-14 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md; E-F25-03 docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md; E-F25-11 docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md; D120 docs/specs/06-decisions/ux/d120-png-mockups.md; D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md and docs/specs/05-non-functional/performance.md (first page within 1 second); D407 docs/specs/06-decisions/technical/d407-front-end.md.\n\n- src/views/intake/TriageBoardView.vue: route /triage (added by K18); useTriageBoardStore (K13); header counts; the table; an aria-live region showing the store's lastAnnouncement; OfflineBanner, PlaceholderRows, LoadProgress (K11, label t('triageBoard.loading')); the D122 error pattern for a failed call; the empty state.\n- src/components/triage/TriageRow.vue: one row, with targets through formatTarget and formatTimeLeft (K10) and the current clock, Confirm triage, the severity select, all disabled offline, read-only or resolved.\n- src/components/triage/SeveritySelect.vue: the labelled select of critical, high, normal, low.\n- src/components/triage/TriageBadges.vue: the state badge (Triaged, Acknowledged, Late, Resolved) and Flagged, as text and colour tokens.\nThe screen shows the service's targets and Late state; it never computes them. Use the catalogue keys triageBoard.*, triage.severity.*, triage.state.*, triage.flagged and connection.lost listed in K02's brief; K18 writes them and the route. Tokens only. British English, no em dash.",
    "done_when": "`pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass with the four files, and every role, name and text that e2e/intake/triage-board.e2e.ts looks for is rendered by them (checked by K18's Playwright run).",
    "wave": 4
  },
  {
    "id": "K17",
    "title": "Triages list S-F25-L11",
    "agent": "frontend-implementer",
    "depends_on": [
      "K03",
      "K11",
      "K14"
    ],
    "files": [
      "frontend/devops/src/views/triages/TriagesListView.vue",
      "frontend/devops/src/components/triageList/TriageFacets.vue",
      "frontend/devops/src/components/triageList/TriageKpiStrip.vue",
      "frontend/devops/src/components/triageList/TriageBulkBar.vue",
      "frontend/devops/src/components/triageList/TriageListTable.vue"
    ],
    "brief": "Build the aggregated list S-F25-L11 Triages of frontend/devops, as its page and mock-ups show, for the Playwright tests of K03 (e2e/lists/triages.e2e.ts, e2e/fixtures/triageListApi.ts).\n\nSpecifications applied: S-F25-L11 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l11-triages.md (columns, facets, KPI strip, saved views, inline edit, Open > to S-F25-21, states Loading, Listed, Filtered, No result, Empty, Selected, Error; phone: table scrolls sideways, facet panel as a drawer; named landmarks, result count announced, chip remove buttons, the drawer returns the focus to its button; components C-03 Data table, C-15 Facet panel, C-16 KPI strip); mock-ups docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l11-triages-u47-simpleerp-maintainer-{desktop,phone}.html, -u13-owner-*, -u07-administrator-*; E-F25-11 docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md; BR-F25-14 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md; D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md and docs/specs/05-non-functional/performance.md (paged on the server, first page within 1 second); D120 docs/specs/06-decisions/ux/d120-png-mockups.md; D407 docs/specs/06-decisions/technical/d407-front-end.md.\n\n- src/views/lists/TriagesListView.vue: route /triages (added by K18); useTriageListStore (K14); saved-view picker; chips; the result count in an aria-live region; Load more on nextCursor; the D122 error with Retry; No result with Clear filters; Empty; OfflineBanner and placeholders (K11).\n- src/components/triage-list/TriageFacets.vue: the facet panel (Ticket, Severity, State with counts), a drawer on a phone that gives the focus back to its button.\n- src/components/triage-list/TriageKpiStrip.vue: count and Needs attention.\n- src/components/triage-list/TriageBulkBar.vue: the selection count and Change state with the allowed transitions only.\n- src/components/triage-list/TriageListTable.vue: sortable columns, row selection, inline severity and priority edit (locked on a resolved row), and Open > to the triage board.\nThis ticket's list does not build New triage, Tag, Delete, Export, Ask about this list or the default chart: they need capabilities that do not exist yet (record pages, audit T3, the assistant D489, charts C-09). They are a follow-up for the reviewer, not hidden. Use the catalogue keys triages.*, triage.severity.*, triage.state.* listed in K03's brief; K18 writes them and the route. Tokens only. British English, no em dash.",
    "done_when": "`pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass with the five files, and every role, name and text that e2e/lists/triages.e2e.ts looks for is rendered by them (checked by K18's Playwright run).",
    "wave": 4
  },
  {
    "id": "K18",
    "title": "Routes, menu entries and en and fr catalogues of the three screens",
    "agent": "frontend-implementer",
    "depends_on": [
      "K15",
      "K16",
      "K17"
    ],
    "files": [
      "frontend/devops/src/router/routes.ts",
      "frontend/devops/src/navigation/items.ts",
      "frontend/devops/src/locales/duplicates/duplicates.en.json",
      "frontend/devops/src/locales/triageBoard/triageBoard.en.json",
      "frontend/devops/src/locales/triages/triages.en.json",
      "frontend/devops/src/locales/shared/common.en.json",
      "frontend/devops/src/locales/duplicates/duplicates.fr.json",
      "frontend/devops/src/locales/triageBoard/triageBoard.fr.json",
      "frontend/devops/src/locales/triages/triages.fr.json",
      "frontend/devops/src/locales/shared/common.fr.json"
    ],
    "brief": "Wire the three screens into the app of frontend/devops delivered by T1.09, and give them their texts, so that every test of the ticket passes.\n\nSpecifications applied: S-F25-04 docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-04-duplicates.md (entry: DevOps agents in the menu), S-F25-21 docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-21-triage-board.md (entry: Maintainer space, Triage), S-F25-L11 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l11-triages.md (menu DevOps agents (hosted edition) > Triages; Open > to S-F25-21), FL-F25-01 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md, UC-F25-04 docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-04-deduplicate-against-open-issues.md, UC-F25-21 docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md, BR-F25-03 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md, BR-F25-14 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md, D120 docs/specs/06-decisions/ux/d120-png-mockups.md, D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md.\n\n- src/router/routes.ts: lazy routes /requests/:requestId/duplicates (DuplicatesView, K15), /triage (TriageBoardView, K16) and /triages (TriagesListView, K17), each with its titleKey, before the catch-all.\n- src/navigation/items.ts: the menu entries Triage board and Triages, beside T1.09's.\n- src/locales/en.json and fr.json: every key the views and the e2e tests use (grep t('...') in src/views/intake, src/views/lists, src/components/duplicates, src/components/triage, src/components/triage-list, src/components/states, and textOf('...') in e2e/), with the same keys in both files: duplicates.*, triageBoard.*, triages.*, triage.severity.*, triage.state.*, triage.flagged, userFeature.state.active, connection.lost, and the nav and title keys. English texts quoted by the specifications are kept word for word ('No duplicate', 'No ticket to triage', 'Nothing matches these filters', 'Clear filters', 'Late', 'Flagged', 'Active', 'Triaged', 'Acknowledged', 'Resolved', 'next release', 'Confirm triage', 'Change severity', 'Late: {count}', 'Critical: {count}'); French texts are their translation. Keep the keys T1.09 wrote.\nThese are the only files of the app's shared wiring this ticket changes. If they are not where T1.09 put them, report blocked with the real paths (TKT-19) rather than create a second router.\n\nPlan change approved by the person on 2026-11-29 (TKT-11): the catalogues are folders, `frontend/devops/src/locales/en/*.json` and `fr/*.json`, loaded by the glob `../locales/*/*.json` of `src/i18n/createDevopsI18n.ts`; there is no `en.json` or `fr.json`. Write the keys of the three screens into new namespace files `src/locales/{en,fr}/duplicates.json`, `triageBoard.json` and `triages.json`, and add `connection.lost` (en: \"The connection is lost\", with its French translation) to the existing `src/locales/{en,fr}/common.json`. Keep the key paths the screens already use, and change nothing else in `common.json`.",
    "done_when": "`pnpm --filter ./frontend/devops run lint`, `pnpm --filter ./frontend/devops run typecheck` and `pnpm --filter ./frontend/devops run test` pass, and with the images started by `docker compose -f compose.e2e.yaml up -d --build`, `pnpm --filter ./frontend/devops exec playwright test --config e2e/playwright.config.ts e2e/intake/duplicates.e2e.ts e2e/intake/triage-board.e2e.ts e2e/lists/triages.e2e.ts` passes in every project of the config; the stack is stopped afterwards (TKT-27).",
    "wave": 5
  },
  {
    "id": "K19",
    "title": "READMEs of frontend/devops and frontend",
    "agent": "doc-writer",
    "depends_on": [
      "K18"
    ],
    "files": [
      "frontend/devops/README.md",
      "frontend/devops/.graphify/",
      "frontend/README.md",
      "frontend/.graphify/"
    ],
    "brief": "Update the README of frontend/devops, and the README of the folder above it, frontend/, for the three screens this ticket adds, with the readme skill (.claude/skills/readme/) and TKT-29: the header of the root README, a status callout, the table of contents, 🔭 Overview, 💼 Business logic, ⚙️ How it works (with a Mermaid diagram), 🕸️ Code graph and 📁 Structure in this order, then Usage, Configuration, Testing and Related documentation as they apply.\n\nWhat to explain, from the code only (TKT-8):\n- Business logic: duplicates are linked to an open USER ticket as a new voice, never filed twice, and an unsure match goes to the maintainer (BR-F25-03 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md, UC-F25-04 docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-04-deduplicate-against-open-issues.md). Each USER ticket has a severity, a priority and targets with the time left, and late tickets are flagged (BR-F25-14 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md, UC-F25-21 docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md, E-F25-11 docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md). The screens are S-F25-04 docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-04-duplicates.md, S-F25-21 docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-21-triage-board.md and S-F25-L11 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l11-triages.md. The first page shows within 1 second (D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md).\n- How it works, each step linked to its file: route -> view -> Pinia store -> API client -> /v1 of the devops service; the loading, error and offline pieces of src/components/states/; the formatters of src/format/. The service computes the targets and the Late state (T1.11) and the agents propose them (T1.16).\n- Structure: the tree of the new folders src/api/, src/stores/, src/format/, src/composables/, src/components/{states,duplicates,triage,triage-list}/, src/views/{intake,lists}/, tests/ and e2e/, one comment per entry.\n- Testing: Vitest in tests/ and Playwright in e2e/ against the images of compose.e2e.yaml.\n- Where it lives: the repository layout docs/technical/architecture/repository-layout.md ('Outside this repository: the closed hosted services (D388, D415)') and docs/technical/security/supply-chain-and-licences.md. Say plainly that the folder belongs to the closed service's repository, as the ticket says.\nRedraw both graphs with `python3 .claude/scripts/docs/readmes.py graph --folder frontend/devops` and `python3 .claude/scripts/docs/readmes.py graph --folder frontend`. Change frontend/README.md only where it describes frontend/devops. British English, no em dash.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder frontend/devops` and `python3 .claude/scripts/docs/readmes.py check --folder frontend` print nothing.",
    "wave": 6
  }
]
```

</details>
