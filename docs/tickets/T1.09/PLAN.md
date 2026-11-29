# T1.09: Intake screens

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [UC-F25-01](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md)
- [D120](../../specs/06-decisions/ux/d120-png-mockups.md)
- [E-F25-01](../../specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md)
- [E-F25-02](../../specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md)
- [E-F25-03](../../specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md)
- [BR-F25-12](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md)
- [🔀 FL-F25-01 Intake](../../specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md)
- [📝 UC-F25-02 Request a feature from SimpleERP](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md)
- [📝 UC-F25-03 Open the USER feature with its ticket](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md)
- [📏 BR-F25-02 One USER feature, one ticket](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md)
- [📏 BR-F25-09 The customer is told in plain words](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md)
- [📜 D408 Performance targets and resource profiles](../../specs/06-decisions/technical/d408-performance-and-profiles.md)
- [🏗️ Repository layout](../../technical/architecture/repository-layout.md)
- [🏗️ DevOps](../../technical/operations/devops.md)
- [🖥️ S-F25-01 Report a bug](../../specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-01-report-a-bug.md)
- [🖥️ S-F25-02 Request a feature](../../specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-02-request-a-feature.md)
- [🖥️ S-F25-03 USER ticket](../../specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-03-user-ticket.md)
- [🗂️ S-F25-L01 Bug or feature requests](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l01-bug-or-feature-requests.md)
- [🗂️ S-F25-L02 USER features](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l02-user-features.md)
- [🗂️ S-F25-L03 USER tickets](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l03-user-tickets.md)
- [⚡ Performance](../../specs/05-non-functional/performance.md#requirement)
<!-- /ticket:specs -->

## Summary

T1.09 builds the intake screens of the DevOps console in `frontend/devops`: S-F25-01 Report a bug, S-F25-02 Request a feature, S-F25-03 USER ticket, and the lists S-F25-L01, S-F25-L02 and S-F25-L03, in every state their pages and mock-ups show. It also masks the screenshot before it is sent, and adds Playwright tests per screen and state. The plan has 17 tasks in 6 waves.

Wave 1 has six test-writer tasks:

- K01, K02 and K03 write the Playwright tests in `frontend/devops/e2e/`: K01 covers S-F25-01 and S-F25-02 and owns the config and fixtures; K02 covers S-F25-03; K03 covers the three lists and the 1-second first-page budget of D408.
- K04, K05 and K06 write the Vitest tests: pixel masking, the intake API client (retries, private security answers, server paging), and the composables plus locale parity.

The code then runs in four waves:

- Wave 2 (K07): the self-contained app scaffold, with the pnpm workspace and lock.
- Wave 3 (K08 to K12), in parallel: API client, masking, composables, shared components and the image with its `compose.e2e.yaml` service.
- Wave 4 (K13 to K15), in parallel: the customer intake views, the USER ticket view and the list views, each with its own locale files.
- Wave 5 (K16): routes and menu, and the full check, Playwright run included.

Wave 6 (K17) is the doc-writer task for `frontend/devops/README.md` and `frontend/README.md`, with their graphs.

**The main open point the person must settle when approving:** where the code is written. The P1 phase page puts `frontend/devops` in a separate private repository, and `TICKET.md` says the plan must settle this. The plan writes the code in this checkout, as a self-contained package that can move as is.

About the relayed user request: it was "/issue-plan P1", addressed to the coordinator. It asks nothing of this planner beyond planning this ticket, so I acted on my brief only (TKT-19).

## Assumptions

- `frontend/devops` is a folder of the closed service's private repository (P1 page), so the plan must settle where this ticket's code is written.
- Criterion 7 (first page of each list within 1 second) applies to the three lists, from the roadmap row and D408.
- Criteria 2 to 6 come from the acceptance criteria of UC-F25-01/02/03; the intake API behind them is T1.08's.
- `docs/technical/operations/devops.md` is linked from the roadmap's design list; its content was not re-read for this ticket.
- Where the code lives (the open point `TICKET.md` says the plan must settle). The P1 page `docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md` says `frontend/devops` names a folder of a separate private repository. Worker agents can only write in this checkout, so the plan writes the console in `frontend/devops/` here.
  - It is a self-contained package: no `@simpleerp/*` workspace dependency, no AGPL source copied, licence `UNLICENSED`, tokens and components written from the specification pages, as D388 and `docs/technical/security/supply-chain-and-licences.md` require.
  - It can therefore move as is into the private repository.
  - The person confirms or changes this when approving the plan.
- To run its checks, the package is added to `pnpm-workspace.yaml` and `pnpm-lock.yaml` (K07). Those two files are under file lock with any other open ticket that changes them (TKT-16).
- The intake API contract (paths, methods, field names, the private answer of a security report, list paging parameters) is taken from T1.08's routers in `backend/services/devops` and T1.06's models. T1.08 is this ticket's prerequisite in the ticket graph, so it will be done when this ticket runs, and it is assumed to be built in this checkout as well. Any endpoint the screens need that T1.08 lacks (for example the paged lists, or the USER ticket draft) is reported as blocked, never invented.
- The routes are this plan's choice, since the specifications give no URL:
  - `/report-a-bug[/:id]`
  - `/request-a-feature[/:id]`
  - `/user-ticket[/:id]`
  - `/requests`
  - `/user-features`
  - `/user-tickets`
- "Against the specification images" (D120, criterion 1) is taken as asserting what each mock-up and PNG shows (titles, labels, banners, badges, buttons, through roles and accessible names), not a pixel comparison, which would never match a live app.
- The Playwright tests run against the real console image started by `compose.e2e.yaml` (new service `devops-console`, port 8081, base URL `ERP_E2E_DEVOPS_BASE_URL`). The intake API is stood in with `page.route`, because the `devops` service is T1.08's and its GitHub App cannot run in the e2e stack.
- Image name clash: `images.yml` names an image after its folder, so `frontend/devops` and `backend/services/devops` would both publish `<repo>-devops`. Changing `.github/scripts/detect_changes.py` is outside this ticket's area. It is a follow-up.
- Masking UI. The person marks rectangles to hide on a preview. The marked pixels become opaque black, and the image is re-encoded as PNG, which drops its metadata. Only the masked image leaves the browser. The specifications say "masked" without saying how.
- A security report is recognised by the intake service (BR-F25-12 says the intake service sends it to a private advisory). The screen only tells the reporter, in plain words, that it went privately to the maintainers, and shows no public link. The screen adds no security checkbox of its own.
- List actions that have no endpoint in T1.08's API are left out of this ticket rather than shown disabled, and are listed as follow-ups: New, Tag, Delete, Change state, Export, Ask about this list and the pinnable chart. The KPI strip, the default count-by-state chart, the facets, the saved views and every list state are built.
- The console speaks English and French (D21), through a small translate function of its own over per-area catalogues `src/locales/<lang>/*.json`. The Playwright tests run in English, light and dark. French parity is checked by a Vitest test.
- Dependency versions are pinned to those the lockfile already holds for the back office. No new third-party package is added.
- The relayed user request ("/issue-plan P1") was addressed to the coordinator. This planner acted only on its brief to plan T1.09 and changed nothing for it (TKT-19).

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06), [K18](#k18) | 7 of 7 |
| 2 | [K07](#k07), [K19](#k19) | 2 of 2 |
| 3 | [K08](#k08), [K09](#k09), [K10](#k10), [K11](#k11), [K12](#k12), [K20](#k20) | 6 of 6 |
| 4 | [K13](#k13), [K14](#k14), [K15](#k15) | 3 of 3 |
| 5 | [K16](#k16) | 1 of 1 |
| 6 | [K17](#k17) | 1 of 1 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Playwright tests of S-F25-01 Report a bug and S-F25-02 Request a feature, with the e2e config and fixtures | 🧪 test-writer | none | [K07](#k07), [K11](#k11), [K12](#k12), [K13](#k13), [K16](#k16) |
| 1 | [K02](#k02) Playwright tests of S-F25-03 USER ticket | 🧪 test-writer | none | [K07](#k07), [K11](#k11), [K14](#k14), [K16](#k16) |
| 1 | [K03](#k03) Playwright tests of the lists S-F25-L01, S-F25-L02 and S-F25-L03, with the 1-second first page | 🧪 test-writer | none | [K07](#k07), [K11](#k11), [K15](#k15), [K16](#k16) |
| 1 | [K04](#k04) Vitest tests of the screenshot masking | 🧪 test-writer | none | [K07](#k07), [K09](#k09) |
| 1 | [K05](#k05) Vitest tests of the intake API client, against a local stand-in server | 🧪 test-writer | none | [K07](#k07), [K08](#k08) |
| 1 | [K06](#k06) Vitest tests of the online, load-progress and paged-list composables and of the locale catalogues | 🧪 test-writer | none | [K07](#k07), [K10](#k10) |
| 1 | [K18](#k18) Tests of the intake service's read API for the lists and the USER ticket | 🧪 test-writer | none | [K19](#k19) |
| 2 | [K07](#k07) Scaffold the DevOps console app: package, build, lint, shell, tokens, i18n, workspace entry | 🖥️ frontend-implementer | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06) | [K08](#k08), [K09](#k09), [K10](#k10), [K11](#k11), [K12](#k12) |
| 2 | [K19](#k19) The intake service's read API for the lists and the USER ticket | 🐍 implementer | [K18](#k18) | [K20](#k20) |
| 3 | [K08](#k08) Typed intake API client with retries | 🖥️ frontend-implementer | [K05](#k05), [K07](#k07) | [K13](#k13), [K14](#k14), [K15](#k15) |
| 3 | [K09](#k09) Screenshot masking before sending | 🖥️ frontend-implementer | [K04](#k04), [K07](#k07) | [K13](#k13) |
| 3 | [K10](#k10) Composables for online state, slow loads and server-paged lists | 🖥️ frontend-implementer | [K06](#k06), [K07](#k07) | [K13](#k13), [K14](#k14), [K15](#k15) |
| 3 | [K11](#k11) Shared components of the console: form field, data table, empty state, facet panel, KPI strip, chart, badges, banners | 🖥️ frontend-implementer | [K01](#k01), [K02](#k02), [K03](#k03), [K07](#k07) | [K13](#k13), [K14](#k14), [K15](#k15) |
| 3 | [K12](#k12) The console's image and its compose.e2e.yaml service | 🖥️ frontend-implementer | [K01](#k01), [K07](#k07) | [K16](#k16), [K17](#k17) |
| 3 | [K20](#k20) README of backend/services/devops for the read API, and its graphs | 📝 doc-writer | [K19](#k19) | none |
| 4 | [K13](#k13) Views of S-F25-01 Report a bug and S-F25-02 Request a feature, with the screenshot masker | 🖥️ frontend-implementer | [K01](#k01), [K08](#k08), [K09](#k09), [K10](#k10), [K11](#k11) | [K16](#k16) |
| 4 | [K14](#k14) View of S-F25-03 USER ticket | 🖥️ frontend-implementer | [K02](#k02), [K08](#k08), [K10](#k10), [K11](#k11) | [K16](#k16) |
| 4 | [K15](#k15) Views of the lists S-F25-L01, S-F25-L02 and S-F25-L03 | 🖥️ frontend-implementer | [K03](#k03), [K08](#k08), [K10](#k10), [K11](#k11) | [K16](#k16) |
| 5 | [K16](#k16) Wire the routes and the menu, and run the full checks and Playwright against the image | 🖥️ frontend-implementer | [K01](#k01), [K02](#k02), [K03](#k03), [K12](#k12), [K13](#k13), [K14](#k14), [K15](#k15) | [K17](#k17) |
| 6 | [K17](#k17) README of frontend/devops and update of frontend/README.md, with their graphs | 📝 doc-writer | [K12](#k12), [K16](#k16) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Playwright tests of S-F25-01 Report a bug and S-F25-02 Request a feature, with the e2e config and fixtures"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Playwright tests of S-F25-03 USER ticket"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Playwright tests of the lists S-F25-L01, S-F25-L02 and S-F25-L03, with the 1-second first page"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Vitest tests of the screenshot masking"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Vitest tests of the intake API client, against a local stand-in server"]:::test_writer
    K06["K06 · 🧪 test-writer<br/>Vitest tests of the online, load-progress and paged-list composables and of the locale catalogues"]:::test_writer
    K18["K18 · 🧪 test-writer<br/>Tests of the intake service's read API for the lists and the USER ticket"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K07["K07 · 🖥️ frontend-implementer<br/>Scaffold the DevOps console app: package, build, lint, shell, tokens, i18n, workspace entry"]:::frontend_implementer
    K19["K19 · 🐍 implementer<br/>The intake service's read API for the lists and the USER ticket"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K08["K08 · 🖥️ frontend-implementer<br/>Typed intake API client with retries"]:::frontend_implementer
    K09["K09 · 🖥️ frontend-implementer<br/>Screenshot masking before sending"]:::frontend_implementer
    K10["K10 · 🖥️ frontend-implementer<br/>Composables for online state, slow loads and server-paged lists"]:::frontend_implementer
    K11["K11 · 🖥️ frontend-implementer<br/>Shared components of the console: form field, data table, empty state, facet panel, KPI strip, chart, badges, banners"]:::frontend_implementer
    K12["K12 · 🖥️ frontend-implementer<br/>The console's image and its compose.e2e.yaml service"]:::frontend_implementer
    K20["K20 · 📝 doc-writer<br/>README of backend/services/devops for the read API, and its graphs"]:::doc_writer
  end
  subgraph W4["Wave 4"]
    direction TB
    K13["K13 · 🖥️ frontend-implementer<br/>Views of S-F25-01 Report a bug and S-F25-02 Request a feature, with the screenshot masker"]:::frontend_implementer
    K14["K14 · 🖥️ frontend-implementer<br/>View of S-F25-03 USER ticket"]:::frontend_implementer
    K15["K15 · 🖥️ frontend-implementer<br/>Views of the lists S-F25-L01, S-F25-L02 and S-F25-L03"]:::frontend_implementer
  end
  subgraph W5["Wave 5"]
    direction TB
    K16["K16 · 🖥️ frontend-implementer<br/>Wire the routes and the menu, and run the full checks and Playwright against the image"]:::frontend_implementer
  end
  subgraph W6["Wave 6"]
    direction TB
    K17["K17 · 📝 doc-writer<br/>README of frontend/devops and update of frontend/README.md, with their graphs"]:::doc_writer
  end
  K01 --> K07
  K02 --> K07
  K03 --> K07
  K04 --> K07
  K05 --> K07
  K06 --> K07
  K18 --> K19
  K05 --> K08
  K07 --> K08
  K04 --> K09
  K07 --> K09
  K06 --> K10
  K07 --> K10
  K01 --> K11
  K02 --> K11
  K03 --> K11
  K07 --> K11
  K01 --> K12
  K07 --> K12
  K19 --> K20
  K01 --> K13
  K08 --> K13
  K09 --> K13
  K10 --> K13
  K11 --> K13
  K02 --> K14
  K08 --> K14
  K10 --> K14
  K11 --> K14
  K03 --> K15
  K08 --> K15
  K10 --> K15
  K11 --> K15
  K01 --> K16
  K02 --> K16
  K03 --> K16
  K12 --> K16
  K13 --> K16
  K14 --> K16
  K15 --> K16
  K12 --> K17
  K16 --> K17
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef frontend_implementer fill:#e0f2f1,stroke:#0f766e,color:#053b36
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Playwright tests of S-F25-01 Report a bug and S-F25-02 Request a feature, with the e2e config and fixtures

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K07](#k07), [K11](#k11), [K12](#k12), [K13](#k13), [K16](#k16) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/playwright.config.ts`
- `frontend/devops/e2e/tsconfig.json`
- `frontend/devops/e2e/fixtures/test.ts`
- `frontend/devops/e2e/fixtures/accessibility.ts`
- `frontend/devops/e2e/fixtures/intakeApi.ts`
- `frontend/devops/e2e/intake/report-a-bug.e2e.ts`
- `frontend/devops/e2e/intake/request-a-feature.e2e.ts`

**Done when:** The seven files exist, and `npx tsc -p frontend/devops/e2e/tsconfig.json --noEmit` reports only missing-module errors for app code not written yet. Every state of S-F25-01 and S-F25-02 listed on their screen pages, and each entity-state mock-up, has its own named test. `grep -c "test(" frontend/devops/e2e/intake/report-a-bug.e2e.ts frontend/devops/e2e/intake/request-a-feature.e2e.ts` shows at least 10 and 7.

**Brief:**

Write the Playwright tests of the two customer intake screens of the DevOps console `frontend/devops/` (the app is written in later waves: tests first, TKT-4, TKT-21). Also write the e2e config and the shared fixtures that K02 and K03 import.

Specifications applied:
- S-F25-01 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-01-report-a-bug.md`
- S-F25-02 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-02-request-a-feature.md`
- FL-F25-01 `docs/specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md`
- UC-F25-01 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md`
- UC-F25-02 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md`
- BR-F25-09 `docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md`
- BR-F25-12 `docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md`
- E-F25-01 `docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md`
- D120 `docs/specs/06-decisions/ux/d120-png-mockups.md`
- D408 `docs/specs/06-decisions/technical/d408-performance-and-profiles.md`
- D122 `docs/specs/06-decisions/ux/d122-error-message-standard.md`

Mock-ups, one test per state:
- `docs/specs/04-ux/mockups/src/f25-devops-agents/01-intake/u07-administrator/1-bug-desktop.html`, `.../u13-owner/1-bug-{desktop,phone}.html`, `.../u07-administrator/2-feature-desktop.html` and `.../u13-owner/2-feature-{desktop,phone}.html` (Normal).
- `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-01-report-a-bug-{empty,loading,read-only,offline}-desktop.html`.
- `.../states/s-f25-02-request-a-feature-{empty,loading,read-only}-desktop.html` and `.../states/s-f25-02-request-a-feature-offline-phone.html`.
- The entity-state mock-ups under `.../states/u07-administrator/` and `.../states/u13-owner/` named `s-f25-01-report-a-bug-e-f25-*` and `s-f25-02-request-a-feature-e-f25-*`: the badges Active, and Reported, Confirmed, Fixed, Closed of E-F25-12.
- The error mock-up `docs/specs/04-ux/mockups/src/f25-devops-agents/06-vulnerability-handling/u07-administrator/e1-report-a-bug-refused-desktop.html`.

Routes this plan fixes:
- `/report-a-bug`: a new report.
- `/report-a-bug/:id`: a sent report, read-only.
- `/request-a-feature` and `/request-a-feature/:id`: the same for a feature request.

What to cover, for each screen:
- One test per state the screen page lists: Normal, Empty (never empty: the form), Loading, Error, Read-only and Offline. Loading means placeholder rows first, then the data within 1 second, and a progress line saying what loads when the stand-in answers late. Error follows D122 (title, why, action) and what was typed stays on the screen. Read-only means the sent record cannot be edited. For Offline, use `context.setOffline(true)`: the banner shows, the form stays filled, Send is disabled and no request is queued or sent.
- One test per entity state badge.
- Criteria 2 and 5 of TICKET.md: a sent bug or need shows the status "received" in plain words.
- Criterion 3: a report the intake answers as a possible vulnerability is told "sent privately to the maintainers" and shows no public issue link.
- Criterion 4: after a screenshot is added and an area marked, the request body sent carries an image that is not byte-equal to the original file, and the preview shows the masked area.
- A failed send is retried once by the client before the D122 message shows.

Assert what each mock-up shows (titles, labels, banners, badges, buttons, through roles and accessible names), never a pixel comparison with the PNGs.

The API calls are stood in with `page.route` in `e2e/fixtures/intakeApi.ts`:
- Take every path, method and field name from the intake API of T1.08: the `api/http/` routers of `backend/services/devops` and its models from T1.06, or its committed OpenAPI document. Invent none.
- If an answer the screens need has no endpoint there, report it as blocked (TKT-19) instead of making one up.

Config (`e2e/playwright.config.ts`), modelled on `frontend/backoffice/e2e/playwright.config.ts`:
- `testMatch: '**/*.e2e.ts'`.
- baseURL from `process.env.ERP_E2E_DEVOPS_BASE_URL ?? 'http://localhost:8081'`.
- Projects `light` and `dark`, desktop 1440x900, locale en-GB. A phone state sets the viewport 390x844 with `test.use`.
- `outputDir ../test-results` and the HTML reporter to `../playwright-report`.
- `e2e/tsconfig.json` mirrors the back office's.

Fixtures:
- `e2e/fixtures/test.ts` exports exactly `test` (the base test extended with an automatic axe check after each test, from `e2e/fixtures/accessibility.ts`, using `@axe-core/playwright` as the back office does) and `expect`. K02 and K03 import them.

The tests run against the real image started by `compose.e2e.yaml` (`AGENT.md`, Front ends), never a dev server. Use English texts as the mock-ups write them. Import nothing from `frontend/packages/` or `frontend/backoffice/`: the console is closed code and links no AGPL code (D388 `docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md`, repository layout `docs/technical/architecture/repository-layout.md`).

### <a id="k02"></a>K02: Playwright tests of S-F25-03 USER ticket

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K07](#k07), [K11](#k11), [K14](#k14), [K16](#k16) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/fixtures/userTicketApi.ts`
- `frontend/devops/e2e/intake/user-ticket.e2e.ts`

**Done when:** Both files exist, and `frontend/devops/e2e/intake/user-ticket.e2e.ts` holds one named test per state of the S-F25-03 page (Normal, Empty, Loading, Error, Read-only, Offline), one per entity-state mock-up, and one for criterion 6 (at least 14 `test(` calls).

**Brief:**

Write the Playwright tests of the maintainer's screen S-F25-03 USER ticket in the DevOps console `frontend/devops/` (TKT-21; the app comes in later waves).

Specifications applied:
- S-F25-03 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-03-user-ticket.md`
- UC-F25-03 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md`
- BR-F25-02 `docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md`
- BR-F25-12 `docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md`
- E-F25-02 `docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md`
- E-F25-03 `docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md`
- FL-F25-01 `docs/specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md`
- D120 `docs/specs/06-decisions/ux/d120-png-mockups.md`
- D408 `docs/specs/06-decisions/technical/d408-performance-and-profiles.md`
- D122 `docs/specs/06-decisions/ux/d122-error-message-standard.md`

Mock-ups, one test each:
- `docs/specs/04-ux/mockups/src/f25-devops-agents/01-intake/u47-simpleerp-maintainer/3-user-ticket-{desktop,phone}.html` (Normal: the USER ticket draft with its labels and the reporter link).
- `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-03-user-ticket-{empty,loading,read-only}-desktop.html` and `.../states/s-f25-03-user-ticket-offline-phone.html`.
- The entity-state mock-ups `.../states/u47-simpleerp-maintainer/s-f25-03-user-ticket-e-f25-*-{desktop,phone}.html`: the USER feature Active; the USER ticket Open, Late, Flagged; the Triage Acknowledged, Late, Resolved.

Routes this plan fixes:
- `/user-ticket`: the draft of the next waiting request.
- `/user-ticket/:id`: a filed ticket, read-only.

What to cover:
- Normal.
- Empty: "No request waiting".
- Loading: placeholder rows, then the data within 1 second, and a progress line when late.
- Error: D122.
- Read-only.
- Offline (`context.setOffline(true)`): the banner shows, what is on screen stays visible, every action is disabled and nothing is sent.
- Criterion 6 of TICKET.md: a filed bug shows exactly one USER feature and one ticket, with exactly one of the labels `USER-REPORTED-BUG` or `USER-FEATURE-REQUEST`.

Assert roles, accessible names and texts, never pixels.

Stand in the API with `page.route` in `e2e/fixtures/userTicketApi.ts`, taking every path and field from the intake API of T1.08 and the read API of K19 (`backend/services/devops` routers and T1.06 models, or its OpenAPI document). Invent none. If one is missing, report it as blocked (TKT-19).

Import `test` and `expect` from `../fixtures/test` (written by K01 in this wave: `export const test` with an automatic axe check, `export { expect }`). Do not write that file. Import nothing from `frontend/packages/` or `frontend/backoffice/` (D388 `docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md`).

**The read API contract (set in the plan on 2026-11-28 by the person's decision: no specification page defines it, and T1.08 built only `POST /v1/intake/requests` and `GET /v1/health`).** K18 tests it, K19 builds it, and the console's tests stand it in with `page.route` or the stand-in server, all with exactly these paths, parameters and fields. All routes are read only, JSON, under `/v1/intake`, and answer an error with the problem body of `api/http/problem_handler.py` (404 for an unknown id, 422 for a bad parameter):
- `GET /v1/intake/requests`: the bug or feature requests (E-F25-01).
- `GET /v1/intake/requests/{reference}`: one request, by the `reference` of its intake receipt.
- `GET /v1/intake/user-features`: the USER features (E-F25-02).
- `GET /v1/intake/user-tickets`: the USER tickets (E-F25-03).
- `GET /v1/intake/user-tickets/draft`: the next waiting request, as the draft of the USER ticket S-F25-03 opens (404 when none waits).
- `GET /v1/intake/user-tickets/{issue}`: one filed USER ticket by its issue number, with its `feature` (the E-F25-02 item) and its `triage` (`severity`, `priority`, `state`), as S-F25-03 shows it.
- **Lists** take `cursor` (the opaque `next_cursor` of the previous page), `limit` (1 to 50, default 50, the server page size of the list pages), `view` (the id of a saved view the list page names) and one parameter per filter of the list page, named after the entity field it filters in snake_case. They answer `{"items": [...], "next_cursor": <string or null>, "total": <int>, "facets": {<field>: {<value>: <count>}}}`: the shape of a cursor page (`items`, `next_cursor`) plus `total` and `facets`, as a model of the service's own `models/reads/`: the closed service imports no `erp_models` nor any AGPL package, tests included (D388, `tests/boundary/test_agpl_boundary.py`).
- **Fields** are the entity pages' field names in snake_case (`company`, `reporter`, `kind`, `text`; `issue`, `label`, `ticket`; `issue`, `component_label`, `reporters`), plus `reference` and `status` on a request, and only the fields the screen and list pages show besides. Each field outside the entity pages is recorded as an assumption (TKT-8) for the reviewer.
- **A security report stays private (BR-F25-12):** a request that is one is listed and read with `private: true`, `issue: null` and no `text`; no route returns its issue, its advisory or its text.
- USER features and tickets are the GitHub issues T1.08 files: the service reads them through the storage layer's GitHub App client (`storage/github/`); requests come from the intake record repository (`storage/intake/`).

### <a id="k03"></a>K03: Playwright tests of the lists S-F25-L01, S-F25-L02 and S-F25-L03, with the 1-second first page

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K07](#k07), [K11](#k11), [K15](#k15), [K16](#k16) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/fixtures/listApi.ts`
- `frontend/devops/e2e/lists/bug-or-feature-requests.e2e.ts`
- `frontend/devops/e2e/lists/user-features.e2e.ts`
- `frontend/devops/e2e/lists/user-tickets.e2e.ts`

**Done when:** The four files exist. Each list file holds one named test per state of its page (Loading, Listed, Filtered, No result, Empty, Selected, Error), a phone test, and a test that the first page of 50 shows within 1000 ms.

**Brief:**

Write the Playwright tests of the three aggregated lists of the DevOps console `frontend/devops/` (TKT-21; the app comes in later waves).

Specifications applied:
- S-F25-L01 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l01-bug-or-feature-requests.md`
- S-F25-L02 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l02-user-features.md`
- S-F25-L03 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l03-user-tickets.md`
- E-F25-01 `docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md`
- E-F25-02 `docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md`
- E-F25-03 `docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md`
- UC-F25-03 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md`
- D408 `docs/specs/06-decisions/technical/d408-performance-and-profiles.md`
- performance budget `docs/specs/05-non-functional/performance.md`
- D120 `docs/specs/06-decisions/ux/d120-png-mockups.md`

Mock-ups: `docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l01-*-{desktop,phone}.html`, `.../lists/s-f25-l02-*` and `.../lists/s-f25-l03-*`, one per persona and device.

Routes this plan fixes:
- `/requests` (L01)
- `/user-features` (L02)
- `/user-tickets` (L03)

For each list, one test per state of its page:
- Loading: the KPI strip, the facets and the table as placeholders.
- Listed: the first 50 rows of the saved view, the KPI strip (count; plus Needs attention, the count in Open, for L03) and the facet counts.
- Filtered: chips and the result count.
- No result: "Nothing matches these filters", with Clear filters.
- Empty.
- Selected: the bulk bar.
- Error: Retry.

The columns are those of the page (L01: Company, State, Kind; L02 and L03: Issue, State), with state badges. Open › leads to S-F25-02 (L01) and to S-F25-03 (L02, L03). Saved views: All and Recently changed, plus Needs attention for L03. On a phone (390x844), the table scrolls sideways and the facet panel is a drawer.

Criterion 7 of TICKET.md, one test per list:
- The request sent asks the server for a page of 50 (server paging).
- The first row is visible within 1000 ms of `page.goto` while the stand-in answers at once.

Test only the actions that have an endpoint in T1.08's API; leave out those without (see the plan's assumptions).

Stand in the API with `page.route` in `e2e/fixtures/listApi.ts`, with every path, query parameter and field taken from the intake API of T1.08 and the read API of K19 (`backend/services/devops` routers and T1.06 models, or its OpenAPI document). Invent none. Report a missing list endpoint as blocked (TKT-19).

Import `test` and `expect` from `../fixtures/test` (K01, this wave). Do not write it. Assert roles, accessible names and texts, never pixels. Import nothing from `frontend/packages/` or `frontend/backoffice/` (D388 `docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md`).

**The read API contract (set in the plan on 2026-11-28 by the person's decision: no specification page defines it, and T1.08 built only `POST /v1/intake/requests` and `GET /v1/health`).** K18 tests it, K19 builds it, and the console's tests stand it in with `page.route` or the stand-in server, all with exactly these paths, parameters and fields. All routes are read only, JSON, under `/v1/intake`, and answer an error with the problem body of `api/http/problem_handler.py` (404 for an unknown id, 422 for a bad parameter):
- `GET /v1/intake/requests`: the bug or feature requests (E-F25-01).
- `GET /v1/intake/requests/{reference}`: one request, by the `reference` of its intake receipt.
- `GET /v1/intake/user-features`: the USER features (E-F25-02).
- `GET /v1/intake/user-tickets`: the USER tickets (E-F25-03).
- `GET /v1/intake/user-tickets/draft`: the next waiting request, as the draft of the USER ticket S-F25-03 opens (404 when none waits).
- `GET /v1/intake/user-tickets/{issue}`: one filed USER ticket by its issue number, with its `feature` (the E-F25-02 item) and its `triage` (`severity`, `priority`, `state`), as S-F25-03 shows it.
- **Lists** take `cursor` (the opaque `next_cursor` of the previous page), `limit` (1 to 50, default 50, the server page size of the list pages), `view` (the id of a saved view the list page names) and one parameter per filter of the list page, named after the entity field it filters in snake_case. They answer `{"items": [...], "next_cursor": <string or null>, "total": <int>, "facets": {<field>: {<value>: <count>}}}`: the shape of a cursor page (`items`, `next_cursor`) plus `total` and `facets`, as a model of the service's own `models/reads/`: the closed service imports no `erp_models` nor any AGPL package, tests included (D388, `tests/boundary/test_agpl_boundary.py`).
- **Fields** are the entity pages' field names in snake_case (`company`, `reporter`, `kind`, `text`; `issue`, `label`, `ticket`; `issue`, `component_label`, `reporters`), plus `reference` and `status` on a request, and only the fields the screen and list pages show besides. Each field outside the entity pages is recorded as an assumption (TKT-8) for the reviewer.
- **A security report stays private (BR-F25-12):** a request that is one is listed and read with `private: true`, `issue: null` and no `text`; no route returns its issue, its advisory or its text.
- USER features and tickets are the GitHub issues T1.08 files: the service reads them through the storage layer's GitHub App client (`storage/github/`); requests come from the intake record repository (`storage/intake/`).

### <a id="k04"></a>K04: Vitest tests of the screenshot masking

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K07](#k07), [K09](#k09) |

**Files** (only this task may change them in its wave):

- `frontend/devops/tests/screenshot/maskPixels.test.ts`

**Done when:** `frontend/devops/tests/screenshot/maskPixels.test.ts` exists and covers each rule of the contract, and `npx vitest run tests/screenshot` from `frontend/devops` fails only because `src/screenshot/maskPixels.ts` does not exist yet.

**Brief:**

Write the Vitest tests of the pure masking function that hides parts of a screenshot before it leaves the browser. This is criterion 4 of TICKET.md: "Add a masked screenshot if needed" (UC-F25-01 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md`, S-F25-01 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-01-report-a-bug.md`).

The contract this plan fixes, for `frontend/devops/src/screenshot/maskPixels.ts` (written by K09):
- `export interface MaskArea { x: number; y: number; width: number; height: number }`
- `export function maskPixels(pixels: Uint8ClampedArray, width: number, height: number, areas: MaskArea[]): Uint8ClampedArray`
- It returns a new RGBA array where every pixel inside an area is opaque black (0, 0, 0, 255).
- Areas are clamped to the image, and an area outside it changes nothing.
- Overlapping areas work.
- The input array is never changed.
- A length that is not `width * height * 4` throws a `RangeError`.

Cover each of these rules, with `it.each` for the cases of one rule. Tests live in `frontend/devops/tests/` and run with Vitest in jsdom. Use no mock.

### <a id="k05"></a>K05: Vitest tests of the intake API client, against a local stand-in server

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K07](#k07), [K08](#k08) |

**Files** (only this task may change them in its wave):

- `frontend/devops/tests/api/intakeClient.test.ts`
- `frontend/devops/tests/api/standInIntake.ts`

**Done when:** Both files exist, every rule above has a test, and `npx vitest run tests/api` from `frontend/devops` fails only because `src/api/` does not exist yet.

**Brief:**

Write the Vitest tests of the typed client through which the console reaches the intake API of the closed `devops` service, built by T1.08.

Specifications applied:
- UC-F25-01 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md`
- UC-F25-02 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md`
- UC-F25-03 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md`
- BR-F25-09 `docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md`
- BR-F25-12 `docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md`
- BR-F25-02 `docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md`
- E-F25-01 `docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md`
- E-F25-02 `docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md`
- E-F25-03 `docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md`
- D408 `docs/specs/06-decisions/technical/d408-performance-and-profiles.md`

The contract this plan fixes (implemented by K08):
- `frontend/devops/src/api/intakeClient.ts` exports `createIntakeClient(options: { baseUrl: string; fetch?: typeof fetch; retries?: number; retryDelayMs?: number }): IntakeClient`.
- The client's methods: `sendBugReport`, `sendFeatureRequest`, `getRequest(id)`, `getUserTicketDraft()`, `getUserTicket(id)`, `listRequests(query)`, `listUserFeatures(query)`, `listUserTickets(query)`.
- `src/api/intakeTypes.ts` exports the request, answer and page types. `src/api/intakeError.ts` exports `class IntakeError extends Error { kind: 'offline' | 'refused' | 'unavailable'; problem?: ... }`.
- The paths, methods and field names are those of T1.08's routers in `backend/services/devops` (with the T1.06 models) or its OpenAPI document. Invent none, and report any that is missing as blocked (TKT-19).

Rules to test:
- A sent bug or need returns the status "received".
- An answer marking a report as private (security, BR-F25-12) is returned as private, with no public issue link.
- A network failure or a 502, 503 or 504 is retried up to `retries` times (default 2) with the same body, then raises `IntakeError` `unavailable`.
- A 4xx is never retried and raises `refused` with its problem details.
- A list query asks for a page of 50 by default (server paging) and returns the items and the total.
- A screenshot is sent as the Blob given, unchanged by the client.

`tests/api/standInIntake.ts` is a real local HTTP server (Node `http`, on port 0) that records the requests and answers each scenario, like `frontend/backoffice/tests/api/standInPlatform.ts`. Use no mock (`AGENT.md`, Tests).

**The read API contract (set in the plan on 2026-11-28 by the person's decision: no specification page defines it, and T1.08 built only `POST /v1/intake/requests` and `GET /v1/health`).** K18 tests it, K19 builds it, and the console's tests stand it in with `page.route` or the stand-in server, all with exactly these paths, parameters and fields. All routes are read only, JSON, under `/v1/intake`, and answer an error with the problem body of `api/http/problem_handler.py` (404 for an unknown id, 422 for a bad parameter):
- `GET /v1/intake/requests`: the bug or feature requests (E-F25-01).
- `GET /v1/intake/requests/{reference}`: one request, by the `reference` of its intake receipt.
- `GET /v1/intake/user-features`: the USER features (E-F25-02).
- `GET /v1/intake/user-tickets`: the USER tickets (E-F25-03).
- `GET /v1/intake/user-tickets/draft`: the next waiting request, as the draft of the USER ticket S-F25-03 opens (404 when none waits).
- `GET /v1/intake/user-tickets/{issue}`: one filed USER ticket by its issue number, with its `feature` (the E-F25-02 item) and its `triage` (`severity`, `priority`, `state`), as S-F25-03 shows it.
- **Lists** take `cursor` (the opaque `next_cursor` of the previous page), `limit` (1 to 50, default 50, the server page size of the list pages), `view` (the id of a saved view the list page names) and one parameter per filter of the list page, named after the entity field it filters in snake_case. They answer `{"items": [...], "next_cursor": <string or null>, "total": <int>, "facets": {<field>: {<value>: <count>}}}`: the shape of a cursor page (`items`, `next_cursor`) plus `total` and `facets`, as a model of the service's own `models/reads/`: the closed service imports no `erp_models` nor any AGPL package, tests included (D388, `tests/boundary/test_agpl_boundary.py`).
- **Fields** are the entity pages' field names in snake_case (`company`, `reporter`, `kind`, `text`; `issue`, `label`, `ticket`; `issue`, `component_label`, `reporters`), plus `reference` and `status` on a request, and only the fields the screen and list pages show besides. Each field outside the entity pages is recorded as an assumption (TKT-8) for the reviewer.
- **A security report stays private (BR-F25-12):** a request that is one is listed and read with `private: true`, `issue: null` and no `text`; no route returns its issue, its advisory or its text.
- USER features and tickets are the GitHub issues T1.08 files: the service reads them through the storage layer's GitHub App client (`storage/github/`); requests come from the intake record repository (`storage/intake/`).

### <a id="k06"></a>K06: Vitest tests of the online, load-progress and paged-list composables and of the locale catalogues

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K07](#k07), [K10](#k10) |

**Files** (only this task may change them in its wave):

- `frontend/devops/tests/network/useOnline.test.ts`
- `frontend/devops/tests/network/useLoadProgress.test.ts`
- `frontend/devops/tests/lists/usePagedList.test.ts`
- `frontend/devops/tests/locales/catalogues.test.ts`

**Done when:** The four files exist with a test per rule, and `npx vitest run tests/network tests/lists tests/locales` from `frontend/devops` fails only because the source files do not exist yet.

**Brief:**

Write the Vitest tests of the composables that drive the screen states of the console `frontend/devops/`.

Specifications applied:
- The states of S-F25-01 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-01-report-a-bug.md`, S-F25-02 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-02-request-a-feature.md` and S-F25-03 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-03-user-ticket.md`.
- The lists S-F25-L01 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l01-bug-or-feature-requests.md`, S-F25-L02 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l02-user-features.md` and S-F25-L03 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l03-user-tickets.md`.
- D408 `docs/specs/06-decisions/technical/d408-performance-and-profiles.md`.

The contracts this plan fixes (implemented by K10, catalogues by K07, K13, K14 and K15):
- `src/network/useOnline.ts` exports `useOnline(): { online: Readonly<Ref<boolean>> }`. It follows the window's `online` and `offline` events and `navigator.onLine`.
- `src/network/useLoadProgress.ts` exports `useLoadProgress(thresholdMs = 1000): { slow: Readonly<Ref<boolean>>; start(): void; stop(): void }`. `slow` turns true once a load passes the threshold, for the progress line saying what loads. Use fake timers.
- `src/lists/usePagedList.ts` exports `PAGE_SIZE = 50` and `usePagedList<T>(fetchPage: (query) => Promise<{ items: T[]; total: number }>)`, which returns `{ state, items, total, query, setFilter, clearFilters, retry, load }`. `state` is one of `'loading' | 'listed' | 'filtered' | 'no-result' | 'empty' | 'error'`; each page asks for `PAGE_SIZE`; `retry` reloads after an error.
- `tests/locales/catalogues.test.ts` checks that every JSON catalogue under `src/locales/en/` has a twin under `src/locales/fr/` with the same keys, and that no value is empty. Find the files with `node:fs`; zero catalogues is a failure.

Use `@vue/test-utils` or `effectScope` for the composables. Use no mock of a module.

### <a id="k18"></a>K18: Tests of the intake service's read API for the lists and the USER ticket

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K19](#k19) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/tests/api/http/reads/`
- `backend/services/devops/tests/service/reads/`
- `backend/services/devops/tests/models/reads/`
- `backend/services/devops/tests/storage/reads/`

**Done when:** The four test folders exist, the tests collect (`uv run --package devops pytest backend/services/devops/tests --collect-only -q` from `backend/services/devops/`), and they fail only because the read API does not exist yet.

**Brief:**

Write the pytest tests, first (TKT-4), of the read API that the DevOps console's lists and USER ticket screen call, in the closed service `backend/services/devops/`.

Specifications applied:
- E-F25-01 `docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md`
- E-F25-02 `docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md`
- E-F25-03 `docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md`
- S-F25-03, S-F25-L01, S-F25-L02, S-F25-L03 in `docs/specs/02-functional/f25-devops-agents/screens/` (their fields, columns, filters, facets, saved views, states and the server page size)
- UC-F25-03 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md`
- BR-F25-02 (one USER feature, one ticket), BR-F25-09 (plain words), BR-F25-12 (security reports stay private: a security report is never listed or read through this API) in `docs/specs/02-functional/f25-devops-agents/business-rules/`
- D388 `docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md` (closed service: no AGPL code, tests included)
- The paging shape of `CursorPage` (`items`, `next_cursor`), rebuilt in the service's own models, never imported: `erp_models` is AGPL (D388)

The read API (decided by the person on 2026-11-28, since no specification page defines it, and T1.08 built only `POST /v1/intake/requests` and `/v1/health`): versioned routes under `/v1`, read only, that serve what the screens S-F25-03, S-F25-L01, S-F25-L02 and S-F25-L03 show and nothing more: one list each of the bug or feature requests (E-F25-01, from the intake record repository of `storage/intake/`), the USER features (E-F25-02) and the USER tickets (E-F25-03), paged by cursor with `CursorPage` and a server page size of 50, with the filters, the facet counts and the saved views those list pages name; and one read by id of a USER ticket with its feature and its triage state, as S-F25-03 shows it. USER features and tickets are GitHub issues filed by T1.08: read them through the storage layer's GitHub App client (`storage/github/`), never another way. Choose the paths, parameters and field names from the entity pages' field names, the most conservative way, and record each as an assumption (TKT-8): the reviewer checks them. Invent no field the entity pages do not hold. A security report is never returned (BR-F25-12). Follow the layers of AGENT.md (`api` calls `service`, `service` calls `storage`, models in `models/`), and the five-file folder limit: `api/http/` already holds five files, so the new routers go in `api/http/reads/`.

Test through the real FastAPI application of `api/app_factory.py` or `api/http/app_builder.py` with the service's own stand-in GitHub server (`tests/support/stand_in/`), never a mock (AGENT.md, Tests). Cover: each list's first page and the next cursor, the page size of 50, each filter and facet count, an empty list, a missing USER ticket (404 with the problem body of `api/http/problem_handler.py`), a security report never listed nor read, and every model's standard set of tests (AGENT.md, Tests). Write your path and field choices as assumptions in your result.

**The read API contract (set in the plan on 2026-11-28 by the person's decision: no specification page defines it, and T1.08 built only `POST /v1/intake/requests` and `GET /v1/health`).** K18 tests it, K19 builds it, and the console's tests stand it in with `page.route` or the stand-in server, all with exactly these paths, parameters and fields. All routes are read only, JSON, under `/v1/intake`, and answer an error with the problem body of `api/http/problem_handler.py` (404 for an unknown id, 422 for a bad parameter):
- `GET /v1/intake/requests`: the bug or feature requests (E-F25-01).
- `GET /v1/intake/requests/{reference}`: one request, by the `reference` of its intake receipt.
- `GET /v1/intake/user-features`: the USER features (E-F25-02).
- `GET /v1/intake/user-tickets`: the USER tickets (E-F25-03).
- `GET /v1/intake/user-tickets/draft`: the next waiting request, as the draft of the USER ticket S-F25-03 opens (404 when none waits).
- `GET /v1/intake/user-tickets/{issue}`: one filed USER ticket by its issue number, with its `feature` (the E-F25-02 item) and its `triage` (`severity`, `priority`, `state`), as S-F25-03 shows it.
- **Lists** take `cursor` (the opaque `next_cursor` of the previous page), `limit` (1 to 50, default 50, the server page size of the list pages), `view` (the id of a saved view the list page names) and one parameter per filter of the list page, named after the entity field it filters in snake_case. They answer `{"items": [...], "next_cursor": <string or null>, "total": <int>, "facets": {<field>: {<value>: <count>}}}`: the shape of a cursor page (`items`, `next_cursor`) plus `total` and `facets`, as a model of the service's own `models/reads/`: the closed service imports no `erp_models` nor any AGPL package, tests included (D388, `tests/boundary/test_agpl_boundary.py`).
- **Fields** are the entity pages' field names in snake_case (`company`, `reporter`, `kind`, `text`; `issue`, `label`, `ticket`; `issue`, `component_label`, `reporters`), plus `reference` and `status` on a request, and only the fields the screen and list pages show besides. Each field outside the entity pages is recorded as an assumption (TKT-8) for the reviewer.
- **A security report stays private (BR-F25-12):** a request that is one is listed and read with `private: true`, `issue: null` and no `text`; no route returns its issue, its advisory or its text.
- USER features and tickets are the GitHub issues T1.08 files: the service reads them through the storage layer's GitHub App client (`storage/github/`); requests come from the intake record repository (`storage/intake/`).

### <a id="k07"></a>K07: Scaffold the DevOps console app: package, build, lint, shell, tokens, i18n, workspace entry

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 2 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06) | [K08](#k08), [K09](#k09), [K10](#k10), [K11](#k11), [K12](#k12) |

**Files** (only this task may change them in its wave):

- `frontend/devops/package.json`
- `frontend/devops/tsconfig.json`
- `frontend/devops/tsconfig.app.json`
- `frontend/devops/tsconfig.node.json`
- `frontend/devops/tsconfig.vitest.json`
- `frontend/devops/vite.config.ts`
- `frontend/devops/eslint.config.js`
- `frontend/devops/index.html`
- `frontend/devops/src/main.ts`
- `frontend/devops/src/App.vue`
- `frontend/devops/src/env.d.ts`
- `frontend/devops/src/app/createDevopsApp.ts`
- `frontend/devops/src/router/createDevopsRouter.ts`
- `frontend/devops/src/router/routes.ts`
- `frontend/devops/src/navigation/items.ts`
- `frontend/devops/src/shell/AppShell.vue`
- `frontend/devops/src/styles/tokens.css`
- `frontend/devops/src/i18n/createDevopsI18n.ts`
- `frontend/devops/src/locales/en/common.json`
- `frontend/devops/src/locales/fr/common.json`
- `pnpm-workspace.yaml`
- `pnpm-lock.yaml`

**Done when:** `pnpm install --frozen-lockfile` passes. `pnpm --filter ./frontend/devops run lint` passes on the scaffold, and `pnpm --filter ./frontend/devops exec vue-tsc --noEmit -p tsconfig.app.json` and `pnpm --filter ./frontend/devops exec vite build` pass. `grep -c '@simpleerp/' frontend/devops/package.json` prints 1 (its own name only).

**Brief:**

Create the DevOps console app in `frontend/devops/`: Vue 3, TypeScript, Vite and Pinia (D407 `docs/specs/06-decisions/technical/d407-front-end.md`, `AGENT.md`, Front ends). It follows the layout of D438 `docs/specs/06-decisions/technical/d438-repository-layout.md` and the repository layout page `docs/technical/architecture/repository-layout.md`.

**It is the closed console of the hosted service** (D388 `docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md`, P1 page `docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md`), so it must be self-contained:
- It depends on no `@simpleerp/*` workspace package (not ui, tokens, i18n, api-client or config).
- It copies no AGPL source of this repository.
- Its tokens and components are written from the specification pages (`docs/specs/04-ux/design-system/tokens.md`, the mock-ups' CSS variables).

`package.json`:
- name `@simpleerp/devops` (the scope `tests/conventions/` requires), `private: true`, `license: UNLICENSED`, `type: module`, engines node >=22.
- scripts `dev`, `build` (`vue-tsc --build && vite build`), `lint` (`eslint . --ignore-pattern '!e2e/**'`), `typecheck` (`vue-tsc --build && tsc -p e2e/tsconfig.json --noEmit`) and `test` (`vitest run`), as in `frontend/backoffice/package.json`.
- Dependencies pinned to the exact versions the lockfile already holds for the back office (vue, vue-router, pinia, lucide-vue-next; @playwright/test, @axe-core/playwright, axe-core, vitest, jsdom, @vue/test-utils, vite, @vitejs/plugin-vue, typescript, vue-tsc, eslint, globals, @types/node). Add no package the lockfile does not already hold.

Configuration:
- The tsconfigs are standalone (no extends of `@simpleerp/config`). `tsconfig.vitest.json` covers `tests/**`.
- `vite.config.ts` holds the Vitest settings: jsdom, include `tests/**/*.test.ts`, no setup file.
- `eslint.config.js` is a flat config with the plugins the lockfile already holds.

App:
- `createDevopsApp.ts` builds the app with Pinia, the router and i18n.
- `routes.ts` exports a typed route array holding only a redirect from `/` to `/requests`; K16 adds the screens.
- `navigation/items.ts` exports the menu item type and an empty array; K16 fills it.
- `AppShell.vue`: side navigation from `items.ts`, top bar, skip link, main landmark, light and dark from `prefers-color-scheme` through `data-theme`.
- `tokens.css`: the light and dark tokens of the design system.
- `createDevopsI18n.ts`: a small translate function of its own over every `src/locales/<lang>/*.json` (merged through `import.meta.glob`, eager), with English and French, and the language from `navigator.language`. No new dependency.
- `common.json` (en and fr) holds the shell's texts.

Workspace: add `frontend/devops` to `pnpm-workspace.yaml` and run `pnpm install` to update `pnpm-lock.yaml`.

### <a id="k19"></a>K19: The intake service's read API for the lists and the USER ticket

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K18](#k18) | [K20](#k20) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/src/erp_devops/api/http/reads/`
- `backend/services/devops/src/erp_devops/api/http/app_builder.py`
- `backend/services/devops/src/erp_devops/service/reads/`
- `backend/services/devops/src/erp_devops/models/reads/`
- `backend/services/devops/src/erp_devops/storage/reads/`
- `backend/services/devops/src/erp_devops/storage/github/github_app_client.py`
- `backend/services/devops/src/erp_devops/storage/intake/intake_record_repository.py`

**Done when:** `uv run --package devops pytest backend/services/devops/tests -n 2` passes from `backend/services/devops/`, with ruff and mypy clean on the service.

**Brief:**

Build the read API whose tests K18 wrote, in the closed service `backend/services/devops/`, until they pass.

Specifications applied:
- E-F25-01 `docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md`
- E-F25-02 `docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md`
- E-F25-03 `docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md`
- S-F25-03, S-F25-L01, S-F25-L02, S-F25-L03 in `docs/specs/02-functional/f25-devops-agents/screens/` (their fields, columns, filters, facets, saved views, states and the server page size)
- UC-F25-03 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md`
- BR-F25-02 (one USER feature, one ticket), BR-F25-09 (plain words), BR-F25-12 (security reports stay private: a security report is never listed or read through this API) in `docs/specs/02-functional/f25-devops-agents/business-rules/`
- D388 `docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md` (closed service: no AGPL code, tests included)
- The paging shape of `CursorPage` (`items`, `next_cursor`), rebuilt in the service's own models, never imported: `erp_models` is AGPL (D388)

The read API (decided by the person on 2026-11-28, since no specification page defines it, and T1.08 built only `POST /v1/intake/requests` and `/v1/health`): versioned routes under `/v1`, read only, that serve what the screens S-F25-03, S-F25-L01, S-F25-L02 and S-F25-L03 show and nothing more: one list each of the bug or feature requests (E-F25-01, from the intake record repository of `storage/intake/`), the USER features (E-F25-02) and the USER tickets (E-F25-03), paged by cursor with `CursorPage` and a server page size of 50, with the filters, the facet counts and the saved views those list pages name; and one read by id of a USER ticket with its feature and its triage state, as S-F25-03 shows it. USER features and tickets are GitHub issues filed by T1.08: read them through the storage layer's GitHub App client (`storage/github/`), never another way. Choose the paths, parameters and field names from the entity pages' field names, the most conservative way, and record each as an assumption (TKT-8): the reviewer checks them. Invent no field the entity pages do not hold. A security report is never returned (BR-F25-12). Follow the layers of AGENT.md (`api` calls `service`, `service` calls `storage`, models in `models/`), and the five-file folder limit: `api/http/` already holds five files, so the new routers go in `api/http/reads/`.

Register the new routers in `api/http/app_builder.py`. Add to the GitHub App client only the read calls the lists need (issues by label, one issue by number), and to the intake record repository only the listing it needs. Every rule of AGENT.md applies (one class per file, five files per folder, docstrings, logging, exceptions with `SE` names). Report each choice where a reasonable alternative existed.

**The read API contract (set in the plan on 2026-11-28 by the person's decision: no specification page defines it, and T1.08 built only `POST /v1/intake/requests` and `GET /v1/health`).** K18 tests it, K19 builds it, and the console's tests stand it in with `page.route` or the stand-in server, all with exactly these paths, parameters and fields. All routes are read only, JSON, under `/v1/intake`, and answer an error with the problem body of `api/http/problem_handler.py` (404 for an unknown id, 422 for a bad parameter):
- `GET /v1/intake/requests`: the bug or feature requests (E-F25-01).
- `GET /v1/intake/requests/{reference}`: one request, by the `reference` of its intake receipt.
- `GET /v1/intake/user-features`: the USER features (E-F25-02).
- `GET /v1/intake/user-tickets`: the USER tickets (E-F25-03).
- `GET /v1/intake/user-tickets/draft`: the next waiting request, as the draft of the USER ticket S-F25-03 opens (404 when none waits).
- `GET /v1/intake/user-tickets/{issue}`: one filed USER ticket by its issue number, with its `feature` (the E-F25-02 item) and its `triage` (`severity`, `priority`, `state`), as S-F25-03 shows it.
- **Lists** take `cursor` (the opaque `next_cursor` of the previous page), `limit` (1 to 50, default 50, the server page size of the list pages), `view` (the id of a saved view the list page names) and one parameter per filter of the list page, named after the entity field it filters in snake_case. They answer `{"items": [...], "next_cursor": <string or null>, "total": <int>, "facets": {<field>: {<value>: <count>}}}`: the shape of a cursor page (`items`, `next_cursor`) plus `total` and `facets`, as a model of the service's own `models/reads/`: the closed service imports no `erp_models` nor any AGPL package, tests included (D388, `tests/boundary/test_agpl_boundary.py`).
- **Fields** are the entity pages' field names in snake_case (`company`, `reporter`, `kind`, `text`; `issue`, `label`, `ticket`; `issue`, `component_label`, `reporters`), plus `reference` and `status` on a request, and only the fields the screen and list pages show besides. Each field outside the entity pages is recorded as an assumption (TKT-8) for the reviewer.
- **A security report stays private (BR-F25-12):** a request that is one is listed and read with `private: true`, `issue: null` and no `text`; no route returns its issue, its advisory or its text.
- USER features and tickets are the GitHub issues T1.08 files: the service reads them through the storage layer's GitHub App client (`storage/github/`); requests come from the intake record repository (`storage/intake/`).

**Serve what the console's tests stand in.** The test writers K01, K02, K03 and K05 stood the read API in with the fields the screens show: read `frontend/devops/e2e/fixtures/` (`intakeApi.ts`, `userTicketApi.ts`, `listApi.ts`) and `frontend/devops/tests/api/standInIntake.ts` before you build, and serve exactly the paths, parameters and fields they use (for example `case_state` on a private request, the E-F25-12 state, and `examples`), so that the console and the service agree. A field they use that no specification page holds is recorded as an assumption for the reviewer. If two of them disagree, follow the contract above and report the difference.

### <a id="k08"></a>K08: Typed intake API client with retries

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K05](#k05), [K07](#k07) | [K13](#k13), [K14](#k14), [K15](#k15) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/api/intakeClient.ts`
- `frontend/devops/src/api/intakeTypes.ts`
- `frontend/devops/src/api/intakeError.ts`

**Done when:** From `frontend/devops`, `npx vitest run tests/api` passes, `npx eslint src/api` passes, and `npx vue-tsc --noEmit -p tsconfig.app.json` passes.

**Brief:**

Implement the client through which the console reaches the intake API of the closed `devops` service (T1.08), to the contract and tests of K05 (`frontend/devops/tests/api/intakeClient.test.ts`).

Specifications applied:
- UC-F25-01 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md` (4e: send fails, retried; any step: retried first, then the D122 message)
- UC-F25-02 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md`
- UC-F25-03 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md`
- BR-F25-09 `docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md`
- BR-F25-12 `docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md`
- BR-F25-02 `docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md`
- E-F25-01 `docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md`
- E-F25-02 `docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md`
- E-F25-03 `docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md`
- D408 `docs/specs/06-decisions/technical/d408-performance-and-profiles.md` (lists paged on the server)

Rules:
- `createIntakeClient({ baseUrl, fetch?, retries = 2, retryDelayMs })`.
- Retry network errors and 502, 503 and 504 with the same body, then throw `IntakeError('unavailable')`. Never retry a 4xx: throw `refused` with its RFC 9457 problem body. A fetch while offline throws `offline`.
- List queries ask for 50 per page by default.
- A screenshot Blob is sent unchanged in the request.
- Paths, methods and fields are exactly those of T1.08's routers in `backend/services/devops` and its T1.06 models (or its OpenAPI document). Invent none, and report a missing one as blocked (TKT-19).
- Import no `@simpleerp/*` package (D388 `docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md`).

### <a id="k09"></a>K09: Screenshot masking before sending

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K04](#k04), [K07](#k07) | [K13](#k13) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/screenshot/maskPixels.ts`
- `frontend/devops/src/screenshot/maskScreenshot.ts`

**Done when:** From `frontend/devops`, `npx vitest run tests/screenshot` passes, `npx eslint src/screenshot` passes, and `npx vue-tsc --noEmit -p tsconfig.app.json` passes.

**Brief:**

Implement the masking of a screenshot before it is sent (criterion 4 of TICKET.md, UC-F25-01 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md` step 3 "Add a masked screenshot if needed", S-F25-01 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-01-report-a-bug.md`).

`maskPixels.ts` follows the contract and tests of K04 (`frontend/devops/tests/screenshot/maskPixels.test.ts`):
- `MaskArea` and `maskPixels(pixels, width, height, areas)`.
- It returns a new RGBA array with the areas opaque black, clamped to the image.
- It never changes its input, and throws a `RangeError` on a bad length.

`maskScreenshot.ts` exports `maskScreenshot(image: Blob, areas: MaskArea[]): Promise<Blob>`:
- It decodes the image with `createImageBitmap`, draws it on a canvas, applies `maskPixels` to its `ImageData`, and re-encodes it as PNG.
- Re-encoding drops every metadata block of the original. Only the masked PNG leaves the function, and the original is never sent.
- It is browser-only; the Playwright tests of K01 cover it through the screen.

Import no `@simpleerp/*` package (D388 `docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md`).

### <a id="k10"></a>K10: Composables for online state, slow loads and server-paged lists

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K06](#k06), [K07](#k07) | [K13](#k13), [K14](#k14), [K15](#k15) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/network/useOnline.ts`
- `frontend/devops/src/network/useLoadProgress.ts`
- `frontend/devops/src/lists/usePagedList.ts`

**Done when:** From `frontend/devops`, `npx vitest run tests/network tests/lists` passes, `npx eslint src/network src/lists` passes, and `npx vue-tsc --noEmit -p tsconfig.app.json` passes.

**Brief:**

Implement the three composables to the contracts and tests of K06 (`frontend/devops/tests/network/useOnline.test.ts`, `tests/network/useLoadProgress.test.ts`, `tests/lists/usePagedList.test.ts`). The catalogue test of K06 passes only once K07, K13, K14 and K15 have written the catalogues; it is not this task's.

- `useOnline`: follows the `online` and `offline` events. It is the Offline state of S-F25-01 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-01-report-a-bug.md`, S-F25-02 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-02-request-a-feature.md` and S-F25-03 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-03-user-ticket.md`: nothing is queued.
- `useLoadProgress(thresholdMs = 1000)`: `slow` turns true past the threshold, for the progress line of the Loading states, within 1 second (D408 `docs/specs/06-decisions/technical/d408-performance-and-profiles.md`).
- `usePagedList` with `PAGE_SIZE = 50`: states loading, listed, filtered, no-result, empty and error, with `retry`. These are the states of S-F25-L01 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l01-bug-or-feature-requests.md`, S-F25-L02 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l02-user-features.md` and S-F25-L03 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l03-user-tickets.md`; the lists are paged on the server (performance `docs/specs/05-non-functional/performance.md`).

Use Vue's reactivity only, with no new dependency.

### <a id="k11"></a>K11: Shared components of the console: form field, data table, empty state, facet panel, KPI strip, chart, badges, banners

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K01](#k01), [K02](#k02), [K03](#k03), [K07](#k07) | [K13](#k13), [K14](#k14), [K15](#k15) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/components/FormField.vue`
- `frontend/devops/src/components/DataTable.vue`
- `frontend/devops/src/components/EmptyState.vue`
- `frontend/devops/src/components/FacetPanel.vue`
- `frontend/devops/src/components/KpiStrip.vue`
- `frontend/devops/src/components/CountChart.vue`
- `frontend/devops/src/components/StateBadge.vue`
- `frontend/devops/src/components/OfflineBanner.vue`
- `frontend/devops/src/components/ErrorMessage.vue`
- `frontend/devops/src/components/PlaceholderRows.vue`
- `frontend/devops/src/components/LoadProgress.vue`

**Done when:** From `frontend/devops`, `npx eslint src/components` passes, and `npx vue-tsc --noEmit -p tsconfig.app.json` passes.

**Brief:**

Write the console's own components, used by the screens of K13, K14 and K15. They are written from the design-system pages, never copied from `frontend/packages/ui` (closed code, D388 `docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md`):
- `FormField.vue`: C-02 `docs/specs/04-ux/design-system/components/c-02-form-field.md`, a labelled control with help and error.
- `DataTable.vue`: C-03 `docs/specs/04-ux/design-system/components/c-03-data-table.md`, sortable headers, row selection, an Open › link, sideways scroll on a phone, a named landmark.
- `EmptyState.vue`: C-10 `docs/specs/04-ux/design-system/components/c-10-empty-state.md`.
- `FacetPanel.vue`: C-15 `docs/specs/04-ux/design-system/components/c-15-facet-panel.md`, counts, a drawer on a phone that returns the focus to its button.
- `KpiStrip.vue`: C-16 `docs/specs/04-ux/design-system/components/c-16-kpi-strip.md`.
- `CountChart.vue`: C-09 `docs/specs/04-ux/design-system/components/c-09-chart.md`, count by state in SVG.
- `StateBadge.vue`: the state as text, never colour alone.
- `OfflineBanner.vue`: the banner of the Offline states.
- `ErrorMessage.vue`: the D122 pattern `docs/specs/06-decisions/ux/d122-error-message-standard.md`, with title, why, action and reference, announced with `role=alert`.
- `PlaceholderRows.vue` and `LoadProgress.vue`: the Loading states, within 1 second (D408 `docs/specs/06-decisions/technical/d408-performance-and-profiles.md`).

Match the look of the mock-ups of S-F25-01 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-01-report-a-bug.md`, S-F25-02 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-02-request-a-feature.md`, S-F25-03 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-03-user-ticket.md` and the lists S-F25-L01 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l01-bug-or-feature-requests.md`, S-F25-L02 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l02-user-features.md` and S-F25-L03 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l03-user-tickets.md` (`docs/specs/04-ux/mockups/src/f25-devops-agents/`), using the tokens of `src/styles/tokens.css` (K07). Keep the roles and accessible names the Playwright tests of K01, K02 and K03 rely on. Texts come in through props or slots; the components hold no catalogue of their own.

### <a id="k12"></a>K12: The console's image and its compose.e2e.yaml service

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K01](#k01), [K07](#k07) | [K16](#k16), [K17](#k17) |

**Files** (only this task may change them in its wave):

- `frontend/devops/Dockerfile`
- `frontend/devops/nginx.conf`
- `compose.e2e.yaml`

**Done when:** `docker compose -f compose.e2e.yaml config` passes, and `docker build -f frontend/devops/Dockerfile .` succeeds once K16 is integrated (before that, `hadolint`-free review and `docker compose config` are the checks). The image is removed after the build (TKT-27).

**Brief:**

Give the console its one image, so that the Playwright tests of K01, K02 and K03 run against what ships (`AGENT.md`, Docker images and Front ends; D438 `docs/specs/06-decisions/technical/d438-repository-layout.md`). Model it on `frontend/backoffice/Dockerfile` and `frontend/backoffice/nginx.conf`.

`Dockerfile`:
- Multi-stage, with the build context at the repository root.
- `pnpm install --frozen-lockfile --filter ./frontend/devops...`: no `frontend/packages/`, since the console uses none (D388 `docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md`).
- `vite build`, then `nginxinc/nginx-unprivileged:alpine`, listening on 8080, with a HEALTHCHECK.

`nginx.conf`:
- It serves the SPA with `try_files ... /index.html`.
- It proxies `/v1/` to `${ERP_DEVOPS_URL}` (default `http://devops:8000`, the T1.08 service) through a resolver variable, so that a missing upstream never stops the image from starting.

`compose.e2e.yaml`: add a service `devops-console` with:
- image `${ERP_IMAGE_PREFIX}-devops:${ERP_IMAGE_TAG}` (images.yml names an image after its folder);
- `build` with context `.` and dockerfile `frontend/devops/Dockerfile`;
- ports `${ERP_DEVOPS_PORT:-8081}:8080`;
- a wget healthcheck like the backoffice's.

Leave the other services unchanged. The Playwright tests stand in the intake API with `page.route`, so the T1.08 service is not added (see the plan's assumptions).

### <a id="k20"></a>K20: README of backend/services/devops for the read API, and its graphs

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 3 | [K19](#k19) | none |

**Files** (only this task may change them in its wave):

- `backend/services/devops/README.md`
- `backend/services/devops/.graphify/`
- `backend/services/.graphify/`
- `backend/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check` prints nothing for the three folders.

**Brief:**

Update the README of `backend/services/devops/` (TKT-29, the `readme` skill) for the read API K19 built: the routes, what each list and read returns, the paging, and why a security report is never returned (BR-F25-12). Then redraw the graphs of `backend/services/devops`, `backend/services` and `backend` with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`.

### <a id="k13"></a>K13: Views of S-F25-01 Report a bug and S-F25-02 Request a feature, with the screenshot masker

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 4 | [K01](#k01), [K08](#k08), [K09](#k09), [K10](#k10), [K11](#k11) | [K16](#k16) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/intake/ReportBugView.vue`
- `frontend/devops/src/views/intake/RequestFeatureView.vue`
- `frontend/devops/src/views/intake/ScreenshotMasker.vue`
- `frontend/devops/src/views/intake/intakeRoutes.ts`
- `frontend/devops/src/locales/en/intake.json`
- `frontend/devops/src/locales/fr/intake.json`

**Done when:** From `frontend/devops`, `npx eslint src/views/intake` passes and `npx vue-tsc --noEmit -p tsconfig.app.json` passes, and K16's Playwright run of `e2e/intake/report-a-bug.e2e.ts` and `e2e/intake/request-a-feature.e2e.ts` passes.

**Brief:**

Build the two customer intake screens, so that the Playwright tests of K01 (`frontend/devops/e2e/intake/report-a-bug.e2e.ts`, `request-a-feature.e2e.ts`) pass.

Specifications applied:
- S-F25-01 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-01-report-a-bug.md`
- S-F25-02 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-02-request-a-feature.md`
- UC-F25-01 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md`
- UC-F25-02 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md`
- BR-F25-09 `docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md`
- BR-F25-12 `docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md`
- E-F25-01 `docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md`
- FL-F25-01 `docs/specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md`
- D408 `docs/specs/06-decisions/technical/d408-performance-and-profiles.md`
- D122 `docs/specs/06-decisions/ux/d122-error-message-standard.md`
- Mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/01-intake/` and `.../states/s-f25-0{1,2}-*`, and the error E1 `.../06-vulnerability-handling/u07-administrator/e1-report-a-bug-refused-desktop.html`.

Routes:
- `/report-a-bug` and `/request-a-feature`: a new report or request.
- `/report-a-bug/:id` and `/request-a-feature/:id`: sent, read-only, with the E-F25-01 and E-F25-12 badges.

`intakeRoutes.ts` exports these route records (lazy views) for K16.

States:
- Normal: the form. For a bug, a description and an optional masked screenshot; for a feature, the need and its examples.
- Empty: never empty.
- Loading: placeholder rows, the data within 1 second, a progress line when slow (`useLoadProgress`).
- Error: `ErrorMessage`, keeping what was typed.
- Read-only.
- Offline: `useOnline`, `OfflineBanner`, the form kept, Send disabled, nothing queued.

Sending:
- On send, show "received" in plain words.
- When the answer is private (security), say it went privately to the maintainers and show no public link.

`ScreenshotMasker.vue`:
- The person picks an image and marks the areas to hide on a preview.
- Only `maskScreenshot(image, areas)` (K09) is ever passed to the client (K08).

Texts go in `src/locales/{en,fr}/intake.json` with the same keys, through the i18n of K07. Use the components of K11, and import no `@simpleerp/*` package (D388 `docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md`).

### <a id="k14"></a>K14: View of S-F25-03 USER ticket

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 4 | [K02](#k02), [K08](#k08), [K10](#k10), [K11](#k11) | [K16](#k16) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/intake/UserTicketView.vue`
- `frontend/devops/src/views/intake/userTicketRoutes.ts`
- `frontend/devops/src/locales/en/userTicket.json`
- `frontend/devops/src/locales/fr/userTicket.json`

**Done when:** From `frontend/devops`, `npx eslint src/views/intake/UserTicketView.vue src/views/intake/userTicketRoutes.ts` passes and `npx vue-tsc --noEmit -p tsconfig.app.json` passes, and K16's Playwright run of `e2e/intake/user-ticket.e2e.ts` passes.

**Brief:**

Build the maintainer's screen S-F25-03 USER ticket, so that the Playwright tests of K02 (`frontend/devops/e2e/intake/user-ticket.e2e.ts`) pass.

Specifications applied:
- S-F25-03 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-03-user-ticket.md`
- UC-F25-03 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md`
- BR-F25-02 `docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md`
- BR-F25-12 `docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md`
- E-F25-02 `docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md`
- E-F25-03 `docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md`
- FL-F25-01 `docs/specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md`
- D408 `docs/specs/06-decisions/technical/d408-performance-and-profiles.md`
- D122 `docs/specs/06-decisions/ux/d122-error-message-standard.md`
- Mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/01-intake/u47-simpleerp-maintainer/3-user-ticket-*.html` and `.../states/s-f25-03-*` (including `u47-simpleerp-maintainer/`).

Routes:
- `/user-ticket`: the draft of the next waiting request, with its labels and the reporter link.
- `/user-ticket/:id`: a filed ticket, read-only, with the badges of E-F25-02 (Active), E-F25-03 (Open, Late, Flagged) and E-F25-11 (Acknowledged, Late, Resolved).

`userTicketRoutes.ts` exports these route records (lazy view) for K16.

States:
- Normal.
- Empty: "No request waiting".
- Loading: placeholders, the data within 1 second, a progress line when slow.
- Error: D122.
- Read-only.
- Offline: the banner, what is on screen kept, every action disabled, nothing queued.

Criterion 6: one USER feature and exactly one ticket are shown, with exactly one of the labels `USER-REPORTED-BUG` or `USER-FEATURE-REQUEST`.

Data comes through the client of K08 only. Texts go in `src/locales/{en,fr}/userTicket.json`. Use the components of K11, and no `@simpleerp/*` package (D388 `docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md`).

### <a id="k15"></a>K15: Views of the lists S-F25-L01, S-F25-L02 and S-F25-L03

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 4 | [K03](#k03), [K08](#k08), [K10](#k10), [K11](#k11) | [K16](#k16) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/lists/BugOrFeatureRequestsView.vue`
- `frontend/devops/src/views/lists/UserFeaturesView.vue`
- `frontend/devops/src/views/lists/UserTicketsView.vue`
- `frontend/devops/src/views/lists/AggregatedList.vue`
- `frontend/devops/src/views/lists/listRoutes.ts`
- `frontend/devops/src/locales/en/lists.json`
- `frontend/devops/src/locales/fr/lists.json`

**Done when:** From `frontend/devops`, `npx eslint src/views/lists` passes and `npx vue-tsc --noEmit -p tsconfig.app.json` passes, and K16's Playwright run of `e2e/lists/` passes, including the three 1-second first-page tests.

**Brief:**

Build the three aggregated lists, so that the Playwright tests of K03 (`frontend/devops/e2e/lists/*.e2e.ts`) pass.

Specifications applied:
- S-F25-L01 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l01-bug-or-feature-requests.md`
- S-F25-L02 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l02-user-features.md`
- S-F25-L03 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l03-user-tickets.md`
- E-F25-01 `docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md`
- E-F25-02 `docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md`
- E-F25-03 `docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md`
- UC-F25-03 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md`
- D408 `docs/specs/06-decisions/technical/d408-performance-and-profiles.md` and the performance budget `docs/specs/05-non-functional/performance.md`
- Mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/lists/`.

Routes: `/requests` (L01), `/user-features` (L02) and `/user-tickets` (L03). `listRoutes.ts` exports these route records (lazy views) for K16.

`AggregatedList.vue` is the shared frame each view configures:
- the KPI strip (count; plus Needs attention, the count in Open, for L03);
- the default chart, count by state;
- the saved views (All and Recently changed; plus Needs attention for L03);
- the facet panel, the chips, the result count announced, and the table with the columns of the page;
- the bulk bar when rows are selected.

The views use `usePagedList` (K10) with pages of 50 from the server, so that the first page shows within 1 second. Every state of the pages: Loading, Listed, Filtered, No result ("Nothing matches these filters", with Clear filters), Empty, Selected, and Error with Retry. On a phone, the table scrolls sideways and the facets open in a drawer.

Open › goes to `/request-a-feature/:id` for L01 and to `/user-ticket/:id` for L02 and L03.

Offer only the actions that have an endpoint in T1.08's API (see the plan's assumptions). Texts go in `src/locales/{en,fr}/lists.json`. Use the components of K11, and no `@simpleerp/*` package (D388 `docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md`).

### <a id="k16"></a>K16: Wire the routes and the menu, and run the full checks and Playwright against the image

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 5 | [K01](#k01), [K02](#k02), [K03](#k03), [K12](#k12), [K13](#k13), [K14](#k14), [K15](#k15) | [K17](#k17) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/router/routes.ts`
- `frontend/devops/src/navigation/items.ts`

**Done when:** From the repository root, all of these pass:
- `pnpm --filter ./frontend/devops run lint`
- `pnpm --filter ./frontend/devops run typecheck`
- `pnpm --filter ./frontend/devops run test`
- `pnpm --filter ./frontend/devops run build`

Then `docker compose -f compose.e2e.yaml up --detach --wait devops-console` followed by `cd frontend/devops && ERP_E2E_DEVOPS_BASE_URL=http://localhost:8081 pnpm exec playwright test --config e2e/playwright.config.ts` passes. The stack is taken down afterwards with `docker compose -f compose.e2e.yaml down --volumes` and the image is removed (TKT-27).

**Brief:**

Register the screens and the menu of the console, then prove the whole app.

`routes.ts`: keep the redirect from `/` to `/requests` and spread the records of `src/views/intake/intakeRoutes.ts` (K13), `src/views/intake/userTicketRoutes.ts` (K14) and `src/views/lists/listRoutes.ts` (K15).

`navigation/items.ts`: the DevOps agents (hosted edition) menu entries, as the entry points of the screen pages say:
- Bug or feature requests, USER features and USER tickets (the lists);
- Report a bug and Request a feature (S-F25-01, S-F25-02).

Each entry carries its route and a lucide icon, and its label from the catalogues; add no catalogue file.

Specifications applied:
- S-F25-01 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-01-report-a-bug.md`
- S-F25-02 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-02-request-a-feature.md`
- S-F25-03 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-03-user-ticket.md`
- S-F25-L01 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l01-bug-or-feature-requests.md`
- S-F25-L02 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l02-user-features.md`
- S-F25-L03 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l03-user-tickets.md`
- FL-F25-01 `docs/specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md`
- D120 `docs/specs/06-decisions/ux/d120-png-mockups.md`
- D408 `docs/specs/06-decisions/technical/d408-performance-and-profiles.md`

If a check fails in a file of another task, report it as blocked with the file and the change (TKT-19), never work around it.

### <a id="k17"></a>K17: README of frontend/devops and update of frontend/README.md, with their graphs

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 6 | [K12](#k12), [K16](#k16) | none |

**Files** (only this task may change them in its wave):

- `frontend/devops/README.md`
- `frontend/devops/.graphify/`
- `frontend/README.md`
- `frontend/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder frontend/devops` and `python3 .claude/scripts/docs/readmes.py check --folder frontend` both print nothing.

**Brief:**

Write `frontend/devops/README.md` for the new package, and update `frontend/README.md` (the folder above). Use the `readme` skill (`.claude/skills/readme/`) and its template, with the shape of the root README (TKT-29, `AGENT.md` READMEs): header with badges for what the folder really uses, a pitch, a status callout, then 📑 Table of contents, 🔭 Overview, 💼 Business logic, ⚙️ How it works (with a Mermaid diagram), 🕸️ Code graph and 📁 Structure, then Usage, Configuration, Testing and Related documentation.

`frontend/devops/README.md`:
- **Business logic:** the intake of customers' requests, with the IDs FL-F25-01 `docs/specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md`, UC-F25-01 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md`, UC-F25-02 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md`, UC-F25-03 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md`, BR-F25-02 `docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md`, BR-F25-09 `docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md` and BR-F25-12 `docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md`, and why a company needs them: the screenshot masked before it leaves the browser, security reports kept private, "received" in plain words, one USER feature with one ticket.
- **How it works:** step by step, each step linked to its file: the shell and i18n, the intake client and its retries, the masking, the composables, the views, the routes, the image and nginx.
- The screens S-F25-01, S-F25-02, S-F25-03, S-F25-L01, S-F25-L02 and S-F25-L03 (pages under `docs/specs/02-functional/f25-devops-agents/screens/`), and the 1-second budget of D408 `docs/specs/06-decisions/technical/d408-performance-and-profiles.md`.
- **Structure:** the tree with one comment per entry.
- **Testing:** Vitest and Playwright against the image of `compose.e2e.yaml`, with `ERP_E2E_DEVOPS_BASE_URL`.
- State plainly that the console is the closed hosted service's front end (D388 `docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md`, repository layout `docs/technical/architecture/repository-layout.md`, DevOps `docs/technical/operations/devops.md`), self-contained, and meant for the private repository.

`frontend/README.md`: add `devops/` to the folder table and the tree, update the status callout, and keep its other sections.

Draw each graph with `python3 .claude/scripts/docs/readmes.py graph --folder frontend/devops` and `--folder frontend`. Invent nothing the code does not do (TKT-8): name what comes later with its ticket (T1.24 duplicates and triage screens, T1.35 customer screens).

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Playwright tests of S-F25-01 Report a bug and S-F25-02 Request a feature, with the e2e config and fixtures",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/playwright.config.ts",
      "frontend/devops/e2e/tsconfig.json",
      "frontend/devops/e2e/fixtures/test.ts",
      "frontend/devops/e2e/fixtures/accessibility.ts",
      "frontend/devops/e2e/fixtures/intakeApi.ts",
      "frontend/devops/e2e/intake/report-a-bug.e2e.ts",
      "frontend/devops/e2e/intake/request-a-feature.e2e.ts"
    ],
    "brief": "Write the Playwright tests of the two customer intake screens of the DevOps console `frontend/devops/` (the app is written in later waves: tests first, TKT-4, TKT-21). Also write the e2e config and the shared fixtures that K02 and K03 import.\n\nSpecifications applied:\n- S-F25-01 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-01-report-a-bug.md`\n- S-F25-02 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-02-request-a-feature.md`\n- FL-F25-01 `docs/specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md`\n- UC-F25-01 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md`\n- UC-F25-02 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md`\n- BR-F25-09 `docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md`\n- BR-F25-12 `docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md`\n- E-F25-01 `docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md`\n- D120 `docs/specs/06-decisions/ux/d120-png-mockups.md`\n- D408 `docs/specs/06-decisions/technical/d408-performance-and-profiles.md`\n- D122 `docs/specs/06-decisions/ux/d122-error-message-standard.md`\n\nMock-ups, one test per state:\n- `docs/specs/04-ux/mockups/src/f25-devops-agents/01-intake/u07-administrator/1-bug-desktop.html`, `.../u13-owner/1-bug-{desktop,phone}.html`, `.../u07-administrator/2-feature-desktop.html` and `.../u13-owner/2-feature-{desktop,phone}.html` (Normal).\n- `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-01-report-a-bug-{empty,loading,read-only,offline}-desktop.html`.\n- `.../states/s-f25-02-request-a-feature-{empty,loading,read-only}-desktop.html` and `.../states/s-f25-02-request-a-feature-offline-phone.html`.\n- The entity-state mock-ups under `.../states/u07-administrator/` and `.../states/u13-owner/` named `s-f25-01-report-a-bug-e-f25-*` and `s-f25-02-request-a-feature-e-f25-*`: the badges Active, and Reported, Confirmed, Fixed, Closed of E-F25-12.\n- The error mock-up `docs/specs/04-ux/mockups/src/f25-devops-agents/06-vulnerability-handling/u07-administrator/e1-report-a-bug-refused-desktop.html`.\n\nRoutes this plan fixes:\n- `/report-a-bug`: a new report.\n- `/report-a-bug/:id`: a sent report, read-only.\n- `/request-a-feature` and `/request-a-feature/:id`: the same for a feature request.\n\nWhat to cover, for each screen:\n- One test per state the screen page lists: Normal, Empty (never empty: the form), Loading, Error, Read-only and Offline. Loading means placeholder rows first, then the data within 1 second, and a progress line saying what loads when the stand-in answers late. Error follows D122 (title, why, action) and what was typed stays on the screen. Read-only means the sent record cannot be edited. For Offline, use `context.setOffline(true)`: the banner shows, the form stays filled, Send is disabled and no request is queued or sent.\n- One test per entity state badge.\n- Criteria 2 and 5 of TICKET.md: a sent bug or need shows the status \"received\" in plain words.\n- Criterion 3: a report the intake answers as a possible vulnerability is told \"sent privately to the maintainers\" and shows no public issue link.\n- Criterion 4: after a screenshot is added and an area marked, the request body sent carries an image that is not byte-equal to the original file, and the preview shows the masked area.\n- A failed send is retried once by the client before the D122 message shows.\n\nAssert what each mock-up shows (titles, labels, banners, badges, buttons, through roles and accessible names), never a pixel comparison with the PNGs.\n\nThe API calls are stood in with `page.route` in `e2e/fixtures/intakeApi.ts`:\n- Take every path, method and field name from the intake API of T1.08: the `api/http/` routers of `backend/services/devops` and its models from T1.06, or its committed OpenAPI document. Invent none.\n- If an answer the screens need has no endpoint there, report it as blocked (TKT-19) instead of making one up.\n\nConfig (`e2e/playwright.config.ts`), modelled on `frontend/backoffice/e2e/playwright.config.ts`:\n- `testMatch: '**/*.e2e.ts'`.\n- baseURL from `process.env.ERP_E2E_DEVOPS_BASE_URL ?? 'http://localhost:8081'`.\n- Projects `light` and `dark`, desktop 1440x900, locale en-GB. A phone state sets the viewport 390x844 with `test.use`.\n- `outputDir ../test-results` and the HTML reporter to `../playwright-report`.\n- `e2e/tsconfig.json` mirrors the back office's.\n\nFixtures:\n- `e2e/fixtures/test.ts` exports exactly `test` (the base test extended with an automatic axe check after each test, from `e2e/fixtures/accessibility.ts`, using `@axe-core/playwright` as the back office does) and `expect`. K02 and K03 import them.\n\nThe tests run against the real image started by `compose.e2e.yaml` (`AGENT.md`, Front ends), never a dev server. Use English texts as the mock-ups write them. Import nothing from `frontend/packages/` or `frontend/backoffice/`: the console is closed code and links no AGPL code (D388 `docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md`, repository layout `docs/technical/architecture/repository-layout.md`).",
    "done_when": "The seven files exist, and `npx tsc -p frontend/devops/e2e/tsconfig.json --noEmit` reports only missing-module errors for app code not written yet. Every state of S-F25-01 and S-F25-02 listed on their screen pages, and each entity-state mock-up, has its own named test. `grep -c \"test(\" frontend/devops/e2e/intake/report-a-bug.e2e.ts frontend/devops/e2e/intake/request-a-feature.e2e.ts` shows at least 10 and 7.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Playwright tests of S-F25-03 USER ticket",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/fixtures/userTicketApi.ts",
      "frontend/devops/e2e/intake/user-ticket.e2e.ts"
    ],
    "brief": "Write the Playwright tests of the maintainer's screen S-F25-03 USER ticket in the DevOps console `frontend/devops/` (TKT-21; the app comes in later waves).\n\nSpecifications applied:\n- S-F25-03 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-03-user-ticket.md`\n- UC-F25-03 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md`\n- BR-F25-02 `docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md`\n- BR-F25-12 `docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md`\n- E-F25-02 `docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md`\n- E-F25-03 `docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md`\n- FL-F25-01 `docs/specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md`\n- D120 `docs/specs/06-decisions/ux/d120-png-mockups.md`\n- D408 `docs/specs/06-decisions/technical/d408-performance-and-profiles.md`\n- D122 `docs/specs/06-decisions/ux/d122-error-message-standard.md`\n\nMock-ups, one test each:\n- `docs/specs/04-ux/mockups/src/f25-devops-agents/01-intake/u47-simpleerp-maintainer/3-user-ticket-{desktop,phone}.html` (Normal: the USER ticket draft with its labels and the reporter link).\n- `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-03-user-ticket-{empty,loading,read-only}-desktop.html` and `.../states/s-f25-03-user-ticket-offline-phone.html`.\n- The entity-state mock-ups `.../states/u47-simpleerp-maintainer/s-f25-03-user-ticket-e-f25-*-{desktop,phone}.html`: the USER feature Active; the USER ticket Open, Late, Flagged; the Triage Acknowledged, Late, Resolved.\n\nRoutes this plan fixes:\n- `/user-ticket`: the draft of the next waiting request.\n- `/user-ticket/:id`: a filed ticket, read-only.\n\nWhat to cover:\n- Normal.\n- Empty: \"No request waiting\".\n- Loading: placeholder rows, then the data within 1 second, and a progress line when late.\n- Error: D122.\n- Read-only.\n- Offline (`context.setOffline(true)`): the banner shows, what is on screen stays visible, every action is disabled and nothing is sent.\n- Criterion 6 of TICKET.md: a filed bug shows exactly one USER feature and one ticket, with exactly one of the labels `USER-REPORTED-BUG` or `USER-FEATURE-REQUEST`.\n\nAssert roles, accessible names and texts, never pixels.\n\nStand in the API with `page.route` in `e2e/fixtures/userTicketApi.ts`, taking every path and field from the intake API of T1.08 and the read API of K19 (`backend/services/devops` routers and T1.06 models, or its OpenAPI document). Invent none. If one is missing, report it as blocked (TKT-19).\n\nImport `test` and `expect` from `../fixtures/test` (written by K01 in this wave: `export const test` with an automatic axe check, `export { expect }`). Do not write that file. Import nothing from `frontend/packages/` or `frontend/backoffice/` (D388 `docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md`).\n\n**The read API contract (set in the plan on 2026-11-28 by the person's decision: no specification page defines it, and T1.08 built only `POST /v1/intake/requests` and `GET /v1/health`).** K18 tests it, K19 builds it, and the console's tests stand it in with `page.route` or the stand-in server, all with exactly these paths, parameters and fields. All routes are read only, JSON, under `/v1/intake`, and answer an error with the problem body of `api/http/problem_handler.py` (404 for an unknown id, 422 for a bad parameter):\n- `GET /v1/intake/requests`: the bug or feature requests (E-F25-01).\n- `GET /v1/intake/requests/{reference}`: one request, by the `reference` of its intake receipt.\n- `GET /v1/intake/user-features`: the USER features (E-F25-02).\n- `GET /v1/intake/user-tickets`: the USER tickets (E-F25-03).\n- `GET /v1/intake/user-tickets/draft`: the next waiting request, as the draft of the USER ticket S-F25-03 opens (404 when none waits).\n- `GET /v1/intake/user-tickets/{issue}`: one filed USER ticket by its issue number, with its `feature` (the E-F25-02 item) and its `triage` (`severity`, `priority`, `state`), as S-F25-03 shows it.\n- **Lists** take `cursor` (the opaque `next_cursor` of the previous page), `limit` (1 to 50, default 50, the server page size of the list pages), `view` (the id of a saved view the list page names) and one parameter per filter of the list page, named after the entity field it filters in snake_case. They answer `{\"items\": [...], \"next_cursor\": <string or null>, \"total\": <int>, \"facets\": {<field>: {<value>: <count>}}}`: the shape of a cursor page (`items`, `next_cursor`) plus `total` and `facets`, as a model of the service's own `models/reads/`: the closed service imports no `erp_models` nor any AGPL package, tests included (D388, `tests/boundary/test_agpl_boundary.py`).\n- **Fields** are the entity pages' field names in snake_case (`company`, `reporter`, `kind`, `text`; `issue`, `label`, `ticket`; `issue`, `component_label`, `reporters`), plus `reference` and `status` on a request, and only the fields the screen and list pages show besides. Each field outside the entity pages is recorded as an assumption (TKT-8) for the reviewer.\n- **A security report stays private (BR-F25-12):** a request that is one is listed and read with `private: true`, `issue: null` and no `text`; no route returns its issue, its advisory or its text.\n- USER features and tickets are the GitHub issues T1.08 files: the service reads them through the storage layer's GitHub App client (`storage/github/`); requests come from the intake record repository (`storage/intake/`).",
    "done_when": "Both files exist, and `frontend/devops/e2e/intake/user-ticket.e2e.ts` holds one named test per state of the S-F25-03 page (Normal, Empty, Loading, Error, Read-only, Offline), one per entity-state mock-up, and one for criterion 6 (at least 14 `test(` calls).",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Playwright tests of the lists S-F25-L01, S-F25-L02 and S-F25-L03, with the 1-second first page",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/fixtures/listApi.ts",
      "frontend/devops/e2e/lists/bug-or-feature-requests.e2e.ts",
      "frontend/devops/e2e/lists/user-features.e2e.ts",
      "frontend/devops/e2e/lists/user-tickets.e2e.ts"
    ],
    "brief": "Write the Playwright tests of the three aggregated lists of the DevOps console `frontend/devops/` (TKT-21; the app comes in later waves).\n\nSpecifications applied:\n- S-F25-L01 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l01-bug-or-feature-requests.md`\n- S-F25-L02 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l02-user-features.md`\n- S-F25-L03 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l03-user-tickets.md`\n- E-F25-01 `docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md`\n- E-F25-02 `docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md`\n- E-F25-03 `docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md`\n- UC-F25-03 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md`\n- D408 `docs/specs/06-decisions/technical/d408-performance-and-profiles.md`\n- performance budget `docs/specs/05-non-functional/performance.md`\n- D120 `docs/specs/06-decisions/ux/d120-png-mockups.md`\n\nMock-ups: `docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l01-*-{desktop,phone}.html`, `.../lists/s-f25-l02-*` and `.../lists/s-f25-l03-*`, one per persona and device.\n\nRoutes this plan fixes:\n- `/requests` (L01)\n- `/user-features` (L02)\n- `/user-tickets` (L03)\n\nFor each list, one test per state of its page:\n- Loading: the KPI strip, the facets and the table as placeholders.\n- Listed: the first 50 rows of the saved view, the KPI strip (count; plus Needs attention, the count in Open, for L03) and the facet counts.\n- Filtered: chips and the result count.\n- No result: \"Nothing matches these filters\", with Clear filters.\n- Empty.\n- Selected: the bulk bar.\n- Error: Retry.\n\nThe columns are those of the page (L01: Company, State, Kind; L02 and L03: Issue, State), with state badges. Open › leads to S-F25-02 (L01) and to S-F25-03 (L02, L03). Saved views: All and Recently changed, plus Needs attention for L03. On a phone (390x844), the table scrolls sideways and the facet panel is a drawer.\n\nCriterion 7 of TICKET.md, one test per list:\n- The request sent asks the server for a page of 50 (server paging).\n- The first row is visible within 1000 ms of `page.goto` while the stand-in answers at once.\n\nTest only the actions that have an endpoint in T1.08's API; leave out those without (see the plan's assumptions).\n\nStand in the API with `page.route` in `e2e/fixtures/listApi.ts`, with every path, query parameter and field taken from the intake API of T1.08 and the read API of K19 (`backend/services/devops` routers and T1.06 models, or its OpenAPI document). Invent none. Report a missing list endpoint as blocked (TKT-19).\n\nImport `test` and `expect` from `../fixtures/test` (K01, this wave). Do not write it. Assert roles, accessible names and texts, never pixels. Import nothing from `frontend/packages/` or `frontend/backoffice/` (D388 `docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md`).\n\n**The read API contract (set in the plan on 2026-11-28 by the person's decision: no specification page defines it, and T1.08 built only `POST /v1/intake/requests` and `GET /v1/health`).** K18 tests it, K19 builds it, and the console's tests stand it in with `page.route` or the stand-in server, all with exactly these paths, parameters and fields. All routes are read only, JSON, under `/v1/intake`, and answer an error with the problem body of `api/http/problem_handler.py` (404 for an unknown id, 422 for a bad parameter):\n- `GET /v1/intake/requests`: the bug or feature requests (E-F25-01).\n- `GET /v1/intake/requests/{reference}`: one request, by the `reference` of its intake receipt.\n- `GET /v1/intake/user-features`: the USER features (E-F25-02).\n- `GET /v1/intake/user-tickets`: the USER tickets (E-F25-03).\n- `GET /v1/intake/user-tickets/draft`: the next waiting request, as the draft of the USER ticket S-F25-03 opens (404 when none waits).\n- `GET /v1/intake/user-tickets/{issue}`: one filed USER ticket by its issue number, with its `feature` (the E-F25-02 item) and its `triage` (`severity`, `priority`, `state`), as S-F25-03 shows it.\n- **Lists** take `cursor` (the opaque `next_cursor` of the previous page), `limit` (1 to 50, default 50, the server page size of the list pages), `view` (the id of a saved view the list page names) and one parameter per filter of the list page, named after the entity field it filters in snake_case. They answer `{\"items\": [...], \"next_cursor\": <string or null>, \"total\": <int>, \"facets\": {<field>: {<value>: <count>}}}`: the shape of a cursor page (`items`, `next_cursor`) plus `total` and `facets`, as a model of the service's own `models/reads/`: the closed service imports no `erp_models` nor any AGPL package, tests included (D388, `tests/boundary/test_agpl_boundary.py`).\n- **Fields** are the entity pages' field names in snake_case (`company`, `reporter`, `kind`, `text`; `issue`, `label`, `ticket`; `issue`, `component_label`, `reporters`), plus `reference` and `status` on a request, and only the fields the screen and list pages show besides. Each field outside the entity pages is recorded as an assumption (TKT-8) for the reviewer.\n- **A security report stays private (BR-F25-12):** a request that is one is listed and read with `private: true`, `issue: null` and no `text`; no route returns its issue, its advisory or its text.\n- USER features and tickets are the GitHub issues T1.08 files: the service reads them through the storage layer's GitHub App client (`storage/github/`); requests come from the intake record repository (`storage/intake/`).",
    "done_when": "The four files exist. Each list file holds one named test per state of its page (Loading, Listed, Filtered, No result, Empty, Selected, Error), a phone test, and a test that the first page of 50 shows within 1000 ms.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Vitest tests of the screenshot masking",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/tests/screenshot/maskPixels.test.ts"
    ],
    "brief": "Write the Vitest tests of the pure masking function that hides parts of a screenshot before it leaves the browser. This is criterion 4 of TICKET.md: \"Add a masked screenshot if needed\" (UC-F25-01 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md`, S-F25-01 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-01-report-a-bug.md`).\n\nThe contract this plan fixes, for `frontend/devops/src/screenshot/maskPixels.ts` (written by K09):\n- `export interface MaskArea { x: number; y: number; width: number; height: number }`\n- `export function maskPixels(pixels: Uint8ClampedArray, width: number, height: number, areas: MaskArea[]): Uint8ClampedArray`\n- It returns a new RGBA array where every pixel inside an area is opaque black (0, 0, 0, 255).\n- Areas are clamped to the image, and an area outside it changes nothing.\n- Overlapping areas work.\n- The input array is never changed.\n- A length that is not `width * height * 4` throws a `RangeError`.\n\nCover each of these rules, with `it.each` for the cases of one rule. Tests live in `frontend/devops/tests/` and run with Vitest in jsdom. Use no mock.",
    "done_when": "`frontend/devops/tests/screenshot/maskPixels.test.ts` exists and covers each rule of the contract, and `npx vitest run tests/screenshot` from `frontend/devops` fails only because `src/screenshot/maskPixels.ts` does not exist yet.",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Vitest tests of the intake API client, against a local stand-in server",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/tests/api/intakeClient.test.ts",
      "frontend/devops/tests/api/standInIntake.ts"
    ],
    "brief": "Write the Vitest tests of the typed client through which the console reaches the intake API of the closed `devops` service, built by T1.08.\n\nSpecifications applied:\n- UC-F25-01 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md`\n- UC-F25-02 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md`\n- UC-F25-03 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md`\n- BR-F25-09 `docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md`\n- BR-F25-12 `docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md`\n- BR-F25-02 `docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md`\n- E-F25-01 `docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md`\n- E-F25-02 `docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md`\n- E-F25-03 `docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md`\n- D408 `docs/specs/06-decisions/technical/d408-performance-and-profiles.md`\n\nThe contract this plan fixes (implemented by K08):\n- `frontend/devops/src/api/intakeClient.ts` exports `createIntakeClient(options: { baseUrl: string; fetch?: typeof fetch; retries?: number; retryDelayMs?: number }): IntakeClient`.\n- The client's methods: `sendBugReport`, `sendFeatureRequest`, `getRequest(id)`, `getUserTicketDraft()`, `getUserTicket(id)`, `listRequests(query)`, `listUserFeatures(query)`, `listUserTickets(query)`.\n- `src/api/intakeTypes.ts` exports the request, answer and page types. `src/api/intakeError.ts` exports `class IntakeError extends Error { kind: 'offline' | 'refused' | 'unavailable'; problem?: ... }`.\n- The paths, methods and field names are those of T1.08's routers in `backend/services/devops` (with the T1.06 models) or its OpenAPI document. Invent none, and report any that is missing as blocked (TKT-19).\n\nRules to test:\n- A sent bug or need returns the status \"received\".\n- An answer marking a report as private (security, BR-F25-12) is returned as private, with no public issue link.\n- A network failure or a 502, 503 or 504 is retried up to `retries` times (default 2) with the same body, then raises `IntakeError` `unavailable`.\n- A 4xx is never retried and raises `refused` with its problem details.\n- A list query asks for a page of 50 by default (server paging) and returns the items and the total.\n- A screenshot is sent as the Blob given, unchanged by the client.\n\n`tests/api/standInIntake.ts` is a real local HTTP server (Node `http`, on port 0) that records the requests and answers each scenario, like `frontend/backoffice/tests/api/standInPlatform.ts`. Use no mock (`AGENT.md`, Tests).\n\n**The read API contract (set in the plan on 2026-11-28 by the person's decision: no specification page defines it, and T1.08 built only `POST /v1/intake/requests` and `GET /v1/health`).** K18 tests it, K19 builds it, and the console's tests stand it in with `page.route` or the stand-in server, all with exactly these paths, parameters and fields. All routes are read only, JSON, under `/v1/intake`, and answer an error with the problem body of `api/http/problem_handler.py` (404 for an unknown id, 422 for a bad parameter):\n- `GET /v1/intake/requests`: the bug or feature requests (E-F25-01).\n- `GET /v1/intake/requests/{reference}`: one request, by the `reference` of its intake receipt.\n- `GET /v1/intake/user-features`: the USER features (E-F25-02).\n- `GET /v1/intake/user-tickets`: the USER tickets (E-F25-03).\n- `GET /v1/intake/user-tickets/draft`: the next waiting request, as the draft of the USER ticket S-F25-03 opens (404 when none waits).\n- `GET /v1/intake/user-tickets/{issue}`: one filed USER ticket by its issue number, with its `feature` (the E-F25-02 item) and its `triage` (`severity`, `priority`, `state`), as S-F25-03 shows it.\n- **Lists** take `cursor` (the opaque `next_cursor` of the previous page), `limit` (1 to 50, default 50, the server page size of the list pages), `view` (the id of a saved view the list page names) and one parameter per filter of the list page, named after the entity field it filters in snake_case. They answer `{\"items\": [...], \"next_cursor\": <string or null>, \"total\": <int>, \"facets\": {<field>: {<value>: <count>}}}`: the shape of a cursor page (`items`, `next_cursor`) plus `total` and `facets`, as a model of the service's own `models/reads/`: the closed service imports no `erp_models` nor any AGPL package, tests included (D388, `tests/boundary/test_agpl_boundary.py`).\n- **Fields** are the entity pages' field names in snake_case (`company`, `reporter`, `kind`, `text`; `issue`, `label`, `ticket`; `issue`, `component_label`, `reporters`), plus `reference` and `status` on a request, and only the fields the screen and list pages show besides. Each field outside the entity pages is recorded as an assumption (TKT-8) for the reviewer.\n- **A security report stays private (BR-F25-12):** a request that is one is listed and read with `private: true`, `issue: null` and no `text`; no route returns its issue, its advisory or its text.\n- USER features and tickets are the GitHub issues T1.08 files: the service reads them through the storage layer's GitHub App client (`storage/github/`); requests come from the intake record repository (`storage/intake/`).",
    "done_when": "Both files exist, every rule above has a test, and `npx vitest run tests/api` from `frontend/devops` fails only because `src/api/` does not exist yet.",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "Vitest tests of the online, load-progress and paged-list composables and of the locale catalogues",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/tests/network/useOnline.test.ts",
      "frontend/devops/tests/network/useLoadProgress.test.ts",
      "frontend/devops/tests/lists/usePagedList.test.ts",
      "frontend/devops/tests/locales/catalogues.test.ts"
    ],
    "brief": "Write the Vitest tests of the composables that drive the screen states of the console `frontend/devops/`.\n\nSpecifications applied:\n- The states of S-F25-01 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-01-report-a-bug.md`, S-F25-02 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-02-request-a-feature.md` and S-F25-03 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-03-user-ticket.md`.\n- The lists S-F25-L01 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l01-bug-or-feature-requests.md`, S-F25-L02 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l02-user-features.md` and S-F25-L03 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l03-user-tickets.md`.\n- D408 `docs/specs/06-decisions/technical/d408-performance-and-profiles.md`.\n\nThe contracts this plan fixes (implemented by K10, catalogues by K07, K13, K14 and K15):\n- `src/network/useOnline.ts` exports `useOnline(): { online: Readonly<Ref<boolean>> }`. It follows the window's `online` and `offline` events and `navigator.onLine`.\n- `src/network/useLoadProgress.ts` exports `useLoadProgress(thresholdMs = 1000): { slow: Readonly<Ref<boolean>>; start(): void; stop(): void }`. `slow` turns true once a load passes the threshold, for the progress line saying what loads. Use fake timers.\n- `src/lists/usePagedList.ts` exports `PAGE_SIZE = 50` and `usePagedList<T>(fetchPage: (query) => Promise<{ items: T[]; total: number }>)`, which returns `{ state, items, total, query, setFilter, clearFilters, retry, load }`. `state` is one of `'loading' | 'listed' | 'filtered' | 'no-result' | 'empty' | 'error'`; each page asks for `PAGE_SIZE`; `retry` reloads after an error.\n- `tests/locales/catalogues.test.ts` checks that every JSON catalogue under `src/locales/en/` has a twin under `src/locales/fr/` with the same keys, and that no value is empty. Find the files with `node:fs`; zero catalogues is a failure.\n\nUse `@vue/test-utils` or `effectScope` for the composables. Use no mock of a module.",
    "done_when": "The four files exist with a test per rule, and `npx vitest run tests/network tests/lists tests/locales` from `frontend/devops` fails only because the source files do not exist yet.",
    "wave": 1
  },
  {
    "id": "K18",
    "title": "Tests of the intake service's read API for the lists and the USER ticket",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/services/devops/tests/api/http/reads/",
      "backend/services/devops/tests/service/reads/",
      "backend/services/devops/tests/models/reads/",
      "backend/services/devops/tests/storage/reads/"
    ],
    "brief": "Write the pytest tests, first (TKT-4), of the read API that the DevOps console's lists and USER ticket screen call, in the closed service `backend/services/devops/`.\n\nSpecifications applied:\n- E-F25-01 `docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md`\n- E-F25-02 `docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md`\n- E-F25-03 `docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md`\n- S-F25-03, S-F25-L01, S-F25-L02, S-F25-L03 in `docs/specs/02-functional/f25-devops-agents/screens/` (their fields, columns, filters, facets, saved views, states and the server page size)\n- UC-F25-03 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md`\n- BR-F25-02 (one USER feature, one ticket), BR-F25-09 (plain words), BR-F25-12 (security reports stay private: a security report is never listed or read through this API) in `docs/specs/02-functional/f25-devops-agents/business-rules/`\n- D388 `docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md` (closed service: no AGPL code, tests included)\n- The paging shape of `CursorPage` (`items`, `next_cursor`), rebuilt in the service's own models, never imported: `erp_models` is AGPL (D388)\n\nThe read API (decided by the person on 2026-11-28, since no specification page defines it, and T1.08 built only `POST /v1/intake/requests` and `/v1/health`): versioned routes under `/v1`, read only, that serve what the screens S-F25-03, S-F25-L01, S-F25-L02 and S-F25-L03 show and nothing more: one list each of the bug or feature requests (E-F25-01, from the intake record repository of `storage/intake/`), the USER features (E-F25-02) and the USER tickets (E-F25-03), paged by cursor with `CursorPage` and a server page size of 50, with the filters, the facet counts and the saved views those list pages name; and one read by id of a USER ticket with its feature and its triage state, as S-F25-03 shows it. USER features and tickets are GitHub issues filed by T1.08: read them through the storage layer's GitHub App client (`storage/github/`), never another way. Choose the paths, parameters and field names from the entity pages' field names, the most conservative way, and record each as an assumption (TKT-8): the reviewer checks them. Invent no field the entity pages do not hold. A security report is never returned (BR-F25-12). Follow the layers of AGENT.md (`api` calls `service`, `service` calls `storage`, models in `models/`), and the five-file folder limit: `api/http/` already holds five files, so the new routers go in `api/http/reads/`.\n\nTest through the real FastAPI application of `api/app_factory.py` or `api/http/app_builder.py` with the service's own stand-in GitHub server (`tests/support/stand_in/`), never a mock (AGENT.md, Tests). Cover: each list's first page and the next cursor, the page size of 50, each filter and facet count, an empty list, a missing USER ticket (404 with the problem body of `api/http/problem_handler.py`), a security report never listed nor read, and every model's standard set of tests (AGENT.md, Tests). Write your path and field choices as assumptions in your result.\n\n**The read API contract (set in the plan on 2026-11-28 by the person's decision: no specification page defines it, and T1.08 built only `POST /v1/intake/requests` and `GET /v1/health`).** K18 tests it, K19 builds it, and the console's tests stand it in with `page.route` or the stand-in server, all with exactly these paths, parameters and fields. All routes are read only, JSON, under `/v1/intake`, and answer an error with the problem body of `api/http/problem_handler.py` (404 for an unknown id, 422 for a bad parameter):\n- `GET /v1/intake/requests`: the bug or feature requests (E-F25-01).\n- `GET /v1/intake/requests/{reference}`: one request, by the `reference` of its intake receipt.\n- `GET /v1/intake/user-features`: the USER features (E-F25-02).\n- `GET /v1/intake/user-tickets`: the USER tickets (E-F25-03).\n- `GET /v1/intake/user-tickets/draft`: the next waiting request, as the draft of the USER ticket S-F25-03 opens (404 when none waits).\n- `GET /v1/intake/user-tickets/{issue}`: one filed USER ticket by its issue number, with its `feature` (the E-F25-02 item) and its `triage` (`severity`, `priority`, `state`), as S-F25-03 shows it.\n- **Lists** take `cursor` (the opaque `next_cursor` of the previous page), `limit` (1 to 50, default 50, the server page size of the list pages), `view` (the id of a saved view the list page names) and one parameter per filter of the list page, named after the entity field it filters in snake_case. They answer `{\"items\": [...], \"next_cursor\": <string or null>, \"total\": <int>, \"facets\": {<field>: {<value>: <count>}}}`: the shape of a cursor page (`items`, `next_cursor`) plus `total` and `facets`, as a model of the service's own `models/reads/`: the closed service imports no `erp_models` nor any AGPL package, tests included (D388, `tests/boundary/test_agpl_boundary.py`).\n- **Fields** are the entity pages' field names in snake_case (`company`, `reporter`, `kind`, `text`; `issue`, `label`, `ticket`; `issue`, `component_label`, `reporters`), plus `reference` and `status` on a request, and only the fields the screen and list pages show besides. Each field outside the entity pages is recorded as an assumption (TKT-8) for the reviewer.\n- **A security report stays private (BR-F25-12):** a request that is one is listed and read with `private: true`, `issue: null` and no `text`; no route returns its issue, its advisory or its text.\n- USER features and tickets are the GitHub issues T1.08 files: the service reads them through the storage layer's GitHub App client (`storage/github/`); requests come from the intake record repository (`storage/intake/`).",
    "done_when": "The four test folders exist, the tests collect (`uv run --package devops pytest backend/services/devops/tests --collect-only -q` from `backend/services/devops/`), and they fail only because the read API does not exist yet.",
    "wave": 1
  },
  {
    "id": "K07",
    "title": "Scaffold the DevOps console app: package, build, lint, shell, tokens, i18n, workspace entry",
    "agent": "frontend-implementer",
    "depends_on": [
      "K01",
      "K02",
      "K03",
      "K04",
      "K05",
      "K06"
    ],
    "files": [
      "frontend/devops/package.json",
      "frontend/devops/tsconfig.json",
      "frontend/devops/tsconfig.app.json",
      "frontend/devops/tsconfig.node.json",
      "frontend/devops/tsconfig.vitest.json",
      "frontend/devops/vite.config.ts",
      "frontend/devops/eslint.config.js",
      "frontend/devops/index.html",
      "frontend/devops/src/main.ts",
      "frontend/devops/src/App.vue",
      "frontend/devops/src/env.d.ts",
      "frontend/devops/src/app/createDevopsApp.ts",
      "frontend/devops/src/router/createDevopsRouter.ts",
      "frontend/devops/src/router/routes.ts",
      "frontend/devops/src/navigation/items.ts",
      "frontend/devops/src/shell/AppShell.vue",
      "frontend/devops/src/styles/tokens.css",
      "frontend/devops/src/i18n/createDevopsI18n.ts",
      "frontend/devops/src/locales/en/common.json",
      "frontend/devops/src/locales/fr/common.json",
      "pnpm-workspace.yaml",
      "pnpm-lock.yaml"
    ],
    "brief": "Create the DevOps console app in `frontend/devops/`: Vue 3, TypeScript, Vite and Pinia (D407 `docs/specs/06-decisions/technical/d407-front-end.md`, `AGENT.md`, Front ends). It follows the layout of D438 `docs/specs/06-decisions/technical/d438-repository-layout.md` and the repository layout page `docs/technical/architecture/repository-layout.md`.\n\n**It is the closed console of the hosted service** (D388 `docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md`, P1 page `docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md`), so it must be self-contained:\n- It depends on no `@simpleerp/*` workspace package (not ui, tokens, i18n, api-client or config).\n- It copies no AGPL source of this repository.\n- Its tokens and components are written from the specification pages (`docs/specs/04-ux/design-system/tokens.md`, the mock-ups' CSS variables).\n\n`package.json`:\n- name `@simpleerp/devops` (the scope `tests/conventions/` requires), `private: true`, `license: UNLICENSED`, `type: module`, engines node >=22.\n- scripts `dev`, `build` (`vue-tsc --build && vite build`), `lint` (`eslint . --ignore-pattern '!e2e/**'`), `typecheck` (`vue-tsc --build && tsc -p e2e/tsconfig.json --noEmit`) and `test` (`vitest run`), as in `frontend/backoffice/package.json`.\n- Dependencies pinned to the exact versions the lockfile already holds for the back office (vue, vue-router, pinia, lucide-vue-next; @playwright/test, @axe-core/playwright, axe-core, vitest, jsdom, @vue/test-utils, vite, @vitejs/plugin-vue, typescript, vue-tsc, eslint, globals, @types/node). Add no package the lockfile does not already hold.\n\nConfiguration:\n- The tsconfigs are standalone (no extends of `@simpleerp/config`). `tsconfig.vitest.json` covers `tests/**`.\n- `vite.config.ts` holds the Vitest settings: jsdom, include `tests/**/*.test.ts`, no setup file.\n- `eslint.config.js` is a flat config with the plugins the lockfile already holds.\n\nApp:\n- `createDevopsApp.ts` builds the app with Pinia, the router and i18n.\n- `routes.ts` exports a typed route array holding only a redirect from `/` to `/requests`; K16 adds the screens.\n- `navigation/items.ts` exports the menu item type and an empty array; K16 fills it.\n- `AppShell.vue`: side navigation from `items.ts`, top bar, skip link, main landmark, light and dark from `prefers-color-scheme` through `data-theme`.\n- `tokens.css`: the light and dark tokens of the design system.\n- `createDevopsI18n.ts`: a small translate function of its own over every `src/locales/<lang>/*.json` (merged through `import.meta.glob`, eager), with English and French, and the language from `navigator.language`. No new dependency.\n- `common.json` (en and fr) holds the shell's texts.\n\nWorkspace: add `frontend/devops` to `pnpm-workspace.yaml` and run `pnpm install` to update `pnpm-lock.yaml`.",
    "done_when": "`pnpm install --frozen-lockfile` passes. `pnpm --filter ./frontend/devops run lint` passes on the scaffold, and `pnpm --filter ./frontend/devops exec vue-tsc --noEmit -p tsconfig.app.json` and `pnpm --filter ./frontend/devops exec vite build` pass. `grep -c '@simpleerp/' frontend/devops/package.json` prints 1 (its own name only).",
    "wave": 2
  },
  {
    "id": "K19",
    "title": "The intake service's read API for the lists and the USER ticket",
    "agent": "implementer",
    "depends_on": [
      "K18"
    ],
    "files": [
      "backend/services/devops/src/erp_devops/api/http/reads/",
      "backend/services/devops/src/erp_devops/api/http/app_builder.py",
      "backend/services/devops/src/erp_devops/service/reads/",
      "backend/services/devops/src/erp_devops/models/reads/",
      "backend/services/devops/src/erp_devops/storage/reads/",
      "backend/services/devops/src/erp_devops/storage/github/github_app_client.py",
      "backend/services/devops/src/erp_devops/storage/intake/intake_record_repository.py"
    ],
    "brief": "Build the read API whose tests K18 wrote, in the closed service `backend/services/devops/`, until they pass.\n\nSpecifications applied:\n- E-F25-01 `docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md`\n- E-F25-02 `docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md`\n- E-F25-03 `docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md`\n- S-F25-03, S-F25-L01, S-F25-L02, S-F25-L03 in `docs/specs/02-functional/f25-devops-agents/screens/` (their fields, columns, filters, facets, saved views, states and the server page size)\n- UC-F25-03 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md`\n- BR-F25-02 (one USER feature, one ticket), BR-F25-09 (plain words), BR-F25-12 (security reports stay private: a security report is never listed or read through this API) in `docs/specs/02-functional/f25-devops-agents/business-rules/`\n- D388 `docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md` (closed service: no AGPL code, tests included)\n- The paging shape of `CursorPage` (`items`, `next_cursor`), rebuilt in the service's own models, never imported: `erp_models` is AGPL (D388)\n\nThe read API (decided by the person on 2026-11-28, since no specification page defines it, and T1.08 built only `POST /v1/intake/requests` and `/v1/health`): versioned routes under `/v1`, read only, that serve what the screens S-F25-03, S-F25-L01, S-F25-L02 and S-F25-L03 show and nothing more: one list each of the bug or feature requests (E-F25-01, from the intake record repository of `storage/intake/`), the USER features (E-F25-02) and the USER tickets (E-F25-03), paged by cursor with `CursorPage` and a server page size of 50, with the filters, the facet counts and the saved views those list pages name; and one read by id of a USER ticket with its feature and its triage state, as S-F25-03 shows it. USER features and tickets are GitHub issues filed by T1.08: read them through the storage layer's GitHub App client (`storage/github/`), never another way. Choose the paths, parameters and field names from the entity pages' field names, the most conservative way, and record each as an assumption (TKT-8): the reviewer checks them. Invent no field the entity pages do not hold. A security report is never returned (BR-F25-12). Follow the layers of AGENT.md (`api` calls `service`, `service` calls `storage`, models in `models/`), and the five-file folder limit: `api/http/` already holds five files, so the new routers go in `api/http/reads/`.\n\nRegister the new routers in `api/http/app_builder.py`. Add to the GitHub App client only the read calls the lists need (issues by label, one issue by number), and to the intake record repository only the listing it needs. Every rule of AGENT.md applies (one class per file, five files per folder, docstrings, logging, exceptions with `SE` names). Report each choice where a reasonable alternative existed.\n\n**The read API contract (set in the plan on 2026-11-28 by the person's decision: no specification page defines it, and T1.08 built only `POST /v1/intake/requests` and `GET /v1/health`).** K18 tests it, K19 builds it, and the console's tests stand it in with `page.route` or the stand-in server, all with exactly these paths, parameters and fields. All routes are read only, JSON, under `/v1/intake`, and answer an error with the problem body of `api/http/problem_handler.py` (404 for an unknown id, 422 for a bad parameter):\n- `GET /v1/intake/requests`: the bug or feature requests (E-F25-01).\n- `GET /v1/intake/requests/{reference}`: one request, by the `reference` of its intake receipt.\n- `GET /v1/intake/user-features`: the USER features (E-F25-02).\n- `GET /v1/intake/user-tickets`: the USER tickets (E-F25-03).\n- `GET /v1/intake/user-tickets/draft`: the next waiting request, as the draft of the USER ticket S-F25-03 opens (404 when none waits).\n- `GET /v1/intake/user-tickets/{issue}`: one filed USER ticket by its issue number, with its `feature` (the E-F25-02 item) and its `triage` (`severity`, `priority`, `state`), as S-F25-03 shows it.\n- **Lists** take `cursor` (the opaque `next_cursor` of the previous page), `limit` (1 to 50, default 50, the server page size of the list pages), `view` (the id of a saved view the list page names) and one parameter per filter of the list page, named after the entity field it filters in snake_case. They answer `{\"items\": [...], \"next_cursor\": <string or null>, \"total\": <int>, \"facets\": {<field>: {<value>: <count>}}}`: the shape of a cursor page (`items`, `next_cursor`) plus `total` and `facets`, as a model of the service's own `models/reads/`: the closed service imports no `erp_models` nor any AGPL package, tests included (D388, `tests/boundary/test_agpl_boundary.py`).\n- **Fields** are the entity pages' field names in snake_case (`company`, `reporter`, `kind`, `text`; `issue`, `label`, `ticket`; `issue`, `component_label`, `reporters`), plus `reference` and `status` on a request, and only the fields the screen and list pages show besides. Each field outside the entity pages is recorded as an assumption (TKT-8) for the reviewer.\n- **A security report stays private (BR-F25-12):** a request that is one is listed and read with `private: true`, `issue: null` and no `text`; no route returns its issue, its advisory or its text.\n- USER features and tickets are the GitHub issues T1.08 files: the service reads them through the storage layer's GitHub App client (`storage/github/`); requests come from the intake record repository (`storage/intake/`).\n\n**Serve what the console's tests stand in.** The test writers K01, K02, K03 and K05 stood the read API in with the fields the screens show: read `frontend/devops/e2e/fixtures/` (`intakeApi.ts`, `userTicketApi.ts`, `listApi.ts`) and `frontend/devops/tests/api/standInIntake.ts` before you build, and serve exactly the paths, parameters and fields they use (for example `case_state` on a private request, the E-F25-12 state, and `examples`), so that the console and the service agree. A field they use that no specification page holds is recorded as an assumption for the reviewer. If two of them disagree, follow the contract above and report the difference.",
    "done_when": "`uv run --package devops pytest backend/services/devops/tests -n 2` passes from `backend/services/devops/`, with ruff and mypy clean on the service.",
    "wave": 2
  },
  {
    "id": "K08",
    "title": "Typed intake API client with retries",
    "agent": "frontend-implementer",
    "depends_on": [
      "K05",
      "K07"
    ],
    "files": [
      "frontend/devops/src/api/intakeClient.ts",
      "frontend/devops/src/api/intakeTypes.ts",
      "frontend/devops/src/api/intakeError.ts"
    ],
    "brief": "Implement the client through which the console reaches the intake API of the closed `devops` service (T1.08), to the contract and tests of K05 (`frontend/devops/tests/api/intakeClient.test.ts`).\n\nSpecifications applied:\n- UC-F25-01 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md` (4e: send fails, retried; any step: retried first, then the D122 message)\n- UC-F25-02 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md`\n- UC-F25-03 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md`\n- BR-F25-09 `docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md`\n- BR-F25-12 `docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md`\n- BR-F25-02 `docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md`\n- E-F25-01 `docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md`\n- E-F25-02 `docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md`\n- E-F25-03 `docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md`\n- D408 `docs/specs/06-decisions/technical/d408-performance-and-profiles.md` (lists paged on the server)\n\nRules:\n- `createIntakeClient({ baseUrl, fetch?, retries = 2, retryDelayMs })`.\n- Retry network errors and 502, 503 and 504 with the same body, then throw `IntakeError('unavailable')`. Never retry a 4xx: throw `refused` with its RFC 9457 problem body. A fetch while offline throws `offline`.\n- List queries ask for 50 per page by default.\n- A screenshot Blob is sent unchanged in the request.\n- Paths, methods and fields are exactly those of T1.08's routers in `backend/services/devops` and its T1.06 models (or its OpenAPI document). Invent none, and report a missing one as blocked (TKT-19).\n- Import no `@simpleerp/*` package (D388 `docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md`).",
    "done_when": "From `frontend/devops`, `npx vitest run tests/api` passes, `npx eslint src/api` passes, and `npx vue-tsc --noEmit -p tsconfig.app.json` passes.",
    "wave": 3
  },
  {
    "id": "K09",
    "title": "Screenshot masking before sending",
    "agent": "frontend-implementer",
    "depends_on": [
      "K04",
      "K07"
    ],
    "files": [
      "frontend/devops/src/screenshot/maskPixels.ts",
      "frontend/devops/src/screenshot/maskScreenshot.ts"
    ],
    "brief": "Implement the masking of a screenshot before it is sent (criterion 4 of TICKET.md, UC-F25-01 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md` step 3 \"Add a masked screenshot if needed\", S-F25-01 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-01-report-a-bug.md`).\n\n`maskPixels.ts` follows the contract and tests of K04 (`frontend/devops/tests/screenshot/maskPixels.test.ts`):\n- `MaskArea` and `maskPixels(pixels, width, height, areas)`.\n- It returns a new RGBA array with the areas opaque black, clamped to the image.\n- It never changes its input, and throws a `RangeError` on a bad length.\n\n`maskScreenshot.ts` exports `maskScreenshot(image: Blob, areas: MaskArea[]): Promise<Blob>`:\n- It decodes the image with `createImageBitmap`, draws it on a canvas, applies `maskPixels` to its `ImageData`, and re-encodes it as PNG.\n- Re-encoding drops every metadata block of the original. Only the masked PNG leaves the function, and the original is never sent.\n- It is browser-only; the Playwright tests of K01 cover it through the screen.\n\nImport no `@simpleerp/*` package (D388 `docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md`).",
    "done_when": "From `frontend/devops`, `npx vitest run tests/screenshot` passes, `npx eslint src/screenshot` passes, and `npx vue-tsc --noEmit -p tsconfig.app.json` passes.",
    "wave": 3
  },
  {
    "id": "K10",
    "title": "Composables for online state, slow loads and server-paged lists",
    "agent": "frontend-implementer",
    "depends_on": [
      "K06",
      "K07"
    ],
    "files": [
      "frontend/devops/src/network/useOnline.ts",
      "frontend/devops/src/network/useLoadProgress.ts",
      "frontend/devops/src/lists/usePagedList.ts"
    ],
    "brief": "Implement the three composables to the contracts and tests of K06 (`frontend/devops/tests/network/useOnline.test.ts`, `tests/network/useLoadProgress.test.ts`, `tests/lists/usePagedList.test.ts`). The catalogue test of K06 passes only once K07, K13, K14 and K15 have written the catalogues; it is not this task's.\n\n- `useOnline`: follows the `online` and `offline` events. It is the Offline state of S-F25-01 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-01-report-a-bug.md`, S-F25-02 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-02-request-a-feature.md` and S-F25-03 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-03-user-ticket.md`: nothing is queued.\n- `useLoadProgress(thresholdMs = 1000)`: `slow` turns true past the threshold, for the progress line of the Loading states, within 1 second (D408 `docs/specs/06-decisions/technical/d408-performance-and-profiles.md`).\n- `usePagedList` with `PAGE_SIZE = 50`: states loading, listed, filtered, no-result, empty and error, with `retry`. These are the states of S-F25-L01 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l01-bug-or-feature-requests.md`, S-F25-L02 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l02-user-features.md` and S-F25-L03 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l03-user-tickets.md`; the lists are paged on the server (performance `docs/specs/05-non-functional/performance.md`).\n\nUse Vue's reactivity only, with no new dependency.",
    "done_when": "From `frontend/devops`, `npx vitest run tests/network tests/lists` passes, `npx eslint src/network src/lists` passes, and `npx vue-tsc --noEmit -p tsconfig.app.json` passes.",
    "wave": 3
  },
  {
    "id": "K11",
    "title": "Shared components of the console: form field, data table, empty state, facet panel, KPI strip, chart, badges, banners",
    "agent": "frontend-implementer",
    "depends_on": [
      "K01",
      "K02",
      "K03",
      "K07"
    ],
    "files": [
      "frontend/devops/src/components/FormField.vue",
      "frontend/devops/src/components/DataTable.vue",
      "frontend/devops/src/components/EmptyState.vue",
      "frontend/devops/src/components/FacetPanel.vue",
      "frontend/devops/src/components/KpiStrip.vue",
      "frontend/devops/src/components/CountChart.vue",
      "frontend/devops/src/components/StateBadge.vue",
      "frontend/devops/src/components/OfflineBanner.vue",
      "frontend/devops/src/components/ErrorMessage.vue",
      "frontend/devops/src/components/PlaceholderRows.vue",
      "frontend/devops/src/components/LoadProgress.vue"
    ],
    "brief": "Write the console's own components, used by the screens of K13, K14 and K15. They are written from the design-system pages, never copied from `frontend/packages/ui` (closed code, D388 `docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md`):\n- `FormField.vue`: C-02 `docs/specs/04-ux/design-system/components/c-02-form-field.md`, a labelled control with help and error.\n- `DataTable.vue`: C-03 `docs/specs/04-ux/design-system/components/c-03-data-table.md`, sortable headers, row selection, an Open › link, sideways scroll on a phone, a named landmark.\n- `EmptyState.vue`: C-10 `docs/specs/04-ux/design-system/components/c-10-empty-state.md`.\n- `FacetPanel.vue`: C-15 `docs/specs/04-ux/design-system/components/c-15-facet-panel.md`, counts, a drawer on a phone that returns the focus to its button.\n- `KpiStrip.vue`: C-16 `docs/specs/04-ux/design-system/components/c-16-kpi-strip.md`.\n- `CountChart.vue`: C-09 `docs/specs/04-ux/design-system/components/c-09-chart.md`, count by state in SVG.\n- `StateBadge.vue`: the state as text, never colour alone.\n- `OfflineBanner.vue`: the banner of the Offline states.\n- `ErrorMessage.vue`: the D122 pattern `docs/specs/06-decisions/ux/d122-error-message-standard.md`, with title, why, action and reference, announced with `role=alert`.\n- `PlaceholderRows.vue` and `LoadProgress.vue`: the Loading states, within 1 second (D408 `docs/specs/06-decisions/technical/d408-performance-and-profiles.md`).\n\nMatch the look of the mock-ups of S-F25-01 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-01-report-a-bug.md`, S-F25-02 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-02-request-a-feature.md`, S-F25-03 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-03-user-ticket.md` and the lists S-F25-L01 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l01-bug-or-feature-requests.md`, S-F25-L02 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l02-user-features.md` and S-F25-L03 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l03-user-tickets.md` (`docs/specs/04-ux/mockups/src/f25-devops-agents/`), using the tokens of `src/styles/tokens.css` (K07). Keep the roles and accessible names the Playwright tests of K01, K02 and K03 rely on. Texts come in through props or slots; the components hold no catalogue of their own.",
    "done_when": "From `frontend/devops`, `npx eslint src/components` passes, and `npx vue-tsc --noEmit -p tsconfig.app.json` passes.",
    "wave": 3
  },
  {
    "id": "K12",
    "title": "The console's image and its compose.e2e.yaml service",
    "agent": "frontend-implementer",
    "depends_on": [
      "K01",
      "K07"
    ],
    "files": [
      "frontend/devops/Dockerfile",
      "frontend/devops/nginx.conf",
      "compose.e2e.yaml"
    ],
    "brief": "Give the console its one image, so that the Playwright tests of K01, K02 and K03 run against what ships (`AGENT.md`, Docker images and Front ends; D438 `docs/specs/06-decisions/technical/d438-repository-layout.md`). Model it on `frontend/backoffice/Dockerfile` and `frontend/backoffice/nginx.conf`.\n\n`Dockerfile`:\n- Multi-stage, with the build context at the repository root.\n- `pnpm install --frozen-lockfile --filter ./frontend/devops...`: no `frontend/packages/`, since the console uses none (D388 `docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md`).\n- `vite build`, then `nginxinc/nginx-unprivileged:alpine`, listening on 8080, with a HEALTHCHECK.\n\n`nginx.conf`:\n- It serves the SPA with `try_files ... /index.html`.\n- It proxies `/v1/` to `${ERP_DEVOPS_URL}` (default `http://devops:8000`, the T1.08 service) through a resolver variable, so that a missing upstream never stops the image from starting.\n\n`compose.e2e.yaml`: add a service `devops-console` with:\n- image `${ERP_IMAGE_PREFIX}-devops:${ERP_IMAGE_TAG}` (images.yml names an image after its folder);\n- `build` with context `.` and dockerfile `frontend/devops/Dockerfile`;\n- ports `${ERP_DEVOPS_PORT:-8081}:8080`;\n- a wget healthcheck like the backoffice's.\n\nLeave the other services unchanged. The Playwright tests stand in the intake API with `page.route`, so the T1.08 service is not added (see the plan's assumptions).",
    "done_when": "`docker compose -f compose.e2e.yaml config` passes, and `docker build -f frontend/devops/Dockerfile .` succeeds once K16 is integrated (before that, `hadolint`-free review and `docker compose config` are the checks). The image is removed after the build (TKT-27).",
    "wave": 3
  },
  {
    "id": "K20",
    "title": "README of backend/services/devops for the read API, and its graphs",
    "agent": "doc-writer",
    "depends_on": [
      "K19"
    ],
    "files": [
      "backend/services/devops/README.md",
      "backend/services/devops/.graphify/",
      "backend/services/.graphify/",
      "backend/.graphify/"
    ],
    "brief": "Update the README of `backend/services/devops/` (TKT-29, the `readme` skill) for the read API K19 built: the routes, what each list and read returns, the paging, and why a security report is never returned (BR-F25-12). Then redraw the graphs of `backend/services/devops`, `backend/services` and `backend` with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check` prints nothing for the three folders.",
    "wave": 3
  },
  {
    "id": "K13",
    "title": "Views of S-F25-01 Report a bug and S-F25-02 Request a feature, with the screenshot masker",
    "agent": "frontend-implementer",
    "depends_on": [
      "K01",
      "K08",
      "K09",
      "K10",
      "K11"
    ],
    "files": [
      "frontend/devops/src/views/intake/ReportBugView.vue",
      "frontend/devops/src/views/intake/RequestFeatureView.vue",
      "frontend/devops/src/views/intake/ScreenshotMasker.vue",
      "frontend/devops/src/views/intake/intakeRoutes.ts",
      "frontend/devops/src/locales/en/intake.json",
      "frontend/devops/src/locales/fr/intake.json"
    ],
    "brief": "Build the two customer intake screens, so that the Playwright tests of K01 (`frontend/devops/e2e/intake/report-a-bug.e2e.ts`, `request-a-feature.e2e.ts`) pass.\n\nSpecifications applied:\n- S-F25-01 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-01-report-a-bug.md`\n- S-F25-02 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-02-request-a-feature.md`\n- UC-F25-01 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md`\n- UC-F25-02 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md`\n- BR-F25-09 `docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md`\n- BR-F25-12 `docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md`\n- E-F25-01 `docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md`\n- FL-F25-01 `docs/specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md`\n- D408 `docs/specs/06-decisions/technical/d408-performance-and-profiles.md`\n- D122 `docs/specs/06-decisions/ux/d122-error-message-standard.md`\n- Mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/01-intake/` and `.../states/s-f25-0{1,2}-*`, and the error E1 `.../06-vulnerability-handling/u07-administrator/e1-report-a-bug-refused-desktop.html`.\n\nRoutes:\n- `/report-a-bug` and `/request-a-feature`: a new report or request.\n- `/report-a-bug/:id` and `/request-a-feature/:id`: sent, read-only, with the E-F25-01 and E-F25-12 badges.\n\n`intakeRoutes.ts` exports these route records (lazy views) for K16.\n\nStates:\n- Normal: the form. For a bug, a description and an optional masked screenshot; for a feature, the need and its examples.\n- Empty: never empty.\n- Loading: placeholder rows, the data within 1 second, a progress line when slow (`useLoadProgress`).\n- Error: `ErrorMessage`, keeping what was typed.\n- Read-only.\n- Offline: `useOnline`, `OfflineBanner`, the form kept, Send disabled, nothing queued.\n\nSending:\n- On send, show \"received\" in plain words.\n- When the answer is private (security), say it went privately to the maintainers and show no public link.\n\n`ScreenshotMasker.vue`:\n- The person picks an image and marks the areas to hide on a preview.\n- Only `maskScreenshot(image, areas)` (K09) is ever passed to the client (K08).\n\nTexts go in `src/locales/{en,fr}/intake.json` with the same keys, through the i18n of K07. Use the components of K11, and import no `@simpleerp/*` package (D388 `docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md`).",
    "done_when": "From `frontend/devops`, `npx eslint src/views/intake` passes and `npx vue-tsc --noEmit -p tsconfig.app.json` passes, and K16's Playwright run of `e2e/intake/report-a-bug.e2e.ts` and `e2e/intake/request-a-feature.e2e.ts` passes.",
    "wave": 4
  },
  {
    "id": "K14",
    "title": "View of S-F25-03 USER ticket",
    "agent": "frontend-implementer",
    "depends_on": [
      "K02",
      "K08",
      "K10",
      "K11"
    ],
    "files": [
      "frontend/devops/src/views/intake/UserTicketView.vue",
      "frontend/devops/src/views/intake/userTicketRoutes.ts",
      "frontend/devops/src/locales/en/userTicket.json",
      "frontend/devops/src/locales/fr/userTicket.json"
    ],
    "brief": "Build the maintainer's screen S-F25-03 USER ticket, so that the Playwright tests of K02 (`frontend/devops/e2e/intake/user-ticket.e2e.ts`) pass.\n\nSpecifications applied:\n- S-F25-03 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-03-user-ticket.md`\n- UC-F25-03 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md`\n- BR-F25-02 `docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md`\n- BR-F25-12 `docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md`\n- E-F25-02 `docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md`\n- E-F25-03 `docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md`\n- FL-F25-01 `docs/specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md`\n- D408 `docs/specs/06-decisions/technical/d408-performance-and-profiles.md`\n- D122 `docs/specs/06-decisions/ux/d122-error-message-standard.md`\n- Mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/01-intake/u47-simpleerp-maintainer/3-user-ticket-*.html` and `.../states/s-f25-03-*` (including `u47-simpleerp-maintainer/`).\n\nRoutes:\n- `/user-ticket`: the draft of the next waiting request, with its labels and the reporter link.\n- `/user-ticket/:id`: a filed ticket, read-only, with the badges of E-F25-02 (Active), E-F25-03 (Open, Late, Flagged) and E-F25-11 (Acknowledged, Late, Resolved).\n\n`userTicketRoutes.ts` exports these route records (lazy view) for K16.\n\nStates:\n- Normal.\n- Empty: \"No request waiting\".\n- Loading: placeholders, the data within 1 second, a progress line when slow.\n- Error: D122.\n- Read-only.\n- Offline: the banner, what is on screen kept, every action disabled, nothing queued.\n\nCriterion 6: one USER feature and exactly one ticket are shown, with exactly one of the labels `USER-REPORTED-BUG` or `USER-FEATURE-REQUEST`.\n\nData comes through the client of K08 only. Texts go in `src/locales/{en,fr}/userTicket.json`. Use the components of K11, and no `@simpleerp/*` package (D388 `docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md`).",
    "done_when": "From `frontend/devops`, `npx eslint src/views/intake/UserTicketView.vue src/views/intake/userTicketRoutes.ts` passes and `npx vue-tsc --noEmit -p tsconfig.app.json` passes, and K16's Playwright run of `e2e/intake/user-ticket.e2e.ts` passes.",
    "wave": 4
  },
  {
    "id": "K15",
    "title": "Views of the lists S-F25-L01, S-F25-L02 and S-F25-L03",
    "agent": "frontend-implementer",
    "depends_on": [
      "K03",
      "K08",
      "K10",
      "K11"
    ],
    "files": [
      "frontend/devops/src/views/lists/BugOrFeatureRequestsView.vue",
      "frontend/devops/src/views/lists/UserFeaturesView.vue",
      "frontend/devops/src/views/lists/UserTicketsView.vue",
      "frontend/devops/src/views/lists/AggregatedList.vue",
      "frontend/devops/src/views/lists/listRoutes.ts",
      "frontend/devops/src/locales/en/lists.json",
      "frontend/devops/src/locales/fr/lists.json"
    ],
    "brief": "Build the three aggregated lists, so that the Playwright tests of K03 (`frontend/devops/e2e/lists/*.e2e.ts`) pass.\n\nSpecifications applied:\n- S-F25-L01 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l01-bug-or-feature-requests.md`\n- S-F25-L02 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l02-user-features.md`\n- S-F25-L03 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l03-user-tickets.md`\n- E-F25-01 `docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md`\n- E-F25-02 `docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md`\n- E-F25-03 `docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md`\n- UC-F25-03 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md`\n- D408 `docs/specs/06-decisions/technical/d408-performance-and-profiles.md` and the performance budget `docs/specs/05-non-functional/performance.md`\n- Mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/lists/`.\n\nRoutes: `/requests` (L01), `/user-features` (L02) and `/user-tickets` (L03). `listRoutes.ts` exports these route records (lazy views) for K16.\n\n`AggregatedList.vue` is the shared frame each view configures:\n- the KPI strip (count; plus Needs attention, the count in Open, for L03);\n- the default chart, count by state;\n- the saved views (All and Recently changed; plus Needs attention for L03);\n- the facet panel, the chips, the result count announced, and the table with the columns of the page;\n- the bulk bar when rows are selected.\n\nThe views use `usePagedList` (K10) with pages of 50 from the server, so that the first page shows within 1 second. Every state of the pages: Loading, Listed, Filtered, No result (\"Nothing matches these filters\", with Clear filters), Empty, Selected, and Error with Retry. On a phone, the table scrolls sideways and the facets open in a drawer.\n\nOpen › goes to `/request-a-feature/:id` for L01 and to `/user-ticket/:id` for L02 and L03.\n\nOffer only the actions that have an endpoint in T1.08's API (see the plan's assumptions). Texts go in `src/locales/{en,fr}/lists.json`. Use the components of K11, and no `@simpleerp/*` package (D388 `docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md`).",
    "done_when": "From `frontend/devops`, `npx eslint src/views/lists` passes and `npx vue-tsc --noEmit -p tsconfig.app.json` passes, and K16's Playwright run of `e2e/lists/` passes, including the three 1-second first-page tests.",
    "wave": 4
  },
  {
    "id": "K16",
    "title": "Wire the routes and the menu, and run the full checks and Playwright against the image",
    "agent": "frontend-implementer",
    "depends_on": [
      "K01",
      "K02",
      "K03",
      "K12",
      "K13",
      "K14",
      "K15"
    ],
    "files": [
      "frontend/devops/src/router/routes.ts",
      "frontend/devops/src/navigation/items.ts"
    ],
    "brief": "Register the screens and the menu of the console, then prove the whole app.\n\n`routes.ts`: keep the redirect from `/` to `/requests` and spread the records of `src/views/intake/intakeRoutes.ts` (K13), `src/views/intake/userTicketRoutes.ts` (K14) and `src/views/lists/listRoutes.ts` (K15).\n\n`navigation/items.ts`: the DevOps agents (hosted edition) menu entries, as the entry points of the screen pages say:\n- Bug or feature requests, USER features and USER tickets (the lists);\n- Report a bug and Request a feature (S-F25-01, S-F25-02).\n\nEach entry carries its route and a lucide icon, and its label from the catalogues; add no catalogue file.\n\nSpecifications applied:\n- S-F25-01 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-01-report-a-bug.md`\n- S-F25-02 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-02-request-a-feature.md`\n- S-F25-03 `docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-03-user-ticket.md`\n- S-F25-L01 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l01-bug-or-feature-requests.md`\n- S-F25-L02 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l02-user-features.md`\n- S-F25-L03 `docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l03-user-tickets.md`\n- FL-F25-01 `docs/specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md`\n- D120 `docs/specs/06-decisions/ux/d120-png-mockups.md`\n- D408 `docs/specs/06-decisions/technical/d408-performance-and-profiles.md`\n\nIf a check fails in a file of another task, report it as blocked with the file and the change (TKT-19), never work around it.",
    "done_when": "From the repository root, all of these pass:\n- `pnpm --filter ./frontend/devops run lint`\n- `pnpm --filter ./frontend/devops run typecheck`\n- `pnpm --filter ./frontend/devops run test`\n- `pnpm --filter ./frontend/devops run build`\n\nThen `docker compose -f compose.e2e.yaml up --detach --wait devops-console` followed by `cd frontend/devops && ERP_E2E_DEVOPS_BASE_URL=http://localhost:8081 pnpm exec playwright test --config e2e/playwright.config.ts` passes. The stack is taken down afterwards with `docker compose -f compose.e2e.yaml down --volumes` and the image is removed (TKT-27).",
    "wave": 5
  },
  {
    "id": "K17",
    "title": "README of frontend/devops and update of frontend/README.md, with their graphs",
    "agent": "doc-writer",
    "depends_on": [
      "K12",
      "K16"
    ],
    "files": [
      "frontend/devops/README.md",
      "frontend/devops/.graphify/",
      "frontend/README.md",
      "frontend/.graphify/"
    ],
    "brief": "Write `frontend/devops/README.md` for the new package, and update `frontend/README.md` (the folder above). Use the `readme` skill (`.claude/skills/readme/`) and its template, with the shape of the root README (TKT-29, `AGENT.md` READMEs): header with badges for what the folder really uses, a pitch, a status callout, then 📑 Table of contents, 🔭 Overview, 💼 Business logic, ⚙️ How it works (with a Mermaid diagram), 🕸️ Code graph and 📁 Structure, then Usage, Configuration, Testing and Related documentation.\n\n`frontend/devops/README.md`:\n- **Business logic:** the intake of customers' requests, with the IDs FL-F25-01 `docs/specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md`, UC-F25-01 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md`, UC-F25-02 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md`, UC-F25-03 `docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md`, BR-F25-02 `docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md`, BR-F25-09 `docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md` and BR-F25-12 `docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md`, and why a company needs them: the screenshot masked before it leaves the browser, security reports kept private, \"received\" in plain words, one USER feature with one ticket.\n- **How it works:** step by step, each step linked to its file: the shell and i18n, the intake client and its retries, the masking, the composables, the views, the routes, the image and nginx.\n- The screens S-F25-01, S-F25-02, S-F25-03, S-F25-L01, S-F25-L02 and S-F25-L03 (pages under `docs/specs/02-functional/f25-devops-agents/screens/`), and the 1-second budget of D408 `docs/specs/06-decisions/technical/d408-performance-and-profiles.md`.\n- **Structure:** the tree with one comment per entry.\n- **Testing:** Vitest and Playwright against the image of `compose.e2e.yaml`, with `ERP_E2E_DEVOPS_BASE_URL`.\n- State plainly that the console is the closed hosted service's front end (D388 `docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md`, repository layout `docs/technical/architecture/repository-layout.md`, DevOps `docs/technical/operations/devops.md`), self-contained, and meant for the private repository.\n\n`frontend/README.md`: add `devops/` to the folder table and the tree, update the status callout, and keep its other sections.\n\nDraw each graph with `python3 .claude/scripts/docs/readmes.py graph --folder frontend/devops` and `--folder frontend`. Invent nothing the code does not do (TKT-8): name what comes later with its ticket (T1.24 duplicates and triage screens, T1.35 customer screens).",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder frontend/devops` and `python3 .claude/scripts/docs/readmes.py check --folder frontend` both print nothing.",
    "wave": 6
  }
]
```

</details>
