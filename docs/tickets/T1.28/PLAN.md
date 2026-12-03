# T1.28: Vulnerability case under the CRA, plan

**Plan:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [📝 UC-F25-22](../../specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md)
- [📏 BR-F25-15](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md)
- [🗃️ E-F25-12](../../specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md)
- [🔀 FL-F25-06](../../specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md)
- [🖥️ S-F25-22](../../specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md)
- [🗂️ S-F25-L12](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l12-vulnerability-cases.md)
- [📏 BR-F25-12 Security reports stay private](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md)
- [📏 BR-F25-08 Fixes start with a failing test](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md)
- [📜 D438 Repository layout](../../specs/06-decisions/technical/d438-repository-layout.md)
- [📜 D388 Hosted edition: closed services around the open core](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md)
- [🏗️ Security](../../technical/security/security.md)
- [⏱️ Performance](../../specs/05-non-functional/performance.md)
- [🔒 Security](../../specs/05-non-functional/security.md)
<!-- /ticket:specs -->

## Summary

T1.28 builds the vulnerability case under the CRA in the closed devops service (backend/devops) and its two screens in the devops console (frontend/devops). This plan was rebuilt on the code as it stands now. The earlier PLAN.md assumed backend/devops did not exist yet.

The plan has 33 tasks.

**Wave 1: 14 test-writer tasks.**
- K01 to K06: the case models, the request bodies, the configuration, the GitHub advisory change model, the case and alert repositories, and closing or publishing a GitHub advisory.
- K07 to K10: the CRA deadline calculator (criteria 2, 3 and 7), the case lifecycle (criteria 1, 4, 5 and 8), the alert job (criterion 6), and the intake opening a case.
- K11 and K12: the API router and the application wiring.
- K13: Playwright tests of every state of S-F25-22 and S-F25-L12 (TKT-21).
- K14: Vitest tests of the client and the stores.

**Back end, K15 to K26.** These run in this order, each step on what the previous one built:
1. The models are reworked from T1.06's draft: dates become exact times (24 h and 72 h need the hour), and the case gets a state, a history and the link to a failing test.
2. Two repositories keep every version of a case and every alert in append-only files.
3. The existing GitHub advisory repository gains PATCH, so a case can close or publish its advisory.
4. The services: the deadline calculator, the case service (`VulnerabilityCaseService`) with its rules, the alert service with a background job that the application starts and stops, and one class that builds them all.
5. The intake opens a Reported case once it has filed a private advisory.
6. The `/v1/vulnerability-cases` and `/v1/vulnerability-alerts` routes, read by maintainers and hosting engineers and changed by maintainers only.
7. The wiring: application factory, lifespan, configuration section and the OpenAPI snapshot.

**Front end, K27 to K32.** The client, the locale files, two Pinia stores, the list view and the case view. The two routes are added to the free file `listRoutes.ts`, because `routes.ts` is held by T1.32.

**README, K33.** Rewrites `backend/devops/README.md` and its graph.

Every test and its code share one fixed interface: modules, signatures, exceptions, endpoints and their status codes, wire shapes and locale keys.

## Assumptions

- The roadmap row says 'through the EU single reporting platform' and no specification gives its interface: the early warning, notification and final report are recorded and dated on the case, and the call to the platform is not built here (to confirm with the person).
- The 90-day disclosure delay is configurable (BR-F25-15); how long before a deadline the maintainers are alerted is not stated, so it is taken from configuration with no value fixed here.
- The retention of the case (10 years) is under lawyer review before launch (E-F25-12, D574): treated as provisional.
- The code lives in the private repository of the closed service, laid out like this one (D388, roadmap phase page).
- docs/tickets/T1.28/TICKET.md and PROGRESS.md already existed and were complete (events, specs block, timings), so they were kept unchanged. I could not run check_ticket.py in this session.
- This plan replaces the earlier T1.28 PLAN.md. That plan assumed backend/devops and frontend/devops did not exist and invented their file names; the code of T1.06, T1.08, T1.24, T1.25 and T1.40 now exists, and this plan is built on it. Its approval line has to be written again by the person (TKT-3).
- Open ticket T1.32 holds frontend/devops/src/router/routes.ts, src/navigation/items.ts, src/shell/AppShell.vue, frontend/devops/README.md, frontend/README.md and pnpm-lock.yaml, so no task changes them. The two routes go in the free src/views/lists/listRoutes.ts, which routes.ts already spreads. Two things wait for a follow-up once T1.32 is done: the menu entry 'DevOps agents (hosted edition) > Vulnerability cases' (S-F25-L12 entry points) and the frontend/devops README (TKT-29). If the person would rather wait for T1.32 and keep them in this ticket, add them to K32 and K33 before approval.
- No specification gives the interface of the EU single reporting platform. The early warning, the notification and the final report are recorded and dated on the case by a maintainer's action, and nothing calls the platform (TICKET.md open point).
- The 24 h and 72 h clocks start at exploited_at: the time the case is confirmed as actively exploited, or the time a confirmed case is first marked exploited. The specification's example starts them when the exploited flaw is confirmed (2026-11-12 09:00).
- The final report is due 14 days after fix_released_at (the released_at of the fix the maintainer records). The deadlines are computed by the service and never stored. T1.06's stored date fields early_warning, notification, final_report and disclosed become the dated *_sent_at fields and disclosed_at, because the deadlines need the hour.
- Disclosure is allowed only from Fixed (E-F25-12's lifecycle and acceptance criterion 4). BR-F25-15's '90 days' becomes a disclosure due date, counted from reported_at, which is shown and alerted. It never allows a disclosure without a fix.
- VulnerabilitiesConfig defaults to disclosure_delay_d 90 (BR-F25-15) and alert_lead_h None, so no value is fixed in the model, as TICKET.md says. conf/app.yaml proposes alert_lead_h 12 (half the shortest deadline) and alert_check_interval_s 300, for the person to confirm or change at approval.
- The maintainers are alerted in the console. An alert is recorded once per deadline and status (near, passed), listed at /v1/vulnerability-alerts, shown in red with text on S-F25-22 and flagged in the list, and logged at WARNING. No email or GitHub message is sent, because the service has no notification channel yet.
- A report that is not a vulnerability is closed by PATCHing its private GitHub advisory to 'closed', which tells the reporter through GitHub, and the case records the reason and the date. Opening a normal USER ticket 'if needed' (FL-F25-06 E1) stays the maintainer's choice through the intake.
- BR-F25-08 is enforced on the case: the Fixed transition needs a failing_test link (https) to the failing test written first, and is refused without it. The fix pull request itself is T1.22 (out of scope).
- A flaw that is not exploited is 'fixed by severity' with no target time, because none is specified. Every EU report on it is refused, and severity orders and filters the list.
- Only maintainers change a case. Hosting engineers read it (S-F25-22 Read-only), and their deployment, done in the hosted edition, is not recorded here. Owners and administrators are refused, though S-F25-L12's generated persona table lists U07 and U13, because UC-F25-22's permissions and the security budget ('maintainers and hosting engineers only') win.
- Severity is optional while a case is Reported or Closed, and required from Confirmed on (UC-F25-22 step 2 sets it), though E-F25-12 marks it required.
- Fields added beyond E-F25-12's table come from its lifecycle, its audit section, BR-F25-08 and FL-F25-06 E1: state, reported_at, confirmed_at, exploited_at, closed_at, closure_reason, fix_released_at, failing_test, the three *_sent_at, disclosed_at, changed_at and changed_by. Each change is stored as a new version (who, when, the old and the new value), and the versions are the history shown on S-F25-22.
- The intake opens the case once the private advisory is filed and its GHSA id is known. When the opening fails, it is logged at ERROR and the submission still succeeds. A maintainer can always open a case from the list's New action, which also covers reports a researcher sends straight to GitHub (FL-F25-06).
- List actions built: Open, New (maintainers), Export as a browser-side CSV of the selected rows, the saved views All, Open and Recently changed, the facets State, Severity and Exploited, and the KPI strip (count, and new this month by disclosed, from a disclosed_month facet).
- List actions not built: bulk Change state (each transition needs its own inputs), Tag (E-F25-12 has no tags), Delete (10-year retention), Ask about this list, the plain-words filter and chart pinning (the assistant, later phases), the C-09 chart, and the related-record facets (Advisory, Notification, Fix).
- The 10-year retention of a case is provisional, under lawyer review (E-F25-12, D574). Cases are never deleted and no purge is built.
- The code lives in the private repository of the closed service, laid out like this one (D388, roadmap phase page), and keeps its own models package.
- No relayed user request was given to this planner. Nothing was done beyond planning.

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07), [K08](#k08), [K09](#k09), [K10](#k10), [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14) | 8 of 14 |
| 2 | [K15](#k15), [K17](#k17), [K18](#k18), [K27](#k27), [K28](#k28) | 5 of 5 |
| 3 | [K16](#k16), [K19](#k19), [K20](#k20), [K21](#k21), [K29](#k29) | 5 of 5 |
| 4 | [K22](#k22), [K30](#k30), [K31](#k31) | 3 of 3 |
| 5 | [K23](#k23), [K24](#k24), [K32](#k32) | 3 of 3 |
| 6 | [K25](#k25) | 1 of 1 |
| 7 | [K26](#k26) | 1 of 1 |
| 8 | [K33](#k33) | 1 of 1 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests: vulnerability case models, deadline, alert, detail and enums | 🧪 test-writer | none | [K15](#k15) |
| 1 | [K02](#k02) Tests: request bodies and list query of the vulnerability case | 🧪 test-writer | none | [K16](#k16) |
| 1 | [K03](#k03) Tests: vulnerabilities configuration section | 🧪 test-writer | none | [K17](#k17) |
| 1 | [K04](#k04) Tests: GitHub advisory state change model | 🧪 test-writer | none | [K18](#k18) |
| 1 | [K05](#k05) Tests: vulnerability case and alert repositories | 🧪 test-writer | none | [K19](#k19) |
| 1 | [K06](#k06) Tests: closing and publishing a private advisory on GitHub | 🧪 test-writer | none | [K20](#k20) |
| 1 | [K07](#k07) Tests: CRA deadline calculator | 🧪 test-writer | none | [K21](#k21) |
| 1 | [K08](#k08) Tests: vulnerability case service lifecycle | 🧪 test-writer | none | [K22](#k22) |
| 1 | [K09](#k09) Tests: deadline alerts, alert job, its factory and the service assembly | 🧪 test-writer | none | [K23](#k23) |
| 1 | [K10](#k10) Tests: the intake opens a vulnerability case from its private advisory | 🧪 test-writer | none | [K24](#k24) |
| 1 | [K11](#k11) Tests: /v1/vulnerability-cases and /v1/vulnerability-alerts API, rights and problems | 🧪 test-writer | none | [K25](#k25) |
| 1 | [K12](#k12) Tests: application wiring of the vulnerability cases and the alert job lifespan | 🧪 test-writer | none | [K26](#k26) |
| 1 | [K13](#k13) Playwright tests: S-F25-22 Vulnerability case and S-F25-L12 Vulnerability cases, every state | 🧪 test-writer | none | [K28](#k28), [K30](#k30), [K31](#k31), [K32](#k32) |
| 1 | [K14](#k14) Vitest tests: vulnerabilities client and stores | 🧪 test-writer | none | [K27](#k27), [K29](#k29) |
| 2 | [K15](#k15) Models: vulnerability case lifecycle, deadline, alert, detail and enums | 🐍 implementer | [K01](#k01) | [K16](#k16), [K19](#k19), [K21](#k21), [K33](#k33) |
| 2 | [K17](#k17) Models: vulnerabilities configuration section and conf/app.yaml | 🐍 implementer | [K03](#k03) | [K21](#k21), [K26](#k26), [K33](#k33) |
| 2 | [K18](#k18) Models: GitHub advisory state change | 🐍 implementer | [K04](#k04) | [K20](#k20), [K33](#k33) |
| 2 | [K27](#k27) Front end: vulnerabilities API client and types | 🖥️ frontend-implementer | [K14](#k14) | [K29](#k29) |
| 2 | [K28](#k28) Front end: locale strings of the vulnerability screens | 🖥️ frontend-implementer | [K13](#k13) | [K30](#k30), [K31](#k31) |
| 3 | [K16](#k16) Models: request bodies and list query of the vulnerability case | 🐍 implementer | [K02](#k02), [K15](#k15) | [K22](#k22), [K33](#k33) |
| 3 | [K19](#k19) Storage: vulnerability case and alert repositories | 🐍 implementer | [K05](#k05), [K15](#k15) | [K22](#k22), [K33](#k33) |
| 3 | [K20](#k20) Storage: close and publish a private advisory on GitHub | 🐍 implementer | [K06](#k06), [K18](#k18) | [K22](#k22), [K33](#k33) |
| 3 | [K21](#k21) Service: CRA deadline calculator | 🐍 implementer | [K07](#k07), [K15](#k15), [K17](#k17) | [K22](#k22), [K33](#k33) |
| 3 | [K29](#k29) Front end: vulnerability case list and case stores | 🖥️ frontend-implementer | [K14](#k14), [K27](#k27) | [K30](#k30), [K31](#k31) |
| 4 | [K22](#k22) Service: vulnerability case lifecycle | 🐍 implementer | [K08](#k08), [K16](#k16), [K19](#k19), [K20](#k20), [K21](#k21) | [K23](#k23), [K24](#k24), [K25](#k25), [K33](#k33) |
| 4 | [K30](#k30) Front end: S-F25-L12 Vulnerability cases list view | 🖥️ frontend-implementer | [K13](#k13), [K28](#k28), [K29](#k29) | [K32](#k32) |
| 4 | [K31](#k31) Front end: S-F25-22 Vulnerability case view | 🖥️ frontend-implementer | [K13](#k13), [K28](#k28), [K29](#k29) | [K32](#k32) |
| 5 | [K23](#k23) Service: deadline alerts, the alert job, its factory and the service assembly | 🐍 implementer | [K09](#k09), [K22](#k22) | [K25](#k25), [K26](#k26), [K33](#k33) |
| 5 | [K24](#k24) Service: the intake opens the vulnerability case from its private advisory | 🐍 implementer | [K10](#k10), [K22](#k22) | [K26](#k26), [K33](#k33) |
| 5 | [K32](#k32) Front end: routes of the vulnerability screens | 🖥️ frontend-implementer | [K13](#k13), [K30](#k30), [K31](#k31) | none |
| 6 | [K25](#k25) API: /v1/vulnerability-cases and /v1/vulnerability-alerts router and its problem answers | 🐍 implementer | [K11](#k11), [K22](#k22), [K23](#k23) | [K26](#k26), [K33](#k33) |
| 7 | [K26](#k26) API wiring: vulnerability services, router, alert job in the lifespan and the OpenAPI snapshot | 🐍 implementer | [K12](#k12), [K17](#k17), [K23](#k23), [K24](#k24), [K25](#k25) | [K33](#k33) |
| 8 | [K33](#k33) README: devops service, with the vulnerability case | 📝 doc-writer | [K15](#k15), [K16](#k16), [K17](#k17), [K18](#k18), [K19](#k19), [K20](#k20), [K21](#k21), [K22](#k22), [K23](#k23), [K24](#k24), [K25](#k25), [K26](#k26) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests: vulnerability case models, deadline, alert, detail and enums"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests: request bodies and list query of the vulnerability case"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests: vulnerabilities configuration section"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Tests: GitHub advisory state change model"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Tests: vulnerability case and alert repositories"]:::test_writer
    K06["K06 · 🧪 test-writer<br/>Tests: closing and publishing a private advisory on GitHub"]:::test_writer
    K07["K07 · 🧪 test-writer<br/>Tests: CRA deadline calculator"]:::test_writer
    K08["K08 · 🧪 test-writer<br/>Tests: vulnerability case service lifecycle"]:::test_writer
    K09["K09 · 🧪 test-writer<br/>Tests: deadline alerts, alert job, its factory and the service assembly"]:::test_writer
    K10["K10 · 🧪 test-writer<br/>Tests: the intake opens a vulnerability case from its private advisory"]:::test_writer
    K11["K11 · 🧪 test-writer<br/>Tests: /v1/vulnerability-cases and /v1/vulnerability-alerts API, rights and problems"]:::test_writer
    K12["K12 · 🧪 test-writer<br/>Tests: application wiring of the vulnerability cases and the alert job lifespan"]:::test_writer
    K13["K13 · 🧪 test-writer<br/>Playwright tests: S-F25-22 Vulnerability case and S-F25-L12 Vulnerability cases, every state"]:::test_writer
    K14["K14 · 🧪 test-writer<br/>Vitest tests: vulnerabilities client and stores"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K15["K15 · 🐍 implementer<br/>Models: vulnerability case lifecycle, deadline, alert, detail and enums"]:::implementer
    K17["K17 · 🐍 implementer<br/>Models: vulnerabilities configuration section and conf/app.yaml"]:::implementer
    K18["K18 · 🐍 implementer<br/>Models: GitHub advisory state change"]:::implementer
    K27["K27 · 🖥️ frontend-implementer<br/>Front end: vulnerabilities API client and types"]:::frontend_implementer
    K28["K28 · 🖥️ frontend-implementer<br/>Front end: locale strings of the vulnerability screens"]:::frontend_implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K16["K16 · 🐍 implementer<br/>Models: request bodies and list query of the vulnerability case"]:::implementer
    K19["K19 · 🐍 implementer<br/>Storage: vulnerability case and alert repositories"]:::implementer
    K20["K20 · 🐍 implementer<br/>Storage: close and publish a private advisory on GitHub"]:::implementer
    K21["K21 · 🐍 implementer<br/>Service: CRA deadline calculator"]:::implementer
    K29["K29 · 🖥️ frontend-implementer<br/>Front end: vulnerability case list and case stores"]:::frontend_implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K22["K22 · 🐍 implementer<br/>Service: vulnerability case lifecycle"]:::implementer
    K30["K30 · 🖥️ frontend-implementer<br/>Front end: S-F25-L12 Vulnerability cases list view"]:::frontend_implementer
    K31["K31 · 🖥️ frontend-implementer<br/>Front end: S-F25-22 Vulnerability case view"]:::frontend_implementer
  end
  subgraph W5["Wave 5"]
    direction TB
    K23["K23 · 🐍 implementer<br/>Service: deadline alerts, the alert job, its factory and the service assembly"]:::implementer
    K24["K24 · 🐍 implementer<br/>Service: the intake opens the vulnerability case from its private advisory"]:::implementer
    K32["K32 · 🖥️ frontend-implementer<br/>Front end: routes of the vulnerability screens"]:::frontend_implementer
  end
  subgraph W6["Wave 6"]
    direction TB
    K25["K25 · 🐍 implementer<br/>API: /v1/vulnerability-cases and /v1/vulnerability-alerts router and its problem answers"]:::implementer
  end
  subgraph W7["Wave 7"]
    direction TB
    K26["K26 · 🐍 implementer<br/>API wiring: vulnerability services, router, alert job in the lifespan and the OpenAPI snapshot"]:::implementer
  end
  subgraph W8["Wave 8"]
    direction TB
    K33["K33 · 📝 doc-writer<br/>README: devops service, with the vulnerability case"]:::doc_writer
  end
  K01 --> K15
  K03 --> K17
  K04 --> K18
  K14 --> K27
  K13 --> K28
  K02 --> K16
  K15 --> K16
  K05 --> K19
  K15 --> K19
  K06 --> K20
  K18 --> K20
  K07 --> K21
  K15 --> K21
  K17 --> K21
  K14 --> K29
  K27 --> K29
  K08 --> K22
  K16 --> K22
  K19 --> K22
  K20 --> K22
  K21 --> K22
  K13 --> K30
  K28 --> K30
  K29 --> K30
  K13 --> K31
  K28 --> K31
  K29 --> K31
  K09 --> K23
  K22 --> K23
  K10 --> K24
  K22 --> K24
  K13 --> K32
  K30 --> K32
  K31 --> K32
  K11 --> K25
  K22 --> K25
  K23 --> K25
  K12 --> K26
  K17 --> K26
  K23 --> K26
  K24 --> K26
  K25 --> K26
  K15 --> K33
  K16 --> K33
  K17 --> K33
  K18 --> K33
  K19 --> K33
  K20 --> K33
  K21 --> K33
  K22 --> K33
  K23 --> K33
  K24 --> K33
  K25 --> K33
  K26 --> K33
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef frontend_implementer fill:#e0f2f1,stroke:#0f766e,color:#053b36
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests: vulnerability case models, deadline, alert, detail and enums

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K15](#k15) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/models/vulnerabilities/test_enums.py`
- `backend/devops/tests/models/vulnerabilities/test_vulnerability_deadline.py`
- `backend/devops/tests/models/vulnerabilities/test_vulnerability_alert.py`
- `backend/devops/tests/models/vulnerabilities/test_vulnerability_case_detail.py`
- `backend/devops/tests/models/vulnerabilities/vulnerability_case/test_vulnerability_case.py`
- `backend/devops/tests/models/vulnerabilities/vulnerability_case/test_vulnerability_case_rules.py`
- `backend/devops/tests/models/vulnerabilities/test_vulnerability_case.py`
- `backend/devops/tests/models/vulnerabilities/test_vulnerability_case_rules.py`

**Done when:** `uv run ruff check backend/devops/tests/models/vulnerabilities` and `uv run ruff format --check` on the files pass; `uv run --package devops pytest backend/devops/tests/models/vulnerabilities -n 2` collects every file and fails only because the new fields, models and enums do not exist yet (ImportError or failing assertions), never on a syntax or fixture error; the two old test files are gone.

**Brief:**

Write the pytest tests first (TKT-4) for the core models of the vulnerability case in the closed devops service (`erp_devops`, `backend/devops`), as the interface below fixes them. T1.06 wrote a first `VulnerabilityCase` with date fields and its tests in `backend/devops/tests/models/vulnerabilities/test_vulnerability_case.py` and `test_vulnerability_case_rules.py`. Move them into the folder `backend/devops/tests/models/vulnerabilities/vulnerability_case/`, under the same names, rewrite them for the new fields, and delete the two old files, so that the folder stays within five Python files (AGENT.md, File shape). Rewrite `test_enums.py`: one `TestEnums` class that checks every member value of the seven enums and that they are sorted by name in `enums.py`.

Every model gets one `Test<Model>` class with the six tests of AGENT.md 'Tests': `test_defaults`, `test_full_valid_construction`, `test_none_becomes_the_default`, `test_rejects_bad_values` (parametrised, each case with its specific `SE...` exception), `test_rejects_unknown_keys`, `test_round_trip`. Put the cross-field rules of `VulnerabilityCase` in `TestVulnerabilityCaseRules`, one parametrised test per rule. Use fixed aware datetimes (UTC), refuse a naive one, refuse `True` where a number is expected, and use no mocks.

Specifications applied:
- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md: the fields, the lifecycle Reported, Confirmed, Closed, Fixed, Disclosed, and the audit of who, when, old and new.
- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md: reports only when exploited, disclosure only after a fix.
- BR-F25-08 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md: a fix carries its failing test.
- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md: severity and exploited are set at step 2.
- D438 docs/specs/06-decisions/technical/d438-repository-layout.md.
- D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md: a closed service with its own `models/` package.

This is acceptance criterion 10 of docs/tickets/T1.28/TICKET.md. Tests need no docstrings, banners or import comments.

Interface (the tests and the code meet on it): Package `erp_devops.models.vulnerabilities` (backend/devops/src/erp_devops/models/vulnerabilities/), closed devops service. Models only load and validate, and never log. Every exception subclasses `Exception` (not `ValueError`) and is imported from `erp_devops.models.vulnerabilities.exceptions`, whose `__init__.py` re-exports the grouped files with a sorted `__all__`.

1. `enums.py` (StrEnum, @unique, classes sorted by name):
- `VulnerabilityCaseAction`: ASSESS='assess', CONFIRM='confirm', CLOSE='close', SEND_EARLY_WARNING='send-early-warning', SEND_NOTIFICATION='send-notification', SEND_FINAL_REPORT='send-final-report', FIX='fix', DISCLOSE='disclose'.
- `VulnerabilityCaseState`: REPORTED='reported', CONFIRMED='confirmed', CLOSED='closed', FIXED='fixed', DISCLOSED='disclosed'.
- `VulnerabilityCaseView`: ALL='all', OPEN='open', RECENTLY_CHANGED='recently-changed'.
- `VulnerabilityDeadlineKind`: EARLY_WARNING='early-warning', NOTIFICATION='notification', FINAL_REPORT='final-report', DISCLOSURE='disclosure'.
- `VulnerabilityDeadlineStatus`: PENDING='pending', NEAR='near', PASSED='passed', DONE='done'.
- `VulnerabilityReportKind`: EARLY_WARNING='early-warning', NOTIFICATION='notification', FINAL_REPORT='final-report'.
- `VulnerabilitySeverity`: CRITICAL='critical', HIGH='high', MEDIUM='medium', LOW='low' (unchanged from T1.06).

2. `vulnerability_case.VulnerabilityCase(BaseModel)`, `ConfigDict(extra='forbid', validate_default=True, frozen=True)`.
- ClassVars: `FIX_PATTERN: ClassVar[str] = r'^\d+\.\d+\.\d+$'`, `CLOSURE_REASON_MAX: ClassVar[int] = 2000`, `FAILING_TEST_MAX: ClassVar[int] = 500`.
- Every datetime is timezone-aware: a `datetime` with tzinfo, or an ISO 8601 text with an offset. A naive one is refused with the field's exception.
- Fields, each with the exception it raises:
  - `advisory: str`, required, stripped, not empty: the GHSA id of the private advisory, and the key. Raises `SEVulnerabilityCaseInvalidAdvisory`.
  - `state: VulnerabilityCaseState = VulnerabilityCaseState.REPORTED`. Raises `SEVulnerabilityCaseInvalidState`.
  - `severity: Optional[VulnerabilitySeverity] = None`. Raises `SEVulnerabilityCaseInvalidSeverity`.
  - `exploited: bool = False`, bool only. Raises `SEVulnerabilityCaseInvalidExploited`.
  - `reported_at: datetime`, required. Raises `SEVulnerabilityCaseInvalidReportedAt`.
  - Eight `Optional[datetime] = None` fields, each with its own exception: `confirmed_at` raises `SEVulnerabilityCaseInvalidConfirmedAt`, `exploited_at` raises `SEVulnerabilityCaseInvalidExploitedAt`, `closed_at` raises `SEVulnerabilityCaseInvalidClosedAt`, `fix_released_at` raises `SEVulnerabilityCaseInvalidFixReleasedAt`, `early_warning_sent_at` raises `SEVulnerabilityCaseInvalidEarlyWarningSentAt`, `notification_sent_at` raises `SEVulnerabilityCaseInvalidNotificationSentAt`, `final_report_sent_at` raises `SEVulnerabilityCaseInvalidFinalReportSentAt`, and `disclosed_at` raises `SEVulnerabilityCaseInvalidDisclosedAt`.
  - `closure_reason: Optional[str] = None`, stripped, not empty, at most CLOSURE_REASON_MAX characters. Raises `SEVulnerabilityCaseInvalidClosureReason`.
  - `fix: Optional[str] = None`, stripped, matching FIX_PATTERN. Raises `SEVulnerabilityCaseInvalidFix`.
  - `failing_test: Optional[str] = None`, stripped, starting with 'https://', at most FAILING_TEST_MAX characters. Raises `SEVulnerabilityCaseInvalidFailingTest`.
  - `changed_at: datetime`, required: when this version was written. Raises `SEVulnerabilityCaseInvalidChangedAt`.
  - `changed_by: Optional[ActorRole] = None`, from `erp_devops.models.audit.enums`: who wrote this version, None when the intake opened the case. Raises `SEVulnerabilityCaseInvalidChangedBy`.
- Rules in `@model_validator(mode='after')`, each with its own exception:
  - `SEVulnerabilityCaseDeadlinesWithoutExploitation` (kept from T1.06): `exploited_at` or any `*_sent_at` is set while `exploited` is false.
  - `SEVulnerabilityCaseConfirmationMissing`: the state is CONFIRMED, FIXED or DISCLOSED without `confirmed_at` or without `severity`.
  - `SEVulnerabilityCaseClosureMissing`: the state is CLOSED without `closed_at` or without `closure_reason`.
  - `SEVulnerabilityCaseFixMissing`: the state is FIXED or DISCLOSED without `fix`, `fix_released_at` or `failing_test`.
  - `SEVulnerabilityCaseDisclosedWithoutFix` (kept from T1.06): `disclosed_at` is set while `fix` is None.
  - `SEVulnerabilityCaseFieldOutOfState`: one of these holds: `closed_at` or `closure_reason` is set outside CLOSED; `fix`, `fix_released_at` or `failing_test` is set in REPORTED, CONFIRMED or CLOSED; `disclosed_at` is set outside DISCLOSED; or the state is DISCLOSED without `disclosed_at`.
- Exceptions file `exceptions/vulnerability_case_exceptions.py`: the base `SEInvalidVulnerabilityCaseException` first, then the others sorted by name.
- Removed with their T1.06 date fields: `SEVulnerabilityCaseInvalidEarlyWarning`, `SEVulnerabilityCaseInvalidNotification`, `SEVulnerabilityCaseInvalidFinalReport` and `SEVulnerabilityCaseInvalidDisclosed`.

3. `vulnerability_deadline.VulnerabilityDeadline(BaseModel)`, frozen, extra forbid.
- Fields: `kind: VulnerabilityDeadlineKind`, `due: datetime` (aware), `done_at: Optional[datetime] = None` (aware), `status: VulnerabilityDeadlineStatus`.
- Rule: `status` is DONE if and only if `done_at` is set, else `SEVulnerabilityDeadlineStatusMismatch`.
- Exceptions file `exceptions/vulnerability_deadline_exceptions.py`: the base `SEInvalidVulnerabilityDeadlineException` first, then `SEVulnerabilityDeadlineInvalidDoneAt`, `SEVulnerabilityDeadlineInvalidDue`, `SEVulnerabilityDeadlineInvalidKind`, `SEVulnerabilityDeadlineInvalidStatus` and `SEVulnerabilityDeadlineStatusMismatch`.

4. `vulnerability_alert.VulnerabilityAlert(BaseModel)`, frozen, extra forbid.
- Fields: `advisory: str` (stripped, not empty), `kind: VulnerabilityDeadlineKind`, `status: VulnerabilityDeadlineStatus` (NEAR or PASSED only), `due: datetime` (aware), `raised_at: datetime` (aware).
- Exceptions file `exceptions/vulnerability_alert_exceptions.py`: the base `SEInvalidVulnerabilityAlertException` first, then `SEVulnerabilityAlertInvalidAdvisory`, `SEVulnerabilityAlertInvalidDue`, `SEVulnerabilityAlertInvalidKind`, `SEVulnerabilityAlertInvalidRaisedAt` and `SEVulnerabilityAlertInvalidStatus`.

5. `vulnerability_case_detail.VulnerabilityCaseDetail(BaseModel)`, frozen, extra forbid.
- Fields: `case: VulnerabilityCase`, `deadlines: List[VulnerabilityDeadline]` (default empty), `history: List[VulnerabilityCase]` (default empty: every stored version, oldest first), `actions: List[VulnerabilityCaseAction]` (default empty).
- Rule: a history entry whose `advisory` differs from `case.advisory` raises `SEVulnerabilityCaseDetailHistoryMismatch`.
- Exceptions file `exceptions/vulnerability_case_detail_exceptions.py`: the base `SEInvalidVulnerabilityCaseDetailException` first, then `SEVulnerabilityCaseDetailHistoryMismatch`, `SEVulnerabilityCaseDetailInvalidActions`, `SEVulnerabilityCaseDetailInvalidCase`, `SEVulnerabilityCaseDetailInvalidDeadlines` and `SEVulnerabilityCaseDetailInvalidHistory`.

For every field that has a default, `None` becomes that default.

### <a id="k02"></a>K02: Tests: request bodies and list query of the vulnerability case

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K16](#k16) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/models/vulnerabilities/changes/test_vulnerability_case_opening.py`
- `backend/devops/tests/models/vulnerabilities/changes/test_vulnerability_assessment.py`
- `backend/devops/tests/models/vulnerabilities/changes/test_vulnerability_closure.py`
- `backend/devops/tests/models/vulnerabilities/changes/test_vulnerability_fix.py`
- `backend/devops/tests/models/vulnerabilities/changes/test_vulnerability_case_filter.py`

**Done when:** `uv run ruff check backend/devops/tests/models/vulnerabilities/changes` and `uv run ruff format --check` on the files pass; `uv run --package devops pytest backend/devops/tests/models/vulnerabilities/changes -n 2` collects every file and fails only because `erp_devops.models.vulnerabilities.changes` does not exist yet.

**Brief:**

Write the pytest tests first for the five models that the vulnerability case API reads, in the closed devops service: the opening, the assessment, the closure, the fix and the list query. Each model gets one `Test<Model>` class with the six model tests of AGENT.md 'Tests', each bad value tied to its specific `SE...` exception, and no mocks. `VulnerabilityCaseFilter` subclasses `PageFilter`, which ignores unknown query parameters, so its `test_rejects_unknown_keys` asserts that they are ignored, as the tests of `PageFilter` do. Read `backend/devops/src/erp_devops/models/page_filters/page_filter.py` and its tests first.

Specifications applied:
- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md: confirm, set severity and exploited, close when it is not a vulnerability.
- BR-F25-08 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md: a fix without its failing test is refused (acceptance criterion 8).
- S-F25-22 docs/specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md: the fields severity, exploited and fix.
- S-F25-L12 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l12-vulnerability-cases.md: the facets State, Severity and Exploited, the saved views, 50 rows a page.
- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md.
- D438 docs/specs/06-decisions/technical/d438-repository-layout.md.

Interface (the tests and the code meet on it): Package `erp_devops.models.vulnerabilities.changes` (backend/devops/src/erp_devops/models/vulnerabilities/changes/) holds the bodies and the list query of the vulnerability case API.
- Exceptions are imported from `erp_devops.models.vulnerabilities.changes.exceptions`: one grouped file per model, its base first, re-exported with a sorted `__all__`. All of them subclass `Exception`.
- Datetimes are timezone-aware: a naive one is refused with the field's exception.
- The enums come from `erp_devops.models.vulnerabilities.enums`: `VulnerabilitySeverity` ('critical', 'high', 'medium', 'low'), `VulnerabilityCaseState` ('reported', 'confirmed', 'closed', 'fixed', 'disclosed') and `VulnerabilityCaseView` ('all', 'open', 'recently-changed').

1. `vulnerability_case_opening.VulnerabilityCaseOpening(BaseModel)`, frozen, extra forbid.
- `ADVISORY_MAX: ClassVar[int] = 100`.
- Fields: `advisory: str` (required, stripped, not empty, at most ADVISORY_MAX characters), `reported_at: datetime` (required, aware).
- Exceptions, in `exceptions/vulnerability_case_opening_exceptions.py`: `SEInvalidVulnerabilityCaseOpeningException` (the base), `SEVulnerabilityCaseOpeningInvalidAdvisory`, `SEVulnerabilityCaseOpeningInvalidReportedAt`.

2. `vulnerability_assessment.VulnerabilityAssessment(BaseModel)`, frozen, extra forbid.
- Fields: `severity: VulnerabilitySeverity` (required), `exploited: bool` (required, bool only).
- Exceptions, in `exceptions/vulnerability_assessment_exceptions.py`: `SEInvalidVulnerabilityAssessmentException` (the base), `SEVulnerabilityAssessmentInvalidExploited`, `SEVulnerabilityAssessmentInvalidSeverity`.

3. `vulnerability_closure.VulnerabilityClosure(BaseModel)`, frozen, extra forbid.
- `REASON_MAX: ClassVar[int] = 2000`.
- Field: `reason: str` (required, stripped, not empty, at most REASON_MAX characters).
- Exceptions, in `exceptions/vulnerability_closure_exceptions.py`: `SEInvalidVulnerabilityClosureException` (the base), `SEVulnerabilityClosureInvalidReason`.

4. `vulnerability_fix.VulnerabilityFix(BaseModel)`, frozen, extra forbid.
- `RELEASE_PATTERN: ClassVar[str] = r'^\d+\.\d+\.\d+$'`, `FAILING_TEST_MAX: ClassVar[int] = 500`.
- Fields:
  - `release: str`: required, stripped, matching RELEASE_PATTERN, such as '3.4.1'.
  - `released_at: datetime`: required, aware.
  - `failing_test: str`: required, stripped, starting with 'https://', at most FAILING_TEST_MAX characters. It is the link to the failing test written first (BR-F25-08), so a missing or empty one is refused.
- Exceptions, in `exceptions/vulnerability_fix_exceptions.py`: `SEInvalidVulnerabilityFixException` (the base), `SEVulnerabilityFixInvalidFailingTest`, `SEVulnerabilityFixInvalidRelease`, `SEVulnerabilityFixInvalidReleasedAt`.

5. `vulnerability_case_filter.VulnerabilityCaseFilter(PageFilter)`.
- Its base is `erp_devops.models.reads.filters.page_filter.PageFilter`: `cursor: Optional[str] = None`, `limit: int = 50`, `view: Optional[str] = None`, `model_config = ConfigDict(extra='ignore')`, bound by FastAPI with `Annotated[VulnerabilityCaseFilter, Query()]`.
- Fields it adds:
  - `state: Optional[str] = None`: stripped, one of the VulnerabilityCaseState values.
  - `severity: Optional[str] = None`: stripped, one of the VulnerabilitySeverity values.
  - `exploited: Optional[bool] = None`: a bool, or the query texts 'true' and 'false'.
- `view` keeps PageFilter's own check. The service checks its value against VulnerabilityCaseView.
- Exceptions, in `exceptions/vulnerability_case_filter_exceptions.py`: `SEInvalidVulnerabilityCaseFilterException` (the base), `SEVulnerabilityCaseFilterInvalidExploited`, `SEVulnerabilityCaseFilterInvalidSeverity`, `SEVulnerabilityCaseFilterInvalidState`.

### <a id="k03"></a>K03: Tests: vulnerabilities configuration section

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/models/config/vulnerabilities/test_vulnerabilities_config.py`
- `backend/devops/tests/models/devops_configs/test_devops_config.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on both files; `uv run --package devops pytest backend/devops/tests/models/config -n 2` fails only because `VulnerabilitiesConfig`, the `vulnerabilities` field and `SEDevopsConfigInvalidVulnerabilities` do not exist yet, and every test that passed before still passes.

**Brief:**

Write the pytest tests first for the new `VulnerabilitiesConfig` section of the devops configuration. Give it one `TestVulnerabilitiesConfig` class with the six model tests of AGENT.md 'Tests'. Then extend the existing `TestDevopsConfig` in `backend/devops/tests/models/devops_configs/test_devops_config.py`: `vulnerabilities` defaults to `VulnerabilitiesConfig()`, `None` becomes that default, a mapping is accepted, and anything else raises `SEDevopsConfigInvalidVulnerabilities`. Read the existing test file and `backend/devops/src/erp_devops/models/devops_configs/devops_config.py` first, and keep the existing tests passing.

Specifications applied:
- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md: 'Configurable: the disclosure delay 90 days'.
- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md, E2: a reporting deadline is near, so the maintainers are alerted.
- D438 docs/specs/06-decisions/technical/d438-repository-layout.md.

The ticket's assumptions say how long before a deadline the alert comes is taken from configuration, with no value fixed in the model: `alert_lead_h` defaults to None.

Interface (the tests and the code meet on it): 1. `erp_devops.models.config.vulnerabilities.vulnerabilities_config.VulnerabilitiesConfig(BaseModel)`, `ConfigDict(extra='forbid', validate_default=True, frozen=True)`.
- ClassVars: `DISCLOSURE_DELAY_D_MIN: ClassVar[int] = 1`, `ALERT_LEAD_H_MIN: ClassVar[int] = 1`, `ALERT_CHECK_INTERVAL_S_MIN: ClassVar[int] = 1`.
- Fields (an int, never a bool, at least its MIN):
  - `disclosure_delay_d: int = 90`: the days after the report by which disclosure is due (BR-F25-15).
  - `alert_lead_h: Optional[int] = None`: how many hours before a deadline the maintainers are alerted. None means only passed deadlines are alerted.
  - `alert_check_interval_s: int = 300`: how often the alert job checks the deadlines.
- Exceptions, in `erp_devops.models.config.vulnerabilities.exceptions` (grouped file `vulnerabilities_config_exceptions.py`, base first, re-exported): `SEInvalidVulnerabilitiesConfigException`, `SEVulnerabilitiesConfigInvalidAlertCheckIntervalS`, `SEVulnerabilitiesConfigInvalidAlertLeadH`, `SEVulnerabilitiesConfigInvalidDisclosureDelayD`.

2. `erp_devops.models.config.devops_config.DevopsConfig` gains `vulnerabilities: VulnerabilitiesConfig = Field(default_factory=VulnerabilitiesConfig, ...)`.
- Its `validate_vulnerabilities` (mode='before') turns None into the default and accepts a mapping or a `VulnerabilitiesConfig`.
- Any other value raises `SEDevopsConfigInvalidVulnerabilities`, a subclass of `SEInvalidDevopsConfigException`, in `erp_devops.models.config.exceptions` (`devops_config_exceptions.py`, re-exported).

3. `backend/devops/conf/app.yaml` gains a section `vulnerabilities:` with `disclosure_delay_d: 90`, `alert_lead_h: 12` and `alert_check_interval_s: 300`.

### <a id="k04"></a>K04: Tests: GitHub advisory state change model

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K18](#k18) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/models/github/advisories/test_enums.py`
- `backend/devops/tests/models/github/advisories/test_github_advisory_change.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on both files; `uv run --package devops pytest backend/devops/tests/models/github/advisories -n 2` fails only because the enum and the model do not exist yet.

**Brief:**

Write the pytest tests first for the model that closes or publishes a private GitHub security advisory, and for its enum.
- `test_enums.py`: one `TestEnums` class with the values of `GithubAdvisoryState`.
- `test_github_advisory_change.py`: one `TestGithubAdvisoryChange` class with the six model tests of AGENT.md 'Tests'. `test_defaults` builds it with its one required field.

Read `backend/devops/src/erp_devops/models/github/advisories/github_advisory.py` and its tests for the style.

Specifications applied:
- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md, E1: the advisory is closed when the report is not a vulnerability.
- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md: coordinated disclosure, so the advisory is published once fixed.
- BR-F25-12 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md.
- D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md.

Interface (the tests and the code meet on it): 1. `erp_devops.models.github.advisories.enums` (new `enums.py`): `GithubAdvisoryState(StrEnum)`, @unique, with CLOSED='closed' and PUBLISHED='published'.

2. `erp_devops.models.github.advisories.github_advisory_change.GithubAdvisoryChange(BaseModel)`, `ConfigDict(extra='forbid', frozen=True)`.
- Field: `state: GithubAdvisoryState`, required. It is one of the values, given as a member or its text, and its validator is mode='before'.
- Exceptions, in `erp_devops.models.github.advisories.exceptions`: the new grouped file `github_advisory_change_exceptions.py` with `SEInvalidGithubAdvisoryChangeException(Exception)` first, then `SEGithubAdvisoryChangeInvalidState`, both re-exported by the package's `__init__.py` with a sorted `__all__`.

### <a id="k05"></a>K05: Tests: vulnerability case and alert repositories

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K19](#k19) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/storage/vulnerability/test_vulnerability_case_repository.py`
- `backend/devops/tests/storage/vulnerability/test_vulnerability_alert_repository.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on both files; `uv run --package devops pytest backend/devops/tests/storage/vulnerability/test_vulnerability_case_repository.py backend/devops/tests/storage/vulnerability/test_vulnerability_alert_repository.py -n 2` fails only because the repositories, their errors or the K01 models do not exist yet.

**Brief:**

Write the pytest tests first for the two append-only repositories of the vulnerability cases, on real files under `tmp_path`, with no mocks. Read `backend/devops/src/erp_devops/storage/budget_notice/budget_notice.py` and `request_budget_repository.py` and their tests in `backend/devops/tests/storage/budgets/` first: they are the pattern on `JsonLinesRepository`.

What to cover:
- **Versions.** Each change of a case is a new version. `read` returns the latest version and `history` returns every version, oldest first.
- **Idempotent writes.** `create` of an existing advisory stores nothing. `add` of an alert already stored answers False.
- **Refused operations.** `delete` of a case is refused, because the 10-year retention is provisional (E-F25-12, D574); `update` and `delete` of an alert are refused too.
- **Paging.** Alerts are listed newest first.
- **Bad lines.** A line that does not validate raises the unreadable error.
- **Missing file.** No file means no record.

Build the models from the interface of task K01, which is pinned in the briefs of K01 and K15. Its essentials: `VulnerabilityCase(advisory, reported_at, changed_at, ...)`, and `VulnerabilityAlert(advisory, kind, status, due, raised_at)` with `kind` a `VulnerabilityDeadlineKind` and `status` NEAR or PASSED.

Specifications applied:
- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md: the audit of every creation and change with who, when, the old and the new value, and the retention.
- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md, E2: the alerts.
- D438 docs/specs/06-decisions/technical/d438-repository-layout.md.

Interface (the tests and the code meet on it): Storage layer of the closed devops service, in `backend/devops/src/erp_devops/storage/vulnerability/`. Both repositories subclass `erp_devops.storage.json_lines.json_lines_repository.JsonLinesRepository`: constructor `(path: Path, logger: Optional[Logger] = None)`, and the blocking helpers `_append(line)` and `_read_lines()`, called through `asyncio.to_thread`.

1. `vulnerability_case_repository.VulnerabilityCaseRepository(JsonLinesRepository[VulnerabilityCase, str, VulnerabilityCase, VulnerabilityCase, NoPayload])`. One JSON line per version of a case, append-only.
- `async def create(self, payload: VulnerabilityCase) -> VulnerabilityCase`: stores the first version. When the advisory already has a version, it stores nothing and returns the latest version.
- `async def read(self, key: str) -> Optional[VulnerabilityCase]`: the latest version of the advisory, or None.
- `async def update(self, key: str, change: VulnerabilityCase) -> VulnerabilityCase`: appends `change` as the new version and returns it.
- `async def delete(self, key: str) -> None`: always raises `SEOperationNotSupportedError` (from `erp_devops.models.exceptions`).
- `async def list(self, query: NoPayload) -> List[VulnerabilityCase]`: the latest version of every advisory, in the order the advisories were first stored.
- `async def history(self, key: str) -> List[VulnerabilityCase]`: every version of the advisory, oldest first, or an empty list.
- Errors:
  - `update` raises `SEVulnerabilityCaseRecordMissingError` when the advisory has no version, or when `change.advisory != key`.
  - A stored line that does not validate raises `SEVulnerabilityCaseRecordUnreadableError`.

2. `vulnerability_alert_repository.VulnerabilityAlertRepository(JsonLinesRepository[VulnerabilityAlert, Tuple[str, VulnerabilityDeadlineKind, VulnerabilityDeadlineStatus], VulnerabilityAlert, NoPayload, Tuple[int, int]])`. The key of an alert is `(advisory, kind, status)`.
- `async def add(self, alert: VulnerabilityAlert) -> bool`: True when stored, False when that key already has an alert.
- `async def create(self, payload: VulnerabilityAlert) -> VulnerabilityAlert`: calls `add` and returns `payload`.
- `async def read(self, key: Tuple[str, VulnerabilityDeadlineKind, VulnerabilityDeadlineStatus]) -> Optional[VulnerabilityAlert]`.
- `async def list(self, query: Tuple[int, int]) -> List[VulnerabilityAlert]`: the page `(offset, limit)`, newest `raised_at` first, with the stored position breaking a tie. Empty past the end.
- `async def count(self) -> int`: how many alerts are stored.
- `async def update(self, key, change: NoPayload) -> VulnerabilityAlert` and `async def delete(self, key) -> None`: always raise `SEOperationNotSupportedError`.
- A stored line that does not validate raises `SEVulnerabilityAlertRecordUnreadableError`.

3. `erp_devops.storage.vulnerability.exceptions`: the grouped file `vulnerability_storage_errors.py`, re-exported with a sorted `__all__`. `SEVulnerabilityStorageError(Exception)` first, then its subclasses `SEVulnerabilityAlertRecordUnreadableError`, `SEVulnerabilityCaseRecordMissingError` and `SEVulnerabilityCaseRecordUnreadableError`.
- A file that cannot be read or written raises the base's `SEJsonLinesFileUnreadableError` or `SEJsonLinesFileUnwritableError`, from `erp_devops.storage.exceptions`.
- **No line content is ever logged**, only the advisory id and counts.

### <a id="k06"></a>K06: Tests: closing and publishing a private advisory on GitHub

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K20](#k20) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/storage/vulnerability/vulnerability_repository/test_advisory_states.py`
- `backend/devops/tests/storage/vulnerability/vulnerability/helpers.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the two files; `uv run --package devops pytest backend/devops/tests/storage/vulnerability/vulnerability_repository -n 2` fails only in `test_advisory_states.py`, because `update` is still unsupported or `GithubAdvisoryChange` does not exist yet, and the other files still pass.

**Brief:**

Write the pytest tests first for the new `update` of the existing `VulnerabilityRepository`. It changes the state of a private security advisory on GitHub through the PATCH API.

First read the folder's `conftest.py`, `helpers.py`, `test_advisories.py` and `test_failures.py`, and the stand-in GitHub server of `backend/devops/tests/support/stand_in/`, which answers PATCH. Use them as they are. Add to `helpers.py` only the constants or builders the new file needs, and change nothing the other tests rely on. Do not change `conftest.py`.

One `TestAdvisoryStates` class covers:
- the PATCH path and the JSON body `{'state': 'closed'}` or `{'state': 'published'}`, sent with the installation token after the JWT exchange;
- the advisory read from the answer;
- a 5xx or a 429 raises `SEGithubNotAnsweringError`, and so does a lost connection;
- a 404 or 422, an answer that is not a JSON object, or an empty key raises `SEGithubRefusedError`;
- a missing private key raises `SESecretUnreadableError`;
- no token and no body text appears in the logs (caplog).

Specifications applied:
- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md, E1: the advisory is closed and the reporter told.
- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md: coordinated disclosure.
- BR-F25-12 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md: no public issue.
- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md.

Interface (the tests and the code meet on it): 1. `erp_devops.storage.vulnerability.vulnerability_repository.VulnerabilityRepository` (existing) becomes `BaseRepository[GithubAdvisory, str, GithubAdvisoryDraft, GithubAdvisoryChange, NoPayload]`. Its constructor is unchanged: `(config: GithubAppConfig, secrets_dir: Path, logger: Optional[Logger] = None)`.

2. New method `async def update(self, key: str, change: GithubAdvisoryChange) -> GithubAdvisory`.
- It exchanges the App's JWT for an installation token, as `create` does.
- It then sends `PATCH /repos/{config.owner}/{config.repository}/security-advisories/{key}` with the JSON body `{'state': change.state.value}`.
- It returns the `GithubAdvisory` read from the answer.
- It raises:
  - `SEGithubNotAnsweringError` on a transport error, a 5xx or a 429;
  - `SEGithubRefusedError` on any other non-2xx status, an invalid answer, an empty or whitespace `key`, or a missing `app_id` or `installation_id`;
  - `SESecretUnreadableError` when the private key cannot be read.
- All three come from `erp_devops.storage.exceptions`.

3. `read`, `delete` and `list` stay unsupported.

4. `GithubAdvisoryChange(state: GithubAdvisoryState)` is in `erp_devops.models.github.advisories.github_advisory_change`. `GithubAdvisoryState` (CLOSED='closed', PUBLISHED='published') is in `erp_devops.models.github.advisories.enums`.

5. **The token, the key and the body are never logged**: only the HTTP status or the type of the error.

### <a id="k07"></a>K07: Tests: CRA deadline calculator

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K21](#k21) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/vulnerabilities/test_cra_deadline_calculator.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the file; `uv run --package devops pytest backend/devops/tests/service/vulnerabilities/test_cra_deadline_calculator.py -n 2` fails only because the calculator or the models it uses do not exist yet.

**Brief:**

Write the pytest tests first for `CraDeadlineCalculator`, which computes the CRA deadlines of a vulnerability case and decides which of them call for an alert. Use one `TestCraDeadlineCalculator` class with parametrised cases, fixed aware UTC datetimes and no mocks.

Cover these cases:
- **Acceptance criterion 2:** a case exploited since 2026-11-12T09:00Z has its early warning due 2026-11-13T09:00Z and its notification due 2026-11-15T09:00Z.
- **Acceptance criterion 3:** a fix released 2026-11-14T00:00Z on an exploited case has its final report due 2026-11-28T00:00Z.
- **Acceptance criterion 7:** a case that is not exploited has no EU deadline, only the disclosure deadline.
- **Disclosure delay:** due 90 days after `reported_at` by default, and after the configured delay otherwise.
- **Closed case:** a CLOSED case has no deadline.
- **Statuses at their boundaries:** DONE, PASSED one second after `due`, NEAR exactly `alert_lead_h` hours before, and PENDING one second earlier. NEAR never appears when `alert_lead_h` is None.
- **Alerts:** `due_alerts` returns one alert for each NEAR or PASSED deadline, and none for a DONE one.

Build the models from the interfaces of tasks K01 (`VulnerabilityCase`, `VulnerabilityDeadline`, `VulnerabilityAlert` and the enums) and K03 (`VulnerabilitiesConfig`), pinned in their briefs.

Specifications applied:
- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md: its examples.
- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md: acceptance criteria 1 and 2, alternative flow 2a and error flow 3e.
- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md, E2.
- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md: the deadlines are computed.
- S-F25-22 docs/specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md: the Error state, a deadline near or passed.

Interface (the tests and the code meet on it): `erp_devops.service.vulnerabilities.cra_deadline_calculator.CraDeadlineCalculator`, a plain class of the service layer.
- ClassVars: `EARLY_WARNING_H: ClassVar[int] = 24`, `NOTIFICATION_H: ClassVar[int] = 72`, `FINAL_REPORT_D: ClassVar[int] = 14`.
- `def __init__(self, config: VulnerabilitiesConfig, logger: Optional[Logger] = None) -> None`, where `config` comes from `erp_devops.models.config.vulnerabilities.vulnerabilities_config`.

1. `def deadlines(self, case: VulnerabilityCase, now: datetime) -> List[VulnerabilityDeadline]`.
- It returns at most four deadlines, in this order. A CLOSED case returns an empty list.
  1. EARLY_WARNING, when `exploited` and `exploited_at` are set: `due = exploited_at + 24 h` and `done_at = early_warning_sent_at`.
  2. NOTIFICATION, under the same condition: `due = exploited_at + 72 h` and `done_at = notification_sent_at`.
  3. FINAL_REPORT, when `exploited` and `fix_released_at` are set: `due = fix_released_at + 14 days` and `done_at = final_report_sent_at`.
  4. DISCLOSURE, always: `due = reported_at + config.disclosure_delay_d days` and `done_at = disclosed_at`.
- The status of each deadline, the first rule that applies:
  - DONE when `done_at` is set;
  - PASSED when `now > due`;
  - NEAR when `config.alert_lead_h` is not None and `now >= due - alert_lead_h hours`;
  - PENDING otherwise.

2. `def due_alerts(self, case: VulnerabilityCase, now: datetime) -> List[VulnerabilityAlert]`: one `VulnerabilityAlert(advisory=case.advisory, kind, status, due, raised_at=now)` for each deadline whose status is NEAR or PASSED, in the order of `deadlines`.

3. Both methods are sync and raise nothing for a valid case. They log at DEBUG only.

The models come from `erp_devops.models.vulnerabilities`: `vulnerability_case.VulnerabilityCase`, `vulnerability_deadline.VulnerabilityDeadline`, `vulnerability_alert.VulnerabilityAlert`, and from `enums`, `VulnerabilityDeadlineKind` and `VulnerabilityDeadlineStatus`.

### <a id="k08"></a>K08: Tests: vulnerability case service lifecycle

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K22](#k22) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/vulnerabilities/vulnerability_case_service/conftest.py`
- `backend/devops/tests/service/vulnerabilities/vulnerability_case_service/helpers.py`
- `backend/devops/tests/service/vulnerabilities/vulnerability_case_service/test_opening_and_assessment.py`
- `backend/devops/tests/service/vulnerabilities/vulnerability_case_service/test_closure.py`
- `backend/devops/tests/service/vulnerabilities/vulnerability_case_service/test_reports.py`
- `backend/devops/tests/service/vulnerabilities/vulnerability_case_service/test_fix_and_disclosure.py`
- `backend/devops/tests/service/vulnerabilities/vulnerability_case_service/reads/test_reads.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the files; `uv run --package devops pytest backend/devops/tests/service/vulnerabilities/vulnerability_case_service -n 2` collects every file and fails only because the service, its errors or the models and repositories it uses do not exist yet.

**Brief:**

Write the pytest tests first for `VulnerabilityCaseService`, the business rules of the vulnerability case.

**Set-up:**
- Use the real `VulnerabilityCaseRepository` on `tmp_path`.
- Use the real `VulnerabilityRepository`, pointed at the stand-in GitHub server of `backend/devops/tests/support/stand_in/`. Read how `backend/devops/tests/storage/vulnerability/vulnerability/conftest.py` starts the stand-in and writes the App's key, and do the same in this folder's `conftest.py`.
- Use a real `CraDeadlineCalculator` and a fixed clock: a callable that returns a settable aware datetime.
- Use no `unittest.mock`.
- Put the shared builders in `helpers.py`, imported by full path, and write one class per file. `reads/test_reads.py` uses the fixtures of the parent `conftest.py`.

**Acceptance criteria to cover:**
- **1:** opening a case and every transition send no request to the stand-in's `/issues` paths, so no public issue is created.
- **2:** a case confirmed and exploited at 2026-11-12T09:00Z shows its early warning due 2026-11-13T09:00Z and its notification due 2026-11-15T09:00Z in `get`.
- **3:** a fix released 2026-11-14 on an exploited case gives a final report due 2026-11-28.
- **4:** disclosing a REPORTED or CONFIRMED case raises `SEVulnerabilityCaseDisclosureBeforeFixError`, and the stand-in receives no PATCH.
- **5:** closing a case PATCHes the advisory to 'closed' on the stand-in, and records the reason and the date.
- **7:** a case that is not exploited refuses every report with `SEVulnerabilityCaseReportRefusedError`, yet it is fixed and disclosed.
- **8:** fixing a CONFIRMED case needs a `VulnerabilityFix`, whose model refuses a missing failing test. Assert the stored `failing_test`.

**Also cover:**
- every refused transition;
- the order of the reports;
- each report sent once;
- the `history`, one version per change, with `changed_by` and `changed_at`;
- `actions_of` for each state;
- the GitHub retries: a 503 then a 200 succeeds, and three 503s raise `SEVulnerabilityCaseAdvisoryNotAnsweringError` with nothing saved;
- `SEVulnerabilityCaseNotFoundError` for an unknown advisory;
- in `reads/test_reads.py`, the list views, the filters, the facets including `disclosed_month`, the cursor, and the refusal of a bad limit, cursor or view.

**Specifications applied:**
- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md: the main flow, alternative flow 2a, and error flows 1e and 'retried first'.
- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md.
- BR-F25-12 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md.
- BR-F25-08 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md.
- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md, E1.
- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md: the lifecycle and the audit.
- S-F25-L12 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l12-vulnerability-cases.md: the views, the facets, 50 rows a page.
- Performance docs/specs/05-non-functional/performance.md: lists are paged on the server.

Interface (the tests and the code meet on it): `erp_devops.service.vulnerabilities.vulnerability_case_service.VulnerabilityCaseService(BaseService[VulnerabilityCaseDetail, str, VulnerabilityCaseOpening, VulnerabilityAssessment, VulnerabilityCaseFilter])`. Its base is `erp_devops.entities.base_service.BaseService`.

- ClassVars: `RETRIES: ClassVar[int] = 2` (GitHub retries after the first try), `LIMIT_MIN: ClassVar[int] = 1`, `LIMIT_MAX: ClassVar[int] = 50`, `CURSOR_PREFIX: ClassVar[str] = 'o'`, `FACETS: ClassVar[Tuple[str, ...]] = ('state', 'severity', 'exploited', 'disclosed_month')`.
- `def __init__(self, cases: VulnerabilityCaseRepository, advisories: VulnerabilityRepository, calculator: CraDeadlineCalculator, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None`. The clock defaults to `datetime.now(UTC)`.

**What every change does:**
- It writes a new version through `cases.update` with `changed_at = clock()` and `changed_by = by`, and logs at INFO.
- It returns the `VulnerabilityCaseDetail` of the case.
- An unknown advisory raises `SEVulnerabilityCaseNotFoundError`.
- A state that does not allow the change raises `SEVulnerabilityCaseTransitionRefusedError`, unless a more specific error is named below.

**The detail:** `case` is the latest version. `deadlines` is `calculator.deadlines(case, clock())`. `history` is `cases.history(advisory)`, oldest first. `actions` is `actions_of(case)`.

**Sync method:**
- `def actions_of(self, case: VulnerabilityCase) -> List[VulnerabilityCaseAction]`, by state:
  - REPORTED: ASSESS, CONFIRM, CLOSE.
  - CONFIRMED: ASSESS, FIX, plus SEND_EARLY_WARNING when exploited and not sent, plus SEND_NOTIFICATION when exploited, the early warning sent and the notification not sent.
  - FIXED: DISCLOSE, plus each report the exploited case may still send.
  - DISCLOSED: SEND_FINAL_REPORT when exploited and the final report is not sent; nothing otherwise.
  - CLOSED: nothing.

**Async methods:**
- `async def open(self, payload: VulnerabilityCaseOpening, by: Optional[ActorRole]) -> VulnerabilityCaseDetail`: creates a REPORTED case with `reported_at = payload.reported_at` and `changed_at = clock()`. It is idempotent: an existing advisory returns its detail unchanged.
- `async def create(self, payload: VulnerabilityCaseOpening) -> VulnerabilityCaseDetail`: `open(payload, None)`, for the intake.
- `async def get(self, key: str) -> Optional[VulnerabilityCaseDetail]`: None when the advisory is unknown.
- `async def update(self, key: str, change: VulnerabilityAssessment) -> VulnerabilityCaseDetail` and `async def delete(self, key: str) -> None`: always raise `SEOperationNotSupportedError`, because the case is changed only through its named transitions.
- `async def assess(self, key: str, assessment: VulnerabilityAssessment, by: ActorRole) -> VulnerabilityCaseDetail`:
  - allowed in REPORTED or CONFIRMED only; it sets `severity` and `exploited`;
  - in REPORTED, `exploited_at` stays None;
  - in CONFIRMED, setting `exploited` from false to true sets `exploited_at = clock()`;
  - setting it from true to false clears `exploited_at`, and is refused with `SEVulnerabilityCaseReportRefusedError` once any report is sent.
- `async def confirm(self, key: str, assessment: VulnerabilityAssessment, by: ActorRole) -> VulnerabilityCaseDetail`: moves REPORTED to CONFIRMED with `confirmed_at = clock()`, the severity and exploited of the assessment, and `exploited_at = clock()` when exploited.
- `async def close(self, key: str, closure: VulnerabilityClosure, by: ActorRole) -> VulnerabilityCaseDetail`:
  - moves REPORTED to CLOSED;
  - first calls `advisories.update(key, GithubAdvisoryChange(state=GithubAdvisoryState.CLOSED))`, then saves `closed_at = clock()` and `closure_reason = closure.reason`;
  - nothing is saved when GitHub fails.
- `async def send_report(self, key: str, kind: VulnerabilityReportKind, by: ActorRole) -> VulnerabilityCaseDetail`. It refuses with `SEVulnerabilityCaseReportRefusedError` when:
  - the case is not exploited, or is REPORTED or CLOSED;
  - the report is already sent;
  - it is NOTIFICATION before the early warning;
  - it is FINAL_REPORT outside FIXED or DISCLOSED, or before the notification.
  Otherwise it sets the matching `*_sent_at = clock()`. Nothing calls an EU platform: the report is recorded and dated.
- `async def fix(self, key: str, fix: VulnerabilityFix, by: ActorRole) -> VulnerabilityCaseDetail`: moves CONFIRMED to FIXED, setting `fix = fix.release`, `fix_released_at = fix.released_at` and `failing_test = fix.failing_test`.
- `async def disclose(self, key: str, by: ActorRole) -> VulnerabilityCaseDetail`:
  - moves FIXED to DISCLOSED;
  - from REPORTED or CONFIRMED it raises `SEVulnerabilityCaseDisclosureBeforeFixError` and calls GitHub not at all;
  - from CLOSED or DISCLOSED it raises `SEVulnerabilityCaseTransitionRefusedError`;
  - it calls `advisories.update(key, GithubAdvisoryChange(state=GithubAdvisoryState.PUBLISHED))`, then saves `disclosed_at = clock()`.
- `async def list(self, query: VulnerabilityCaseFilter) -> ListPage`, where `ListPage` comes from `erp_devops.models.list_pages.list_page`:
  - the view is 'all' or None (every case, `reported_at` newest first), 'open' (REPORTED, CONFIRMED or FIXED, same order), or 'recently-changed' (`changed_at` newest first);
  - it then filters on `state`, `severity` and `exploited`;
  - `facets` are counted on the filtered rows: `state`, `severity` (unset left out), `exploited` ('true' or 'false') and `disclosed_month` ('YYYY-MM' of `disclosed_at`, disclosed cases only);
  - `total` is the filtered count;
  - each item is `{'advisory', 'state', 'severity', 'exploited', 'notification_due', 'notification_sent_at', 'fix', 'disclosed_at', 'changed_at', 'attention'}`, JSON values. `attention` is true when a deadline is NEAR or PASSED;
  - `next_cursor` is 'o&lt;offset>', or None on the last page;
  - a limit outside 1 to 50 raises `SEReadInvalidLimitError`, a bad cursor `SEReadInvalidCursorError`, and an unknown view `SEReadInvalidViewError`, all from `erp_devops.service.exceptions`.

**GitHub retries:** a call that raises `SEGithubNotAnsweringError` is tried again, RETRIES times at most. The last failure raises `SEVulnerabilityCaseAdvisoryNotAnsweringError`. A `SEGithubRefusedError` or a `SESecretUnreadableError` raises `SEVulnerabilityCaseAdvisoryRefusedError`, with no retry. Both keep the cause.

**Errors:** `erp_devops.service.vulnerabilities.exceptions`, grouped file `vulnerability_case_errors.py`. `SEVulnerabilityCaseError(Exception)` first, then its subclasses `SEVulnerabilityCaseAdvisoryNotAnsweringError`, `SEVulnerabilityCaseAdvisoryRefusedError`, `SEVulnerabilityCaseDisclosureBeforeFixError`, `SEVulnerabilityCaseNotFoundError`, `SEVulnerabilityCaseReportRefusedError` and `SEVulnerabilityCaseTransitionRefusedError`.

**Imports it builds on:**
- `VulnerabilityCase`, `VulnerabilityCaseDetail` and the enums of `erp_devops.models.vulnerabilities`;
- `VulnerabilityCaseOpening`, `VulnerabilityAssessment`, `VulnerabilityClosure`, `VulnerabilityFix` and `VulnerabilityCaseFilter` of `erp_devops.models.vulnerabilities.changes`;
- `VulnerabilityCaseRepository` of `erp_devops.storage.vulnerability.vulnerability_case_repository`;
- `VulnerabilityRepository.update(key, GithubAdvisoryChange)`;
- `CraDeadlineCalculator` of `erp_devops.service.vulnerabilities.cra_deadline_calculator`;
- `ActorRole` of `erp_devops.models.audit.enums`.

### <a id="k09"></a>K09: Tests: deadline alerts, alert job, its factory and the service assembly

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K23](#k23) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/vulnerabilities/test_vulnerability_alert_service.py`
- `backend/devops/tests/service/vulnerabilities/test_vulnerability_alert_job.py`
- `backend/devops/tests/service/vulnerabilities/test_vulnerability_services.py`
- `backend/devops/tests/service/factories/vulnerabilities/test_vulnerability_alert_job_factory.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the files; `uv run --package devops pytest backend/devops/tests/service/vulnerabilities/test_vulnerability_alert_service.py backend/devops/tests/service/vulnerabilities/test_vulnerability_alert_job.py backend/devops/tests/service/vulnerabilities/test_vulnerability_services.py backend/devops/tests/service/factories/vulnerabilities -n 2` fails only because the classes do not exist yet.

**Brief:**

Write the pytest tests first for the alerting of the maintainers before a CRA deadline (acceptance criterion 6), for the job that runs it beside the service, for its factory, and for the class that assembles the vulnerability services.

Set-up: use the real repositories on `tmp_path` and a real calculator with `alert_lead_h` set, a fixed clock, and no mocks. Seed the cases by writing versions through `VulnerabilityCaseRepository.create` and `update`.

**`TestVulnerabilityAlertService`:**
- A case exploited 20 hours ago with `alert_lead_h=6` raises a NEAR early-warning alert. A second call raises nothing new.
- Once the deadline passes, a PASSED alert is raised.
- A sent report raises nothing.
- A CLOSED case raises nothing.
- Each new alert is logged at WARNING (caplog).
- `list` pages the alerts newest first and refuses a bad limit or cursor.
- `update` and `delete` are refused.

**`TestVulnerabilityAlertJob`:**
- `execute` with a job whose `close` is called from a concurrent task stops the loop, and `checks_count` is at least 1.
- A check that fails, such as an unreadable cases file, is logged at ERROR and the loop goes on.
- `close` before `initialize` is safe.

**`TestVulnerabilityAlertJobFactory`:** `create` returns a new `VulnerabilityAlertJob` that is not yet initialised.

**`TestVulnerabilityServices`:** the files sit beside `store.runs_path`, and the services and the factory are wired.

Keep every wait short (interval 1 s or less). Read `backend/devops/src/erp_devops/lifecycle/runnables/async_runnable.py` and `backend/devops/src/erp_devops/service/factories/copy_refresh_job_factory.py` and their tests for the patterns.

Specifications applied:
- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md, E2: a reporting deadline is near, so the maintainers are alerted.
- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md: error flow 3e and the notifications, 'maintainers at each deadline'.
- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md.
- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md.

Interface (the tests and the code meet on it): 1. `erp_devops.service.vulnerabilities.vulnerability_alert_service.VulnerabilityAlertService(BaseService[VulnerabilityAlert, Tuple[str, VulnerabilityDeadlineKind, VulnerabilityDeadlineStatus], VulnerabilityAlert, NoPayload, PageFilter])`.
- ClassVars: `LIMIT_MIN: ClassVar[int] = 1`, `LIMIT_MAX: ClassVar[int] = 50`, `CURSOR_PREFIX: ClassVar[str] = 'o'`.
- `def __init__(self, alerts: VulnerabilityAlertRepository, cases: VulnerabilityCaseRepository, calculator: CraDeadlineCalculator, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None`. The clock defaults to `datetime.now(UTC)`.
- `async def raise_alerts(self) -> List[VulnerabilityAlert]`:
  - for every case of `cases.list(NoPayload())` that is not CLOSED, it stores each alert of `calculator.due_alerts(case, clock())` through `alerts.add`;
  - it returns only the alerts newly stored, and logs each of them at WARNING with the advisory, the kind, the status and the due time;
  - it ends with an INFO count.
- `async def create(self, payload: VulnerabilityAlert) -> VulnerabilityAlert`: stores the alert through `add` and returns it.
- `async def get(self, key) -> Optional[VulnerabilityAlert]`: `alerts.read(key)`.
- `async def list(self, query: PageFilter) -> ListPage`:
  - alerts newest first, each item `{'advisory', 'kind', 'status', 'due', 'raised_at'}` in JSON mode;
  - `total` is `alerts.count()`, and `facets` are `kind` and `status` counted over every alert;
  - `next_cursor` is 'o&lt;offset>';
  - a bad limit raises `SEReadInvalidLimitError` and a bad cursor `SEReadInvalidCursorError`.
- `async def update(...)` and `async def delete(...)`: always raise `SEOperationNotSupportedError`.

2. `erp_devops.service.vulnerabilities.vulnerability_alert_job.VulnerabilityAlertJob(AsyncRunnable)`, whose base is `erp_devops.lifecycle.runnables.async_runnable.AsyncRunnable`.
- `def __init__(self, alerts: VulnerabilityAlertService, interval_s: float, logger: Optional[Logger] = None) -> None`.
- Attributes: `alerts`, `interval_s`, `stop: Optional[asyncio.Event]` (None before `initialize`), `checks_count: int = 0`, `raised_count: int = 0`.
- `async def initialize(self) -> None`: creates `stop`.
- `async def run(self) -> None`:
  - loops until `stop` is set: it awaits `alerts.raise_alerts()`, adds 1 to `checks_count` and the number of new alerts to `raised_count`, then waits `interval_s` seconds or until `stop` is set;
  - any `Exception` of a check is logged at ERROR with its type name only, and the loop goes on: this is the one broad except, because a failed check must not end the job;
  - it returns once `stop` is set.
- `async def close(self) -> None`: sets `stop`, and is safe before `initialize`.

3. `erp_devops.service.factories.vulnerabilities.vulnerability_alert_job_factory.VulnerabilityAlertJobFactory(RunnableFactory[VulnerabilityAlertJob])`, whose base is `erp_devops.lifecycle.factories.runnable_factory.RunnableFactory`.
- `def __init__(self, alerts: VulnerabilityAlertService, interval_s: float, logger: Optional[Logger] = None) -> None`, which calls `super().__init__(logger)`.
- `def create(self) -> VulnerabilityAlertJob`: the only place that calls the job's constructor.

4. `erp_devops.service.vulnerabilities.vulnerability_services.VulnerabilityServices`: builds the repositories and the services, so that the api layer never imports storage.
- `def __init__(self, store: StoreConfig, config: VulnerabilitiesConfig, github: GithubAppConfig, secrets_dir: Path, logger: Optional[Logger] = None) -> None`.
- Its attributes:
  - `cases`: a `VulnerabilityCaseRepository` at `Path(store.runs_path).parent / 'vulnerability_cases.jsonl'`;
  - `alerts`: a `VulnerabilityAlertRepository` at `Path(store.runs_path).parent / 'vulnerability_alerts.jsonl'`;
  - `advisories`: a `VulnerabilityRepository(github, secrets_dir)`;
  - `calculator`: a `CraDeadlineCalculator(config)`;
  - `case_service`: a `VulnerabilityCaseService`;
  - `alert_service`: a `VulnerabilityAlertService`;
  - `alert_job_factory`: a `VulnerabilityAlertJobFactory(alert_service, config.alert_check_interval_s)`.
- `StoreConfig` comes from `erp_devops.models.store.store_config` and `GithubAppConfig` from `erp_devops.models.github_app_configs.github_app_config`.

### <a id="k10"></a>K10: Tests: the intake opens a vulnerability case from its private advisory

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K24](#k24) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/request/request_service/test_vulnerability_case_opening.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the file; `uv run --package devops pytest backend/devops/tests/service/request/request_service/test_vulnerability_case_opening.py -n 2` fails only because `RequestService` has no `cases` argument yet, or because the case service does not exist yet.

**Brief:**

Write the pytest tests first for the intake opening the vulnerability case once it has filed a private advisory, so that a case starts in Reported, as E-F25-12's lifecycle says.

Read `backend/devops/tests/service/request/request/conftest.py` and `helpers.py`, and the security-report tests of `backend/devops/tests/service/request/request_service/creation/`, then reuse their fixtures and the stand-in GitHub server. Do not change those files: if a fixture is missing, build it in the test class. Build a real `VulnerabilityCaseService` over a `VulnerabilityCaseRepository` on `tmp_path`, with the advisory repository pointed at the same stand-in.

One `TestVulnerabilityCaseOpening` class covers:
- a security report with a GHSA id opens exactly one REPORTED case for that advisory, with `changed_by` None;
- no request reaches the stand-in's `/issues` paths (acceptance criterion 1);
- the same submission resumed does not open a second case;
- an empty `ghsa_id` opens no case and logs a WARNING;
- a case repository that cannot be written (a path that is a folder) logs an ERROR, and the submission is still received;
- without `cases`, the behaviour is unchanged.

Specifications applied:
- BR-F25-12 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md.
- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md: the trigger and the preconditions.
- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md: the lifecycle, [*] to Reported.
- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md.

Interface (the tests and the code meet on it): `erp_devops.service.request.request_service.RequestService` (existing).

1. Its constructor gains one keyword argument, after `vulnerabilities` and before `logger`: `def __init__(self, intake: IntakeConfig, github: GithubAppConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, cases: Optional[VulnerabilityCaseService] = None, logger: Optional[Logger] = None) -> None`. It is stored as `self.cases`.

2. In `_file_advisory`, once the advisory is filed and the record stored with its `advisory_id`:
- when `self.cases` is set and `advisory.ghsa_id` is not empty, it awaits `self.cases.create(VulnerabilityCaseOpening(advisory=advisory.ghsa_id, reported_at=datetime.now(UTC)))`;
- an empty `ghsa_id` opens no case and logs a WARNING;
- an `SEVulnerabilityCaseError`, an `SEVulnerabilityStorageError`, an `SEJsonLinesFileUnreadableError` or an `SEJsonLinesFileUnwritableError` raised by the opening is logged at ERROR with its type name only. It does not fail the submission, which stays received, and a maintainer opens the case from S-F25-L12's New action.

3. A submission already filed is not filed again, so no second case is opened. A security report never creates a public issue (unchanged).

4. `VulnerabilityCaseService.create(payload: VulnerabilityCaseOpening) -> VulnerabilityCaseDetail` is idempotent per advisory, as task K08's interface fixes it. `VulnerabilityCaseOpening(advisory: str, reported_at: datetime)` is in `erp_devops.models.vulnerabilities.changes.vulnerability_case_opening`.

### <a id="k11"></a>K11: Tests: /v1/vulnerability-cases and /v1/vulnerability-alerts API, rights and problems

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K25](#k25) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/api/v1/vulnerabilities/conftest.py`
- `backend/devops/tests/api/v1/vulnerabilities/helpers.py`
- `backend/devops/tests/api/v1/vulnerabilities/test_vulnerability_case_reads.py`
- `backend/devops/tests/api/v1/vulnerabilities/test_vulnerability_case_actions.py`
- `backend/devops/tests/api/v1/vulnerabilities/test_vulnerability_alerts.py`
- `backend/devops/tests/api/v1/vulnerabilities/test_rights.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the files; `uv run --package devops pytest backend/devops/tests/api/v1/vulnerabilities -n 2` collects every file and fails only because the router, the handler mappings or the services do not exist yet.

**Brief:**

Write the pytest tests first for the HTTP API of the vulnerability cases. Mount `VulnerabilityCasesRouter(...).router` on a bare `FastAPI()`, with `OperationProblemHandler(<catalogue path>, logger).register(app)`, and serve it through `httpx.AsyncClient(transport=ASGITransport(app))` or `TestClient`, as `backend/devops/tests/api/v1/budgets/` does: read its `conftest.py` and tests first.

The set-up is real:
- the services are built by `VulnerabilityServices` over `tmp_path` with a fixed clock;
- GitHub is the stand-in server of `backend/devops/tests/support/stand_in/`;
- the catalogue is `backend/devops/conf/catalogs/error_codes.yaml`;
- there are no mocks.

Cover:
- **Reads:** the paging (`limit` 50 at most, `next_cursor`), the views and filters, and the facets including `disclosed_month`. The detail with its deadlines answers 2026-11-13T09:00Z and 2026-11-15T09:00Z for a case confirmed and exploited at 2026-11-12T09:00Z.
- **Actions:** each action with its status code and body. Disclosure before the fix answers 409 (acceptance criterion 4). Closing PATCHes the advisory on the stand-in (criterion 5). A fix without `failing_test` answers 422 (criterion 8). A report on a non-exploited case answers 409 (criterion 7). An unknown advisory answers 404. A GitHub 503 three times answers 503.
- **Alerts:** the page, newest first.
- **Rights:**
  - the maintainer reads and acts;
  - the hosting engineer reads, and every write answers 403 (S-F25-22 read-only);
  - the owner and a missing role answer 403 on every route, because a case is seen by maintainers and hosting engineers only;
  - no route creates an issue on the stand-in (criterion 1).

Every error body is problem+json and quotes no exception message.

Specifications applied:
- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md: the permissions 'maintainers and hosting engineers only', and the API exposure.
- S-F25-22 docs/specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md: the actions and the read-only state.
- S-F25-L12 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l12-vulnerability-cases.md: the columns, facets and views, with paging on the server.
- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md.
- BR-F25-12 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md.
- BR-F25-08 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md.
- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md.
- Security docs/specs/05-non-functional/security.md.
- Performance docs/specs/05-non-functional/performance.md.

Interface (the tests and the code meet on it): `erp_devops.api.v1.vulnerabilities.vulnerability_cases_router.VulnerabilityCasesRouter`, a class router like `BudgetsRouter`.
- ClassVars: `READERS: ClassVar[Tuple[str, ...]] = (RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER)` and `WRITERS: ClassVar[Tuple[str, ...]] = (RoleGuard.MAINTAINER,)`. `RoleGuard` comes from `erp_devops.api.role_guard`: the header `X-SimpleERP-Role`, with 'maintainer', 'hosting_engineer' and 'owner'.
- `def __init__(self, cases: VulnerabilityCaseService, alerts: VulnerabilityAlertService, logger: Optional[Logger] = None) -> None`.
- `@property def router(self) -> APIRouter` returns `APIRouter(tags=['Vulnerability cases'])`. Each route has a `Depends(RoleGuard(...))`, so a missing or other role answers 403. The routes:
  - `GET /v1/vulnerability-cases` (READERS), with the query `Annotated[VulnerabilityCaseFilter, Query()]`. Answers 200 with `ListPage` JSON (`items`, `next_cursor`, `total`, `facets`).
  - `POST /v1/vulnerability-cases` (WRITERS), with the body `{advisory, reported_at}`. Answers 201 with `VulnerabilityCaseDetail` JSON.
  - `GET /v1/vulnerability-cases/{advisory}` (READERS). Answers 200 with the detail, or 404.
  - `PATCH /v1/vulnerability-cases/{advisory}` (WRITERS), with the body `{severity, exploited}`, calling `assess`. Answers 200 with the detail.
  - `POST /v1/vulnerability-cases/{advisory}/confirm` (WRITERS), with the body `{severity, exploited}`. Answers 200.
  - `POST /v1/vulnerability-cases/{advisory}/close` (WRITERS), with the body `{reason}`. Answers 200.
  - `POST /v1/vulnerability-cases/{advisory}/reports/{kind}` (WRITERS), where `kind` is 'early-warning', 'notification' or 'final-report' (`VulnerabilityReportKind`). Answers 200.
  - `POST /v1/vulnerability-cases/{advisory}/fix` (WRITERS), with the body `{release, released_at, failing_test}`. Answers 200.
  - `POST /v1/vulnerability-cases/{advisory}/disclose` (WRITERS). Answers 200.
  - `GET /v1/vulnerability-alerts` (READERS), with the query `Annotated[PageFilter, Query()]`. Answers 200 with `ListPage` JSON.
- The detail JSON is `VulnerabilityCaseDetail.model_dump(mode='json')`: `{case: {advisory, state, severity, exploited, reported_at, confirmed_at, exploited_at, closed_at, closure_reason, fix, fix_released_at, failing_test, early_warning_sent_at, notification_sent_at, final_report_sent_at, disclosed_at, changed_at, changed_by}, deadlines: [{kind, due, done_at, status}], history: [case, ...], actions: [...]}`.
- Each body is read as `Dict[str, JsonValue]` and validated with `Model.model_validate`, so that the model's own `SE` exception reaches the handler, as `BudgetsRouter.amount_of` does.
- The caller's role is `ActorRole(request.headers[RoleGuard.HEADER])`, passed as `by`.

`erp_devops.api.exception_handlers.operation_problem_handler.OperationProblemHandler` extends its maps. Each status uses `ProblemHandler.REQUEST_CODE`, and each subclass is listed explicitly if the handler matches exact types.
- `ANSWERS` adds:
  - `SEVulnerabilityCaseNotFoundError`: 404;
  - `SEVulnerabilityCaseTransitionRefusedError`, `SEVulnerabilityCaseDisclosureBeforeFixError` and `SEVulnerabilityCaseReportRefusedError`: 409;
  - `SEVulnerabilityCaseAdvisoryRefusedError`: 502;
  - `SEVulnerabilityCaseAdvisoryNotAnsweringError`: 503.
- `INVALID_REQUESTS` (422) adds `SEInvalidVulnerabilityCaseOpeningException`, `SEInvalidVulnerabilityAssessmentException`, `SEInvalidVulnerabilityClosureException`, `SEInvalidVulnerabilityFixException` and `SEInvalidVulnerabilityCaseFilterException`, from `erp_devops.models.vulnerabilities.changes.exceptions`.

The tests build the services with `VulnerabilityServices(store, config, github, secrets_dir, logger)` of `erp_devops.service.vulnerabilities.vulnerability_services`, whose `case_service` and `alert_service` attributes they pass to the router. The clock is set by giving `case_service.clock` and `alert_service.clock` a fixed callable after construction.

### <a id="k12"></a>K12: Tests: application wiring of the vulnerability cases and the alert job lifespan

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K26](#k26) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/api/test_app_lifespan.py`
- `backend/devops/tests/api/test_app_factory.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on both files; `uv run --package devops pytest backend/devops/tests/api/test_app_factory.py backend/devops/tests/api/test_app_lifespan.py -n 2` fails only on the new tests, because the wiring does not exist yet, and every test that passed before still passes.

**Brief:**

Extend the existing tests of the application factory and the lifespan for the vulnerability cases. Read both files first and keep every existing test.

**In `test_app_factory.py`:**
- `AppFactory(DevopsConfig(...)).build()` serves `GET /v1/vulnerability-cases` and `GET /v1/vulnerability-alerts`, which answer 200 for a maintainer with a store under `tmp_path`.
- `app.state.vulnerability_case_service` and `app.state.vulnerability_alert_service` are set.
- The OpenAPI tags hold 'Vulnerability cases'.
- The request service received the case service: `app.state.request_service.cases is app.state.vulnerability_case_service`.

**In `test_app_lifespan.py`:**
- With an `alert_job` built by `VulnerabilityAlertJobFactory` over real repositories on `tmp_path` with `interval_s` 0.05, entering the lifespan initialises the job and runs it, so `checks_count` reaches at least 1.
- Leaving the lifespan closes the job and awaits its task, even when the body raises.
- Without a job, the behaviour is unchanged.

Use no mocks. `tests/api/openapi_before.json` is regenerated by the implementer, not here.

Specifications applied:
- D438 docs/specs/06-decisions/technical/d438-repository-layout.md.
- D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md.
- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md, E2: the job that alerts runs beside the service.
- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md.
- AGENT.md 'Layout': a job beside the service is an AsyncRunnable that the lifespan initialises and closes.

Interface (the tests and the code meet on it): 1. `erp_devops.api.app_lifespan.AppLifespan`.
- `def __init__(self, logger: Optional[Logger] = None, mcp_server: Optional[CopyMcpServer] = None, alert_job: Optional[AsyncRunnable] = None) -> None`, where `AsyncRunnable` comes from `erp_devops.lifecycle.runnables.async_runnable`.
- In `__call__(application)`, when `alert_job` is set:
  - it awaits `alert_job.initialize()` and starts `alert_job.run()` as an `asyncio` task before it yields;
  - when the lifespan ends, even after a failure, it awaits `alert_job.close()`, then the task, and logs a task failure at ERROR.
- The MCP session manager stays as it is.

2. `erp_devops.api.app_factory.AppFactory.build()`:
- builds `VulnerabilityServices(self.config.store, self.config.vulnerabilities, self.config.github, intake.secrets_dir, self.logger)`;
- passes `cases=vulnerabilities.case_service` to `RequestService`;
- sets `application.state.vulnerability_case_service` and `application.state.vulnerability_alert_service`;
- includes `VulnerabilityCasesRouter(vulnerabilities.case_service, vulnerabilities.alert_service, self.logger).router`;
- gives `AppLifespan` the job `vulnerabilities.alert_job_factory.create()`.
- `TAGS` gains `{'name': 'Vulnerability cases', 'description': 'The vulnerability cases under the CRA and their deadline alerts (E-F25-12).'}`.

3. `DevopsConfig.vulnerabilities` is a `VulnerabilitiesConfig` (`disclosure_delay_d`, `alert_lead_h`, `alert_check_interval_s`).

4. `VulnerabilityAlertJobFactory(alerts: VulnerabilityAlertService, interval_s: float, logger=None).create() -> VulnerabilityAlertJob`, whose `checks_count: int` is read after a run.

### <a id="k13"></a>K13: Playwright tests: S-F25-22 Vulnerability case and S-F25-L12 Vulnerability cases, every state

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K28](#k28), [K30](#k30), [K31](#k31), [K32](#k32) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/fixtures/vulnerabilityApi.ts`
- `frontend/devops/e2e/lists/vulnerability-cases.e2e.ts`
- `frontend/devops/e2e/vulnerabilities/vulnerability-case.e2e.ts`

**Done when:** `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass on the three files; `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts --list e2e/lists/vulnerability-cases.e2e.ts e2e/vulnerabilities/vulnerability-case.e2e.ts` lists one test per state above; running them fails only because the routes, views or locale keys do not exist yet.

**Brief:**

Write the Playwright tests first (TKT-21) for the two screens of the ticket, in the devops console, run against the real images of `compose.e2e.yaml`.

Read these first, and follow them: `frontend/devops/e2e/lists/triages.e2e.ts` and `frontend/devops/e2e/fixtures/triageListApi.ts` (the list pattern, with the API stood in by `page.route`), `frontend/devops/e2e/intake/triage-board.e2e.ts`, `frontend/devops/e2e/fixtures/test.ts` (how a test sets the caller's role) and `frontend/devops/e2e/fixtures/texts.ts`. Use `textOf(<key>)` for every text, with the locale keys of the interface. Do not change the fixtures other tickets own.

**Write `e2e/fixtures/vulnerabilityApi.ts`.** It exports `buildVulnerabilityCaseRows(count?: number)`, `buildVulnerabilityCaseDetail(overrides?)`, `standInVulnerabilityCases(page, options: { rows?, gate?: Promise<void>, fail?: boolean })` and `standInVulnerabilityCase(page, options: { detail?, gate?, fail?, onAction? })`. They answer the wire shapes of the interface and record the requests they receive.

**One test per screen state.**
- S-F25-22, from its screen page and the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-22-vulnerability-case-{empty-desktop,loading-desktop,read-only-desktop,offline-phone}.html`:
  - Normal: the case with its deadlines: early warning due, notification due, fix released, final report due, and Publish advisory.
  - Empty: an unknown advisory shows the empty state, because a case opens from a report.
  - Loading: the frame and the title at once, with placeholder rows that are `aria-busy`.
  - Error: a deadline near or passed shows in red with its text.
  - Read-only: a hosting engineer sees every action disabled.
  - Offline: the banner shows, the content stays visible, every action is disabled, and no request is sent.
  - One test per entity state badge: Reported, Confirmed, Closed and Fixed.
  - Publish advisory before the fix is not offered, and the 409 answer is shown (acceptance criterion 4).
- S-F25-L12, from its screen page:
  - Loading: the KPI strip, the facets and the table as placeholders.
  - Listed: the first 50 rows, the columns, the KPI count and new this month, the facet counts, and a request with `limit=50`.
  - Filtered: the chip with its remove button, the result count, and the filter sent.
  - No result: 'Nothing matches these filters' with Clear filters.
  - Empty: the empty state, with New for a maintainer.
  - Selected: the bulk bar with Export.
  - Error: the query failed, with Retry.
  - Open > goes to `/vulnerability-cases/<advisory>`.

Specifications applied:
- S-F25-22 docs/specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md.
- S-F25-L12 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l12-vulnerability-cases.md.
- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md.
- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md.
- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md.
- Performance docs/specs/05-non-functional/performance.md.

This is acceptance criterion 9 of the ticket.

Interface (the tests and the code meet on it): Front end `frontend/devops`, the closed DevOps console.

**Wire API of the devops service** (snake_case JSON; errors are problem+json: 403 for a role not allowed, 404 for an unknown advisory, 409 for a refused transition, 422 for an invalid body, 502 or 503 when GitHub fails):
- `GET /v1/vulnerability-cases?view&state&severity&exploited&cursor&limit`:
  - `view` is 'all', 'open' or 'recently-changed', and `limit` is 50 at most;
  - answers `{items: [{advisory, state, severity|null, exploited, notification_due|null, notification_sent_at|null, fix|null, disclosed_at|null, changed_at, attention}], next_cursor|null, total, facets: {state: {...}, severity: {...}, exploited: {'true': n, 'false': n}, disclosed_month: {'YYYY-MM': n}}}`.
- `POST /v1/vulnerability-cases` with `{advisory, reported_at}`: answers 201 with the detail.
- `GET /v1/vulnerability-cases/{advisory}` answers the detail: `{case: {advisory, state, severity|null, exploited, reported_at, confirmed_at, exploited_at, closed_at, closure_reason, fix, fix_released_at, failing_test, early_warning_sent_at, notification_sent_at, final_report_sent_at, disclosed_at, changed_at, changed_by|null}, deadlines: [{kind, due, done_at|null, status}], history: [case, ...], actions: [action, ...]}`.
- `PATCH /v1/vulnerability-cases/{advisory}` with `{severity, exploited}`.
- `POST /v1/vulnerability-cases/{advisory}/confirm` with `{severity, exploited}`.
- `POST .../close` with `{reason}`.
- `POST .../reports/{early-warning|notification|final-report}`.
- `POST .../fix` with `{release, released_at, failing_test}`.
- `POST .../disclose`.
- Each change answers the detail.

**Values:**
- state: 'reported', 'confirmed', 'closed', 'fixed', 'disclosed';
- severity: 'critical', 'high', 'medium', 'low';
- deadline kind: 'early-warning', 'notification', 'final-report', 'disclosure';
- deadline status: 'pending', 'near', 'passed', 'done';
- actions: 'assess', 'confirm', 'close', 'send-early-warning', 'send-notification', 'send-final-report', 'fix', 'disclose'.

**1. `src/api/types/vulnerabilities.ts`** exports:
- The string unions `VulnerabilityCaseState`, `VulnerabilitySeverity`, `VulnerabilityDeadlineKind`, `VulnerabilityDeadlineStatus`, `VulnerabilityReportKind` ('early-warning' | 'notification' | 'final-report'), `VulnerabilityCaseAction` and `VulnerabilityCaseView` ('all' | 'open' | 'recently-changed').
- `interface VulnerabilityCase`, the camelCase fields of `case`: `advisory`, `state`, `severity: VulnerabilitySeverity | null`, `exploited: boolean`, `reportedAt: string`, `confirmedAt`, `exploitedAt`, `closedAt`, `closureReason`, `fix`, `fixReleasedAt`, `failingTest`, `earlyWarningSentAt`, `notificationSentAt`, `finalReportSentAt` and `disclosedAt` (each `string | null`), `changedAt: string`, `changedBy: string | null`.
- `interface VulnerabilityDeadline { kind; due: string; doneAt: string | null; status }`.
- `interface VulnerabilityCaseDetail { case: VulnerabilityCase; deadlines: VulnerabilityDeadline[]; history: VulnerabilityCase[]; actions: VulnerabilityCaseAction[] }`.
- `interface VulnerabilityCaseRow { advisory; state; severity: ... | null; exploited: boolean; notificationDue: string | null; notificationSentAt: string | null; fix: string | null; disclosedAt: string | null; changedAt: string; attention: boolean }`.
- `interface VulnerabilityCasePage { items: VulnerabilityCaseRow[]; total: number; facets: Record<string, Record<string, number>>; nextCursor: string | null }`.
- `interface VulnerabilityCaseQuery { view?; state?; severity?; exploited?: boolean; cursor?: string; limit?: number }`.
- `interface VulnerabilityAssessment { severity: VulnerabilitySeverity; exploited: boolean }`.
- `interface VulnerabilityFix { release: string; releasedAt: string; failingTest: string }`.
- `interface VulnerabilitiesClientOptions { baseUrl?: string; fetch?: typeof fetch }`.
- The snake_case wire types.

**2. `src/api/vulnerabilitiesClient.ts`** exports `interface VulnerabilitiesClient` and `function createVulnerabilitiesClient(options?: VulnerabilitiesClientOptions): VulnerabilitiesClient`.
- The client's methods:
  - `listCases(query: VulnerabilityCaseQuery): Promise<VulnerabilityCasePage>` sends limit 50 by default.
  - `getCase(advisory: string): Promise<VulnerabilityCaseDetail>`.
  - `openCase(advisory: string, reportedAt: string): Promise<VulnerabilityCaseDetail>`.
  - `assess(advisory: string, assessment: VulnerabilityAssessment)`, `confirm(advisory: string, assessment: VulnerabilityAssessment)`, `close(advisory: string, reason: string)`, `sendReport(advisory: string, kind: VulnerabilityReportKind)`, `fix(advisory: string, fix: VulnerabilityFix)` and `disclose(advisory: string)`, each returning `Promise<VulnerabilityCaseDetail>`.
- It retries once on a network failure or a 5xx, never on a 4xx, then rejects with `toApiError` of `@simpleerp/api-client`, as `src/api/triagesClient.ts` does. Advisories are encoded with `encodeURIComponent`.

**3. `src/stores/vulnerabilityCaseList.ts`** exports `useVulnerabilityCaseListStore = defineStore('vulnerabilityCaseList', ...)`.
- State: `client: VulnerabilitiesClient | null`, `rows: VulnerabilityCaseRow[]`, `total: number`, `facets`, `nextCursor: string | null`, `view: VulnerabilityCaseView` (default 'all'), `filters: { state?; severity?; exploited?: boolean }`, `status: 'idle' | 'loading' | 'ready' | 'error'`, `selected: string[]`.
- Actions: `init(client)`, `load(): Promise<void>` (the first page), `loadMore(): Promise<void>`, `setView(view)`, `setFilter(name: 'state' | 'severity' | 'exploited', value)`, `clearFilters()`, `toggleSelected(advisory)`, and `newThisMonth(now: Date): number`, which reads `facets.disclosed_month` for the month of `now`.
- It builds `createVulnerabilitiesClient()` when `init` was not called.

**4. `src/stores/vulnerabilityCase.ts`** exports `useVulnerabilityCaseStore = defineStore('vulnerabilityCase', ...)`.
- State: `client`, `detail: VulnerabilityCaseDetail | null`, `status: 'idle' | 'loading' | 'ready' | 'notFound' | 'error'`, `saving: boolean`, `actionError: unknown | null`.
- Actions: `init(client)`, `load(advisory)`, `assess(assessment)`, `confirm(assessment)`, `close(reason)`, `sendReport(kind)`, `fix(fix)` and `disclose()`.
- Each acts on `detail.case.advisory` and replaces `detail` with the answer. On failure it sets `actionError` and leaves `detail` unchanged, so what was typed stays on the screen.

**5. Routes** go in `src/views/lists/listRoutes.ts`, never in `src/router/routes.ts`:
- `{ path: '/vulnerability-cases', name: 'vulnerability-cases', component: VulnerabilityCasesListView, meta: { titleKey: 'vulnerabilities.list.title', roles: ['maintainer', 'hosting_engineer'] } }`;
- `{ path: '/vulnerability-cases/:advisory', name: 'vulnerability-case', component: VulnerabilityCaseView, meta: { titleKey: 'vulnerabilities.case.title', roles: ['maintainer', 'hosting_engineer'] } }`.
- The views are lazily imported from `src/views/lists/VulnerabilityCasesListView.vue` and `src/views/vulnerabilities/VulnerabilityCaseView.vue`.

**6. Landmarks.**
- The list, as on S-F25-L11:
  - `region` 'KPI strip' and `region` 'Facets', each `aria-busy='true'` while loading;
  - a `table` that is `aria-busy` while loading, with column headers from `vulnerabilities.list.column.*`;
  - a `status` holding `vulnerabilities.list.resultCount`;
  - a link 'vulnerabilities.list.open' on each row;
  - facet checkboxes labelled with the value text and its count;
  - chips with a remove button;
  - a bulk bar when rows are selected, with the button 'vulnerabilities.list.export' (a CSV of the selected rows, made in the browser);
  - the button 'vulnerabilities.list.new' for a maintainer only;
  - the error state with 'vulnerabilities.list.retry'.
- The case view:
  - `h1` 'vulnerabilities.case.title';
  - the severity and exploited fields;
  - a `region` named 'vulnerabilities.case.deadlines', with one row per deadline: its label, 'vulnerabilities.case.due', 'vulnerabilities.case.sent' when done, and its status text. A row that is near or passed is styled as danger and carries the text 'vulnerabilities.case.status.near' or '...passed';
  - the fix row;
  - a state badge with 'vulnerabilities.state.&lt;state>';
  - the history as a timeline under 'vulnerabilities.case.history';
  - buttons named with 'vulnerabilities.case.action.*', shown when the detail's `actions` hold them, and disabled for a hosting engineer, who also sees 'vulnerabilities.case.readOnly';
  - offline: the existing `OfflineBanner` (`src/components/states/`, through `useConnection`) shows, and every button is disabled;
  - loading: the frame and title at once, `PlaceholderRows` that are `aria-busy`, and `LoadProgress` after 1 s;
  - the empty state 'vulnerabilities.case.empty' for a 404.

**7. Locale files** `src/locales/en/vulnerabilities.json` and `src/locales/fr/vulnerabilities.json` hold the same keys, under one top key `vulnerabilities`:
- `list.title`, `list.view.all`, `list.view.open`, `list.view.recentlyChanged`;
- `list.column.advisory`, `.state`, `.notification`, `.fix`, `.disclosed`, `.severity`, `.exploited`;
- `list.kpi.count`, `list.kpi.newThisMonth`;
- `list.facet.state`, `.severity`, `.exploited`;
- `list.resultCount` ('{count} of {total} results'), `list.noResult` ('Nothing matches these filters'), `list.clearFilters`, `list.empty`, `list.new`, `list.export`, `list.error`, `list.retry`, `list.open` ('Open');
- `state.reported`, `.confirmed`, `.closed`, `.fixed`, `.disclosed`;
- `severity.critical`, `.high`, `.medium`, `.low`;
- `exploited.yes`, `exploited.no`;
- `case.title` ('Vulnerability case (private)'), `case.severity`, `case.exploited`, `case.deadlines`;
- `case.deadline.earlyWarning`, `.notification`, `.finalReport`, `.disclosure`;
- `case.due` ('due {date}'), `case.sent` ('sent {date}');
- `case.status.pending`, `.near`, `.passed`, `.done`;
- `case.fix`, `case.fixReleased` ('{release} released {date}'), `case.release`, `case.releasedAt`, `case.failingTest`, `case.closureReason`;
- `case.action.assess`, `.confirm`, `.close`, `.sendEarlyWarning`, `.sendNotification`, `.sendFinalReport`, `.fix`, `.disclose` ('Publish advisory');
- `case.afterFix` ('(after the fix)'), `case.history`, `case.readOnly`, `case.empty`, `case.loading`, `case.error`, `case.refused`.

### <a id="k14"></a>K14: Vitest tests: vulnerabilities client and stores

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K27](#k27), [K29](#k29) |

**Files** (only this task may change them in its wave):

- `frontend/devops/tests/api/vulnerabilitiesClient.test.ts`
- `frontend/devops/tests/stores/vulnerabilityCaseList.test.ts`
- `frontend/devops/tests/stores/vulnerabilityCase.test.ts`

**Done when:** `pnpm --filter ./frontend/devops run lint` passes on the three files; `pnpm --filter ./frontend/devops exec vitest run tests/api/vulnerabilitiesClient.test.ts tests/stores/vulnerabilityCaseList.test.ts tests/stores/vulnerabilityCase.test.ts` fails only because the client, the types or the stores do not exist yet.

**Brief:**

Write the Vitest tests first for the vulnerabilities API client and its two Pinia stores, in the devops console. Read these first and follow their style: `frontend/devops/tests/api/triages/triagesClient.test.ts` with `frontend/devops/tests/api/shared/standInDevops.ts`, and `frontend/devops/tests/stores/triageList/triageList.test.ts`. Pass a stand-in `fetch` through the client options rather than a mock library.

**Client tests:**
- each path and method, with the advisory encoded;
- the snake_case to camelCase mapping of the page and the detail;
- `limit` 50 by default;
- one retry on a network failure or a 5xx, and none on a 4xx;
- the `toApiError` rejection.

**List store tests:**
- `load` and `loadMore` with the cursor;
- `setView` and `setFilter` reload with the right query, and `clearFilters` resets them;
- `newThisMonth` reads `disclosed_month`;
- the `status` moves to 'error' on failure.

**Case store tests:**
- `load` gives 'ready', or 'notFound' on a 404;
- each action calls its client method and replaces `detail`;
- a refused action (409) keeps `detail` and sets `actionError`.

Specifications applied:
- S-F25-22 docs/specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md.
- S-F25-L12 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l12-vulnerability-cases.md.
- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md: 'a service does not answer: retried first, what was typed stays on the screen'.
- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md.

Interface (the tests and the code meet on it): Front end `frontend/devops`, the closed DevOps console.

**Wire API of the devops service** (snake_case JSON; errors are problem+json: 403 for a role not allowed, 404 for an unknown advisory, 409 for a refused transition, 422 for an invalid body, 502 or 503 when GitHub fails):
- `GET /v1/vulnerability-cases?view&state&severity&exploited&cursor&limit`:
  - `view` is 'all', 'open' or 'recently-changed', and `limit` is 50 at most;
  - answers `{items: [{advisory, state, severity|null, exploited, notification_due|null, notification_sent_at|null, fix|null, disclosed_at|null, changed_at, attention}], next_cursor|null, total, facets: {state: {...}, severity: {...}, exploited: {'true': n, 'false': n}, disclosed_month: {'YYYY-MM': n}}}`.
- `POST /v1/vulnerability-cases` with `{advisory, reported_at}`: answers 201 with the detail.
- `GET /v1/vulnerability-cases/{advisory}` answers the detail: `{case: {advisory, state, severity|null, exploited, reported_at, confirmed_at, exploited_at, closed_at, closure_reason, fix, fix_released_at, failing_test, early_warning_sent_at, notification_sent_at, final_report_sent_at, disclosed_at, changed_at, changed_by|null}, deadlines: [{kind, due, done_at|null, status}], history: [case, ...], actions: [action, ...]}`.
- `PATCH /v1/vulnerability-cases/{advisory}` with `{severity, exploited}`.
- `POST /v1/vulnerability-cases/{advisory}/confirm` with `{severity, exploited}`.
- `POST .../close` with `{reason}`.
- `POST .../reports/{early-warning|notification|final-report}`.
- `POST .../fix` with `{release, released_at, failing_test}`.
- `POST .../disclose`.
- Each change answers the detail.

**Values:**
- state: 'reported', 'confirmed', 'closed', 'fixed', 'disclosed';
- severity: 'critical', 'high', 'medium', 'low';
- deadline kind: 'early-warning', 'notification', 'final-report', 'disclosure';
- deadline status: 'pending', 'near', 'passed', 'done';
- actions: 'assess', 'confirm', 'close', 'send-early-warning', 'send-notification', 'send-final-report', 'fix', 'disclose'.

**1. `src/api/types/vulnerabilities.ts`** exports:
- The string unions `VulnerabilityCaseState`, `VulnerabilitySeverity`, `VulnerabilityDeadlineKind`, `VulnerabilityDeadlineStatus`, `VulnerabilityReportKind` ('early-warning' | 'notification' | 'final-report'), `VulnerabilityCaseAction` and `VulnerabilityCaseView` ('all' | 'open' | 'recently-changed').
- `interface VulnerabilityCase`, the camelCase fields of `case`: `advisory`, `state`, `severity: VulnerabilitySeverity | null`, `exploited: boolean`, `reportedAt: string`, `confirmedAt`, `exploitedAt`, `closedAt`, `closureReason`, `fix`, `fixReleasedAt`, `failingTest`, `earlyWarningSentAt`, `notificationSentAt`, `finalReportSentAt` and `disclosedAt` (each `string | null`), `changedAt: string`, `changedBy: string | null`.
- `interface VulnerabilityDeadline { kind; due: string; doneAt: string | null; status }`.
- `interface VulnerabilityCaseDetail { case: VulnerabilityCase; deadlines: VulnerabilityDeadline[]; history: VulnerabilityCase[]; actions: VulnerabilityCaseAction[] }`.
- `interface VulnerabilityCaseRow { advisory; state; severity: ... | null; exploited: boolean; notificationDue: string | null; notificationSentAt: string | null; fix: string | null; disclosedAt: string | null; changedAt: string; attention: boolean }`.
- `interface VulnerabilityCasePage { items: VulnerabilityCaseRow[]; total: number; facets: Record<string, Record<string, number>>; nextCursor: string | null }`.
- `interface VulnerabilityCaseQuery { view?; state?; severity?; exploited?: boolean; cursor?: string; limit?: number }`.
- `interface VulnerabilityAssessment { severity: VulnerabilitySeverity; exploited: boolean }`.
- `interface VulnerabilityFix { release: string; releasedAt: string; failingTest: string }`.
- `interface VulnerabilitiesClientOptions { baseUrl?: string; fetch?: typeof fetch }`.
- The snake_case wire types.

**2. `src/api/vulnerabilitiesClient.ts`** exports `interface VulnerabilitiesClient` and `function createVulnerabilitiesClient(options?: VulnerabilitiesClientOptions): VulnerabilitiesClient`.
- The client's methods:
  - `listCases(query: VulnerabilityCaseQuery): Promise<VulnerabilityCasePage>` sends limit 50 by default.
  - `getCase(advisory: string): Promise<VulnerabilityCaseDetail>`.
  - `openCase(advisory: string, reportedAt: string): Promise<VulnerabilityCaseDetail>`.
  - `assess(advisory: string, assessment: VulnerabilityAssessment)`, `confirm(advisory: string, assessment: VulnerabilityAssessment)`, `close(advisory: string, reason: string)`, `sendReport(advisory: string, kind: VulnerabilityReportKind)`, `fix(advisory: string, fix: VulnerabilityFix)` and `disclose(advisory: string)`, each returning `Promise<VulnerabilityCaseDetail>`.
- It retries once on a network failure or a 5xx, never on a 4xx, then rejects with `toApiError` of `@simpleerp/api-client`, as `src/api/triagesClient.ts` does. Advisories are encoded with `encodeURIComponent`.

**3. `src/stores/vulnerabilityCaseList.ts`** exports `useVulnerabilityCaseListStore = defineStore('vulnerabilityCaseList', ...)`.
- State: `client: VulnerabilitiesClient | null`, `rows: VulnerabilityCaseRow[]`, `total: number`, `facets`, `nextCursor: string | null`, `view: VulnerabilityCaseView` (default 'all'), `filters: { state?; severity?; exploited?: boolean }`, `status: 'idle' | 'loading' | 'ready' | 'error'`, `selected: string[]`.
- Actions: `init(client)`, `load(): Promise<void>` (the first page), `loadMore(): Promise<void>`, `setView(view)`, `setFilter(name: 'state' | 'severity' | 'exploited', value)`, `clearFilters()`, `toggleSelected(advisory)`, and `newThisMonth(now: Date): number`, which reads `facets.disclosed_month` for the month of `now`.
- It builds `createVulnerabilitiesClient()` when `init` was not called.

**4. `src/stores/vulnerabilityCase.ts`** exports `useVulnerabilityCaseStore = defineStore('vulnerabilityCase', ...)`.
- State: `client`, `detail: VulnerabilityCaseDetail | null`, `status: 'idle' | 'loading' | 'ready' | 'notFound' | 'error'`, `saving: boolean`, `actionError: unknown | null`.
- Actions: `init(client)`, `load(advisory)`, `assess(assessment)`, `confirm(assessment)`, `close(reason)`, `sendReport(kind)`, `fix(fix)` and `disclose()`.
- Each acts on `detail.case.advisory` and replaces `detail` with the answer. On failure it sets `actionError` and leaves `detail` unchanged, so what was typed stays on the screen.

**5. Routes** go in `src/views/lists/listRoutes.ts`, never in `src/router/routes.ts`:
- `{ path: '/vulnerability-cases', name: 'vulnerability-cases', component: VulnerabilityCasesListView, meta: { titleKey: 'vulnerabilities.list.title', roles: ['maintainer', 'hosting_engineer'] } }`;
- `{ path: '/vulnerability-cases/:advisory', name: 'vulnerability-case', component: VulnerabilityCaseView, meta: { titleKey: 'vulnerabilities.case.title', roles: ['maintainer', 'hosting_engineer'] } }`.
- The views are lazily imported from `src/views/lists/VulnerabilityCasesListView.vue` and `src/views/vulnerabilities/VulnerabilityCaseView.vue`.

**6. Landmarks.**
- The list, as on S-F25-L11:
  - `region` 'KPI strip' and `region` 'Facets', each `aria-busy='true'` while loading;
  - a `table` that is `aria-busy` while loading, with column headers from `vulnerabilities.list.column.*`;
  - a `status` holding `vulnerabilities.list.resultCount`;
  - a link 'vulnerabilities.list.open' on each row;
  - facet checkboxes labelled with the value text and its count;
  - chips with a remove button;
  - a bulk bar when rows are selected, with the button 'vulnerabilities.list.export' (a CSV of the selected rows, made in the browser);
  - the button 'vulnerabilities.list.new' for a maintainer only;
  - the error state with 'vulnerabilities.list.retry'.
- The case view:
  - `h1` 'vulnerabilities.case.title';
  - the severity and exploited fields;
  - a `region` named 'vulnerabilities.case.deadlines', with one row per deadline: its label, 'vulnerabilities.case.due', 'vulnerabilities.case.sent' when done, and its status text. A row that is near or passed is styled as danger and carries the text 'vulnerabilities.case.status.near' or '...passed';
  - the fix row;
  - a state badge with 'vulnerabilities.state.&lt;state>';
  - the history as a timeline under 'vulnerabilities.case.history';
  - buttons named with 'vulnerabilities.case.action.*', shown when the detail's `actions` hold them, and disabled for a hosting engineer, who also sees 'vulnerabilities.case.readOnly';
  - offline: the existing `OfflineBanner` (`src/components/states/`, through `useConnection`) shows, and every button is disabled;
  - loading: the frame and title at once, `PlaceholderRows` that are `aria-busy`, and `LoadProgress` after 1 s;
  - the empty state 'vulnerabilities.case.empty' for a 404.

**7. Locale files** `src/locales/en/vulnerabilities.json` and `src/locales/fr/vulnerabilities.json` hold the same keys, under one top key `vulnerabilities`:
- `list.title`, `list.view.all`, `list.view.open`, `list.view.recentlyChanged`;
- `list.column.advisory`, `.state`, `.notification`, `.fix`, `.disclosed`, `.severity`, `.exploited`;
- `list.kpi.count`, `list.kpi.newThisMonth`;
- `list.facet.state`, `.severity`, `.exploited`;
- `list.resultCount` ('{count} of {total} results'), `list.noResult` ('Nothing matches these filters'), `list.clearFilters`, `list.empty`, `list.new`, `list.export`, `list.error`, `list.retry`, `list.open` ('Open');
- `state.reported`, `.confirmed`, `.closed`, `.fixed`, `.disclosed`;
- `severity.critical`, `.high`, `.medium`, `.low`;
- `exploited.yes`, `exploited.no`;
- `case.title` ('Vulnerability case (private)'), `case.severity`, `case.exploited`, `case.deadlines`;
- `case.deadline.earlyWarning`, `.notification`, `.finalReport`, `.disclosure`;
- `case.due` ('due {date}'), `case.sent` ('sent {date}');
- `case.status.pending`, `.near`, `.passed`, `.done`;
- `case.fix`, `case.fixReleased` ('{release} released {date}'), `case.release`, `case.releasedAt`, `case.failingTest`, `case.closureReason`;
- `case.action.assess`, `.confirm`, `.close`, `.sendEarlyWarning`, `.sendNotification`, `.sendFinalReport`, `.fix`, `.disclose` ('Publish advisory');
- `case.afterFix` ('(after the fix)'), `case.history`, `case.readOnly`, `case.empty`, `case.loading`, `case.error`, `case.refused`.

### <a id="k15"></a>K15: Models: vulnerability case lifecycle, deadline, alert, detail and enums

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01) | [K16](#k16), [K19](#k19), [K21](#k21), [K33](#k33) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/models/vulnerabilities/enums.py`
- `backend/devops/src/erp_devops/models/vulnerabilities/vulnerability_case.py`
- `backend/devops/src/erp_devops/models/vulnerabilities/vulnerability_deadline.py`
- `backend/devops/src/erp_devops/models/vulnerabilities/vulnerability_alert.py`
- `backend/devops/src/erp_devops/models/vulnerabilities/vulnerability_case_detail.py`
- `backend/devops/src/erp_devops/models/vulnerabilities/exceptions/__init__.py`
- `backend/devops/src/erp_devops/models/vulnerabilities/exceptions/vulnerability_case_exceptions.py`
- `backend/devops/src/erp_devops/models/vulnerabilities/exceptions/vulnerability_deadline_exceptions.py`
- `backend/devops/src/erp_devops/models/vulnerabilities/exceptions/vulnerability_alert_exceptions.py`
- `backend/devops/src/erp_devops/models/vulnerabilities/exceptions/vulnerability_case_detail_exceptions.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/models/vulnerabilities -n 2` passes (excluding `changes/`, which K16 makes pass); `uv run ruff check backend/devops` and `uv run ruff format --check` on the edited files pass; `uv run mypy backend/devops/src` passes; `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement the core models of the vulnerability case in the closed devops service's own `models/` package (D388: a closed service keeps its models), so that the tests of task K01 pass.

Rework T1.06's `VulnerabilityCase`. Its date fields `early_warning`, `notification`, `final_report` and `disclosed` become the dated report fields of the interface: the deadlines are computed by the service and never stored (E-F25-12 says 'computed'), and exact times are needed, because the deadlines run to the hour. Add the state, its rules and the version fields `changed_at` and `changed_by` (the audit of E-F25-12). Remove the exceptions of the removed fields from every import. Check with `rg` that nothing else in `backend/devops` still uses them: only `request_service.py` imports the vulnerabilities package, and not this model.

Follow AGENT.md 'Pydantic models', 'Exceptions', 'File shape' and 'Messages':
- a validator per field, named `validate_<field>`, with mode='before';
- None becomes the default;
- bool refused where a number is expected;
- strings stripped;
- a cross-field `model_validator(mode='after')`;
- `Invalid <field>: {value!r}.` messages;
- exceptions subclassing `Exception`;
- `enums.py` sorted by name;
- no logging;
- Google docstrings with `Attributes:`.

The folder `models/vulnerabilities` ends at exactly five Python files (`enums.py`, `vulnerability_case.py`, `vulnerability_deadline.py`, `vulnerability_alert.py`, `vulnerability_case_detail.py`), and `models/vulnerabilities/exceptions/` at four.

Specifications:
- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md.
- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md.
- BR-F25-08 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md.
- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md.
- D438 docs/specs/06-decisions/technical/d438-repository-layout.md.
- D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md.

Interface (the tests and the code meet on it): Package `erp_devops.models.vulnerabilities` (backend/devops/src/erp_devops/models/vulnerabilities/), closed devops service. Models only load and validate, and never log. Every exception subclasses `Exception` (not `ValueError`) and is imported from `erp_devops.models.vulnerabilities.exceptions`, whose `__init__.py` re-exports the grouped files with a sorted `__all__`.

1. `enums.py` (StrEnum, @unique, classes sorted by name):
- `VulnerabilityCaseAction`: ASSESS='assess', CONFIRM='confirm', CLOSE='close', SEND_EARLY_WARNING='send-early-warning', SEND_NOTIFICATION='send-notification', SEND_FINAL_REPORT='send-final-report', FIX='fix', DISCLOSE='disclose'.
- `VulnerabilityCaseState`: REPORTED='reported', CONFIRMED='confirmed', CLOSED='closed', FIXED='fixed', DISCLOSED='disclosed'.
- `VulnerabilityCaseView`: ALL='all', OPEN='open', RECENTLY_CHANGED='recently-changed'.
- `VulnerabilityDeadlineKind`: EARLY_WARNING='early-warning', NOTIFICATION='notification', FINAL_REPORT='final-report', DISCLOSURE='disclosure'.
- `VulnerabilityDeadlineStatus`: PENDING='pending', NEAR='near', PASSED='passed', DONE='done'.
- `VulnerabilityReportKind`: EARLY_WARNING='early-warning', NOTIFICATION='notification', FINAL_REPORT='final-report'.
- `VulnerabilitySeverity`: CRITICAL='critical', HIGH='high', MEDIUM='medium', LOW='low' (unchanged from T1.06).

2. `vulnerability_case.VulnerabilityCase(BaseModel)`, `ConfigDict(extra='forbid', validate_default=True, frozen=True)`.
- ClassVars: `FIX_PATTERN: ClassVar[str] = r'^\d+\.\d+\.\d+$'`, `CLOSURE_REASON_MAX: ClassVar[int] = 2000`, `FAILING_TEST_MAX: ClassVar[int] = 500`.
- Every datetime is timezone-aware: a `datetime` with tzinfo, or an ISO 8601 text with an offset. A naive one is refused with the field's exception.
- Fields, each with the exception it raises:
  - `advisory: str`, required, stripped, not empty: the GHSA id of the private advisory, and the key. Raises `SEVulnerabilityCaseInvalidAdvisory`.
  - `state: VulnerabilityCaseState = VulnerabilityCaseState.REPORTED`. Raises `SEVulnerabilityCaseInvalidState`.
  - `severity: Optional[VulnerabilitySeverity] = None`. Raises `SEVulnerabilityCaseInvalidSeverity`.
  - `exploited: bool = False`, bool only. Raises `SEVulnerabilityCaseInvalidExploited`.
  - `reported_at: datetime`, required. Raises `SEVulnerabilityCaseInvalidReportedAt`.
  - Eight `Optional[datetime] = None` fields, each with its own exception: `confirmed_at` raises `SEVulnerabilityCaseInvalidConfirmedAt`, `exploited_at` raises `SEVulnerabilityCaseInvalidExploitedAt`, `closed_at` raises `SEVulnerabilityCaseInvalidClosedAt`, `fix_released_at` raises `SEVulnerabilityCaseInvalidFixReleasedAt`, `early_warning_sent_at` raises `SEVulnerabilityCaseInvalidEarlyWarningSentAt`, `notification_sent_at` raises `SEVulnerabilityCaseInvalidNotificationSentAt`, `final_report_sent_at` raises `SEVulnerabilityCaseInvalidFinalReportSentAt`, and `disclosed_at` raises `SEVulnerabilityCaseInvalidDisclosedAt`.
  - `closure_reason: Optional[str] = None`, stripped, not empty, at most CLOSURE_REASON_MAX characters. Raises `SEVulnerabilityCaseInvalidClosureReason`.
  - `fix: Optional[str] = None`, stripped, matching FIX_PATTERN. Raises `SEVulnerabilityCaseInvalidFix`.
  - `failing_test: Optional[str] = None`, stripped, starting with 'https://', at most FAILING_TEST_MAX characters. Raises `SEVulnerabilityCaseInvalidFailingTest`.
  - `changed_at: datetime`, required: when this version was written. Raises `SEVulnerabilityCaseInvalidChangedAt`.
  - `changed_by: Optional[ActorRole] = None`, from `erp_devops.models.audit.enums`: who wrote this version, None when the intake opened the case. Raises `SEVulnerabilityCaseInvalidChangedBy`.
- Rules in `@model_validator(mode='after')`, each with its own exception:
  - `SEVulnerabilityCaseDeadlinesWithoutExploitation` (kept from T1.06): `exploited_at` or any `*_sent_at` is set while `exploited` is false.
  - `SEVulnerabilityCaseConfirmationMissing`: the state is CONFIRMED, FIXED or DISCLOSED without `confirmed_at` or without `severity`.
  - `SEVulnerabilityCaseClosureMissing`: the state is CLOSED without `closed_at` or without `closure_reason`.
  - `SEVulnerabilityCaseFixMissing`: the state is FIXED or DISCLOSED without `fix`, `fix_released_at` or `failing_test`.
  - `SEVulnerabilityCaseDisclosedWithoutFix` (kept from T1.06): `disclosed_at` is set while `fix` is None.
  - `SEVulnerabilityCaseFieldOutOfState`: one of these holds: `closed_at` or `closure_reason` is set outside CLOSED; `fix`, `fix_released_at` or `failing_test` is set in REPORTED, CONFIRMED or CLOSED; `disclosed_at` is set outside DISCLOSED; or the state is DISCLOSED without `disclosed_at`.
- Exceptions file `exceptions/vulnerability_case_exceptions.py`: the base `SEInvalidVulnerabilityCaseException` first, then the others sorted by name.
- Removed with their T1.06 date fields: `SEVulnerabilityCaseInvalidEarlyWarning`, `SEVulnerabilityCaseInvalidNotification`, `SEVulnerabilityCaseInvalidFinalReport` and `SEVulnerabilityCaseInvalidDisclosed`.

3. `vulnerability_deadline.VulnerabilityDeadline(BaseModel)`, frozen, extra forbid.
- Fields: `kind: VulnerabilityDeadlineKind`, `due: datetime` (aware), `done_at: Optional[datetime] = None` (aware), `status: VulnerabilityDeadlineStatus`.
- Rule: `status` is DONE if and only if `done_at` is set, else `SEVulnerabilityDeadlineStatusMismatch`.
- Exceptions file `exceptions/vulnerability_deadline_exceptions.py`: the base `SEInvalidVulnerabilityDeadlineException` first, then `SEVulnerabilityDeadlineInvalidDoneAt`, `SEVulnerabilityDeadlineInvalidDue`, `SEVulnerabilityDeadlineInvalidKind`, `SEVulnerabilityDeadlineInvalidStatus` and `SEVulnerabilityDeadlineStatusMismatch`.

4. `vulnerability_alert.VulnerabilityAlert(BaseModel)`, frozen, extra forbid.
- Fields: `advisory: str` (stripped, not empty), `kind: VulnerabilityDeadlineKind`, `status: VulnerabilityDeadlineStatus` (NEAR or PASSED only), `due: datetime` (aware), `raised_at: datetime` (aware).
- Exceptions file `exceptions/vulnerability_alert_exceptions.py`: the base `SEInvalidVulnerabilityAlertException` first, then `SEVulnerabilityAlertInvalidAdvisory`, `SEVulnerabilityAlertInvalidDue`, `SEVulnerabilityAlertInvalidKind`, `SEVulnerabilityAlertInvalidRaisedAt` and `SEVulnerabilityAlertInvalidStatus`.

5. `vulnerability_case_detail.VulnerabilityCaseDetail(BaseModel)`, frozen, extra forbid.
- Fields: `case: VulnerabilityCase`, `deadlines: List[VulnerabilityDeadline]` (default empty), `history: List[VulnerabilityCase]` (default empty: every stored version, oldest first), `actions: List[VulnerabilityCaseAction]` (default empty).
- Rule: a history entry whose `advisory` differs from `case.advisory` raises `SEVulnerabilityCaseDetailHistoryMismatch`.
- Exceptions file `exceptions/vulnerability_case_detail_exceptions.py`: the base `SEInvalidVulnerabilityCaseDetailException` first, then `SEVulnerabilityCaseDetailHistoryMismatch`, `SEVulnerabilityCaseDetailInvalidActions`, `SEVulnerabilityCaseDetailInvalidCase`, `SEVulnerabilityCaseDetailInvalidDeadlines` and `SEVulnerabilityCaseDetailInvalidHistory`.

For every field that has a default, `None` becomes that default.

### <a id="k17"></a>K17: Models: vulnerabilities configuration section and conf/app.yaml

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K03](#k03) | [K21](#k21), [K26](#k26), [K33](#k33) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/models/config/vulnerabilities/__init__.py`
- `backend/devops/src/erp_devops/models/config/vulnerabilities/vulnerabilities_config.py`
- `backend/devops/src/erp_devops/models/config/vulnerabilities/exceptions/__init__.py`
- `backend/devops/src/erp_devops/models/config/vulnerabilities/exceptions/vulnerabilities_config_exceptions.py`
- `backend/devops/src/erp_devops/models/devops_configs/devops_config.py`
- `backend/devops/src/erp_devops/models/config/exceptions/__init__.py`
- `backend/devops/src/erp_devops/models/devops_configs/exceptions/devops_config_exceptions.py`
- `backend/devops/conf/app.yaml`

**Done when:** `uv run --package devops pytest backend/devops/tests/models/config backend/devops/tests/conf -n 2` passes; `uv run ruff check backend/devops` and `uv run ruff format --check` on the edited files pass; `uv run mypy backend/devops/src` passes.

**Brief:**

Implement the `VulnerabilitiesConfig` section and add it to `DevopsConfig` and to `backend/devops/conf/app.yaml`, so that the tests of task K03 pass. Model it on `backend/devops/src/erp_devops/models/budgets_configs/budgets_config.py`.

In `conf/app.yaml`, write every default out, as AGENT.md 'Layout' asks. The 90-day disclosure delay comes from BR-F25-15. The lead time `alert_lead_h: 12` is a proposed value that the person confirms at plan approval: the model default stays None, as the ticket's assumption says.

Afterwards, run the configuration tests of `backend/devops/tests/conf/`, which check `conf/app.yaml`, and `backend/devops/tests/api/test_openapi.py`. If one fails only because of the new section, report it in `blocked_by`: do not change those tests.

Specifications:
- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md.
- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md, E2.
- D438 docs/specs/06-decisions/technical/d438-repository-layout.md.

Interface (the tests and the code meet on it): 1. `erp_devops.models.config.vulnerabilities.vulnerabilities_config.VulnerabilitiesConfig(BaseModel)`, `ConfigDict(extra='forbid', validate_default=True, frozen=True)`.
- ClassVars: `DISCLOSURE_DELAY_D_MIN: ClassVar[int] = 1`, `ALERT_LEAD_H_MIN: ClassVar[int] = 1`, `ALERT_CHECK_INTERVAL_S_MIN: ClassVar[int] = 1`.
- Fields (an int, never a bool, at least its MIN):
  - `disclosure_delay_d: int = 90`: the days after the report by which disclosure is due (BR-F25-15).
  - `alert_lead_h: Optional[int] = None`: how many hours before a deadline the maintainers are alerted. None means only passed deadlines are alerted.
  - `alert_check_interval_s: int = 300`: how often the alert job checks the deadlines.
- Exceptions, in `erp_devops.models.config.vulnerabilities.exceptions` (grouped file `vulnerabilities_config_exceptions.py`, base first, re-exported): `SEInvalidVulnerabilitiesConfigException`, `SEVulnerabilitiesConfigInvalidAlertCheckIntervalS`, `SEVulnerabilitiesConfigInvalidAlertLeadH`, `SEVulnerabilitiesConfigInvalidDisclosureDelayD`.

2. `erp_devops.models.config.devops_config.DevopsConfig` gains `vulnerabilities: VulnerabilitiesConfig = Field(default_factory=VulnerabilitiesConfig, ...)`.
- Its `validate_vulnerabilities` (mode='before') turns None into the default and accepts a mapping or a `VulnerabilitiesConfig`.
- Any other value raises `SEDevopsConfigInvalidVulnerabilities`, a subclass of `SEInvalidDevopsConfigException`, in `erp_devops.models.config.exceptions` (`devops_config_exceptions.py`, re-exported).

3. `backend/devops/conf/app.yaml` gains a section `vulnerabilities:` with `disclosure_delay_d: 90`, `alert_lead_h: 12` and `alert_check_interval_s: 300`.

### <a id="k18"></a>K18: Models: GitHub advisory state change

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K04](#k04) | [K20](#k20), [K33](#k33) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/models/github/advisories/enums.py`
- `backend/devops/src/erp_devops/models/github/advisories/github_advisory_change.py`
- `backend/devops/src/erp_devops/models/github/advisories/exceptions/__init__.py`
- `backend/devops/src/erp_devops/models/github/advisories/exceptions/github_advisory_change_exceptions.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/models/github -n 2` passes; `uv run ruff check backend/devops` and `uv run ruff format --check` on the edited files pass; `uv run mypy backend/devops/src` passes.

**Brief:**

Implement `GithubAdvisoryState` and `GithubAdvisoryChange`, the body that closes or publishes a private security advisory, so that the tests of task K04 pass. Follow the style of `github_advisory.py` next to it and AGENT.md 'Pydantic models' and 'Exceptions'. Keep the existing re-exports of the exceptions package, and add the new ones in sorted order.

Specifications:
- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md, E1.
- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md.
- BR-F25-12 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md.
- D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md.

Interface (the tests and the code meet on it): 1. `erp_devops.models.github.advisories.enums` (new `enums.py`): `GithubAdvisoryState(StrEnum)`, @unique, with CLOSED='closed' and PUBLISHED='published'.

2. `erp_devops.models.github.advisories.github_advisory_change.GithubAdvisoryChange(BaseModel)`, `ConfigDict(extra='forbid', frozen=True)`.
- Field: `state: GithubAdvisoryState`, required. It is one of the values, given as a member or its text, and its validator is mode='before'.
- Exceptions, in `erp_devops.models.github.advisories.exceptions`: the new grouped file `github_advisory_change_exceptions.py` with `SEInvalidGithubAdvisoryChangeException(Exception)` first, then `SEGithubAdvisoryChangeInvalidState`, both re-exported by the package's `__init__.py` with a sorted `__all__`.

### <a id="k27"></a>K27: Front end: vulnerabilities API client and types

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 2 | [K14](#k14) | [K29](#k29) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/api/vulnerabilitiesClient.ts`
- `frontend/devops/src/api/types/vulnerabilities.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/api/vulnerabilitiesClient.test.ts` passes; `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass.

**Brief:**

Implement the vulnerabilities API client and its types in the devops console, so that `tests/api/vulnerabilitiesClient.test.ts` of task K14 passes. Model it on `frontend/devops/src/api/triages/triagesClient.ts` and `src/api/types/triages.ts`: the same retry, the same `toApiError`, and the same way of sending the role headers the console already sends.

The client computes nothing: it maps the wire to camelCase. Deadlines and their statuses come from the service.

Specifications:
- S-F25-22 docs/specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md.
- S-F25-L12 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l12-vulnerability-cases.md.
- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md: 'retried first'.
- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md.

Interface (the tests and the code meet on it): Front end `frontend/devops`, the closed DevOps console.

**Wire API of the devops service** (snake_case JSON; errors are problem+json: 403 for a role not allowed, 404 for an unknown advisory, 409 for a refused transition, 422 for an invalid body, 502 or 503 when GitHub fails):
- `GET /v1/vulnerability-cases?view&state&severity&exploited&cursor&limit`:
  - `view` is 'all', 'open' or 'recently-changed', and `limit` is 50 at most;
  - answers `{items: [{advisory, state, severity|null, exploited, notification_due|null, notification_sent_at|null, fix|null, disclosed_at|null, changed_at, attention}], next_cursor|null, total, facets: {state: {...}, severity: {...}, exploited: {'true': n, 'false': n}, disclosed_month: {'YYYY-MM': n}}}`.
- `POST /v1/vulnerability-cases` with `{advisory, reported_at}`: answers 201 with the detail.
- `GET /v1/vulnerability-cases/{advisory}` answers the detail: `{case: {advisory, state, severity|null, exploited, reported_at, confirmed_at, exploited_at, closed_at, closure_reason, fix, fix_released_at, failing_test, early_warning_sent_at, notification_sent_at, final_report_sent_at, disclosed_at, changed_at, changed_by|null}, deadlines: [{kind, due, done_at|null, status}], history: [case, ...], actions: [action, ...]}`.
- `PATCH /v1/vulnerability-cases/{advisory}` with `{severity, exploited}`.
- `POST /v1/vulnerability-cases/{advisory}/confirm` with `{severity, exploited}`.
- `POST .../close` with `{reason}`.
- `POST .../reports/{early-warning|notification|final-report}`.
- `POST .../fix` with `{release, released_at, failing_test}`.
- `POST .../disclose`.
- Each change answers the detail.

**Values:**
- state: 'reported', 'confirmed', 'closed', 'fixed', 'disclosed';
- severity: 'critical', 'high', 'medium', 'low';
- deadline kind: 'early-warning', 'notification', 'final-report', 'disclosure';
- deadline status: 'pending', 'near', 'passed', 'done';
- actions: 'assess', 'confirm', 'close', 'send-early-warning', 'send-notification', 'send-final-report', 'fix', 'disclose'.

**1. `src/api/types/vulnerabilities.ts`** exports:
- The string unions `VulnerabilityCaseState`, `VulnerabilitySeverity`, `VulnerabilityDeadlineKind`, `VulnerabilityDeadlineStatus`, `VulnerabilityReportKind` ('early-warning' | 'notification' | 'final-report'), `VulnerabilityCaseAction` and `VulnerabilityCaseView` ('all' | 'open' | 'recently-changed').
- `interface VulnerabilityCase`, the camelCase fields of `case`: `advisory`, `state`, `severity: VulnerabilitySeverity | null`, `exploited: boolean`, `reportedAt: string`, `confirmedAt`, `exploitedAt`, `closedAt`, `closureReason`, `fix`, `fixReleasedAt`, `failingTest`, `earlyWarningSentAt`, `notificationSentAt`, `finalReportSentAt` and `disclosedAt` (each `string | null`), `changedAt: string`, `changedBy: string | null`.
- `interface VulnerabilityDeadline { kind; due: string; doneAt: string | null; status }`.
- `interface VulnerabilityCaseDetail { case: VulnerabilityCase; deadlines: VulnerabilityDeadline[]; history: VulnerabilityCase[]; actions: VulnerabilityCaseAction[] }`.
- `interface VulnerabilityCaseRow { advisory; state; severity: ... | null; exploited: boolean; notificationDue: string | null; notificationSentAt: string | null; fix: string | null; disclosedAt: string | null; changedAt: string; attention: boolean }`.
- `interface VulnerabilityCasePage { items: VulnerabilityCaseRow[]; total: number; facets: Record<string, Record<string, number>>; nextCursor: string | null }`.
- `interface VulnerabilityCaseQuery { view?; state?; severity?; exploited?: boolean; cursor?: string; limit?: number }`.
- `interface VulnerabilityAssessment { severity: VulnerabilitySeverity; exploited: boolean }`.
- `interface VulnerabilityFix { release: string; releasedAt: string; failingTest: string }`.
- `interface VulnerabilitiesClientOptions { baseUrl?: string; fetch?: typeof fetch }`.
- The snake_case wire types.

**2. `src/api/vulnerabilitiesClient.ts`** exports `interface VulnerabilitiesClient` and `function createVulnerabilitiesClient(options?: VulnerabilitiesClientOptions): VulnerabilitiesClient`.
- The client's methods:
  - `listCases(query: VulnerabilityCaseQuery): Promise<VulnerabilityCasePage>` sends limit 50 by default.
  - `getCase(advisory: string): Promise<VulnerabilityCaseDetail>`.
  - `openCase(advisory: string, reportedAt: string): Promise<VulnerabilityCaseDetail>`.
  - `assess(advisory: string, assessment: VulnerabilityAssessment)`, `confirm(advisory: string, assessment: VulnerabilityAssessment)`, `close(advisory: string, reason: string)`, `sendReport(advisory: string, kind: VulnerabilityReportKind)`, `fix(advisory: string, fix: VulnerabilityFix)` and `disclose(advisory: string)`, each returning `Promise<VulnerabilityCaseDetail>`.
- It retries once on a network failure or a 5xx, never on a 4xx, then rejects with `toApiError` of `@simpleerp/api-client`, as `src/api/triagesClient.ts` does. Advisories are encoded with `encodeURIComponent`.

**3. `src/stores/vulnerabilityCaseList.ts`** exports `useVulnerabilityCaseListStore = defineStore('vulnerabilityCaseList', ...)`.
- State: `client: VulnerabilitiesClient | null`, `rows: VulnerabilityCaseRow[]`, `total: number`, `facets`, `nextCursor: string | null`, `view: VulnerabilityCaseView` (default 'all'), `filters: { state?; severity?; exploited?: boolean }`, `status: 'idle' | 'loading' | 'ready' | 'error'`, `selected: string[]`.
- Actions: `init(client)`, `load(): Promise<void>` (the first page), `loadMore(): Promise<void>`, `setView(view)`, `setFilter(name: 'state' | 'severity' | 'exploited', value)`, `clearFilters()`, `toggleSelected(advisory)`, and `newThisMonth(now: Date): number`, which reads `facets.disclosed_month` for the month of `now`.
- It builds `createVulnerabilitiesClient()` when `init` was not called.

**4. `src/stores/vulnerabilityCase.ts`** exports `useVulnerabilityCaseStore = defineStore('vulnerabilityCase', ...)`.
- State: `client`, `detail: VulnerabilityCaseDetail | null`, `status: 'idle' | 'loading' | 'ready' | 'notFound' | 'error'`, `saving: boolean`, `actionError: unknown | null`.
- Actions: `init(client)`, `load(advisory)`, `assess(assessment)`, `confirm(assessment)`, `close(reason)`, `sendReport(kind)`, `fix(fix)` and `disclose()`.
- Each acts on `detail.case.advisory` and replaces `detail` with the answer. On failure it sets `actionError` and leaves `detail` unchanged, so what was typed stays on the screen.

**5. Routes** go in `src/views/lists/listRoutes.ts`, never in `src/router/routes.ts`:
- `{ path: '/vulnerability-cases', name: 'vulnerability-cases', component: VulnerabilityCasesListView, meta: { titleKey: 'vulnerabilities.list.title', roles: ['maintainer', 'hosting_engineer'] } }`;
- `{ path: '/vulnerability-cases/:advisory', name: 'vulnerability-case', component: VulnerabilityCaseView, meta: { titleKey: 'vulnerabilities.case.title', roles: ['maintainer', 'hosting_engineer'] } }`.
- The views are lazily imported from `src/views/lists/VulnerabilityCasesListView.vue` and `src/views/vulnerabilities/VulnerabilityCaseView.vue`.

**6. Landmarks.**
- The list, as on S-F25-L11:
  - `region` 'KPI strip' and `region` 'Facets', each `aria-busy='true'` while loading;
  - a `table` that is `aria-busy` while loading, with column headers from `vulnerabilities.list.column.*`;
  - a `status` holding `vulnerabilities.list.resultCount`;
  - a link 'vulnerabilities.list.open' on each row;
  - facet checkboxes labelled with the value text and its count;
  - chips with a remove button;
  - a bulk bar when rows are selected, with the button 'vulnerabilities.list.export' (a CSV of the selected rows, made in the browser);
  - the button 'vulnerabilities.list.new' for a maintainer only;
  - the error state with 'vulnerabilities.list.retry'.
- The case view:
  - `h1` 'vulnerabilities.case.title';
  - the severity and exploited fields;
  - a `region` named 'vulnerabilities.case.deadlines', with one row per deadline: its label, 'vulnerabilities.case.due', 'vulnerabilities.case.sent' when done, and its status text. A row that is near or passed is styled as danger and carries the text 'vulnerabilities.case.status.near' or '...passed';
  - the fix row;
  - a state badge with 'vulnerabilities.state.&lt;state>';
  - the history as a timeline under 'vulnerabilities.case.history';
  - buttons named with 'vulnerabilities.case.action.*', shown when the detail's `actions` hold them, and disabled for a hosting engineer, who also sees 'vulnerabilities.case.readOnly';
  - offline: the existing `OfflineBanner` (`src/components/states/`, through `useConnection`) shows, and every button is disabled;
  - loading: the frame and title at once, `PlaceholderRows` that are `aria-busy`, and `LoadProgress` after 1 s;
  - the empty state 'vulnerabilities.case.empty' for a 404.

**7. Locale files** `src/locales/en/vulnerabilities.json` and `src/locales/fr/vulnerabilities.json` hold the same keys, under one top key `vulnerabilities`:
- `list.title`, `list.view.all`, `list.view.open`, `list.view.recentlyChanged`;
- `list.column.advisory`, `.state`, `.notification`, `.fix`, `.disclosed`, `.severity`, `.exploited`;
- `list.kpi.count`, `list.kpi.newThisMonth`;
- `list.facet.state`, `.severity`, `.exploited`;
- `list.resultCount` ('{count} of {total} results'), `list.noResult` ('Nothing matches these filters'), `list.clearFilters`, `list.empty`, `list.new`, `list.export`, `list.error`, `list.retry`, `list.open` ('Open');
- `state.reported`, `.confirmed`, `.closed`, `.fixed`, `.disclosed`;
- `severity.critical`, `.high`, `.medium`, `.low`;
- `exploited.yes`, `exploited.no`;
- `case.title` ('Vulnerability case (private)'), `case.severity`, `case.exploited`, `case.deadlines`;
- `case.deadline.earlyWarning`, `.notification`, `.finalReport`, `.disclosure`;
- `case.due` ('due {date}'), `case.sent` ('sent {date}');
- `case.status.pending`, `.near`, `.passed`, `.done`;
- `case.fix`, `case.fixReleased` ('{release} released {date}'), `case.release`, `case.releasedAt`, `case.failingTest`, `case.closureReason`;
- `case.action.assess`, `.confirm`, `.close`, `.sendEarlyWarning`, `.sendNotification`, `.sendFinalReport`, `.fix`, `.disclose` ('Publish advisory');
- `case.afterFix` ('(after the fix)'), `case.history`, `case.readOnly`, `case.empty`, `case.loading`, `case.error`, `case.refused`.

### <a id="k28"></a>K28: Front end: locale strings of the vulnerability screens

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 2 | [K13](#k13) | [K30](#k30), [K31](#k31) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/locales/en/vulnerabilities.json`
- `frontend/devops/src/locales/fr/vulnerabilities.json`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/locales` passes; every key the interface lists exists in both files (a `node -e` check over the two JSON files prints nothing missing); `pnpm --filter ./frontend/devops run lint` passes.

**Brief:**

Write the English and French catalogues of the two vulnerability screens, with exactly the keys of the interface, the same keys in both files, under the one top key `vulnerabilities`. They are loaded automatically by `src/i18n/createDevopsI18n.ts`, which globs `../locales/*/*.json`, and by `e2e/fixtures/texts.ts`.

Use the texts the screen pages give: 'Vulnerability case (private)', 'Publish advisory', '(after the fix)', 'Nothing matches these filters', and the state names. Write plain British English, with no em dash, and proper French. `tests/locales/catalogues.test.ts` must still pass.

Specifications:
- S-F25-22 docs/specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md.
- S-F25-L12 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l12-vulnerability-cases.md.
- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md.

Interface (the tests and the code meet on it): Front end `frontend/devops`, the closed DevOps console.

**Wire API of the devops service** (snake_case JSON; errors are problem+json: 403 for a role not allowed, 404 for an unknown advisory, 409 for a refused transition, 422 for an invalid body, 502 or 503 when GitHub fails):
- `GET /v1/vulnerability-cases?view&state&severity&exploited&cursor&limit`:
  - `view` is 'all', 'open' or 'recently-changed', and `limit` is 50 at most;
  - answers `{items: [{advisory, state, severity|null, exploited, notification_due|null, notification_sent_at|null, fix|null, disclosed_at|null, changed_at, attention}], next_cursor|null, total, facets: {state: {...}, severity: {...}, exploited: {'true': n, 'false': n}, disclosed_month: {'YYYY-MM': n}}}`.
- `POST /v1/vulnerability-cases` with `{advisory, reported_at}`: answers 201 with the detail.
- `GET /v1/vulnerability-cases/{advisory}` answers the detail: `{case: {advisory, state, severity|null, exploited, reported_at, confirmed_at, exploited_at, closed_at, closure_reason, fix, fix_released_at, failing_test, early_warning_sent_at, notification_sent_at, final_report_sent_at, disclosed_at, changed_at, changed_by|null}, deadlines: [{kind, due, done_at|null, status}], history: [case, ...], actions: [action, ...]}`.
- `PATCH /v1/vulnerability-cases/{advisory}` with `{severity, exploited}`.
- `POST /v1/vulnerability-cases/{advisory}/confirm` with `{severity, exploited}`.
- `POST .../close` with `{reason}`.
- `POST .../reports/{early-warning|notification|final-report}`.
- `POST .../fix` with `{release, released_at, failing_test}`.
- `POST .../disclose`.
- Each change answers the detail.

**Values:**
- state: 'reported', 'confirmed', 'closed', 'fixed', 'disclosed';
- severity: 'critical', 'high', 'medium', 'low';
- deadline kind: 'early-warning', 'notification', 'final-report', 'disclosure';
- deadline status: 'pending', 'near', 'passed', 'done';
- actions: 'assess', 'confirm', 'close', 'send-early-warning', 'send-notification', 'send-final-report', 'fix', 'disclose'.

**1. `src/api/types/vulnerabilities.ts`** exports:
- The string unions `VulnerabilityCaseState`, `VulnerabilitySeverity`, `VulnerabilityDeadlineKind`, `VulnerabilityDeadlineStatus`, `VulnerabilityReportKind` ('early-warning' | 'notification' | 'final-report'), `VulnerabilityCaseAction` and `VulnerabilityCaseView` ('all' | 'open' | 'recently-changed').
- `interface VulnerabilityCase`, the camelCase fields of `case`: `advisory`, `state`, `severity: VulnerabilitySeverity | null`, `exploited: boolean`, `reportedAt: string`, `confirmedAt`, `exploitedAt`, `closedAt`, `closureReason`, `fix`, `fixReleasedAt`, `failingTest`, `earlyWarningSentAt`, `notificationSentAt`, `finalReportSentAt` and `disclosedAt` (each `string | null`), `changedAt: string`, `changedBy: string | null`.
- `interface VulnerabilityDeadline { kind; due: string; doneAt: string | null; status }`.
- `interface VulnerabilityCaseDetail { case: VulnerabilityCase; deadlines: VulnerabilityDeadline[]; history: VulnerabilityCase[]; actions: VulnerabilityCaseAction[] }`.
- `interface VulnerabilityCaseRow { advisory; state; severity: ... | null; exploited: boolean; notificationDue: string | null; notificationSentAt: string | null; fix: string | null; disclosedAt: string | null; changedAt: string; attention: boolean }`.
- `interface VulnerabilityCasePage { items: VulnerabilityCaseRow[]; total: number; facets: Record<string, Record<string, number>>; nextCursor: string | null }`.
- `interface VulnerabilityCaseQuery { view?; state?; severity?; exploited?: boolean; cursor?: string; limit?: number }`.
- `interface VulnerabilityAssessment { severity: VulnerabilitySeverity; exploited: boolean }`.
- `interface VulnerabilityFix { release: string; releasedAt: string; failingTest: string }`.
- `interface VulnerabilitiesClientOptions { baseUrl?: string; fetch?: typeof fetch }`.
- The snake_case wire types.

**2. `src/api/vulnerabilitiesClient.ts`** exports `interface VulnerabilitiesClient` and `function createVulnerabilitiesClient(options?: VulnerabilitiesClientOptions): VulnerabilitiesClient`.
- The client's methods:
  - `listCases(query: VulnerabilityCaseQuery): Promise<VulnerabilityCasePage>` sends limit 50 by default.
  - `getCase(advisory: string): Promise<VulnerabilityCaseDetail>`.
  - `openCase(advisory: string, reportedAt: string): Promise<VulnerabilityCaseDetail>`.
  - `assess(advisory: string, assessment: VulnerabilityAssessment)`, `confirm(advisory: string, assessment: VulnerabilityAssessment)`, `close(advisory: string, reason: string)`, `sendReport(advisory: string, kind: VulnerabilityReportKind)`, `fix(advisory: string, fix: VulnerabilityFix)` and `disclose(advisory: string)`, each returning `Promise<VulnerabilityCaseDetail>`.
- It retries once on a network failure or a 5xx, never on a 4xx, then rejects with `toApiError` of `@simpleerp/api-client`, as `src/api/triagesClient.ts` does. Advisories are encoded with `encodeURIComponent`.

**3. `src/stores/vulnerabilityCaseList.ts`** exports `useVulnerabilityCaseListStore = defineStore('vulnerabilityCaseList', ...)`.
- State: `client: VulnerabilitiesClient | null`, `rows: VulnerabilityCaseRow[]`, `total: number`, `facets`, `nextCursor: string | null`, `view: VulnerabilityCaseView` (default 'all'), `filters: { state?; severity?; exploited?: boolean }`, `status: 'idle' | 'loading' | 'ready' | 'error'`, `selected: string[]`.
- Actions: `init(client)`, `load(): Promise<void>` (the first page), `loadMore(): Promise<void>`, `setView(view)`, `setFilter(name: 'state' | 'severity' | 'exploited', value)`, `clearFilters()`, `toggleSelected(advisory)`, and `newThisMonth(now: Date): number`, which reads `facets.disclosed_month` for the month of `now`.
- It builds `createVulnerabilitiesClient()` when `init` was not called.

**4. `src/stores/vulnerabilityCase.ts`** exports `useVulnerabilityCaseStore = defineStore('vulnerabilityCase', ...)`.
- State: `client`, `detail: VulnerabilityCaseDetail | null`, `status: 'idle' | 'loading' | 'ready' | 'notFound' | 'error'`, `saving: boolean`, `actionError: unknown | null`.
- Actions: `init(client)`, `load(advisory)`, `assess(assessment)`, `confirm(assessment)`, `close(reason)`, `sendReport(kind)`, `fix(fix)` and `disclose()`.
- Each acts on `detail.case.advisory` and replaces `detail` with the answer. On failure it sets `actionError` and leaves `detail` unchanged, so what was typed stays on the screen.

**5. Routes** go in `src/views/lists/listRoutes.ts`, never in `src/router/routes.ts`:
- `{ path: '/vulnerability-cases', name: 'vulnerability-cases', component: VulnerabilityCasesListView, meta: { titleKey: 'vulnerabilities.list.title', roles: ['maintainer', 'hosting_engineer'] } }`;
- `{ path: '/vulnerability-cases/:advisory', name: 'vulnerability-case', component: VulnerabilityCaseView, meta: { titleKey: 'vulnerabilities.case.title', roles: ['maintainer', 'hosting_engineer'] } }`.
- The views are lazily imported from `src/views/lists/VulnerabilityCasesListView.vue` and `src/views/vulnerabilities/VulnerabilityCaseView.vue`.

**6. Landmarks.**
- The list, as on S-F25-L11:
  - `region` 'KPI strip' and `region` 'Facets', each `aria-busy='true'` while loading;
  - a `table` that is `aria-busy` while loading, with column headers from `vulnerabilities.list.column.*`;
  - a `status` holding `vulnerabilities.list.resultCount`;
  - a link 'vulnerabilities.list.open' on each row;
  - facet checkboxes labelled with the value text and its count;
  - chips with a remove button;
  - a bulk bar when rows are selected, with the button 'vulnerabilities.list.export' (a CSV of the selected rows, made in the browser);
  - the button 'vulnerabilities.list.new' for a maintainer only;
  - the error state with 'vulnerabilities.list.retry'.
- The case view:
  - `h1` 'vulnerabilities.case.title';
  - the severity and exploited fields;
  - a `region` named 'vulnerabilities.case.deadlines', with one row per deadline: its label, 'vulnerabilities.case.due', 'vulnerabilities.case.sent' when done, and its status text. A row that is near or passed is styled as danger and carries the text 'vulnerabilities.case.status.near' or '...passed';
  - the fix row;
  - a state badge with 'vulnerabilities.state.&lt;state>';
  - the history as a timeline under 'vulnerabilities.case.history';
  - buttons named with 'vulnerabilities.case.action.*', shown when the detail's `actions` hold them, and disabled for a hosting engineer, who also sees 'vulnerabilities.case.readOnly';
  - offline: the existing `OfflineBanner` (`src/components/states/`, through `useConnection`) shows, and every button is disabled;
  - loading: the frame and title at once, `PlaceholderRows` that are `aria-busy`, and `LoadProgress` after 1 s;
  - the empty state 'vulnerabilities.case.empty' for a 404.

**7. Locale files** `src/locales/en/vulnerabilities.json` and `src/locales/fr/vulnerabilities.json` hold the same keys, under one top key `vulnerabilities`:
- `list.title`, `list.view.all`, `list.view.open`, `list.view.recentlyChanged`;
- `list.column.advisory`, `.state`, `.notification`, `.fix`, `.disclosed`, `.severity`, `.exploited`;
- `list.kpi.count`, `list.kpi.newThisMonth`;
- `list.facet.state`, `.severity`, `.exploited`;
- `list.resultCount` ('{count} of {total} results'), `list.noResult` ('Nothing matches these filters'), `list.clearFilters`, `list.empty`, `list.new`, `list.export`, `list.error`, `list.retry`, `list.open` ('Open');
- `state.reported`, `.confirmed`, `.closed`, `.fixed`, `.disclosed`;
- `severity.critical`, `.high`, `.medium`, `.low`;
- `exploited.yes`, `exploited.no`;
- `case.title` ('Vulnerability case (private)'), `case.severity`, `case.exploited`, `case.deadlines`;
- `case.deadline.earlyWarning`, `.notification`, `.finalReport`, `.disclosure`;
- `case.due` ('due {date}'), `case.sent` ('sent {date}');
- `case.status.pending`, `.near`, `.passed`, `.done`;
- `case.fix`, `case.fixReleased` ('{release} released {date}'), `case.release`, `case.releasedAt`, `case.failingTest`, `case.closureReason`;
- `case.action.assess`, `.confirm`, `.close`, `.sendEarlyWarning`, `.sendNotification`, `.sendFinalReport`, `.fix`, `.disclose` ('Publish advisory');
- `case.afterFix` ('(after the fix)'), `case.history`, `case.readOnly`, `case.empty`, `case.loading`, `case.error`, `case.refused`.

### <a id="k16"></a>K16: Models: request bodies and list query of the vulnerability case

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K02](#k02), [K15](#k15) | [K22](#k22), [K33](#k33) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/models/vulnerabilities/changes/__init__.py`
- `backend/devops/src/erp_devops/models/vulnerabilities/changes/vulnerability_case_opening.py`
- `backend/devops/src/erp_devops/models/vulnerabilities/changes/vulnerability_assessment.py`
- `backend/devops/src/erp_devops/models/vulnerabilities/changes/vulnerability_closure.py`
- `backend/devops/src/erp_devops/models/vulnerabilities/changes/vulnerability_fix.py`
- `backend/devops/src/erp_devops/models/vulnerabilities/changes/vulnerability_case_filter.py`
- `backend/devops/src/erp_devops/models/vulnerabilities/changes/exceptions/__init__.py`
- `backend/devops/src/erp_devops/models/vulnerabilities/changes/exceptions/vulnerability_case_opening_exceptions.py`
- `backend/devops/src/erp_devops/models/vulnerabilities/changes/exceptions/vulnerability_assessment_exceptions.py`
- `backend/devops/src/erp_devops/models/vulnerabilities/changes/exceptions/vulnerability_closure_exceptions.py`
- `backend/devops/src/erp_devops/models/vulnerabilities/changes/exceptions/vulnerability_fix_exceptions.py`
- `backend/devops/src/erp_devops/models/vulnerabilities/changes/exceptions/vulnerability_case_filter_exceptions.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/models/vulnerabilities/changes -n 2` passes; `uv run ruff check backend/devops` and `uv run ruff format --check` on the edited files pass; `uv run mypy backend/devops/src` passes.

**Brief:**

Implement the five models that the vulnerability case API reads, in the sub-package `models/vulnerabilities/changes/`, so that the tests of task K02 pass. The sub-package exists because `models/vulnerabilities` is at five files.

Follow AGENT.md 'Pydantic models', 'Exceptions' and 'Messages', and read `backend/devops/src/erp_devops/models/page_filters/page_filter.py` for the query-binding base. `VulnerabilityFix.failing_test` is required: it is how BR-F25-08 holds on the case (acceptance criterion 8). Each folder stays within five Python files.

Specifications:
- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md.
- BR-F25-08 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md.
- S-F25-22 docs/specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md.
- S-F25-L12 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l12-vulnerability-cases.md.
- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md.
- D438 docs/specs/06-decisions/technical/d438-repository-layout.md.

Interface (the tests and the code meet on it): Package `erp_devops.models.vulnerabilities.changes` (backend/devops/src/erp_devops/models/vulnerabilities/changes/) holds the bodies and the list query of the vulnerability case API.
- Exceptions are imported from `erp_devops.models.vulnerabilities.changes.exceptions`: one grouped file per model, its base first, re-exported with a sorted `__all__`. All of them subclass `Exception`.
- Datetimes are timezone-aware: a naive one is refused with the field's exception.
- The enums come from `erp_devops.models.vulnerabilities.enums`: `VulnerabilitySeverity` ('critical', 'high', 'medium', 'low'), `VulnerabilityCaseState` ('reported', 'confirmed', 'closed', 'fixed', 'disclosed') and `VulnerabilityCaseView` ('all', 'open', 'recently-changed').

1. `vulnerability_case_opening.VulnerabilityCaseOpening(BaseModel)`, frozen, extra forbid.
- `ADVISORY_MAX: ClassVar[int] = 100`.
- Fields: `advisory: str` (required, stripped, not empty, at most ADVISORY_MAX characters), `reported_at: datetime` (required, aware).
- Exceptions, in `exceptions/vulnerability_case_opening_exceptions.py`: `SEInvalidVulnerabilityCaseOpeningException` (the base), `SEVulnerabilityCaseOpeningInvalidAdvisory`, `SEVulnerabilityCaseOpeningInvalidReportedAt`.

2. `vulnerability_assessment.VulnerabilityAssessment(BaseModel)`, frozen, extra forbid.
- Fields: `severity: VulnerabilitySeverity` (required), `exploited: bool` (required, bool only).
- Exceptions, in `exceptions/vulnerability_assessment_exceptions.py`: `SEInvalidVulnerabilityAssessmentException` (the base), `SEVulnerabilityAssessmentInvalidExploited`, `SEVulnerabilityAssessmentInvalidSeverity`.

3. `vulnerability_closure.VulnerabilityClosure(BaseModel)`, frozen, extra forbid.
- `REASON_MAX: ClassVar[int] = 2000`.
- Field: `reason: str` (required, stripped, not empty, at most REASON_MAX characters).
- Exceptions, in `exceptions/vulnerability_closure_exceptions.py`: `SEInvalidVulnerabilityClosureException` (the base), `SEVulnerabilityClosureInvalidReason`.

4. `vulnerability_fix.VulnerabilityFix(BaseModel)`, frozen, extra forbid.
- `RELEASE_PATTERN: ClassVar[str] = r'^\d+\.\d+\.\d+$'`, `FAILING_TEST_MAX: ClassVar[int] = 500`.
- Fields:
  - `release: str`: required, stripped, matching RELEASE_PATTERN, such as '3.4.1'.
  - `released_at: datetime`: required, aware.
  - `failing_test: str`: required, stripped, starting with 'https://', at most FAILING_TEST_MAX characters. It is the link to the failing test written first (BR-F25-08), so a missing or empty one is refused.
- Exceptions, in `exceptions/vulnerability_fix_exceptions.py`: `SEInvalidVulnerabilityFixException` (the base), `SEVulnerabilityFixInvalidFailingTest`, `SEVulnerabilityFixInvalidRelease`, `SEVulnerabilityFixInvalidReleasedAt`.

5. `vulnerability_case_filter.VulnerabilityCaseFilter(PageFilter)`.
- Its base is `erp_devops.models.reads.filters.page_filter.PageFilter`: `cursor: Optional[str] = None`, `limit: int = 50`, `view: Optional[str] = None`, `model_config = ConfigDict(extra='ignore')`, bound by FastAPI with `Annotated[VulnerabilityCaseFilter, Query()]`.
- Fields it adds:
  - `state: Optional[str] = None`: stripped, one of the VulnerabilityCaseState values.
  - `severity: Optional[str] = None`: stripped, one of the VulnerabilitySeverity values.
  - `exploited: Optional[bool] = None`: a bool, or the query texts 'true' and 'false'.
- `view` keeps PageFilter's own check. The service checks its value against VulnerabilityCaseView.
- Exceptions, in `exceptions/vulnerability_case_filter_exceptions.py`: `SEInvalidVulnerabilityCaseFilterException` (the base), `SEVulnerabilityCaseFilterInvalidExploited`, `SEVulnerabilityCaseFilterInvalidSeverity`, `SEVulnerabilityCaseFilterInvalidState`.

### <a id="k19"></a>K19: Storage: vulnerability case and alert repositories

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K05](#k05), [K15](#k15) | [K22](#k22), [K33](#k33) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/vulnerability/vulnerability_case_repository.py`
- `backend/devops/src/erp_devops/storage/vulnerability/vulnerability_alert_repository.py`
- `backend/devops/src/erp_devops/storage/vulnerability/exceptions/__init__.py`
- `backend/devops/src/erp_devops/storage/vulnerability/exceptions/vulnerability_storage_errors.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/vulnerability/test_vulnerability_case_repository.py backend/devops/tests/storage/vulnerability/test_vulnerability_alert_repository.py -n 2` passes; `uv run ruff check backend/devops` and `uv run ruff format --check` on the edited files pass; `uv run mypy backend/devops/src` passes.

**Brief:**

Implement the two append-only repositories of the vulnerability cases on `JsonLinesRepository`, so that the tests of task K05 pass.

Model them on `backend/devops/src/erp_devops/storage/request_budget/request_budget.py` (versions, the latest wins) and `budget_notice_repository.py` (once per key, newest first). Read through `asyncio.to_thread`, keep the parsing private, and never log a line's content.

Cases are never deleted: the 10-year retention is provisional, under lawyer review (E-F25-12, D574), and no purge is built. Follow AGENT.md 'Logging' and 'Exceptions': log at ERROR before raising, and keep the cause.

Specifications:
- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md: the audit and the retention.
- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md, E2.
- D438 docs/specs/06-decisions/technical/d438-repository-layout.md.
- Security docs/specs/05-non-functional/security.md: nothing private in the logs.

Interface (the tests and the code meet on it): Storage layer of the closed devops service, in `backend/devops/src/erp_devops/storage/vulnerability/`. Both repositories subclass `erp_devops.storage.json_lines.json_lines_repository.JsonLinesRepository`: constructor `(path: Path, logger: Optional[Logger] = None)`, and the blocking helpers `_append(line)` and `_read_lines()`, called through `asyncio.to_thread`.

1. `vulnerability_case_repository.VulnerabilityCaseRepository(JsonLinesRepository[VulnerabilityCase, str, VulnerabilityCase, VulnerabilityCase, NoPayload])`. One JSON line per version of a case, append-only.
- `async def create(self, payload: VulnerabilityCase) -> VulnerabilityCase`: stores the first version. When the advisory already has a version, it stores nothing and returns the latest version.
- `async def read(self, key: str) -> Optional[VulnerabilityCase]`: the latest version of the advisory, or None.
- `async def update(self, key: str, change: VulnerabilityCase) -> VulnerabilityCase`: appends `change` as the new version and returns it.
- `async def delete(self, key: str) -> None`: always raises `SEOperationNotSupportedError` (from `erp_devops.models.exceptions`).
- `async def list(self, query: NoPayload) -> List[VulnerabilityCase]`: the latest version of every advisory, in the order the advisories were first stored.
- `async def history(self, key: str) -> List[VulnerabilityCase]`: every version of the advisory, oldest first, or an empty list.
- Errors:
  - `update` raises `SEVulnerabilityCaseRecordMissingError` when the advisory has no version, or when `change.advisory != key`.
  - A stored line that does not validate raises `SEVulnerabilityCaseRecordUnreadableError`.

2. `vulnerability_alert_repository.VulnerabilityAlertRepository(JsonLinesRepository[VulnerabilityAlert, Tuple[str, VulnerabilityDeadlineKind, VulnerabilityDeadlineStatus], VulnerabilityAlert, NoPayload, Tuple[int, int]])`. The key of an alert is `(advisory, kind, status)`.
- `async def add(self, alert: VulnerabilityAlert) -> bool`: True when stored, False when that key already has an alert.
- `async def create(self, payload: VulnerabilityAlert) -> VulnerabilityAlert`: calls `add` and returns `payload`.
- `async def read(self, key: Tuple[str, VulnerabilityDeadlineKind, VulnerabilityDeadlineStatus]) -> Optional[VulnerabilityAlert]`.
- `async def list(self, query: Tuple[int, int]) -> List[VulnerabilityAlert]`: the page `(offset, limit)`, newest `raised_at` first, with the stored position breaking a tie. Empty past the end.
- `async def count(self) -> int`: how many alerts are stored.
- `async def update(self, key, change: NoPayload) -> VulnerabilityAlert` and `async def delete(self, key) -> None`: always raise `SEOperationNotSupportedError`.
- A stored line that does not validate raises `SEVulnerabilityAlertRecordUnreadableError`.

3. `erp_devops.storage.vulnerability.exceptions`: the grouped file `vulnerability_storage_errors.py`, re-exported with a sorted `__all__`. `SEVulnerabilityStorageError(Exception)` first, then its subclasses `SEVulnerabilityAlertRecordUnreadableError`, `SEVulnerabilityCaseRecordMissingError` and `SEVulnerabilityCaseRecordUnreadableError`.
- A file that cannot be read or written raises the base's `SEJsonLinesFileUnreadableError` or `SEJsonLinesFileUnwritableError`, from `erp_devops.storage.exceptions`.
- **No line content is ever logged**, only the advisory id and counts.

### <a id="k20"></a>K20: Storage: close and publish a private advisory on GitHub

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K06](#k06), [K18](#k18) | [K22](#k22), [K33](#k33) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/vulnerability/vulnerability.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/vulnerability/vulnerability_repository backend/devops/tests/service/request -n 2` passes; `uv run ruff check backend/devops` and `uv run ruff format --check` on the file pass; `uv run mypy backend/devops/src` passes.

**Brief:**

Give the existing `VulnerabilityRepository` its `update`: a PATCH of the advisory's state on GitHub, as the App, so that the tests of task K06 pass and the existing tests of `backend/devops/tests/storage/vulnerability/vulnerability_repository/` still do.

Add a private `_patch(path, body)` beside `_post`, and reuse `_installation_token`, `_check` and `_advisory_of`. The JWT, the token, the key and the body are never logged.

`RequestService` calls only `create`, which must not change. Run `backend/devops/tests/service/request` to confirm it.

Specifications:
- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md, E1: the advisory is closed and the reporter told.
- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md: coordinated disclosure.
- BR-F25-12 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md.
- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md.

Interface (the tests and the code meet on it): 1. `erp_devops.storage.vulnerability.vulnerability_repository.VulnerabilityRepository` (existing) becomes `BaseRepository[GithubAdvisory, str, GithubAdvisoryDraft, GithubAdvisoryChange, NoPayload]`. Its constructor is unchanged: `(config: GithubAppConfig, secrets_dir: Path, logger: Optional[Logger] = None)`.

2. New method `async def update(self, key: str, change: GithubAdvisoryChange) -> GithubAdvisory`.
- It exchanges the App's JWT for an installation token, as `create` does.
- It then sends `PATCH /repos/{config.owner}/{config.repository}/security-advisories/{key}` with the JSON body `{'state': change.state.value}`.
- It returns the `GithubAdvisory` read from the answer.
- It raises:
  - `SEGithubNotAnsweringError` on a transport error, a 5xx or a 429;
  - `SEGithubRefusedError` on any other non-2xx status, an invalid answer, an empty or whitespace `key`, or a missing `app_id` or `installation_id`;
  - `SESecretUnreadableError` when the private key cannot be read.
- All three come from `erp_devops.storage.exceptions`.

3. `read`, `delete` and `list` stay unsupported.

4. `GithubAdvisoryChange(state: GithubAdvisoryState)` is in `erp_devops.models.github.advisories.github_advisory_change`. `GithubAdvisoryState` (CLOSED='closed', PUBLISHED='published') is in `erp_devops.models.github.advisories.enums`.

5. **The token, the key and the body are never logged**: only the HTTP status or the type of the error.

### <a id="k21"></a>K21: Service: CRA deadline calculator

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K07](#k07), [K15](#k15), [K17](#k17) | [K22](#k22), [K33](#k33) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/vulnerabilities/__init__.py`
- `backend/devops/src/erp_devops/service/vulnerabilities/cra_deadline_calculator.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/vulnerabilities/test_cra_deadline_calculator.py -n 2` passes; `uv run ruff check backend/devops` and `uv run ruff format --check` on the files pass; `uv run mypy backend/devops/src` passes.

**Brief:**

Implement `CraDeadlineCalculator` in the new package `erp_devops.service.vulnerabilities`, so that the tests of task K07 pass. It is a pure computation:
- no I/O;
- `timedelta` arithmetic on aware datetimes;
- a `match` on the case state where it branches;
- DEBUG logs only;
- the constants as ClassVars;
- Google docstrings, with the reason for each deadline under `Notes:`, citing BR-F25-15.

Create `service/vulnerabilities/__init__.py` empty: task K22 adds its own files beside it.

Specifications:
- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md: early warning in 24 h, notification in 72 h, final report 14 days after the fix, disclosure after 90 days, configurable.
- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md: alternative flow 2a and error flow 3e.
- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md, E2.
- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md.
- S-F25-22 docs/specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md: the Error state.

Interface (the tests and the code meet on it): `erp_devops.service.vulnerabilities.cra_deadline_calculator.CraDeadlineCalculator`, a plain class of the service layer.
- ClassVars: `EARLY_WARNING_H: ClassVar[int] = 24`, `NOTIFICATION_H: ClassVar[int] = 72`, `FINAL_REPORT_D: ClassVar[int] = 14`.
- `def __init__(self, config: VulnerabilitiesConfig, logger: Optional[Logger] = None) -> None`, where `config` comes from `erp_devops.models.config.vulnerabilities.vulnerabilities_config`.

1. `def deadlines(self, case: VulnerabilityCase, now: datetime) -> List[VulnerabilityDeadline]`.
- It returns at most four deadlines, in this order. A CLOSED case returns an empty list.
  1. EARLY_WARNING, when `exploited` and `exploited_at` are set: `due = exploited_at + 24 h` and `done_at = early_warning_sent_at`.
  2. NOTIFICATION, under the same condition: `due = exploited_at + 72 h` and `done_at = notification_sent_at`.
  3. FINAL_REPORT, when `exploited` and `fix_released_at` are set: `due = fix_released_at + 14 days` and `done_at = final_report_sent_at`.
  4. DISCLOSURE, always: `due = reported_at + config.disclosure_delay_d days` and `done_at = disclosed_at`.
- The status of each deadline, the first rule that applies:
  - DONE when `done_at` is set;
  - PASSED when `now > due`;
  - NEAR when `config.alert_lead_h` is not None and `now >= due - alert_lead_h hours`;
  - PENDING otherwise.

2. `def due_alerts(self, case: VulnerabilityCase, now: datetime) -> List[VulnerabilityAlert]`: one `VulnerabilityAlert(advisory=case.advisory, kind, status, due, raised_at=now)` for each deadline whose status is NEAR or PASSED, in the order of `deadlines`.

3. Both methods are sync and raise nothing for a valid case. They log at DEBUG only.

The models come from `erp_devops.models.vulnerabilities`: `vulnerability_case.VulnerabilityCase`, `vulnerability_deadline.VulnerabilityDeadline`, `vulnerability_alert.VulnerabilityAlert`, and from `enums`, `VulnerabilityDeadlineKind` and `VulnerabilityDeadlineStatus`.

### <a id="k29"></a>K29: Front end: vulnerability case list and case stores

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K14](#k14), [K27](#k27) | [K30](#k30), [K31](#k31) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/stores/vulnerabilityCaseList.ts`
- `frontend/devops/src/stores/vulnerabilityCase.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/stores/vulnerabilityCaseList.test.ts tests/stores/vulnerabilityCase.test.ts` passes; `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass.

**Brief:**

Implement the two Pinia stores of the vulnerability screens, so that `tests/stores/vulnerabilityCaseList.test.ts` and `tests/stores/vulnerabilityCase.test.ts` of task K14 pass. Model them on `frontend/devops/src/stores/triageList/triageList.ts`: `init(client)`, a lazy `createVulnerabilitiesClient()`, the status flags, and paging by cursor.

When an action fails, keep `detail` and what was typed, and set `actionError` (UC-F25-22: 'what was typed stays on the screen').

Specifications:
- S-F25-22 docs/specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md.
- S-F25-L12 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l12-vulnerability-cases.md: the saved views All, Open and Recently changed, the KPI 'new this month, by disclosed', the facets.
- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md.
- Performance docs/specs/05-non-functional/performance.md: lists paged on the server.

Interface (the tests and the code meet on it): Front end `frontend/devops`, the closed DevOps console.

**Wire API of the devops service** (snake_case JSON; errors are problem+json: 403 for a role not allowed, 404 for an unknown advisory, 409 for a refused transition, 422 for an invalid body, 502 or 503 when GitHub fails):
- `GET /v1/vulnerability-cases?view&state&severity&exploited&cursor&limit`:
  - `view` is 'all', 'open' or 'recently-changed', and `limit` is 50 at most;
  - answers `{items: [{advisory, state, severity|null, exploited, notification_due|null, notification_sent_at|null, fix|null, disclosed_at|null, changed_at, attention}], next_cursor|null, total, facets: {state: {...}, severity: {...}, exploited: {'true': n, 'false': n}, disclosed_month: {'YYYY-MM': n}}}`.
- `POST /v1/vulnerability-cases` with `{advisory, reported_at}`: answers 201 with the detail.
- `GET /v1/vulnerability-cases/{advisory}` answers the detail: `{case: {advisory, state, severity|null, exploited, reported_at, confirmed_at, exploited_at, closed_at, closure_reason, fix, fix_released_at, failing_test, early_warning_sent_at, notification_sent_at, final_report_sent_at, disclosed_at, changed_at, changed_by|null}, deadlines: [{kind, due, done_at|null, status}], history: [case, ...], actions: [action, ...]}`.
- `PATCH /v1/vulnerability-cases/{advisory}` with `{severity, exploited}`.
- `POST /v1/vulnerability-cases/{advisory}/confirm` with `{severity, exploited}`.
- `POST .../close` with `{reason}`.
- `POST .../reports/{early-warning|notification|final-report}`.
- `POST .../fix` with `{release, released_at, failing_test}`.
- `POST .../disclose`.
- Each change answers the detail.

**Values:**
- state: 'reported', 'confirmed', 'closed', 'fixed', 'disclosed';
- severity: 'critical', 'high', 'medium', 'low';
- deadline kind: 'early-warning', 'notification', 'final-report', 'disclosure';
- deadline status: 'pending', 'near', 'passed', 'done';
- actions: 'assess', 'confirm', 'close', 'send-early-warning', 'send-notification', 'send-final-report', 'fix', 'disclose'.

**1. `src/api/types/vulnerabilities.ts`** exports:
- The string unions `VulnerabilityCaseState`, `VulnerabilitySeverity`, `VulnerabilityDeadlineKind`, `VulnerabilityDeadlineStatus`, `VulnerabilityReportKind` ('early-warning' | 'notification' | 'final-report'), `VulnerabilityCaseAction` and `VulnerabilityCaseView` ('all' | 'open' | 'recently-changed').
- `interface VulnerabilityCase`, the camelCase fields of `case`: `advisory`, `state`, `severity: VulnerabilitySeverity | null`, `exploited: boolean`, `reportedAt: string`, `confirmedAt`, `exploitedAt`, `closedAt`, `closureReason`, `fix`, `fixReleasedAt`, `failingTest`, `earlyWarningSentAt`, `notificationSentAt`, `finalReportSentAt` and `disclosedAt` (each `string | null`), `changedAt: string`, `changedBy: string | null`.
- `interface VulnerabilityDeadline { kind; due: string; doneAt: string | null; status }`.
- `interface VulnerabilityCaseDetail { case: VulnerabilityCase; deadlines: VulnerabilityDeadline[]; history: VulnerabilityCase[]; actions: VulnerabilityCaseAction[] }`.
- `interface VulnerabilityCaseRow { advisory; state; severity: ... | null; exploited: boolean; notificationDue: string | null; notificationSentAt: string | null; fix: string | null; disclosedAt: string | null; changedAt: string; attention: boolean }`.
- `interface VulnerabilityCasePage { items: VulnerabilityCaseRow[]; total: number; facets: Record<string, Record<string, number>>; nextCursor: string | null }`.
- `interface VulnerabilityCaseQuery { view?; state?; severity?; exploited?: boolean; cursor?: string; limit?: number }`.
- `interface VulnerabilityAssessment { severity: VulnerabilitySeverity; exploited: boolean }`.
- `interface VulnerabilityFix { release: string; releasedAt: string; failingTest: string }`.
- `interface VulnerabilitiesClientOptions { baseUrl?: string; fetch?: typeof fetch }`.
- The snake_case wire types.

**2. `src/api/vulnerabilitiesClient.ts`** exports `interface VulnerabilitiesClient` and `function createVulnerabilitiesClient(options?: VulnerabilitiesClientOptions): VulnerabilitiesClient`.
- The client's methods:
  - `listCases(query: VulnerabilityCaseQuery): Promise<VulnerabilityCasePage>` sends limit 50 by default.
  - `getCase(advisory: string): Promise<VulnerabilityCaseDetail>`.
  - `openCase(advisory: string, reportedAt: string): Promise<VulnerabilityCaseDetail>`.
  - `assess(advisory: string, assessment: VulnerabilityAssessment)`, `confirm(advisory: string, assessment: VulnerabilityAssessment)`, `close(advisory: string, reason: string)`, `sendReport(advisory: string, kind: VulnerabilityReportKind)`, `fix(advisory: string, fix: VulnerabilityFix)` and `disclose(advisory: string)`, each returning `Promise<VulnerabilityCaseDetail>`.
- It retries once on a network failure or a 5xx, never on a 4xx, then rejects with `toApiError` of `@simpleerp/api-client`, as `src/api/triagesClient.ts` does. Advisories are encoded with `encodeURIComponent`.

**3. `src/stores/vulnerabilityCaseList.ts`** exports `useVulnerabilityCaseListStore = defineStore('vulnerabilityCaseList', ...)`.
- State: `client: VulnerabilitiesClient | null`, `rows: VulnerabilityCaseRow[]`, `total: number`, `facets`, `nextCursor: string | null`, `view: VulnerabilityCaseView` (default 'all'), `filters: { state?; severity?; exploited?: boolean }`, `status: 'idle' | 'loading' | 'ready' | 'error'`, `selected: string[]`.
- Actions: `init(client)`, `load(): Promise<void>` (the first page), `loadMore(): Promise<void>`, `setView(view)`, `setFilter(name: 'state' | 'severity' | 'exploited', value)`, `clearFilters()`, `toggleSelected(advisory)`, and `newThisMonth(now: Date): number`, which reads `facets.disclosed_month` for the month of `now`.
- It builds `createVulnerabilitiesClient()` when `init` was not called.

**4. `src/stores/vulnerabilityCase.ts`** exports `useVulnerabilityCaseStore = defineStore('vulnerabilityCase', ...)`.
- State: `client`, `detail: VulnerabilityCaseDetail | null`, `status: 'idle' | 'loading' | 'ready' | 'notFound' | 'error'`, `saving: boolean`, `actionError: unknown | null`.
- Actions: `init(client)`, `load(advisory)`, `assess(assessment)`, `confirm(assessment)`, `close(reason)`, `sendReport(kind)`, `fix(fix)` and `disclose()`.
- Each acts on `detail.case.advisory` and replaces `detail` with the answer. On failure it sets `actionError` and leaves `detail` unchanged, so what was typed stays on the screen.

**5. Routes** go in `src/views/lists/listRoutes.ts`, never in `src/router/routes.ts`:
- `{ path: '/vulnerability-cases', name: 'vulnerability-cases', component: VulnerabilityCasesListView, meta: { titleKey: 'vulnerabilities.list.title', roles: ['maintainer', 'hosting_engineer'] } }`;
- `{ path: '/vulnerability-cases/:advisory', name: 'vulnerability-case', component: VulnerabilityCaseView, meta: { titleKey: 'vulnerabilities.case.title', roles: ['maintainer', 'hosting_engineer'] } }`.
- The views are lazily imported from `src/views/lists/VulnerabilityCasesListView.vue` and `src/views/vulnerabilities/VulnerabilityCaseView.vue`.

**6. Landmarks.**
- The list, as on S-F25-L11:
  - `region` 'KPI strip' and `region` 'Facets', each `aria-busy='true'` while loading;
  - a `table` that is `aria-busy` while loading, with column headers from `vulnerabilities.list.column.*`;
  - a `status` holding `vulnerabilities.list.resultCount`;
  - a link 'vulnerabilities.list.open' on each row;
  - facet checkboxes labelled with the value text and its count;
  - chips with a remove button;
  - a bulk bar when rows are selected, with the button 'vulnerabilities.list.export' (a CSV of the selected rows, made in the browser);
  - the button 'vulnerabilities.list.new' for a maintainer only;
  - the error state with 'vulnerabilities.list.retry'.
- The case view:
  - `h1` 'vulnerabilities.case.title';
  - the severity and exploited fields;
  - a `region` named 'vulnerabilities.case.deadlines', with one row per deadline: its label, 'vulnerabilities.case.due', 'vulnerabilities.case.sent' when done, and its status text. A row that is near or passed is styled as danger and carries the text 'vulnerabilities.case.status.near' or '...passed';
  - the fix row;
  - a state badge with 'vulnerabilities.state.&lt;state>';
  - the history as a timeline under 'vulnerabilities.case.history';
  - buttons named with 'vulnerabilities.case.action.*', shown when the detail's `actions` hold them, and disabled for a hosting engineer, who also sees 'vulnerabilities.case.readOnly';
  - offline: the existing `OfflineBanner` (`src/components/states/`, through `useConnection`) shows, and every button is disabled;
  - loading: the frame and title at once, `PlaceholderRows` that are `aria-busy`, and `LoadProgress` after 1 s;
  - the empty state 'vulnerabilities.case.empty' for a 404.

**7. Locale files** `src/locales/en/vulnerabilities.json` and `src/locales/fr/vulnerabilities.json` hold the same keys, under one top key `vulnerabilities`:
- `list.title`, `list.view.all`, `list.view.open`, `list.view.recentlyChanged`;
- `list.column.advisory`, `.state`, `.notification`, `.fix`, `.disclosed`, `.severity`, `.exploited`;
- `list.kpi.count`, `list.kpi.newThisMonth`;
- `list.facet.state`, `.severity`, `.exploited`;
- `list.resultCount` ('{count} of {total} results'), `list.noResult` ('Nothing matches these filters'), `list.clearFilters`, `list.empty`, `list.new`, `list.export`, `list.error`, `list.retry`, `list.open` ('Open');
- `state.reported`, `.confirmed`, `.closed`, `.fixed`, `.disclosed`;
- `severity.critical`, `.high`, `.medium`, `.low`;
- `exploited.yes`, `exploited.no`;
- `case.title` ('Vulnerability case (private)'), `case.severity`, `case.exploited`, `case.deadlines`;
- `case.deadline.earlyWarning`, `.notification`, `.finalReport`, `.disclosure`;
- `case.due` ('due {date}'), `case.sent` ('sent {date}');
- `case.status.pending`, `.near`, `.passed`, `.done`;
- `case.fix`, `case.fixReleased` ('{release} released {date}'), `case.release`, `case.releasedAt`, `case.failingTest`, `case.closureReason`;
- `case.action.assess`, `.confirm`, `.close`, `.sendEarlyWarning`, `.sendNotification`, `.sendFinalReport`, `.fix`, `.disclose` ('Publish advisory');
- `case.afterFix` ('(after the fix)'), `case.history`, `case.readOnly`, `case.empty`, `case.loading`, `case.error`, `case.refused`.

### <a id="k22"></a>K22: Service: vulnerability case lifecycle

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K08](#k08), [K16](#k16), [K19](#k19), [K20](#k20), [K21](#k21) | [K23](#k23), [K24](#k24), [K25](#k25), [K33](#k33) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/vulnerabilities/vulnerability_case_service.py`
- `backend/devops/src/erp_devops/service/vulnerabilities/exceptions/__init__.py`
- `backend/devops/src/erp_devops/service/vulnerabilities/exceptions/vulnerability_case_errors.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/vulnerabilities/vulnerability_case_service -n 2` passes; `uv run ruff check backend/devops` and `uv run ruff format --check` on the files pass; `uv run mypy backend/devops/src` passes.

**Brief:**

Implement `VulnerabilityCaseService`, the business rules of the vulnerability case, so that the tests of task K08 pass.

Reuse what exists:
- the paging and cursor helpers follow `RequestService` (`_check_limit`, `_encode`, `_offset_of`, `_facets`);
- the GitHub retry follows `RequestService._retry`, with no wait between tries, or the intake's configured wait if the tests allow it;
- branch with `match`;
- log every change at INFO, and every refusal at WARNING before the raise;
- never log a closure reason or a failing-test link.

The service makes no call to the GitHub issues API, and has no issue repository at all (BR-F25-12, acceptance criterion 1). Nothing calls an EU platform: per the ticket's assumption, the early warning, the notification and the final report are recorded and dated on the case.

Specifications:
- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md.
- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md.
- BR-F25-12 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md.
- BR-F25-08 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md.
- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md, E1.
- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md.
- S-F25-L12 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l12-vulnerability-cases.md.
- Performance docs/specs/05-non-functional/performance.md.
- Security page docs/technical/security/security.md.

Interface (the tests and the code meet on it): `erp_devops.service.vulnerabilities.vulnerability_case_service.VulnerabilityCaseService(BaseService[VulnerabilityCaseDetail, str, VulnerabilityCaseOpening, VulnerabilityAssessment, VulnerabilityCaseFilter])`. Its base is `erp_devops.entities.base_service.BaseService`.

- ClassVars: `RETRIES: ClassVar[int] = 2` (GitHub retries after the first try), `LIMIT_MIN: ClassVar[int] = 1`, `LIMIT_MAX: ClassVar[int] = 50`, `CURSOR_PREFIX: ClassVar[str] = 'o'`, `FACETS: ClassVar[Tuple[str, ...]] = ('state', 'severity', 'exploited', 'disclosed_month')`.
- `def __init__(self, cases: VulnerabilityCaseRepository, advisories: VulnerabilityRepository, calculator: CraDeadlineCalculator, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None`. The clock defaults to `datetime.now(UTC)`.

**What every change does:**
- It writes a new version through `cases.update` with `changed_at = clock()` and `changed_by = by`, and logs at INFO.
- It returns the `VulnerabilityCaseDetail` of the case.
- An unknown advisory raises `SEVulnerabilityCaseNotFoundError`.
- A state that does not allow the change raises `SEVulnerabilityCaseTransitionRefusedError`, unless a more specific error is named below.

**The detail:** `case` is the latest version. `deadlines` is `calculator.deadlines(case, clock())`. `history` is `cases.history(advisory)`, oldest first. `actions` is `actions_of(case)`.

**Sync method:**
- `def actions_of(self, case: VulnerabilityCase) -> List[VulnerabilityCaseAction]`, by state:
  - REPORTED: ASSESS, CONFIRM, CLOSE.
  - CONFIRMED: ASSESS, FIX, plus SEND_EARLY_WARNING when exploited and not sent, plus SEND_NOTIFICATION when exploited, the early warning sent and the notification not sent.
  - FIXED: DISCLOSE, plus each report the exploited case may still send.
  - DISCLOSED: SEND_FINAL_REPORT when exploited and the final report is not sent; nothing otherwise.
  - CLOSED: nothing.

**Async methods:**
- `async def open(self, payload: VulnerabilityCaseOpening, by: Optional[ActorRole]) -> VulnerabilityCaseDetail`: creates a REPORTED case with `reported_at = payload.reported_at` and `changed_at = clock()`. It is idempotent: an existing advisory returns its detail unchanged.
- `async def create(self, payload: VulnerabilityCaseOpening) -> VulnerabilityCaseDetail`: `open(payload, None)`, for the intake.
- `async def get(self, key: str) -> Optional[VulnerabilityCaseDetail]`: None when the advisory is unknown.
- `async def update(self, key: str, change: VulnerabilityAssessment) -> VulnerabilityCaseDetail` and `async def delete(self, key: str) -> None`: always raise `SEOperationNotSupportedError`, because the case is changed only through its named transitions.
- `async def assess(self, key: str, assessment: VulnerabilityAssessment, by: ActorRole) -> VulnerabilityCaseDetail`:
  - allowed in REPORTED or CONFIRMED only; it sets `severity` and `exploited`;
  - in REPORTED, `exploited_at` stays None;
  - in CONFIRMED, setting `exploited` from false to true sets `exploited_at = clock()`;
  - setting it from true to false clears `exploited_at`, and is refused with `SEVulnerabilityCaseReportRefusedError` once any report is sent.
- `async def confirm(self, key: str, assessment: VulnerabilityAssessment, by: ActorRole) -> VulnerabilityCaseDetail`: moves REPORTED to CONFIRMED with `confirmed_at = clock()`, the severity and exploited of the assessment, and `exploited_at = clock()` when exploited.
- `async def close(self, key: str, closure: VulnerabilityClosure, by: ActorRole) -> VulnerabilityCaseDetail`:
  - moves REPORTED to CLOSED;
  - first calls `advisories.update(key, GithubAdvisoryChange(state=GithubAdvisoryState.CLOSED))`, then saves `closed_at = clock()` and `closure_reason = closure.reason`;
  - nothing is saved when GitHub fails.
- `async def send_report(self, key: str, kind: VulnerabilityReportKind, by: ActorRole) -> VulnerabilityCaseDetail`. It refuses with `SEVulnerabilityCaseReportRefusedError` when:
  - the case is not exploited, or is REPORTED or CLOSED;
  - the report is already sent;
  - it is NOTIFICATION before the early warning;
  - it is FINAL_REPORT outside FIXED or DISCLOSED, or before the notification.
  Otherwise it sets the matching `*_sent_at = clock()`. Nothing calls an EU platform: the report is recorded and dated.
- `async def fix(self, key: str, fix: VulnerabilityFix, by: ActorRole) -> VulnerabilityCaseDetail`: moves CONFIRMED to FIXED, setting `fix = fix.release`, `fix_released_at = fix.released_at` and `failing_test = fix.failing_test`.
- `async def disclose(self, key: str, by: ActorRole) -> VulnerabilityCaseDetail`:
  - moves FIXED to DISCLOSED;
  - from REPORTED or CONFIRMED it raises `SEVulnerabilityCaseDisclosureBeforeFixError` and calls GitHub not at all;
  - from CLOSED or DISCLOSED it raises `SEVulnerabilityCaseTransitionRefusedError`;
  - it calls `advisories.update(key, GithubAdvisoryChange(state=GithubAdvisoryState.PUBLISHED))`, then saves `disclosed_at = clock()`.
- `async def list(self, query: VulnerabilityCaseFilter) -> ListPage`, where `ListPage` comes from `erp_devops.models.list_pages.list_page`:
  - the view is 'all' or None (every case, `reported_at` newest first), 'open' (REPORTED, CONFIRMED or FIXED, same order), or 'recently-changed' (`changed_at` newest first);
  - it then filters on `state`, `severity` and `exploited`;
  - `facets` are counted on the filtered rows: `state`, `severity` (unset left out), `exploited` ('true' or 'false') and `disclosed_month` ('YYYY-MM' of `disclosed_at`, disclosed cases only);
  - `total` is the filtered count;
  - each item is `{'advisory', 'state', 'severity', 'exploited', 'notification_due', 'notification_sent_at', 'fix', 'disclosed_at', 'changed_at', 'attention'}`, JSON values. `attention` is true when a deadline is NEAR or PASSED;
  - `next_cursor` is 'o&lt;offset>', or None on the last page;
  - a limit outside 1 to 50 raises `SEReadInvalidLimitError`, a bad cursor `SEReadInvalidCursorError`, and an unknown view `SEReadInvalidViewError`, all from `erp_devops.service.exceptions`.

**GitHub retries:** a call that raises `SEGithubNotAnsweringError` is tried again, RETRIES times at most. The last failure raises `SEVulnerabilityCaseAdvisoryNotAnsweringError`. A `SEGithubRefusedError` or a `SESecretUnreadableError` raises `SEVulnerabilityCaseAdvisoryRefusedError`, with no retry. Both keep the cause.

**Errors:** `erp_devops.service.vulnerabilities.exceptions`, grouped file `vulnerability_case_errors.py`. `SEVulnerabilityCaseError(Exception)` first, then its subclasses `SEVulnerabilityCaseAdvisoryNotAnsweringError`, `SEVulnerabilityCaseAdvisoryRefusedError`, `SEVulnerabilityCaseDisclosureBeforeFixError`, `SEVulnerabilityCaseNotFoundError`, `SEVulnerabilityCaseReportRefusedError` and `SEVulnerabilityCaseTransitionRefusedError`.

**Imports it builds on:**
- `VulnerabilityCase`, `VulnerabilityCaseDetail` and the enums of `erp_devops.models.vulnerabilities`;
- `VulnerabilityCaseOpening`, `VulnerabilityAssessment`, `VulnerabilityClosure`, `VulnerabilityFix` and `VulnerabilityCaseFilter` of `erp_devops.models.vulnerabilities.changes`;
- `VulnerabilityCaseRepository` of `erp_devops.storage.vulnerability.vulnerability_case_repository`;
- `VulnerabilityRepository.update(key, GithubAdvisoryChange)`;
- `CraDeadlineCalculator` of `erp_devops.service.vulnerabilities.cra_deadline_calculator`;
- `ActorRole` of `erp_devops.models.audit.enums`.

### <a id="k30"></a>K30: Front end: S-F25-L12 Vulnerability cases list view

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 4 | [K13](#k13), [K28](#k28), [K29](#k29) | [K32](#k32) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/lists/VulnerabilityCasesListView.vue`

**Done when:** `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass; `pnpm --filter ./frontend/devops exec vitest run` passes; the list tests of `e2e/lists/vulnerability-cases.e2e.ts` pass once task K32 adds the route (checked in K32).

**Brief:**

Build the S-F25-L12 aggregated list of the vulnerability cases. Follow `frontend/devops/src/views/triages/TriagesListView.vue` and `AggregatedList.vue`, and the landmarks of the interface, so that `e2e/lists/vulnerability-cases.e2e.ts` of task K13 passes once the route exists (task K32).

What to build:
- **KPI strip:** the count, and new this month by disclosed, from `facets.disclosed_month`.
- **Saved views:** All, Open, Recently changed.
- **Facets:** State, Severity, Exploited, each with its count. Facets other than these three are left out, because they need related records the service does not yet serve.
- **Filter chips**, each with a remove button.
- **Table columns:** Advisory, State badge, Notification, Fix, Disclosed, Severity, Exploited. A row whose `attention` is true is shown in red, with text.
- **Open >** on each row.
- **New**, for a maintainer only, from the current roles store. It asks for the advisory and the reported date, then opens the case.
- **Bulk bar** with Export: a CSV of the selected visible rows, made in the browser.
- **States:** Loading placeholders, No result with Clear filters, Empty, Error with Retry.
- **Phone:** the table scrolls sideways and the facet panel becomes a drawer.

Not built (assumption, recorded in the plan): bulk Change state, Tag, Delete, Ask about this list, the plain-words filter, and pinning or the C-09 chart.

Accessibility: named landmarks, the result count announced, and every state also given as text.

Specifications:
- S-F25-L12 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l12-vulnerability-cases.md.
- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md.
- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md: the permissions.
- Performance docs/specs/05-non-functional/performance.md.
- Security docs/specs/05-non-functional/security.md.

Interface (the tests and the code meet on it): Front end `frontend/devops`, the closed DevOps console.

**Wire API of the devops service** (snake_case JSON; errors are problem+json: 403 for a role not allowed, 404 for an unknown advisory, 409 for a refused transition, 422 for an invalid body, 502 or 503 when GitHub fails):
- `GET /v1/vulnerability-cases?view&state&severity&exploited&cursor&limit`:
  - `view` is 'all', 'open' or 'recently-changed', and `limit` is 50 at most;
  - answers `{items: [{advisory, state, severity|null, exploited, notification_due|null, notification_sent_at|null, fix|null, disclosed_at|null, changed_at, attention}], next_cursor|null, total, facets: {state: {...}, severity: {...}, exploited: {'true': n, 'false': n}, disclosed_month: {'YYYY-MM': n}}}`.
- `POST /v1/vulnerability-cases` with `{advisory, reported_at}`: answers 201 with the detail.
- `GET /v1/vulnerability-cases/{advisory}` answers the detail: `{case: {advisory, state, severity|null, exploited, reported_at, confirmed_at, exploited_at, closed_at, closure_reason, fix, fix_released_at, failing_test, early_warning_sent_at, notification_sent_at, final_report_sent_at, disclosed_at, changed_at, changed_by|null}, deadlines: [{kind, due, done_at|null, status}], history: [case, ...], actions: [action, ...]}`.
- `PATCH /v1/vulnerability-cases/{advisory}` with `{severity, exploited}`.
- `POST /v1/vulnerability-cases/{advisory}/confirm` with `{severity, exploited}`.
- `POST .../close` with `{reason}`.
- `POST .../reports/{early-warning|notification|final-report}`.
- `POST .../fix` with `{release, released_at, failing_test}`.
- `POST .../disclose`.
- Each change answers the detail.

**Values:**
- state: 'reported', 'confirmed', 'closed', 'fixed', 'disclosed';
- severity: 'critical', 'high', 'medium', 'low';
- deadline kind: 'early-warning', 'notification', 'final-report', 'disclosure';
- deadline status: 'pending', 'near', 'passed', 'done';
- actions: 'assess', 'confirm', 'close', 'send-early-warning', 'send-notification', 'send-final-report', 'fix', 'disclose'.

**1. `src/api/types/vulnerabilities.ts`** exports:
- The string unions `VulnerabilityCaseState`, `VulnerabilitySeverity`, `VulnerabilityDeadlineKind`, `VulnerabilityDeadlineStatus`, `VulnerabilityReportKind` ('early-warning' | 'notification' | 'final-report'), `VulnerabilityCaseAction` and `VulnerabilityCaseView` ('all' | 'open' | 'recently-changed').
- `interface VulnerabilityCase`, the camelCase fields of `case`: `advisory`, `state`, `severity: VulnerabilitySeverity | null`, `exploited: boolean`, `reportedAt: string`, `confirmedAt`, `exploitedAt`, `closedAt`, `closureReason`, `fix`, `fixReleasedAt`, `failingTest`, `earlyWarningSentAt`, `notificationSentAt`, `finalReportSentAt` and `disclosedAt` (each `string | null`), `changedAt: string`, `changedBy: string | null`.
- `interface VulnerabilityDeadline { kind; due: string; doneAt: string | null; status }`.
- `interface VulnerabilityCaseDetail { case: VulnerabilityCase; deadlines: VulnerabilityDeadline[]; history: VulnerabilityCase[]; actions: VulnerabilityCaseAction[] }`.
- `interface VulnerabilityCaseRow { advisory; state; severity: ... | null; exploited: boolean; notificationDue: string | null; notificationSentAt: string | null; fix: string | null; disclosedAt: string | null; changedAt: string; attention: boolean }`.
- `interface VulnerabilityCasePage { items: VulnerabilityCaseRow[]; total: number; facets: Record<string, Record<string, number>>; nextCursor: string | null }`.
- `interface VulnerabilityCaseQuery { view?; state?; severity?; exploited?: boolean; cursor?: string; limit?: number }`.
- `interface VulnerabilityAssessment { severity: VulnerabilitySeverity; exploited: boolean }`.
- `interface VulnerabilityFix { release: string; releasedAt: string; failingTest: string }`.
- `interface VulnerabilitiesClientOptions { baseUrl?: string; fetch?: typeof fetch }`.
- The snake_case wire types.

**2. `src/api/vulnerabilitiesClient.ts`** exports `interface VulnerabilitiesClient` and `function createVulnerabilitiesClient(options?: VulnerabilitiesClientOptions): VulnerabilitiesClient`.
- The client's methods:
  - `listCases(query: VulnerabilityCaseQuery): Promise<VulnerabilityCasePage>` sends limit 50 by default.
  - `getCase(advisory: string): Promise<VulnerabilityCaseDetail>`.
  - `openCase(advisory: string, reportedAt: string): Promise<VulnerabilityCaseDetail>`.
  - `assess(advisory: string, assessment: VulnerabilityAssessment)`, `confirm(advisory: string, assessment: VulnerabilityAssessment)`, `close(advisory: string, reason: string)`, `sendReport(advisory: string, kind: VulnerabilityReportKind)`, `fix(advisory: string, fix: VulnerabilityFix)` and `disclose(advisory: string)`, each returning `Promise<VulnerabilityCaseDetail>`.
- It retries once on a network failure or a 5xx, never on a 4xx, then rejects with `toApiError` of `@simpleerp/api-client`, as `src/api/triagesClient.ts` does. Advisories are encoded with `encodeURIComponent`.

**3. `src/stores/vulnerabilityCaseList.ts`** exports `useVulnerabilityCaseListStore = defineStore('vulnerabilityCaseList', ...)`.
- State: `client: VulnerabilitiesClient | null`, `rows: VulnerabilityCaseRow[]`, `total: number`, `facets`, `nextCursor: string | null`, `view: VulnerabilityCaseView` (default 'all'), `filters: { state?; severity?; exploited?: boolean }`, `status: 'idle' | 'loading' | 'ready' | 'error'`, `selected: string[]`.
- Actions: `init(client)`, `load(): Promise<void>` (the first page), `loadMore(): Promise<void>`, `setView(view)`, `setFilter(name: 'state' | 'severity' | 'exploited', value)`, `clearFilters()`, `toggleSelected(advisory)`, and `newThisMonth(now: Date): number`, which reads `facets.disclosed_month` for the month of `now`.
- It builds `createVulnerabilitiesClient()` when `init` was not called.

**4. `src/stores/vulnerabilityCase.ts`** exports `useVulnerabilityCaseStore = defineStore('vulnerabilityCase', ...)`.
- State: `client`, `detail: VulnerabilityCaseDetail | null`, `status: 'idle' | 'loading' | 'ready' | 'notFound' | 'error'`, `saving: boolean`, `actionError: unknown | null`.
- Actions: `init(client)`, `load(advisory)`, `assess(assessment)`, `confirm(assessment)`, `close(reason)`, `sendReport(kind)`, `fix(fix)` and `disclose()`.
- Each acts on `detail.case.advisory` and replaces `detail` with the answer. On failure it sets `actionError` and leaves `detail` unchanged, so what was typed stays on the screen.

**5. Routes** go in `src/views/lists/listRoutes.ts`, never in `src/router/routes.ts`:
- `{ path: '/vulnerability-cases', name: 'vulnerability-cases', component: VulnerabilityCasesListView, meta: { titleKey: 'vulnerabilities.list.title', roles: ['maintainer', 'hosting_engineer'] } }`;
- `{ path: '/vulnerability-cases/:advisory', name: 'vulnerability-case', component: VulnerabilityCaseView, meta: { titleKey: 'vulnerabilities.case.title', roles: ['maintainer', 'hosting_engineer'] } }`.
- The views are lazily imported from `src/views/lists/VulnerabilityCasesListView.vue` and `src/views/vulnerabilities/VulnerabilityCaseView.vue`.

**6. Landmarks.**
- The list, as on S-F25-L11:
  - `region` 'KPI strip' and `region` 'Facets', each `aria-busy='true'` while loading;
  - a `table` that is `aria-busy` while loading, with column headers from `vulnerabilities.list.column.*`;
  - a `status` holding `vulnerabilities.list.resultCount`;
  - a link 'vulnerabilities.list.open' on each row;
  - facet checkboxes labelled with the value text and its count;
  - chips with a remove button;
  - a bulk bar when rows are selected, with the button 'vulnerabilities.list.export' (a CSV of the selected rows, made in the browser);
  - the button 'vulnerabilities.list.new' for a maintainer only;
  - the error state with 'vulnerabilities.list.retry'.
- The case view:
  - `h1` 'vulnerabilities.case.title';
  - the severity and exploited fields;
  - a `region` named 'vulnerabilities.case.deadlines', with one row per deadline: its label, 'vulnerabilities.case.due', 'vulnerabilities.case.sent' when done, and its status text. A row that is near or passed is styled as danger and carries the text 'vulnerabilities.case.status.near' or '...passed';
  - the fix row;
  - a state badge with 'vulnerabilities.state.&lt;state>';
  - the history as a timeline under 'vulnerabilities.case.history';
  - buttons named with 'vulnerabilities.case.action.*', shown when the detail's `actions` hold them, and disabled for a hosting engineer, who also sees 'vulnerabilities.case.readOnly';
  - offline: the existing `OfflineBanner` (`src/components/states/`, through `useConnection`) shows, and every button is disabled;
  - loading: the frame and title at once, `PlaceholderRows` that are `aria-busy`, and `LoadProgress` after 1 s;
  - the empty state 'vulnerabilities.case.empty' for a 404.

**7. Locale files** `src/locales/en/vulnerabilities.json` and `src/locales/fr/vulnerabilities.json` hold the same keys, under one top key `vulnerabilities`:
- `list.title`, `list.view.all`, `list.view.open`, `list.view.recentlyChanged`;
- `list.column.advisory`, `.state`, `.notification`, `.fix`, `.disclosed`, `.severity`, `.exploited`;
- `list.kpi.count`, `list.kpi.newThisMonth`;
- `list.facet.state`, `.severity`, `.exploited`;
- `list.resultCount` ('{count} of {total} results'), `list.noResult` ('Nothing matches these filters'), `list.clearFilters`, `list.empty`, `list.new`, `list.export`, `list.error`, `list.retry`, `list.open` ('Open');
- `state.reported`, `.confirmed`, `.closed`, `.fixed`, `.disclosed`;
- `severity.critical`, `.high`, `.medium`, `.low`;
- `exploited.yes`, `exploited.no`;
- `case.title` ('Vulnerability case (private)'), `case.severity`, `case.exploited`, `case.deadlines`;
- `case.deadline.earlyWarning`, `.notification`, `.finalReport`, `.disclosure`;
- `case.due` ('due {date}'), `case.sent` ('sent {date}');
- `case.status.pending`, `.near`, `.passed`, `.done`;
- `case.fix`, `case.fixReleased` ('{release} released {date}'), `case.release`, `case.releasedAt`, `case.failingTest`, `case.closureReason`;
- `case.action.assess`, `.confirm`, `.close`, `.sendEarlyWarning`, `.sendNotification`, `.sendFinalReport`, `.fix`, `.disclose` ('Publish advisory');
- `case.afterFix` ('(after the fix)'), `case.history`, `case.readOnly`, `case.empty`, `case.loading`, `case.error`, `case.refused`.

### <a id="k31"></a>K31: Front end: S-F25-22 Vulnerability case view

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 4 | [K13](#k13), [K28](#k28), [K29](#k29) | [K32](#k32) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/vulnerabilities/VulnerabilityCaseView.vue`
- `frontend/devops/src/views/vulnerabilities/VulnerabilityDeadlineRows.vue`
- `frontend/devops/src/views/vulnerabilities/VulnerabilityCaseActions.vue`

**Done when:** `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass; `pnpm --filter ./frontend/devops exec vitest run` passes; the case tests of `e2e/vulnerabilities/vulnerability-case.e2e.ts` pass once task K32 adds the route (checked in K32).

**Brief:**

Build the S-F25-22 vulnerability case screen, following its wireframe, its four state mock-ups (`docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-22-vulnerability-case-{empty-desktop,loading-desktop,read-only-desktop,offline-phone}.html`) and the landmarks of the interface, so that `e2e/vulnerabilities/vulnerability-case.e2e.ts` of task K13 passes once the route exists (task K32).

What the screen shows:
- **Header:** 'Vulnerability case (private)', the severity, exploited yes or no, and the state badge.
- **`VulnerabilityDeadlineRows.vue`:** one row per deadline (early warning, notification, final report, disclosure), each with its due date, its sent date and its status text. A near or passed deadline shows in red with text (the Error state).
- **The fix row:** '3.4.1 released 2026-11-14'.
- **The history**, as a C-14 timeline.
- **`VulnerabilityCaseActions.vue`:** the actions of the detail's `actions`:
  - Confirm and Assess, with severity and exploited;
  - Close, with a reason;
  - the three Send buttons;
  - Fix, with the release, the released date and the failing-test link (BR-F25-08);
  - Publish advisory '(after the fix)'.

Rules for the actions:
- They are disabled for a hosting engineer, who also sees the read-only notice.
- When offline, the `OfflineBanner` shows, every action is disabled, and nothing is queued.
- Loading shows the frame and the title at once with placeholder rows, and LoadProgress after 1 s.
- A 404 shows the empty state.
- A refused action (409) or a GitHub failure shows the error and keeps what was typed.

Use the existing `src/components/states/` components and `src/composables/useConnection.ts`, and the current roles store `src/stores/currentRoles.ts`.

Accessibility: keyboard order follows the reading order, every control has a visible label, states are given as text, and status changes are announced.

Specifications:
- S-F25-22 docs/specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md.
- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md.
- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md.
- BR-F25-08 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md.
- BR-F25-12 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md.
- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md.
- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md.
- Performance docs/specs/05-non-functional/performance.md.

Interface (the tests and the code meet on it): Front end `frontend/devops`, the closed DevOps console.

**Wire API of the devops service** (snake_case JSON; errors are problem+json: 403 for a role not allowed, 404 for an unknown advisory, 409 for a refused transition, 422 for an invalid body, 502 or 503 when GitHub fails):
- `GET /v1/vulnerability-cases?view&state&severity&exploited&cursor&limit`:
  - `view` is 'all', 'open' or 'recently-changed', and `limit` is 50 at most;
  - answers `{items: [{advisory, state, severity|null, exploited, notification_due|null, notification_sent_at|null, fix|null, disclosed_at|null, changed_at, attention}], next_cursor|null, total, facets: {state: {...}, severity: {...}, exploited: {'true': n, 'false': n}, disclosed_month: {'YYYY-MM': n}}}`.
- `POST /v1/vulnerability-cases` with `{advisory, reported_at}`: answers 201 with the detail.
- `GET /v1/vulnerability-cases/{advisory}` answers the detail: `{case: {advisory, state, severity|null, exploited, reported_at, confirmed_at, exploited_at, closed_at, closure_reason, fix, fix_released_at, failing_test, early_warning_sent_at, notification_sent_at, final_report_sent_at, disclosed_at, changed_at, changed_by|null}, deadlines: [{kind, due, done_at|null, status}], history: [case, ...], actions: [action, ...]}`.
- `PATCH /v1/vulnerability-cases/{advisory}` with `{severity, exploited}`.
- `POST /v1/vulnerability-cases/{advisory}/confirm` with `{severity, exploited}`.
- `POST .../close` with `{reason}`.
- `POST .../reports/{early-warning|notification|final-report}`.
- `POST .../fix` with `{release, released_at, failing_test}`.
- `POST .../disclose`.
- Each change answers the detail.

**Values:**
- state: 'reported', 'confirmed', 'closed', 'fixed', 'disclosed';
- severity: 'critical', 'high', 'medium', 'low';
- deadline kind: 'early-warning', 'notification', 'final-report', 'disclosure';
- deadline status: 'pending', 'near', 'passed', 'done';
- actions: 'assess', 'confirm', 'close', 'send-early-warning', 'send-notification', 'send-final-report', 'fix', 'disclose'.

**1. `src/api/types/vulnerabilities.ts`** exports:
- The string unions `VulnerabilityCaseState`, `VulnerabilitySeverity`, `VulnerabilityDeadlineKind`, `VulnerabilityDeadlineStatus`, `VulnerabilityReportKind` ('early-warning' | 'notification' | 'final-report'), `VulnerabilityCaseAction` and `VulnerabilityCaseView` ('all' | 'open' | 'recently-changed').
- `interface VulnerabilityCase`, the camelCase fields of `case`: `advisory`, `state`, `severity: VulnerabilitySeverity | null`, `exploited: boolean`, `reportedAt: string`, `confirmedAt`, `exploitedAt`, `closedAt`, `closureReason`, `fix`, `fixReleasedAt`, `failingTest`, `earlyWarningSentAt`, `notificationSentAt`, `finalReportSentAt` and `disclosedAt` (each `string | null`), `changedAt: string`, `changedBy: string | null`.
- `interface VulnerabilityDeadline { kind; due: string; doneAt: string | null; status }`.
- `interface VulnerabilityCaseDetail { case: VulnerabilityCase; deadlines: VulnerabilityDeadline[]; history: VulnerabilityCase[]; actions: VulnerabilityCaseAction[] }`.
- `interface VulnerabilityCaseRow { advisory; state; severity: ... | null; exploited: boolean; notificationDue: string | null; notificationSentAt: string | null; fix: string | null; disclosedAt: string | null; changedAt: string; attention: boolean }`.
- `interface VulnerabilityCasePage { items: VulnerabilityCaseRow[]; total: number; facets: Record<string, Record<string, number>>; nextCursor: string | null }`.
- `interface VulnerabilityCaseQuery { view?; state?; severity?; exploited?: boolean; cursor?: string; limit?: number }`.
- `interface VulnerabilityAssessment { severity: VulnerabilitySeverity; exploited: boolean }`.
- `interface VulnerabilityFix { release: string; releasedAt: string; failingTest: string }`.
- `interface VulnerabilitiesClientOptions { baseUrl?: string; fetch?: typeof fetch }`.
- The snake_case wire types.

**2. `src/api/vulnerabilitiesClient.ts`** exports `interface VulnerabilitiesClient` and `function createVulnerabilitiesClient(options?: VulnerabilitiesClientOptions): VulnerabilitiesClient`.
- The client's methods:
  - `listCases(query: VulnerabilityCaseQuery): Promise<VulnerabilityCasePage>` sends limit 50 by default.
  - `getCase(advisory: string): Promise<VulnerabilityCaseDetail>`.
  - `openCase(advisory: string, reportedAt: string): Promise<VulnerabilityCaseDetail>`.
  - `assess(advisory: string, assessment: VulnerabilityAssessment)`, `confirm(advisory: string, assessment: VulnerabilityAssessment)`, `close(advisory: string, reason: string)`, `sendReport(advisory: string, kind: VulnerabilityReportKind)`, `fix(advisory: string, fix: VulnerabilityFix)` and `disclose(advisory: string)`, each returning `Promise<VulnerabilityCaseDetail>`.
- It retries once on a network failure or a 5xx, never on a 4xx, then rejects with `toApiError` of `@simpleerp/api-client`, as `src/api/triagesClient.ts` does. Advisories are encoded with `encodeURIComponent`.

**3. `src/stores/vulnerabilityCaseList.ts`** exports `useVulnerabilityCaseListStore = defineStore('vulnerabilityCaseList', ...)`.
- State: `client: VulnerabilitiesClient | null`, `rows: VulnerabilityCaseRow[]`, `total: number`, `facets`, `nextCursor: string | null`, `view: VulnerabilityCaseView` (default 'all'), `filters: { state?; severity?; exploited?: boolean }`, `status: 'idle' | 'loading' | 'ready' | 'error'`, `selected: string[]`.
- Actions: `init(client)`, `load(): Promise<void>` (the first page), `loadMore(): Promise<void>`, `setView(view)`, `setFilter(name: 'state' | 'severity' | 'exploited', value)`, `clearFilters()`, `toggleSelected(advisory)`, and `newThisMonth(now: Date): number`, which reads `facets.disclosed_month` for the month of `now`.
- It builds `createVulnerabilitiesClient()` when `init` was not called.

**4. `src/stores/vulnerabilityCase.ts`** exports `useVulnerabilityCaseStore = defineStore('vulnerabilityCase', ...)`.
- State: `client`, `detail: VulnerabilityCaseDetail | null`, `status: 'idle' | 'loading' | 'ready' | 'notFound' | 'error'`, `saving: boolean`, `actionError: unknown | null`.
- Actions: `init(client)`, `load(advisory)`, `assess(assessment)`, `confirm(assessment)`, `close(reason)`, `sendReport(kind)`, `fix(fix)` and `disclose()`.
- Each acts on `detail.case.advisory` and replaces `detail` with the answer. On failure it sets `actionError` and leaves `detail` unchanged, so what was typed stays on the screen.

**5. Routes** go in `src/views/lists/listRoutes.ts`, never in `src/router/routes.ts`:
- `{ path: '/vulnerability-cases', name: 'vulnerability-cases', component: VulnerabilityCasesListView, meta: { titleKey: 'vulnerabilities.list.title', roles: ['maintainer', 'hosting_engineer'] } }`;
- `{ path: '/vulnerability-cases/:advisory', name: 'vulnerability-case', component: VulnerabilityCaseView, meta: { titleKey: 'vulnerabilities.case.title', roles: ['maintainer', 'hosting_engineer'] } }`.
- The views are lazily imported from `src/views/lists/VulnerabilityCasesListView.vue` and `src/views/vulnerabilities/VulnerabilityCaseView.vue`.

**6. Landmarks.**
- The list, as on S-F25-L11:
  - `region` 'KPI strip' and `region` 'Facets', each `aria-busy='true'` while loading;
  - a `table` that is `aria-busy` while loading, with column headers from `vulnerabilities.list.column.*`;
  - a `status` holding `vulnerabilities.list.resultCount`;
  - a link 'vulnerabilities.list.open' on each row;
  - facet checkboxes labelled with the value text and its count;
  - chips with a remove button;
  - a bulk bar when rows are selected, with the button 'vulnerabilities.list.export' (a CSV of the selected rows, made in the browser);
  - the button 'vulnerabilities.list.new' for a maintainer only;
  - the error state with 'vulnerabilities.list.retry'.
- The case view:
  - `h1` 'vulnerabilities.case.title';
  - the severity and exploited fields;
  - a `region` named 'vulnerabilities.case.deadlines', with one row per deadline: its label, 'vulnerabilities.case.due', 'vulnerabilities.case.sent' when done, and its status text. A row that is near or passed is styled as danger and carries the text 'vulnerabilities.case.status.near' or '...passed';
  - the fix row;
  - a state badge with 'vulnerabilities.state.&lt;state>';
  - the history as a timeline under 'vulnerabilities.case.history';
  - buttons named with 'vulnerabilities.case.action.*', shown when the detail's `actions` hold them, and disabled for a hosting engineer, who also sees 'vulnerabilities.case.readOnly';
  - offline: the existing `OfflineBanner` (`src/components/states/`, through `useConnection`) shows, and every button is disabled;
  - loading: the frame and title at once, `PlaceholderRows` that are `aria-busy`, and `LoadProgress` after 1 s;
  - the empty state 'vulnerabilities.case.empty' for a 404.

**7. Locale files** `src/locales/en/vulnerabilities.json` and `src/locales/fr/vulnerabilities.json` hold the same keys, under one top key `vulnerabilities`:
- `list.title`, `list.view.all`, `list.view.open`, `list.view.recentlyChanged`;
- `list.column.advisory`, `.state`, `.notification`, `.fix`, `.disclosed`, `.severity`, `.exploited`;
- `list.kpi.count`, `list.kpi.newThisMonth`;
- `list.facet.state`, `.severity`, `.exploited`;
- `list.resultCount` ('{count} of {total} results'), `list.noResult` ('Nothing matches these filters'), `list.clearFilters`, `list.empty`, `list.new`, `list.export`, `list.error`, `list.retry`, `list.open` ('Open');
- `state.reported`, `.confirmed`, `.closed`, `.fixed`, `.disclosed`;
- `severity.critical`, `.high`, `.medium`, `.low`;
- `exploited.yes`, `exploited.no`;
- `case.title` ('Vulnerability case (private)'), `case.severity`, `case.exploited`, `case.deadlines`;
- `case.deadline.earlyWarning`, `.notification`, `.finalReport`, `.disclosure`;
- `case.due` ('due {date}'), `case.sent` ('sent {date}');
- `case.status.pending`, `.near`, `.passed`, `.done`;
- `case.fix`, `case.fixReleased` ('{release} released {date}'), `case.release`, `case.releasedAt`, `case.failingTest`, `case.closureReason`;
- `case.action.assess`, `.confirm`, `.close`, `.sendEarlyWarning`, `.sendNotification`, `.sendFinalReport`, `.fix`, `.disclose` ('Publish advisory');
- `case.afterFix` ('(after the fix)'), `case.history`, `case.readOnly`, `case.empty`, `case.loading`, `case.error`, `case.refused`.

### <a id="k23"></a>K23: Service: deadline alerts, the alert job, its factory and the service assembly

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K09](#k09), [K22](#k22) | [K25](#k25), [K26](#k26), [K33](#k33) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/vulnerabilities/vulnerability_alert_service.py`
- `backend/devops/src/erp_devops/service/vulnerabilities/vulnerability_alert_job.py`
- `backend/devops/src/erp_devops/service/vulnerabilities/vulnerability_services.py`
- `backend/devops/src/erp_devops/service/factories/vulnerabilities/__init__.py`
- `backend/devops/src/erp_devops/service/factories/vulnerabilities/vulnerability_alert_job_factory.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/vulnerabilities backend/devops/tests/service/factories -n 2` passes; `uv run ruff check backend/devops` and `uv run ruff format --check` on the files pass; `uv run mypy backend/devops/src` passes; `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement the maintainers' alert before each CRA deadline (acceptance criterion 6), so that the tests of task K09 pass:
- `VulnerabilityAlertService`: one service per entity, for the alert (D576);
- `VulnerabilityAlertJob`: an `AsyncRunnable` that the lifespan runs beside the service (AGENT.md 'Layout' and 'Lifecycle and factories');
- its `VulnerabilityAlertJobFactory`, the only caller of the job's constructor;
- `VulnerabilityServices`, which assembles the repositories and services so that `api` never imports `storage`, as `BudgetServices` does.

`service/vulnerabilities` ends at exactly five Python files.

The alert is recorded once per deadline and status, listed through `/v1/vulnerability-alerts`, shown in red on S-F25-22, and logged at WARNING. No email or GitHub message is sent: there is no notification channel in this service yet.

Specifications:
- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md, E2.
- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md: error flow 3e and the notifications.
- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md.
- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md.
- D438 docs/specs/06-decisions/technical/d438-repository-layout.md.

Interface (the tests and the code meet on it): 1. `erp_devops.service.vulnerabilities.vulnerability_alert_service.VulnerabilityAlertService(BaseService[VulnerabilityAlert, Tuple[str, VulnerabilityDeadlineKind, VulnerabilityDeadlineStatus], VulnerabilityAlert, NoPayload, PageFilter])`.
- ClassVars: `LIMIT_MIN: ClassVar[int] = 1`, `LIMIT_MAX: ClassVar[int] = 50`, `CURSOR_PREFIX: ClassVar[str] = 'o'`.
- `def __init__(self, alerts: VulnerabilityAlertRepository, cases: VulnerabilityCaseRepository, calculator: CraDeadlineCalculator, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None`. The clock defaults to `datetime.now(UTC)`.
- `async def raise_alerts(self) -> List[VulnerabilityAlert]`:
  - for every case of `cases.list(NoPayload())` that is not CLOSED, it stores each alert of `calculator.due_alerts(case, clock())` through `alerts.add`;
  - it returns only the alerts newly stored, and logs each of them at WARNING with the advisory, the kind, the status and the due time;
  - it ends with an INFO count.
- `async def create(self, payload: VulnerabilityAlert) -> VulnerabilityAlert`: stores the alert through `add` and returns it.
- `async def get(self, key) -> Optional[VulnerabilityAlert]`: `alerts.read(key)`.
- `async def list(self, query: PageFilter) -> ListPage`:
  - alerts newest first, each item `{'advisory', 'kind', 'status', 'due', 'raised_at'}` in JSON mode;
  - `total` is `alerts.count()`, and `facets` are `kind` and `status` counted over every alert;
  - `next_cursor` is 'o&lt;offset>';
  - a bad limit raises `SEReadInvalidLimitError` and a bad cursor `SEReadInvalidCursorError`.
- `async def update(...)` and `async def delete(...)`: always raise `SEOperationNotSupportedError`.

2. `erp_devops.service.vulnerabilities.vulnerability_alert_job.VulnerabilityAlertJob(AsyncRunnable)`, whose base is `erp_devops.lifecycle.runnables.async_runnable.AsyncRunnable`.
- `def __init__(self, alerts: VulnerabilityAlertService, interval_s: float, logger: Optional[Logger] = None) -> None`.
- Attributes: `alerts`, `interval_s`, `stop: Optional[asyncio.Event]` (None before `initialize`), `checks_count: int = 0`, `raised_count: int = 0`.
- `async def initialize(self) -> None`: creates `stop`.
- `async def run(self) -> None`:
  - loops until `stop` is set: it awaits `alerts.raise_alerts()`, adds 1 to `checks_count` and the number of new alerts to `raised_count`, then waits `interval_s` seconds or until `stop` is set;
  - any `Exception` of a check is logged at ERROR with its type name only, and the loop goes on: this is the one broad except, because a failed check must not end the job;
  - it returns once `stop` is set.
- `async def close(self) -> None`: sets `stop`, and is safe before `initialize`.

3. `erp_devops.service.factories.vulnerabilities.vulnerability_alert_job_factory.VulnerabilityAlertJobFactory(RunnableFactory[VulnerabilityAlertJob])`, whose base is `erp_devops.lifecycle.factories.runnable_factory.RunnableFactory`.
- `def __init__(self, alerts: VulnerabilityAlertService, interval_s: float, logger: Optional[Logger] = None) -> None`, which calls `super().__init__(logger)`.
- `def create(self) -> VulnerabilityAlertJob`: the only place that calls the job's constructor.

4. `erp_devops.service.vulnerabilities.vulnerability_services.VulnerabilityServices`: builds the repositories and the services, so that the api layer never imports storage.
- `def __init__(self, store: StoreConfig, config: VulnerabilitiesConfig, github: GithubAppConfig, secrets_dir: Path, logger: Optional[Logger] = None) -> None`.
- Its attributes:
  - `cases`: a `VulnerabilityCaseRepository` at `Path(store.runs_path).parent / 'vulnerability_cases.jsonl'`;
  - `alerts`: a `VulnerabilityAlertRepository` at `Path(store.runs_path).parent / 'vulnerability_alerts.jsonl'`;
  - `advisories`: a `VulnerabilityRepository(github, secrets_dir)`;
  - `calculator`: a `CraDeadlineCalculator(config)`;
  - `case_service`: a `VulnerabilityCaseService`;
  - `alert_service`: a `VulnerabilityAlertService`;
  - `alert_job_factory`: a `VulnerabilityAlertJobFactory(alert_service, config.alert_check_interval_s)`.
- `StoreConfig` comes from `erp_devops.models.store.store_config` and `GithubAppConfig` from `erp_devops.models.github_app_configs.github_app_config`.

### <a id="k24"></a>K24: Service: the intake opens the vulnerability case from its private advisory

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K10](#k10), [K22](#k22) | [K26](#k26), [K33](#k33) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/request/request.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/request backend/devops/tests/api/v1/intake -n 2` passes; `uv run ruff check backend/devops` and `uv run ruff format --check` on the file pass; `uv run mypy backend/devops/src` passes.

**Brief:**

Make the intake open a Reported vulnerability case once it has filed a private advisory, so that the tests of task K10 pass and every existing test of `backend/devops/tests/service/request/` and `backend/devops/tests/api/v1/intake/` still does.

Add the keyword argument `cases`, and a private async helper called at the end of `_file_advisory`. Log at the levels of the interface. Document the new behaviour under `Notes:` in the class docstring, citing E-F25-12 and BR-F25-12.

The report itself, its private advisory and its sanitising are T1.08's and stay as they are (out of scope in the ticket).

Specifications:
- BR-F25-12 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md.
- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md.
- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md.
- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md.

Interface (the tests and the code meet on it): `erp_devops.service.request.request_service.RequestService` (existing).

1. Its constructor gains one keyword argument, after `vulnerabilities` and before `logger`: `def __init__(self, intake: IntakeConfig, github: GithubAppConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, cases: Optional[VulnerabilityCaseService] = None, logger: Optional[Logger] = None) -> None`. It is stored as `self.cases`.

2. In `_file_advisory`, once the advisory is filed and the record stored with its `advisory_id`:
- when `self.cases` is set and `advisory.ghsa_id` is not empty, it awaits `self.cases.create(VulnerabilityCaseOpening(advisory=advisory.ghsa_id, reported_at=datetime.now(UTC)))`;
- an empty `ghsa_id` opens no case and logs a WARNING;
- an `SEVulnerabilityCaseError`, an `SEVulnerabilityStorageError`, an `SEJsonLinesFileUnreadableError` or an `SEJsonLinesFileUnwritableError` raised by the opening is logged at ERROR with its type name only. It does not fail the submission, which stays received, and a maintainer opens the case from S-F25-L12's New action.

3. A submission already filed is not filed again, so no second case is opened. A security report never creates a public issue (unchanged).

4. `VulnerabilityCaseService.create(payload: VulnerabilityCaseOpening) -> VulnerabilityCaseDetail` is idempotent per advisory, as task K08's interface fixes it. `VulnerabilityCaseOpening(advisory: str, reported_at: datetime)` is in `erp_devops.models.vulnerabilities.changes.vulnerability_case_opening`.

### <a id="k32"></a>K32: Front end: routes of the vulnerability screens

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 5 | [K13](#k13), [K30](#k30), [K31](#k31) | none |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/lists/listRoutes.ts`

**Done when:** `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass; `pnpm --filter ./frontend/devops exec vitest run` passes; `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts e2e/lists/vulnerability-cases.e2e.ts e2e/vulnerabilities/vulnerability-case.e2e.ts` passes against the images of `compose.e2e.yaml` (acceptance criterion 9).

**Brief:**

Add the two routes of the vulnerability screens to `frontend/devops/src/views/lists/listRoutes.ts`, which `src/router/routes.ts` already spreads, with the paths, names and meta of the interface. Update its doc comment to name S-F25-L12 and S-F25-22.

Do not touch `src/router/routes.ts`, `src/navigation/items.ts` or `src/shell/AppShell.vue`: open ticket T1.32 holds them. The menu entry 'DevOps agents (hosted edition) > Vulnerability cases' is left to a follow-up once T1.32 is done (see the assumptions).

Then run the two Playwright files of task K13 against the images of `compose.e2e.yaml`, and fix only the views if a test fails. If a test needs a change outside your file, report it in `blocked_by` with the owning task (K30, K31, K28 or K13).

Specifications:
- S-F25-L12 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l12-vulnerability-cases.md: the entry points and Row opens.
- S-F25-22 docs/specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md: the entry points.
- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md: the permissions.

Interface (the tests and the code meet on it): Front end `frontend/devops`, the closed DevOps console.

**Wire API of the devops service** (snake_case JSON; errors are problem+json: 403 for a role not allowed, 404 for an unknown advisory, 409 for a refused transition, 422 for an invalid body, 502 or 503 when GitHub fails):
- `GET /v1/vulnerability-cases?view&state&severity&exploited&cursor&limit`:
  - `view` is 'all', 'open' or 'recently-changed', and `limit` is 50 at most;
  - answers `{items: [{advisory, state, severity|null, exploited, notification_due|null, notification_sent_at|null, fix|null, disclosed_at|null, changed_at, attention}], next_cursor|null, total, facets: {state: {...}, severity: {...}, exploited: {'true': n, 'false': n}, disclosed_month: {'YYYY-MM': n}}}`.
- `POST /v1/vulnerability-cases` with `{advisory, reported_at}`: answers 201 with the detail.
- `GET /v1/vulnerability-cases/{advisory}` answers the detail: `{case: {advisory, state, severity|null, exploited, reported_at, confirmed_at, exploited_at, closed_at, closure_reason, fix, fix_released_at, failing_test, early_warning_sent_at, notification_sent_at, final_report_sent_at, disclosed_at, changed_at, changed_by|null}, deadlines: [{kind, due, done_at|null, status}], history: [case, ...], actions: [action, ...]}`.
- `PATCH /v1/vulnerability-cases/{advisory}` with `{severity, exploited}`.
- `POST /v1/vulnerability-cases/{advisory}/confirm` with `{severity, exploited}`.
- `POST .../close` with `{reason}`.
- `POST .../reports/{early-warning|notification|final-report}`.
- `POST .../fix` with `{release, released_at, failing_test}`.
- `POST .../disclose`.
- Each change answers the detail.

**Values:**
- state: 'reported', 'confirmed', 'closed', 'fixed', 'disclosed';
- severity: 'critical', 'high', 'medium', 'low';
- deadline kind: 'early-warning', 'notification', 'final-report', 'disclosure';
- deadline status: 'pending', 'near', 'passed', 'done';
- actions: 'assess', 'confirm', 'close', 'send-early-warning', 'send-notification', 'send-final-report', 'fix', 'disclose'.

**1. `src/api/types/vulnerabilities.ts`** exports:
- The string unions `VulnerabilityCaseState`, `VulnerabilitySeverity`, `VulnerabilityDeadlineKind`, `VulnerabilityDeadlineStatus`, `VulnerabilityReportKind` ('early-warning' | 'notification' | 'final-report'), `VulnerabilityCaseAction` and `VulnerabilityCaseView` ('all' | 'open' | 'recently-changed').
- `interface VulnerabilityCase`, the camelCase fields of `case`: `advisory`, `state`, `severity: VulnerabilitySeverity | null`, `exploited: boolean`, `reportedAt: string`, `confirmedAt`, `exploitedAt`, `closedAt`, `closureReason`, `fix`, `fixReleasedAt`, `failingTest`, `earlyWarningSentAt`, `notificationSentAt`, `finalReportSentAt` and `disclosedAt` (each `string | null`), `changedAt: string`, `changedBy: string | null`.
- `interface VulnerabilityDeadline { kind; due: string; doneAt: string | null; status }`.
- `interface VulnerabilityCaseDetail { case: VulnerabilityCase; deadlines: VulnerabilityDeadline[]; history: VulnerabilityCase[]; actions: VulnerabilityCaseAction[] }`.
- `interface VulnerabilityCaseRow { advisory; state; severity: ... | null; exploited: boolean; notificationDue: string | null; notificationSentAt: string | null; fix: string | null; disclosedAt: string | null; changedAt: string; attention: boolean }`.
- `interface VulnerabilityCasePage { items: VulnerabilityCaseRow[]; total: number; facets: Record<string, Record<string, number>>; nextCursor: string | null }`.
- `interface VulnerabilityCaseQuery { view?; state?; severity?; exploited?: boolean; cursor?: string; limit?: number }`.
- `interface VulnerabilityAssessment { severity: VulnerabilitySeverity; exploited: boolean }`.
- `interface VulnerabilityFix { release: string; releasedAt: string; failingTest: string }`.
- `interface VulnerabilitiesClientOptions { baseUrl?: string; fetch?: typeof fetch }`.
- The snake_case wire types.

**2. `src/api/vulnerabilitiesClient.ts`** exports `interface VulnerabilitiesClient` and `function createVulnerabilitiesClient(options?: VulnerabilitiesClientOptions): VulnerabilitiesClient`.
- The client's methods:
  - `listCases(query: VulnerabilityCaseQuery): Promise<VulnerabilityCasePage>` sends limit 50 by default.
  - `getCase(advisory: string): Promise<VulnerabilityCaseDetail>`.
  - `openCase(advisory: string, reportedAt: string): Promise<VulnerabilityCaseDetail>`.
  - `assess(advisory: string, assessment: VulnerabilityAssessment)`, `confirm(advisory: string, assessment: VulnerabilityAssessment)`, `close(advisory: string, reason: string)`, `sendReport(advisory: string, kind: VulnerabilityReportKind)`, `fix(advisory: string, fix: VulnerabilityFix)` and `disclose(advisory: string)`, each returning `Promise<VulnerabilityCaseDetail>`.
- It retries once on a network failure or a 5xx, never on a 4xx, then rejects with `toApiError` of `@simpleerp/api-client`, as `src/api/triagesClient.ts` does. Advisories are encoded with `encodeURIComponent`.

**3. `src/stores/vulnerabilityCaseList.ts`** exports `useVulnerabilityCaseListStore = defineStore('vulnerabilityCaseList', ...)`.
- State: `client: VulnerabilitiesClient | null`, `rows: VulnerabilityCaseRow[]`, `total: number`, `facets`, `nextCursor: string | null`, `view: VulnerabilityCaseView` (default 'all'), `filters: { state?; severity?; exploited?: boolean }`, `status: 'idle' | 'loading' | 'ready' | 'error'`, `selected: string[]`.
- Actions: `init(client)`, `load(): Promise<void>` (the first page), `loadMore(): Promise<void>`, `setView(view)`, `setFilter(name: 'state' | 'severity' | 'exploited', value)`, `clearFilters()`, `toggleSelected(advisory)`, and `newThisMonth(now: Date): number`, which reads `facets.disclosed_month` for the month of `now`.
- It builds `createVulnerabilitiesClient()` when `init` was not called.

**4. `src/stores/vulnerabilityCase.ts`** exports `useVulnerabilityCaseStore = defineStore('vulnerabilityCase', ...)`.
- State: `client`, `detail: VulnerabilityCaseDetail | null`, `status: 'idle' | 'loading' | 'ready' | 'notFound' | 'error'`, `saving: boolean`, `actionError: unknown | null`.
- Actions: `init(client)`, `load(advisory)`, `assess(assessment)`, `confirm(assessment)`, `close(reason)`, `sendReport(kind)`, `fix(fix)` and `disclose()`.
- Each acts on `detail.case.advisory` and replaces `detail` with the answer. On failure it sets `actionError` and leaves `detail` unchanged, so what was typed stays on the screen.

**5. Routes** go in `src/views/lists/listRoutes.ts`, never in `src/router/routes.ts`:
- `{ path: '/vulnerability-cases', name: 'vulnerability-cases', component: VulnerabilityCasesListView, meta: { titleKey: 'vulnerabilities.list.title', roles: ['maintainer', 'hosting_engineer'] } }`;
- `{ path: '/vulnerability-cases/:advisory', name: 'vulnerability-case', component: VulnerabilityCaseView, meta: { titleKey: 'vulnerabilities.case.title', roles: ['maintainer', 'hosting_engineer'] } }`.
- The views are lazily imported from `src/views/lists/VulnerabilityCasesListView.vue` and `src/views/vulnerabilities/VulnerabilityCaseView.vue`.

**6. Landmarks.**
- The list, as on S-F25-L11:
  - `region` 'KPI strip' and `region` 'Facets', each `aria-busy='true'` while loading;
  - a `table` that is `aria-busy` while loading, with column headers from `vulnerabilities.list.column.*`;
  - a `status` holding `vulnerabilities.list.resultCount`;
  - a link 'vulnerabilities.list.open' on each row;
  - facet checkboxes labelled with the value text and its count;
  - chips with a remove button;
  - a bulk bar when rows are selected, with the button 'vulnerabilities.list.export' (a CSV of the selected rows, made in the browser);
  - the button 'vulnerabilities.list.new' for a maintainer only;
  - the error state with 'vulnerabilities.list.retry'.
- The case view:
  - `h1` 'vulnerabilities.case.title';
  - the severity and exploited fields;
  - a `region` named 'vulnerabilities.case.deadlines', with one row per deadline: its label, 'vulnerabilities.case.due', 'vulnerabilities.case.sent' when done, and its status text. A row that is near or passed is styled as danger and carries the text 'vulnerabilities.case.status.near' or '...passed';
  - the fix row;
  - a state badge with 'vulnerabilities.state.&lt;state>';
  - the history as a timeline under 'vulnerabilities.case.history';
  - buttons named with 'vulnerabilities.case.action.*', shown when the detail's `actions` hold them, and disabled for a hosting engineer, who also sees 'vulnerabilities.case.readOnly';
  - offline: the existing `OfflineBanner` (`src/components/states/`, through `useConnection`) shows, and every button is disabled;
  - loading: the frame and title at once, `PlaceholderRows` that are `aria-busy`, and `LoadProgress` after 1 s;
  - the empty state 'vulnerabilities.case.empty' for a 404.

**7. Locale files** `src/locales/en/vulnerabilities.json` and `src/locales/fr/vulnerabilities.json` hold the same keys, under one top key `vulnerabilities`:
- `list.title`, `list.view.all`, `list.view.open`, `list.view.recentlyChanged`;
- `list.column.advisory`, `.state`, `.notification`, `.fix`, `.disclosed`, `.severity`, `.exploited`;
- `list.kpi.count`, `list.kpi.newThisMonth`;
- `list.facet.state`, `.severity`, `.exploited`;
- `list.resultCount` ('{count} of {total} results'), `list.noResult` ('Nothing matches these filters'), `list.clearFilters`, `list.empty`, `list.new`, `list.export`, `list.error`, `list.retry`, `list.open` ('Open');
- `state.reported`, `.confirmed`, `.closed`, `.fixed`, `.disclosed`;
- `severity.critical`, `.high`, `.medium`, `.low`;
- `exploited.yes`, `exploited.no`;
- `case.title` ('Vulnerability case (private)'), `case.severity`, `case.exploited`, `case.deadlines`;
- `case.deadline.earlyWarning`, `.notification`, `.finalReport`, `.disclosure`;
- `case.due` ('due {date}'), `case.sent` ('sent {date}');
- `case.status.pending`, `.near`, `.passed`, `.done`;
- `case.fix`, `case.fixReleased` ('{release} released {date}'), `case.release`, `case.releasedAt`, `case.failingTest`, `case.closureReason`;
- `case.action.assess`, `.confirm`, `.close`, `.sendEarlyWarning`, `.sendNotification`, `.sendFinalReport`, `.fix`, `.disclose` ('Publish advisory');
- `case.afterFix` ('(after the fix)'), `case.history`, `case.readOnly`, `case.empty`, `case.loading`, `case.error`, `case.refused`.

### <a id="k25"></a>K25: API: /v1/vulnerability-cases and /v1/vulnerability-alerts router and its problem answers

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 6 | [K11](#k11), [K22](#k22), [K23](#k23) | [K26](#k26), [K33](#k33) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/v1/vulnerabilities/__init__.py`
- `backend/devops/src/erp_devops/api/v1/vulnerabilities/vulnerability_cases_router.py`
- `backend/devops/src/erp_devops/api/exception_handlers/operation_problem_handler.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/api/v1/vulnerabilities backend/devops/tests/api/v1/budgets -n 2` passes; `uv run ruff check backend/devops` and `uv run ruff format --check` on the files pass; `uv run mypy backend/devops/src` passes.

**Brief:**

Implement `VulnerabilityCasesRouter`, modelled on `backend/devops/src/erp_devops/api/v1/budgets/budgets_router.py`, and extend `OperationProblemHandler`, so that the tests of task K11 pass. The router holds no business rule: it reads the role, validates the body, calls the service and answers.

Read `problem_handler.py` to see whether `ANSWERS` matches exact types or subclasses, and list the errors accordingly. Read `backend/devops/conf/catalogs/error_codes.yaml`: use `ProblemHandler.REQUEST_CODE` for every new answer. If the catalogue lacks an entry a status needs, report it in `blocked_by` rather than edit the catalogue.

The owner is refused, though S-F25-L12 lists U07 and U13: UC-F25-22 and the security budget say 'maintainers and hosting engineers only', and that wins (TKT-8). Hosting engineers read only (S-F25-22 Read-only).

Specifications:
- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md.
- S-F25-22 docs/specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md.
- S-F25-L12 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l12-vulnerability-cases.md.
- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md.
- BR-F25-12 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md.
- BR-F25-08 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md.
- Security docs/specs/05-non-functional/security.md.
- Performance docs/specs/05-non-functional/performance.md.

Interface (the tests and the code meet on it): `erp_devops.api.v1.vulnerabilities.vulnerability_cases_router.VulnerabilityCasesRouter`, a class router like `BudgetsRouter`.
- ClassVars: `READERS: ClassVar[Tuple[str, ...]] = (RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER)` and `WRITERS: ClassVar[Tuple[str, ...]] = (RoleGuard.MAINTAINER,)`. `RoleGuard` comes from `erp_devops.api.role_guard`: the header `X-SimpleERP-Role`, with 'maintainer', 'hosting_engineer' and 'owner'.
- `def __init__(self, cases: VulnerabilityCaseService, alerts: VulnerabilityAlertService, logger: Optional[Logger] = None) -> None`.
- `@property def router(self) -> APIRouter` returns `APIRouter(tags=['Vulnerability cases'])`. Each route has a `Depends(RoleGuard(...))`, so a missing or other role answers 403. The routes:
  - `GET /v1/vulnerability-cases` (READERS), with the query `Annotated[VulnerabilityCaseFilter, Query()]`. Answers 200 with `ListPage` JSON (`items`, `next_cursor`, `total`, `facets`).
  - `POST /v1/vulnerability-cases` (WRITERS), with the body `{advisory, reported_at}`. Answers 201 with `VulnerabilityCaseDetail` JSON.
  - `GET /v1/vulnerability-cases/{advisory}` (READERS). Answers 200 with the detail, or 404.
  - `PATCH /v1/vulnerability-cases/{advisory}` (WRITERS), with the body `{severity, exploited}`, calling `assess`. Answers 200 with the detail.
  - `POST /v1/vulnerability-cases/{advisory}/confirm` (WRITERS), with the body `{severity, exploited}`. Answers 200.
  - `POST /v1/vulnerability-cases/{advisory}/close` (WRITERS), with the body `{reason}`. Answers 200.
  - `POST /v1/vulnerability-cases/{advisory}/reports/{kind}` (WRITERS), where `kind` is 'early-warning', 'notification' or 'final-report' (`VulnerabilityReportKind`). Answers 200.
  - `POST /v1/vulnerability-cases/{advisory}/fix` (WRITERS), with the body `{release, released_at, failing_test}`. Answers 200.
  - `POST /v1/vulnerability-cases/{advisory}/disclose` (WRITERS). Answers 200.
  - `GET /v1/vulnerability-alerts` (READERS), with the query `Annotated[PageFilter, Query()]`. Answers 200 with `ListPage` JSON.
- The detail JSON is `VulnerabilityCaseDetail.model_dump(mode='json')`: `{case: {advisory, state, severity, exploited, reported_at, confirmed_at, exploited_at, closed_at, closure_reason, fix, fix_released_at, failing_test, early_warning_sent_at, notification_sent_at, final_report_sent_at, disclosed_at, changed_at, changed_by}, deadlines: [{kind, due, done_at, status}], history: [case, ...], actions: [...]}`.
- Each body is read as `Dict[str, JsonValue]` and validated with `Model.model_validate`, so that the model's own `SE` exception reaches the handler, as `BudgetsRouter.amount_of` does.
- The caller's role is `ActorRole(request.headers[RoleGuard.HEADER])`, passed as `by`.

`erp_devops.api.exception_handlers.operation_problem_handler.OperationProblemHandler` extends its maps. Each status uses `ProblemHandler.REQUEST_CODE`, and each subclass is listed explicitly if the handler matches exact types.
- `ANSWERS` adds:
  - `SEVulnerabilityCaseNotFoundError`: 404;
  - `SEVulnerabilityCaseTransitionRefusedError`, `SEVulnerabilityCaseDisclosureBeforeFixError` and `SEVulnerabilityCaseReportRefusedError`: 409;
  - `SEVulnerabilityCaseAdvisoryRefusedError`: 502;
  - `SEVulnerabilityCaseAdvisoryNotAnsweringError`: 503.
- `INVALID_REQUESTS` (422) adds `SEInvalidVulnerabilityCaseOpeningException`, `SEInvalidVulnerabilityAssessmentException`, `SEInvalidVulnerabilityClosureException`, `SEInvalidVulnerabilityFixException` and `SEInvalidVulnerabilityCaseFilterException`, from `erp_devops.models.vulnerabilities.changes.exceptions`.

The tests build the services with `VulnerabilityServices(store, config, github, secrets_dir, logger)` of `erp_devops.service.vulnerabilities.vulnerability_services`, whose `case_service` and `alert_service` attributes they pass to the router. The clock is set by giving `case_service.clock` and `alert_service.clock` a fixed callable after construction.

### <a id="k26"></a>K26: API wiring: vulnerability services, router, alert job in the lifespan and the OpenAPI snapshot

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 7 | [K12](#k12), [K17](#k17), [K23](#k23), [K24](#k24), [K25](#k25) | [K33](#k33) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/app_factory.py`
- `backend/devops/src/erp_devops/api/app_lifespan.py`
- `backend/devops/tests/api/openapi_before.json`

**Done when:** `uv run --package devops pytest backend/devops/tests -n 2` passes (the whole service suite, test_openapi.py included); `uv run ruff check backend/devops` and `uv run ruff format --check` on the edited Python files pass; `uv run mypy backend/devops/src` passes; `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Wire the vulnerability cases into the devops application, so that the tests of task K12 pass and the whole service suite stays green:
- build `VulnerabilityServices` in `AppFactory.build()`;
- give its case service to `RequestService`;
- include the router and add the tag;
- run the alert job through the lifespan.

Reorder `build()` so that the services exist before `AppLifespan` is constructed. In `AppLifespan`, start the job's `run()` as a task after `initialize()`. When the lifespan ends, even after a failure, close the job, await the task, and log any task failure at ERROR. Keep the MCP session manager as it is.

Then regenerate `backend/devops/tests/api/openapi_before.json` from `AppFactory(DevopsConfig()).build().openapi()`, written with `json.dumps(..., indent=2, sort_keys=True)`, as `tests/api/test_openapi.py` checks. Check the diff: it should only add the new paths, schemas and tag.

Specifications:
- D438 docs/specs/06-decisions/technical/d438-repository-layout.md.
- D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md.
- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md, E2.
- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md.
- AGENT.md 'Layout' and 'Lifecycle and factories'.

Interface (the tests and the code meet on it): 1. `erp_devops.api.app_lifespan.AppLifespan`.
- `def __init__(self, logger: Optional[Logger] = None, mcp_server: Optional[CopyMcpServer] = None, alert_job: Optional[AsyncRunnable] = None) -> None`, where `AsyncRunnable` comes from `erp_devops.lifecycle.runnables.async_runnable`.
- In `__call__(application)`, when `alert_job` is set:
  - it awaits `alert_job.initialize()` and starts `alert_job.run()` as an `asyncio` task before it yields;
  - when the lifespan ends, even after a failure, it awaits `alert_job.close()`, then the task, and logs a task failure at ERROR.
- The MCP session manager stays as it is.

2. `erp_devops.api.app_factory.AppFactory.build()`:
- builds `VulnerabilityServices(self.config.store, self.config.vulnerabilities, self.config.github, intake.secrets_dir, self.logger)`;
- passes `cases=vulnerabilities.case_service` to `RequestService`;
- sets `application.state.vulnerability_case_service` and `application.state.vulnerability_alert_service`;
- includes `VulnerabilityCasesRouter(vulnerabilities.case_service, vulnerabilities.alert_service, self.logger).router`;
- gives `AppLifespan` the job `vulnerabilities.alert_job_factory.create()`.
- `TAGS` gains `{'name': 'Vulnerability cases', 'description': 'The vulnerability cases under the CRA and their deadline alerts (E-F25-12).'}`.

3. `DevopsConfig.vulnerabilities` is a `VulnerabilitiesConfig` (`disclosure_delay_d`, `alert_lead_h`, `alert_check_interval_s`).

4. `VulnerabilityAlertJobFactory(alerts: VulnerabilityAlertService, interval_s: float, logger=None).create() -> VulnerabilityAlertJob`, whose `checks_count: int` is read after a run.

### <a id="k33"></a>K33: README: devops service, with the vulnerability case

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 8 | [K15](#k15), [K16](#k16), [K17](#k17), [K18](#k18), [K19](#k19), [K20](#k20), [K21](#k21), [K22](#k22), [K23](#k23), [K24](#k24), [K25](#k25), [K26](#k26) | none |

**Files** (only this task may change them in its wave):

- `backend/devops/README.md`
- `backend/devops/.graphify/graph.svg`
- `backend/devops/.graphify/GRAPH_REPORT.md`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/devops` prints nothing.

**Brief:**

Update `backend/devops/README.md` for the vulnerability case (TKT-29), with the `readme` skill (`.claude/skills/readme/`) and the shape of the root README. Then redraw its graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops`.

**Business logic:** what the case enforces and why a company needs it, with the IDs:
- the CRA deadlines: early warning in 24 h, notification in 72 h, final report 14 days after the fix (BR-F25-15, CR-FR-168);
- reports stay private, with no public issue (BR-F25-12);
- a fix starts with a failing test (BR-F25-08);
- disclosure only once fixed, with a configurable 90-day disclosure due date;
- closing a non-vulnerability closes its advisory, so the reporter is told (FL-F25-06 E1);
- the maintainers' alerts before each deadline (FL-F25-06 E2).

**How it works:** step by step, each step linked to its file:
1. the intake opens a Reported case;
2. the case service and its transitions;
3. the CRA deadline calculator;
4. the append-only case and alert files beside the runs file;
5. the PATCH of the GitHub advisory;
6. the alert job run by the lifespan;
7. the `/v1/vulnerability-cases` and `/v1/vulnerability-alerts` routes and their rights.

Add these to the Mermaid diagram.

**Configuration:** the `vulnerabilities` section of `conf/app.yaml`.

**Structure:** the new folders, one comment each.

Do not touch `backend/README.md`: it is a container folder, and `ticket_tree.py integrate` redraws it. `frontend/devops/README.md` and `frontend/README.md` are held by open ticket T1.32 and are left out of this ticket (see the assumptions). Write plain British English, with no em dash.

Specifications to link:
- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md
- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md
- BR-F25-12 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md
- BR-F25-08 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md
- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md
- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md
- S-F25-22 docs/specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md
- S-F25-L12 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l12-vulnerability-cases.md
- D438 docs/specs/06-decisions/technical/d438-repository-layout.md
- D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md
- the Security page docs/technical/security/security.md

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests: vulnerability case models, deadline, alert, detail and enums",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/models/vulnerabilities/test_enums.py",
      "backend/devops/tests/models/vulnerabilities/test_vulnerability_deadline.py",
      "backend/devops/tests/models/vulnerabilities/test_vulnerability_alert.py",
      "backend/devops/tests/models/vulnerabilities/test_vulnerability_case_detail.py",
      "backend/devops/tests/models/vulnerabilities/vulnerability_case/test_vulnerability_case.py",
      "backend/devops/tests/models/vulnerabilities/vulnerability_case/test_vulnerability_case_rules.py",
      "backend/devops/tests/models/vulnerabilities/test_vulnerability_case.py",
      "backend/devops/tests/models/vulnerabilities/test_vulnerability_case_rules.py"
    ],
    "brief": "Write the pytest tests first (TKT-4) for the core models of the vulnerability case in the closed devops service (`erp_devops`, `backend/devops`), as the interface below fixes them. T1.06 wrote a first `VulnerabilityCase` with date fields and its tests in `backend/devops/tests/models/vulnerabilities/test_vulnerability_case.py` and `test_vulnerability_case_rules.py`. Move them into the folder `backend/devops/tests/models/vulnerabilities/vulnerability_case/`, under the same names, rewrite them for the new fields, and delete the two old files, so that the folder stays within five Python files (AGENT.md, File shape). Rewrite `test_enums.py`: one `TestEnums` class that checks every member value of the seven enums and that they are sorted by name in `enums.py`.\n\nEvery model gets one `Test<Model>` class with the six tests of AGENT.md 'Tests': `test_defaults`, `test_full_valid_construction`, `test_none_becomes_the_default`, `test_rejects_bad_values` (parametrised, each case with its specific `SE...` exception), `test_rejects_unknown_keys`, `test_round_trip`. Put the cross-field rules of `VulnerabilityCase` in `TestVulnerabilityCaseRules`, one parametrised test per rule. Use fixed aware datetimes (UTC), refuse a naive one, refuse `True` where a number is expected, and use no mocks.\n\nSpecifications applied:\n- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md: the fields, the lifecycle Reported, Confirmed, Closed, Fixed, Disclosed, and the audit of who, when, old and new.\n- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md: reports only when exploited, disclosure only after a fix.\n- BR-F25-08 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md: a fix carries its failing test.\n- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md: severity and exploited are set at step 2.\n- D438 docs/specs/06-decisions/technical/d438-repository-layout.md.\n- D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md: a closed service with its own `models/` package.\n\nThis is acceptance criterion 10 of docs/tickets/T1.28/TICKET.md. Tests need no docstrings, banners or import comments.\n\nInterface (the tests and the code meet on it): Package `erp_devops.models.vulnerabilities` (backend/devops/src/erp_devops/models/vulnerabilities/), closed devops service. Models only load and validate, and never log. Every exception subclasses `Exception` (not `ValueError`) and is imported from `erp_devops.models.vulnerabilities.exceptions`, whose `__init__.py` re-exports the grouped files with a sorted `__all__`.\n\n1. `enums.py` (StrEnum, @unique, classes sorted by name):\n- `VulnerabilityCaseAction`: ASSESS='assess', CONFIRM='confirm', CLOSE='close', SEND_EARLY_WARNING='send-early-warning', SEND_NOTIFICATION='send-notification', SEND_FINAL_REPORT='send-final-report', FIX='fix', DISCLOSE='disclose'.\n- `VulnerabilityCaseState`: REPORTED='reported', CONFIRMED='confirmed', CLOSED='closed', FIXED='fixed', DISCLOSED='disclosed'.\n- `VulnerabilityCaseView`: ALL='all', OPEN='open', RECENTLY_CHANGED='recently-changed'.\n- `VulnerabilityDeadlineKind`: EARLY_WARNING='early-warning', NOTIFICATION='notification', FINAL_REPORT='final-report', DISCLOSURE='disclosure'.\n- `VulnerabilityDeadlineStatus`: PENDING='pending', NEAR='near', PASSED='passed', DONE='done'.\n- `VulnerabilityReportKind`: EARLY_WARNING='early-warning', NOTIFICATION='notification', FINAL_REPORT='final-report'.\n- `VulnerabilitySeverity`: CRITICAL='critical', HIGH='high', MEDIUM='medium', LOW='low' (unchanged from T1.06).\n\n2. `vulnerability_case.VulnerabilityCase(BaseModel)`, `ConfigDict(extra='forbid', validate_default=True, frozen=True)`.\n- ClassVars: `FIX_PATTERN: ClassVar[str] = r'^\\d+\\.\\d+\\.\\d+$'`, `CLOSURE_REASON_MAX: ClassVar[int] = 2000`, `FAILING_TEST_MAX: ClassVar[int] = 500`.\n- Every datetime is timezone-aware: a `datetime` with tzinfo, or an ISO 8601 text with an offset. A naive one is refused with the field's exception.\n- Fields, each with the exception it raises:\n  - `advisory: str`, required, stripped, not empty: the GHSA id of the private advisory, and the key. Raises `SEVulnerabilityCaseInvalidAdvisory`.\n  - `state: VulnerabilityCaseState = VulnerabilityCaseState.REPORTED`. Raises `SEVulnerabilityCaseInvalidState`.\n  - `severity: Optional[VulnerabilitySeverity] = None`. Raises `SEVulnerabilityCaseInvalidSeverity`.\n  - `exploited: bool = False`, bool only. Raises `SEVulnerabilityCaseInvalidExploited`.\n  - `reported_at: datetime`, required. Raises `SEVulnerabilityCaseInvalidReportedAt`.\n  - Eight `Optional[datetime] = None` fields, each with its own exception: `confirmed_at` raises `SEVulnerabilityCaseInvalidConfirmedAt`, `exploited_at` raises `SEVulnerabilityCaseInvalidExploitedAt`, `closed_at` raises `SEVulnerabilityCaseInvalidClosedAt`, `fix_released_at` raises `SEVulnerabilityCaseInvalidFixReleasedAt`, `early_warning_sent_at` raises `SEVulnerabilityCaseInvalidEarlyWarningSentAt`, `notification_sent_at` raises `SEVulnerabilityCaseInvalidNotificationSentAt`, `final_report_sent_at` raises `SEVulnerabilityCaseInvalidFinalReportSentAt`, and `disclosed_at` raises `SEVulnerabilityCaseInvalidDisclosedAt`.\n  - `closure_reason: Optional[str] = None`, stripped, not empty, at most CLOSURE_REASON_MAX characters. Raises `SEVulnerabilityCaseInvalidClosureReason`.\n  - `fix: Optional[str] = None`, stripped, matching FIX_PATTERN. Raises `SEVulnerabilityCaseInvalidFix`.\n  - `failing_test: Optional[str] = None`, stripped, starting with 'https://', at most FAILING_TEST_MAX characters. Raises `SEVulnerabilityCaseInvalidFailingTest`.\n  - `changed_at: datetime`, required: when this version was written. Raises `SEVulnerabilityCaseInvalidChangedAt`.\n  - `changed_by: Optional[ActorRole] = None`, from `erp_devops.models.audit.enums`: who wrote this version, None when the intake opened the case. Raises `SEVulnerabilityCaseInvalidChangedBy`.\n- Rules in `@model_validator(mode='after')`, each with its own exception:\n  - `SEVulnerabilityCaseDeadlinesWithoutExploitation` (kept from T1.06): `exploited_at` or any `*_sent_at` is set while `exploited` is false.\n  - `SEVulnerabilityCaseConfirmationMissing`: the state is CONFIRMED, FIXED or DISCLOSED without `confirmed_at` or without `severity`.\n  - `SEVulnerabilityCaseClosureMissing`: the state is CLOSED without `closed_at` or without `closure_reason`.\n  - `SEVulnerabilityCaseFixMissing`: the state is FIXED or DISCLOSED without `fix`, `fix_released_at` or `failing_test`.\n  - `SEVulnerabilityCaseDisclosedWithoutFix` (kept from T1.06): `disclosed_at` is set while `fix` is None.\n  - `SEVulnerabilityCaseFieldOutOfState`: one of these holds: `closed_at` or `closure_reason` is set outside CLOSED; `fix`, `fix_released_at` or `failing_test` is set in REPORTED, CONFIRMED or CLOSED; `disclosed_at` is set outside DISCLOSED; or the state is DISCLOSED without `disclosed_at`.\n- Exceptions file `exceptions/vulnerability_case_exceptions.py`: the base `SEInvalidVulnerabilityCaseException` first, then the others sorted by name.\n- Removed with their T1.06 date fields: `SEVulnerabilityCaseInvalidEarlyWarning`, `SEVulnerabilityCaseInvalidNotification`, `SEVulnerabilityCaseInvalidFinalReport` and `SEVulnerabilityCaseInvalidDisclosed`.\n\n3. `vulnerability_deadline.VulnerabilityDeadline(BaseModel)`, frozen, extra forbid.\n- Fields: `kind: VulnerabilityDeadlineKind`, `due: datetime` (aware), `done_at: Optional[datetime] = None` (aware), `status: VulnerabilityDeadlineStatus`.\n- Rule: `status` is DONE if and only if `done_at` is set, else `SEVulnerabilityDeadlineStatusMismatch`.\n- Exceptions file `exceptions/vulnerability_deadline_exceptions.py`: the base `SEInvalidVulnerabilityDeadlineException` first, then `SEVulnerabilityDeadlineInvalidDoneAt`, `SEVulnerabilityDeadlineInvalidDue`, `SEVulnerabilityDeadlineInvalidKind`, `SEVulnerabilityDeadlineInvalidStatus` and `SEVulnerabilityDeadlineStatusMismatch`.\n\n4. `vulnerability_alert.VulnerabilityAlert(BaseModel)`, frozen, extra forbid.\n- Fields: `advisory: str` (stripped, not empty), `kind: VulnerabilityDeadlineKind`, `status: VulnerabilityDeadlineStatus` (NEAR or PASSED only), `due: datetime` (aware), `raised_at: datetime` (aware).\n- Exceptions file `exceptions/vulnerability_alert_exceptions.py`: the base `SEInvalidVulnerabilityAlertException` first, then `SEVulnerabilityAlertInvalidAdvisory`, `SEVulnerabilityAlertInvalidDue`, `SEVulnerabilityAlertInvalidKind`, `SEVulnerabilityAlertInvalidRaisedAt` and `SEVulnerabilityAlertInvalidStatus`.\n\n5. `vulnerability_case_detail.VulnerabilityCaseDetail(BaseModel)`, frozen, extra forbid.\n- Fields: `case: VulnerabilityCase`, `deadlines: List[VulnerabilityDeadline]` (default empty), `history: List[VulnerabilityCase]` (default empty: every stored version, oldest first), `actions: List[VulnerabilityCaseAction]` (default empty).\n- Rule: a history entry whose `advisory` differs from `case.advisory` raises `SEVulnerabilityCaseDetailHistoryMismatch`.\n- Exceptions file `exceptions/vulnerability_case_detail_exceptions.py`: the base `SEInvalidVulnerabilityCaseDetailException` first, then `SEVulnerabilityCaseDetailHistoryMismatch`, `SEVulnerabilityCaseDetailInvalidActions`, `SEVulnerabilityCaseDetailInvalidCase`, `SEVulnerabilityCaseDetailInvalidDeadlines` and `SEVulnerabilityCaseDetailInvalidHistory`.\n\nFor every field that has a default, `None` becomes that default.",
    "done_when": "`uv run ruff check backend/devops/tests/models/vulnerabilities` and `uv run ruff format --check` on the files pass; `uv run --package devops pytest backend/devops/tests/models/vulnerabilities -n 2` collects every file and fails only because the new fields, models and enums do not exist yet (ImportError or failing assertions), never on a syntax or fixture error; the two old test files are gone.",
    "interface": "Package `erp_devops.models.vulnerabilities` (backend/devops/src/erp_devops/models/vulnerabilities/), closed devops service. Models only load and validate, and never log. Every exception subclasses `Exception` (not `ValueError`) and is imported from `erp_devops.models.vulnerabilities.exceptions`, whose `__init__.py` re-exports the grouped files with a sorted `__all__`.\n\n1. `enums.py` (StrEnum, @unique, classes sorted by name):\n- `VulnerabilityCaseAction`: ASSESS='assess', CONFIRM='confirm', CLOSE='close', SEND_EARLY_WARNING='send-early-warning', SEND_NOTIFICATION='send-notification', SEND_FINAL_REPORT='send-final-report', FIX='fix', DISCLOSE='disclose'.\n- `VulnerabilityCaseState`: REPORTED='reported', CONFIRMED='confirmed', CLOSED='closed', FIXED='fixed', DISCLOSED='disclosed'.\n- `VulnerabilityCaseView`: ALL='all', OPEN='open', RECENTLY_CHANGED='recently-changed'.\n- `VulnerabilityDeadlineKind`: EARLY_WARNING='early-warning', NOTIFICATION='notification', FINAL_REPORT='final-report', DISCLOSURE='disclosure'.\n- `VulnerabilityDeadlineStatus`: PENDING='pending', NEAR='near', PASSED='passed', DONE='done'.\n- `VulnerabilityReportKind`: EARLY_WARNING='early-warning', NOTIFICATION='notification', FINAL_REPORT='final-report'.\n- `VulnerabilitySeverity`: CRITICAL='critical', HIGH='high', MEDIUM='medium', LOW='low' (unchanged from T1.06).\n\n2. `vulnerability_case.VulnerabilityCase(BaseModel)`, `ConfigDict(extra='forbid', validate_default=True, frozen=True)`.\n- ClassVars: `FIX_PATTERN: ClassVar[str] = r'^\\d+\\.\\d+\\.\\d+$'`, `CLOSURE_REASON_MAX: ClassVar[int] = 2000`, `FAILING_TEST_MAX: ClassVar[int] = 500`.\n- Every datetime is timezone-aware: a `datetime` with tzinfo, or an ISO 8601 text with an offset. A naive one is refused with the field's exception.\n- Fields, each with the exception it raises:\n  - `advisory: str`, required, stripped, not empty: the GHSA id of the private advisory, and the key. Raises `SEVulnerabilityCaseInvalidAdvisory`.\n  - `state: VulnerabilityCaseState = VulnerabilityCaseState.REPORTED`. Raises `SEVulnerabilityCaseInvalidState`.\n  - `severity: Optional[VulnerabilitySeverity] = None`. Raises `SEVulnerabilityCaseInvalidSeverity`.\n  - `exploited: bool = False`, bool only. Raises `SEVulnerabilityCaseInvalidExploited`.\n  - `reported_at: datetime`, required. Raises `SEVulnerabilityCaseInvalidReportedAt`.\n  - Eight `Optional[datetime] = None` fields, each with its own exception: `confirmed_at` raises `SEVulnerabilityCaseInvalidConfirmedAt`, `exploited_at` raises `SEVulnerabilityCaseInvalidExploitedAt`, `closed_at` raises `SEVulnerabilityCaseInvalidClosedAt`, `fix_released_at` raises `SEVulnerabilityCaseInvalidFixReleasedAt`, `early_warning_sent_at` raises `SEVulnerabilityCaseInvalidEarlyWarningSentAt`, `notification_sent_at` raises `SEVulnerabilityCaseInvalidNotificationSentAt`, `final_report_sent_at` raises `SEVulnerabilityCaseInvalidFinalReportSentAt`, and `disclosed_at` raises `SEVulnerabilityCaseInvalidDisclosedAt`.\n  - `closure_reason: Optional[str] = None`, stripped, not empty, at most CLOSURE_REASON_MAX characters. Raises `SEVulnerabilityCaseInvalidClosureReason`.\n  - `fix: Optional[str] = None`, stripped, matching FIX_PATTERN. Raises `SEVulnerabilityCaseInvalidFix`.\n  - `failing_test: Optional[str] = None`, stripped, starting with 'https://', at most FAILING_TEST_MAX characters. Raises `SEVulnerabilityCaseInvalidFailingTest`.\n  - `changed_at: datetime`, required: when this version was written. Raises `SEVulnerabilityCaseInvalidChangedAt`.\n  - `changed_by: Optional[ActorRole] = None`, from `erp_devops.models.audit.enums`: who wrote this version, None when the intake opened the case. Raises `SEVulnerabilityCaseInvalidChangedBy`.\n- Rules in `@model_validator(mode='after')`, each with its own exception:\n  - `SEVulnerabilityCaseDeadlinesWithoutExploitation` (kept from T1.06): `exploited_at` or any `*_sent_at` is set while `exploited` is false.\n  - `SEVulnerabilityCaseConfirmationMissing`: the state is CONFIRMED, FIXED or DISCLOSED without `confirmed_at` or without `severity`.\n  - `SEVulnerabilityCaseClosureMissing`: the state is CLOSED without `closed_at` or without `closure_reason`.\n  - `SEVulnerabilityCaseFixMissing`: the state is FIXED or DISCLOSED without `fix`, `fix_released_at` or `failing_test`.\n  - `SEVulnerabilityCaseDisclosedWithoutFix` (kept from T1.06): `disclosed_at` is set while `fix` is None.\n  - `SEVulnerabilityCaseFieldOutOfState`: one of these holds: `closed_at` or `closure_reason` is set outside CLOSED; `fix`, `fix_released_at` or `failing_test` is set in REPORTED, CONFIRMED or CLOSED; `disclosed_at` is set outside DISCLOSED; or the state is DISCLOSED without `disclosed_at`.\n- Exceptions file `exceptions/vulnerability_case_exceptions.py`: the base `SEInvalidVulnerabilityCaseException` first, then the others sorted by name.\n- Removed with their T1.06 date fields: `SEVulnerabilityCaseInvalidEarlyWarning`, `SEVulnerabilityCaseInvalidNotification`, `SEVulnerabilityCaseInvalidFinalReport` and `SEVulnerabilityCaseInvalidDisclosed`.\n\n3. `vulnerability_deadline.VulnerabilityDeadline(BaseModel)`, frozen, extra forbid.\n- Fields: `kind: VulnerabilityDeadlineKind`, `due: datetime` (aware), `done_at: Optional[datetime] = None` (aware), `status: VulnerabilityDeadlineStatus`.\n- Rule: `status` is DONE if and only if `done_at` is set, else `SEVulnerabilityDeadlineStatusMismatch`.\n- Exceptions file `exceptions/vulnerability_deadline_exceptions.py`: the base `SEInvalidVulnerabilityDeadlineException` first, then `SEVulnerabilityDeadlineInvalidDoneAt`, `SEVulnerabilityDeadlineInvalidDue`, `SEVulnerabilityDeadlineInvalidKind`, `SEVulnerabilityDeadlineInvalidStatus` and `SEVulnerabilityDeadlineStatusMismatch`.\n\n4. `vulnerability_alert.VulnerabilityAlert(BaseModel)`, frozen, extra forbid.\n- Fields: `advisory: str` (stripped, not empty), `kind: VulnerabilityDeadlineKind`, `status: VulnerabilityDeadlineStatus` (NEAR or PASSED only), `due: datetime` (aware), `raised_at: datetime` (aware).\n- Exceptions file `exceptions/vulnerability_alert_exceptions.py`: the base `SEInvalidVulnerabilityAlertException` first, then `SEVulnerabilityAlertInvalidAdvisory`, `SEVulnerabilityAlertInvalidDue`, `SEVulnerabilityAlertInvalidKind`, `SEVulnerabilityAlertInvalidRaisedAt` and `SEVulnerabilityAlertInvalidStatus`.\n\n5. `vulnerability_case_detail.VulnerabilityCaseDetail(BaseModel)`, frozen, extra forbid.\n- Fields: `case: VulnerabilityCase`, `deadlines: List[VulnerabilityDeadline]` (default empty), `history: List[VulnerabilityCase]` (default empty: every stored version, oldest first), `actions: List[VulnerabilityCaseAction]` (default empty).\n- Rule: a history entry whose `advisory` differs from `case.advisory` raises `SEVulnerabilityCaseDetailHistoryMismatch`.\n- Exceptions file `exceptions/vulnerability_case_detail_exceptions.py`: the base `SEInvalidVulnerabilityCaseDetailException` first, then `SEVulnerabilityCaseDetailHistoryMismatch`, `SEVulnerabilityCaseDetailInvalidActions`, `SEVulnerabilityCaseDetailInvalidCase`, `SEVulnerabilityCaseDetailInvalidDeadlines` and `SEVulnerabilityCaseDetailInvalidHistory`.\n\nFor every field that has a default, `None` becomes that default.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests: request bodies and list query of the vulnerability case",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/models/vulnerabilities/changes/test_vulnerability_case_opening.py",
      "backend/devops/tests/models/vulnerabilities/changes/test_vulnerability_assessment.py",
      "backend/devops/tests/models/vulnerabilities/changes/test_vulnerability_closure.py",
      "backend/devops/tests/models/vulnerabilities/changes/test_vulnerability_fix.py",
      "backend/devops/tests/models/vulnerabilities/changes/test_vulnerability_case_filter.py"
    ],
    "brief": "Write the pytest tests first for the five models that the vulnerability case API reads, in the closed devops service: the opening, the assessment, the closure, the fix and the list query. Each model gets one `Test<Model>` class with the six model tests of AGENT.md 'Tests', each bad value tied to its specific `SE...` exception, and no mocks. `VulnerabilityCaseFilter` subclasses `PageFilter`, which ignores unknown query parameters, so its `test_rejects_unknown_keys` asserts that they are ignored, as the tests of `PageFilter` do. Read `backend/devops/src/erp_devops/models/page_filters/page_filter.py` and its tests first.\n\nSpecifications applied:\n- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md: confirm, set severity and exploited, close when it is not a vulnerability.\n- BR-F25-08 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md: a fix without its failing test is refused (acceptance criterion 8).\n- S-F25-22 docs/specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md: the fields severity, exploited and fix.\n- S-F25-L12 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l12-vulnerability-cases.md: the facets State, Severity and Exploited, the saved views, 50 rows a page.\n- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md.\n- D438 docs/specs/06-decisions/technical/d438-repository-layout.md.\n\nInterface (the tests and the code meet on it): Package `erp_devops.models.vulnerabilities.changes` (backend/devops/src/erp_devops/models/vulnerabilities/changes/) holds the bodies and the list query of the vulnerability case API.\n- Exceptions are imported from `erp_devops.models.vulnerabilities.changes.exceptions`: one grouped file per model, its base first, re-exported with a sorted `__all__`. All of them subclass `Exception`.\n- Datetimes are timezone-aware: a naive one is refused with the field's exception.\n- The enums come from `erp_devops.models.vulnerabilities.enums`: `VulnerabilitySeverity` ('critical', 'high', 'medium', 'low'), `VulnerabilityCaseState` ('reported', 'confirmed', 'closed', 'fixed', 'disclosed') and `VulnerabilityCaseView` ('all', 'open', 'recently-changed').\n\n1. `vulnerability_case_opening.VulnerabilityCaseOpening(BaseModel)`, frozen, extra forbid.\n- `ADVISORY_MAX: ClassVar[int] = 100`.\n- Fields: `advisory: str` (required, stripped, not empty, at most ADVISORY_MAX characters), `reported_at: datetime` (required, aware).\n- Exceptions, in `exceptions/vulnerability_case_opening_exceptions.py`: `SEInvalidVulnerabilityCaseOpeningException` (the base), `SEVulnerabilityCaseOpeningInvalidAdvisory`, `SEVulnerabilityCaseOpeningInvalidReportedAt`.\n\n2. `vulnerability_assessment.VulnerabilityAssessment(BaseModel)`, frozen, extra forbid.\n- Fields: `severity: VulnerabilitySeverity` (required), `exploited: bool` (required, bool only).\n- Exceptions, in `exceptions/vulnerability_assessment_exceptions.py`: `SEInvalidVulnerabilityAssessmentException` (the base), `SEVulnerabilityAssessmentInvalidExploited`, `SEVulnerabilityAssessmentInvalidSeverity`.\n\n3. `vulnerability_closure.VulnerabilityClosure(BaseModel)`, frozen, extra forbid.\n- `REASON_MAX: ClassVar[int] = 2000`.\n- Field: `reason: str` (required, stripped, not empty, at most REASON_MAX characters).\n- Exceptions, in `exceptions/vulnerability_closure_exceptions.py`: `SEInvalidVulnerabilityClosureException` (the base), `SEVulnerabilityClosureInvalidReason`.\n\n4. `vulnerability_fix.VulnerabilityFix(BaseModel)`, frozen, extra forbid.\n- `RELEASE_PATTERN: ClassVar[str] = r'^\\d+\\.\\d+\\.\\d+$'`, `FAILING_TEST_MAX: ClassVar[int] = 500`.\n- Fields:\n  - `release: str`: required, stripped, matching RELEASE_PATTERN, such as '3.4.1'.\n  - `released_at: datetime`: required, aware.\n  - `failing_test: str`: required, stripped, starting with 'https://', at most FAILING_TEST_MAX characters. It is the link to the failing test written first (BR-F25-08), so a missing or empty one is refused.\n- Exceptions, in `exceptions/vulnerability_fix_exceptions.py`: `SEInvalidVulnerabilityFixException` (the base), `SEVulnerabilityFixInvalidFailingTest`, `SEVulnerabilityFixInvalidRelease`, `SEVulnerabilityFixInvalidReleasedAt`.\n\n5. `vulnerability_case_filter.VulnerabilityCaseFilter(PageFilter)`.\n- Its base is `erp_devops.models.reads.filters.page_filter.PageFilter`: `cursor: Optional[str] = None`, `limit: int = 50`, `view: Optional[str] = None`, `model_config = ConfigDict(extra='ignore')`, bound by FastAPI with `Annotated[VulnerabilityCaseFilter, Query()]`.\n- Fields it adds:\n  - `state: Optional[str] = None`: stripped, one of the VulnerabilityCaseState values.\n  - `severity: Optional[str] = None`: stripped, one of the VulnerabilitySeverity values.\n  - `exploited: Optional[bool] = None`: a bool, or the query texts 'true' and 'false'.\n- `view` keeps PageFilter's own check. The service checks its value against VulnerabilityCaseView.\n- Exceptions, in `exceptions/vulnerability_case_filter_exceptions.py`: `SEInvalidVulnerabilityCaseFilterException` (the base), `SEVulnerabilityCaseFilterInvalidExploited`, `SEVulnerabilityCaseFilterInvalidSeverity`, `SEVulnerabilityCaseFilterInvalidState`.",
    "done_when": "`uv run ruff check backend/devops/tests/models/vulnerabilities/changes` and `uv run ruff format --check` on the files pass; `uv run --package devops pytest backend/devops/tests/models/vulnerabilities/changes -n 2` collects every file and fails only because `erp_devops.models.vulnerabilities.changes` does not exist yet.",
    "interface": "Package `erp_devops.models.vulnerabilities.changes` (backend/devops/src/erp_devops/models/vulnerabilities/changes/) holds the bodies and the list query of the vulnerability case API.\n- Exceptions are imported from `erp_devops.models.vulnerabilities.changes.exceptions`: one grouped file per model, its base first, re-exported with a sorted `__all__`. All of them subclass `Exception`.\n- Datetimes are timezone-aware: a naive one is refused with the field's exception.\n- The enums come from `erp_devops.models.vulnerabilities.enums`: `VulnerabilitySeverity` ('critical', 'high', 'medium', 'low'), `VulnerabilityCaseState` ('reported', 'confirmed', 'closed', 'fixed', 'disclosed') and `VulnerabilityCaseView` ('all', 'open', 'recently-changed').\n\n1. `vulnerability_case_opening.VulnerabilityCaseOpening(BaseModel)`, frozen, extra forbid.\n- `ADVISORY_MAX: ClassVar[int] = 100`.\n- Fields: `advisory: str` (required, stripped, not empty, at most ADVISORY_MAX characters), `reported_at: datetime` (required, aware).\n- Exceptions, in `exceptions/vulnerability_case_opening_exceptions.py`: `SEInvalidVulnerabilityCaseOpeningException` (the base), `SEVulnerabilityCaseOpeningInvalidAdvisory`, `SEVulnerabilityCaseOpeningInvalidReportedAt`.\n\n2. `vulnerability_assessment.VulnerabilityAssessment(BaseModel)`, frozen, extra forbid.\n- Fields: `severity: VulnerabilitySeverity` (required), `exploited: bool` (required, bool only).\n- Exceptions, in `exceptions/vulnerability_assessment_exceptions.py`: `SEInvalidVulnerabilityAssessmentException` (the base), `SEVulnerabilityAssessmentInvalidExploited`, `SEVulnerabilityAssessmentInvalidSeverity`.\n\n3. `vulnerability_closure.VulnerabilityClosure(BaseModel)`, frozen, extra forbid.\n- `REASON_MAX: ClassVar[int] = 2000`.\n- Field: `reason: str` (required, stripped, not empty, at most REASON_MAX characters).\n- Exceptions, in `exceptions/vulnerability_closure_exceptions.py`: `SEInvalidVulnerabilityClosureException` (the base), `SEVulnerabilityClosureInvalidReason`.\n\n4. `vulnerability_fix.VulnerabilityFix(BaseModel)`, frozen, extra forbid.\n- `RELEASE_PATTERN: ClassVar[str] = r'^\\d+\\.\\d+\\.\\d+$'`, `FAILING_TEST_MAX: ClassVar[int] = 500`.\n- Fields:\n  - `release: str`: required, stripped, matching RELEASE_PATTERN, such as '3.4.1'.\n  - `released_at: datetime`: required, aware.\n  - `failing_test: str`: required, stripped, starting with 'https://', at most FAILING_TEST_MAX characters. It is the link to the failing test written first (BR-F25-08), so a missing or empty one is refused.\n- Exceptions, in `exceptions/vulnerability_fix_exceptions.py`: `SEInvalidVulnerabilityFixException` (the base), `SEVulnerabilityFixInvalidFailingTest`, `SEVulnerabilityFixInvalidRelease`, `SEVulnerabilityFixInvalidReleasedAt`.\n\n5. `vulnerability_case_filter.VulnerabilityCaseFilter(PageFilter)`.\n- Its base is `erp_devops.models.reads.filters.page_filter.PageFilter`: `cursor: Optional[str] = None`, `limit: int = 50`, `view: Optional[str] = None`, `model_config = ConfigDict(extra='ignore')`, bound by FastAPI with `Annotated[VulnerabilityCaseFilter, Query()]`.\n- Fields it adds:\n  - `state: Optional[str] = None`: stripped, one of the VulnerabilityCaseState values.\n  - `severity: Optional[str] = None`: stripped, one of the VulnerabilitySeverity values.\n  - `exploited: Optional[bool] = None`: a bool, or the query texts 'true' and 'false'.\n- `view` keeps PageFilter's own check. The service checks its value against VulnerabilityCaseView.\n- Exceptions, in `exceptions/vulnerability_case_filter_exceptions.py`: `SEInvalidVulnerabilityCaseFilterException` (the base), `SEVulnerabilityCaseFilterInvalidExploited`, `SEVulnerabilityCaseFilterInvalidSeverity`, `SEVulnerabilityCaseFilterInvalidState`.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests: vulnerabilities configuration section",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/models/config/vulnerabilities/test_vulnerabilities_config.py",
      "backend/devops/tests/models/devops_configs/test_devops_config.py"
    ],
    "brief": "Write the pytest tests first for the new `VulnerabilitiesConfig` section of the devops configuration. Give it one `TestVulnerabilitiesConfig` class with the six model tests of AGENT.md 'Tests'. Then extend the existing `TestDevopsConfig` in `backend/devops/tests/models/devops_configs/test_devops_config.py`: `vulnerabilities` defaults to `VulnerabilitiesConfig()`, `None` becomes that default, a mapping is accepted, and anything else raises `SEDevopsConfigInvalidVulnerabilities`. Read the existing test file and `backend/devops/src/erp_devops/models/devops_configs/devops_config.py` first, and keep the existing tests passing.\n\nSpecifications applied:\n- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md: 'Configurable: the disclosure delay 90 days'.\n- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md, E2: a reporting deadline is near, so the maintainers are alerted.\n- D438 docs/specs/06-decisions/technical/d438-repository-layout.md.\n\nThe ticket's assumptions say how long before a deadline the alert comes is taken from configuration, with no value fixed in the model: `alert_lead_h` defaults to None.\n\nInterface (the tests and the code meet on it): 1. `erp_devops.models.config.vulnerabilities.vulnerabilities_config.VulnerabilitiesConfig(BaseModel)`, `ConfigDict(extra='forbid', validate_default=True, frozen=True)`.\n- ClassVars: `DISCLOSURE_DELAY_D_MIN: ClassVar[int] = 1`, `ALERT_LEAD_H_MIN: ClassVar[int] = 1`, `ALERT_CHECK_INTERVAL_S_MIN: ClassVar[int] = 1`.\n- Fields (an int, never a bool, at least its MIN):\n  - `disclosure_delay_d: int = 90`: the days after the report by which disclosure is due (BR-F25-15).\n  - `alert_lead_h: Optional[int] = None`: how many hours before a deadline the maintainers are alerted. None means only passed deadlines are alerted.\n  - `alert_check_interval_s: int = 300`: how often the alert job checks the deadlines.\n- Exceptions, in `erp_devops.models.config.vulnerabilities.exceptions` (grouped file `vulnerabilities_config_exceptions.py`, base first, re-exported): `SEInvalidVulnerabilitiesConfigException`, `SEVulnerabilitiesConfigInvalidAlertCheckIntervalS`, `SEVulnerabilitiesConfigInvalidAlertLeadH`, `SEVulnerabilitiesConfigInvalidDisclosureDelayD`.\n\n2. `erp_devops.models.config.devops_config.DevopsConfig` gains `vulnerabilities: VulnerabilitiesConfig = Field(default_factory=VulnerabilitiesConfig, ...)`.\n- Its `validate_vulnerabilities` (mode='before') turns None into the default and accepts a mapping or a `VulnerabilitiesConfig`.\n- Any other value raises `SEDevopsConfigInvalidVulnerabilities`, a subclass of `SEInvalidDevopsConfigException`, in `erp_devops.models.config.exceptions` (`devops_config_exceptions.py`, re-exported).\n\n3. `backend/devops/conf/app.yaml` gains a section `vulnerabilities:` with `disclosure_delay_d: 90`, `alert_lead_h: 12` and `alert_check_interval_s: 300`.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on both files; `uv run --package devops pytest backend/devops/tests/models/config -n 2` fails only because `VulnerabilitiesConfig`, the `vulnerabilities` field and `SEDevopsConfigInvalidVulnerabilities` do not exist yet, and every test that passed before still passes.",
    "interface": "1. `erp_devops.models.config.vulnerabilities.vulnerabilities_config.VulnerabilitiesConfig(BaseModel)`, `ConfigDict(extra='forbid', validate_default=True, frozen=True)`.\n- ClassVars: `DISCLOSURE_DELAY_D_MIN: ClassVar[int] = 1`, `ALERT_LEAD_H_MIN: ClassVar[int] = 1`, `ALERT_CHECK_INTERVAL_S_MIN: ClassVar[int] = 1`.\n- Fields (an int, never a bool, at least its MIN):\n  - `disclosure_delay_d: int = 90`: the days after the report by which disclosure is due (BR-F25-15).\n  - `alert_lead_h: Optional[int] = None`: how many hours before a deadline the maintainers are alerted. None means only passed deadlines are alerted.\n  - `alert_check_interval_s: int = 300`: how often the alert job checks the deadlines.\n- Exceptions, in `erp_devops.models.config.vulnerabilities.exceptions` (grouped file `vulnerabilities_config_exceptions.py`, base first, re-exported): `SEInvalidVulnerabilitiesConfigException`, `SEVulnerabilitiesConfigInvalidAlertCheckIntervalS`, `SEVulnerabilitiesConfigInvalidAlertLeadH`, `SEVulnerabilitiesConfigInvalidDisclosureDelayD`.\n\n2. `erp_devops.models.config.devops_config.DevopsConfig` gains `vulnerabilities: VulnerabilitiesConfig = Field(default_factory=VulnerabilitiesConfig, ...)`.\n- Its `validate_vulnerabilities` (mode='before') turns None into the default and accepts a mapping or a `VulnerabilitiesConfig`.\n- Any other value raises `SEDevopsConfigInvalidVulnerabilities`, a subclass of `SEInvalidDevopsConfigException`, in `erp_devops.models.config.exceptions` (`devops_config_exceptions.py`, re-exported).\n\n3. `backend/devops/conf/app.yaml` gains a section `vulnerabilities:` with `disclosure_delay_d: 90`, `alert_lead_h: 12` and `alert_check_interval_s: 300`.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Tests: GitHub advisory state change model",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/models/github/advisories/test_enums.py",
      "backend/devops/tests/models/github/advisories/test_github_advisory_change.py"
    ],
    "brief": "Write the pytest tests first for the model that closes or publishes a private GitHub security advisory, and for its enum.\n- `test_enums.py`: one `TestEnums` class with the values of `GithubAdvisoryState`.\n- `test_github_advisory_change.py`: one `TestGithubAdvisoryChange` class with the six model tests of AGENT.md 'Tests'. `test_defaults` builds it with its one required field.\n\nRead `backend/devops/src/erp_devops/models/github/advisories/github_advisory.py` and its tests for the style.\n\nSpecifications applied:\n- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md, E1: the advisory is closed when the report is not a vulnerability.\n- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md: coordinated disclosure, so the advisory is published once fixed.\n- BR-F25-12 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md.\n- D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md.\n\nInterface (the tests and the code meet on it): 1. `erp_devops.models.github.advisories.enums` (new `enums.py`): `GithubAdvisoryState(StrEnum)`, @unique, with CLOSED='closed' and PUBLISHED='published'.\n\n2. `erp_devops.models.github.advisories.github_advisory_change.GithubAdvisoryChange(BaseModel)`, `ConfigDict(extra='forbid', frozen=True)`.\n- Field: `state: GithubAdvisoryState`, required. It is one of the values, given as a member or its text, and its validator is mode='before'.\n- Exceptions, in `erp_devops.models.github.advisories.exceptions`: the new grouped file `github_advisory_change_exceptions.py` with `SEInvalidGithubAdvisoryChangeException(Exception)` first, then `SEGithubAdvisoryChangeInvalidState`, both re-exported by the package's `__init__.py` with a sorted `__all__`.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on both files; `uv run --package devops pytest backend/devops/tests/models/github/advisories -n 2` fails only because the enum and the model do not exist yet.",
    "interface": "1. `erp_devops.models.github.advisories.enums` (new `enums.py`): `GithubAdvisoryState(StrEnum)`, @unique, with CLOSED='closed' and PUBLISHED='published'.\n\n2. `erp_devops.models.github.advisories.github_advisory_change.GithubAdvisoryChange(BaseModel)`, `ConfigDict(extra='forbid', frozen=True)`.\n- Field: `state: GithubAdvisoryState`, required. It is one of the values, given as a member or its text, and its validator is mode='before'.\n- Exceptions, in `erp_devops.models.github.advisories.exceptions`: the new grouped file `github_advisory_change_exceptions.py` with `SEInvalidGithubAdvisoryChangeException(Exception)` first, then `SEGithubAdvisoryChangeInvalidState`, both re-exported by the package's `__init__.py` with a sorted `__all__`.",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Tests: vulnerability case and alert repositories",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/storage/vulnerability/test_vulnerability_case_repository.py",
      "backend/devops/tests/storage/vulnerability/test_vulnerability_alert_repository.py"
    ],
    "brief": "Write the pytest tests first for the two append-only repositories of the vulnerability cases, on real files under `tmp_path`, with no mocks. Read `backend/devops/src/erp_devops/storage/budget_notice/budget_notice.py` and `request_budget_repository.py` and their tests in `backend/devops/tests/storage/budgets/` first: they are the pattern on `JsonLinesRepository`.\n\nWhat to cover:\n- **Versions.** Each change of a case is a new version. `read` returns the latest version and `history` returns every version, oldest first.\n- **Idempotent writes.** `create` of an existing advisory stores nothing. `add` of an alert already stored answers False.\n- **Refused operations.** `delete` of a case is refused, because the 10-year retention is provisional (E-F25-12, D574); `update` and `delete` of an alert are refused too.\n- **Paging.** Alerts are listed newest first.\n- **Bad lines.** A line that does not validate raises the unreadable error.\n- **Missing file.** No file means no record.\n\nBuild the models from the interface of task K01, which is pinned in the briefs of K01 and K15. Its essentials: `VulnerabilityCase(advisory, reported_at, changed_at, ...)`, and `VulnerabilityAlert(advisory, kind, status, due, raised_at)` with `kind` a `VulnerabilityDeadlineKind` and `status` NEAR or PASSED.\n\nSpecifications applied:\n- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md: the audit of every creation and change with who, when, the old and the new value, and the retention.\n- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md, E2: the alerts.\n- D438 docs/specs/06-decisions/technical/d438-repository-layout.md.\n\nInterface (the tests and the code meet on it): Storage layer of the closed devops service, in `backend/devops/src/erp_devops/storage/vulnerability/`. Both repositories subclass `erp_devops.storage.json_lines.json_lines_repository.JsonLinesRepository`: constructor `(path: Path, logger: Optional[Logger] = None)`, and the blocking helpers `_append(line)` and `_read_lines()`, called through `asyncio.to_thread`.\n\n1. `vulnerability_case_repository.VulnerabilityCaseRepository(JsonLinesRepository[VulnerabilityCase, str, VulnerabilityCase, VulnerabilityCase, NoPayload])`. One JSON line per version of a case, append-only.\n- `async def create(self, payload: VulnerabilityCase) -> VulnerabilityCase`: stores the first version. When the advisory already has a version, it stores nothing and returns the latest version.\n- `async def read(self, key: str) -> Optional[VulnerabilityCase]`: the latest version of the advisory, or None.\n- `async def update(self, key: str, change: VulnerabilityCase) -> VulnerabilityCase`: appends `change` as the new version and returns it.\n- `async def delete(self, key: str) -> None`: always raises `SEOperationNotSupportedError` (from `erp_devops.models.exceptions`).\n- `async def list(self, query: NoPayload) -> List[VulnerabilityCase]`: the latest version of every advisory, in the order the advisories were first stored.\n- `async def history(self, key: str) -> List[VulnerabilityCase]`: every version of the advisory, oldest first, or an empty list.\n- Errors:\n  - `update` raises `SEVulnerabilityCaseRecordMissingError` when the advisory has no version, or when `change.advisory != key`.\n  - A stored line that does not validate raises `SEVulnerabilityCaseRecordUnreadableError`.\n\n2. `vulnerability_alert_repository.VulnerabilityAlertRepository(JsonLinesRepository[VulnerabilityAlert, Tuple[str, VulnerabilityDeadlineKind, VulnerabilityDeadlineStatus], VulnerabilityAlert, NoPayload, Tuple[int, int]])`. The key of an alert is `(advisory, kind, status)`.\n- `async def add(self, alert: VulnerabilityAlert) -> bool`: True when stored, False when that key already has an alert.\n- `async def create(self, payload: VulnerabilityAlert) -> VulnerabilityAlert`: calls `add` and returns `payload`.\n- `async def read(self, key: Tuple[str, VulnerabilityDeadlineKind, VulnerabilityDeadlineStatus]) -> Optional[VulnerabilityAlert]`.\n- `async def list(self, query: Tuple[int, int]) -> List[VulnerabilityAlert]`: the page `(offset, limit)`, newest `raised_at` first, with the stored position breaking a tie. Empty past the end.\n- `async def count(self) -> int`: how many alerts are stored.\n- `async def update(self, key, change: NoPayload) -> VulnerabilityAlert` and `async def delete(self, key) -> None`: always raise `SEOperationNotSupportedError`.\n- A stored line that does not validate raises `SEVulnerabilityAlertRecordUnreadableError`.\n\n3. `erp_devops.storage.vulnerability.exceptions`: the grouped file `vulnerability_storage_errors.py`, re-exported with a sorted `__all__`. `SEVulnerabilityStorageError(Exception)` first, then its subclasses `SEVulnerabilityAlertRecordUnreadableError`, `SEVulnerabilityCaseRecordMissingError` and `SEVulnerabilityCaseRecordUnreadableError`.\n- A file that cannot be read or written raises the base's `SEJsonLinesFileUnreadableError` or `SEJsonLinesFileUnwritableError`, from `erp_devops.storage.exceptions`.\n- **No line content is ever logged**, only the advisory id and counts.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on both files; `uv run --package devops pytest backend/devops/tests/storage/vulnerability/test_vulnerability_case_repository.py backend/devops/tests/storage/vulnerability/test_vulnerability_alert_repository.py -n 2` fails only because the repositories, their errors or the K01 models do not exist yet.",
    "interface": "Storage layer of the closed devops service, in `backend/devops/src/erp_devops/storage/vulnerability/`. Both repositories subclass `erp_devops.storage.json_lines.json_lines_repository.JsonLinesRepository`: constructor `(path: Path, logger: Optional[Logger] = None)`, and the blocking helpers `_append(line)` and `_read_lines()`, called through `asyncio.to_thread`.\n\n1. `vulnerability_case_repository.VulnerabilityCaseRepository(JsonLinesRepository[VulnerabilityCase, str, VulnerabilityCase, VulnerabilityCase, NoPayload])`. One JSON line per version of a case, append-only.\n- `async def create(self, payload: VulnerabilityCase) -> VulnerabilityCase`: stores the first version. When the advisory already has a version, it stores nothing and returns the latest version.\n- `async def read(self, key: str) -> Optional[VulnerabilityCase]`: the latest version of the advisory, or None.\n- `async def update(self, key: str, change: VulnerabilityCase) -> VulnerabilityCase`: appends `change` as the new version and returns it.\n- `async def delete(self, key: str) -> None`: always raises `SEOperationNotSupportedError` (from `erp_devops.models.exceptions`).\n- `async def list(self, query: NoPayload) -> List[VulnerabilityCase]`: the latest version of every advisory, in the order the advisories were first stored.\n- `async def history(self, key: str) -> List[VulnerabilityCase]`: every version of the advisory, oldest first, or an empty list.\n- Errors:\n  - `update` raises `SEVulnerabilityCaseRecordMissingError` when the advisory has no version, or when `change.advisory != key`.\n  - A stored line that does not validate raises `SEVulnerabilityCaseRecordUnreadableError`.\n\n2. `vulnerability_alert_repository.VulnerabilityAlertRepository(JsonLinesRepository[VulnerabilityAlert, Tuple[str, VulnerabilityDeadlineKind, VulnerabilityDeadlineStatus], VulnerabilityAlert, NoPayload, Tuple[int, int]])`. The key of an alert is `(advisory, kind, status)`.\n- `async def add(self, alert: VulnerabilityAlert) -> bool`: True when stored, False when that key already has an alert.\n- `async def create(self, payload: VulnerabilityAlert) -> VulnerabilityAlert`: calls `add` and returns `payload`.\n- `async def read(self, key: Tuple[str, VulnerabilityDeadlineKind, VulnerabilityDeadlineStatus]) -> Optional[VulnerabilityAlert]`.\n- `async def list(self, query: Tuple[int, int]) -> List[VulnerabilityAlert]`: the page `(offset, limit)`, newest `raised_at` first, with the stored position breaking a tie. Empty past the end.\n- `async def count(self) -> int`: how many alerts are stored.\n- `async def update(self, key, change: NoPayload) -> VulnerabilityAlert` and `async def delete(self, key) -> None`: always raise `SEOperationNotSupportedError`.\n- A stored line that does not validate raises `SEVulnerabilityAlertRecordUnreadableError`.\n\n3. `erp_devops.storage.vulnerability.exceptions`: the grouped file `vulnerability_storage_errors.py`, re-exported with a sorted `__all__`. `SEVulnerabilityStorageError(Exception)` first, then its subclasses `SEVulnerabilityAlertRecordUnreadableError`, `SEVulnerabilityCaseRecordMissingError` and `SEVulnerabilityCaseRecordUnreadableError`.\n- A file that cannot be read or written raises the base's `SEJsonLinesFileUnreadableError` or `SEJsonLinesFileUnwritableError`, from `erp_devops.storage.exceptions`.\n- **No line content is ever logged**, only the advisory id and counts.",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "Tests: closing and publishing a private advisory on GitHub",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/storage/vulnerability/vulnerability_repository/test_advisory_states.py",
      "backend/devops/tests/storage/vulnerability/vulnerability/helpers.py"
    ],
    "brief": "Write the pytest tests first for the new `update` of the existing `VulnerabilityRepository`. It changes the state of a private security advisory on GitHub through the PATCH API.\n\nFirst read the folder's `conftest.py`, `helpers.py`, `test_advisories.py` and `test_failures.py`, and the stand-in GitHub server of `backend/devops/tests/support/stand_in/`, which answers PATCH. Use them as they are. Add to `helpers.py` only the constants or builders the new file needs, and change nothing the other tests rely on. Do not change `conftest.py`.\n\nOne `TestAdvisoryStates` class covers:\n- the PATCH path and the JSON body `{'state': 'closed'}` or `{'state': 'published'}`, sent with the installation token after the JWT exchange;\n- the advisory read from the answer;\n- a 5xx or a 429 raises `SEGithubNotAnsweringError`, and so does a lost connection;\n- a 404 or 422, an answer that is not a JSON object, or an empty key raises `SEGithubRefusedError`;\n- a missing private key raises `SESecretUnreadableError`;\n- no token and no body text appears in the logs (caplog).\n\nSpecifications applied:\n- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md, E1: the advisory is closed and the reporter told.\n- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md: coordinated disclosure.\n- BR-F25-12 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md: no public issue.\n- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md.\n\nInterface (the tests and the code meet on it): 1. `erp_devops.storage.vulnerability.vulnerability_repository.VulnerabilityRepository` (existing) becomes `BaseRepository[GithubAdvisory, str, GithubAdvisoryDraft, GithubAdvisoryChange, NoPayload]`. Its constructor is unchanged: `(config: GithubAppConfig, secrets_dir: Path, logger: Optional[Logger] = None)`.\n\n2. New method `async def update(self, key: str, change: GithubAdvisoryChange) -> GithubAdvisory`.\n- It exchanges the App's JWT for an installation token, as `create` does.\n- It then sends `PATCH /repos/{config.owner}/{config.repository}/security-advisories/{key}` with the JSON body `{'state': change.state.value}`.\n- It returns the `GithubAdvisory` read from the answer.\n- It raises:\n  - `SEGithubNotAnsweringError` on a transport error, a 5xx or a 429;\n  - `SEGithubRefusedError` on any other non-2xx status, an invalid answer, an empty or whitespace `key`, or a missing `app_id` or `installation_id`;\n  - `SESecretUnreadableError` when the private key cannot be read.\n- All three come from `erp_devops.storage.exceptions`.\n\n3. `read`, `delete` and `list` stay unsupported.\n\n4. `GithubAdvisoryChange(state: GithubAdvisoryState)` is in `erp_devops.models.github.advisories.github_advisory_change`. `GithubAdvisoryState` (CLOSED='closed', PUBLISHED='published') is in `erp_devops.models.github.advisories.enums`.\n\n5. **The token, the key and the body are never logged**: only the HTTP status or the type of the error.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the two files; `uv run --package devops pytest backend/devops/tests/storage/vulnerability/vulnerability_repository -n 2` fails only in `test_advisory_states.py`, because `update` is still unsupported or `GithubAdvisoryChange` does not exist yet, and the other files still pass.",
    "interface": "1. `erp_devops.storage.vulnerability.vulnerability_repository.VulnerabilityRepository` (existing) becomes `BaseRepository[GithubAdvisory, str, GithubAdvisoryDraft, GithubAdvisoryChange, NoPayload]`. Its constructor is unchanged: `(config: GithubAppConfig, secrets_dir: Path, logger: Optional[Logger] = None)`.\n\n2. New method `async def update(self, key: str, change: GithubAdvisoryChange) -> GithubAdvisory`.\n- It exchanges the App's JWT for an installation token, as `create` does.\n- It then sends `PATCH /repos/{config.owner}/{config.repository}/security-advisories/{key}` with the JSON body `{'state': change.state.value}`.\n- It returns the `GithubAdvisory` read from the answer.\n- It raises:\n  - `SEGithubNotAnsweringError` on a transport error, a 5xx or a 429;\n  - `SEGithubRefusedError` on any other non-2xx status, an invalid answer, an empty or whitespace `key`, or a missing `app_id` or `installation_id`;\n  - `SESecretUnreadableError` when the private key cannot be read.\n- All three come from `erp_devops.storage.exceptions`.\n\n3. `read`, `delete` and `list` stay unsupported.\n\n4. `GithubAdvisoryChange(state: GithubAdvisoryState)` is in `erp_devops.models.github.advisories.github_advisory_change`. `GithubAdvisoryState` (CLOSED='closed', PUBLISHED='published') is in `erp_devops.models.github.advisories.enums`.\n\n5. **The token, the key and the body are never logged**: only the HTTP status or the type of the error.",
    "wave": 1
  },
  {
    "id": "K07",
    "title": "Tests: CRA deadline calculator",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/vulnerabilities/test_cra_deadline_calculator.py"
    ],
    "brief": "Write the pytest tests first for `CraDeadlineCalculator`, which computes the CRA deadlines of a vulnerability case and decides which of them call for an alert. Use one `TestCraDeadlineCalculator` class with parametrised cases, fixed aware UTC datetimes and no mocks.\n\nCover these cases:\n- **Acceptance criterion 2:** a case exploited since 2026-11-12T09:00Z has its early warning due 2026-11-13T09:00Z and its notification due 2026-11-15T09:00Z.\n- **Acceptance criterion 3:** a fix released 2026-11-14T00:00Z on an exploited case has its final report due 2026-11-28T00:00Z.\n- **Acceptance criterion 7:** a case that is not exploited has no EU deadline, only the disclosure deadline.\n- **Disclosure delay:** due 90 days after `reported_at` by default, and after the configured delay otherwise.\n- **Closed case:** a CLOSED case has no deadline.\n- **Statuses at their boundaries:** DONE, PASSED one second after `due`, NEAR exactly `alert_lead_h` hours before, and PENDING one second earlier. NEAR never appears when `alert_lead_h` is None.\n- **Alerts:** `due_alerts` returns one alert for each NEAR or PASSED deadline, and none for a DONE one.\n\nBuild the models from the interfaces of tasks K01 (`VulnerabilityCase`, `VulnerabilityDeadline`, `VulnerabilityAlert` and the enums) and K03 (`VulnerabilitiesConfig`), pinned in their briefs.\n\nSpecifications applied:\n- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md: its examples.\n- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md: acceptance criteria 1 and 2, alternative flow 2a and error flow 3e.\n- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md, E2.\n- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md: the deadlines are computed.\n- S-F25-22 docs/specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md: the Error state, a deadline near or passed.\n\nInterface (the tests and the code meet on it): `erp_devops.service.vulnerabilities.cra_deadline_calculator.CraDeadlineCalculator`, a plain class of the service layer.\n- ClassVars: `EARLY_WARNING_H: ClassVar[int] = 24`, `NOTIFICATION_H: ClassVar[int] = 72`, `FINAL_REPORT_D: ClassVar[int] = 14`.\n- `def __init__(self, config: VulnerabilitiesConfig, logger: Optional[Logger] = None) -> None`, where `config` comes from `erp_devops.models.config.vulnerabilities.vulnerabilities_config`.\n\n1. `def deadlines(self, case: VulnerabilityCase, now: datetime) -> List[VulnerabilityDeadline]`.\n- It returns at most four deadlines, in this order. A CLOSED case returns an empty list.\n  1. EARLY_WARNING, when `exploited` and `exploited_at` are set: `due = exploited_at + 24 h` and `done_at = early_warning_sent_at`.\n  2. NOTIFICATION, under the same condition: `due = exploited_at + 72 h` and `done_at = notification_sent_at`.\n  3. FINAL_REPORT, when `exploited` and `fix_released_at` are set: `due = fix_released_at + 14 days` and `done_at = final_report_sent_at`.\n  4. DISCLOSURE, always: `due = reported_at + config.disclosure_delay_d days` and `done_at = disclosed_at`.\n- The status of each deadline, the first rule that applies:\n  - DONE when `done_at` is set;\n  - PASSED when `now > due`;\n  - NEAR when `config.alert_lead_h` is not None and `now >= due - alert_lead_h hours`;\n  - PENDING otherwise.\n\n2. `def due_alerts(self, case: VulnerabilityCase, now: datetime) -> List[VulnerabilityAlert]`: one `VulnerabilityAlert(advisory=case.advisory, kind, status, due, raised_at=now)` for each deadline whose status is NEAR or PASSED, in the order of `deadlines`.\n\n3. Both methods are sync and raise nothing for a valid case. They log at DEBUG only.\n\nThe models come from `erp_devops.models.vulnerabilities`: `vulnerability_case.VulnerabilityCase`, `vulnerability_deadline.VulnerabilityDeadline`, `vulnerability_alert.VulnerabilityAlert`, and from `enums`, `VulnerabilityDeadlineKind` and `VulnerabilityDeadlineStatus`.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the file; `uv run --package devops pytest backend/devops/tests/service/vulnerabilities/test_cra_deadline_calculator.py -n 2` fails only because the calculator or the models it uses do not exist yet.",
    "interface": "`erp_devops.service.vulnerabilities.cra_deadline_calculator.CraDeadlineCalculator`, a plain class of the service layer.\n- ClassVars: `EARLY_WARNING_H: ClassVar[int] = 24`, `NOTIFICATION_H: ClassVar[int] = 72`, `FINAL_REPORT_D: ClassVar[int] = 14`.\n- `def __init__(self, config: VulnerabilitiesConfig, logger: Optional[Logger] = None) -> None`, where `config` comes from `erp_devops.models.config.vulnerabilities.vulnerabilities_config`.\n\n1. `def deadlines(self, case: VulnerabilityCase, now: datetime) -> List[VulnerabilityDeadline]`.\n- It returns at most four deadlines, in this order. A CLOSED case returns an empty list.\n  1. EARLY_WARNING, when `exploited` and `exploited_at` are set: `due = exploited_at + 24 h` and `done_at = early_warning_sent_at`.\n  2. NOTIFICATION, under the same condition: `due = exploited_at + 72 h` and `done_at = notification_sent_at`.\n  3. FINAL_REPORT, when `exploited` and `fix_released_at` are set: `due = fix_released_at + 14 days` and `done_at = final_report_sent_at`.\n  4. DISCLOSURE, always: `due = reported_at + config.disclosure_delay_d days` and `done_at = disclosed_at`.\n- The status of each deadline, the first rule that applies:\n  - DONE when `done_at` is set;\n  - PASSED when `now > due`;\n  - NEAR when `config.alert_lead_h` is not None and `now >= due - alert_lead_h hours`;\n  - PENDING otherwise.\n\n2. `def due_alerts(self, case: VulnerabilityCase, now: datetime) -> List[VulnerabilityAlert]`: one `VulnerabilityAlert(advisory=case.advisory, kind, status, due, raised_at=now)` for each deadline whose status is NEAR or PASSED, in the order of `deadlines`.\n\n3. Both methods are sync and raise nothing for a valid case. They log at DEBUG only.\n\nThe models come from `erp_devops.models.vulnerabilities`: `vulnerability_case.VulnerabilityCase`, `vulnerability_deadline.VulnerabilityDeadline`, `vulnerability_alert.VulnerabilityAlert`, and from `enums`, `VulnerabilityDeadlineKind` and `VulnerabilityDeadlineStatus`.",
    "wave": 1
  },
  {
    "id": "K08",
    "title": "Tests: vulnerability case service lifecycle",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/vulnerabilities/vulnerability_case_service/conftest.py",
      "backend/devops/tests/service/vulnerabilities/vulnerability_case_service/helpers.py",
      "backend/devops/tests/service/vulnerabilities/vulnerability_case_service/test_opening_and_assessment.py",
      "backend/devops/tests/service/vulnerabilities/vulnerability_case_service/test_closure.py",
      "backend/devops/tests/service/vulnerabilities/vulnerability_case_service/test_reports.py",
      "backend/devops/tests/service/vulnerabilities/vulnerability_case_service/test_fix_and_disclosure.py",
      "backend/devops/tests/service/vulnerabilities/vulnerability_case_service/reads/test_reads.py"
    ],
    "brief": "Write the pytest tests first for `VulnerabilityCaseService`, the business rules of the vulnerability case.\n\n**Set-up:**\n- Use the real `VulnerabilityCaseRepository` on `tmp_path`.\n- Use the real `VulnerabilityRepository`, pointed at the stand-in GitHub server of `backend/devops/tests/support/stand_in/`. Read how `backend/devops/tests/storage/vulnerability/vulnerability/conftest.py` starts the stand-in and writes the App's key, and do the same in this folder's `conftest.py`.\n- Use a real `CraDeadlineCalculator` and a fixed clock: a callable that returns a settable aware datetime.\n- Use no `unittest.mock`.\n- Put the shared builders in `helpers.py`, imported by full path, and write one class per file. `reads/test_reads.py` uses the fixtures of the parent `conftest.py`.\n\n**Acceptance criteria to cover:**\n- **1:** opening a case and every transition send no request to the stand-in's `/issues` paths, so no public issue is created.\n- **2:** a case confirmed and exploited at 2026-11-12T09:00Z shows its early warning due 2026-11-13T09:00Z and its notification due 2026-11-15T09:00Z in `get`.\n- **3:** a fix released 2026-11-14 on an exploited case gives a final report due 2026-11-28.\n- **4:** disclosing a REPORTED or CONFIRMED case raises `SEVulnerabilityCaseDisclosureBeforeFixError`, and the stand-in receives no PATCH.\n- **5:** closing a case PATCHes the advisory to 'closed' on the stand-in, and records the reason and the date.\n- **7:** a case that is not exploited refuses every report with `SEVulnerabilityCaseReportRefusedError`, yet it is fixed and disclosed.\n- **8:** fixing a CONFIRMED case needs a `VulnerabilityFix`, whose model refuses a missing failing test. Assert the stored `failing_test`.\n\n**Also cover:**\n- every refused transition;\n- the order of the reports;\n- each report sent once;\n- the `history`, one version per change, with `changed_by` and `changed_at`;\n- `actions_of` for each state;\n- the GitHub retries: a 503 then a 200 succeeds, and three 503s raise `SEVulnerabilityCaseAdvisoryNotAnsweringError` with nothing saved;\n- `SEVulnerabilityCaseNotFoundError` for an unknown advisory;\n- in `reads/test_reads.py`, the list views, the filters, the facets including `disclosed_month`, the cursor, and the refusal of a bad limit, cursor or view.\n\n**Specifications applied:**\n- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md: the main flow, alternative flow 2a, and error flows 1e and 'retried first'.\n- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md.\n- BR-F25-12 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md.\n- BR-F25-08 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md.\n- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md, E1.\n- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md: the lifecycle and the audit.\n- S-F25-L12 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l12-vulnerability-cases.md: the views, the facets, 50 rows a page.\n- Performance docs/specs/05-non-functional/performance.md: lists are paged on the server.\n\nInterface (the tests and the code meet on it): `erp_devops.service.vulnerabilities.vulnerability_case_service.VulnerabilityCaseService(BaseService[VulnerabilityCaseDetail, str, VulnerabilityCaseOpening, VulnerabilityAssessment, VulnerabilityCaseFilter])`. Its base is `erp_devops.entities.base_service.BaseService`.\n\n- ClassVars: `RETRIES: ClassVar[int] = 2` (GitHub retries after the first try), `LIMIT_MIN: ClassVar[int] = 1`, `LIMIT_MAX: ClassVar[int] = 50`, `CURSOR_PREFIX: ClassVar[str] = 'o'`, `FACETS: ClassVar[Tuple[str, ...]] = ('state', 'severity', 'exploited', 'disclosed_month')`.\n- `def __init__(self, cases: VulnerabilityCaseRepository, advisories: VulnerabilityRepository, calculator: CraDeadlineCalculator, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None`. The clock defaults to `datetime.now(UTC)`.\n\n**What every change does:**\n- It writes a new version through `cases.update` with `changed_at = clock()` and `changed_by = by`, and logs at INFO.\n- It returns the `VulnerabilityCaseDetail` of the case.\n- An unknown advisory raises `SEVulnerabilityCaseNotFoundError`.\n- A state that does not allow the change raises `SEVulnerabilityCaseTransitionRefusedError`, unless a more specific error is named below.\n\n**The detail:** `case` is the latest version. `deadlines` is `calculator.deadlines(case, clock())`. `history` is `cases.history(advisory)`, oldest first. `actions` is `actions_of(case)`.\n\n**Sync method:**\n- `def actions_of(self, case: VulnerabilityCase) -> List[VulnerabilityCaseAction]`, by state:\n  - REPORTED: ASSESS, CONFIRM, CLOSE.\n  - CONFIRMED: ASSESS, FIX, plus SEND_EARLY_WARNING when exploited and not sent, plus SEND_NOTIFICATION when exploited, the early warning sent and the notification not sent.\n  - FIXED: DISCLOSE, plus each report the exploited case may still send.\n  - DISCLOSED: SEND_FINAL_REPORT when exploited and the final report is not sent; nothing otherwise.\n  - CLOSED: nothing.\n\n**Async methods:**\n- `async def open(self, payload: VulnerabilityCaseOpening, by: Optional[ActorRole]) -> VulnerabilityCaseDetail`: creates a REPORTED case with `reported_at = payload.reported_at` and `changed_at = clock()`. It is idempotent: an existing advisory returns its detail unchanged.\n- `async def create(self, payload: VulnerabilityCaseOpening) -> VulnerabilityCaseDetail`: `open(payload, None)`, for the intake.\n- `async def get(self, key: str) -> Optional[VulnerabilityCaseDetail]`: None when the advisory is unknown.\n- `async def update(self, key: str, change: VulnerabilityAssessment) -> VulnerabilityCaseDetail` and `async def delete(self, key: str) -> None`: always raise `SEOperationNotSupportedError`, because the case is changed only through its named transitions.\n- `async def assess(self, key: str, assessment: VulnerabilityAssessment, by: ActorRole) -> VulnerabilityCaseDetail`:\n  - allowed in REPORTED or CONFIRMED only; it sets `severity` and `exploited`;\n  - in REPORTED, `exploited_at` stays None;\n  - in CONFIRMED, setting `exploited` from false to true sets `exploited_at = clock()`;\n  - setting it from true to false clears `exploited_at`, and is refused with `SEVulnerabilityCaseReportRefusedError` once any report is sent.\n- `async def confirm(self, key: str, assessment: VulnerabilityAssessment, by: ActorRole) -> VulnerabilityCaseDetail`: moves REPORTED to CONFIRMED with `confirmed_at = clock()`, the severity and exploited of the assessment, and `exploited_at = clock()` when exploited.\n- `async def close(self, key: str, closure: VulnerabilityClosure, by: ActorRole) -> VulnerabilityCaseDetail`:\n  - moves REPORTED to CLOSED;\n  - first calls `advisories.update(key, GithubAdvisoryChange(state=GithubAdvisoryState.CLOSED))`, then saves `closed_at = clock()` and `closure_reason = closure.reason`;\n  - nothing is saved when GitHub fails.\n- `async def send_report(self, key: str, kind: VulnerabilityReportKind, by: ActorRole) -> VulnerabilityCaseDetail`. It refuses with `SEVulnerabilityCaseReportRefusedError` when:\n  - the case is not exploited, or is REPORTED or CLOSED;\n  - the report is already sent;\n  - it is NOTIFICATION before the early warning;\n  - it is FINAL_REPORT outside FIXED or DISCLOSED, or before the notification.\n  Otherwise it sets the matching `*_sent_at = clock()`. Nothing calls an EU platform: the report is recorded and dated.\n- `async def fix(self, key: str, fix: VulnerabilityFix, by: ActorRole) -> VulnerabilityCaseDetail`: moves CONFIRMED to FIXED, setting `fix = fix.release`, `fix_released_at = fix.released_at` and `failing_test = fix.failing_test`.\n- `async def disclose(self, key: str, by: ActorRole) -> VulnerabilityCaseDetail`:\n  - moves FIXED to DISCLOSED;\n  - from REPORTED or CONFIRMED it raises `SEVulnerabilityCaseDisclosureBeforeFixError` and calls GitHub not at all;\n  - from CLOSED or DISCLOSED it raises `SEVulnerabilityCaseTransitionRefusedError`;\n  - it calls `advisories.update(key, GithubAdvisoryChange(state=GithubAdvisoryState.PUBLISHED))`, then saves `disclosed_at = clock()`.\n- `async def list(self, query: VulnerabilityCaseFilter) -> ListPage`, where `ListPage` comes from `erp_devops.models.list_pages.list_page`:\n  - the view is 'all' or None (every case, `reported_at` newest first), 'open' (REPORTED, CONFIRMED or FIXED, same order), or 'recently-changed' (`changed_at` newest first);\n  - it then filters on `state`, `severity` and `exploited`;\n  - `facets` are counted on the filtered rows: `state`, `severity` (unset left out), `exploited` ('true' or 'false') and `disclosed_month` ('YYYY-MM' of `disclosed_at`, disclosed cases only);\n  - `total` is the filtered count;\n  - each item is `{'advisory', 'state', 'severity', 'exploited', 'notification_due', 'notification_sent_at', 'fix', 'disclosed_at', 'changed_at', 'attention'}`, JSON values. `attention` is true when a deadline is NEAR or PASSED;\n  - `next_cursor` is 'o<offset>', or None on the last page;\n  - a limit outside 1 to 50 raises `SEReadInvalidLimitError`, a bad cursor `SEReadInvalidCursorError`, and an unknown view `SEReadInvalidViewError`, all from `erp_devops.service.exceptions`.\n\n**GitHub retries:** a call that raises `SEGithubNotAnsweringError` is tried again, RETRIES times at most. The last failure raises `SEVulnerabilityCaseAdvisoryNotAnsweringError`. A `SEGithubRefusedError` or a `SESecretUnreadableError` raises `SEVulnerabilityCaseAdvisoryRefusedError`, with no retry. Both keep the cause.\n\n**Errors:** `erp_devops.service.vulnerabilities.exceptions`, grouped file `vulnerability_case_errors.py`. `SEVulnerabilityCaseError(Exception)` first, then its subclasses `SEVulnerabilityCaseAdvisoryNotAnsweringError`, `SEVulnerabilityCaseAdvisoryRefusedError`, `SEVulnerabilityCaseDisclosureBeforeFixError`, `SEVulnerabilityCaseNotFoundError`, `SEVulnerabilityCaseReportRefusedError` and `SEVulnerabilityCaseTransitionRefusedError`.\n\n**Imports it builds on:**\n- `VulnerabilityCase`, `VulnerabilityCaseDetail` and the enums of `erp_devops.models.vulnerabilities`;\n- `VulnerabilityCaseOpening`, `VulnerabilityAssessment`, `VulnerabilityClosure`, `VulnerabilityFix` and `VulnerabilityCaseFilter` of `erp_devops.models.vulnerabilities.changes`;\n- `VulnerabilityCaseRepository` of `erp_devops.storage.vulnerability.vulnerability_case_repository`;\n- `VulnerabilityRepository.update(key, GithubAdvisoryChange)`;\n- `CraDeadlineCalculator` of `erp_devops.service.vulnerabilities.cra_deadline_calculator`;\n- `ActorRole` of `erp_devops.models.audit.enums`.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the files; `uv run --package devops pytest backend/devops/tests/service/vulnerabilities/vulnerability_case_service -n 2` collects every file and fails only because the service, its errors or the models and repositories it uses do not exist yet.",
    "interface": "`erp_devops.service.vulnerabilities.vulnerability_case_service.VulnerabilityCaseService(BaseService[VulnerabilityCaseDetail, str, VulnerabilityCaseOpening, VulnerabilityAssessment, VulnerabilityCaseFilter])`. Its base is `erp_devops.entities.base_service.BaseService`.\n\n- ClassVars: `RETRIES: ClassVar[int] = 2` (GitHub retries after the first try), `LIMIT_MIN: ClassVar[int] = 1`, `LIMIT_MAX: ClassVar[int] = 50`, `CURSOR_PREFIX: ClassVar[str] = 'o'`, `FACETS: ClassVar[Tuple[str, ...]] = ('state', 'severity', 'exploited', 'disclosed_month')`.\n- `def __init__(self, cases: VulnerabilityCaseRepository, advisories: VulnerabilityRepository, calculator: CraDeadlineCalculator, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None`. The clock defaults to `datetime.now(UTC)`.\n\n**What every change does:**\n- It writes a new version through `cases.update` with `changed_at = clock()` and `changed_by = by`, and logs at INFO.\n- It returns the `VulnerabilityCaseDetail` of the case.\n- An unknown advisory raises `SEVulnerabilityCaseNotFoundError`.\n- A state that does not allow the change raises `SEVulnerabilityCaseTransitionRefusedError`, unless a more specific error is named below.\n\n**The detail:** `case` is the latest version. `deadlines` is `calculator.deadlines(case, clock())`. `history` is `cases.history(advisory)`, oldest first. `actions` is `actions_of(case)`.\n\n**Sync method:**\n- `def actions_of(self, case: VulnerabilityCase) -> List[VulnerabilityCaseAction]`, by state:\n  - REPORTED: ASSESS, CONFIRM, CLOSE.\n  - CONFIRMED: ASSESS, FIX, plus SEND_EARLY_WARNING when exploited and not sent, plus SEND_NOTIFICATION when exploited, the early warning sent and the notification not sent.\n  - FIXED: DISCLOSE, plus each report the exploited case may still send.\n  - DISCLOSED: SEND_FINAL_REPORT when exploited and the final report is not sent; nothing otherwise.\n  - CLOSED: nothing.\n\n**Async methods:**\n- `async def open(self, payload: VulnerabilityCaseOpening, by: Optional[ActorRole]) -> VulnerabilityCaseDetail`: creates a REPORTED case with `reported_at = payload.reported_at` and `changed_at = clock()`. It is idempotent: an existing advisory returns its detail unchanged.\n- `async def create(self, payload: VulnerabilityCaseOpening) -> VulnerabilityCaseDetail`: `open(payload, None)`, for the intake.\n- `async def get(self, key: str) -> Optional[VulnerabilityCaseDetail]`: None when the advisory is unknown.\n- `async def update(self, key: str, change: VulnerabilityAssessment) -> VulnerabilityCaseDetail` and `async def delete(self, key: str) -> None`: always raise `SEOperationNotSupportedError`, because the case is changed only through its named transitions.\n- `async def assess(self, key: str, assessment: VulnerabilityAssessment, by: ActorRole) -> VulnerabilityCaseDetail`:\n  - allowed in REPORTED or CONFIRMED only; it sets `severity` and `exploited`;\n  - in REPORTED, `exploited_at` stays None;\n  - in CONFIRMED, setting `exploited` from false to true sets `exploited_at = clock()`;\n  - setting it from true to false clears `exploited_at`, and is refused with `SEVulnerabilityCaseReportRefusedError` once any report is sent.\n- `async def confirm(self, key: str, assessment: VulnerabilityAssessment, by: ActorRole) -> VulnerabilityCaseDetail`: moves REPORTED to CONFIRMED with `confirmed_at = clock()`, the severity and exploited of the assessment, and `exploited_at = clock()` when exploited.\n- `async def close(self, key: str, closure: VulnerabilityClosure, by: ActorRole) -> VulnerabilityCaseDetail`:\n  - moves REPORTED to CLOSED;\n  - first calls `advisories.update(key, GithubAdvisoryChange(state=GithubAdvisoryState.CLOSED))`, then saves `closed_at = clock()` and `closure_reason = closure.reason`;\n  - nothing is saved when GitHub fails.\n- `async def send_report(self, key: str, kind: VulnerabilityReportKind, by: ActorRole) -> VulnerabilityCaseDetail`. It refuses with `SEVulnerabilityCaseReportRefusedError` when:\n  - the case is not exploited, or is REPORTED or CLOSED;\n  - the report is already sent;\n  - it is NOTIFICATION before the early warning;\n  - it is FINAL_REPORT outside FIXED or DISCLOSED, or before the notification.\n  Otherwise it sets the matching `*_sent_at = clock()`. Nothing calls an EU platform: the report is recorded and dated.\n- `async def fix(self, key: str, fix: VulnerabilityFix, by: ActorRole) -> VulnerabilityCaseDetail`: moves CONFIRMED to FIXED, setting `fix = fix.release`, `fix_released_at = fix.released_at` and `failing_test = fix.failing_test`.\n- `async def disclose(self, key: str, by: ActorRole) -> VulnerabilityCaseDetail`:\n  - moves FIXED to DISCLOSED;\n  - from REPORTED or CONFIRMED it raises `SEVulnerabilityCaseDisclosureBeforeFixError` and calls GitHub not at all;\n  - from CLOSED or DISCLOSED it raises `SEVulnerabilityCaseTransitionRefusedError`;\n  - it calls `advisories.update(key, GithubAdvisoryChange(state=GithubAdvisoryState.PUBLISHED))`, then saves `disclosed_at = clock()`.\n- `async def list(self, query: VulnerabilityCaseFilter) -> ListPage`, where `ListPage` comes from `erp_devops.models.list_pages.list_page`:\n  - the view is 'all' or None (every case, `reported_at` newest first), 'open' (REPORTED, CONFIRMED or FIXED, same order), or 'recently-changed' (`changed_at` newest first);\n  - it then filters on `state`, `severity` and `exploited`;\n  - `facets` are counted on the filtered rows: `state`, `severity` (unset left out), `exploited` ('true' or 'false') and `disclosed_month` ('YYYY-MM' of `disclosed_at`, disclosed cases only);\n  - `total` is the filtered count;\n  - each item is `{'advisory', 'state', 'severity', 'exploited', 'notification_due', 'notification_sent_at', 'fix', 'disclosed_at', 'changed_at', 'attention'}`, JSON values. `attention` is true when a deadline is NEAR or PASSED;\n  - `next_cursor` is 'o<offset>', or None on the last page;\n  - a limit outside 1 to 50 raises `SEReadInvalidLimitError`, a bad cursor `SEReadInvalidCursorError`, and an unknown view `SEReadInvalidViewError`, all from `erp_devops.service.exceptions`.\n\n**GitHub retries:** a call that raises `SEGithubNotAnsweringError` is tried again, RETRIES times at most. The last failure raises `SEVulnerabilityCaseAdvisoryNotAnsweringError`. A `SEGithubRefusedError` or a `SESecretUnreadableError` raises `SEVulnerabilityCaseAdvisoryRefusedError`, with no retry. Both keep the cause.\n\n**Errors:** `erp_devops.service.vulnerabilities.exceptions`, grouped file `vulnerability_case_errors.py`. `SEVulnerabilityCaseError(Exception)` first, then its subclasses `SEVulnerabilityCaseAdvisoryNotAnsweringError`, `SEVulnerabilityCaseAdvisoryRefusedError`, `SEVulnerabilityCaseDisclosureBeforeFixError`, `SEVulnerabilityCaseNotFoundError`, `SEVulnerabilityCaseReportRefusedError` and `SEVulnerabilityCaseTransitionRefusedError`.\n\n**Imports it builds on:**\n- `VulnerabilityCase`, `VulnerabilityCaseDetail` and the enums of `erp_devops.models.vulnerabilities`;\n- `VulnerabilityCaseOpening`, `VulnerabilityAssessment`, `VulnerabilityClosure`, `VulnerabilityFix` and `VulnerabilityCaseFilter` of `erp_devops.models.vulnerabilities.changes`;\n- `VulnerabilityCaseRepository` of `erp_devops.storage.vulnerability.vulnerability_case_repository`;\n- `VulnerabilityRepository.update(key, GithubAdvisoryChange)`;\n- `CraDeadlineCalculator` of `erp_devops.service.vulnerabilities.cra_deadline_calculator`;\n- `ActorRole` of `erp_devops.models.audit.enums`.",
    "wave": 1
  },
  {
    "id": "K09",
    "title": "Tests: deadline alerts, alert job, its factory and the service assembly",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/vulnerabilities/test_vulnerability_alert_service.py",
      "backend/devops/tests/service/vulnerabilities/test_vulnerability_alert_job.py",
      "backend/devops/tests/service/vulnerabilities/test_vulnerability_services.py",
      "backend/devops/tests/service/factories/vulnerabilities/test_vulnerability_alert_job_factory.py"
    ],
    "brief": "Write the pytest tests first for the alerting of the maintainers before a CRA deadline (acceptance criterion 6), for the job that runs it beside the service, for its factory, and for the class that assembles the vulnerability services.\n\nSet-up: use the real repositories on `tmp_path` and a real calculator with `alert_lead_h` set, a fixed clock, and no mocks. Seed the cases by writing versions through `VulnerabilityCaseRepository.create` and `update`.\n\n**`TestVulnerabilityAlertService`:**\n- A case exploited 20 hours ago with `alert_lead_h=6` raises a NEAR early-warning alert. A second call raises nothing new.\n- Once the deadline passes, a PASSED alert is raised.\n- A sent report raises nothing.\n- A CLOSED case raises nothing.\n- Each new alert is logged at WARNING (caplog).\n- `list` pages the alerts newest first and refuses a bad limit or cursor.\n- `update` and `delete` are refused.\n\n**`TestVulnerabilityAlertJob`:**\n- `execute` with a job whose `close` is called from a concurrent task stops the loop, and `checks_count` is at least 1.\n- A check that fails, such as an unreadable cases file, is logged at ERROR and the loop goes on.\n- `close` before `initialize` is safe.\n\n**`TestVulnerabilityAlertJobFactory`:** `create` returns a new `VulnerabilityAlertJob` that is not yet initialised.\n\n**`TestVulnerabilityServices`:** the files sit beside `store.runs_path`, and the services and the factory are wired.\n\nKeep every wait short (interval 1 s or less). Read `backend/devops/src/erp_devops/lifecycle/runnables/async_runnable.py` and `backend/devops/src/erp_devops/service/factories/copy_refresh_job_factory.py` and their tests for the patterns.\n\nSpecifications applied:\n- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md, E2: a reporting deadline is near, so the maintainers are alerted.\n- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md: error flow 3e and the notifications, 'maintainers at each deadline'.\n- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md.\n- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md.\n\nInterface (the tests and the code meet on it): 1. `erp_devops.service.vulnerabilities.vulnerability_alert_service.VulnerabilityAlertService(BaseService[VulnerabilityAlert, Tuple[str, VulnerabilityDeadlineKind, VulnerabilityDeadlineStatus], VulnerabilityAlert, NoPayload, PageFilter])`.\n- ClassVars: `LIMIT_MIN: ClassVar[int] = 1`, `LIMIT_MAX: ClassVar[int] = 50`, `CURSOR_PREFIX: ClassVar[str] = 'o'`.\n- `def __init__(self, alerts: VulnerabilityAlertRepository, cases: VulnerabilityCaseRepository, calculator: CraDeadlineCalculator, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None`. The clock defaults to `datetime.now(UTC)`.\n- `async def raise_alerts(self) -> List[VulnerabilityAlert]`:\n  - for every case of `cases.list(NoPayload())` that is not CLOSED, it stores each alert of `calculator.due_alerts(case, clock())` through `alerts.add`;\n  - it returns only the alerts newly stored, and logs each of them at WARNING with the advisory, the kind, the status and the due time;\n  - it ends with an INFO count.\n- `async def create(self, payload: VulnerabilityAlert) -> VulnerabilityAlert`: stores the alert through `add` and returns it.\n- `async def get(self, key) -> Optional[VulnerabilityAlert]`: `alerts.read(key)`.\n- `async def list(self, query: PageFilter) -> ListPage`:\n  - alerts newest first, each item `{'advisory', 'kind', 'status', 'due', 'raised_at'}` in JSON mode;\n  - `total` is `alerts.count()`, and `facets` are `kind` and `status` counted over every alert;\n  - `next_cursor` is 'o<offset>';\n  - a bad limit raises `SEReadInvalidLimitError` and a bad cursor `SEReadInvalidCursorError`.\n- `async def update(...)` and `async def delete(...)`: always raise `SEOperationNotSupportedError`.\n\n2. `erp_devops.service.vulnerabilities.vulnerability_alert_job.VulnerabilityAlertJob(AsyncRunnable)`, whose base is `erp_devops.lifecycle.runnables.async_runnable.AsyncRunnable`.\n- `def __init__(self, alerts: VulnerabilityAlertService, interval_s: float, logger: Optional[Logger] = None) -> None`.\n- Attributes: `alerts`, `interval_s`, `stop: Optional[asyncio.Event]` (None before `initialize`), `checks_count: int = 0`, `raised_count: int = 0`.\n- `async def initialize(self) -> None`: creates `stop`.\n- `async def run(self) -> None`:\n  - loops until `stop` is set: it awaits `alerts.raise_alerts()`, adds 1 to `checks_count` and the number of new alerts to `raised_count`, then waits `interval_s` seconds or until `stop` is set;\n  - any `Exception` of a check is logged at ERROR with its type name only, and the loop goes on: this is the one broad except, because a failed check must not end the job;\n  - it returns once `stop` is set.\n- `async def close(self) -> None`: sets `stop`, and is safe before `initialize`.\n\n3. `erp_devops.service.factories.vulnerabilities.vulnerability_alert_job_factory.VulnerabilityAlertJobFactory(RunnableFactory[VulnerabilityAlertJob])`, whose base is `erp_devops.lifecycle.factories.runnable_factory.RunnableFactory`.\n- `def __init__(self, alerts: VulnerabilityAlertService, interval_s: float, logger: Optional[Logger] = None) -> None`, which calls `super().__init__(logger)`.\n- `def create(self) -> VulnerabilityAlertJob`: the only place that calls the job's constructor.\n\n4. `erp_devops.service.vulnerabilities.vulnerability_services.VulnerabilityServices`: builds the repositories and the services, so that the api layer never imports storage.\n- `def __init__(self, store: StoreConfig, config: VulnerabilitiesConfig, github: GithubAppConfig, secrets_dir: Path, logger: Optional[Logger] = None) -> None`.\n- Its attributes:\n  - `cases`: a `VulnerabilityCaseRepository` at `Path(store.runs_path).parent / 'vulnerability_cases.jsonl'`;\n  - `alerts`: a `VulnerabilityAlertRepository` at `Path(store.runs_path).parent / 'vulnerability_alerts.jsonl'`;\n  - `advisories`: a `VulnerabilityRepository(github, secrets_dir)`;\n  - `calculator`: a `CraDeadlineCalculator(config)`;\n  - `case_service`: a `VulnerabilityCaseService`;\n  - `alert_service`: a `VulnerabilityAlertService`;\n  - `alert_job_factory`: a `VulnerabilityAlertJobFactory(alert_service, config.alert_check_interval_s)`.\n- `StoreConfig` comes from `erp_devops.models.store.store_config` and `GithubAppConfig` from `erp_devops.models.github_app_configs.github_app_config`.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the files; `uv run --package devops pytest backend/devops/tests/service/vulnerabilities/test_vulnerability_alert_service.py backend/devops/tests/service/vulnerabilities/test_vulnerability_alert_job.py backend/devops/tests/service/vulnerabilities/test_vulnerability_services.py backend/devops/tests/service/factories/vulnerabilities -n 2` fails only because the classes do not exist yet.",
    "interface": "1. `erp_devops.service.vulnerabilities.vulnerability_alert_service.VulnerabilityAlertService(BaseService[VulnerabilityAlert, Tuple[str, VulnerabilityDeadlineKind, VulnerabilityDeadlineStatus], VulnerabilityAlert, NoPayload, PageFilter])`.\n- ClassVars: `LIMIT_MIN: ClassVar[int] = 1`, `LIMIT_MAX: ClassVar[int] = 50`, `CURSOR_PREFIX: ClassVar[str] = 'o'`.\n- `def __init__(self, alerts: VulnerabilityAlertRepository, cases: VulnerabilityCaseRepository, calculator: CraDeadlineCalculator, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None`. The clock defaults to `datetime.now(UTC)`.\n- `async def raise_alerts(self) -> List[VulnerabilityAlert]`:\n  - for every case of `cases.list(NoPayload())` that is not CLOSED, it stores each alert of `calculator.due_alerts(case, clock())` through `alerts.add`;\n  - it returns only the alerts newly stored, and logs each of them at WARNING with the advisory, the kind, the status and the due time;\n  - it ends with an INFO count.\n- `async def create(self, payload: VulnerabilityAlert) -> VulnerabilityAlert`: stores the alert through `add` and returns it.\n- `async def get(self, key) -> Optional[VulnerabilityAlert]`: `alerts.read(key)`.\n- `async def list(self, query: PageFilter) -> ListPage`:\n  - alerts newest first, each item `{'advisory', 'kind', 'status', 'due', 'raised_at'}` in JSON mode;\n  - `total` is `alerts.count()`, and `facets` are `kind` and `status` counted over every alert;\n  - `next_cursor` is 'o<offset>';\n  - a bad limit raises `SEReadInvalidLimitError` and a bad cursor `SEReadInvalidCursorError`.\n- `async def update(...)` and `async def delete(...)`: always raise `SEOperationNotSupportedError`.\n\n2. `erp_devops.service.vulnerabilities.vulnerability_alert_job.VulnerabilityAlertJob(AsyncRunnable)`, whose base is `erp_devops.lifecycle.runnables.async_runnable.AsyncRunnable`.\n- `def __init__(self, alerts: VulnerabilityAlertService, interval_s: float, logger: Optional[Logger] = None) -> None`.\n- Attributes: `alerts`, `interval_s`, `stop: Optional[asyncio.Event]` (None before `initialize`), `checks_count: int = 0`, `raised_count: int = 0`.\n- `async def initialize(self) -> None`: creates `stop`.\n- `async def run(self) -> None`:\n  - loops until `stop` is set: it awaits `alerts.raise_alerts()`, adds 1 to `checks_count` and the number of new alerts to `raised_count`, then waits `interval_s` seconds or until `stop` is set;\n  - any `Exception` of a check is logged at ERROR with its type name only, and the loop goes on: this is the one broad except, because a failed check must not end the job;\n  - it returns once `stop` is set.\n- `async def close(self) -> None`: sets `stop`, and is safe before `initialize`.\n\n3. `erp_devops.service.factories.vulnerabilities.vulnerability_alert_job_factory.VulnerabilityAlertJobFactory(RunnableFactory[VulnerabilityAlertJob])`, whose base is `erp_devops.lifecycle.factories.runnable_factory.RunnableFactory`.\n- `def __init__(self, alerts: VulnerabilityAlertService, interval_s: float, logger: Optional[Logger] = None) -> None`, which calls `super().__init__(logger)`.\n- `def create(self) -> VulnerabilityAlertJob`: the only place that calls the job's constructor.\n\n4. `erp_devops.service.vulnerabilities.vulnerability_services.VulnerabilityServices`: builds the repositories and the services, so that the api layer never imports storage.\n- `def __init__(self, store: StoreConfig, config: VulnerabilitiesConfig, github: GithubAppConfig, secrets_dir: Path, logger: Optional[Logger] = None) -> None`.\n- Its attributes:\n  - `cases`: a `VulnerabilityCaseRepository` at `Path(store.runs_path).parent / 'vulnerability_cases.jsonl'`;\n  - `alerts`: a `VulnerabilityAlertRepository` at `Path(store.runs_path).parent / 'vulnerability_alerts.jsonl'`;\n  - `advisories`: a `VulnerabilityRepository(github, secrets_dir)`;\n  - `calculator`: a `CraDeadlineCalculator(config)`;\n  - `case_service`: a `VulnerabilityCaseService`;\n  - `alert_service`: a `VulnerabilityAlertService`;\n  - `alert_job_factory`: a `VulnerabilityAlertJobFactory(alert_service, config.alert_check_interval_s)`.\n- `StoreConfig` comes from `erp_devops.models.store.store_config` and `GithubAppConfig` from `erp_devops.models.github_app_configs.github_app_config`.",
    "wave": 1
  },
  {
    "id": "K10",
    "title": "Tests: the intake opens a vulnerability case from its private advisory",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/request/request_service/test_vulnerability_case_opening.py"
    ],
    "brief": "Write the pytest tests first for the intake opening the vulnerability case once it has filed a private advisory, so that a case starts in Reported, as E-F25-12's lifecycle says.\n\nRead `backend/devops/tests/service/request/request/conftest.py` and `helpers.py`, and the security-report tests of `backend/devops/tests/service/request/request_service/creation/`, then reuse their fixtures and the stand-in GitHub server. Do not change those files: if a fixture is missing, build it in the test class. Build a real `VulnerabilityCaseService` over a `VulnerabilityCaseRepository` on `tmp_path`, with the advisory repository pointed at the same stand-in.\n\nOne `TestVulnerabilityCaseOpening` class covers:\n- a security report with a GHSA id opens exactly one REPORTED case for that advisory, with `changed_by` None;\n- no request reaches the stand-in's `/issues` paths (acceptance criterion 1);\n- the same submission resumed does not open a second case;\n- an empty `ghsa_id` opens no case and logs a WARNING;\n- a case repository that cannot be written (a path that is a folder) logs an ERROR, and the submission is still received;\n- without `cases`, the behaviour is unchanged.\n\nSpecifications applied:\n- BR-F25-12 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md.\n- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md: the trigger and the preconditions.\n- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md: the lifecycle, [*] to Reported.\n- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md.\n\nInterface (the tests and the code meet on it): `erp_devops.service.request.request_service.RequestService` (existing).\n\n1. Its constructor gains one keyword argument, after `vulnerabilities` and before `logger`: `def __init__(self, intake: IntakeConfig, github: GithubAppConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, cases: Optional[VulnerabilityCaseService] = None, logger: Optional[Logger] = None) -> None`. It is stored as `self.cases`.\n\n2. In `_file_advisory`, once the advisory is filed and the record stored with its `advisory_id`:\n- when `self.cases` is set and `advisory.ghsa_id` is not empty, it awaits `self.cases.create(VulnerabilityCaseOpening(advisory=advisory.ghsa_id, reported_at=datetime.now(UTC)))`;\n- an empty `ghsa_id` opens no case and logs a WARNING;\n- an `SEVulnerabilityCaseError`, an `SEVulnerabilityStorageError`, an `SEJsonLinesFileUnreadableError` or an `SEJsonLinesFileUnwritableError` raised by the opening is logged at ERROR with its type name only. It does not fail the submission, which stays received, and a maintainer opens the case from S-F25-L12's New action.\n\n3. A submission already filed is not filed again, so no second case is opened. A security report never creates a public issue (unchanged).\n\n4. `VulnerabilityCaseService.create(payload: VulnerabilityCaseOpening) -> VulnerabilityCaseDetail` is idempotent per advisory, as task K08's interface fixes it. `VulnerabilityCaseOpening(advisory: str, reported_at: datetime)` is in `erp_devops.models.vulnerabilities.changes.vulnerability_case_opening`.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the file; `uv run --package devops pytest backend/devops/tests/service/request/request_service/test_vulnerability_case_opening.py -n 2` fails only because `RequestService` has no `cases` argument yet, or because the case service does not exist yet.",
    "interface": "`erp_devops.service.request.request_service.RequestService` (existing).\n\n1. Its constructor gains one keyword argument, after `vulnerabilities` and before `logger`: `def __init__(self, intake: IntakeConfig, github: GithubAppConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, cases: Optional[VulnerabilityCaseService] = None, logger: Optional[Logger] = None) -> None`. It is stored as `self.cases`.\n\n2. In `_file_advisory`, once the advisory is filed and the record stored with its `advisory_id`:\n- when `self.cases` is set and `advisory.ghsa_id` is not empty, it awaits `self.cases.create(VulnerabilityCaseOpening(advisory=advisory.ghsa_id, reported_at=datetime.now(UTC)))`;\n- an empty `ghsa_id` opens no case and logs a WARNING;\n- an `SEVulnerabilityCaseError`, an `SEVulnerabilityStorageError`, an `SEJsonLinesFileUnreadableError` or an `SEJsonLinesFileUnwritableError` raised by the opening is logged at ERROR with its type name only. It does not fail the submission, which stays received, and a maintainer opens the case from S-F25-L12's New action.\n\n3. A submission already filed is not filed again, so no second case is opened. A security report never creates a public issue (unchanged).\n\n4. `VulnerabilityCaseService.create(payload: VulnerabilityCaseOpening) -> VulnerabilityCaseDetail` is idempotent per advisory, as task K08's interface fixes it. `VulnerabilityCaseOpening(advisory: str, reported_at: datetime)` is in `erp_devops.models.vulnerabilities.changes.vulnerability_case_opening`.",
    "wave": 1
  },
  {
    "id": "K11",
    "title": "Tests: /v1/vulnerability-cases and /v1/vulnerability-alerts API, rights and problems",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/api/v1/vulnerabilities/conftest.py",
      "backend/devops/tests/api/v1/vulnerabilities/helpers.py",
      "backend/devops/tests/api/v1/vulnerabilities/test_vulnerability_case_reads.py",
      "backend/devops/tests/api/v1/vulnerabilities/test_vulnerability_case_actions.py",
      "backend/devops/tests/api/v1/vulnerabilities/test_vulnerability_alerts.py",
      "backend/devops/tests/api/v1/vulnerabilities/test_rights.py"
    ],
    "brief": "Write the pytest tests first for the HTTP API of the vulnerability cases. Mount `VulnerabilityCasesRouter(...).router` on a bare `FastAPI()`, with `OperationProblemHandler(<catalogue path>, logger).register(app)`, and serve it through `httpx.AsyncClient(transport=ASGITransport(app))` or `TestClient`, as `backend/devops/tests/api/v1/budgets/` does: read its `conftest.py` and tests first.\n\nThe set-up is real:\n- the services are built by `VulnerabilityServices` over `tmp_path` with a fixed clock;\n- GitHub is the stand-in server of `backend/devops/tests/support/stand_in/`;\n- the catalogue is `backend/devops/conf/catalogs/error_codes.yaml`;\n- there are no mocks.\n\nCover:\n- **Reads:** the paging (`limit` 50 at most, `next_cursor`), the views and filters, and the facets including `disclosed_month`. The detail with its deadlines answers 2026-11-13T09:00Z and 2026-11-15T09:00Z for a case confirmed and exploited at 2026-11-12T09:00Z.\n- **Actions:** each action with its status code and body. Disclosure before the fix answers 409 (acceptance criterion 4). Closing PATCHes the advisory on the stand-in (criterion 5). A fix without `failing_test` answers 422 (criterion 8). A report on a non-exploited case answers 409 (criterion 7). An unknown advisory answers 404. A GitHub 503 three times answers 503.\n- **Alerts:** the page, newest first.\n- **Rights:**\n  - the maintainer reads and acts;\n  - the hosting engineer reads, and every write answers 403 (S-F25-22 read-only);\n  - the owner and a missing role answer 403 on every route, because a case is seen by maintainers and hosting engineers only;\n  - no route creates an issue on the stand-in (criterion 1).\n\nEvery error body is problem+json and quotes no exception message.\n\nSpecifications applied:\n- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md: the permissions 'maintainers and hosting engineers only', and the API exposure.\n- S-F25-22 docs/specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md: the actions and the read-only state.\n- S-F25-L12 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l12-vulnerability-cases.md: the columns, facets and views, with paging on the server.\n- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md.\n- BR-F25-12 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md.\n- BR-F25-08 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md.\n- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md.\n- Security docs/specs/05-non-functional/security.md.\n- Performance docs/specs/05-non-functional/performance.md.\n\nInterface (the tests and the code meet on it): `erp_devops.api.v1.vulnerabilities.vulnerability_cases_router.VulnerabilityCasesRouter`, a class router like `BudgetsRouter`.\n- ClassVars: `READERS: ClassVar[Tuple[str, ...]] = (RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER)` and `WRITERS: ClassVar[Tuple[str, ...]] = (RoleGuard.MAINTAINER,)`. `RoleGuard` comes from `erp_devops.api.role_guard`: the header `X-SimpleERP-Role`, with 'maintainer', 'hosting_engineer' and 'owner'.\n- `def __init__(self, cases: VulnerabilityCaseService, alerts: VulnerabilityAlertService, logger: Optional[Logger] = None) -> None`.\n- `@property def router(self) -> APIRouter` returns `APIRouter(tags=['Vulnerability cases'])`. Each route has a `Depends(RoleGuard(...))`, so a missing or other role answers 403. The routes:\n  - `GET /v1/vulnerability-cases` (READERS), with the query `Annotated[VulnerabilityCaseFilter, Query()]`. Answers 200 with `ListPage` JSON (`items`, `next_cursor`, `total`, `facets`).\n  - `POST /v1/vulnerability-cases` (WRITERS), with the body `{advisory, reported_at}`. Answers 201 with `VulnerabilityCaseDetail` JSON.\n  - `GET /v1/vulnerability-cases/{advisory}` (READERS). Answers 200 with the detail, or 404.\n  - `PATCH /v1/vulnerability-cases/{advisory}` (WRITERS), with the body `{severity, exploited}`, calling `assess`. Answers 200 with the detail.\n  - `POST /v1/vulnerability-cases/{advisory}/confirm` (WRITERS), with the body `{severity, exploited}`. Answers 200.\n  - `POST /v1/vulnerability-cases/{advisory}/close` (WRITERS), with the body `{reason}`. Answers 200.\n  - `POST /v1/vulnerability-cases/{advisory}/reports/{kind}` (WRITERS), where `kind` is 'early-warning', 'notification' or 'final-report' (`VulnerabilityReportKind`). Answers 200.\n  - `POST /v1/vulnerability-cases/{advisory}/fix` (WRITERS), with the body `{release, released_at, failing_test}`. Answers 200.\n  - `POST /v1/vulnerability-cases/{advisory}/disclose` (WRITERS). Answers 200.\n  - `GET /v1/vulnerability-alerts` (READERS), with the query `Annotated[PageFilter, Query()]`. Answers 200 with `ListPage` JSON.\n- The detail JSON is `VulnerabilityCaseDetail.model_dump(mode='json')`: `{case: {advisory, state, severity, exploited, reported_at, confirmed_at, exploited_at, closed_at, closure_reason, fix, fix_released_at, failing_test, early_warning_sent_at, notification_sent_at, final_report_sent_at, disclosed_at, changed_at, changed_by}, deadlines: [{kind, due, done_at, status}], history: [case, ...], actions: [...]}`.\n- Each body is read as `Dict[str, JsonValue]` and validated with `Model.model_validate`, so that the model's own `SE` exception reaches the handler, as `BudgetsRouter.amount_of` does.\n- The caller's role is `ActorRole(request.headers[RoleGuard.HEADER])`, passed as `by`.\n\n`erp_devops.api.exception_handlers.operation_problem_handler.OperationProblemHandler` extends its maps. Each status uses `ProblemHandler.REQUEST_CODE`, and each subclass is listed explicitly if the handler matches exact types.\n- `ANSWERS` adds:\n  - `SEVulnerabilityCaseNotFoundError`: 404;\n  - `SEVulnerabilityCaseTransitionRefusedError`, `SEVulnerabilityCaseDisclosureBeforeFixError` and `SEVulnerabilityCaseReportRefusedError`: 409;\n  - `SEVulnerabilityCaseAdvisoryRefusedError`: 502;\n  - `SEVulnerabilityCaseAdvisoryNotAnsweringError`: 503.\n- `INVALID_REQUESTS` (422) adds `SEInvalidVulnerabilityCaseOpeningException`, `SEInvalidVulnerabilityAssessmentException`, `SEInvalidVulnerabilityClosureException`, `SEInvalidVulnerabilityFixException` and `SEInvalidVulnerabilityCaseFilterException`, from `erp_devops.models.vulnerabilities.changes.exceptions`.\n\nThe tests build the services with `VulnerabilityServices(store, config, github, secrets_dir, logger)` of `erp_devops.service.vulnerabilities.vulnerability_services`, whose `case_service` and `alert_service` attributes they pass to the router. The clock is set by giving `case_service.clock` and `alert_service.clock` a fixed callable after construction.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the files; `uv run --package devops pytest backend/devops/tests/api/v1/vulnerabilities -n 2` collects every file and fails only because the router, the handler mappings or the services do not exist yet.",
    "interface": "`erp_devops.api.v1.vulnerabilities.vulnerability_cases_router.VulnerabilityCasesRouter`, a class router like `BudgetsRouter`.\n- ClassVars: `READERS: ClassVar[Tuple[str, ...]] = (RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER)` and `WRITERS: ClassVar[Tuple[str, ...]] = (RoleGuard.MAINTAINER,)`. `RoleGuard` comes from `erp_devops.api.role_guard`: the header `X-SimpleERP-Role`, with 'maintainer', 'hosting_engineer' and 'owner'.\n- `def __init__(self, cases: VulnerabilityCaseService, alerts: VulnerabilityAlertService, logger: Optional[Logger] = None) -> None`.\n- `@property def router(self) -> APIRouter` returns `APIRouter(tags=['Vulnerability cases'])`. Each route has a `Depends(RoleGuard(...))`, so a missing or other role answers 403. The routes:\n  - `GET /v1/vulnerability-cases` (READERS), with the query `Annotated[VulnerabilityCaseFilter, Query()]`. Answers 200 with `ListPage` JSON (`items`, `next_cursor`, `total`, `facets`).\n  - `POST /v1/vulnerability-cases` (WRITERS), with the body `{advisory, reported_at}`. Answers 201 with `VulnerabilityCaseDetail` JSON.\n  - `GET /v1/vulnerability-cases/{advisory}` (READERS). Answers 200 with the detail, or 404.\n  - `PATCH /v1/vulnerability-cases/{advisory}` (WRITERS), with the body `{severity, exploited}`, calling `assess`. Answers 200 with the detail.\n  - `POST /v1/vulnerability-cases/{advisory}/confirm` (WRITERS), with the body `{severity, exploited}`. Answers 200.\n  - `POST /v1/vulnerability-cases/{advisory}/close` (WRITERS), with the body `{reason}`. Answers 200.\n  - `POST /v1/vulnerability-cases/{advisory}/reports/{kind}` (WRITERS), where `kind` is 'early-warning', 'notification' or 'final-report' (`VulnerabilityReportKind`). Answers 200.\n  - `POST /v1/vulnerability-cases/{advisory}/fix` (WRITERS), with the body `{release, released_at, failing_test}`. Answers 200.\n  - `POST /v1/vulnerability-cases/{advisory}/disclose` (WRITERS). Answers 200.\n  - `GET /v1/vulnerability-alerts` (READERS), with the query `Annotated[PageFilter, Query()]`. Answers 200 with `ListPage` JSON.\n- The detail JSON is `VulnerabilityCaseDetail.model_dump(mode='json')`: `{case: {advisory, state, severity, exploited, reported_at, confirmed_at, exploited_at, closed_at, closure_reason, fix, fix_released_at, failing_test, early_warning_sent_at, notification_sent_at, final_report_sent_at, disclosed_at, changed_at, changed_by}, deadlines: [{kind, due, done_at, status}], history: [case, ...], actions: [...]}`.\n- Each body is read as `Dict[str, JsonValue]` and validated with `Model.model_validate`, so that the model's own `SE` exception reaches the handler, as `BudgetsRouter.amount_of` does.\n- The caller's role is `ActorRole(request.headers[RoleGuard.HEADER])`, passed as `by`.\n\n`erp_devops.api.exception_handlers.operation_problem_handler.OperationProblemHandler` extends its maps. Each status uses `ProblemHandler.REQUEST_CODE`, and each subclass is listed explicitly if the handler matches exact types.\n- `ANSWERS` adds:\n  - `SEVulnerabilityCaseNotFoundError`: 404;\n  - `SEVulnerabilityCaseTransitionRefusedError`, `SEVulnerabilityCaseDisclosureBeforeFixError` and `SEVulnerabilityCaseReportRefusedError`: 409;\n  - `SEVulnerabilityCaseAdvisoryRefusedError`: 502;\n  - `SEVulnerabilityCaseAdvisoryNotAnsweringError`: 503.\n- `INVALID_REQUESTS` (422) adds `SEInvalidVulnerabilityCaseOpeningException`, `SEInvalidVulnerabilityAssessmentException`, `SEInvalidVulnerabilityClosureException`, `SEInvalidVulnerabilityFixException` and `SEInvalidVulnerabilityCaseFilterException`, from `erp_devops.models.vulnerabilities.changes.exceptions`.\n\nThe tests build the services with `VulnerabilityServices(store, config, github, secrets_dir, logger)` of `erp_devops.service.vulnerabilities.vulnerability_services`, whose `case_service` and `alert_service` attributes they pass to the router. The clock is set by giving `case_service.clock` and `alert_service.clock` a fixed callable after construction.",
    "wave": 1
  },
  {
    "id": "K12",
    "title": "Tests: application wiring of the vulnerability cases and the alert job lifespan",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/api/test_app_lifespan.py",
      "backend/devops/tests/api/test_app_factory.py"
    ],
    "brief": "Extend the existing tests of the application factory and the lifespan for the vulnerability cases. Read both files first and keep every existing test.\n\n**In `test_app_factory.py`:**\n- `AppFactory(DevopsConfig(...)).build()` serves `GET /v1/vulnerability-cases` and `GET /v1/vulnerability-alerts`, which answer 200 for a maintainer with a store under `tmp_path`.\n- `app.state.vulnerability_case_service` and `app.state.vulnerability_alert_service` are set.\n- The OpenAPI tags hold 'Vulnerability cases'.\n- The request service received the case service: `app.state.request_service.cases is app.state.vulnerability_case_service`.\n\n**In `test_app_lifespan.py`:**\n- With an `alert_job` built by `VulnerabilityAlertJobFactory` over real repositories on `tmp_path` with `interval_s` 0.05, entering the lifespan initialises the job and runs it, so `checks_count` reaches at least 1.\n- Leaving the lifespan closes the job and awaits its task, even when the body raises.\n- Without a job, the behaviour is unchanged.\n\nUse no mocks. `tests/api/openapi_before.json` is regenerated by the implementer, not here.\n\nSpecifications applied:\n- D438 docs/specs/06-decisions/technical/d438-repository-layout.md.\n- D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md.\n- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md, E2: the job that alerts runs beside the service.\n- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md.\n- AGENT.md 'Layout': a job beside the service is an AsyncRunnable that the lifespan initialises and closes.\n\nInterface (the tests and the code meet on it): 1. `erp_devops.api.app_lifespan.AppLifespan`.\n- `def __init__(self, logger: Optional[Logger] = None, mcp_server: Optional[CopyMcpServer] = None, alert_job: Optional[AsyncRunnable] = None) -> None`, where `AsyncRunnable` comes from `erp_devops.lifecycle.runnables.async_runnable`.\n- In `__call__(application)`, when `alert_job` is set:\n  - it awaits `alert_job.initialize()` and starts `alert_job.run()` as an `asyncio` task before it yields;\n  - when the lifespan ends, even after a failure, it awaits `alert_job.close()`, then the task, and logs a task failure at ERROR.\n- The MCP session manager stays as it is.\n\n2. `erp_devops.api.app_factory.AppFactory.build()`:\n- builds `VulnerabilityServices(self.config.store, self.config.vulnerabilities, self.config.github, intake.secrets_dir, self.logger)`;\n- passes `cases=vulnerabilities.case_service` to `RequestService`;\n- sets `application.state.vulnerability_case_service` and `application.state.vulnerability_alert_service`;\n- includes `VulnerabilityCasesRouter(vulnerabilities.case_service, vulnerabilities.alert_service, self.logger).router`;\n- gives `AppLifespan` the job `vulnerabilities.alert_job_factory.create()`.\n- `TAGS` gains `{'name': 'Vulnerability cases', 'description': 'The vulnerability cases under the CRA and their deadline alerts (E-F25-12).'}`.\n\n3. `DevopsConfig.vulnerabilities` is a `VulnerabilitiesConfig` (`disclosure_delay_d`, `alert_lead_h`, `alert_check_interval_s`).\n\n4. `VulnerabilityAlertJobFactory(alerts: VulnerabilityAlertService, interval_s: float, logger=None).create() -> VulnerabilityAlertJob`, whose `checks_count: int` is read after a run.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on both files; `uv run --package devops pytest backend/devops/tests/api/test_app_factory.py backend/devops/tests/api/test_app_lifespan.py -n 2` fails only on the new tests, because the wiring does not exist yet, and every test that passed before still passes.",
    "interface": "1. `erp_devops.api.app_lifespan.AppLifespan`.\n- `def __init__(self, logger: Optional[Logger] = None, mcp_server: Optional[CopyMcpServer] = None, alert_job: Optional[AsyncRunnable] = None) -> None`, where `AsyncRunnable` comes from `erp_devops.lifecycle.runnables.async_runnable`.\n- In `__call__(application)`, when `alert_job` is set:\n  - it awaits `alert_job.initialize()` and starts `alert_job.run()` as an `asyncio` task before it yields;\n  - when the lifespan ends, even after a failure, it awaits `alert_job.close()`, then the task, and logs a task failure at ERROR.\n- The MCP session manager stays as it is.\n\n2. `erp_devops.api.app_factory.AppFactory.build()`:\n- builds `VulnerabilityServices(self.config.store, self.config.vulnerabilities, self.config.github, intake.secrets_dir, self.logger)`;\n- passes `cases=vulnerabilities.case_service` to `RequestService`;\n- sets `application.state.vulnerability_case_service` and `application.state.vulnerability_alert_service`;\n- includes `VulnerabilityCasesRouter(vulnerabilities.case_service, vulnerabilities.alert_service, self.logger).router`;\n- gives `AppLifespan` the job `vulnerabilities.alert_job_factory.create()`.\n- `TAGS` gains `{'name': 'Vulnerability cases', 'description': 'The vulnerability cases under the CRA and their deadline alerts (E-F25-12).'}`.\n\n3. `DevopsConfig.vulnerabilities` is a `VulnerabilitiesConfig` (`disclosure_delay_d`, `alert_lead_h`, `alert_check_interval_s`).\n\n4. `VulnerabilityAlertJobFactory(alerts: VulnerabilityAlertService, interval_s: float, logger=None).create() -> VulnerabilityAlertJob`, whose `checks_count: int` is read after a run.",
    "wave": 1
  },
  {
    "id": "K13",
    "title": "Playwright tests: S-F25-22 Vulnerability case and S-F25-L12 Vulnerability cases, every state",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/fixtures/vulnerabilityApi.ts",
      "frontend/devops/e2e/lists/vulnerability-cases.e2e.ts",
      "frontend/devops/e2e/vulnerabilities/vulnerability-case.e2e.ts"
    ],
    "brief": "Write the Playwright tests first (TKT-21) for the two screens of the ticket, in the devops console, run against the real images of `compose.e2e.yaml`.\n\nRead these first, and follow them: `frontend/devops/e2e/lists/triages.e2e.ts` and `frontend/devops/e2e/fixtures/triageListApi.ts` (the list pattern, with the API stood in by `page.route`), `frontend/devops/e2e/intake/triage-board.e2e.ts`, `frontend/devops/e2e/fixtures/test.ts` (how a test sets the caller's role) and `frontend/devops/e2e/fixtures/texts.ts`. Use `textOf(<key>)` for every text, with the locale keys of the interface. Do not change the fixtures other tickets own.\n\n**Write `e2e/fixtures/vulnerabilityApi.ts`.** It exports `buildVulnerabilityCaseRows(count?: number)`, `buildVulnerabilityCaseDetail(overrides?)`, `standInVulnerabilityCases(page, options: { rows?, gate?: Promise<void>, fail?: boolean })` and `standInVulnerabilityCase(page, options: { detail?, gate?, fail?, onAction? })`. They answer the wire shapes of the interface and record the requests they receive.\n\n**One test per screen state.**\n- S-F25-22, from its screen page and the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-22-vulnerability-case-{empty-desktop,loading-desktop,read-only-desktop,offline-phone}.html`:\n  - Normal: the case with its deadlines: early warning due, notification due, fix released, final report due, and Publish advisory.\n  - Empty: an unknown advisory shows the empty state, because a case opens from a report.\n  - Loading: the frame and the title at once, with placeholder rows that are `aria-busy`.\n  - Error: a deadline near or passed shows in red with its text.\n  - Read-only: a hosting engineer sees every action disabled.\n  - Offline: the banner shows, the content stays visible, every action is disabled, and no request is sent.\n  - One test per entity state badge: Reported, Confirmed, Closed and Fixed.\n  - Publish advisory before the fix is not offered, and the 409 answer is shown (acceptance criterion 4).\n- S-F25-L12, from its screen page:\n  - Loading: the KPI strip, the facets and the table as placeholders.\n  - Listed: the first 50 rows, the columns, the KPI count and new this month, the facet counts, and a request with `limit=50`.\n  - Filtered: the chip with its remove button, the result count, and the filter sent.\n  - No result: 'Nothing matches these filters' with Clear filters.\n  - Empty: the empty state, with New for a maintainer.\n  - Selected: the bulk bar with Export.\n  - Error: the query failed, with Retry.\n  - Open > goes to `/vulnerability-cases/<advisory>`.\n\nSpecifications applied:\n- S-F25-22 docs/specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md.\n- S-F25-L12 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l12-vulnerability-cases.md.\n- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md.\n- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md.\n- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md.\n- Performance docs/specs/05-non-functional/performance.md.\n\nThis is acceptance criterion 9 of the ticket.\n\nInterface (the tests and the code meet on it): Front end `frontend/devops`, the closed DevOps console.\n\n**Wire API of the devops service** (snake_case JSON; errors are problem+json: 403 for a role not allowed, 404 for an unknown advisory, 409 for a refused transition, 422 for an invalid body, 502 or 503 when GitHub fails):\n- `GET /v1/vulnerability-cases?view&state&severity&exploited&cursor&limit`:\n  - `view` is 'all', 'open' or 'recently-changed', and `limit` is 50 at most;\n  - answers `{items: [{advisory, state, severity|null, exploited, notification_due|null, notification_sent_at|null, fix|null, disclosed_at|null, changed_at, attention}], next_cursor|null, total, facets: {state: {...}, severity: {...}, exploited: {'true': n, 'false': n}, disclosed_month: {'YYYY-MM': n}}}`.\n- `POST /v1/vulnerability-cases` with `{advisory, reported_at}`: answers 201 with the detail.\n- `GET /v1/vulnerability-cases/{advisory}` answers the detail: `{case: {advisory, state, severity|null, exploited, reported_at, confirmed_at, exploited_at, closed_at, closure_reason, fix, fix_released_at, failing_test, early_warning_sent_at, notification_sent_at, final_report_sent_at, disclosed_at, changed_at, changed_by|null}, deadlines: [{kind, due, done_at|null, status}], history: [case, ...], actions: [action, ...]}`.\n- `PATCH /v1/vulnerability-cases/{advisory}` with `{severity, exploited}`.\n- `POST /v1/vulnerability-cases/{advisory}/confirm` with `{severity, exploited}`.\n- `POST .../close` with `{reason}`.\n- `POST .../reports/{early-warning|notification|final-report}`.\n- `POST .../fix` with `{release, released_at, failing_test}`.\n- `POST .../disclose`.\n- Each change answers the detail.\n\n**Values:**\n- state: 'reported', 'confirmed', 'closed', 'fixed', 'disclosed';\n- severity: 'critical', 'high', 'medium', 'low';\n- deadline kind: 'early-warning', 'notification', 'final-report', 'disclosure';\n- deadline status: 'pending', 'near', 'passed', 'done';\n- actions: 'assess', 'confirm', 'close', 'send-early-warning', 'send-notification', 'send-final-report', 'fix', 'disclose'.\n\n**1. `src/api/types/vulnerabilities.ts`** exports:\n- The string unions `VulnerabilityCaseState`, `VulnerabilitySeverity`, `VulnerabilityDeadlineKind`, `VulnerabilityDeadlineStatus`, `VulnerabilityReportKind` ('early-warning' | 'notification' | 'final-report'), `VulnerabilityCaseAction` and `VulnerabilityCaseView` ('all' | 'open' | 'recently-changed').\n- `interface VulnerabilityCase`, the camelCase fields of `case`: `advisory`, `state`, `severity: VulnerabilitySeverity | null`, `exploited: boolean`, `reportedAt: string`, `confirmedAt`, `exploitedAt`, `closedAt`, `closureReason`, `fix`, `fixReleasedAt`, `failingTest`, `earlyWarningSentAt`, `notificationSentAt`, `finalReportSentAt` and `disclosedAt` (each `string | null`), `changedAt: string`, `changedBy: string | null`.\n- `interface VulnerabilityDeadline { kind; due: string; doneAt: string | null; status }`.\n- `interface VulnerabilityCaseDetail { case: VulnerabilityCase; deadlines: VulnerabilityDeadline[]; history: VulnerabilityCase[]; actions: VulnerabilityCaseAction[] }`.\n- `interface VulnerabilityCaseRow { advisory; state; severity: ... | null; exploited: boolean; notificationDue: string | null; notificationSentAt: string | null; fix: string | null; disclosedAt: string | null; changedAt: string; attention: boolean }`.\n- `interface VulnerabilityCasePage { items: VulnerabilityCaseRow[]; total: number; facets: Record<string, Record<string, number>>; nextCursor: string | null }`.\n- `interface VulnerabilityCaseQuery { view?; state?; severity?; exploited?: boolean; cursor?: string; limit?: number }`.\n- `interface VulnerabilityAssessment { severity: VulnerabilitySeverity; exploited: boolean }`.\n- `interface VulnerabilityFix { release: string; releasedAt: string; failingTest: string }`.\n- `interface VulnerabilitiesClientOptions { baseUrl?: string; fetch?: typeof fetch }`.\n- The snake_case wire types.\n\n**2. `src/api/vulnerabilitiesClient.ts`** exports `interface VulnerabilitiesClient` and `function createVulnerabilitiesClient(options?: VulnerabilitiesClientOptions): VulnerabilitiesClient`.\n- The client's methods:\n  - `listCases(query: VulnerabilityCaseQuery): Promise<VulnerabilityCasePage>` sends limit 50 by default.\n  - `getCase(advisory: string): Promise<VulnerabilityCaseDetail>`.\n  - `openCase(advisory: string, reportedAt: string): Promise<VulnerabilityCaseDetail>`.\n  - `assess(advisory: string, assessment: VulnerabilityAssessment)`, `confirm(advisory: string, assessment: VulnerabilityAssessment)`, `close(advisory: string, reason: string)`, `sendReport(advisory: string, kind: VulnerabilityReportKind)`, `fix(advisory: string, fix: VulnerabilityFix)` and `disclose(advisory: string)`, each returning `Promise<VulnerabilityCaseDetail>`.\n- It retries once on a network failure or a 5xx, never on a 4xx, then rejects with `toApiError` of `@simpleerp/api-client`, as `src/api/triagesClient.ts` does. Advisories are encoded with `encodeURIComponent`.\n\n**3. `src/stores/vulnerabilityCaseList.ts`** exports `useVulnerabilityCaseListStore = defineStore('vulnerabilityCaseList', ...)`.\n- State: `client: VulnerabilitiesClient | null`, `rows: VulnerabilityCaseRow[]`, `total: number`, `facets`, `nextCursor: string | null`, `view: VulnerabilityCaseView` (default 'all'), `filters: { state?; severity?; exploited?: boolean }`, `status: 'idle' | 'loading' | 'ready' | 'error'`, `selected: string[]`.\n- Actions: `init(client)`, `load(): Promise<void>` (the first page), `loadMore(): Promise<void>`, `setView(view)`, `setFilter(name: 'state' | 'severity' | 'exploited', value)`, `clearFilters()`, `toggleSelected(advisory)`, and `newThisMonth(now: Date): number`, which reads `facets.disclosed_month` for the month of `now`.\n- It builds `createVulnerabilitiesClient()` when `init` was not called.\n\n**4. `src/stores/vulnerabilityCase.ts`** exports `useVulnerabilityCaseStore = defineStore('vulnerabilityCase', ...)`.\n- State: `client`, `detail: VulnerabilityCaseDetail | null`, `status: 'idle' | 'loading' | 'ready' | 'notFound' | 'error'`, `saving: boolean`, `actionError: unknown | null`.\n- Actions: `init(client)`, `load(advisory)`, `assess(assessment)`, `confirm(assessment)`, `close(reason)`, `sendReport(kind)`, `fix(fix)` and `disclose()`.\n- Each acts on `detail.case.advisory` and replaces `detail` with the answer. On failure it sets `actionError` and leaves `detail` unchanged, so what was typed stays on the screen.\n\n**5. Routes** go in `src/views/lists/listRoutes.ts`, never in `src/router/routes.ts`:\n- `{ path: '/vulnerability-cases', name: 'vulnerability-cases', component: VulnerabilityCasesListView, meta: { titleKey: 'vulnerabilities.list.title', roles: ['maintainer', 'hosting_engineer'] } }`;\n- `{ path: '/vulnerability-cases/:advisory', name: 'vulnerability-case', component: VulnerabilityCaseView, meta: { titleKey: 'vulnerabilities.case.title', roles: ['maintainer', 'hosting_engineer'] } }`.\n- The views are lazily imported from `src/views/lists/VulnerabilityCasesListView.vue` and `src/views/vulnerabilities/VulnerabilityCaseView.vue`.\n\n**6. Landmarks.**\n- The list, as on S-F25-L11:\n  - `region` 'KPI strip' and `region` 'Facets', each `aria-busy='true'` while loading;\n  - a `table` that is `aria-busy` while loading, with column headers from `vulnerabilities.list.column.*`;\n  - a `status` holding `vulnerabilities.list.resultCount`;\n  - a link 'vulnerabilities.list.open' on each row;\n  - facet checkboxes labelled with the value text and its count;\n  - chips with a remove button;\n  - a bulk bar when rows are selected, with the button 'vulnerabilities.list.export' (a CSV of the selected rows, made in the browser);\n  - the button 'vulnerabilities.list.new' for a maintainer only;\n  - the error state with 'vulnerabilities.list.retry'.\n- The case view:\n  - `h1` 'vulnerabilities.case.title';\n  - the severity and exploited fields;\n  - a `region` named 'vulnerabilities.case.deadlines', with one row per deadline: its label, 'vulnerabilities.case.due', 'vulnerabilities.case.sent' when done, and its status text. A row that is near or passed is styled as danger and carries the text 'vulnerabilities.case.status.near' or '...passed';\n  - the fix row;\n  - a state badge with 'vulnerabilities.state.<state>';\n  - the history as a timeline under 'vulnerabilities.case.history';\n  - buttons named with 'vulnerabilities.case.action.*', shown when the detail's `actions` hold them, and disabled for a hosting engineer, who also sees 'vulnerabilities.case.readOnly';\n  - offline: the existing `OfflineBanner` (`src/components/states/`, through `useConnection`) shows, and every button is disabled;\n  - loading: the frame and title at once, `PlaceholderRows` that are `aria-busy`, and `LoadProgress` after 1 s;\n  - the empty state 'vulnerabilities.case.empty' for a 404.\n\n**7. Locale files** `src/locales/en/vulnerabilities.json` and `src/locales/fr/vulnerabilities.json` hold the same keys, under one top key `vulnerabilities`:\n- `list.title`, `list.view.all`, `list.view.open`, `list.view.recentlyChanged`;\n- `list.column.advisory`, `.state`, `.notification`, `.fix`, `.disclosed`, `.severity`, `.exploited`;\n- `list.kpi.count`, `list.kpi.newThisMonth`;\n- `list.facet.state`, `.severity`, `.exploited`;\n- `list.resultCount` ('{count} of {total} results'), `list.noResult` ('Nothing matches these filters'), `list.clearFilters`, `list.empty`, `list.new`, `list.export`, `list.error`, `list.retry`, `list.open` ('Open');\n- `state.reported`, `.confirmed`, `.closed`, `.fixed`, `.disclosed`;\n- `severity.critical`, `.high`, `.medium`, `.low`;\n- `exploited.yes`, `exploited.no`;\n- `case.title` ('Vulnerability case (private)'), `case.severity`, `case.exploited`, `case.deadlines`;\n- `case.deadline.earlyWarning`, `.notification`, `.finalReport`, `.disclosure`;\n- `case.due` ('due {date}'), `case.sent` ('sent {date}');\n- `case.status.pending`, `.near`, `.passed`, `.done`;\n- `case.fix`, `case.fixReleased` ('{release} released {date}'), `case.release`, `case.releasedAt`, `case.failingTest`, `case.closureReason`;\n- `case.action.assess`, `.confirm`, `.close`, `.sendEarlyWarning`, `.sendNotification`, `.sendFinalReport`, `.fix`, `.disclose` ('Publish advisory');\n- `case.afterFix` ('(after the fix)'), `case.history`, `case.readOnly`, `case.empty`, `case.loading`, `case.error`, `case.refused`.",
    "done_when": "`pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass on the three files; `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts --list e2e/lists/vulnerability-cases.e2e.ts e2e/vulnerabilities/vulnerability-case.e2e.ts` lists one test per state above; running them fails only because the routes, views or locale keys do not exist yet.",
    "interface": "Front end `frontend/devops`, the closed DevOps console.\n\n**Wire API of the devops service** (snake_case JSON; errors are problem+json: 403 for a role not allowed, 404 for an unknown advisory, 409 for a refused transition, 422 for an invalid body, 502 or 503 when GitHub fails):\n- `GET /v1/vulnerability-cases?view&state&severity&exploited&cursor&limit`:\n  - `view` is 'all', 'open' or 'recently-changed', and `limit` is 50 at most;\n  - answers `{items: [{advisory, state, severity|null, exploited, notification_due|null, notification_sent_at|null, fix|null, disclosed_at|null, changed_at, attention}], next_cursor|null, total, facets: {state: {...}, severity: {...}, exploited: {'true': n, 'false': n}, disclosed_month: {'YYYY-MM': n}}}`.\n- `POST /v1/vulnerability-cases` with `{advisory, reported_at}`: answers 201 with the detail.\n- `GET /v1/vulnerability-cases/{advisory}` answers the detail: `{case: {advisory, state, severity|null, exploited, reported_at, confirmed_at, exploited_at, closed_at, closure_reason, fix, fix_released_at, failing_test, early_warning_sent_at, notification_sent_at, final_report_sent_at, disclosed_at, changed_at, changed_by|null}, deadlines: [{kind, due, done_at|null, status}], history: [case, ...], actions: [action, ...]}`.\n- `PATCH /v1/vulnerability-cases/{advisory}` with `{severity, exploited}`.\n- `POST /v1/vulnerability-cases/{advisory}/confirm` with `{severity, exploited}`.\n- `POST .../close` with `{reason}`.\n- `POST .../reports/{early-warning|notification|final-report}`.\n- `POST .../fix` with `{release, released_at, failing_test}`.\n- `POST .../disclose`.\n- Each change answers the detail.\n\n**Values:**\n- state: 'reported', 'confirmed', 'closed', 'fixed', 'disclosed';\n- severity: 'critical', 'high', 'medium', 'low';\n- deadline kind: 'early-warning', 'notification', 'final-report', 'disclosure';\n- deadline status: 'pending', 'near', 'passed', 'done';\n- actions: 'assess', 'confirm', 'close', 'send-early-warning', 'send-notification', 'send-final-report', 'fix', 'disclose'.\n\n**1. `src/api/types/vulnerabilities.ts`** exports:\n- The string unions `VulnerabilityCaseState`, `VulnerabilitySeverity`, `VulnerabilityDeadlineKind`, `VulnerabilityDeadlineStatus`, `VulnerabilityReportKind` ('early-warning' | 'notification' | 'final-report'), `VulnerabilityCaseAction` and `VulnerabilityCaseView` ('all' | 'open' | 'recently-changed').\n- `interface VulnerabilityCase`, the camelCase fields of `case`: `advisory`, `state`, `severity: VulnerabilitySeverity | null`, `exploited: boolean`, `reportedAt: string`, `confirmedAt`, `exploitedAt`, `closedAt`, `closureReason`, `fix`, `fixReleasedAt`, `failingTest`, `earlyWarningSentAt`, `notificationSentAt`, `finalReportSentAt` and `disclosedAt` (each `string | null`), `changedAt: string`, `changedBy: string | null`.\n- `interface VulnerabilityDeadline { kind; due: string; doneAt: string | null; status }`.\n- `interface VulnerabilityCaseDetail { case: VulnerabilityCase; deadlines: VulnerabilityDeadline[]; history: VulnerabilityCase[]; actions: VulnerabilityCaseAction[] }`.\n- `interface VulnerabilityCaseRow { advisory; state; severity: ... | null; exploited: boolean; notificationDue: string | null; notificationSentAt: string | null; fix: string | null; disclosedAt: string | null; changedAt: string; attention: boolean }`.\n- `interface VulnerabilityCasePage { items: VulnerabilityCaseRow[]; total: number; facets: Record<string, Record<string, number>>; nextCursor: string | null }`.\n- `interface VulnerabilityCaseQuery { view?; state?; severity?; exploited?: boolean; cursor?: string; limit?: number }`.\n- `interface VulnerabilityAssessment { severity: VulnerabilitySeverity; exploited: boolean }`.\n- `interface VulnerabilityFix { release: string; releasedAt: string; failingTest: string }`.\n- `interface VulnerabilitiesClientOptions { baseUrl?: string; fetch?: typeof fetch }`.\n- The snake_case wire types.\n\n**2. `src/api/vulnerabilitiesClient.ts`** exports `interface VulnerabilitiesClient` and `function createVulnerabilitiesClient(options?: VulnerabilitiesClientOptions): VulnerabilitiesClient`.\n- The client's methods:\n  - `listCases(query: VulnerabilityCaseQuery): Promise<VulnerabilityCasePage>` sends limit 50 by default.\n  - `getCase(advisory: string): Promise<VulnerabilityCaseDetail>`.\n  - `openCase(advisory: string, reportedAt: string): Promise<VulnerabilityCaseDetail>`.\n  - `assess(advisory: string, assessment: VulnerabilityAssessment)`, `confirm(advisory: string, assessment: VulnerabilityAssessment)`, `close(advisory: string, reason: string)`, `sendReport(advisory: string, kind: VulnerabilityReportKind)`, `fix(advisory: string, fix: VulnerabilityFix)` and `disclose(advisory: string)`, each returning `Promise<VulnerabilityCaseDetail>`.\n- It retries once on a network failure or a 5xx, never on a 4xx, then rejects with `toApiError` of `@simpleerp/api-client`, as `src/api/triagesClient.ts` does. Advisories are encoded with `encodeURIComponent`.\n\n**3. `src/stores/vulnerabilityCaseList.ts`** exports `useVulnerabilityCaseListStore = defineStore('vulnerabilityCaseList', ...)`.\n- State: `client: VulnerabilitiesClient | null`, `rows: VulnerabilityCaseRow[]`, `total: number`, `facets`, `nextCursor: string | null`, `view: VulnerabilityCaseView` (default 'all'), `filters: { state?; severity?; exploited?: boolean }`, `status: 'idle' | 'loading' | 'ready' | 'error'`, `selected: string[]`.\n- Actions: `init(client)`, `load(): Promise<void>` (the first page), `loadMore(): Promise<void>`, `setView(view)`, `setFilter(name: 'state' | 'severity' | 'exploited', value)`, `clearFilters()`, `toggleSelected(advisory)`, and `newThisMonth(now: Date): number`, which reads `facets.disclosed_month` for the month of `now`.\n- It builds `createVulnerabilitiesClient()` when `init` was not called.\n\n**4. `src/stores/vulnerabilityCase.ts`** exports `useVulnerabilityCaseStore = defineStore('vulnerabilityCase', ...)`.\n- State: `client`, `detail: VulnerabilityCaseDetail | null`, `status: 'idle' | 'loading' | 'ready' | 'notFound' | 'error'`, `saving: boolean`, `actionError: unknown | null`.\n- Actions: `init(client)`, `load(advisory)`, `assess(assessment)`, `confirm(assessment)`, `close(reason)`, `sendReport(kind)`, `fix(fix)` and `disclose()`.\n- Each acts on `detail.case.advisory` and replaces `detail` with the answer. On failure it sets `actionError` and leaves `detail` unchanged, so what was typed stays on the screen.\n\n**5. Routes** go in `src/views/lists/listRoutes.ts`, never in `src/router/routes.ts`:\n- `{ path: '/vulnerability-cases', name: 'vulnerability-cases', component: VulnerabilityCasesListView, meta: { titleKey: 'vulnerabilities.list.title', roles: ['maintainer', 'hosting_engineer'] } }`;\n- `{ path: '/vulnerability-cases/:advisory', name: 'vulnerability-case', component: VulnerabilityCaseView, meta: { titleKey: 'vulnerabilities.case.title', roles: ['maintainer', 'hosting_engineer'] } }`.\n- The views are lazily imported from `src/views/lists/VulnerabilityCasesListView.vue` and `src/views/vulnerabilities/VulnerabilityCaseView.vue`.\n\n**6. Landmarks.**\n- The list, as on S-F25-L11:\n  - `region` 'KPI strip' and `region` 'Facets', each `aria-busy='true'` while loading;\n  - a `table` that is `aria-busy` while loading, with column headers from `vulnerabilities.list.column.*`;\n  - a `status` holding `vulnerabilities.list.resultCount`;\n  - a link 'vulnerabilities.list.open' on each row;\n  - facet checkboxes labelled with the value text and its count;\n  - chips with a remove button;\n  - a bulk bar when rows are selected, with the button 'vulnerabilities.list.export' (a CSV of the selected rows, made in the browser);\n  - the button 'vulnerabilities.list.new' for a maintainer only;\n  - the error state with 'vulnerabilities.list.retry'.\n- The case view:\n  - `h1` 'vulnerabilities.case.title';\n  - the severity and exploited fields;\n  - a `region` named 'vulnerabilities.case.deadlines', with one row per deadline: its label, 'vulnerabilities.case.due', 'vulnerabilities.case.sent' when done, and its status text. A row that is near or passed is styled as danger and carries the text 'vulnerabilities.case.status.near' or '...passed';\n  - the fix row;\n  - a state badge with 'vulnerabilities.state.<state>';\n  - the history as a timeline under 'vulnerabilities.case.history';\n  - buttons named with 'vulnerabilities.case.action.*', shown when the detail's `actions` hold them, and disabled for a hosting engineer, who also sees 'vulnerabilities.case.readOnly';\n  - offline: the existing `OfflineBanner` (`src/components/states/`, through `useConnection`) shows, and every button is disabled;\n  - loading: the frame and title at once, `PlaceholderRows` that are `aria-busy`, and `LoadProgress` after 1 s;\n  - the empty state 'vulnerabilities.case.empty' for a 404.\n\n**7. Locale files** `src/locales/en/vulnerabilities.json` and `src/locales/fr/vulnerabilities.json` hold the same keys, under one top key `vulnerabilities`:\n- `list.title`, `list.view.all`, `list.view.open`, `list.view.recentlyChanged`;\n- `list.column.advisory`, `.state`, `.notification`, `.fix`, `.disclosed`, `.severity`, `.exploited`;\n- `list.kpi.count`, `list.kpi.newThisMonth`;\n- `list.facet.state`, `.severity`, `.exploited`;\n- `list.resultCount` ('{count} of {total} results'), `list.noResult` ('Nothing matches these filters'), `list.clearFilters`, `list.empty`, `list.new`, `list.export`, `list.error`, `list.retry`, `list.open` ('Open');\n- `state.reported`, `.confirmed`, `.closed`, `.fixed`, `.disclosed`;\n- `severity.critical`, `.high`, `.medium`, `.low`;\n- `exploited.yes`, `exploited.no`;\n- `case.title` ('Vulnerability case (private)'), `case.severity`, `case.exploited`, `case.deadlines`;\n- `case.deadline.earlyWarning`, `.notification`, `.finalReport`, `.disclosure`;\n- `case.due` ('due {date}'), `case.sent` ('sent {date}');\n- `case.status.pending`, `.near`, `.passed`, `.done`;\n- `case.fix`, `case.fixReleased` ('{release} released {date}'), `case.release`, `case.releasedAt`, `case.failingTest`, `case.closureReason`;\n- `case.action.assess`, `.confirm`, `.close`, `.sendEarlyWarning`, `.sendNotification`, `.sendFinalReport`, `.fix`, `.disclose` ('Publish advisory');\n- `case.afterFix` ('(after the fix)'), `case.history`, `case.readOnly`, `case.empty`, `case.loading`, `case.error`, `case.refused`.",
    "wave": 1
  },
  {
    "id": "K14",
    "title": "Vitest tests: vulnerabilities client and stores",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/tests/api/vulnerabilitiesClient.test.ts",
      "frontend/devops/tests/stores/vulnerabilityCaseList.test.ts",
      "frontend/devops/tests/stores/vulnerabilityCase.test.ts"
    ],
    "brief": "Write the Vitest tests first for the vulnerabilities API client and its two Pinia stores, in the devops console. Read these first and follow their style: `frontend/devops/tests/api/triages/triagesClient.test.ts` with `frontend/devops/tests/api/shared/standInDevops.ts`, and `frontend/devops/tests/stores/triageList/triageList.test.ts`. Pass a stand-in `fetch` through the client options rather than a mock library.\n\n**Client tests:**\n- each path and method, with the advisory encoded;\n- the snake_case to camelCase mapping of the page and the detail;\n- `limit` 50 by default;\n- one retry on a network failure or a 5xx, and none on a 4xx;\n- the `toApiError` rejection.\n\n**List store tests:**\n- `load` and `loadMore` with the cursor;\n- `setView` and `setFilter` reload with the right query, and `clearFilters` resets them;\n- `newThisMonth` reads `disclosed_month`;\n- the `status` moves to 'error' on failure.\n\n**Case store tests:**\n- `load` gives 'ready', or 'notFound' on a 404;\n- each action calls its client method and replaces `detail`;\n- a refused action (409) keeps `detail` and sets `actionError`.\n\nSpecifications applied:\n- S-F25-22 docs/specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md.\n- S-F25-L12 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l12-vulnerability-cases.md.\n- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md: 'a service does not answer: retried first, what was typed stays on the screen'.\n- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md.\n\nInterface (the tests and the code meet on it): Front end `frontend/devops`, the closed DevOps console.\n\n**Wire API of the devops service** (snake_case JSON; errors are problem+json: 403 for a role not allowed, 404 for an unknown advisory, 409 for a refused transition, 422 for an invalid body, 502 or 503 when GitHub fails):\n- `GET /v1/vulnerability-cases?view&state&severity&exploited&cursor&limit`:\n  - `view` is 'all', 'open' or 'recently-changed', and `limit` is 50 at most;\n  - answers `{items: [{advisory, state, severity|null, exploited, notification_due|null, notification_sent_at|null, fix|null, disclosed_at|null, changed_at, attention}], next_cursor|null, total, facets: {state: {...}, severity: {...}, exploited: {'true': n, 'false': n}, disclosed_month: {'YYYY-MM': n}}}`.\n- `POST /v1/vulnerability-cases` with `{advisory, reported_at}`: answers 201 with the detail.\n- `GET /v1/vulnerability-cases/{advisory}` answers the detail: `{case: {advisory, state, severity|null, exploited, reported_at, confirmed_at, exploited_at, closed_at, closure_reason, fix, fix_released_at, failing_test, early_warning_sent_at, notification_sent_at, final_report_sent_at, disclosed_at, changed_at, changed_by|null}, deadlines: [{kind, due, done_at|null, status}], history: [case, ...], actions: [action, ...]}`.\n- `PATCH /v1/vulnerability-cases/{advisory}` with `{severity, exploited}`.\n- `POST /v1/vulnerability-cases/{advisory}/confirm` with `{severity, exploited}`.\n- `POST .../close` with `{reason}`.\n- `POST .../reports/{early-warning|notification|final-report}`.\n- `POST .../fix` with `{release, released_at, failing_test}`.\n- `POST .../disclose`.\n- Each change answers the detail.\n\n**Values:**\n- state: 'reported', 'confirmed', 'closed', 'fixed', 'disclosed';\n- severity: 'critical', 'high', 'medium', 'low';\n- deadline kind: 'early-warning', 'notification', 'final-report', 'disclosure';\n- deadline status: 'pending', 'near', 'passed', 'done';\n- actions: 'assess', 'confirm', 'close', 'send-early-warning', 'send-notification', 'send-final-report', 'fix', 'disclose'.\n\n**1. `src/api/types/vulnerabilities.ts`** exports:\n- The string unions `VulnerabilityCaseState`, `VulnerabilitySeverity`, `VulnerabilityDeadlineKind`, `VulnerabilityDeadlineStatus`, `VulnerabilityReportKind` ('early-warning' | 'notification' | 'final-report'), `VulnerabilityCaseAction` and `VulnerabilityCaseView` ('all' | 'open' | 'recently-changed').\n- `interface VulnerabilityCase`, the camelCase fields of `case`: `advisory`, `state`, `severity: VulnerabilitySeverity | null`, `exploited: boolean`, `reportedAt: string`, `confirmedAt`, `exploitedAt`, `closedAt`, `closureReason`, `fix`, `fixReleasedAt`, `failingTest`, `earlyWarningSentAt`, `notificationSentAt`, `finalReportSentAt` and `disclosedAt` (each `string | null`), `changedAt: string`, `changedBy: string | null`.\n- `interface VulnerabilityDeadline { kind; due: string; doneAt: string | null; status }`.\n- `interface VulnerabilityCaseDetail { case: VulnerabilityCase; deadlines: VulnerabilityDeadline[]; history: VulnerabilityCase[]; actions: VulnerabilityCaseAction[] }`.\n- `interface VulnerabilityCaseRow { advisory; state; severity: ... | null; exploited: boolean; notificationDue: string | null; notificationSentAt: string | null; fix: string | null; disclosedAt: string | null; changedAt: string; attention: boolean }`.\n- `interface VulnerabilityCasePage { items: VulnerabilityCaseRow[]; total: number; facets: Record<string, Record<string, number>>; nextCursor: string | null }`.\n- `interface VulnerabilityCaseQuery { view?; state?; severity?; exploited?: boolean; cursor?: string; limit?: number }`.\n- `interface VulnerabilityAssessment { severity: VulnerabilitySeverity; exploited: boolean }`.\n- `interface VulnerabilityFix { release: string; releasedAt: string; failingTest: string }`.\n- `interface VulnerabilitiesClientOptions { baseUrl?: string; fetch?: typeof fetch }`.\n- The snake_case wire types.\n\n**2. `src/api/vulnerabilitiesClient.ts`** exports `interface VulnerabilitiesClient` and `function createVulnerabilitiesClient(options?: VulnerabilitiesClientOptions): VulnerabilitiesClient`.\n- The client's methods:\n  - `listCases(query: VulnerabilityCaseQuery): Promise<VulnerabilityCasePage>` sends limit 50 by default.\n  - `getCase(advisory: string): Promise<VulnerabilityCaseDetail>`.\n  - `openCase(advisory: string, reportedAt: string): Promise<VulnerabilityCaseDetail>`.\n  - `assess(advisory: string, assessment: VulnerabilityAssessment)`, `confirm(advisory: string, assessment: VulnerabilityAssessment)`, `close(advisory: string, reason: string)`, `sendReport(advisory: string, kind: VulnerabilityReportKind)`, `fix(advisory: string, fix: VulnerabilityFix)` and `disclose(advisory: string)`, each returning `Promise<VulnerabilityCaseDetail>`.\n- It retries once on a network failure or a 5xx, never on a 4xx, then rejects with `toApiError` of `@simpleerp/api-client`, as `src/api/triagesClient.ts` does. Advisories are encoded with `encodeURIComponent`.\n\n**3. `src/stores/vulnerabilityCaseList.ts`** exports `useVulnerabilityCaseListStore = defineStore('vulnerabilityCaseList', ...)`.\n- State: `client: VulnerabilitiesClient | null`, `rows: VulnerabilityCaseRow[]`, `total: number`, `facets`, `nextCursor: string | null`, `view: VulnerabilityCaseView` (default 'all'), `filters: { state?; severity?; exploited?: boolean }`, `status: 'idle' | 'loading' | 'ready' | 'error'`, `selected: string[]`.\n- Actions: `init(client)`, `load(): Promise<void>` (the first page), `loadMore(): Promise<void>`, `setView(view)`, `setFilter(name: 'state' | 'severity' | 'exploited', value)`, `clearFilters()`, `toggleSelected(advisory)`, and `newThisMonth(now: Date): number`, which reads `facets.disclosed_month` for the month of `now`.\n- It builds `createVulnerabilitiesClient()` when `init` was not called.\n\n**4. `src/stores/vulnerabilityCase.ts`** exports `useVulnerabilityCaseStore = defineStore('vulnerabilityCase', ...)`.\n- State: `client`, `detail: VulnerabilityCaseDetail | null`, `status: 'idle' | 'loading' | 'ready' | 'notFound' | 'error'`, `saving: boolean`, `actionError: unknown | null`.\n- Actions: `init(client)`, `load(advisory)`, `assess(assessment)`, `confirm(assessment)`, `close(reason)`, `sendReport(kind)`, `fix(fix)` and `disclose()`.\n- Each acts on `detail.case.advisory` and replaces `detail` with the answer. On failure it sets `actionError` and leaves `detail` unchanged, so what was typed stays on the screen.\n\n**5. Routes** go in `src/views/lists/listRoutes.ts`, never in `src/router/routes.ts`:\n- `{ path: '/vulnerability-cases', name: 'vulnerability-cases', component: VulnerabilityCasesListView, meta: { titleKey: 'vulnerabilities.list.title', roles: ['maintainer', 'hosting_engineer'] } }`;\n- `{ path: '/vulnerability-cases/:advisory', name: 'vulnerability-case', component: VulnerabilityCaseView, meta: { titleKey: 'vulnerabilities.case.title', roles: ['maintainer', 'hosting_engineer'] } }`.\n- The views are lazily imported from `src/views/lists/VulnerabilityCasesListView.vue` and `src/views/vulnerabilities/VulnerabilityCaseView.vue`.\n\n**6. Landmarks.**\n- The list, as on S-F25-L11:\n  - `region` 'KPI strip' and `region` 'Facets', each `aria-busy='true'` while loading;\n  - a `table` that is `aria-busy` while loading, with column headers from `vulnerabilities.list.column.*`;\n  - a `status` holding `vulnerabilities.list.resultCount`;\n  - a link 'vulnerabilities.list.open' on each row;\n  - facet checkboxes labelled with the value text and its count;\n  - chips with a remove button;\n  - a bulk bar when rows are selected, with the button 'vulnerabilities.list.export' (a CSV of the selected rows, made in the browser);\n  - the button 'vulnerabilities.list.new' for a maintainer only;\n  - the error state with 'vulnerabilities.list.retry'.\n- The case view:\n  - `h1` 'vulnerabilities.case.title';\n  - the severity and exploited fields;\n  - a `region` named 'vulnerabilities.case.deadlines', with one row per deadline: its label, 'vulnerabilities.case.due', 'vulnerabilities.case.sent' when done, and its status text. A row that is near or passed is styled as danger and carries the text 'vulnerabilities.case.status.near' or '...passed';\n  - the fix row;\n  - a state badge with 'vulnerabilities.state.<state>';\n  - the history as a timeline under 'vulnerabilities.case.history';\n  - buttons named with 'vulnerabilities.case.action.*', shown when the detail's `actions` hold them, and disabled for a hosting engineer, who also sees 'vulnerabilities.case.readOnly';\n  - offline: the existing `OfflineBanner` (`src/components/states/`, through `useConnection`) shows, and every button is disabled;\n  - loading: the frame and title at once, `PlaceholderRows` that are `aria-busy`, and `LoadProgress` after 1 s;\n  - the empty state 'vulnerabilities.case.empty' for a 404.\n\n**7. Locale files** `src/locales/en/vulnerabilities.json` and `src/locales/fr/vulnerabilities.json` hold the same keys, under one top key `vulnerabilities`:\n- `list.title`, `list.view.all`, `list.view.open`, `list.view.recentlyChanged`;\n- `list.column.advisory`, `.state`, `.notification`, `.fix`, `.disclosed`, `.severity`, `.exploited`;\n- `list.kpi.count`, `list.kpi.newThisMonth`;\n- `list.facet.state`, `.severity`, `.exploited`;\n- `list.resultCount` ('{count} of {total} results'), `list.noResult` ('Nothing matches these filters'), `list.clearFilters`, `list.empty`, `list.new`, `list.export`, `list.error`, `list.retry`, `list.open` ('Open');\n- `state.reported`, `.confirmed`, `.closed`, `.fixed`, `.disclosed`;\n- `severity.critical`, `.high`, `.medium`, `.low`;\n- `exploited.yes`, `exploited.no`;\n- `case.title` ('Vulnerability case (private)'), `case.severity`, `case.exploited`, `case.deadlines`;\n- `case.deadline.earlyWarning`, `.notification`, `.finalReport`, `.disclosure`;\n- `case.due` ('due {date}'), `case.sent` ('sent {date}');\n- `case.status.pending`, `.near`, `.passed`, `.done`;\n- `case.fix`, `case.fixReleased` ('{release} released {date}'), `case.release`, `case.releasedAt`, `case.failingTest`, `case.closureReason`;\n- `case.action.assess`, `.confirm`, `.close`, `.sendEarlyWarning`, `.sendNotification`, `.sendFinalReport`, `.fix`, `.disclose` ('Publish advisory');\n- `case.afterFix` ('(after the fix)'), `case.history`, `case.readOnly`, `case.empty`, `case.loading`, `case.error`, `case.refused`.",
    "done_when": "`pnpm --filter ./frontend/devops run lint` passes on the three files; `pnpm --filter ./frontend/devops exec vitest run tests/api/vulnerabilitiesClient.test.ts tests/stores/vulnerabilityCaseList.test.ts tests/stores/vulnerabilityCase.test.ts` fails only because the client, the types or the stores do not exist yet.",
    "interface": "Front end `frontend/devops`, the closed DevOps console.\n\n**Wire API of the devops service** (snake_case JSON; errors are problem+json: 403 for a role not allowed, 404 for an unknown advisory, 409 for a refused transition, 422 for an invalid body, 502 or 503 when GitHub fails):\n- `GET /v1/vulnerability-cases?view&state&severity&exploited&cursor&limit`:\n  - `view` is 'all', 'open' or 'recently-changed', and `limit` is 50 at most;\n  - answers `{items: [{advisory, state, severity|null, exploited, notification_due|null, notification_sent_at|null, fix|null, disclosed_at|null, changed_at, attention}], next_cursor|null, total, facets: {state: {...}, severity: {...}, exploited: {'true': n, 'false': n}, disclosed_month: {'YYYY-MM': n}}}`.\n- `POST /v1/vulnerability-cases` with `{advisory, reported_at}`: answers 201 with the detail.\n- `GET /v1/vulnerability-cases/{advisory}` answers the detail: `{case: {advisory, state, severity|null, exploited, reported_at, confirmed_at, exploited_at, closed_at, closure_reason, fix, fix_released_at, failing_test, early_warning_sent_at, notification_sent_at, final_report_sent_at, disclosed_at, changed_at, changed_by|null}, deadlines: [{kind, due, done_at|null, status}], history: [case, ...], actions: [action, ...]}`.\n- `PATCH /v1/vulnerability-cases/{advisory}` with `{severity, exploited}`.\n- `POST /v1/vulnerability-cases/{advisory}/confirm` with `{severity, exploited}`.\n- `POST .../close` with `{reason}`.\n- `POST .../reports/{early-warning|notification|final-report}`.\n- `POST .../fix` with `{release, released_at, failing_test}`.\n- `POST .../disclose`.\n- Each change answers the detail.\n\n**Values:**\n- state: 'reported', 'confirmed', 'closed', 'fixed', 'disclosed';\n- severity: 'critical', 'high', 'medium', 'low';\n- deadline kind: 'early-warning', 'notification', 'final-report', 'disclosure';\n- deadline status: 'pending', 'near', 'passed', 'done';\n- actions: 'assess', 'confirm', 'close', 'send-early-warning', 'send-notification', 'send-final-report', 'fix', 'disclose'.\n\n**1. `src/api/types/vulnerabilities.ts`** exports:\n- The string unions `VulnerabilityCaseState`, `VulnerabilitySeverity`, `VulnerabilityDeadlineKind`, `VulnerabilityDeadlineStatus`, `VulnerabilityReportKind` ('early-warning' | 'notification' | 'final-report'), `VulnerabilityCaseAction` and `VulnerabilityCaseView` ('all' | 'open' | 'recently-changed').\n- `interface VulnerabilityCase`, the camelCase fields of `case`: `advisory`, `state`, `severity: VulnerabilitySeverity | null`, `exploited: boolean`, `reportedAt: string`, `confirmedAt`, `exploitedAt`, `closedAt`, `closureReason`, `fix`, `fixReleasedAt`, `failingTest`, `earlyWarningSentAt`, `notificationSentAt`, `finalReportSentAt` and `disclosedAt` (each `string | null`), `changedAt: string`, `changedBy: string | null`.\n- `interface VulnerabilityDeadline { kind; due: string; doneAt: string | null; status }`.\n- `interface VulnerabilityCaseDetail { case: VulnerabilityCase; deadlines: VulnerabilityDeadline[]; history: VulnerabilityCase[]; actions: VulnerabilityCaseAction[] }`.\n- `interface VulnerabilityCaseRow { advisory; state; severity: ... | null; exploited: boolean; notificationDue: string | null; notificationSentAt: string | null; fix: string | null; disclosedAt: string | null; changedAt: string; attention: boolean }`.\n- `interface VulnerabilityCasePage { items: VulnerabilityCaseRow[]; total: number; facets: Record<string, Record<string, number>>; nextCursor: string | null }`.\n- `interface VulnerabilityCaseQuery { view?; state?; severity?; exploited?: boolean; cursor?: string; limit?: number }`.\n- `interface VulnerabilityAssessment { severity: VulnerabilitySeverity; exploited: boolean }`.\n- `interface VulnerabilityFix { release: string; releasedAt: string; failingTest: string }`.\n- `interface VulnerabilitiesClientOptions { baseUrl?: string; fetch?: typeof fetch }`.\n- The snake_case wire types.\n\n**2. `src/api/vulnerabilitiesClient.ts`** exports `interface VulnerabilitiesClient` and `function createVulnerabilitiesClient(options?: VulnerabilitiesClientOptions): VulnerabilitiesClient`.\n- The client's methods:\n  - `listCases(query: VulnerabilityCaseQuery): Promise<VulnerabilityCasePage>` sends limit 50 by default.\n  - `getCase(advisory: string): Promise<VulnerabilityCaseDetail>`.\n  - `openCase(advisory: string, reportedAt: string): Promise<VulnerabilityCaseDetail>`.\n  - `assess(advisory: string, assessment: VulnerabilityAssessment)`, `confirm(advisory: string, assessment: VulnerabilityAssessment)`, `close(advisory: string, reason: string)`, `sendReport(advisory: string, kind: VulnerabilityReportKind)`, `fix(advisory: string, fix: VulnerabilityFix)` and `disclose(advisory: string)`, each returning `Promise<VulnerabilityCaseDetail>`.\n- It retries once on a network failure or a 5xx, never on a 4xx, then rejects with `toApiError` of `@simpleerp/api-client`, as `src/api/triagesClient.ts` does. Advisories are encoded with `encodeURIComponent`.\n\n**3. `src/stores/vulnerabilityCaseList.ts`** exports `useVulnerabilityCaseListStore = defineStore('vulnerabilityCaseList', ...)`.\n- State: `client: VulnerabilitiesClient | null`, `rows: VulnerabilityCaseRow[]`, `total: number`, `facets`, `nextCursor: string | null`, `view: VulnerabilityCaseView` (default 'all'), `filters: { state?; severity?; exploited?: boolean }`, `status: 'idle' | 'loading' | 'ready' | 'error'`, `selected: string[]`.\n- Actions: `init(client)`, `load(): Promise<void>` (the first page), `loadMore(): Promise<void>`, `setView(view)`, `setFilter(name: 'state' | 'severity' | 'exploited', value)`, `clearFilters()`, `toggleSelected(advisory)`, and `newThisMonth(now: Date): number`, which reads `facets.disclosed_month` for the month of `now`.\n- It builds `createVulnerabilitiesClient()` when `init` was not called.\n\n**4. `src/stores/vulnerabilityCase.ts`** exports `useVulnerabilityCaseStore = defineStore('vulnerabilityCase', ...)`.\n- State: `client`, `detail: VulnerabilityCaseDetail | null`, `status: 'idle' | 'loading' | 'ready' | 'notFound' | 'error'`, `saving: boolean`, `actionError: unknown | null`.\n- Actions: `init(client)`, `load(advisory)`, `assess(assessment)`, `confirm(assessment)`, `close(reason)`, `sendReport(kind)`, `fix(fix)` and `disclose()`.\n- Each acts on `detail.case.advisory` and replaces `detail` with the answer. On failure it sets `actionError` and leaves `detail` unchanged, so what was typed stays on the screen.\n\n**5. Routes** go in `src/views/lists/listRoutes.ts`, never in `src/router/routes.ts`:\n- `{ path: '/vulnerability-cases', name: 'vulnerability-cases', component: VulnerabilityCasesListView, meta: { titleKey: 'vulnerabilities.list.title', roles: ['maintainer', 'hosting_engineer'] } }`;\n- `{ path: '/vulnerability-cases/:advisory', name: 'vulnerability-case', component: VulnerabilityCaseView, meta: { titleKey: 'vulnerabilities.case.title', roles: ['maintainer', 'hosting_engineer'] } }`.\n- The views are lazily imported from `src/views/lists/VulnerabilityCasesListView.vue` and `src/views/vulnerabilities/VulnerabilityCaseView.vue`.\n\n**6. Landmarks.**\n- The list, as on S-F25-L11:\n  - `region` 'KPI strip' and `region` 'Facets', each `aria-busy='true'` while loading;\n  - a `table` that is `aria-busy` while loading, with column headers from `vulnerabilities.list.column.*`;\n  - a `status` holding `vulnerabilities.list.resultCount`;\n  - a link 'vulnerabilities.list.open' on each row;\n  - facet checkboxes labelled with the value text and its count;\n  - chips with a remove button;\n  - a bulk bar when rows are selected, with the button 'vulnerabilities.list.export' (a CSV of the selected rows, made in the browser);\n  - the button 'vulnerabilities.list.new' for a maintainer only;\n  - the error state with 'vulnerabilities.list.retry'.\n- The case view:\n  - `h1` 'vulnerabilities.case.title';\n  - the severity and exploited fields;\n  - a `region` named 'vulnerabilities.case.deadlines', with one row per deadline: its label, 'vulnerabilities.case.due', 'vulnerabilities.case.sent' when done, and its status text. A row that is near or passed is styled as danger and carries the text 'vulnerabilities.case.status.near' or '...passed';\n  - the fix row;\n  - a state badge with 'vulnerabilities.state.<state>';\n  - the history as a timeline under 'vulnerabilities.case.history';\n  - buttons named with 'vulnerabilities.case.action.*', shown when the detail's `actions` hold them, and disabled for a hosting engineer, who also sees 'vulnerabilities.case.readOnly';\n  - offline: the existing `OfflineBanner` (`src/components/states/`, through `useConnection`) shows, and every button is disabled;\n  - loading: the frame and title at once, `PlaceholderRows` that are `aria-busy`, and `LoadProgress` after 1 s;\n  - the empty state 'vulnerabilities.case.empty' for a 404.\n\n**7. Locale files** `src/locales/en/vulnerabilities.json` and `src/locales/fr/vulnerabilities.json` hold the same keys, under one top key `vulnerabilities`:\n- `list.title`, `list.view.all`, `list.view.open`, `list.view.recentlyChanged`;\n- `list.column.advisory`, `.state`, `.notification`, `.fix`, `.disclosed`, `.severity`, `.exploited`;\n- `list.kpi.count`, `list.kpi.newThisMonth`;\n- `list.facet.state`, `.severity`, `.exploited`;\n- `list.resultCount` ('{count} of {total} results'), `list.noResult` ('Nothing matches these filters'), `list.clearFilters`, `list.empty`, `list.new`, `list.export`, `list.error`, `list.retry`, `list.open` ('Open');\n- `state.reported`, `.confirmed`, `.closed`, `.fixed`, `.disclosed`;\n- `severity.critical`, `.high`, `.medium`, `.low`;\n- `exploited.yes`, `exploited.no`;\n- `case.title` ('Vulnerability case (private)'), `case.severity`, `case.exploited`, `case.deadlines`;\n- `case.deadline.earlyWarning`, `.notification`, `.finalReport`, `.disclosure`;\n- `case.due` ('due {date}'), `case.sent` ('sent {date}');\n- `case.status.pending`, `.near`, `.passed`, `.done`;\n- `case.fix`, `case.fixReleased` ('{release} released {date}'), `case.release`, `case.releasedAt`, `case.failingTest`, `case.closureReason`;\n- `case.action.assess`, `.confirm`, `.close`, `.sendEarlyWarning`, `.sendNotification`, `.sendFinalReport`, `.fix`, `.disclose` ('Publish advisory');\n- `case.afterFix` ('(after the fix)'), `case.history`, `case.readOnly`, `case.empty`, `case.loading`, `case.error`, `case.refused`.",
    "wave": 1
  },
  {
    "id": "K15",
    "title": "Models: vulnerability case lifecycle, deadline, alert, detail and enums",
    "agent": "implementer",
    "depends_on": [
      "K01"
    ],
    "files": [
      "backend/devops/src/erp_devops/models/vulnerabilities/enums.py",
      "backend/devops/src/erp_devops/models/vulnerabilities/vulnerability_case.py",
      "backend/devops/src/erp_devops/models/vulnerabilities/vulnerability_deadline.py",
      "backend/devops/src/erp_devops/models/vulnerabilities/vulnerability_alert.py",
      "backend/devops/src/erp_devops/models/vulnerabilities/vulnerability_case_detail.py",
      "backend/devops/src/erp_devops/models/vulnerabilities/exceptions/__init__.py",
      "backend/devops/src/erp_devops/models/vulnerabilities/exceptions/vulnerability_case_exceptions.py",
      "backend/devops/src/erp_devops/models/vulnerabilities/exceptions/vulnerability_deadline_exceptions.py",
      "backend/devops/src/erp_devops/models/vulnerabilities/exceptions/vulnerability_alert_exceptions.py",
      "backend/devops/src/erp_devops/models/vulnerabilities/exceptions/vulnerability_case_detail_exceptions.py"
    ],
    "brief": "Implement the core models of the vulnerability case in the closed devops service's own `models/` package (D388: a closed service keeps its models), so that the tests of task K01 pass.\n\nRework T1.06's `VulnerabilityCase`. Its date fields `early_warning`, `notification`, `final_report` and `disclosed` become the dated report fields of the interface: the deadlines are computed by the service and never stored (E-F25-12 says 'computed'), and exact times are needed, because the deadlines run to the hour. Add the state, its rules and the version fields `changed_at` and `changed_by` (the audit of E-F25-12). Remove the exceptions of the removed fields from every import. Check with `rg` that nothing else in `backend/devops` still uses them: only `request_service.py` imports the vulnerabilities package, and not this model.\n\nFollow AGENT.md 'Pydantic models', 'Exceptions', 'File shape' and 'Messages':\n- a validator per field, named `validate_<field>`, with mode='before';\n- None becomes the default;\n- bool refused where a number is expected;\n- strings stripped;\n- a cross-field `model_validator(mode='after')`;\n- `Invalid <field>: {value!r}.` messages;\n- exceptions subclassing `Exception`;\n- `enums.py` sorted by name;\n- no logging;\n- Google docstrings with `Attributes:`.\n\nThe folder `models/vulnerabilities` ends at exactly five Python files (`enums.py`, `vulnerability_case.py`, `vulnerability_deadline.py`, `vulnerability_alert.py`, `vulnerability_case_detail.py`), and `models/vulnerabilities/exceptions/` at four.\n\nSpecifications:\n- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md.\n- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md.\n- BR-F25-08 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md.\n- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md.\n- D438 docs/specs/06-decisions/technical/d438-repository-layout.md.\n- D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md.\n\nInterface (the tests and the code meet on it): Package `erp_devops.models.vulnerabilities` (backend/devops/src/erp_devops/models/vulnerabilities/), closed devops service. Models only load and validate, and never log. Every exception subclasses `Exception` (not `ValueError`) and is imported from `erp_devops.models.vulnerabilities.exceptions`, whose `__init__.py` re-exports the grouped files with a sorted `__all__`.\n\n1. `enums.py` (StrEnum, @unique, classes sorted by name):\n- `VulnerabilityCaseAction`: ASSESS='assess', CONFIRM='confirm', CLOSE='close', SEND_EARLY_WARNING='send-early-warning', SEND_NOTIFICATION='send-notification', SEND_FINAL_REPORT='send-final-report', FIX='fix', DISCLOSE='disclose'.\n- `VulnerabilityCaseState`: REPORTED='reported', CONFIRMED='confirmed', CLOSED='closed', FIXED='fixed', DISCLOSED='disclosed'.\n- `VulnerabilityCaseView`: ALL='all', OPEN='open', RECENTLY_CHANGED='recently-changed'.\n- `VulnerabilityDeadlineKind`: EARLY_WARNING='early-warning', NOTIFICATION='notification', FINAL_REPORT='final-report', DISCLOSURE='disclosure'.\n- `VulnerabilityDeadlineStatus`: PENDING='pending', NEAR='near', PASSED='passed', DONE='done'.\n- `VulnerabilityReportKind`: EARLY_WARNING='early-warning', NOTIFICATION='notification', FINAL_REPORT='final-report'.\n- `VulnerabilitySeverity`: CRITICAL='critical', HIGH='high', MEDIUM='medium', LOW='low' (unchanged from T1.06).\n\n2. `vulnerability_case.VulnerabilityCase(BaseModel)`, `ConfigDict(extra='forbid', validate_default=True, frozen=True)`.\n- ClassVars: `FIX_PATTERN: ClassVar[str] = r'^\\d+\\.\\d+\\.\\d+$'`, `CLOSURE_REASON_MAX: ClassVar[int] = 2000`, `FAILING_TEST_MAX: ClassVar[int] = 500`.\n- Every datetime is timezone-aware: a `datetime` with tzinfo, or an ISO 8601 text with an offset. A naive one is refused with the field's exception.\n- Fields, each with the exception it raises:\n  - `advisory: str`, required, stripped, not empty: the GHSA id of the private advisory, and the key. Raises `SEVulnerabilityCaseInvalidAdvisory`.\n  - `state: VulnerabilityCaseState = VulnerabilityCaseState.REPORTED`. Raises `SEVulnerabilityCaseInvalidState`.\n  - `severity: Optional[VulnerabilitySeverity] = None`. Raises `SEVulnerabilityCaseInvalidSeverity`.\n  - `exploited: bool = False`, bool only. Raises `SEVulnerabilityCaseInvalidExploited`.\n  - `reported_at: datetime`, required. Raises `SEVulnerabilityCaseInvalidReportedAt`.\n  - Eight `Optional[datetime] = None` fields, each with its own exception: `confirmed_at` raises `SEVulnerabilityCaseInvalidConfirmedAt`, `exploited_at` raises `SEVulnerabilityCaseInvalidExploitedAt`, `closed_at` raises `SEVulnerabilityCaseInvalidClosedAt`, `fix_released_at` raises `SEVulnerabilityCaseInvalidFixReleasedAt`, `early_warning_sent_at` raises `SEVulnerabilityCaseInvalidEarlyWarningSentAt`, `notification_sent_at` raises `SEVulnerabilityCaseInvalidNotificationSentAt`, `final_report_sent_at` raises `SEVulnerabilityCaseInvalidFinalReportSentAt`, and `disclosed_at` raises `SEVulnerabilityCaseInvalidDisclosedAt`.\n  - `closure_reason: Optional[str] = None`, stripped, not empty, at most CLOSURE_REASON_MAX characters. Raises `SEVulnerabilityCaseInvalidClosureReason`.\n  - `fix: Optional[str] = None`, stripped, matching FIX_PATTERN. Raises `SEVulnerabilityCaseInvalidFix`.\n  - `failing_test: Optional[str] = None`, stripped, starting with 'https://', at most FAILING_TEST_MAX characters. Raises `SEVulnerabilityCaseInvalidFailingTest`.\n  - `changed_at: datetime`, required: when this version was written. Raises `SEVulnerabilityCaseInvalidChangedAt`.\n  - `changed_by: Optional[ActorRole] = None`, from `erp_devops.models.audit.enums`: who wrote this version, None when the intake opened the case. Raises `SEVulnerabilityCaseInvalidChangedBy`.\n- Rules in `@model_validator(mode='after')`, each with its own exception:\n  - `SEVulnerabilityCaseDeadlinesWithoutExploitation` (kept from T1.06): `exploited_at` or any `*_sent_at` is set while `exploited` is false.\n  - `SEVulnerabilityCaseConfirmationMissing`: the state is CONFIRMED, FIXED or DISCLOSED without `confirmed_at` or without `severity`.\n  - `SEVulnerabilityCaseClosureMissing`: the state is CLOSED without `closed_at` or without `closure_reason`.\n  - `SEVulnerabilityCaseFixMissing`: the state is FIXED or DISCLOSED without `fix`, `fix_released_at` or `failing_test`.\n  - `SEVulnerabilityCaseDisclosedWithoutFix` (kept from T1.06): `disclosed_at` is set while `fix` is None.\n  - `SEVulnerabilityCaseFieldOutOfState`: one of these holds: `closed_at` or `closure_reason` is set outside CLOSED; `fix`, `fix_released_at` or `failing_test` is set in REPORTED, CONFIRMED or CLOSED; `disclosed_at` is set outside DISCLOSED; or the state is DISCLOSED without `disclosed_at`.\n- Exceptions file `exceptions/vulnerability_case_exceptions.py`: the base `SEInvalidVulnerabilityCaseException` first, then the others sorted by name.\n- Removed with their T1.06 date fields: `SEVulnerabilityCaseInvalidEarlyWarning`, `SEVulnerabilityCaseInvalidNotification`, `SEVulnerabilityCaseInvalidFinalReport` and `SEVulnerabilityCaseInvalidDisclosed`.\n\n3. `vulnerability_deadline.VulnerabilityDeadline(BaseModel)`, frozen, extra forbid.\n- Fields: `kind: VulnerabilityDeadlineKind`, `due: datetime` (aware), `done_at: Optional[datetime] = None` (aware), `status: VulnerabilityDeadlineStatus`.\n- Rule: `status` is DONE if and only if `done_at` is set, else `SEVulnerabilityDeadlineStatusMismatch`.\n- Exceptions file `exceptions/vulnerability_deadline_exceptions.py`: the base `SEInvalidVulnerabilityDeadlineException` first, then `SEVulnerabilityDeadlineInvalidDoneAt`, `SEVulnerabilityDeadlineInvalidDue`, `SEVulnerabilityDeadlineInvalidKind`, `SEVulnerabilityDeadlineInvalidStatus` and `SEVulnerabilityDeadlineStatusMismatch`.\n\n4. `vulnerability_alert.VulnerabilityAlert(BaseModel)`, frozen, extra forbid.\n- Fields: `advisory: str` (stripped, not empty), `kind: VulnerabilityDeadlineKind`, `status: VulnerabilityDeadlineStatus` (NEAR or PASSED only), `due: datetime` (aware), `raised_at: datetime` (aware).\n- Exceptions file `exceptions/vulnerability_alert_exceptions.py`: the base `SEInvalidVulnerabilityAlertException` first, then `SEVulnerabilityAlertInvalidAdvisory`, `SEVulnerabilityAlertInvalidDue`, `SEVulnerabilityAlertInvalidKind`, `SEVulnerabilityAlertInvalidRaisedAt` and `SEVulnerabilityAlertInvalidStatus`.\n\n5. `vulnerability_case_detail.VulnerabilityCaseDetail(BaseModel)`, frozen, extra forbid.\n- Fields: `case: VulnerabilityCase`, `deadlines: List[VulnerabilityDeadline]` (default empty), `history: List[VulnerabilityCase]` (default empty: every stored version, oldest first), `actions: List[VulnerabilityCaseAction]` (default empty).\n- Rule: a history entry whose `advisory` differs from `case.advisory` raises `SEVulnerabilityCaseDetailHistoryMismatch`.\n- Exceptions file `exceptions/vulnerability_case_detail_exceptions.py`: the base `SEInvalidVulnerabilityCaseDetailException` first, then `SEVulnerabilityCaseDetailHistoryMismatch`, `SEVulnerabilityCaseDetailInvalidActions`, `SEVulnerabilityCaseDetailInvalidCase`, `SEVulnerabilityCaseDetailInvalidDeadlines` and `SEVulnerabilityCaseDetailInvalidHistory`.\n\nFor every field that has a default, `None` becomes that default.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/models/vulnerabilities -n 2` passes (excluding `changes/`, which K16 makes pass); `uv run ruff check backend/devops` and `uv run ruff format --check` on the edited files pass; `uv run mypy backend/devops/src` passes; `uv run pytest tests/conventions -n 2` passes.",
    "interface": "Package `erp_devops.models.vulnerabilities` (backend/devops/src/erp_devops/models/vulnerabilities/), closed devops service. Models only load and validate, and never log. Every exception subclasses `Exception` (not `ValueError`) and is imported from `erp_devops.models.vulnerabilities.exceptions`, whose `__init__.py` re-exports the grouped files with a sorted `__all__`.\n\n1. `enums.py` (StrEnum, @unique, classes sorted by name):\n- `VulnerabilityCaseAction`: ASSESS='assess', CONFIRM='confirm', CLOSE='close', SEND_EARLY_WARNING='send-early-warning', SEND_NOTIFICATION='send-notification', SEND_FINAL_REPORT='send-final-report', FIX='fix', DISCLOSE='disclose'.\n- `VulnerabilityCaseState`: REPORTED='reported', CONFIRMED='confirmed', CLOSED='closed', FIXED='fixed', DISCLOSED='disclosed'.\n- `VulnerabilityCaseView`: ALL='all', OPEN='open', RECENTLY_CHANGED='recently-changed'.\n- `VulnerabilityDeadlineKind`: EARLY_WARNING='early-warning', NOTIFICATION='notification', FINAL_REPORT='final-report', DISCLOSURE='disclosure'.\n- `VulnerabilityDeadlineStatus`: PENDING='pending', NEAR='near', PASSED='passed', DONE='done'.\n- `VulnerabilityReportKind`: EARLY_WARNING='early-warning', NOTIFICATION='notification', FINAL_REPORT='final-report'.\n- `VulnerabilitySeverity`: CRITICAL='critical', HIGH='high', MEDIUM='medium', LOW='low' (unchanged from T1.06).\n\n2. `vulnerability_case.VulnerabilityCase(BaseModel)`, `ConfigDict(extra='forbid', validate_default=True, frozen=True)`.\n- ClassVars: `FIX_PATTERN: ClassVar[str] = r'^\\d+\\.\\d+\\.\\d+$'`, `CLOSURE_REASON_MAX: ClassVar[int] = 2000`, `FAILING_TEST_MAX: ClassVar[int] = 500`.\n- Every datetime is timezone-aware: a `datetime` with tzinfo, or an ISO 8601 text with an offset. A naive one is refused with the field's exception.\n- Fields, each with the exception it raises:\n  - `advisory: str`, required, stripped, not empty: the GHSA id of the private advisory, and the key. Raises `SEVulnerabilityCaseInvalidAdvisory`.\n  - `state: VulnerabilityCaseState = VulnerabilityCaseState.REPORTED`. Raises `SEVulnerabilityCaseInvalidState`.\n  - `severity: Optional[VulnerabilitySeverity] = None`. Raises `SEVulnerabilityCaseInvalidSeverity`.\n  - `exploited: bool = False`, bool only. Raises `SEVulnerabilityCaseInvalidExploited`.\n  - `reported_at: datetime`, required. Raises `SEVulnerabilityCaseInvalidReportedAt`.\n  - Eight `Optional[datetime] = None` fields, each with its own exception: `confirmed_at` raises `SEVulnerabilityCaseInvalidConfirmedAt`, `exploited_at` raises `SEVulnerabilityCaseInvalidExploitedAt`, `closed_at` raises `SEVulnerabilityCaseInvalidClosedAt`, `fix_released_at` raises `SEVulnerabilityCaseInvalidFixReleasedAt`, `early_warning_sent_at` raises `SEVulnerabilityCaseInvalidEarlyWarningSentAt`, `notification_sent_at` raises `SEVulnerabilityCaseInvalidNotificationSentAt`, `final_report_sent_at` raises `SEVulnerabilityCaseInvalidFinalReportSentAt`, and `disclosed_at` raises `SEVulnerabilityCaseInvalidDisclosedAt`.\n  - `closure_reason: Optional[str] = None`, stripped, not empty, at most CLOSURE_REASON_MAX characters. Raises `SEVulnerabilityCaseInvalidClosureReason`.\n  - `fix: Optional[str] = None`, stripped, matching FIX_PATTERN. Raises `SEVulnerabilityCaseInvalidFix`.\n  - `failing_test: Optional[str] = None`, stripped, starting with 'https://', at most FAILING_TEST_MAX characters. Raises `SEVulnerabilityCaseInvalidFailingTest`.\n  - `changed_at: datetime`, required: when this version was written. Raises `SEVulnerabilityCaseInvalidChangedAt`.\n  - `changed_by: Optional[ActorRole] = None`, from `erp_devops.models.audit.enums`: who wrote this version, None when the intake opened the case. Raises `SEVulnerabilityCaseInvalidChangedBy`.\n- Rules in `@model_validator(mode='after')`, each with its own exception:\n  - `SEVulnerabilityCaseDeadlinesWithoutExploitation` (kept from T1.06): `exploited_at` or any `*_sent_at` is set while `exploited` is false.\n  - `SEVulnerabilityCaseConfirmationMissing`: the state is CONFIRMED, FIXED or DISCLOSED without `confirmed_at` or without `severity`.\n  - `SEVulnerabilityCaseClosureMissing`: the state is CLOSED without `closed_at` or without `closure_reason`.\n  - `SEVulnerabilityCaseFixMissing`: the state is FIXED or DISCLOSED without `fix`, `fix_released_at` or `failing_test`.\n  - `SEVulnerabilityCaseDisclosedWithoutFix` (kept from T1.06): `disclosed_at` is set while `fix` is None.\n  - `SEVulnerabilityCaseFieldOutOfState`: one of these holds: `closed_at` or `closure_reason` is set outside CLOSED; `fix`, `fix_released_at` or `failing_test` is set in REPORTED, CONFIRMED or CLOSED; `disclosed_at` is set outside DISCLOSED; or the state is DISCLOSED without `disclosed_at`.\n- Exceptions file `exceptions/vulnerability_case_exceptions.py`: the base `SEInvalidVulnerabilityCaseException` first, then the others sorted by name.\n- Removed with their T1.06 date fields: `SEVulnerabilityCaseInvalidEarlyWarning`, `SEVulnerabilityCaseInvalidNotification`, `SEVulnerabilityCaseInvalidFinalReport` and `SEVulnerabilityCaseInvalidDisclosed`.\n\n3. `vulnerability_deadline.VulnerabilityDeadline(BaseModel)`, frozen, extra forbid.\n- Fields: `kind: VulnerabilityDeadlineKind`, `due: datetime` (aware), `done_at: Optional[datetime] = None` (aware), `status: VulnerabilityDeadlineStatus`.\n- Rule: `status` is DONE if and only if `done_at` is set, else `SEVulnerabilityDeadlineStatusMismatch`.\n- Exceptions file `exceptions/vulnerability_deadline_exceptions.py`: the base `SEInvalidVulnerabilityDeadlineException` first, then `SEVulnerabilityDeadlineInvalidDoneAt`, `SEVulnerabilityDeadlineInvalidDue`, `SEVulnerabilityDeadlineInvalidKind`, `SEVulnerabilityDeadlineInvalidStatus` and `SEVulnerabilityDeadlineStatusMismatch`.\n\n4. `vulnerability_alert.VulnerabilityAlert(BaseModel)`, frozen, extra forbid.\n- Fields: `advisory: str` (stripped, not empty), `kind: VulnerabilityDeadlineKind`, `status: VulnerabilityDeadlineStatus` (NEAR or PASSED only), `due: datetime` (aware), `raised_at: datetime` (aware).\n- Exceptions file `exceptions/vulnerability_alert_exceptions.py`: the base `SEInvalidVulnerabilityAlertException` first, then `SEVulnerabilityAlertInvalidAdvisory`, `SEVulnerabilityAlertInvalidDue`, `SEVulnerabilityAlertInvalidKind`, `SEVulnerabilityAlertInvalidRaisedAt` and `SEVulnerabilityAlertInvalidStatus`.\n\n5. `vulnerability_case_detail.VulnerabilityCaseDetail(BaseModel)`, frozen, extra forbid.\n- Fields: `case: VulnerabilityCase`, `deadlines: List[VulnerabilityDeadline]` (default empty), `history: List[VulnerabilityCase]` (default empty: every stored version, oldest first), `actions: List[VulnerabilityCaseAction]` (default empty).\n- Rule: a history entry whose `advisory` differs from `case.advisory` raises `SEVulnerabilityCaseDetailHistoryMismatch`.\n- Exceptions file `exceptions/vulnerability_case_detail_exceptions.py`: the base `SEInvalidVulnerabilityCaseDetailException` first, then `SEVulnerabilityCaseDetailHistoryMismatch`, `SEVulnerabilityCaseDetailInvalidActions`, `SEVulnerabilityCaseDetailInvalidCase`, `SEVulnerabilityCaseDetailInvalidDeadlines` and `SEVulnerabilityCaseDetailInvalidHistory`.\n\nFor every field that has a default, `None` becomes that default.",
    "wave": 2
  },
  {
    "id": "K17",
    "title": "Models: vulnerabilities configuration section and conf/app.yaml",
    "agent": "implementer",
    "depends_on": [
      "K03"
    ],
    "files": [
      "backend/devops/src/erp_devops/models/config/vulnerabilities/__init__.py",
      "backend/devops/src/erp_devops/models/config/vulnerabilities/vulnerabilities_config.py",
      "backend/devops/src/erp_devops/models/config/vulnerabilities/exceptions/__init__.py",
      "backend/devops/src/erp_devops/models/config/vulnerabilities/exceptions/vulnerabilities_config_exceptions.py",
      "backend/devops/src/erp_devops/models/devops_configs/devops_config.py",
      "backend/devops/src/erp_devops/models/config/exceptions/__init__.py",
      "backend/devops/src/erp_devops/models/devops_configs/exceptions/devops_config_exceptions.py",
      "backend/devops/conf/app.yaml"
    ],
    "brief": "Implement the `VulnerabilitiesConfig` section and add it to `DevopsConfig` and to `backend/devops/conf/app.yaml`, so that the tests of task K03 pass. Model it on `backend/devops/src/erp_devops/models/budgets_configs/budgets_config.py`.\n\nIn `conf/app.yaml`, write every default out, as AGENT.md 'Layout' asks. The 90-day disclosure delay comes from BR-F25-15. The lead time `alert_lead_h: 12` is a proposed value that the person confirms at plan approval: the model default stays None, as the ticket's assumption says.\n\nAfterwards, run the configuration tests of `backend/devops/tests/conf/`, which check `conf/app.yaml`, and `backend/devops/tests/api/test_openapi.py`. If one fails only because of the new section, report it in `blocked_by`: do not change those tests.\n\nSpecifications:\n- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md.\n- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md, E2.\n- D438 docs/specs/06-decisions/technical/d438-repository-layout.md.\n\nInterface (the tests and the code meet on it): 1. `erp_devops.models.config.vulnerabilities.vulnerabilities_config.VulnerabilitiesConfig(BaseModel)`, `ConfigDict(extra='forbid', validate_default=True, frozen=True)`.\n- ClassVars: `DISCLOSURE_DELAY_D_MIN: ClassVar[int] = 1`, `ALERT_LEAD_H_MIN: ClassVar[int] = 1`, `ALERT_CHECK_INTERVAL_S_MIN: ClassVar[int] = 1`.\n- Fields (an int, never a bool, at least its MIN):\n  - `disclosure_delay_d: int = 90`: the days after the report by which disclosure is due (BR-F25-15).\n  - `alert_lead_h: Optional[int] = None`: how many hours before a deadline the maintainers are alerted. None means only passed deadlines are alerted.\n  - `alert_check_interval_s: int = 300`: how often the alert job checks the deadlines.\n- Exceptions, in `erp_devops.models.config.vulnerabilities.exceptions` (grouped file `vulnerabilities_config_exceptions.py`, base first, re-exported): `SEInvalidVulnerabilitiesConfigException`, `SEVulnerabilitiesConfigInvalidAlertCheckIntervalS`, `SEVulnerabilitiesConfigInvalidAlertLeadH`, `SEVulnerabilitiesConfigInvalidDisclosureDelayD`.\n\n2. `erp_devops.models.config.devops_config.DevopsConfig` gains `vulnerabilities: VulnerabilitiesConfig = Field(default_factory=VulnerabilitiesConfig, ...)`.\n- Its `validate_vulnerabilities` (mode='before') turns None into the default and accepts a mapping or a `VulnerabilitiesConfig`.\n- Any other value raises `SEDevopsConfigInvalidVulnerabilities`, a subclass of `SEInvalidDevopsConfigException`, in `erp_devops.models.config.exceptions` (`devops_config_exceptions.py`, re-exported).\n\n3. `backend/devops/conf/app.yaml` gains a section `vulnerabilities:` with `disclosure_delay_d: 90`, `alert_lead_h: 12` and `alert_check_interval_s: 300`.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/models/config backend/devops/tests/conf -n 2` passes; `uv run ruff check backend/devops` and `uv run ruff format --check` on the edited files pass; `uv run mypy backend/devops/src` passes.",
    "interface": "1. `erp_devops.models.config.vulnerabilities.vulnerabilities_config.VulnerabilitiesConfig(BaseModel)`, `ConfigDict(extra='forbid', validate_default=True, frozen=True)`.\n- ClassVars: `DISCLOSURE_DELAY_D_MIN: ClassVar[int] = 1`, `ALERT_LEAD_H_MIN: ClassVar[int] = 1`, `ALERT_CHECK_INTERVAL_S_MIN: ClassVar[int] = 1`.\n- Fields (an int, never a bool, at least its MIN):\n  - `disclosure_delay_d: int = 90`: the days after the report by which disclosure is due (BR-F25-15).\n  - `alert_lead_h: Optional[int] = None`: how many hours before a deadline the maintainers are alerted. None means only passed deadlines are alerted.\n  - `alert_check_interval_s: int = 300`: how often the alert job checks the deadlines.\n- Exceptions, in `erp_devops.models.config.vulnerabilities.exceptions` (grouped file `vulnerabilities_config_exceptions.py`, base first, re-exported): `SEInvalidVulnerabilitiesConfigException`, `SEVulnerabilitiesConfigInvalidAlertCheckIntervalS`, `SEVulnerabilitiesConfigInvalidAlertLeadH`, `SEVulnerabilitiesConfigInvalidDisclosureDelayD`.\n\n2. `erp_devops.models.config.devops_config.DevopsConfig` gains `vulnerabilities: VulnerabilitiesConfig = Field(default_factory=VulnerabilitiesConfig, ...)`.\n- Its `validate_vulnerabilities` (mode='before') turns None into the default and accepts a mapping or a `VulnerabilitiesConfig`.\n- Any other value raises `SEDevopsConfigInvalidVulnerabilities`, a subclass of `SEInvalidDevopsConfigException`, in `erp_devops.models.config.exceptions` (`devops_config_exceptions.py`, re-exported).\n\n3. `backend/devops/conf/app.yaml` gains a section `vulnerabilities:` with `disclosure_delay_d: 90`, `alert_lead_h: 12` and `alert_check_interval_s: 300`.",
    "wave": 2
  },
  {
    "id": "K18",
    "title": "Models: GitHub advisory state change",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      "backend/devops/src/erp_devops/models/github/advisories/enums.py",
      "backend/devops/src/erp_devops/models/github/advisories/github_advisory_change.py",
      "backend/devops/src/erp_devops/models/github/advisories/exceptions/__init__.py",
      "backend/devops/src/erp_devops/models/github/advisories/exceptions/github_advisory_change_exceptions.py"
    ],
    "brief": "Implement `GithubAdvisoryState` and `GithubAdvisoryChange`, the body that closes or publishes a private security advisory, so that the tests of task K04 pass. Follow the style of `github_advisory.py` next to it and AGENT.md 'Pydantic models' and 'Exceptions'. Keep the existing re-exports of the exceptions package, and add the new ones in sorted order.\n\nSpecifications:\n- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md, E1.\n- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md.\n- BR-F25-12 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md.\n- D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md.\n\nInterface (the tests and the code meet on it): 1. `erp_devops.models.github.advisories.enums` (new `enums.py`): `GithubAdvisoryState(StrEnum)`, @unique, with CLOSED='closed' and PUBLISHED='published'.\n\n2. `erp_devops.models.github.advisories.github_advisory_change.GithubAdvisoryChange(BaseModel)`, `ConfigDict(extra='forbid', frozen=True)`.\n- Field: `state: GithubAdvisoryState`, required. It is one of the values, given as a member or its text, and its validator is mode='before'.\n- Exceptions, in `erp_devops.models.github.advisories.exceptions`: the new grouped file `github_advisory_change_exceptions.py` with `SEInvalidGithubAdvisoryChangeException(Exception)` first, then `SEGithubAdvisoryChangeInvalidState`, both re-exported by the package's `__init__.py` with a sorted `__all__`.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/models/github -n 2` passes; `uv run ruff check backend/devops` and `uv run ruff format --check` on the edited files pass; `uv run mypy backend/devops/src` passes.",
    "interface": "1. `erp_devops.models.github.advisories.enums` (new `enums.py`): `GithubAdvisoryState(StrEnum)`, @unique, with CLOSED='closed' and PUBLISHED='published'.\n\n2. `erp_devops.models.github.advisories.github_advisory_change.GithubAdvisoryChange(BaseModel)`, `ConfigDict(extra='forbid', frozen=True)`.\n- Field: `state: GithubAdvisoryState`, required. It is one of the values, given as a member or its text, and its validator is mode='before'.\n- Exceptions, in `erp_devops.models.github.advisories.exceptions`: the new grouped file `github_advisory_change_exceptions.py` with `SEInvalidGithubAdvisoryChangeException(Exception)` first, then `SEGithubAdvisoryChangeInvalidState`, both re-exported by the package's `__init__.py` with a sorted `__all__`.",
    "wave": 2
  },
  {
    "id": "K27",
    "title": "Front end: vulnerabilities API client and types",
    "agent": "frontend-implementer",
    "depends_on": [
      "K14"
    ],
    "files": [
      "frontend/devops/src/api/vulnerabilitiesClient.ts",
      "frontend/devops/src/api/types/vulnerabilities.ts"
    ],
    "brief": "Implement the vulnerabilities API client and its types in the devops console, so that `tests/api/vulnerabilitiesClient.test.ts` of task K14 passes. Model it on `frontend/devops/src/api/triages/triagesClient.ts` and `src/api/types/triages.ts`: the same retry, the same `toApiError`, and the same way of sending the role headers the console already sends.\n\nThe client computes nothing: it maps the wire to camelCase. Deadlines and their statuses come from the service.\n\nSpecifications:\n- S-F25-22 docs/specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md.\n- S-F25-L12 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l12-vulnerability-cases.md.\n- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md: 'retried first'.\n- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md.\n\nInterface (the tests and the code meet on it): Front end `frontend/devops`, the closed DevOps console.\n\n**Wire API of the devops service** (snake_case JSON; errors are problem+json: 403 for a role not allowed, 404 for an unknown advisory, 409 for a refused transition, 422 for an invalid body, 502 or 503 when GitHub fails):\n- `GET /v1/vulnerability-cases?view&state&severity&exploited&cursor&limit`:\n  - `view` is 'all', 'open' or 'recently-changed', and `limit` is 50 at most;\n  - answers `{items: [{advisory, state, severity|null, exploited, notification_due|null, notification_sent_at|null, fix|null, disclosed_at|null, changed_at, attention}], next_cursor|null, total, facets: {state: {...}, severity: {...}, exploited: {'true': n, 'false': n}, disclosed_month: {'YYYY-MM': n}}}`.\n- `POST /v1/vulnerability-cases` with `{advisory, reported_at}`: answers 201 with the detail.\n- `GET /v1/vulnerability-cases/{advisory}` answers the detail: `{case: {advisory, state, severity|null, exploited, reported_at, confirmed_at, exploited_at, closed_at, closure_reason, fix, fix_released_at, failing_test, early_warning_sent_at, notification_sent_at, final_report_sent_at, disclosed_at, changed_at, changed_by|null}, deadlines: [{kind, due, done_at|null, status}], history: [case, ...], actions: [action, ...]}`.\n- `PATCH /v1/vulnerability-cases/{advisory}` with `{severity, exploited}`.\n- `POST /v1/vulnerability-cases/{advisory}/confirm` with `{severity, exploited}`.\n- `POST .../close` with `{reason}`.\n- `POST .../reports/{early-warning|notification|final-report}`.\n- `POST .../fix` with `{release, released_at, failing_test}`.\n- `POST .../disclose`.\n- Each change answers the detail.\n\n**Values:**\n- state: 'reported', 'confirmed', 'closed', 'fixed', 'disclosed';\n- severity: 'critical', 'high', 'medium', 'low';\n- deadline kind: 'early-warning', 'notification', 'final-report', 'disclosure';\n- deadline status: 'pending', 'near', 'passed', 'done';\n- actions: 'assess', 'confirm', 'close', 'send-early-warning', 'send-notification', 'send-final-report', 'fix', 'disclose'.\n\n**1. `src/api/types/vulnerabilities.ts`** exports:\n- The string unions `VulnerabilityCaseState`, `VulnerabilitySeverity`, `VulnerabilityDeadlineKind`, `VulnerabilityDeadlineStatus`, `VulnerabilityReportKind` ('early-warning' | 'notification' | 'final-report'), `VulnerabilityCaseAction` and `VulnerabilityCaseView` ('all' | 'open' | 'recently-changed').\n- `interface VulnerabilityCase`, the camelCase fields of `case`: `advisory`, `state`, `severity: VulnerabilitySeverity | null`, `exploited: boolean`, `reportedAt: string`, `confirmedAt`, `exploitedAt`, `closedAt`, `closureReason`, `fix`, `fixReleasedAt`, `failingTest`, `earlyWarningSentAt`, `notificationSentAt`, `finalReportSentAt` and `disclosedAt` (each `string | null`), `changedAt: string`, `changedBy: string | null`.\n- `interface VulnerabilityDeadline { kind; due: string; doneAt: string | null; status }`.\n- `interface VulnerabilityCaseDetail { case: VulnerabilityCase; deadlines: VulnerabilityDeadline[]; history: VulnerabilityCase[]; actions: VulnerabilityCaseAction[] }`.\n- `interface VulnerabilityCaseRow { advisory; state; severity: ... | null; exploited: boolean; notificationDue: string | null; notificationSentAt: string | null; fix: string | null; disclosedAt: string | null; changedAt: string; attention: boolean }`.\n- `interface VulnerabilityCasePage { items: VulnerabilityCaseRow[]; total: number; facets: Record<string, Record<string, number>>; nextCursor: string | null }`.\n- `interface VulnerabilityCaseQuery { view?; state?; severity?; exploited?: boolean; cursor?: string; limit?: number }`.\n- `interface VulnerabilityAssessment { severity: VulnerabilitySeverity; exploited: boolean }`.\n- `interface VulnerabilityFix { release: string; releasedAt: string; failingTest: string }`.\n- `interface VulnerabilitiesClientOptions { baseUrl?: string; fetch?: typeof fetch }`.\n- The snake_case wire types.\n\n**2. `src/api/vulnerabilitiesClient.ts`** exports `interface VulnerabilitiesClient` and `function createVulnerabilitiesClient(options?: VulnerabilitiesClientOptions): VulnerabilitiesClient`.\n- The client's methods:\n  - `listCases(query: VulnerabilityCaseQuery): Promise<VulnerabilityCasePage>` sends limit 50 by default.\n  - `getCase(advisory: string): Promise<VulnerabilityCaseDetail>`.\n  - `openCase(advisory: string, reportedAt: string): Promise<VulnerabilityCaseDetail>`.\n  - `assess(advisory: string, assessment: VulnerabilityAssessment)`, `confirm(advisory: string, assessment: VulnerabilityAssessment)`, `close(advisory: string, reason: string)`, `sendReport(advisory: string, kind: VulnerabilityReportKind)`, `fix(advisory: string, fix: VulnerabilityFix)` and `disclose(advisory: string)`, each returning `Promise<VulnerabilityCaseDetail>`.\n- It retries once on a network failure or a 5xx, never on a 4xx, then rejects with `toApiError` of `@simpleerp/api-client`, as `src/api/triagesClient.ts` does. Advisories are encoded with `encodeURIComponent`.\n\n**3. `src/stores/vulnerabilityCaseList.ts`** exports `useVulnerabilityCaseListStore = defineStore('vulnerabilityCaseList', ...)`.\n- State: `client: VulnerabilitiesClient | null`, `rows: VulnerabilityCaseRow[]`, `total: number`, `facets`, `nextCursor: string | null`, `view: VulnerabilityCaseView` (default 'all'), `filters: { state?; severity?; exploited?: boolean }`, `status: 'idle' | 'loading' | 'ready' | 'error'`, `selected: string[]`.\n- Actions: `init(client)`, `load(): Promise<void>` (the first page), `loadMore(): Promise<void>`, `setView(view)`, `setFilter(name: 'state' | 'severity' | 'exploited', value)`, `clearFilters()`, `toggleSelected(advisory)`, and `newThisMonth(now: Date): number`, which reads `facets.disclosed_month` for the month of `now`.\n- It builds `createVulnerabilitiesClient()` when `init` was not called.\n\n**4. `src/stores/vulnerabilityCase.ts`** exports `useVulnerabilityCaseStore = defineStore('vulnerabilityCase', ...)`.\n- State: `client`, `detail: VulnerabilityCaseDetail | null`, `status: 'idle' | 'loading' | 'ready' | 'notFound' | 'error'`, `saving: boolean`, `actionError: unknown | null`.\n- Actions: `init(client)`, `load(advisory)`, `assess(assessment)`, `confirm(assessment)`, `close(reason)`, `sendReport(kind)`, `fix(fix)` and `disclose()`.\n- Each acts on `detail.case.advisory` and replaces `detail` with the answer. On failure it sets `actionError` and leaves `detail` unchanged, so what was typed stays on the screen.\n\n**5. Routes** go in `src/views/lists/listRoutes.ts`, never in `src/router/routes.ts`:\n- `{ path: '/vulnerability-cases', name: 'vulnerability-cases', component: VulnerabilityCasesListView, meta: { titleKey: 'vulnerabilities.list.title', roles: ['maintainer', 'hosting_engineer'] } }`;\n- `{ path: '/vulnerability-cases/:advisory', name: 'vulnerability-case', component: VulnerabilityCaseView, meta: { titleKey: 'vulnerabilities.case.title', roles: ['maintainer', 'hosting_engineer'] } }`.\n- The views are lazily imported from `src/views/lists/VulnerabilityCasesListView.vue` and `src/views/vulnerabilities/VulnerabilityCaseView.vue`.\n\n**6. Landmarks.**\n- The list, as on S-F25-L11:\n  - `region` 'KPI strip' and `region` 'Facets', each `aria-busy='true'` while loading;\n  - a `table` that is `aria-busy` while loading, with column headers from `vulnerabilities.list.column.*`;\n  - a `status` holding `vulnerabilities.list.resultCount`;\n  - a link 'vulnerabilities.list.open' on each row;\n  - facet checkboxes labelled with the value text and its count;\n  - chips with a remove button;\n  - a bulk bar when rows are selected, with the button 'vulnerabilities.list.export' (a CSV of the selected rows, made in the browser);\n  - the button 'vulnerabilities.list.new' for a maintainer only;\n  - the error state with 'vulnerabilities.list.retry'.\n- The case view:\n  - `h1` 'vulnerabilities.case.title';\n  - the severity and exploited fields;\n  - a `region` named 'vulnerabilities.case.deadlines', with one row per deadline: its label, 'vulnerabilities.case.due', 'vulnerabilities.case.sent' when done, and its status text. A row that is near or passed is styled as danger and carries the text 'vulnerabilities.case.status.near' or '...passed';\n  - the fix row;\n  - a state badge with 'vulnerabilities.state.<state>';\n  - the history as a timeline under 'vulnerabilities.case.history';\n  - buttons named with 'vulnerabilities.case.action.*', shown when the detail's `actions` hold them, and disabled for a hosting engineer, who also sees 'vulnerabilities.case.readOnly';\n  - offline: the existing `OfflineBanner` (`src/components/states/`, through `useConnection`) shows, and every button is disabled;\n  - loading: the frame and title at once, `PlaceholderRows` that are `aria-busy`, and `LoadProgress` after 1 s;\n  - the empty state 'vulnerabilities.case.empty' for a 404.\n\n**7. Locale files** `src/locales/en/vulnerabilities.json` and `src/locales/fr/vulnerabilities.json` hold the same keys, under one top key `vulnerabilities`:\n- `list.title`, `list.view.all`, `list.view.open`, `list.view.recentlyChanged`;\n- `list.column.advisory`, `.state`, `.notification`, `.fix`, `.disclosed`, `.severity`, `.exploited`;\n- `list.kpi.count`, `list.kpi.newThisMonth`;\n- `list.facet.state`, `.severity`, `.exploited`;\n- `list.resultCount` ('{count} of {total} results'), `list.noResult` ('Nothing matches these filters'), `list.clearFilters`, `list.empty`, `list.new`, `list.export`, `list.error`, `list.retry`, `list.open` ('Open');\n- `state.reported`, `.confirmed`, `.closed`, `.fixed`, `.disclosed`;\n- `severity.critical`, `.high`, `.medium`, `.low`;\n- `exploited.yes`, `exploited.no`;\n- `case.title` ('Vulnerability case (private)'), `case.severity`, `case.exploited`, `case.deadlines`;\n- `case.deadline.earlyWarning`, `.notification`, `.finalReport`, `.disclosure`;\n- `case.due` ('due {date}'), `case.sent` ('sent {date}');\n- `case.status.pending`, `.near`, `.passed`, `.done`;\n- `case.fix`, `case.fixReleased` ('{release} released {date}'), `case.release`, `case.releasedAt`, `case.failingTest`, `case.closureReason`;\n- `case.action.assess`, `.confirm`, `.close`, `.sendEarlyWarning`, `.sendNotification`, `.sendFinalReport`, `.fix`, `.disclose` ('Publish advisory');\n- `case.afterFix` ('(after the fix)'), `case.history`, `case.readOnly`, `case.empty`, `case.loading`, `case.error`, `case.refused`.",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/api/vulnerabilitiesClient.test.ts` passes; `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass.",
    "interface": "Front end `frontend/devops`, the closed DevOps console.\n\n**Wire API of the devops service** (snake_case JSON; errors are problem+json: 403 for a role not allowed, 404 for an unknown advisory, 409 for a refused transition, 422 for an invalid body, 502 or 503 when GitHub fails):\n- `GET /v1/vulnerability-cases?view&state&severity&exploited&cursor&limit`:\n  - `view` is 'all', 'open' or 'recently-changed', and `limit` is 50 at most;\n  - answers `{items: [{advisory, state, severity|null, exploited, notification_due|null, notification_sent_at|null, fix|null, disclosed_at|null, changed_at, attention}], next_cursor|null, total, facets: {state: {...}, severity: {...}, exploited: {'true': n, 'false': n}, disclosed_month: {'YYYY-MM': n}}}`.\n- `POST /v1/vulnerability-cases` with `{advisory, reported_at}`: answers 201 with the detail.\n- `GET /v1/vulnerability-cases/{advisory}` answers the detail: `{case: {advisory, state, severity|null, exploited, reported_at, confirmed_at, exploited_at, closed_at, closure_reason, fix, fix_released_at, failing_test, early_warning_sent_at, notification_sent_at, final_report_sent_at, disclosed_at, changed_at, changed_by|null}, deadlines: [{kind, due, done_at|null, status}], history: [case, ...], actions: [action, ...]}`.\n- `PATCH /v1/vulnerability-cases/{advisory}` with `{severity, exploited}`.\n- `POST /v1/vulnerability-cases/{advisory}/confirm` with `{severity, exploited}`.\n- `POST .../close` with `{reason}`.\n- `POST .../reports/{early-warning|notification|final-report}`.\n- `POST .../fix` with `{release, released_at, failing_test}`.\n- `POST .../disclose`.\n- Each change answers the detail.\n\n**Values:**\n- state: 'reported', 'confirmed', 'closed', 'fixed', 'disclosed';\n- severity: 'critical', 'high', 'medium', 'low';\n- deadline kind: 'early-warning', 'notification', 'final-report', 'disclosure';\n- deadline status: 'pending', 'near', 'passed', 'done';\n- actions: 'assess', 'confirm', 'close', 'send-early-warning', 'send-notification', 'send-final-report', 'fix', 'disclose'.\n\n**1. `src/api/types/vulnerabilities.ts`** exports:\n- The string unions `VulnerabilityCaseState`, `VulnerabilitySeverity`, `VulnerabilityDeadlineKind`, `VulnerabilityDeadlineStatus`, `VulnerabilityReportKind` ('early-warning' | 'notification' | 'final-report'), `VulnerabilityCaseAction` and `VulnerabilityCaseView` ('all' | 'open' | 'recently-changed').\n- `interface VulnerabilityCase`, the camelCase fields of `case`: `advisory`, `state`, `severity: VulnerabilitySeverity | null`, `exploited: boolean`, `reportedAt: string`, `confirmedAt`, `exploitedAt`, `closedAt`, `closureReason`, `fix`, `fixReleasedAt`, `failingTest`, `earlyWarningSentAt`, `notificationSentAt`, `finalReportSentAt` and `disclosedAt` (each `string | null`), `changedAt: string`, `changedBy: string | null`.\n- `interface VulnerabilityDeadline { kind; due: string; doneAt: string | null; status }`.\n- `interface VulnerabilityCaseDetail { case: VulnerabilityCase; deadlines: VulnerabilityDeadline[]; history: VulnerabilityCase[]; actions: VulnerabilityCaseAction[] }`.\n- `interface VulnerabilityCaseRow { advisory; state; severity: ... | null; exploited: boolean; notificationDue: string | null; notificationSentAt: string | null; fix: string | null; disclosedAt: string | null; changedAt: string; attention: boolean }`.\n- `interface VulnerabilityCasePage { items: VulnerabilityCaseRow[]; total: number; facets: Record<string, Record<string, number>>; nextCursor: string | null }`.\n- `interface VulnerabilityCaseQuery { view?; state?; severity?; exploited?: boolean; cursor?: string; limit?: number }`.\n- `interface VulnerabilityAssessment { severity: VulnerabilitySeverity; exploited: boolean }`.\n- `interface VulnerabilityFix { release: string; releasedAt: string; failingTest: string }`.\n- `interface VulnerabilitiesClientOptions { baseUrl?: string; fetch?: typeof fetch }`.\n- The snake_case wire types.\n\n**2. `src/api/vulnerabilitiesClient.ts`** exports `interface VulnerabilitiesClient` and `function createVulnerabilitiesClient(options?: VulnerabilitiesClientOptions): VulnerabilitiesClient`.\n- The client's methods:\n  - `listCases(query: VulnerabilityCaseQuery): Promise<VulnerabilityCasePage>` sends limit 50 by default.\n  - `getCase(advisory: string): Promise<VulnerabilityCaseDetail>`.\n  - `openCase(advisory: string, reportedAt: string): Promise<VulnerabilityCaseDetail>`.\n  - `assess(advisory: string, assessment: VulnerabilityAssessment)`, `confirm(advisory: string, assessment: VulnerabilityAssessment)`, `close(advisory: string, reason: string)`, `sendReport(advisory: string, kind: VulnerabilityReportKind)`, `fix(advisory: string, fix: VulnerabilityFix)` and `disclose(advisory: string)`, each returning `Promise<VulnerabilityCaseDetail>`.\n- It retries once on a network failure or a 5xx, never on a 4xx, then rejects with `toApiError` of `@simpleerp/api-client`, as `src/api/triagesClient.ts` does. Advisories are encoded with `encodeURIComponent`.\n\n**3. `src/stores/vulnerabilityCaseList.ts`** exports `useVulnerabilityCaseListStore = defineStore('vulnerabilityCaseList', ...)`.\n- State: `client: VulnerabilitiesClient | null`, `rows: VulnerabilityCaseRow[]`, `total: number`, `facets`, `nextCursor: string | null`, `view: VulnerabilityCaseView` (default 'all'), `filters: { state?; severity?; exploited?: boolean }`, `status: 'idle' | 'loading' | 'ready' | 'error'`, `selected: string[]`.\n- Actions: `init(client)`, `load(): Promise<void>` (the first page), `loadMore(): Promise<void>`, `setView(view)`, `setFilter(name: 'state' | 'severity' | 'exploited', value)`, `clearFilters()`, `toggleSelected(advisory)`, and `newThisMonth(now: Date): number`, which reads `facets.disclosed_month` for the month of `now`.\n- It builds `createVulnerabilitiesClient()` when `init` was not called.\n\n**4. `src/stores/vulnerabilityCase.ts`** exports `useVulnerabilityCaseStore = defineStore('vulnerabilityCase', ...)`.\n- State: `client`, `detail: VulnerabilityCaseDetail | null`, `status: 'idle' | 'loading' | 'ready' | 'notFound' | 'error'`, `saving: boolean`, `actionError: unknown | null`.\n- Actions: `init(client)`, `load(advisory)`, `assess(assessment)`, `confirm(assessment)`, `close(reason)`, `sendReport(kind)`, `fix(fix)` and `disclose()`.\n- Each acts on `detail.case.advisory` and replaces `detail` with the answer. On failure it sets `actionError` and leaves `detail` unchanged, so what was typed stays on the screen.\n\n**5. Routes** go in `src/views/lists/listRoutes.ts`, never in `src/router/routes.ts`:\n- `{ path: '/vulnerability-cases', name: 'vulnerability-cases', component: VulnerabilityCasesListView, meta: { titleKey: 'vulnerabilities.list.title', roles: ['maintainer', 'hosting_engineer'] } }`;\n- `{ path: '/vulnerability-cases/:advisory', name: 'vulnerability-case', component: VulnerabilityCaseView, meta: { titleKey: 'vulnerabilities.case.title', roles: ['maintainer', 'hosting_engineer'] } }`.\n- The views are lazily imported from `src/views/lists/VulnerabilityCasesListView.vue` and `src/views/vulnerabilities/VulnerabilityCaseView.vue`.\n\n**6. Landmarks.**\n- The list, as on S-F25-L11:\n  - `region` 'KPI strip' and `region` 'Facets', each `aria-busy='true'` while loading;\n  - a `table` that is `aria-busy` while loading, with column headers from `vulnerabilities.list.column.*`;\n  - a `status` holding `vulnerabilities.list.resultCount`;\n  - a link 'vulnerabilities.list.open' on each row;\n  - facet checkboxes labelled with the value text and its count;\n  - chips with a remove button;\n  - a bulk bar when rows are selected, with the button 'vulnerabilities.list.export' (a CSV of the selected rows, made in the browser);\n  - the button 'vulnerabilities.list.new' for a maintainer only;\n  - the error state with 'vulnerabilities.list.retry'.\n- The case view:\n  - `h1` 'vulnerabilities.case.title';\n  - the severity and exploited fields;\n  - a `region` named 'vulnerabilities.case.deadlines', with one row per deadline: its label, 'vulnerabilities.case.due', 'vulnerabilities.case.sent' when done, and its status text. A row that is near or passed is styled as danger and carries the text 'vulnerabilities.case.status.near' or '...passed';\n  - the fix row;\n  - a state badge with 'vulnerabilities.state.<state>';\n  - the history as a timeline under 'vulnerabilities.case.history';\n  - buttons named with 'vulnerabilities.case.action.*', shown when the detail's `actions` hold them, and disabled for a hosting engineer, who also sees 'vulnerabilities.case.readOnly';\n  - offline: the existing `OfflineBanner` (`src/components/states/`, through `useConnection`) shows, and every button is disabled;\n  - loading: the frame and title at once, `PlaceholderRows` that are `aria-busy`, and `LoadProgress` after 1 s;\n  - the empty state 'vulnerabilities.case.empty' for a 404.\n\n**7. Locale files** `src/locales/en/vulnerabilities.json` and `src/locales/fr/vulnerabilities.json` hold the same keys, under one top key `vulnerabilities`:\n- `list.title`, `list.view.all`, `list.view.open`, `list.view.recentlyChanged`;\n- `list.column.advisory`, `.state`, `.notification`, `.fix`, `.disclosed`, `.severity`, `.exploited`;\n- `list.kpi.count`, `list.kpi.newThisMonth`;\n- `list.facet.state`, `.severity`, `.exploited`;\n- `list.resultCount` ('{count} of {total} results'), `list.noResult` ('Nothing matches these filters'), `list.clearFilters`, `list.empty`, `list.new`, `list.export`, `list.error`, `list.retry`, `list.open` ('Open');\n- `state.reported`, `.confirmed`, `.closed`, `.fixed`, `.disclosed`;\n- `severity.critical`, `.high`, `.medium`, `.low`;\n- `exploited.yes`, `exploited.no`;\n- `case.title` ('Vulnerability case (private)'), `case.severity`, `case.exploited`, `case.deadlines`;\n- `case.deadline.earlyWarning`, `.notification`, `.finalReport`, `.disclosure`;\n- `case.due` ('due {date}'), `case.sent` ('sent {date}');\n- `case.status.pending`, `.near`, `.passed`, `.done`;\n- `case.fix`, `case.fixReleased` ('{release} released {date}'), `case.release`, `case.releasedAt`, `case.failingTest`, `case.closureReason`;\n- `case.action.assess`, `.confirm`, `.close`, `.sendEarlyWarning`, `.sendNotification`, `.sendFinalReport`, `.fix`, `.disclose` ('Publish advisory');\n- `case.afterFix` ('(after the fix)'), `case.history`, `case.readOnly`, `case.empty`, `case.loading`, `case.error`, `case.refused`.",
    "wave": 2
  },
  {
    "id": "K28",
    "title": "Front end: locale strings of the vulnerability screens",
    "agent": "frontend-implementer",
    "depends_on": [
      "K13"
    ],
    "files": [
      "frontend/devops/src/locales/en/vulnerabilities.json",
      "frontend/devops/src/locales/fr/vulnerabilities.json"
    ],
    "brief": "Write the English and French catalogues of the two vulnerability screens, with exactly the keys of the interface, the same keys in both files, under the one top key `vulnerabilities`. They are loaded automatically by `src/i18n/createDevopsI18n.ts`, which globs `../locales/*/*.json`, and by `e2e/fixtures/texts.ts`.\n\nUse the texts the screen pages give: 'Vulnerability case (private)', 'Publish advisory', '(after the fix)', 'Nothing matches these filters', and the state names. Write plain British English, with no em dash, and proper French. `tests/locales/catalogues.test.ts` must still pass.\n\nSpecifications:\n- S-F25-22 docs/specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md.\n- S-F25-L12 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l12-vulnerability-cases.md.\n- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md.\n\nInterface (the tests and the code meet on it): Front end `frontend/devops`, the closed DevOps console.\n\n**Wire API of the devops service** (snake_case JSON; errors are problem+json: 403 for a role not allowed, 404 for an unknown advisory, 409 for a refused transition, 422 for an invalid body, 502 or 503 when GitHub fails):\n- `GET /v1/vulnerability-cases?view&state&severity&exploited&cursor&limit`:\n  - `view` is 'all', 'open' or 'recently-changed', and `limit` is 50 at most;\n  - answers `{items: [{advisory, state, severity|null, exploited, notification_due|null, notification_sent_at|null, fix|null, disclosed_at|null, changed_at, attention}], next_cursor|null, total, facets: {state: {...}, severity: {...}, exploited: {'true': n, 'false': n}, disclosed_month: {'YYYY-MM': n}}}`.\n- `POST /v1/vulnerability-cases` with `{advisory, reported_at}`: answers 201 with the detail.\n- `GET /v1/vulnerability-cases/{advisory}` answers the detail: `{case: {advisory, state, severity|null, exploited, reported_at, confirmed_at, exploited_at, closed_at, closure_reason, fix, fix_released_at, failing_test, early_warning_sent_at, notification_sent_at, final_report_sent_at, disclosed_at, changed_at, changed_by|null}, deadlines: [{kind, due, done_at|null, status}], history: [case, ...], actions: [action, ...]}`.\n- `PATCH /v1/vulnerability-cases/{advisory}` with `{severity, exploited}`.\n- `POST /v1/vulnerability-cases/{advisory}/confirm` with `{severity, exploited}`.\n- `POST .../close` with `{reason}`.\n- `POST .../reports/{early-warning|notification|final-report}`.\n- `POST .../fix` with `{release, released_at, failing_test}`.\n- `POST .../disclose`.\n- Each change answers the detail.\n\n**Values:**\n- state: 'reported', 'confirmed', 'closed', 'fixed', 'disclosed';\n- severity: 'critical', 'high', 'medium', 'low';\n- deadline kind: 'early-warning', 'notification', 'final-report', 'disclosure';\n- deadline status: 'pending', 'near', 'passed', 'done';\n- actions: 'assess', 'confirm', 'close', 'send-early-warning', 'send-notification', 'send-final-report', 'fix', 'disclose'.\n\n**1. `src/api/types/vulnerabilities.ts`** exports:\n- The string unions `VulnerabilityCaseState`, `VulnerabilitySeverity`, `VulnerabilityDeadlineKind`, `VulnerabilityDeadlineStatus`, `VulnerabilityReportKind` ('early-warning' | 'notification' | 'final-report'), `VulnerabilityCaseAction` and `VulnerabilityCaseView` ('all' | 'open' | 'recently-changed').\n- `interface VulnerabilityCase`, the camelCase fields of `case`: `advisory`, `state`, `severity: VulnerabilitySeverity | null`, `exploited: boolean`, `reportedAt: string`, `confirmedAt`, `exploitedAt`, `closedAt`, `closureReason`, `fix`, `fixReleasedAt`, `failingTest`, `earlyWarningSentAt`, `notificationSentAt`, `finalReportSentAt` and `disclosedAt` (each `string | null`), `changedAt: string`, `changedBy: string | null`.\n- `interface VulnerabilityDeadline { kind; due: string; doneAt: string | null; status }`.\n- `interface VulnerabilityCaseDetail { case: VulnerabilityCase; deadlines: VulnerabilityDeadline[]; history: VulnerabilityCase[]; actions: VulnerabilityCaseAction[] }`.\n- `interface VulnerabilityCaseRow { advisory; state; severity: ... | null; exploited: boolean; notificationDue: string | null; notificationSentAt: string | null; fix: string | null; disclosedAt: string | null; changedAt: string; attention: boolean }`.\n- `interface VulnerabilityCasePage { items: VulnerabilityCaseRow[]; total: number; facets: Record<string, Record<string, number>>; nextCursor: string | null }`.\n- `interface VulnerabilityCaseQuery { view?; state?; severity?; exploited?: boolean; cursor?: string; limit?: number }`.\n- `interface VulnerabilityAssessment { severity: VulnerabilitySeverity; exploited: boolean }`.\n- `interface VulnerabilityFix { release: string; releasedAt: string; failingTest: string }`.\n- `interface VulnerabilitiesClientOptions { baseUrl?: string; fetch?: typeof fetch }`.\n- The snake_case wire types.\n\n**2. `src/api/vulnerabilitiesClient.ts`** exports `interface VulnerabilitiesClient` and `function createVulnerabilitiesClient(options?: VulnerabilitiesClientOptions): VulnerabilitiesClient`.\n- The client's methods:\n  - `listCases(query: VulnerabilityCaseQuery): Promise<VulnerabilityCasePage>` sends limit 50 by default.\n  - `getCase(advisory: string): Promise<VulnerabilityCaseDetail>`.\n  - `openCase(advisory: string, reportedAt: string): Promise<VulnerabilityCaseDetail>`.\n  - `assess(advisory: string, assessment: VulnerabilityAssessment)`, `confirm(advisory: string, assessment: VulnerabilityAssessment)`, `close(advisory: string, reason: string)`, `sendReport(advisory: string, kind: VulnerabilityReportKind)`, `fix(advisory: string, fix: VulnerabilityFix)` and `disclose(advisory: string)`, each returning `Promise<VulnerabilityCaseDetail>`.\n- It retries once on a network failure or a 5xx, never on a 4xx, then rejects with `toApiError` of `@simpleerp/api-client`, as `src/api/triagesClient.ts` does. Advisories are encoded with `encodeURIComponent`.\n\n**3. `src/stores/vulnerabilityCaseList.ts`** exports `useVulnerabilityCaseListStore = defineStore('vulnerabilityCaseList', ...)`.\n- State: `client: VulnerabilitiesClient | null`, `rows: VulnerabilityCaseRow[]`, `total: number`, `facets`, `nextCursor: string | null`, `view: VulnerabilityCaseView` (default 'all'), `filters: { state?; severity?; exploited?: boolean }`, `status: 'idle' | 'loading' | 'ready' | 'error'`, `selected: string[]`.\n- Actions: `init(client)`, `load(): Promise<void>` (the first page), `loadMore(): Promise<void>`, `setView(view)`, `setFilter(name: 'state' | 'severity' | 'exploited', value)`, `clearFilters()`, `toggleSelected(advisory)`, and `newThisMonth(now: Date): number`, which reads `facets.disclosed_month` for the month of `now`.\n- It builds `createVulnerabilitiesClient()` when `init` was not called.\n\n**4. `src/stores/vulnerabilityCase.ts`** exports `useVulnerabilityCaseStore = defineStore('vulnerabilityCase', ...)`.\n- State: `client`, `detail: VulnerabilityCaseDetail | null`, `status: 'idle' | 'loading' | 'ready' | 'notFound' | 'error'`, `saving: boolean`, `actionError: unknown | null`.\n- Actions: `init(client)`, `load(advisory)`, `assess(assessment)`, `confirm(assessment)`, `close(reason)`, `sendReport(kind)`, `fix(fix)` and `disclose()`.\n- Each acts on `detail.case.advisory` and replaces `detail` with the answer. On failure it sets `actionError` and leaves `detail` unchanged, so what was typed stays on the screen.\n\n**5. Routes** go in `src/views/lists/listRoutes.ts`, never in `src/router/routes.ts`:\n- `{ path: '/vulnerability-cases', name: 'vulnerability-cases', component: VulnerabilityCasesListView, meta: { titleKey: 'vulnerabilities.list.title', roles: ['maintainer', 'hosting_engineer'] } }`;\n- `{ path: '/vulnerability-cases/:advisory', name: 'vulnerability-case', component: VulnerabilityCaseView, meta: { titleKey: 'vulnerabilities.case.title', roles: ['maintainer', 'hosting_engineer'] } }`.\n- The views are lazily imported from `src/views/lists/VulnerabilityCasesListView.vue` and `src/views/vulnerabilities/VulnerabilityCaseView.vue`.\n\n**6. Landmarks.**\n- The list, as on S-F25-L11:\n  - `region` 'KPI strip' and `region` 'Facets', each `aria-busy='true'` while loading;\n  - a `table` that is `aria-busy` while loading, with column headers from `vulnerabilities.list.column.*`;\n  - a `status` holding `vulnerabilities.list.resultCount`;\n  - a link 'vulnerabilities.list.open' on each row;\n  - facet checkboxes labelled with the value text and its count;\n  - chips with a remove button;\n  - a bulk bar when rows are selected, with the button 'vulnerabilities.list.export' (a CSV of the selected rows, made in the browser);\n  - the button 'vulnerabilities.list.new' for a maintainer only;\n  - the error state with 'vulnerabilities.list.retry'.\n- The case view:\n  - `h1` 'vulnerabilities.case.title';\n  - the severity and exploited fields;\n  - a `region` named 'vulnerabilities.case.deadlines', with one row per deadline: its label, 'vulnerabilities.case.due', 'vulnerabilities.case.sent' when done, and its status text. A row that is near or passed is styled as danger and carries the text 'vulnerabilities.case.status.near' or '...passed';\n  - the fix row;\n  - a state badge with 'vulnerabilities.state.<state>';\n  - the history as a timeline under 'vulnerabilities.case.history';\n  - buttons named with 'vulnerabilities.case.action.*', shown when the detail's `actions` hold them, and disabled for a hosting engineer, who also sees 'vulnerabilities.case.readOnly';\n  - offline: the existing `OfflineBanner` (`src/components/states/`, through `useConnection`) shows, and every button is disabled;\n  - loading: the frame and title at once, `PlaceholderRows` that are `aria-busy`, and `LoadProgress` after 1 s;\n  - the empty state 'vulnerabilities.case.empty' for a 404.\n\n**7. Locale files** `src/locales/en/vulnerabilities.json` and `src/locales/fr/vulnerabilities.json` hold the same keys, under one top key `vulnerabilities`:\n- `list.title`, `list.view.all`, `list.view.open`, `list.view.recentlyChanged`;\n- `list.column.advisory`, `.state`, `.notification`, `.fix`, `.disclosed`, `.severity`, `.exploited`;\n- `list.kpi.count`, `list.kpi.newThisMonth`;\n- `list.facet.state`, `.severity`, `.exploited`;\n- `list.resultCount` ('{count} of {total} results'), `list.noResult` ('Nothing matches these filters'), `list.clearFilters`, `list.empty`, `list.new`, `list.export`, `list.error`, `list.retry`, `list.open` ('Open');\n- `state.reported`, `.confirmed`, `.closed`, `.fixed`, `.disclosed`;\n- `severity.critical`, `.high`, `.medium`, `.low`;\n- `exploited.yes`, `exploited.no`;\n- `case.title` ('Vulnerability case (private)'), `case.severity`, `case.exploited`, `case.deadlines`;\n- `case.deadline.earlyWarning`, `.notification`, `.finalReport`, `.disclosure`;\n- `case.due` ('due {date}'), `case.sent` ('sent {date}');\n- `case.status.pending`, `.near`, `.passed`, `.done`;\n- `case.fix`, `case.fixReleased` ('{release} released {date}'), `case.release`, `case.releasedAt`, `case.failingTest`, `case.closureReason`;\n- `case.action.assess`, `.confirm`, `.close`, `.sendEarlyWarning`, `.sendNotification`, `.sendFinalReport`, `.fix`, `.disclose` ('Publish advisory');\n- `case.afterFix` ('(after the fix)'), `case.history`, `case.readOnly`, `case.empty`, `case.loading`, `case.error`, `case.refused`.",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/locales` passes; every key the interface lists exists in both files (a `node -e` check over the two JSON files prints nothing missing); `pnpm --filter ./frontend/devops run lint` passes.",
    "interface": "Front end `frontend/devops`, the closed DevOps console.\n\n**Wire API of the devops service** (snake_case JSON; errors are problem+json: 403 for a role not allowed, 404 for an unknown advisory, 409 for a refused transition, 422 for an invalid body, 502 or 503 when GitHub fails):\n- `GET /v1/vulnerability-cases?view&state&severity&exploited&cursor&limit`:\n  - `view` is 'all', 'open' or 'recently-changed', and `limit` is 50 at most;\n  - answers `{items: [{advisory, state, severity|null, exploited, notification_due|null, notification_sent_at|null, fix|null, disclosed_at|null, changed_at, attention}], next_cursor|null, total, facets: {state: {...}, severity: {...}, exploited: {'true': n, 'false': n}, disclosed_month: {'YYYY-MM': n}}}`.\n- `POST /v1/vulnerability-cases` with `{advisory, reported_at}`: answers 201 with the detail.\n- `GET /v1/vulnerability-cases/{advisory}` answers the detail: `{case: {advisory, state, severity|null, exploited, reported_at, confirmed_at, exploited_at, closed_at, closure_reason, fix, fix_released_at, failing_test, early_warning_sent_at, notification_sent_at, final_report_sent_at, disclosed_at, changed_at, changed_by|null}, deadlines: [{kind, due, done_at|null, status}], history: [case, ...], actions: [action, ...]}`.\n- `PATCH /v1/vulnerability-cases/{advisory}` with `{severity, exploited}`.\n- `POST /v1/vulnerability-cases/{advisory}/confirm` with `{severity, exploited}`.\n- `POST .../close` with `{reason}`.\n- `POST .../reports/{early-warning|notification|final-report}`.\n- `POST .../fix` with `{release, released_at, failing_test}`.\n- `POST .../disclose`.\n- Each change answers the detail.\n\n**Values:**\n- state: 'reported', 'confirmed', 'closed', 'fixed', 'disclosed';\n- severity: 'critical', 'high', 'medium', 'low';\n- deadline kind: 'early-warning', 'notification', 'final-report', 'disclosure';\n- deadline status: 'pending', 'near', 'passed', 'done';\n- actions: 'assess', 'confirm', 'close', 'send-early-warning', 'send-notification', 'send-final-report', 'fix', 'disclose'.\n\n**1. `src/api/types/vulnerabilities.ts`** exports:\n- The string unions `VulnerabilityCaseState`, `VulnerabilitySeverity`, `VulnerabilityDeadlineKind`, `VulnerabilityDeadlineStatus`, `VulnerabilityReportKind` ('early-warning' | 'notification' | 'final-report'), `VulnerabilityCaseAction` and `VulnerabilityCaseView` ('all' | 'open' | 'recently-changed').\n- `interface VulnerabilityCase`, the camelCase fields of `case`: `advisory`, `state`, `severity: VulnerabilitySeverity | null`, `exploited: boolean`, `reportedAt: string`, `confirmedAt`, `exploitedAt`, `closedAt`, `closureReason`, `fix`, `fixReleasedAt`, `failingTest`, `earlyWarningSentAt`, `notificationSentAt`, `finalReportSentAt` and `disclosedAt` (each `string | null`), `changedAt: string`, `changedBy: string | null`.\n- `interface VulnerabilityDeadline { kind; due: string; doneAt: string | null; status }`.\n- `interface VulnerabilityCaseDetail { case: VulnerabilityCase; deadlines: VulnerabilityDeadline[]; history: VulnerabilityCase[]; actions: VulnerabilityCaseAction[] }`.\n- `interface VulnerabilityCaseRow { advisory; state; severity: ... | null; exploited: boolean; notificationDue: string | null; notificationSentAt: string | null; fix: string | null; disclosedAt: string | null; changedAt: string; attention: boolean }`.\n- `interface VulnerabilityCasePage { items: VulnerabilityCaseRow[]; total: number; facets: Record<string, Record<string, number>>; nextCursor: string | null }`.\n- `interface VulnerabilityCaseQuery { view?; state?; severity?; exploited?: boolean; cursor?: string; limit?: number }`.\n- `interface VulnerabilityAssessment { severity: VulnerabilitySeverity; exploited: boolean }`.\n- `interface VulnerabilityFix { release: string; releasedAt: string; failingTest: string }`.\n- `interface VulnerabilitiesClientOptions { baseUrl?: string; fetch?: typeof fetch }`.\n- The snake_case wire types.\n\n**2. `src/api/vulnerabilitiesClient.ts`** exports `interface VulnerabilitiesClient` and `function createVulnerabilitiesClient(options?: VulnerabilitiesClientOptions): VulnerabilitiesClient`.\n- The client's methods:\n  - `listCases(query: VulnerabilityCaseQuery): Promise<VulnerabilityCasePage>` sends limit 50 by default.\n  - `getCase(advisory: string): Promise<VulnerabilityCaseDetail>`.\n  - `openCase(advisory: string, reportedAt: string): Promise<VulnerabilityCaseDetail>`.\n  - `assess(advisory: string, assessment: VulnerabilityAssessment)`, `confirm(advisory: string, assessment: VulnerabilityAssessment)`, `close(advisory: string, reason: string)`, `sendReport(advisory: string, kind: VulnerabilityReportKind)`, `fix(advisory: string, fix: VulnerabilityFix)` and `disclose(advisory: string)`, each returning `Promise<VulnerabilityCaseDetail>`.\n- It retries once on a network failure or a 5xx, never on a 4xx, then rejects with `toApiError` of `@simpleerp/api-client`, as `src/api/triagesClient.ts` does. Advisories are encoded with `encodeURIComponent`.\n\n**3. `src/stores/vulnerabilityCaseList.ts`** exports `useVulnerabilityCaseListStore = defineStore('vulnerabilityCaseList', ...)`.\n- State: `client: VulnerabilitiesClient | null`, `rows: VulnerabilityCaseRow[]`, `total: number`, `facets`, `nextCursor: string | null`, `view: VulnerabilityCaseView` (default 'all'), `filters: { state?; severity?; exploited?: boolean }`, `status: 'idle' | 'loading' | 'ready' | 'error'`, `selected: string[]`.\n- Actions: `init(client)`, `load(): Promise<void>` (the first page), `loadMore(): Promise<void>`, `setView(view)`, `setFilter(name: 'state' | 'severity' | 'exploited', value)`, `clearFilters()`, `toggleSelected(advisory)`, and `newThisMonth(now: Date): number`, which reads `facets.disclosed_month` for the month of `now`.\n- It builds `createVulnerabilitiesClient()` when `init` was not called.\n\n**4. `src/stores/vulnerabilityCase.ts`** exports `useVulnerabilityCaseStore = defineStore('vulnerabilityCase', ...)`.\n- State: `client`, `detail: VulnerabilityCaseDetail | null`, `status: 'idle' | 'loading' | 'ready' | 'notFound' | 'error'`, `saving: boolean`, `actionError: unknown | null`.\n- Actions: `init(client)`, `load(advisory)`, `assess(assessment)`, `confirm(assessment)`, `close(reason)`, `sendReport(kind)`, `fix(fix)` and `disclose()`.\n- Each acts on `detail.case.advisory` and replaces `detail` with the answer. On failure it sets `actionError` and leaves `detail` unchanged, so what was typed stays on the screen.\n\n**5. Routes** go in `src/views/lists/listRoutes.ts`, never in `src/router/routes.ts`:\n- `{ path: '/vulnerability-cases', name: 'vulnerability-cases', component: VulnerabilityCasesListView, meta: { titleKey: 'vulnerabilities.list.title', roles: ['maintainer', 'hosting_engineer'] } }`;\n- `{ path: '/vulnerability-cases/:advisory', name: 'vulnerability-case', component: VulnerabilityCaseView, meta: { titleKey: 'vulnerabilities.case.title', roles: ['maintainer', 'hosting_engineer'] } }`.\n- The views are lazily imported from `src/views/lists/VulnerabilityCasesListView.vue` and `src/views/vulnerabilities/VulnerabilityCaseView.vue`.\n\n**6. Landmarks.**\n- The list, as on S-F25-L11:\n  - `region` 'KPI strip' and `region` 'Facets', each `aria-busy='true'` while loading;\n  - a `table` that is `aria-busy` while loading, with column headers from `vulnerabilities.list.column.*`;\n  - a `status` holding `vulnerabilities.list.resultCount`;\n  - a link 'vulnerabilities.list.open' on each row;\n  - facet checkboxes labelled with the value text and its count;\n  - chips with a remove button;\n  - a bulk bar when rows are selected, with the button 'vulnerabilities.list.export' (a CSV of the selected rows, made in the browser);\n  - the button 'vulnerabilities.list.new' for a maintainer only;\n  - the error state with 'vulnerabilities.list.retry'.\n- The case view:\n  - `h1` 'vulnerabilities.case.title';\n  - the severity and exploited fields;\n  - a `region` named 'vulnerabilities.case.deadlines', with one row per deadline: its label, 'vulnerabilities.case.due', 'vulnerabilities.case.sent' when done, and its status text. A row that is near or passed is styled as danger and carries the text 'vulnerabilities.case.status.near' or '...passed';\n  - the fix row;\n  - a state badge with 'vulnerabilities.state.<state>';\n  - the history as a timeline under 'vulnerabilities.case.history';\n  - buttons named with 'vulnerabilities.case.action.*', shown when the detail's `actions` hold them, and disabled for a hosting engineer, who also sees 'vulnerabilities.case.readOnly';\n  - offline: the existing `OfflineBanner` (`src/components/states/`, through `useConnection`) shows, and every button is disabled;\n  - loading: the frame and title at once, `PlaceholderRows` that are `aria-busy`, and `LoadProgress` after 1 s;\n  - the empty state 'vulnerabilities.case.empty' for a 404.\n\n**7. Locale files** `src/locales/en/vulnerabilities.json` and `src/locales/fr/vulnerabilities.json` hold the same keys, under one top key `vulnerabilities`:\n- `list.title`, `list.view.all`, `list.view.open`, `list.view.recentlyChanged`;\n- `list.column.advisory`, `.state`, `.notification`, `.fix`, `.disclosed`, `.severity`, `.exploited`;\n- `list.kpi.count`, `list.kpi.newThisMonth`;\n- `list.facet.state`, `.severity`, `.exploited`;\n- `list.resultCount` ('{count} of {total} results'), `list.noResult` ('Nothing matches these filters'), `list.clearFilters`, `list.empty`, `list.new`, `list.export`, `list.error`, `list.retry`, `list.open` ('Open');\n- `state.reported`, `.confirmed`, `.closed`, `.fixed`, `.disclosed`;\n- `severity.critical`, `.high`, `.medium`, `.low`;\n- `exploited.yes`, `exploited.no`;\n- `case.title` ('Vulnerability case (private)'), `case.severity`, `case.exploited`, `case.deadlines`;\n- `case.deadline.earlyWarning`, `.notification`, `.finalReport`, `.disclosure`;\n- `case.due` ('due {date}'), `case.sent` ('sent {date}');\n- `case.status.pending`, `.near`, `.passed`, `.done`;\n- `case.fix`, `case.fixReleased` ('{release} released {date}'), `case.release`, `case.releasedAt`, `case.failingTest`, `case.closureReason`;\n- `case.action.assess`, `.confirm`, `.close`, `.sendEarlyWarning`, `.sendNotification`, `.sendFinalReport`, `.fix`, `.disclose` ('Publish advisory');\n- `case.afterFix` ('(after the fix)'), `case.history`, `case.readOnly`, `case.empty`, `case.loading`, `case.error`, `case.refused`.",
    "wave": 2
  },
  {
    "id": "K16",
    "title": "Models: request bodies and list query of the vulnerability case",
    "agent": "implementer",
    "depends_on": [
      "K02",
      "K15"
    ],
    "files": [
      "backend/devops/src/erp_devops/models/vulnerabilities/changes/__init__.py",
      "backend/devops/src/erp_devops/models/vulnerabilities/changes/vulnerability_case_opening.py",
      "backend/devops/src/erp_devops/models/vulnerabilities/changes/vulnerability_assessment.py",
      "backend/devops/src/erp_devops/models/vulnerabilities/changes/vulnerability_closure.py",
      "backend/devops/src/erp_devops/models/vulnerabilities/changes/vulnerability_fix.py",
      "backend/devops/src/erp_devops/models/vulnerabilities/changes/vulnerability_case_filter.py",
      "backend/devops/src/erp_devops/models/vulnerabilities/changes/exceptions/__init__.py",
      "backend/devops/src/erp_devops/models/vulnerabilities/changes/exceptions/vulnerability_case_opening_exceptions.py",
      "backend/devops/src/erp_devops/models/vulnerabilities/changes/exceptions/vulnerability_assessment_exceptions.py",
      "backend/devops/src/erp_devops/models/vulnerabilities/changes/exceptions/vulnerability_closure_exceptions.py",
      "backend/devops/src/erp_devops/models/vulnerabilities/changes/exceptions/vulnerability_fix_exceptions.py",
      "backend/devops/src/erp_devops/models/vulnerabilities/changes/exceptions/vulnerability_case_filter_exceptions.py"
    ],
    "brief": "Implement the five models that the vulnerability case API reads, in the sub-package `models/vulnerabilities/changes/`, so that the tests of task K02 pass. The sub-package exists because `models/vulnerabilities` is at five files.\n\nFollow AGENT.md 'Pydantic models', 'Exceptions' and 'Messages', and read `backend/devops/src/erp_devops/models/page_filters/page_filter.py` for the query-binding base. `VulnerabilityFix.failing_test` is required: it is how BR-F25-08 holds on the case (acceptance criterion 8). Each folder stays within five Python files.\n\nSpecifications:\n- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md.\n- BR-F25-08 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md.\n- S-F25-22 docs/specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md.\n- S-F25-L12 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l12-vulnerability-cases.md.\n- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md.\n- D438 docs/specs/06-decisions/technical/d438-repository-layout.md.\n\nInterface (the tests and the code meet on it): Package `erp_devops.models.vulnerabilities.changes` (backend/devops/src/erp_devops/models/vulnerabilities/changes/) holds the bodies and the list query of the vulnerability case API.\n- Exceptions are imported from `erp_devops.models.vulnerabilities.changes.exceptions`: one grouped file per model, its base first, re-exported with a sorted `__all__`. All of them subclass `Exception`.\n- Datetimes are timezone-aware: a naive one is refused with the field's exception.\n- The enums come from `erp_devops.models.vulnerabilities.enums`: `VulnerabilitySeverity` ('critical', 'high', 'medium', 'low'), `VulnerabilityCaseState` ('reported', 'confirmed', 'closed', 'fixed', 'disclosed') and `VulnerabilityCaseView` ('all', 'open', 'recently-changed').\n\n1. `vulnerability_case_opening.VulnerabilityCaseOpening(BaseModel)`, frozen, extra forbid.\n- `ADVISORY_MAX: ClassVar[int] = 100`.\n- Fields: `advisory: str` (required, stripped, not empty, at most ADVISORY_MAX characters), `reported_at: datetime` (required, aware).\n- Exceptions, in `exceptions/vulnerability_case_opening_exceptions.py`: `SEInvalidVulnerabilityCaseOpeningException` (the base), `SEVulnerabilityCaseOpeningInvalidAdvisory`, `SEVulnerabilityCaseOpeningInvalidReportedAt`.\n\n2. `vulnerability_assessment.VulnerabilityAssessment(BaseModel)`, frozen, extra forbid.\n- Fields: `severity: VulnerabilitySeverity` (required), `exploited: bool` (required, bool only).\n- Exceptions, in `exceptions/vulnerability_assessment_exceptions.py`: `SEInvalidVulnerabilityAssessmentException` (the base), `SEVulnerabilityAssessmentInvalidExploited`, `SEVulnerabilityAssessmentInvalidSeverity`.\n\n3. `vulnerability_closure.VulnerabilityClosure(BaseModel)`, frozen, extra forbid.\n- `REASON_MAX: ClassVar[int] = 2000`.\n- Field: `reason: str` (required, stripped, not empty, at most REASON_MAX characters).\n- Exceptions, in `exceptions/vulnerability_closure_exceptions.py`: `SEInvalidVulnerabilityClosureException` (the base), `SEVulnerabilityClosureInvalidReason`.\n\n4. `vulnerability_fix.VulnerabilityFix(BaseModel)`, frozen, extra forbid.\n- `RELEASE_PATTERN: ClassVar[str] = r'^\\d+\\.\\d+\\.\\d+$'`, `FAILING_TEST_MAX: ClassVar[int] = 500`.\n- Fields:\n  - `release: str`: required, stripped, matching RELEASE_PATTERN, such as '3.4.1'.\n  - `released_at: datetime`: required, aware.\n  - `failing_test: str`: required, stripped, starting with 'https://', at most FAILING_TEST_MAX characters. It is the link to the failing test written first (BR-F25-08), so a missing or empty one is refused.\n- Exceptions, in `exceptions/vulnerability_fix_exceptions.py`: `SEInvalidVulnerabilityFixException` (the base), `SEVulnerabilityFixInvalidFailingTest`, `SEVulnerabilityFixInvalidRelease`, `SEVulnerabilityFixInvalidReleasedAt`.\n\n5. `vulnerability_case_filter.VulnerabilityCaseFilter(PageFilter)`.\n- Its base is `erp_devops.models.reads.filters.page_filter.PageFilter`: `cursor: Optional[str] = None`, `limit: int = 50`, `view: Optional[str] = None`, `model_config = ConfigDict(extra='ignore')`, bound by FastAPI with `Annotated[VulnerabilityCaseFilter, Query()]`.\n- Fields it adds:\n  - `state: Optional[str] = None`: stripped, one of the VulnerabilityCaseState values.\n  - `severity: Optional[str] = None`: stripped, one of the VulnerabilitySeverity values.\n  - `exploited: Optional[bool] = None`: a bool, or the query texts 'true' and 'false'.\n- `view` keeps PageFilter's own check. The service checks its value against VulnerabilityCaseView.\n- Exceptions, in `exceptions/vulnerability_case_filter_exceptions.py`: `SEInvalidVulnerabilityCaseFilterException` (the base), `SEVulnerabilityCaseFilterInvalidExploited`, `SEVulnerabilityCaseFilterInvalidSeverity`, `SEVulnerabilityCaseFilterInvalidState`.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/models/vulnerabilities/changes -n 2` passes; `uv run ruff check backend/devops` and `uv run ruff format --check` on the edited files pass; `uv run mypy backend/devops/src` passes.",
    "interface": "Package `erp_devops.models.vulnerabilities.changes` (backend/devops/src/erp_devops/models/vulnerabilities/changes/) holds the bodies and the list query of the vulnerability case API.\n- Exceptions are imported from `erp_devops.models.vulnerabilities.changes.exceptions`: one grouped file per model, its base first, re-exported with a sorted `__all__`. All of them subclass `Exception`.\n- Datetimes are timezone-aware: a naive one is refused with the field's exception.\n- The enums come from `erp_devops.models.vulnerabilities.enums`: `VulnerabilitySeverity` ('critical', 'high', 'medium', 'low'), `VulnerabilityCaseState` ('reported', 'confirmed', 'closed', 'fixed', 'disclosed') and `VulnerabilityCaseView` ('all', 'open', 'recently-changed').\n\n1. `vulnerability_case_opening.VulnerabilityCaseOpening(BaseModel)`, frozen, extra forbid.\n- `ADVISORY_MAX: ClassVar[int] = 100`.\n- Fields: `advisory: str` (required, stripped, not empty, at most ADVISORY_MAX characters), `reported_at: datetime` (required, aware).\n- Exceptions, in `exceptions/vulnerability_case_opening_exceptions.py`: `SEInvalidVulnerabilityCaseOpeningException` (the base), `SEVulnerabilityCaseOpeningInvalidAdvisory`, `SEVulnerabilityCaseOpeningInvalidReportedAt`.\n\n2. `vulnerability_assessment.VulnerabilityAssessment(BaseModel)`, frozen, extra forbid.\n- Fields: `severity: VulnerabilitySeverity` (required), `exploited: bool` (required, bool only).\n- Exceptions, in `exceptions/vulnerability_assessment_exceptions.py`: `SEInvalidVulnerabilityAssessmentException` (the base), `SEVulnerabilityAssessmentInvalidExploited`, `SEVulnerabilityAssessmentInvalidSeverity`.\n\n3. `vulnerability_closure.VulnerabilityClosure(BaseModel)`, frozen, extra forbid.\n- `REASON_MAX: ClassVar[int] = 2000`.\n- Field: `reason: str` (required, stripped, not empty, at most REASON_MAX characters).\n- Exceptions, in `exceptions/vulnerability_closure_exceptions.py`: `SEInvalidVulnerabilityClosureException` (the base), `SEVulnerabilityClosureInvalidReason`.\n\n4. `vulnerability_fix.VulnerabilityFix(BaseModel)`, frozen, extra forbid.\n- `RELEASE_PATTERN: ClassVar[str] = r'^\\d+\\.\\d+\\.\\d+$'`, `FAILING_TEST_MAX: ClassVar[int] = 500`.\n- Fields:\n  - `release: str`: required, stripped, matching RELEASE_PATTERN, such as '3.4.1'.\n  - `released_at: datetime`: required, aware.\n  - `failing_test: str`: required, stripped, starting with 'https://', at most FAILING_TEST_MAX characters. It is the link to the failing test written first (BR-F25-08), so a missing or empty one is refused.\n- Exceptions, in `exceptions/vulnerability_fix_exceptions.py`: `SEInvalidVulnerabilityFixException` (the base), `SEVulnerabilityFixInvalidFailingTest`, `SEVulnerabilityFixInvalidRelease`, `SEVulnerabilityFixInvalidReleasedAt`.\n\n5. `vulnerability_case_filter.VulnerabilityCaseFilter(PageFilter)`.\n- Its base is `erp_devops.models.reads.filters.page_filter.PageFilter`: `cursor: Optional[str] = None`, `limit: int = 50`, `view: Optional[str] = None`, `model_config = ConfigDict(extra='ignore')`, bound by FastAPI with `Annotated[VulnerabilityCaseFilter, Query()]`.\n- Fields it adds:\n  - `state: Optional[str] = None`: stripped, one of the VulnerabilityCaseState values.\n  - `severity: Optional[str] = None`: stripped, one of the VulnerabilitySeverity values.\n  - `exploited: Optional[bool] = None`: a bool, or the query texts 'true' and 'false'.\n- `view` keeps PageFilter's own check. The service checks its value against VulnerabilityCaseView.\n- Exceptions, in `exceptions/vulnerability_case_filter_exceptions.py`: `SEInvalidVulnerabilityCaseFilterException` (the base), `SEVulnerabilityCaseFilterInvalidExploited`, `SEVulnerabilityCaseFilterInvalidSeverity`, `SEVulnerabilityCaseFilterInvalidState`.",
    "wave": 3
  },
  {
    "id": "K19",
    "title": "Storage: vulnerability case and alert repositories",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K15"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/vulnerability/vulnerability_case_repository.py",
      "backend/devops/src/erp_devops/storage/vulnerability/vulnerability_alert_repository.py",
      "backend/devops/src/erp_devops/storage/vulnerability/exceptions/__init__.py",
      "backend/devops/src/erp_devops/storage/vulnerability/exceptions/vulnerability_storage_errors.py"
    ],
    "brief": "Implement the two append-only repositories of the vulnerability cases on `JsonLinesRepository`, so that the tests of task K05 pass.\n\nModel them on `backend/devops/src/erp_devops/storage/request_budget/request_budget.py` (versions, the latest wins) and `budget_notice_repository.py` (once per key, newest first). Read through `asyncio.to_thread`, keep the parsing private, and never log a line's content.\n\nCases are never deleted: the 10-year retention is provisional, under lawyer review (E-F25-12, D574), and no purge is built. Follow AGENT.md 'Logging' and 'Exceptions': log at ERROR before raising, and keep the cause.\n\nSpecifications:\n- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md: the audit and the retention.\n- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md, E2.\n- D438 docs/specs/06-decisions/technical/d438-repository-layout.md.\n- Security docs/specs/05-non-functional/security.md: nothing private in the logs.\n\nInterface (the tests and the code meet on it): Storage layer of the closed devops service, in `backend/devops/src/erp_devops/storage/vulnerability/`. Both repositories subclass `erp_devops.storage.json_lines.json_lines_repository.JsonLinesRepository`: constructor `(path: Path, logger: Optional[Logger] = None)`, and the blocking helpers `_append(line)` and `_read_lines()`, called through `asyncio.to_thread`.\n\n1. `vulnerability_case_repository.VulnerabilityCaseRepository(JsonLinesRepository[VulnerabilityCase, str, VulnerabilityCase, VulnerabilityCase, NoPayload])`. One JSON line per version of a case, append-only.\n- `async def create(self, payload: VulnerabilityCase) -> VulnerabilityCase`: stores the first version. When the advisory already has a version, it stores nothing and returns the latest version.\n- `async def read(self, key: str) -> Optional[VulnerabilityCase]`: the latest version of the advisory, or None.\n- `async def update(self, key: str, change: VulnerabilityCase) -> VulnerabilityCase`: appends `change` as the new version and returns it.\n- `async def delete(self, key: str) -> None`: always raises `SEOperationNotSupportedError` (from `erp_devops.models.exceptions`).\n- `async def list(self, query: NoPayload) -> List[VulnerabilityCase]`: the latest version of every advisory, in the order the advisories were first stored.\n- `async def history(self, key: str) -> List[VulnerabilityCase]`: every version of the advisory, oldest first, or an empty list.\n- Errors:\n  - `update` raises `SEVulnerabilityCaseRecordMissingError` when the advisory has no version, or when `change.advisory != key`.\n  - A stored line that does not validate raises `SEVulnerabilityCaseRecordUnreadableError`.\n\n2. `vulnerability_alert_repository.VulnerabilityAlertRepository(JsonLinesRepository[VulnerabilityAlert, Tuple[str, VulnerabilityDeadlineKind, VulnerabilityDeadlineStatus], VulnerabilityAlert, NoPayload, Tuple[int, int]])`. The key of an alert is `(advisory, kind, status)`.\n- `async def add(self, alert: VulnerabilityAlert) -> bool`: True when stored, False when that key already has an alert.\n- `async def create(self, payload: VulnerabilityAlert) -> VulnerabilityAlert`: calls `add` and returns `payload`.\n- `async def read(self, key: Tuple[str, VulnerabilityDeadlineKind, VulnerabilityDeadlineStatus]) -> Optional[VulnerabilityAlert]`.\n- `async def list(self, query: Tuple[int, int]) -> List[VulnerabilityAlert]`: the page `(offset, limit)`, newest `raised_at` first, with the stored position breaking a tie. Empty past the end.\n- `async def count(self) -> int`: how many alerts are stored.\n- `async def update(self, key, change: NoPayload) -> VulnerabilityAlert` and `async def delete(self, key) -> None`: always raise `SEOperationNotSupportedError`.\n- A stored line that does not validate raises `SEVulnerabilityAlertRecordUnreadableError`.\n\n3. `erp_devops.storage.vulnerability.exceptions`: the grouped file `vulnerability_storage_errors.py`, re-exported with a sorted `__all__`. `SEVulnerabilityStorageError(Exception)` first, then its subclasses `SEVulnerabilityAlertRecordUnreadableError`, `SEVulnerabilityCaseRecordMissingError` and `SEVulnerabilityCaseRecordUnreadableError`.\n- A file that cannot be read or written raises the base's `SEJsonLinesFileUnreadableError` or `SEJsonLinesFileUnwritableError`, from `erp_devops.storage.exceptions`.\n- **No line content is ever logged**, only the advisory id and counts.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/vulnerability/test_vulnerability_case_repository.py backend/devops/tests/storage/vulnerability/test_vulnerability_alert_repository.py -n 2` passes; `uv run ruff check backend/devops` and `uv run ruff format --check` on the edited files pass; `uv run mypy backend/devops/src` passes.",
    "interface": "Storage layer of the closed devops service, in `backend/devops/src/erp_devops/storage/vulnerability/`. Both repositories subclass `erp_devops.storage.json_lines.json_lines_repository.JsonLinesRepository`: constructor `(path: Path, logger: Optional[Logger] = None)`, and the blocking helpers `_append(line)` and `_read_lines()`, called through `asyncio.to_thread`.\n\n1. `vulnerability_case_repository.VulnerabilityCaseRepository(JsonLinesRepository[VulnerabilityCase, str, VulnerabilityCase, VulnerabilityCase, NoPayload])`. One JSON line per version of a case, append-only.\n- `async def create(self, payload: VulnerabilityCase) -> VulnerabilityCase`: stores the first version. When the advisory already has a version, it stores nothing and returns the latest version.\n- `async def read(self, key: str) -> Optional[VulnerabilityCase]`: the latest version of the advisory, or None.\n- `async def update(self, key: str, change: VulnerabilityCase) -> VulnerabilityCase`: appends `change` as the new version and returns it.\n- `async def delete(self, key: str) -> None`: always raises `SEOperationNotSupportedError` (from `erp_devops.models.exceptions`).\n- `async def list(self, query: NoPayload) -> List[VulnerabilityCase]`: the latest version of every advisory, in the order the advisories were first stored.\n- `async def history(self, key: str) -> List[VulnerabilityCase]`: every version of the advisory, oldest first, or an empty list.\n- Errors:\n  - `update` raises `SEVulnerabilityCaseRecordMissingError` when the advisory has no version, or when `change.advisory != key`.\n  - A stored line that does not validate raises `SEVulnerabilityCaseRecordUnreadableError`.\n\n2. `vulnerability_alert_repository.VulnerabilityAlertRepository(JsonLinesRepository[VulnerabilityAlert, Tuple[str, VulnerabilityDeadlineKind, VulnerabilityDeadlineStatus], VulnerabilityAlert, NoPayload, Tuple[int, int]])`. The key of an alert is `(advisory, kind, status)`.\n- `async def add(self, alert: VulnerabilityAlert) -> bool`: True when stored, False when that key already has an alert.\n- `async def create(self, payload: VulnerabilityAlert) -> VulnerabilityAlert`: calls `add` and returns `payload`.\n- `async def read(self, key: Tuple[str, VulnerabilityDeadlineKind, VulnerabilityDeadlineStatus]) -> Optional[VulnerabilityAlert]`.\n- `async def list(self, query: Tuple[int, int]) -> List[VulnerabilityAlert]`: the page `(offset, limit)`, newest `raised_at` first, with the stored position breaking a tie. Empty past the end.\n- `async def count(self) -> int`: how many alerts are stored.\n- `async def update(self, key, change: NoPayload) -> VulnerabilityAlert` and `async def delete(self, key) -> None`: always raise `SEOperationNotSupportedError`.\n- A stored line that does not validate raises `SEVulnerabilityAlertRecordUnreadableError`.\n\n3. `erp_devops.storage.vulnerability.exceptions`: the grouped file `vulnerability_storage_errors.py`, re-exported with a sorted `__all__`. `SEVulnerabilityStorageError(Exception)` first, then its subclasses `SEVulnerabilityAlertRecordUnreadableError`, `SEVulnerabilityCaseRecordMissingError` and `SEVulnerabilityCaseRecordUnreadableError`.\n- A file that cannot be read or written raises the base's `SEJsonLinesFileUnreadableError` or `SEJsonLinesFileUnwritableError`, from `erp_devops.storage.exceptions`.\n- **No line content is ever logged**, only the advisory id and counts.",
    "wave": 3
  },
  {
    "id": "K20",
    "title": "Storage: close and publish a private advisory on GitHub",
    "agent": "implementer",
    "depends_on": [
      "K06",
      "K18"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/vulnerability/vulnerability.py"
    ],
    "brief": "Give the existing `VulnerabilityRepository` its `update`: a PATCH of the advisory's state on GitHub, as the App, so that the tests of task K06 pass and the existing tests of `backend/devops/tests/storage/vulnerability/vulnerability_repository/` still do.\n\nAdd a private `_patch(path, body)` beside `_post`, and reuse `_installation_token`, `_check` and `_advisory_of`. The JWT, the token, the key and the body are never logged.\n\n`RequestService` calls only `create`, which must not change. Run `backend/devops/tests/service/request` to confirm it.\n\nSpecifications:\n- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md, E1: the advisory is closed and the reporter told.\n- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md: coordinated disclosure.\n- BR-F25-12 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md.\n- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md.\n\nInterface (the tests and the code meet on it): 1. `erp_devops.storage.vulnerability.vulnerability_repository.VulnerabilityRepository` (existing) becomes `BaseRepository[GithubAdvisory, str, GithubAdvisoryDraft, GithubAdvisoryChange, NoPayload]`. Its constructor is unchanged: `(config: GithubAppConfig, secrets_dir: Path, logger: Optional[Logger] = None)`.\n\n2. New method `async def update(self, key: str, change: GithubAdvisoryChange) -> GithubAdvisory`.\n- It exchanges the App's JWT for an installation token, as `create` does.\n- It then sends `PATCH /repos/{config.owner}/{config.repository}/security-advisories/{key}` with the JSON body `{'state': change.state.value}`.\n- It returns the `GithubAdvisory` read from the answer.\n- It raises:\n  - `SEGithubNotAnsweringError` on a transport error, a 5xx or a 429;\n  - `SEGithubRefusedError` on any other non-2xx status, an invalid answer, an empty or whitespace `key`, or a missing `app_id` or `installation_id`;\n  - `SESecretUnreadableError` when the private key cannot be read.\n- All three come from `erp_devops.storage.exceptions`.\n\n3. `read`, `delete` and `list` stay unsupported.\n\n4. `GithubAdvisoryChange(state: GithubAdvisoryState)` is in `erp_devops.models.github.advisories.github_advisory_change`. `GithubAdvisoryState` (CLOSED='closed', PUBLISHED='published') is in `erp_devops.models.github.advisories.enums`.\n\n5. **The token, the key and the body are never logged**: only the HTTP status or the type of the error.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/vulnerability/vulnerability_repository backend/devops/tests/service/request -n 2` passes; `uv run ruff check backend/devops` and `uv run ruff format --check` on the file pass; `uv run mypy backend/devops/src` passes.",
    "interface": "1. `erp_devops.storage.vulnerability.vulnerability_repository.VulnerabilityRepository` (existing) becomes `BaseRepository[GithubAdvisory, str, GithubAdvisoryDraft, GithubAdvisoryChange, NoPayload]`. Its constructor is unchanged: `(config: GithubAppConfig, secrets_dir: Path, logger: Optional[Logger] = None)`.\n\n2. New method `async def update(self, key: str, change: GithubAdvisoryChange) -> GithubAdvisory`.\n- It exchanges the App's JWT for an installation token, as `create` does.\n- It then sends `PATCH /repos/{config.owner}/{config.repository}/security-advisories/{key}` with the JSON body `{'state': change.state.value}`.\n- It returns the `GithubAdvisory` read from the answer.\n- It raises:\n  - `SEGithubNotAnsweringError` on a transport error, a 5xx or a 429;\n  - `SEGithubRefusedError` on any other non-2xx status, an invalid answer, an empty or whitespace `key`, or a missing `app_id` or `installation_id`;\n  - `SESecretUnreadableError` when the private key cannot be read.\n- All three come from `erp_devops.storage.exceptions`.\n\n3. `read`, `delete` and `list` stay unsupported.\n\n4. `GithubAdvisoryChange(state: GithubAdvisoryState)` is in `erp_devops.models.github.advisories.github_advisory_change`. `GithubAdvisoryState` (CLOSED='closed', PUBLISHED='published') is in `erp_devops.models.github.advisories.enums`.\n\n5. **The token, the key and the body are never logged**: only the HTTP status or the type of the error.",
    "wave": 3
  },
  {
    "id": "K21",
    "title": "Service: CRA deadline calculator",
    "agent": "implementer",
    "depends_on": [
      "K07",
      "K15",
      "K17"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/vulnerabilities/__init__.py",
      "backend/devops/src/erp_devops/service/vulnerabilities/cra_deadline_calculator.py"
    ],
    "brief": "Implement `CraDeadlineCalculator` in the new package `erp_devops.service.vulnerabilities`, so that the tests of task K07 pass. It is a pure computation:\n- no I/O;\n- `timedelta` arithmetic on aware datetimes;\n- a `match` on the case state where it branches;\n- DEBUG logs only;\n- the constants as ClassVars;\n- Google docstrings, with the reason for each deadline under `Notes:`, citing BR-F25-15.\n\nCreate `service/vulnerabilities/__init__.py` empty: task K22 adds its own files beside it.\n\nSpecifications:\n- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md: early warning in 24 h, notification in 72 h, final report 14 days after the fix, disclosure after 90 days, configurable.\n- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md: alternative flow 2a and error flow 3e.\n- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md, E2.\n- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md.\n- S-F25-22 docs/specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md: the Error state.\n\nInterface (the tests and the code meet on it): `erp_devops.service.vulnerabilities.cra_deadline_calculator.CraDeadlineCalculator`, a plain class of the service layer.\n- ClassVars: `EARLY_WARNING_H: ClassVar[int] = 24`, `NOTIFICATION_H: ClassVar[int] = 72`, `FINAL_REPORT_D: ClassVar[int] = 14`.\n- `def __init__(self, config: VulnerabilitiesConfig, logger: Optional[Logger] = None) -> None`, where `config` comes from `erp_devops.models.config.vulnerabilities.vulnerabilities_config`.\n\n1. `def deadlines(self, case: VulnerabilityCase, now: datetime) -> List[VulnerabilityDeadline]`.\n- It returns at most four deadlines, in this order. A CLOSED case returns an empty list.\n  1. EARLY_WARNING, when `exploited` and `exploited_at` are set: `due = exploited_at + 24 h` and `done_at = early_warning_sent_at`.\n  2. NOTIFICATION, under the same condition: `due = exploited_at + 72 h` and `done_at = notification_sent_at`.\n  3. FINAL_REPORT, when `exploited` and `fix_released_at` are set: `due = fix_released_at + 14 days` and `done_at = final_report_sent_at`.\n  4. DISCLOSURE, always: `due = reported_at + config.disclosure_delay_d days` and `done_at = disclosed_at`.\n- The status of each deadline, the first rule that applies:\n  - DONE when `done_at` is set;\n  - PASSED when `now > due`;\n  - NEAR when `config.alert_lead_h` is not None and `now >= due - alert_lead_h hours`;\n  - PENDING otherwise.\n\n2. `def due_alerts(self, case: VulnerabilityCase, now: datetime) -> List[VulnerabilityAlert]`: one `VulnerabilityAlert(advisory=case.advisory, kind, status, due, raised_at=now)` for each deadline whose status is NEAR or PASSED, in the order of `deadlines`.\n\n3. Both methods are sync and raise nothing for a valid case. They log at DEBUG only.\n\nThe models come from `erp_devops.models.vulnerabilities`: `vulnerability_case.VulnerabilityCase`, `vulnerability_deadline.VulnerabilityDeadline`, `vulnerability_alert.VulnerabilityAlert`, and from `enums`, `VulnerabilityDeadlineKind` and `VulnerabilityDeadlineStatus`.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/vulnerabilities/test_cra_deadline_calculator.py -n 2` passes; `uv run ruff check backend/devops` and `uv run ruff format --check` on the files pass; `uv run mypy backend/devops/src` passes.",
    "interface": "`erp_devops.service.vulnerabilities.cra_deadline_calculator.CraDeadlineCalculator`, a plain class of the service layer.\n- ClassVars: `EARLY_WARNING_H: ClassVar[int] = 24`, `NOTIFICATION_H: ClassVar[int] = 72`, `FINAL_REPORT_D: ClassVar[int] = 14`.\n- `def __init__(self, config: VulnerabilitiesConfig, logger: Optional[Logger] = None) -> None`, where `config` comes from `erp_devops.models.config.vulnerabilities.vulnerabilities_config`.\n\n1. `def deadlines(self, case: VulnerabilityCase, now: datetime) -> List[VulnerabilityDeadline]`.\n- It returns at most four deadlines, in this order. A CLOSED case returns an empty list.\n  1. EARLY_WARNING, when `exploited` and `exploited_at` are set: `due = exploited_at + 24 h` and `done_at = early_warning_sent_at`.\n  2. NOTIFICATION, under the same condition: `due = exploited_at + 72 h` and `done_at = notification_sent_at`.\n  3. FINAL_REPORT, when `exploited` and `fix_released_at` are set: `due = fix_released_at + 14 days` and `done_at = final_report_sent_at`.\n  4. DISCLOSURE, always: `due = reported_at + config.disclosure_delay_d days` and `done_at = disclosed_at`.\n- The status of each deadline, the first rule that applies:\n  - DONE when `done_at` is set;\n  - PASSED when `now > due`;\n  - NEAR when `config.alert_lead_h` is not None and `now >= due - alert_lead_h hours`;\n  - PENDING otherwise.\n\n2. `def due_alerts(self, case: VulnerabilityCase, now: datetime) -> List[VulnerabilityAlert]`: one `VulnerabilityAlert(advisory=case.advisory, kind, status, due, raised_at=now)` for each deadline whose status is NEAR or PASSED, in the order of `deadlines`.\n\n3. Both methods are sync and raise nothing for a valid case. They log at DEBUG only.\n\nThe models come from `erp_devops.models.vulnerabilities`: `vulnerability_case.VulnerabilityCase`, `vulnerability_deadline.VulnerabilityDeadline`, `vulnerability_alert.VulnerabilityAlert`, and from `enums`, `VulnerabilityDeadlineKind` and `VulnerabilityDeadlineStatus`.",
    "wave": 3
  },
  {
    "id": "K29",
    "title": "Front end: vulnerability case list and case stores",
    "agent": "frontend-implementer",
    "depends_on": [
      "K14",
      "K27"
    ],
    "files": [
      "frontend/devops/src/stores/vulnerabilityCaseList.ts",
      "frontend/devops/src/stores/vulnerabilityCase.ts"
    ],
    "brief": "Implement the two Pinia stores of the vulnerability screens, so that `tests/stores/vulnerabilityCaseList.test.ts` and `tests/stores/vulnerabilityCase.test.ts` of task K14 pass. Model them on `frontend/devops/src/stores/triageList/triageList.ts`: `init(client)`, a lazy `createVulnerabilitiesClient()`, the status flags, and paging by cursor.\n\nWhen an action fails, keep `detail` and what was typed, and set `actionError` (UC-F25-22: 'what was typed stays on the screen').\n\nSpecifications:\n- S-F25-22 docs/specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md.\n- S-F25-L12 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l12-vulnerability-cases.md: the saved views All, Open and Recently changed, the KPI 'new this month, by disclosed', the facets.\n- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md.\n- Performance docs/specs/05-non-functional/performance.md: lists paged on the server.\n\nInterface (the tests and the code meet on it): Front end `frontend/devops`, the closed DevOps console.\n\n**Wire API of the devops service** (snake_case JSON; errors are problem+json: 403 for a role not allowed, 404 for an unknown advisory, 409 for a refused transition, 422 for an invalid body, 502 or 503 when GitHub fails):\n- `GET /v1/vulnerability-cases?view&state&severity&exploited&cursor&limit`:\n  - `view` is 'all', 'open' or 'recently-changed', and `limit` is 50 at most;\n  - answers `{items: [{advisory, state, severity|null, exploited, notification_due|null, notification_sent_at|null, fix|null, disclosed_at|null, changed_at, attention}], next_cursor|null, total, facets: {state: {...}, severity: {...}, exploited: {'true': n, 'false': n}, disclosed_month: {'YYYY-MM': n}}}`.\n- `POST /v1/vulnerability-cases` with `{advisory, reported_at}`: answers 201 with the detail.\n- `GET /v1/vulnerability-cases/{advisory}` answers the detail: `{case: {advisory, state, severity|null, exploited, reported_at, confirmed_at, exploited_at, closed_at, closure_reason, fix, fix_released_at, failing_test, early_warning_sent_at, notification_sent_at, final_report_sent_at, disclosed_at, changed_at, changed_by|null}, deadlines: [{kind, due, done_at|null, status}], history: [case, ...], actions: [action, ...]}`.\n- `PATCH /v1/vulnerability-cases/{advisory}` with `{severity, exploited}`.\n- `POST /v1/vulnerability-cases/{advisory}/confirm` with `{severity, exploited}`.\n- `POST .../close` with `{reason}`.\n- `POST .../reports/{early-warning|notification|final-report}`.\n- `POST .../fix` with `{release, released_at, failing_test}`.\n- `POST .../disclose`.\n- Each change answers the detail.\n\n**Values:**\n- state: 'reported', 'confirmed', 'closed', 'fixed', 'disclosed';\n- severity: 'critical', 'high', 'medium', 'low';\n- deadline kind: 'early-warning', 'notification', 'final-report', 'disclosure';\n- deadline status: 'pending', 'near', 'passed', 'done';\n- actions: 'assess', 'confirm', 'close', 'send-early-warning', 'send-notification', 'send-final-report', 'fix', 'disclose'.\n\n**1. `src/api/types/vulnerabilities.ts`** exports:\n- The string unions `VulnerabilityCaseState`, `VulnerabilitySeverity`, `VulnerabilityDeadlineKind`, `VulnerabilityDeadlineStatus`, `VulnerabilityReportKind` ('early-warning' | 'notification' | 'final-report'), `VulnerabilityCaseAction` and `VulnerabilityCaseView` ('all' | 'open' | 'recently-changed').\n- `interface VulnerabilityCase`, the camelCase fields of `case`: `advisory`, `state`, `severity: VulnerabilitySeverity | null`, `exploited: boolean`, `reportedAt: string`, `confirmedAt`, `exploitedAt`, `closedAt`, `closureReason`, `fix`, `fixReleasedAt`, `failingTest`, `earlyWarningSentAt`, `notificationSentAt`, `finalReportSentAt` and `disclosedAt` (each `string | null`), `changedAt: string`, `changedBy: string | null`.\n- `interface VulnerabilityDeadline { kind; due: string; doneAt: string | null; status }`.\n- `interface VulnerabilityCaseDetail { case: VulnerabilityCase; deadlines: VulnerabilityDeadline[]; history: VulnerabilityCase[]; actions: VulnerabilityCaseAction[] }`.\n- `interface VulnerabilityCaseRow { advisory; state; severity: ... | null; exploited: boolean; notificationDue: string | null; notificationSentAt: string | null; fix: string | null; disclosedAt: string | null; changedAt: string; attention: boolean }`.\n- `interface VulnerabilityCasePage { items: VulnerabilityCaseRow[]; total: number; facets: Record<string, Record<string, number>>; nextCursor: string | null }`.\n- `interface VulnerabilityCaseQuery { view?; state?; severity?; exploited?: boolean; cursor?: string; limit?: number }`.\n- `interface VulnerabilityAssessment { severity: VulnerabilitySeverity; exploited: boolean }`.\n- `interface VulnerabilityFix { release: string; releasedAt: string; failingTest: string }`.\n- `interface VulnerabilitiesClientOptions { baseUrl?: string; fetch?: typeof fetch }`.\n- The snake_case wire types.\n\n**2. `src/api/vulnerabilitiesClient.ts`** exports `interface VulnerabilitiesClient` and `function createVulnerabilitiesClient(options?: VulnerabilitiesClientOptions): VulnerabilitiesClient`.\n- The client's methods:\n  - `listCases(query: VulnerabilityCaseQuery): Promise<VulnerabilityCasePage>` sends limit 50 by default.\n  - `getCase(advisory: string): Promise<VulnerabilityCaseDetail>`.\n  - `openCase(advisory: string, reportedAt: string): Promise<VulnerabilityCaseDetail>`.\n  - `assess(advisory: string, assessment: VulnerabilityAssessment)`, `confirm(advisory: string, assessment: VulnerabilityAssessment)`, `close(advisory: string, reason: string)`, `sendReport(advisory: string, kind: VulnerabilityReportKind)`, `fix(advisory: string, fix: VulnerabilityFix)` and `disclose(advisory: string)`, each returning `Promise<VulnerabilityCaseDetail>`.\n- It retries once on a network failure or a 5xx, never on a 4xx, then rejects with `toApiError` of `@simpleerp/api-client`, as `src/api/triagesClient.ts` does. Advisories are encoded with `encodeURIComponent`.\n\n**3. `src/stores/vulnerabilityCaseList.ts`** exports `useVulnerabilityCaseListStore = defineStore('vulnerabilityCaseList', ...)`.\n- State: `client: VulnerabilitiesClient | null`, `rows: VulnerabilityCaseRow[]`, `total: number`, `facets`, `nextCursor: string | null`, `view: VulnerabilityCaseView` (default 'all'), `filters: { state?; severity?; exploited?: boolean }`, `status: 'idle' | 'loading' | 'ready' | 'error'`, `selected: string[]`.\n- Actions: `init(client)`, `load(): Promise<void>` (the first page), `loadMore(): Promise<void>`, `setView(view)`, `setFilter(name: 'state' | 'severity' | 'exploited', value)`, `clearFilters()`, `toggleSelected(advisory)`, and `newThisMonth(now: Date): number`, which reads `facets.disclosed_month` for the month of `now`.\n- It builds `createVulnerabilitiesClient()` when `init` was not called.\n\n**4. `src/stores/vulnerabilityCase.ts`** exports `useVulnerabilityCaseStore = defineStore('vulnerabilityCase', ...)`.\n- State: `client`, `detail: VulnerabilityCaseDetail | null`, `status: 'idle' | 'loading' | 'ready' | 'notFound' | 'error'`, `saving: boolean`, `actionError: unknown | null`.\n- Actions: `init(client)`, `load(advisory)`, `assess(assessment)`, `confirm(assessment)`, `close(reason)`, `sendReport(kind)`, `fix(fix)` and `disclose()`.\n- Each acts on `detail.case.advisory` and replaces `detail` with the answer. On failure it sets `actionError` and leaves `detail` unchanged, so what was typed stays on the screen.\n\n**5. Routes** go in `src/views/lists/listRoutes.ts`, never in `src/router/routes.ts`:\n- `{ path: '/vulnerability-cases', name: 'vulnerability-cases', component: VulnerabilityCasesListView, meta: { titleKey: 'vulnerabilities.list.title', roles: ['maintainer', 'hosting_engineer'] } }`;\n- `{ path: '/vulnerability-cases/:advisory', name: 'vulnerability-case', component: VulnerabilityCaseView, meta: { titleKey: 'vulnerabilities.case.title', roles: ['maintainer', 'hosting_engineer'] } }`.\n- The views are lazily imported from `src/views/lists/VulnerabilityCasesListView.vue` and `src/views/vulnerabilities/VulnerabilityCaseView.vue`.\n\n**6. Landmarks.**\n- The list, as on S-F25-L11:\n  - `region` 'KPI strip' and `region` 'Facets', each `aria-busy='true'` while loading;\n  - a `table` that is `aria-busy` while loading, with column headers from `vulnerabilities.list.column.*`;\n  - a `status` holding `vulnerabilities.list.resultCount`;\n  - a link 'vulnerabilities.list.open' on each row;\n  - facet checkboxes labelled with the value text and its count;\n  - chips with a remove button;\n  - a bulk bar when rows are selected, with the button 'vulnerabilities.list.export' (a CSV of the selected rows, made in the browser);\n  - the button 'vulnerabilities.list.new' for a maintainer only;\n  - the error state with 'vulnerabilities.list.retry'.\n- The case view:\n  - `h1` 'vulnerabilities.case.title';\n  - the severity and exploited fields;\n  - a `region` named 'vulnerabilities.case.deadlines', with one row per deadline: its label, 'vulnerabilities.case.due', 'vulnerabilities.case.sent' when done, and its status text. A row that is near or passed is styled as danger and carries the text 'vulnerabilities.case.status.near' or '...passed';\n  - the fix row;\n  - a state badge with 'vulnerabilities.state.<state>';\n  - the history as a timeline under 'vulnerabilities.case.history';\n  - buttons named with 'vulnerabilities.case.action.*', shown when the detail's `actions` hold them, and disabled for a hosting engineer, who also sees 'vulnerabilities.case.readOnly';\n  - offline: the existing `OfflineBanner` (`src/components/states/`, through `useConnection`) shows, and every button is disabled;\n  - loading: the frame and title at once, `PlaceholderRows` that are `aria-busy`, and `LoadProgress` after 1 s;\n  - the empty state 'vulnerabilities.case.empty' for a 404.\n\n**7. Locale files** `src/locales/en/vulnerabilities.json` and `src/locales/fr/vulnerabilities.json` hold the same keys, under one top key `vulnerabilities`:\n- `list.title`, `list.view.all`, `list.view.open`, `list.view.recentlyChanged`;\n- `list.column.advisory`, `.state`, `.notification`, `.fix`, `.disclosed`, `.severity`, `.exploited`;\n- `list.kpi.count`, `list.kpi.newThisMonth`;\n- `list.facet.state`, `.severity`, `.exploited`;\n- `list.resultCount` ('{count} of {total} results'), `list.noResult` ('Nothing matches these filters'), `list.clearFilters`, `list.empty`, `list.new`, `list.export`, `list.error`, `list.retry`, `list.open` ('Open');\n- `state.reported`, `.confirmed`, `.closed`, `.fixed`, `.disclosed`;\n- `severity.critical`, `.high`, `.medium`, `.low`;\n- `exploited.yes`, `exploited.no`;\n- `case.title` ('Vulnerability case (private)'), `case.severity`, `case.exploited`, `case.deadlines`;\n- `case.deadline.earlyWarning`, `.notification`, `.finalReport`, `.disclosure`;\n- `case.due` ('due {date}'), `case.sent` ('sent {date}');\n- `case.status.pending`, `.near`, `.passed`, `.done`;\n- `case.fix`, `case.fixReleased` ('{release} released {date}'), `case.release`, `case.releasedAt`, `case.failingTest`, `case.closureReason`;\n- `case.action.assess`, `.confirm`, `.close`, `.sendEarlyWarning`, `.sendNotification`, `.sendFinalReport`, `.fix`, `.disclose` ('Publish advisory');\n- `case.afterFix` ('(after the fix)'), `case.history`, `case.readOnly`, `case.empty`, `case.loading`, `case.error`, `case.refused`.",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/stores/vulnerabilityCaseList.test.ts tests/stores/vulnerabilityCase.test.ts` passes; `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass.",
    "interface": "Front end `frontend/devops`, the closed DevOps console.\n\n**Wire API of the devops service** (snake_case JSON; errors are problem+json: 403 for a role not allowed, 404 for an unknown advisory, 409 for a refused transition, 422 for an invalid body, 502 or 503 when GitHub fails):\n- `GET /v1/vulnerability-cases?view&state&severity&exploited&cursor&limit`:\n  - `view` is 'all', 'open' or 'recently-changed', and `limit` is 50 at most;\n  - answers `{items: [{advisory, state, severity|null, exploited, notification_due|null, notification_sent_at|null, fix|null, disclosed_at|null, changed_at, attention}], next_cursor|null, total, facets: {state: {...}, severity: {...}, exploited: {'true': n, 'false': n}, disclosed_month: {'YYYY-MM': n}}}`.\n- `POST /v1/vulnerability-cases` with `{advisory, reported_at}`: answers 201 with the detail.\n- `GET /v1/vulnerability-cases/{advisory}` answers the detail: `{case: {advisory, state, severity|null, exploited, reported_at, confirmed_at, exploited_at, closed_at, closure_reason, fix, fix_released_at, failing_test, early_warning_sent_at, notification_sent_at, final_report_sent_at, disclosed_at, changed_at, changed_by|null}, deadlines: [{kind, due, done_at|null, status}], history: [case, ...], actions: [action, ...]}`.\n- `PATCH /v1/vulnerability-cases/{advisory}` with `{severity, exploited}`.\n- `POST /v1/vulnerability-cases/{advisory}/confirm` with `{severity, exploited}`.\n- `POST .../close` with `{reason}`.\n- `POST .../reports/{early-warning|notification|final-report}`.\n- `POST .../fix` with `{release, released_at, failing_test}`.\n- `POST .../disclose`.\n- Each change answers the detail.\n\n**Values:**\n- state: 'reported', 'confirmed', 'closed', 'fixed', 'disclosed';\n- severity: 'critical', 'high', 'medium', 'low';\n- deadline kind: 'early-warning', 'notification', 'final-report', 'disclosure';\n- deadline status: 'pending', 'near', 'passed', 'done';\n- actions: 'assess', 'confirm', 'close', 'send-early-warning', 'send-notification', 'send-final-report', 'fix', 'disclose'.\n\n**1. `src/api/types/vulnerabilities.ts`** exports:\n- The string unions `VulnerabilityCaseState`, `VulnerabilitySeverity`, `VulnerabilityDeadlineKind`, `VulnerabilityDeadlineStatus`, `VulnerabilityReportKind` ('early-warning' | 'notification' | 'final-report'), `VulnerabilityCaseAction` and `VulnerabilityCaseView` ('all' | 'open' | 'recently-changed').\n- `interface VulnerabilityCase`, the camelCase fields of `case`: `advisory`, `state`, `severity: VulnerabilitySeverity | null`, `exploited: boolean`, `reportedAt: string`, `confirmedAt`, `exploitedAt`, `closedAt`, `closureReason`, `fix`, `fixReleasedAt`, `failingTest`, `earlyWarningSentAt`, `notificationSentAt`, `finalReportSentAt` and `disclosedAt` (each `string | null`), `changedAt: string`, `changedBy: string | null`.\n- `interface VulnerabilityDeadline { kind; due: string; doneAt: string | null; status }`.\n- `interface VulnerabilityCaseDetail { case: VulnerabilityCase; deadlines: VulnerabilityDeadline[]; history: VulnerabilityCase[]; actions: VulnerabilityCaseAction[] }`.\n- `interface VulnerabilityCaseRow { advisory; state; severity: ... | null; exploited: boolean; notificationDue: string | null; notificationSentAt: string | null; fix: string | null; disclosedAt: string | null; changedAt: string; attention: boolean }`.\n- `interface VulnerabilityCasePage { items: VulnerabilityCaseRow[]; total: number; facets: Record<string, Record<string, number>>; nextCursor: string | null }`.\n- `interface VulnerabilityCaseQuery { view?; state?; severity?; exploited?: boolean; cursor?: string; limit?: number }`.\n- `interface VulnerabilityAssessment { severity: VulnerabilitySeverity; exploited: boolean }`.\n- `interface VulnerabilityFix { release: string; releasedAt: string; failingTest: string }`.\n- `interface VulnerabilitiesClientOptions { baseUrl?: string; fetch?: typeof fetch }`.\n- The snake_case wire types.\n\n**2. `src/api/vulnerabilitiesClient.ts`** exports `interface VulnerabilitiesClient` and `function createVulnerabilitiesClient(options?: VulnerabilitiesClientOptions): VulnerabilitiesClient`.\n- The client's methods:\n  - `listCases(query: VulnerabilityCaseQuery): Promise<VulnerabilityCasePage>` sends limit 50 by default.\n  - `getCase(advisory: string): Promise<VulnerabilityCaseDetail>`.\n  - `openCase(advisory: string, reportedAt: string): Promise<VulnerabilityCaseDetail>`.\n  - `assess(advisory: string, assessment: VulnerabilityAssessment)`, `confirm(advisory: string, assessment: VulnerabilityAssessment)`, `close(advisory: string, reason: string)`, `sendReport(advisory: string, kind: VulnerabilityReportKind)`, `fix(advisory: string, fix: VulnerabilityFix)` and `disclose(advisory: string)`, each returning `Promise<VulnerabilityCaseDetail>`.\n- It retries once on a network failure or a 5xx, never on a 4xx, then rejects with `toApiError` of `@simpleerp/api-client`, as `src/api/triagesClient.ts` does. Advisories are encoded with `encodeURIComponent`.\n\n**3. `src/stores/vulnerabilityCaseList.ts`** exports `useVulnerabilityCaseListStore = defineStore('vulnerabilityCaseList', ...)`.\n- State: `client: VulnerabilitiesClient | null`, `rows: VulnerabilityCaseRow[]`, `total: number`, `facets`, `nextCursor: string | null`, `view: VulnerabilityCaseView` (default 'all'), `filters: { state?; severity?; exploited?: boolean }`, `status: 'idle' | 'loading' | 'ready' | 'error'`, `selected: string[]`.\n- Actions: `init(client)`, `load(): Promise<void>` (the first page), `loadMore(): Promise<void>`, `setView(view)`, `setFilter(name: 'state' | 'severity' | 'exploited', value)`, `clearFilters()`, `toggleSelected(advisory)`, and `newThisMonth(now: Date): number`, which reads `facets.disclosed_month` for the month of `now`.\n- It builds `createVulnerabilitiesClient()` when `init` was not called.\n\n**4. `src/stores/vulnerabilityCase.ts`** exports `useVulnerabilityCaseStore = defineStore('vulnerabilityCase', ...)`.\n- State: `client`, `detail: VulnerabilityCaseDetail | null`, `status: 'idle' | 'loading' | 'ready' | 'notFound' | 'error'`, `saving: boolean`, `actionError: unknown | null`.\n- Actions: `init(client)`, `load(advisory)`, `assess(assessment)`, `confirm(assessment)`, `close(reason)`, `sendReport(kind)`, `fix(fix)` and `disclose()`.\n- Each acts on `detail.case.advisory` and replaces `detail` with the answer. On failure it sets `actionError` and leaves `detail` unchanged, so what was typed stays on the screen.\n\n**5. Routes** go in `src/views/lists/listRoutes.ts`, never in `src/router/routes.ts`:\n- `{ path: '/vulnerability-cases', name: 'vulnerability-cases', component: VulnerabilityCasesListView, meta: { titleKey: 'vulnerabilities.list.title', roles: ['maintainer', 'hosting_engineer'] } }`;\n- `{ path: '/vulnerability-cases/:advisory', name: 'vulnerability-case', component: VulnerabilityCaseView, meta: { titleKey: 'vulnerabilities.case.title', roles: ['maintainer', 'hosting_engineer'] } }`.\n- The views are lazily imported from `src/views/lists/VulnerabilityCasesListView.vue` and `src/views/vulnerabilities/VulnerabilityCaseView.vue`.\n\n**6. Landmarks.**\n- The list, as on S-F25-L11:\n  - `region` 'KPI strip' and `region` 'Facets', each `aria-busy='true'` while loading;\n  - a `table` that is `aria-busy` while loading, with column headers from `vulnerabilities.list.column.*`;\n  - a `status` holding `vulnerabilities.list.resultCount`;\n  - a link 'vulnerabilities.list.open' on each row;\n  - facet checkboxes labelled with the value text and its count;\n  - chips with a remove button;\n  - a bulk bar when rows are selected, with the button 'vulnerabilities.list.export' (a CSV of the selected rows, made in the browser);\n  - the button 'vulnerabilities.list.new' for a maintainer only;\n  - the error state with 'vulnerabilities.list.retry'.\n- The case view:\n  - `h1` 'vulnerabilities.case.title';\n  - the severity and exploited fields;\n  - a `region` named 'vulnerabilities.case.deadlines', with one row per deadline: its label, 'vulnerabilities.case.due', 'vulnerabilities.case.sent' when done, and its status text. A row that is near or passed is styled as danger and carries the text 'vulnerabilities.case.status.near' or '...passed';\n  - the fix row;\n  - a state badge with 'vulnerabilities.state.<state>';\n  - the history as a timeline under 'vulnerabilities.case.history';\n  - buttons named with 'vulnerabilities.case.action.*', shown when the detail's `actions` hold them, and disabled for a hosting engineer, who also sees 'vulnerabilities.case.readOnly';\n  - offline: the existing `OfflineBanner` (`src/components/states/`, through `useConnection`) shows, and every button is disabled;\n  - loading: the frame and title at once, `PlaceholderRows` that are `aria-busy`, and `LoadProgress` after 1 s;\n  - the empty state 'vulnerabilities.case.empty' for a 404.\n\n**7. Locale files** `src/locales/en/vulnerabilities.json` and `src/locales/fr/vulnerabilities.json` hold the same keys, under one top key `vulnerabilities`:\n- `list.title`, `list.view.all`, `list.view.open`, `list.view.recentlyChanged`;\n- `list.column.advisory`, `.state`, `.notification`, `.fix`, `.disclosed`, `.severity`, `.exploited`;\n- `list.kpi.count`, `list.kpi.newThisMonth`;\n- `list.facet.state`, `.severity`, `.exploited`;\n- `list.resultCount` ('{count} of {total} results'), `list.noResult` ('Nothing matches these filters'), `list.clearFilters`, `list.empty`, `list.new`, `list.export`, `list.error`, `list.retry`, `list.open` ('Open');\n- `state.reported`, `.confirmed`, `.closed`, `.fixed`, `.disclosed`;\n- `severity.critical`, `.high`, `.medium`, `.low`;\n- `exploited.yes`, `exploited.no`;\n- `case.title` ('Vulnerability case (private)'), `case.severity`, `case.exploited`, `case.deadlines`;\n- `case.deadline.earlyWarning`, `.notification`, `.finalReport`, `.disclosure`;\n- `case.due` ('due {date}'), `case.sent` ('sent {date}');\n- `case.status.pending`, `.near`, `.passed`, `.done`;\n- `case.fix`, `case.fixReleased` ('{release} released {date}'), `case.release`, `case.releasedAt`, `case.failingTest`, `case.closureReason`;\n- `case.action.assess`, `.confirm`, `.close`, `.sendEarlyWarning`, `.sendNotification`, `.sendFinalReport`, `.fix`, `.disclose` ('Publish advisory');\n- `case.afterFix` ('(after the fix)'), `case.history`, `case.readOnly`, `case.empty`, `case.loading`, `case.error`, `case.refused`.",
    "wave": 3
  },
  {
    "id": "K22",
    "title": "Service: vulnerability case lifecycle",
    "agent": "implementer",
    "depends_on": [
      "K08",
      "K16",
      "K19",
      "K20",
      "K21"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/vulnerabilities/vulnerability_case_service.py",
      "backend/devops/src/erp_devops/service/vulnerabilities/exceptions/__init__.py",
      "backend/devops/src/erp_devops/service/vulnerabilities/exceptions/vulnerability_case_errors.py"
    ],
    "brief": "Implement `VulnerabilityCaseService`, the business rules of the vulnerability case, so that the tests of task K08 pass.\n\nReuse what exists:\n- the paging and cursor helpers follow `RequestService` (`_check_limit`, `_encode`, `_offset_of`, `_facets`);\n- the GitHub retry follows `RequestService._retry`, with no wait between tries, or the intake's configured wait if the tests allow it;\n- branch with `match`;\n- log every change at INFO, and every refusal at WARNING before the raise;\n- never log a closure reason or a failing-test link.\n\nThe service makes no call to the GitHub issues API, and has no issue repository at all (BR-F25-12, acceptance criterion 1). Nothing calls an EU platform: per the ticket's assumption, the early warning, the notification and the final report are recorded and dated on the case.\n\nSpecifications:\n- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md.\n- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md.\n- BR-F25-12 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md.\n- BR-F25-08 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md.\n- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md, E1.\n- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md.\n- S-F25-L12 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l12-vulnerability-cases.md.\n- Performance docs/specs/05-non-functional/performance.md.\n- Security page docs/technical/security/security.md.\n\nInterface (the tests and the code meet on it): `erp_devops.service.vulnerabilities.vulnerability_case_service.VulnerabilityCaseService(BaseService[VulnerabilityCaseDetail, str, VulnerabilityCaseOpening, VulnerabilityAssessment, VulnerabilityCaseFilter])`. Its base is `erp_devops.entities.base_service.BaseService`.\n\n- ClassVars: `RETRIES: ClassVar[int] = 2` (GitHub retries after the first try), `LIMIT_MIN: ClassVar[int] = 1`, `LIMIT_MAX: ClassVar[int] = 50`, `CURSOR_PREFIX: ClassVar[str] = 'o'`, `FACETS: ClassVar[Tuple[str, ...]] = ('state', 'severity', 'exploited', 'disclosed_month')`.\n- `def __init__(self, cases: VulnerabilityCaseRepository, advisories: VulnerabilityRepository, calculator: CraDeadlineCalculator, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None`. The clock defaults to `datetime.now(UTC)`.\n\n**What every change does:**\n- It writes a new version through `cases.update` with `changed_at = clock()` and `changed_by = by`, and logs at INFO.\n- It returns the `VulnerabilityCaseDetail` of the case.\n- An unknown advisory raises `SEVulnerabilityCaseNotFoundError`.\n- A state that does not allow the change raises `SEVulnerabilityCaseTransitionRefusedError`, unless a more specific error is named below.\n\n**The detail:** `case` is the latest version. `deadlines` is `calculator.deadlines(case, clock())`. `history` is `cases.history(advisory)`, oldest first. `actions` is `actions_of(case)`.\n\n**Sync method:**\n- `def actions_of(self, case: VulnerabilityCase) -> List[VulnerabilityCaseAction]`, by state:\n  - REPORTED: ASSESS, CONFIRM, CLOSE.\n  - CONFIRMED: ASSESS, FIX, plus SEND_EARLY_WARNING when exploited and not sent, plus SEND_NOTIFICATION when exploited, the early warning sent and the notification not sent.\n  - FIXED: DISCLOSE, plus each report the exploited case may still send.\n  - DISCLOSED: SEND_FINAL_REPORT when exploited and the final report is not sent; nothing otherwise.\n  - CLOSED: nothing.\n\n**Async methods:**\n- `async def open(self, payload: VulnerabilityCaseOpening, by: Optional[ActorRole]) -> VulnerabilityCaseDetail`: creates a REPORTED case with `reported_at = payload.reported_at` and `changed_at = clock()`. It is idempotent: an existing advisory returns its detail unchanged.\n- `async def create(self, payload: VulnerabilityCaseOpening) -> VulnerabilityCaseDetail`: `open(payload, None)`, for the intake.\n- `async def get(self, key: str) -> Optional[VulnerabilityCaseDetail]`: None when the advisory is unknown.\n- `async def update(self, key: str, change: VulnerabilityAssessment) -> VulnerabilityCaseDetail` and `async def delete(self, key: str) -> None`: always raise `SEOperationNotSupportedError`, because the case is changed only through its named transitions.\n- `async def assess(self, key: str, assessment: VulnerabilityAssessment, by: ActorRole) -> VulnerabilityCaseDetail`:\n  - allowed in REPORTED or CONFIRMED only; it sets `severity` and `exploited`;\n  - in REPORTED, `exploited_at` stays None;\n  - in CONFIRMED, setting `exploited` from false to true sets `exploited_at = clock()`;\n  - setting it from true to false clears `exploited_at`, and is refused with `SEVulnerabilityCaseReportRefusedError` once any report is sent.\n- `async def confirm(self, key: str, assessment: VulnerabilityAssessment, by: ActorRole) -> VulnerabilityCaseDetail`: moves REPORTED to CONFIRMED with `confirmed_at = clock()`, the severity and exploited of the assessment, and `exploited_at = clock()` when exploited.\n- `async def close(self, key: str, closure: VulnerabilityClosure, by: ActorRole) -> VulnerabilityCaseDetail`:\n  - moves REPORTED to CLOSED;\n  - first calls `advisories.update(key, GithubAdvisoryChange(state=GithubAdvisoryState.CLOSED))`, then saves `closed_at = clock()` and `closure_reason = closure.reason`;\n  - nothing is saved when GitHub fails.\n- `async def send_report(self, key: str, kind: VulnerabilityReportKind, by: ActorRole) -> VulnerabilityCaseDetail`. It refuses with `SEVulnerabilityCaseReportRefusedError` when:\n  - the case is not exploited, or is REPORTED or CLOSED;\n  - the report is already sent;\n  - it is NOTIFICATION before the early warning;\n  - it is FINAL_REPORT outside FIXED or DISCLOSED, or before the notification.\n  Otherwise it sets the matching `*_sent_at = clock()`. Nothing calls an EU platform: the report is recorded and dated.\n- `async def fix(self, key: str, fix: VulnerabilityFix, by: ActorRole) -> VulnerabilityCaseDetail`: moves CONFIRMED to FIXED, setting `fix = fix.release`, `fix_released_at = fix.released_at` and `failing_test = fix.failing_test`.\n- `async def disclose(self, key: str, by: ActorRole) -> VulnerabilityCaseDetail`:\n  - moves FIXED to DISCLOSED;\n  - from REPORTED or CONFIRMED it raises `SEVulnerabilityCaseDisclosureBeforeFixError` and calls GitHub not at all;\n  - from CLOSED or DISCLOSED it raises `SEVulnerabilityCaseTransitionRefusedError`;\n  - it calls `advisories.update(key, GithubAdvisoryChange(state=GithubAdvisoryState.PUBLISHED))`, then saves `disclosed_at = clock()`.\n- `async def list(self, query: VulnerabilityCaseFilter) -> ListPage`, where `ListPage` comes from `erp_devops.models.list_pages.list_page`:\n  - the view is 'all' or None (every case, `reported_at` newest first), 'open' (REPORTED, CONFIRMED or FIXED, same order), or 'recently-changed' (`changed_at` newest first);\n  - it then filters on `state`, `severity` and `exploited`;\n  - `facets` are counted on the filtered rows: `state`, `severity` (unset left out), `exploited` ('true' or 'false') and `disclosed_month` ('YYYY-MM' of `disclosed_at`, disclosed cases only);\n  - `total` is the filtered count;\n  - each item is `{'advisory', 'state', 'severity', 'exploited', 'notification_due', 'notification_sent_at', 'fix', 'disclosed_at', 'changed_at', 'attention'}`, JSON values. `attention` is true when a deadline is NEAR or PASSED;\n  - `next_cursor` is 'o<offset>', or None on the last page;\n  - a limit outside 1 to 50 raises `SEReadInvalidLimitError`, a bad cursor `SEReadInvalidCursorError`, and an unknown view `SEReadInvalidViewError`, all from `erp_devops.service.exceptions`.\n\n**GitHub retries:** a call that raises `SEGithubNotAnsweringError` is tried again, RETRIES times at most. The last failure raises `SEVulnerabilityCaseAdvisoryNotAnsweringError`. A `SEGithubRefusedError` or a `SESecretUnreadableError` raises `SEVulnerabilityCaseAdvisoryRefusedError`, with no retry. Both keep the cause.\n\n**Errors:** `erp_devops.service.vulnerabilities.exceptions`, grouped file `vulnerability_case_errors.py`. `SEVulnerabilityCaseError(Exception)` first, then its subclasses `SEVulnerabilityCaseAdvisoryNotAnsweringError`, `SEVulnerabilityCaseAdvisoryRefusedError`, `SEVulnerabilityCaseDisclosureBeforeFixError`, `SEVulnerabilityCaseNotFoundError`, `SEVulnerabilityCaseReportRefusedError` and `SEVulnerabilityCaseTransitionRefusedError`.\n\n**Imports it builds on:**\n- `VulnerabilityCase`, `VulnerabilityCaseDetail` and the enums of `erp_devops.models.vulnerabilities`;\n- `VulnerabilityCaseOpening`, `VulnerabilityAssessment`, `VulnerabilityClosure`, `VulnerabilityFix` and `VulnerabilityCaseFilter` of `erp_devops.models.vulnerabilities.changes`;\n- `VulnerabilityCaseRepository` of `erp_devops.storage.vulnerability.vulnerability_case_repository`;\n- `VulnerabilityRepository.update(key, GithubAdvisoryChange)`;\n- `CraDeadlineCalculator` of `erp_devops.service.vulnerabilities.cra_deadline_calculator`;\n- `ActorRole` of `erp_devops.models.audit.enums`.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/vulnerabilities/vulnerability_case_service -n 2` passes; `uv run ruff check backend/devops` and `uv run ruff format --check` on the files pass; `uv run mypy backend/devops/src` passes.",
    "interface": "`erp_devops.service.vulnerabilities.vulnerability_case_service.VulnerabilityCaseService(BaseService[VulnerabilityCaseDetail, str, VulnerabilityCaseOpening, VulnerabilityAssessment, VulnerabilityCaseFilter])`. Its base is `erp_devops.entities.base_service.BaseService`.\n\n- ClassVars: `RETRIES: ClassVar[int] = 2` (GitHub retries after the first try), `LIMIT_MIN: ClassVar[int] = 1`, `LIMIT_MAX: ClassVar[int] = 50`, `CURSOR_PREFIX: ClassVar[str] = 'o'`, `FACETS: ClassVar[Tuple[str, ...]] = ('state', 'severity', 'exploited', 'disclosed_month')`.\n- `def __init__(self, cases: VulnerabilityCaseRepository, advisories: VulnerabilityRepository, calculator: CraDeadlineCalculator, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None`. The clock defaults to `datetime.now(UTC)`.\n\n**What every change does:**\n- It writes a new version through `cases.update` with `changed_at = clock()` and `changed_by = by`, and logs at INFO.\n- It returns the `VulnerabilityCaseDetail` of the case.\n- An unknown advisory raises `SEVulnerabilityCaseNotFoundError`.\n- A state that does not allow the change raises `SEVulnerabilityCaseTransitionRefusedError`, unless a more specific error is named below.\n\n**The detail:** `case` is the latest version. `deadlines` is `calculator.deadlines(case, clock())`. `history` is `cases.history(advisory)`, oldest first. `actions` is `actions_of(case)`.\n\n**Sync method:**\n- `def actions_of(self, case: VulnerabilityCase) -> List[VulnerabilityCaseAction]`, by state:\n  - REPORTED: ASSESS, CONFIRM, CLOSE.\n  - CONFIRMED: ASSESS, FIX, plus SEND_EARLY_WARNING when exploited and not sent, plus SEND_NOTIFICATION when exploited, the early warning sent and the notification not sent.\n  - FIXED: DISCLOSE, plus each report the exploited case may still send.\n  - DISCLOSED: SEND_FINAL_REPORT when exploited and the final report is not sent; nothing otherwise.\n  - CLOSED: nothing.\n\n**Async methods:**\n- `async def open(self, payload: VulnerabilityCaseOpening, by: Optional[ActorRole]) -> VulnerabilityCaseDetail`: creates a REPORTED case with `reported_at = payload.reported_at` and `changed_at = clock()`. It is idempotent: an existing advisory returns its detail unchanged.\n- `async def create(self, payload: VulnerabilityCaseOpening) -> VulnerabilityCaseDetail`: `open(payload, None)`, for the intake.\n- `async def get(self, key: str) -> Optional[VulnerabilityCaseDetail]`: None when the advisory is unknown.\n- `async def update(self, key: str, change: VulnerabilityAssessment) -> VulnerabilityCaseDetail` and `async def delete(self, key: str) -> None`: always raise `SEOperationNotSupportedError`, because the case is changed only through its named transitions.\n- `async def assess(self, key: str, assessment: VulnerabilityAssessment, by: ActorRole) -> VulnerabilityCaseDetail`:\n  - allowed in REPORTED or CONFIRMED only; it sets `severity` and `exploited`;\n  - in REPORTED, `exploited_at` stays None;\n  - in CONFIRMED, setting `exploited` from false to true sets `exploited_at = clock()`;\n  - setting it from true to false clears `exploited_at`, and is refused with `SEVulnerabilityCaseReportRefusedError` once any report is sent.\n- `async def confirm(self, key: str, assessment: VulnerabilityAssessment, by: ActorRole) -> VulnerabilityCaseDetail`: moves REPORTED to CONFIRMED with `confirmed_at = clock()`, the severity and exploited of the assessment, and `exploited_at = clock()` when exploited.\n- `async def close(self, key: str, closure: VulnerabilityClosure, by: ActorRole) -> VulnerabilityCaseDetail`:\n  - moves REPORTED to CLOSED;\n  - first calls `advisories.update(key, GithubAdvisoryChange(state=GithubAdvisoryState.CLOSED))`, then saves `closed_at = clock()` and `closure_reason = closure.reason`;\n  - nothing is saved when GitHub fails.\n- `async def send_report(self, key: str, kind: VulnerabilityReportKind, by: ActorRole) -> VulnerabilityCaseDetail`. It refuses with `SEVulnerabilityCaseReportRefusedError` when:\n  - the case is not exploited, or is REPORTED or CLOSED;\n  - the report is already sent;\n  - it is NOTIFICATION before the early warning;\n  - it is FINAL_REPORT outside FIXED or DISCLOSED, or before the notification.\n  Otherwise it sets the matching `*_sent_at = clock()`. Nothing calls an EU platform: the report is recorded and dated.\n- `async def fix(self, key: str, fix: VulnerabilityFix, by: ActorRole) -> VulnerabilityCaseDetail`: moves CONFIRMED to FIXED, setting `fix = fix.release`, `fix_released_at = fix.released_at` and `failing_test = fix.failing_test`.\n- `async def disclose(self, key: str, by: ActorRole) -> VulnerabilityCaseDetail`:\n  - moves FIXED to DISCLOSED;\n  - from REPORTED or CONFIRMED it raises `SEVulnerabilityCaseDisclosureBeforeFixError` and calls GitHub not at all;\n  - from CLOSED or DISCLOSED it raises `SEVulnerabilityCaseTransitionRefusedError`;\n  - it calls `advisories.update(key, GithubAdvisoryChange(state=GithubAdvisoryState.PUBLISHED))`, then saves `disclosed_at = clock()`.\n- `async def list(self, query: VulnerabilityCaseFilter) -> ListPage`, where `ListPage` comes from `erp_devops.models.list_pages.list_page`:\n  - the view is 'all' or None (every case, `reported_at` newest first), 'open' (REPORTED, CONFIRMED or FIXED, same order), or 'recently-changed' (`changed_at` newest first);\n  - it then filters on `state`, `severity` and `exploited`;\n  - `facets` are counted on the filtered rows: `state`, `severity` (unset left out), `exploited` ('true' or 'false') and `disclosed_month` ('YYYY-MM' of `disclosed_at`, disclosed cases only);\n  - `total` is the filtered count;\n  - each item is `{'advisory', 'state', 'severity', 'exploited', 'notification_due', 'notification_sent_at', 'fix', 'disclosed_at', 'changed_at', 'attention'}`, JSON values. `attention` is true when a deadline is NEAR or PASSED;\n  - `next_cursor` is 'o<offset>', or None on the last page;\n  - a limit outside 1 to 50 raises `SEReadInvalidLimitError`, a bad cursor `SEReadInvalidCursorError`, and an unknown view `SEReadInvalidViewError`, all from `erp_devops.service.exceptions`.\n\n**GitHub retries:** a call that raises `SEGithubNotAnsweringError` is tried again, RETRIES times at most. The last failure raises `SEVulnerabilityCaseAdvisoryNotAnsweringError`. A `SEGithubRefusedError` or a `SESecretUnreadableError` raises `SEVulnerabilityCaseAdvisoryRefusedError`, with no retry. Both keep the cause.\n\n**Errors:** `erp_devops.service.vulnerabilities.exceptions`, grouped file `vulnerability_case_errors.py`. `SEVulnerabilityCaseError(Exception)` first, then its subclasses `SEVulnerabilityCaseAdvisoryNotAnsweringError`, `SEVulnerabilityCaseAdvisoryRefusedError`, `SEVulnerabilityCaseDisclosureBeforeFixError`, `SEVulnerabilityCaseNotFoundError`, `SEVulnerabilityCaseReportRefusedError` and `SEVulnerabilityCaseTransitionRefusedError`.\n\n**Imports it builds on:**\n- `VulnerabilityCase`, `VulnerabilityCaseDetail` and the enums of `erp_devops.models.vulnerabilities`;\n- `VulnerabilityCaseOpening`, `VulnerabilityAssessment`, `VulnerabilityClosure`, `VulnerabilityFix` and `VulnerabilityCaseFilter` of `erp_devops.models.vulnerabilities.changes`;\n- `VulnerabilityCaseRepository` of `erp_devops.storage.vulnerability.vulnerability_case_repository`;\n- `VulnerabilityRepository.update(key, GithubAdvisoryChange)`;\n- `CraDeadlineCalculator` of `erp_devops.service.vulnerabilities.cra_deadline_calculator`;\n- `ActorRole` of `erp_devops.models.audit.enums`.",
    "wave": 4
  },
  {
    "id": "K30",
    "title": "Front end: S-F25-L12 Vulnerability cases list view",
    "agent": "frontend-implementer",
    "depends_on": [
      "K13",
      "K28",
      "K29"
    ],
    "files": [
      "frontend/devops/src/views/lists/VulnerabilityCasesListView.vue"
    ],
    "brief": "Build the S-F25-L12 aggregated list of the vulnerability cases. Follow `frontend/devops/src/views/triages/TriagesListView.vue` and `AggregatedList.vue`, and the landmarks of the interface, so that `e2e/lists/vulnerability-cases.e2e.ts` of task K13 passes once the route exists (task K32).\n\nWhat to build:\n- **KPI strip:** the count, and new this month by disclosed, from `facets.disclosed_month`.\n- **Saved views:** All, Open, Recently changed.\n- **Facets:** State, Severity, Exploited, each with its count. Facets other than these three are left out, because they need related records the service does not yet serve.\n- **Filter chips**, each with a remove button.\n- **Table columns:** Advisory, State badge, Notification, Fix, Disclosed, Severity, Exploited. A row whose `attention` is true is shown in red, with text.\n- **Open >** on each row.\n- **New**, for a maintainer only, from the current roles store. It asks for the advisory and the reported date, then opens the case.\n- **Bulk bar** with Export: a CSV of the selected visible rows, made in the browser.\n- **States:** Loading placeholders, No result with Clear filters, Empty, Error with Retry.\n- **Phone:** the table scrolls sideways and the facet panel becomes a drawer.\n\nNot built (assumption, recorded in the plan): bulk Change state, Tag, Delete, Ask about this list, the plain-words filter, and pinning or the C-09 chart.\n\nAccessibility: named landmarks, the result count announced, and every state also given as text.\n\nSpecifications:\n- S-F25-L12 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l12-vulnerability-cases.md.\n- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md.\n- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md: the permissions.\n- Performance docs/specs/05-non-functional/performance.md.\n- Security docs/specs/05-non-functional/security.md.\n\nInterface (the tests and the code meet on it): Front end `frontend/devops`, the closed DevOps console.\n\n**Wire API of the devops service** (snake_case JSON; errors are problem+json: 403 for a role not allowed, 404 for an unknown advisory, 409 for a refused transition, 422 for an invalid body, 502 or 503 when GitHub fails):\n- `GET /v1/vulnerability-cases?view&state&severity&exploited&cursor&limit`:\n  - `view` is 'all', 'open' or 'recently-changed', and `limit` is 50 at most;\n  - answers `{items: [{advisory, state, severity|null, exploited, notification_due|null, notification_sent_at|null, fix|null, disclosed_at|null, changed_at, attention}], next_cursor|null, total, facets: {state: {...}, severity: {...}, exploited: {'true': n, 'false': n}, disclosed_month: {'YYYY-MM': n}}}`.\n- `POST /v1/vulnerability-cases` with `{advisory, reported_at}`: answers 201 with the detail.\n- `GET /v1/vulnerability-cases/{advisory}` answers the detail: `{case: {advisory, state, severity|null, exploited, reported_at, confirmed_at, exploited_at, closed_at, closure_reason, fix, fix_released_at, failing_test, early_warning_sent_at, notification_sent_at, final_report_sent_at, disclosed_at, changed_at, changed_by|null}, deadlines: [{kind, due, done_at|null, status}], history: [case, ...], actions: [action, ...]}`.\n- `PATCH /v1/vulnerability-cases/{advisory}` with `{severity, exploited}`.\n- `POST /v1/vulnerability-cases/{advisory}/confirm` with `{severity, exploited}`.\n- `POST .../close` with `{reason}`.\n- `POST .../reports/{early-warning|notification|final-report}`.\n- `POST .../fix` with `{release, released_at, failing_test}`.\n- `POST .../disclose`.\n- Each change answers the detail.\n\n**Values:**\n- state: 'reported', 'confirmed', 'closed', 'fixed', 'disclosed';\n- severity: 'critical', 'high', 'medium', 'low';\n- deadline kind: 'early-warning', 'notification', 'final-report', 'disclosure';\n- deadline status: 'pending', 'near', 'passed', 'done';\n- actions: 'assess', 'confirm', 'close', 'send-early-warning', 'send-notification', 'send-final-report', 'fix', 'disclose'.\n\n**1. `src/api/types/vulnerabilities.ts`** exports:\n- The string unions `VulnerabilityCaseState`, `VulnerabilitySeverity`, `VulnerabilityDeadlineKind`, `VulnerabilityDeadlineStatus`, `VulnerabilityReportKind` ('early-warning' | 'notification' | 'final-report'), `VulnerabilityCaseAction` and `VulnerabilityCaseView` ('all' | 'open' | 'recently-changed').\n- `interface VulnerabilityCase`, the camelCase fields of `case`: `advisory`, `state`, `severity: VulnerabilitySeverity | null`, `exploited: boolean`, `reportedAt: string`, `confirmedAt`, `exploitedAt`, `closedAt`, `closureReason`, `fix`, `fixReleasedAt`, `failingTest`, `earlyWarningSentAt`, `notificationSentAt`, `finalReportSentAt` and `disclosedAt` (each `string | null`), `changedAt: string`, `changedBy: string | null`.\n- `interface VulnerabilityDeadline { kind; due: string; doneAt: string | null; status }`.\n- `interface VulnerabilityCaseDetail { case: VulnerabilityCase; deadlines: VulnerabilityDeadline[]; history: VulnerabilityCase[]; actions: VulnerabilityCaseAction[] }`.\n- `interface VulnerabilityCaseRow { advisory; state; severity: ... | null; exploited: boolean; notificationDue: string | null; notificationSentAt: string | null; fix: string | null; disclosedAt: string | null; changedAt: string; attention: boolean }`.\n- `interface VulnerabilityCasePage { items: VulnerabilityCaseRow[]; total: number; facets: Record<string, Record<string, number>>; nextCursor: string | null }`.\n- `interface VulnerabilityCaseQuery { view?; state?; severity?; exploited?: boolean; cursor?: string; limit?: number }`.\n- `interface VulnerabilityAssessment { severity: VulnerabilitySeverity; exploited: boolean }`.\n- `interface VulnerabilityFix { release: string; releasedAt: string; failingTest: string }`.\n- `interface VulnerabilitiesClientOptions { baseUrl?: string; fetch?: typeof fetch }`.\n- The snake_case wire types.\n\n**2. `src/api/vulnerabilitiesClient.ts`** exports `interface VulnerabilitiesClient` and `function createVulnerabilitiesClient(options?: VulnerabilitiesClientOptions): VulnerabilitiesClient`.\n- The client's methods:\n  - `listCases(query: VulnerabilityCaseQuery): Promise<VulnerabilityCasePage>` sends limit 50 by default.\n  - `getCase(advisory: string): Promise<VulnerabilityCaseDetail>`.\n  - `openCase(advisory: string, reportedAt: string): Promise<VulnerabilityCaseDetail>`.\n  - `assess(advisory: string, assessment: VulnerabilityAssessment)`, `confirm(advisory: string, assessment: VulnerabilityAssessment)`, `close(advisory: string, reason: string)`, `sendReport(advisory: string, kind: VulnerabilityReportKind)`, `fix(advisory: string, fix: VulnerabilityFix)` and `disclose(advisory: string)`, each returning `Promise<VulnerabilityCaseDetail>`.\n- It retries once on a network failure or a 5xx, never on a 4xx, then rejects with `toApiError` of `@simpleerp/api-client`, as `src/api/triagesClient.ts` does. Advisories are encoded with `encodeURIComponent`.\n\n**3. `src/stores/vulnerabilityCaseList.ts`** exports `useVulnerabilityCaseListStore = defineStore('vulnerabilityCaseList', ...)`.\n- State: `client: VulnerabilitiesClient | null`, `rows: VulnerabilityCaseRow[]`, `total: number`, `facets`, `nextCursor: string | null`, `view: VulnerabilityCaseView` (default 'all'), `filters: { state?; severity?; exploited?: boolean }`, `status: 'idle' | 'loading' | 'ready' | 'error'`, `selected: string[]`.\n- Actions: `init(client)`, `load(): Promise<void>` (the first page), `loadMore(): Promise<void>`, `setView(view)`, `setFilter(name: 'state' | 'severity' | 'exploited', value)`, `clearFilters()`, `toggleSelected(advisory)`, and `newThisMonth(now: Date): number`, which reads `facets.disclosed_month` for the month of `now`.\n- It builds `createVulnerabilitiesClient()` when `init` was not called.\n\n**4. `src/stores/vulnerabilityCase.ts`** exports `useVulnerabilityCaseStore = defineStore('vulnerabilityCase', ...)`.\n- State: `client`, `detail: VulnerabilityCaseDetail | null`, `status: 'idle' | 'loading' | 'ready' | 'notFound' | 'error'`, `saving: boolean`, `actionError: unknown | null`.\n- Actions: `init(client)`, `load(advisory)`, `assess(assessment)`, `confirm(assessment)`, `close(reason)`, `sendReport(kind)`, `fix(fix)` and `disclose()`.\n- Each acts on `detail.case.advisory` and replaces `detail` with the answer. On failure it sets `actionError` and leaves `detail` unchanged, so what was typed stays on the screen.\n\n**5. Routes** go in `src/views/lists/listRoutes.ts`, never in `src/router/routes.ts`:\n- `{ path: '/vulnerability-cases', name: 'vulnerability-cases', component: VulnerabilityCasesListView, meta: { titleKey: 'vulnerabilities.list.title', roles: ['maintainer', 'hosting_engineer'] } }`;\n- `{ path: '/vulnerability-cases/:advisory', name: 'vulnerability-case', component: VulnerabilityCaseView, meta: { titleKey: 'vulnerabilities.case.title', roles: ['maintainer', 'hosting_engineer'] } }`.\n- The views are lazily imported from `src/views/lists/VulnerabilityCasesListView.vue` and `src/views/vulnerabilities/VulnerabilityCaseView.vue`.\n\n**6. Landmarks.**\n- The list, as on S-F25-L11:\n  - `region` 'KPI strip' and `region` 'Facets', each `aria-busy='true'` while loading;\n  - a `table` that is `aria-busy` while loading, with column headers from `vulnerabilities.list.column.*`;\n  - a `status` holding `vulnerabilities.list.resultCount`;\n  - a link 'vulnerabilities.list.open' on each row;\n  - facet checkboxes labelled with the value text and its count;\n  - chips with a remove button;\n  - a bulk bar when rows are selected, with the button 'vulnerabilities.list.export' (a CSV of the selected rows, made in the browser);\n  - the button 'vulnerabilities.list.new' for a maintainer only;\n  - the error state with 'vulnerabilities.list.retry'.\n- The case view:\n  - `h1` 'vulnerabilities.case.title';\n  - the severity and exploited fields;\n  - a `region` named 'vulnerabilities.case.deadlines', with one row per deadline: its label, 'vulnerabilities.case.due', 'vulnerabilities.case.sent' when done, and its status text. A row that is near or passed is styled as danger and carries the text 'vulnerabilities.case.status.near' or '...passed';\n  - the fix row;\n  - a state badge with 'vulnerabilities.state.<state>';\n  - the history as a timeline under 'vulnerabilities.case.history';\n  - buttons named with 'vulnerabilities.case.action.*', shown when the detail's `actions` hold them, and disabled for a hosting engineer, who also sees 'vulnerabilities.case.readOnly';\n  - offline: the existing `OfflineBanner` (`src/components/states/`, through `useConnection`) shows, and every button is disabled;\n  - loading: the frame and title at once, `PlaceholderRows` that are `aria-busy`, and `LoadProgress` after 1 s;\n  - the empty state 'vulnerabilities.case.empty' for a 404.\n\n**7. Locale files** `src/locales/en/vulnerabilities.json` and `src/locales/fr/vulnerabilities.json` hold the same keys, under one top key `vulnerabilities`:\n- `list.title`, `list.view.all`, `list.view.open`, `list.view.recentlyChanged`;\n- `list.column.advisory`, `.state`, `.notification`, `.fix`, `.disclosed`, `.severity`, `.exploited`;\n- `list.kpi.count`, `list.kpi.newThisMonth`;\n- `list.facet.state`, `.severity`, `.exploited`;\n- `list.resultCount` ('{count} of {total} results'), `list.noResult` ('Nothing matches these filters'), `list.clearFilters`, `list.empty`, `list.new`, `list.export`, `list.error`, `list.retry`, `list.open` ('Open');\n- `state.reported`, `.confirmed`, `.closed`, `.fixed`, `.disclosed`;\n- `severity.critical`, `.high`, `.medium`, `.low`;\n- `exploited.yes`, `exploited.no`;\n- `case.title` ('Vulnerability case (private)'), `case.severity`, `case.exploited`, `case.deadlines`;\n- `case.deadline.earlyWarning`, `.notification`, `.finalReport`, `.disclosure`;\n- `case.due` ('due {date}'), `case.sent` ('sent {date}');\n- `case.status.pending`, `.near`, `.passed`, `.done`;\n- `case.fix`, `case.fixReleased` ('{release} released {date}'), `case.release`, `case.releasedAt`, `case.failingTest`, `case.closureReason`;\n- `case.action.assess`, `.confirm`, `.close`, `.sendEarlyWarning`, `.sendNotification`, `.sendFinalReport`, `.fix`, `.disclose` ('Publish advisory');\n- `case.afterFix` ('(after the fix)'), `case.history`, `case.readOnly`, `case.empty`, `case.loading`, `case.error`, `case.refused`.",
    "done_when": "`pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass; `pnpm --filter ./frontend/devops exec vitest run` passes; the list tests of `e2e/lists/vulnerability-cases.e2e.ts` pass once task K32 adds the route (checked in K32).",
    "interface": "Front end `frontend/devops`, the closed DevOps console.\n\n**Wire API of the devops service** (snake_case JSON; errors are problem+json: 403 for a role not allowed, 404 for an unknown advisory, 409 for a refused transition, 422 for an invalid body, 502 or 503 when GitHub fails):\n- `GET /v1/vulnerability-cases?view&state&severity&exploited&cursor&limit`:\n  - `view` is 'all', 'open' or 'recently-changed', and `limit` is 50 at most;\n  - answers `{items: [{advisory, state, severity|null, exploited, notification_due|null, notification_sent_at|null, fix|null, disclosed_at|null, changed_at, attention}], next_cursor|null, total, facets: {state: {...}, severity: {...}, exploited: {'true': n, 'false': n}, disclosed_month: {'YYYY-MM': n}}}`.\n- `POST /v1/vulnerability-cases` with `{advisory, reported_at}`: answers 201 with the detail.\n- `GET /v1/vulnerability-cases/{advisory}` answers the detail: `{case: {advisory, state, severity|null, exploited, reported_at, confirmed_at, exploited_at, closed_at, closure_reason, fix, fix_released_at, failing_test, early_warning_sent_at, notification_sent_at, final_report_sent_at, disclosed_at, changed_at, changed_by|null}, deadlines: [{kind, due, done_at|null, status}], history: [case, ...], actions: [action, ...]}`.\n- `PATCH /v1/vulnerability-cases/{advisory}` with `{severity, exploited}`.\n- `POST /v1/vulnerability-cases/{advisory}/confirm` with `{severity, exploited}`.\n- `POST .../close` with `{reason}`.\n- `POST .../reports/{early-warning|notification|final-report}`.\n- `POST .../fix` with `{release, released_at, failing_test}`.\n- `POST .../disclose`.\n- Each change answers the detail.\n\n**Values:**\n- state: 'reported', 'confirmed', 'closed', 'fixed', 'disclosed';\n- severity: 'critical', 'high', 'medium', 'low';\n- deadline kind: 'early-warning', 'notification', 'final-report', 'disclosure';\n- deadline status: 'pending', 'near', 'passed', 'done';\n- actions: 'assess', 'confirm', 'close', 'send-early-warning', 'send-notification', 'send-final-report', 'fix', 'disclose'.\n\n**1. `src/api/types/vulnerabilities.ts`** exports:\n- The string unions `VulnerabilityCaseState`, `VulnerabilitySeverity`, `VulnerabilityDeadlineKind`, `VulnerabilityDeadlineStatus`, `VulnerabilityReportKind` ('early-warning' | 'notification' | 'final-report'), `VulnerabilityCaseAction` and `VulnerabilityCaseView` ('all' | 'open' | 'recently-changed').\n- `interface VulnerabilityCase`, the camelCase fields of `case`: `advisory`, `state`, `severity: VulnerabilitySeverity | null`, `exploited: boolean`, `reportedAt: string`, `confirmedAt`, `exploitedAt`, `closedAt`, `closureReason`, `fix`, `fixReleasedAt`, `failingTest`, `earlyWarningSentAt`, `notificationSentAt`, `finalReportSentAt` and `disclosedAt` (each `string | null`), `changedAt: string`, `changedBy: string | null`.\n- `interface VulnerabilityDeadline { kind; due: string; doneAt: string | null; status }`.\n- `interface VulnerabilityCaseDetail { case: VulnerabilityCase; deadlines: VulnerabilityDeadline[]; history: VulnerabilityCase[]; actions: VulnerabilityCaseAction[] }`.\n- `interface VulnerabilityCaseRow { advisory; state; severity: ... | null; exploited: boolean; notificationDue: string | null; notificationSentAt: string | null; fix: string | null; disclosedAt: string | null; changedAt: string; attention: boolean }`.\n- `interface VulnerabilityCasePage { items: VulnerabilityCaseRow[]; total: number; facets: Record<string, Record<string, number>>; nextCursor: string | null }`.\n- `interface VulnerabilityCaseQuery { view?; state?; severity?; exploited?: boolean; cursor?: string; limit?: number }`.\n- `interface VulnerabilityAssessment { severity: VulnerabilitySeverity; exploited: boolean }`.\n- `interface VulnerabilityFix { release: string; releasedAt: string; failingTest: string }`.\n- `interface VulnerabilitiesClientOptions { baseUrl?: string; fetch?: typeof fetch }`.\n- The snake_case wire types.\n\n**2. `src/api/vulnerabilitiesClient.ts`** exports `interface VulnerabilitiesClient` and `function createVulnerabilitiesClient(options?: VulnerabilitiesClientOptions): VulnerabilitiesClient`.\n- The client's methods:\n  - `listCases(query: VulnerabilityCaseQuery): Promise<VulnerabilityCasePage>` sends limit 50 by default.\n  - `getCase(advisory: string): Promise<VulnerabilityCaseDetail>`.\n  - `openCase(advisory: string, reportedAt: string): Promise<VulnerabilityCaseDetail>`.\n  - `assess(advisory: string, assessment: VulnerabilityAssessment)`, `confirm(advisory: string, assessment: VulnerabilityAssessment)`, `close(advisory: string, reason: string)`, `sendReport(advisory: string, kind: VulnerabilityReportKind)`, `fix(advisory: string, fix: VulnerabilityFix)` and `disclose(advisory: string)`, each returning `Promise<VulnerabilityCaseDetail>`.\n- It retries once on a network failure or a 5xx, never on a 4xx, then rejects with `toApiError` of `@simpleerp/api-client`, as `src/api/triagesClient.ts` does. Advisories are encoded with `encodeURIComponent`.\n\n**3. `src/stores/vulnerabilityCaseList.ts`** exports `useVulnerabilityCaseListStore = defineStore('vulnerabilityCaseList', ...)`.\n- State: `client: VulnerabilitiesClient | null`, `rows: VulnerabilityCaseRow[]`, `total: number`, `facets`, `nextCursor: string | null`, `view: VulnerabilityCaseView` (default 'all'), `filters: { state?; severity?; exploited?: boolean }`, `status: 'idle' | 'loading' | 'ready' | 'error'`, `selected: string[]`.\n- Actions: `init(client)`, `load(): Promise<void>` (the first page), `loadMore(): Promise<void>`, `setView(view)`, `setFilter(name: 'state' | 'severity' | 'exploited', value)`, `clearFilters()`, `toggleSelected(advisory)`, and `newThisMonth(now: Date): number`, which reads `facets.disclosed_month` for the month of `now`.\n- It builds `createVulnerabilitiesClient()` when `init` was not called.\n\n**4. `src/stores/vulnerabilityCase.ts`** exports `useVulnerabilityCaseStore = defineStore('vulnerabilityCase', ...)`.\n- State: `client`, `detail: VulnerabilityCaseDetail | null`, `status: 'idle' | 'loading' | 'ready' | 'notFound' | 'error'`, `saving: boolean`, `actionError: unknown | null`.\n- Actions: `init(client)`, `load(advisory)`, `assess(assessment)`, `confirm(assessment)`, `close(reason)`, `sendReport(kind)`, `fix(fix)` and `disclose()`.\n- Each acts on `detail.case.advisory` and replaces `detail` with the answer. On failure it sets `actionError` and leaves `detail` unchanged, so what was typed stays on the screen.\n\n**5. Routes** go in `src/views/lists/listRoutes.ts`, never in `src/router/routes.ts`:\n- `{ path: '/vulnerability-cases', name: 'vulnerability-cases', component: VulnerabilityCasesListView, meta: { titleKey: 'vulnerabilities.list.title', roles: ['maintainer', 'hosting_engineer'] } }`;\n- `{ path: '/vulnerability-cases/:advisory', name: 'vulnerability-case', component: VulnerabilityCaseView, meta: { titleKey: 'vulnerabilities.case.title', roles: ['maintainer', 'hosting_engineer'] } }`.\n- The views are lazily imported from `src/views/lists/VulnerabilityCasesListView.vue` and `src/views/vulnerabilities/VulnerabilityCaseView.vue`.\n\n**6. Landmarks.**\n- The list, as on S-F25-L11:\n  - `region` 'KPI strip' and `region` 'Facets', each `aria-busy='true'` while loading;\n  - a `table` that is `aria-busy` while loading, with column headers from `vulnerabilities.list.column.*`;\n  - a `status` holding `vulnerabilities.list.resultCount`;\n  - a link 'vulnerabilities.list.open' on each row;\n  - facet checkboxes labelled with the value text and its count;\n  - chips with a remove button;\n  - a bulk bar when rows are selected, with the button 'vulnerabilities.list.export' (a CSV of the selected rows, made in the browser);\n  - the button 'vulnerabilities.list.new' for a maintainer only;\n  - the error state with 'vulnerabilities.list.retry'.\n- The case view:\n  - `h1` 'vulnerabilities.case.title';\n  - the severity and exploited fields;\n  - a `region` named 'vulnerabilities.case.deadlines', with one row per deadline: its label, 'vulnerabilities.case.due', 'vulnerabilities.case.sent' when done, and its status text. A row that is near or passed is styled as danger and carries the text 'vulnerabilities.case.status.near' or '...passed';\n  - the fix row;\n  - a state badge with 'vulnerabilities.state.<state>';\n  - the history as a timeline under 'vulnerabilities.case.history';\n  - buttons named with 'vulnerabilities.case.action.*', shown when the detail's `actions` hold them, and disabled for a hosting engineer, who also sees 'vulnerabilities.case.readOnly';\n  - offline: the existing `OfflineBanner` (`src/components/states/`, through `useConnection`) shows, and every button is disabled;\n  - loading: the frame and title at once, `PlaceholderRows` that are `aria-busy`, and `LoadProgress` after 1 s;\n  - the empty state 'vulnerabilities.case.empty' for a 404.\n\n**7. Locale files** `src/locales/en/vulnerabilities.json` and `src/locales/fr/vulnerabilities.json` hold the same keys, under one top key `vulnerabilities`:\n- `list.title`, `list.view.all`, `list.view.open`, `list.view.recentlyChanged`;\n- `list.column.advisory`, `.state`, `.notification`, `.fix`, `.disclosed`, `.severity`, `.exploited`;\n- `list.kpi.count`, `list.kpi.newThisMonth`;\n- `list.facet.state`, `.severity`, `.exploited`;\n- `list.resultCount` ('{count} of {total} results'), `list.noResult` ('Nothing matches these filters'), `list.clearFilters`, `list.empty`, `list.new`, `list.export`, `list.error`, `list.retry`, `list.open` ('Open');\n- `state.reported`, `.confirmed`, `.closed`, `.fixed`, `.disclosed`;\n- `severity.critical`, `.high`, `.medium`, `.low`;\n- `exploited.yes`, `exploited.no`;\n- `case.title` ('Vulnerability case (private)'), `case.severity`, `case.exploited`, `case.deadlines`;\n- `case.deadline.earlyWarning`, `.notification`, `.finalReport`, `.disclosure`;\n- `case.due` ('due {date}'), `case.sent` ('sent {date}');\n- `case.status.pending`, `.near`, `.passed`, `.done`;\n- `case.fix`, `case.fixReleased` ('{release} released {date}'), `case.release`, `case.releasedAt`, `case.failingTest`, `case.closureReason`;\n- `case.action.assess`, `.confirm`, `.close`, `.sendEarlyWarning`, `.sendNotification`, `.sendFinalReport`, `.fix`, `.disclose` ('Publish advisory');\n- `case.afterFix` ('(after the fix)'), `case.history`, `case.readOnly`, `case.empty`, `case.loading`, `case.error`, `case.refused`.",
    "wave": 4
  },
  {
    "id": "K31",
    "title": "Front end: S-F25-22 Vulnerability case view",
    "agent": "frontend-implementer",
    "depends_on": [
      "K13",
      "K28",
      "K29"
    ],
    "files": [
      "frontend/devops/src/views/vulnerabilities/VulnerabilityCaseView.vue",
      "frontend/devops/src/views/vulnerabilities/VulnerabilityDeadlineRows.vue",
      "frontend/devops/src/views/vulnerabilities/VulnerabilityCaseActions.vue"
    ],
    "brief": "Build the S-F25-22 vulnerability case screen, following its wireframe, its four state mock-ups (`docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-22-vulnerability-case-{empty-desktop,loading-desktop,read-only-desktop,offline-phone}.html`) and the landmarks of the interface, so that `e2e/vulnerabilities/vulnerability-case.e2e.ts` of task K13 passes once the route exists (task K32).\n\nWhat the screen shows:\n- **Header:** 'Vulnerability case (private)', the severity, exploited yes or no, and the state badge.\n- **`VulnerabilityDeadlineRows.vue`:** one row per deadline (early warning, notification, final report, disclosure), each with its due date, its sent date and its status text. A near or passed deadline shows in red with text (the Error state).\n- **The fix row:** '3.4.1 released 2026-11-14'.\n- **The history**, as a C-14 timeline.\n- **`VulnerabilityCaseActions.vue`:** the actions of the detail's `actions`:\n  - Confirm and Assess, with severity and exploited;\n  - Close, with a reason;\n  - the three Send buttons;\n  - Fix, with the release, the released date and the failing-test link (BR-F25-08);\n  - Publish advisory '(after the fix)'.\n\nRules for the actions:\n- They are disabled for a hosting engineer, who also sees the read-only notice.\n- When offline, the `OfflineBanner` shows, every action is disabled, and nothing is queued.\n- Loading shows the frame and the title at once with placeholder rows, and LoadProgress after 1 s.\n- A 404 shows the empty state.\n- A refused action (409) or a GitHub failure shows the error and keeps what was typed.\n\nUse the existing `src/components/states/` components and `src/composables/useConnection.ts`, and the current roles store `src/stores/currentRoles.ts`.\n\nAccessibility: keyboard order follows the reading order, every control has a visible label, states are given as text, and status changes are announced.\n\nSpecifications:\n- S-F25-22 docs/specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md.\n- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md.\n- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md.\n- BR-F25-08 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md.\n- BR-F25-12 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md.\n- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md.\n- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md.\n- Performance docs/specs/05-non-functional/performance.md.\n\nInterface (the tests and the code meet on it): Front end `frontend/devops`, the closed DevOps console.\n\n**Wire API of the devops service** (snake_case JSON; errors are problem+json: 403 for a role not allowed, 404 for an unknown advisory, 409 for a refused transition, 422 for an invalid body, 502 or 503 when GitHub fails):\n- `GET /v1/vulnerability-cases?view&state&severity&exploited&cursor&limit`:\n  - `view` is 'all', 'open' or 'recently-changed', and `limit` is 50 at most;\n  - answers `{items: [{advisory, state, severity|null, exploited, notification_due|null, notification_sent_at|null, fix|null, disclosed_at|null, changed_at, attention}], next_cursor|null, total, facets: {state: {...}, severity: {...}, exploited: {'true': n, 'false': n}, disclosed_month: {'YYYY-MM': n}}}`.\n- `POST /v1/vulnerability-cases` with `{advisory, reported_at}`: answers 201 with the detail.\n- `GET /v1/vulnerability-cases/{advisory}` answers the detail: `{case: {advisory, state, severity|null, exploited, reported_at, confirmed_at, exploited_at, closed_at, closure_reason, fix, fix_released_at, failing_test, early_warning_sent_at, notification_sent_at, final_report_sent_at, disclosed_at, changed_at, changed_by|null}, deadlines: [{kind, due, done_at|null, status}], history: [case, ...], actions: [action, ...]}`.\n- `PATCH /v1/vulnerability-cases/{advisory}` with `{severity, exploited}`.\n- `POST /v1/vulnerability-cases/{advisory}/confirm` with `{severity, exploited}`.\n- `POST .../close` with `{reason}`.\n- `POST .../reports/{early-warning|notification|final-report}`.\n- `POST .../fix` with `{release, released_at, failing_test}`.\n- `POST .../disclose`.\n- Each change answers the detail.\n\n**Values:**\n- state: 'reported', 'confirmed', 'closed', 'fixed', 'disclosed';\n- severity: 'critical', 'high', 'medium', 'low';\n- deadline kind: 'early-warning', 'notification', 'final-report', 'disclosure';\n- deadline status: 'pending', 'near', 'passed', 'done';\n- actions: 'assess', 'confirm', 'close', 'send-early-warning', 'send-notification', 'send-final-report', 'fix', 'disclose'.\n\n**1. `src/api/types/vulnerabilities.ts`** exports:\n- The string unions `VulnerabilityCaseState`, `VulnerabilitySeverity`, `VulnerabilityDeadlineKind`, `VulnerabilityDeadlineStatus`, `VulnerabilityReportKind` ('early-warning' | 'notification' | 'final-report'), `VulnerabilityCaseAction` and `VulnerabilityCaseView` ('all' | 'open' | 'recently-changed').\n- `interface VulnerabilityCase`, the camelCase fields of `case`: `advisory`, `state`, `severity: VulnerabilitySeverity | null`, `exploited: boolean`, `reportedAt: string`, `confirmedAt`, `exploitedAt`, `closedAt`, `closureReason`, `fix`, `fixReleasedAt`, `failingTest`, `earlyWarningSentAt`, `notificationSentAt`, `finalReportSentAt` and `disclosedAt` (each `string | null`), `changedAt: string`, `changedBy: string | null`.\n- `interface VulnerabilityDeadline { kind; due: string; doneAt: string | null; status }`.\n- `interface VulnerabilityCaseDetail { case: VulnerabilityCase; deadlines: VulnerabilityDeadline[]; history: VulnerabilityCase[]; actions: VulnerabilityCaseAction[] }`.\n- `interface VulnerabilityCaseRow { advisory; state; severity: ... | null; exploited: boolean; notificationDue: string | null; notificationSentAt: string | null; fix: string | null; disclosedAt: string | null; changedAt: string; attention: boolean }`.\n- `interface VulnerabilityCasePage { items: VulnerabilityCaseRow[]; total: number; facets: Record<string, Record<string, number>>; nextCursor: string | null }`.\n- `interface VulnerabilityCaseQuery { view?; state?; severity?; exploited?: boolean; cursor?: string; limit?: number }`.\n- `interface VulnerabilityAssessment { severity: VulnerabilitySeverity; exploited: boolean }`.\n- `interface VulnerabilityFix { release: string; releasedAt: string; failingTest: string }`.\n- `interface VulnerabilitiesClientOptions { baseUrl?: string; fetch?: typeof fetch }`.\n- The snake_case wire types.\n\n**2. `src/api/vulnerabilitiesClient.ts`** exports `interface VulnerabilitiesClient` and `function createVulnerabilitiesClient(options?: VulnerabilitiesClientOptions): VulnerabilitiesClient`.\n- The client's methods:\n  - `listCases(query: VulnerabilityCaseQuery): Promise<VulnerabilityCasePage>` sends limit 50 by default.\n  - `getCase(advisory: string): Promise<VulnerabilityCaseDetail>`.\n  - `openCase(advisory: string, reportedAt: string): Promise<VulnerabilityCaseDetail>`.\n  - `assess(advisory: string, assessment: VulnerabilityAssessment)`, `confirm(advisory: string, assessment: VulnerabilityAssessment)`, `close(advisory: string, reason: string)`, `sendReport(advisory: string, kind: VulnerabilityReportKind)`, `fix(advisory: string, fix: VulnerabilityFix)` and `disclose(advisory: string)`, each returning `Promise<VulnerabilityCaseDetail>`.\n- It retries once on a network failure or a 5xx, never on a 4xx, then rejects with `toApiError` of `@simpleerp/api-client`, as `src/api/triagesClient.ts` does. Advisories are encoded with `encodeURIComponent`.\n\n**3. `src/stores/vulnerabilityCaseList.ts`** exports `useVulnerabilityCaseListStore = defineStore('vulnerabilityCaseList', ...)`.\n- State: `client: VulnerabilitiesClient | null`, `rows: VulnerabilityCaseRow[]`, `total: number`, `facets`, `nextCursor: string | null`, `view: VulnerabilityCaseView` (default 'all'), `filters: { state?; severity?; exploited?: boolean }`, `status: 'idle' | 'loading' | 'ready' | 'error'`, `selected: string[]`.\n- Actions: `init(client)`, `load(): Promise<void>` (the first page), `loadMore(): Promise<void>`, `setView(view)`, `setFilter(name: 'state' | 'severity' | 'exploited', value)`, `clearFilters()`, `toggleSelected(advisory)`, and `newThisMonth(now: Date): number`, which reads `facets.disclosed_month` for the month of `now`.\n- It builds `createVulnerabilitiesClient()` when `init` was not called.\n\n**4. `src/stores/vulnerabilityCase.ts`** exports `useVulnerabilityCaseStore = defineStore('vulnerabilityCase', ...)`.\n- State: `client`, `detail: VulnerabilityCaseDetail | null`, `status: 'idle' | 'loading' | 'ready' | 'notFound' | 'error'`, `saving: boolean`, `actionError: unknown | null`.\n- Actions: `init(client)`, `load(advisory)`, `assess(assessment)`, `confirm(assessment)`, `close(reason)`, `sendReport(kind)`, `fix(fix)` and `disclose()`.\n- Each acts on `detail.case.advisory` and replaces `detail` with the answer. On failure it sets `actionError` and leaves `detail` unchanged, so what was typed stays on the screen.\n\n**5. Routes** go in `src/views/lists/listRoutes.ts`, never in `src/router/routes.ts`:\n- `{ path: '/vulnerability-cases', name: 'vulnerability-cases', component: VulnerabilityCasesListView, meta: { titleKey: 'vulnerabilities.list.title', roles: ['maintainer', 'hosting_engineer'] } }`;\n- `{ path: '/vulnerability-cases/:advisory', name: 'vulnerability-case', component: VulnerabilityCaseView, meta: { titleKey: 'vulnerabilities.case.title', roles: ['maintainer', 'hosting_engineer'] } }`.\n- The views are lazily imported from `src/views/lists/VulnerabilityCasesListView.vue` and `src/views/vulnerabilities/VulnerabilityCaseView.vue`.\n\n**6. Landmarks.**\n- The list, as on S-F25-L11:\n  - `region` 'KPI strip' and `region` 'Facets', each `aria-busy='true'` while loading;\n  - a `table` that is `aria-busy` while loading, with column headers from `vulnerabilities.list.column.*`;\n  - a `status` holding `vulnerabilities.list.resultCount`;\n  - a link 'vulnerabilities.list.open' on each row;\n  - facet checkboxes labelled with the value text and its count;\n  - chips with a remove button;\n  - a bulk bar when rows are selected, with the button 'vulnerabilities.list.export' (a CSV of the selected rows, made in the browser);\n  - the button 'vulnerabilities.list.new' for a maintainer only;\n  - the error state with 'vulnerabilities.list.retry'.\n- The case view:\n  - `h1` 'vulnerabilities.case.title';\n  - the severity and exploited fields;\n  - a `region` named 'vulnerabilities.case.deadlines', with one row per deadline: its label, 'vulnerabilities.case.due', 'vulnerabilities.case.sent' when done, and its status text. A row that is near or passed is styled as danger and carries the text 'vulnerabilities.case.status.near' or '...passed';\n  - the fix row;\n  - a state badge with 'vulnerabilities.state.<state>';\n  - the history as a timeline under 'vulnerabilities.case.history';\n  - buttons named with 'vulnerabilities.case.action.*', shown when the detail's `actions` hold them, and disabled for a hosting engineer, who also sees 'vulnerabilities.case.readOnly';\n  - offline: the existing `OfflineBanner` (`src/components/states/`, through `useConnection`) shows, and every button is disabled;\n  - loading: the frame and title at once, `PlaceholderRows` that are `aria-busy`, and `LoadProgress` after 1 s;\n  - the empty state 'vulnerabilities.case.empty' for a 404.\n\n**7. Locale files** `src/locales/en/vulnerabilities.json` and `src/locales/fr/vulnerabilities.json` hold the same keys, under one top key `vulnerabilities`:\n- `list.title`, `list.view.all`, `list.view.open`, `list.view.recentlyChanged`;\n- `list.column.advisory`, `.state`, `.notification`, `.fix`, `.disclosed`, `.severity`, `.exploited`;\n- `list.kpi.count`, `list.kpi.newThisMonth`;\n- `list.facet.state`, `.severity`, `.exploited`;\n- `list.resultCount` ('{count} of {total} results'), `list.noResult` ('Nothing matches these filters'), `list.clearFilters`, `list.empty`, `list.new`, `list.export`, `list.error`, `list.retry`, `list.open` ('Open');\n- `state.reported`, `.confirmed`, `.closed`, `.fixed`, `.disclosed`;\n- `severity.critical`, `.high`, `.medium`, `.low`;\n- `exploited.yes`, `exploited.no`;\n- `case.title` ('Vulnerability case (private)'), `case.severity`, `case.exploited`, `case.deadlines`;\n- `case.deadline.earlyWarning`, `.notification`, `.finalReport`, `.disclosure`;\n- `case.due` ('due {date}'), `case.sent` ('sent {date}');\n- `case.status.pending`, `.near`, `.passed`, `.done`;\n- `case.fix`, `case.fixReleased` ('{release} released {date}'), `case.release`, `case.releasedAt`, `case.failingTest`, `case.closureReason`;\n- `case.action.assess`, `.confirm`, `.close`, `.sendEarlyWarning`, `.sendNotification`, `.sendFinalReport`, `.fix`, `.disclose` ('Publish advisory');\n- `case.afterFix` ('(after the fix)'), `case.history`, `case.readOnly`, `case.empty`, `case.loading`, `case.error`, `case.refused`.",
    "done_when": "`pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass; `pnpm --filter ./frontend/devops exec vitest run` passes; the case tests of `e2e/vulnerabilities/vulnerability-case.e2e.ts` pass once task K32 adds the route (checked in K32).",
    "interface": "Front end `frontend/devops`, the closed DevOps console.\n\n**Wire API of the devops service** (snake_case JSON; errors are problem+json: 403 for a role not allowed, 404 for an unknown advisory, 409 for a refused transition, 422 for an invalid body, 502 or 503 when GitHub fails):\n- `GET /v1/vulnerability-cases?view&state&severity&exploited&cursor&limit`:\n  - `view` is 'all', 'open' or 'recently-changed', and `limit` is 50 at most;\n  - answers `{items: [{advisory, state, severity|null, exploited, notification_due|null, notification_sent_at|null, fix|null, disclosed_at|null, changed_at, attention}], next_cursor|null, total, facets: {state: {...}, severity: {...}, exploited: {'true': n, 'false': n}, disclosed_month: {'YYYY-MM': n}}}`.\n- `POST /v1/vulnerability-cases` with `{advisory, reported_at}`: answers 201 with the detail.\n- `GET /v1/vulnerability-cases/{advisory}` answers the detail: `{case: {advisory, state, severity|null, exploited, reported_at, confirmed_at, exploited_at, closed_at, closure_reason, fix, fix_released_at, failing_test, early_warning_sent_at, notification_sent_at, final_report_sent_at, disclosed_at, changed_at, changed_by|null}, deadlines: [{kind, due, done_at|null, status}], history: [case, ...], actions: [action, ...]}`.\n- `PATCH /v1/vulnerability-cases/{advisory}` with `{severity, exploited}`.\n- `POST /v1/vulnerability-cases/{advisory}/confirm` with `{severity, exploited}`.\n- `POST .../close` with `{reason}`.\n- `POST .../reports/{early-warning|notification|final-report}`.\n- `POST .../fix` with `{release, released_at, failing_test}`.\n- `POST .../disclose`.\n- Each change answers the detail.\n\n**Values:**\n- state: 'reported', 'confirmed', 'closed', 'fixed', 'disclosed';\n- severity: 'critical', 'high', 'medium', 'low';\n- deadline kind: 'early-warning', 'notification', 'final-report', 'disclosure';\n- deadline status: 'pending', 'near', 'passed', 'done';\n- actions: 'assess', 'confirm', 'close', 'send-early-warning', 'send-notification', 'send-final-report', 'fix', 'disclose'.\n\n**1. `src/api/types/vulnerabilities.ts`** exports:\n- The string unions `VulnerabilityCaseState`, `VulnerabilitySeverity`, `VulnerabilityDeadlineKind`, `VulnerabilityDeadlineStatus`, `VulnerabilityReportKind` ('early-warning' | 'notification' | 'final-report'), `VulnerabilityCaseAction` and `VulnerabilityCaseView` ('all' | 'open' | 'recently-changed').\n- `interface VulnerabilityCase`, the camelCase fields of `case`: `advisory`, `state`, `severity: VulnerabilitySeverity | null`, `exploited: boolean`, `reportedAt: string`, `confirmedAt`, `exploitedAt`, `closedAt`, `closureReason`, `fix`, `fixReleasedAt`, `failingTest`, `earlyWarningSentAt`, `notificationSentAt`, `finalReportSentAt` and `disclosedAt` (each `string | null`), `changedAt: string`, `changedBy: string | null`.\n- `interface VulnerabilityDeadline { kind; due: string; doneAt: string | null; status }`.\n- `interface VulnerabilityCaseDetail { case: VulnerabilityCase; deadlines: VulnerabilityDeadline[]; history: VulnerabilityCase[]; actions: VulnerabilityCaseAction[] }`.\n- `interface VulnerabilityCaseRow { advisory; state; severity: ... | null; exploited: boolean; notificationDue: string | null; notificationSentAt: string | null; fix: string | null; disclosedAt: string | null; changedAt: string; attention: boolean }`.\n- `interface VulnerabilityCasePage { items: VulnerabilityCaseRow[]; total: number; facets: Record<string, Record<string, number>>; nextCursor: string | null }`.\n- `interface VulnerabilityCaseQuery { view?; state?; severity?; exploited?: boolean; cursor?: string; limit?: number }`.\n- `interface VulnerabilityAssessment { severity: VulnerabilitySeverity; exploited: boolean }`.\n- `interface VulnerabilityFix { release: string; releasedAt: string; failingTest: string }`.\n- `interface VulnerabilitiesClientOptions { baseUrl?: string; fetch?: typeof fetch }`.\n- The snake_case wire types.\n\n**2. `src/api/vulnerabilitiesClient.ts`** exports `interface VulnerabilitiesClient` and `function createVulnerabilitiesClient(options?: VulnerabilitiesClientOptions): VulnerabilitiesClient`.\n- The client's methods:\n  - `listCases(query: VulnerabilityCaseQuery): Promise<VulnerabilityCasePage>` sends limit 50 by default.\n  - `getCase(advisory: string): Promise<VulnerabilityCaseDetail>`.\n  - `openCase(advisory: string, reportedAt: string): Promise<VulnerabilityCaseDetail>`.\n  - `assess(advisory: string, assessment: VulnerabilityAssessment)`, `confirm(advisory: string, assessment: VulnerabilityAssessment)`, `close(advisory: string, reason: string)`, `sendReport(advisory: string, kind: VulnerabilityReportKind)`, `fix(advisory: string, fix: VulnerabilityFix)` and `disclose(advisory: string)`, each returning `Promise<VulnerabilityCaseDetail>`.\n- It retries once on a network failure or a 5xx, never on a 4xx, then rejects with `toApiError` of `@simpleerp/api-client`, as `src/api/triagesClient.ts` does. Advisories are encoded with `encodeURIComponent`.\n\n**3. `src/stores/vulnerabilityCaseList.ts`** exports `useVulnerabilityCaseListStore = defineStore('vulnerabilityCaseList', ...)`.\n- State: `client: VulnerabilitiesClient | null`, `rows: VulnerabilityCaseRow[]`, `total: number`, `facets`, `nextCursor: string | null`, `view: VulnerabilityCaseView` (default 'all'), `filters: { state?; severity?; exploited?: boolean }`, `status: 'idle' | 'loading' | 'ready' | 'error'`, `selected: string[]`.\n- Actions: `init(client)`, `load(): Promise<void>` (the first page), `loadMore(): Promise<void>`, `setView(view)`, `setFilter(name: 'state' | 'severity' | 'exploited', value)`, `clearFilters()`, `toggleSelected(advisory)`, and `newThisMonth(now: Date): number`, which reads `facets.disclosed_month` for the month of `now`.\n- It builds `createVulnerabilitiesClient()` when `init` was not called.\n\n**4. `src/stores/vulnerabilityCase.ts`** exports `useVulnerabilityCaseStore = defineStore('vulnerabilityCase', ...)`.\n- State: `client`, `detail: VulnerabilityCaseDetail | null`, `status: 'idle' | 'loading' | 'ready' | 'notFound' | 'error'`, `saving: boolean`, `actionError: unknown | null`.\n- Actions: `init(client)`, `load(advisory)`, `assess(assessment)`, `confirm(assessment)`, `close(reason)`, `sendReport(kind)`, `fix(fix)` and `disclose()`.\n- Each acts on `detail.case.advisory` and replaces `detail` with the answer. On failure it sets `actionError` and leaves `detail` unchanged, so what was typed stays on the screen.\n\n**5. Routes** go in `src/views/lists/listRoutes.ts`, never in `src/router/routes.ts`:\n- `{ path: '/vulnerability-cases', name: 'vulnerability-cases', component: VulnerabilityCasesListView, meta: { titleKey: 'vulnerabilities.list.title', roles: ['maintainer', 'hosting_engineer'] } }`;\n- `{ path: '/vulnerability-cases/:advisory', name: 'vulnerability-case', component: VulnerabilityCaseView, meta: { titleKey: 'vulnerabilities.case.title', roles: ['maintainer', 'hosting_engineer'] } }`.\n- The views are lazily imported from `src/views/lists/VulnerabilityCasesListView.vue` and `src/views/vulnerabilities/VulnerabilityCaseView.vue`.\n\n**6. Landmarks.**\n- The list, as on S-F25-L11:\n  - `region` 'KPI strip' and `region` 'Facets', each `aria-busy='true'` while loading;\n  - a `table` that is `aria-busy` while loading, with column headers from `vulnerabilities.list.column.*`;\n  - a `status` holding `vulnerabilities.list.resultCount`;\n  - a link 'vulnerabilities.list.open' on each row;\n  - facet checkboxes labelled with the value text and its count;\n  - chips with a remove button;\n  - a bulk bar when rows are selected, with the button 'vulnerabilities.list.export' (a CSV of the selected rows, made in the browser);\n  - the button 'vulnerabilities.list.new' for a maintainer only;\n  - the error state with 'vulnerabilities.list.retry'.\n- The case view:\n  - `h1` 'vulnerabilities.case.title';\n  - the severity and exploited fields;\n  - a `region` named 'vulnerabilities.case.deadlines', with one row per deadline: its label, 'vulnerabilities.case.due', 'vulnerabilities.case.sent' when done, and its status text. A row that is near or passed is styled as danger and carries the text 'vulnerabilities.case.status.near' or '...passed';\n  - the fix row;\n  - a state badge with 'vulnerabilities.state.<state>';\n  - the history as a timeline under 'vulnerabilities.case.history';\n  - buttons named with 'vulnerabilities.case.action.*', shown when the detail's `actions` hold them, and disabled for a hosting engineer, who also sees 'vulnerabilities.case.readOnly';\n  - offline: the existing `OfflineBanner` (`src/components/states/`, through `useConnection`) shows, and every button is disabled;\n  - loading: the frame and title at once, `PlaceholderRows` that are `aria-busy`, and `LoadProgress` after 1 s;\n  - the empty state 'vulnerabilities.case.empty' for a 404.\n\n**7. Locale files** `src/locales/en/vulnerabilities.json` and `src/locales/fr/vulnerabilities.json` hold the same keys, under one top key `vulnerabilities`:\n- `list.title`, `list.view.all`, `list.view.open`, `list.view.recentlyChanged`;\n- `list.column.advisory`, `.state`, `.notification`, `.fix`, `.disclosed`, `.severity`, `.exploited`;\n- `list.kpi.count`, `list.kpi.newThisMonth`;\n- `list.facet.state`, `.severity`, `.exploited`;\n- `list.resultCount` ('{count} of {total} results'), `list.noResult` ('Nothing matches these filters'), `list.clearFilters`, `list.empty`, `list.new`, `list.export`, `list.error`, `list.retry`, `list.open` ('Open');\n- `state.reported`, `.confirmed`, `.closed`, `.fixed`, `.disclosed`;\n- `severity.critical`, `.high`, `.medium`, `.low`;\n- `exploited.yes`, `exploited.no`;\n- `case.title` ('Vulnerability case (private)'), `case.severity`, `case.exploited`, `case.deadlines`;\n- `case.deadline.earlyWarning`, `.notification`, `.finalReport`, `.disclosure`;\n- `case.due` ('due {date}'), `case.sent` ('sent {date}');\n- `case.status.pending`, `.near`, `.passed`, `.done`;\n- `case.fix`, `case.fixReleased` ('{release} released {date}'), `case.release`, `case.releasedAt`, `case.failingTest`, `case.closureReason`;\n- `case.action.assess`, `.confirm`, `.close`, `.sendEarlyWarning`, `.sendNotification`, `.sendFinalReport`, `.fix`, `.disclose` ('Publish advisory');\n- `case.afterFix` ('(after the fix)'), `case.history`, `case.readOnly`, `case.empty`, `case.loading`, `case.error`, `case.refused`.",
    "wave": 4
  },
  {
    "id": "K23",
    "title": "Service: deadline alerts, the alert job, its factory and the service assembly",
    "agent": "implementer",
    "depends_on": [
      "K09",
      "K22"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/vulnerabilities/vulnerability_alert_service.py",
      "backend/devops/src/erp_devops/service/vulnerabilities/vulnerability_alert_job.py",
      "backend/devops/src/erp_devops/service/vulnerabilities/vulnerability_services.py",
      "backend/devops/src/erp_devops/service/factories/vulnerabilities/__init__.py",
      "backend/devops/src/erp_devops/service/factories/vulnerabilities/vulnerability_alert_job_factory.py"
    ],
    "brief": "Implement the maintainers' alert before each CRA deadline (acceptance criterion 6), so that the tests of task K09 pass:\n- `VulnerabilityAlertService`: one service per entity, for the alert (D576);\n- `VulnerabilityAlertJob`: an `AsyncRunnable` that the lifespan runs beside the service (AGENT.md 'Layout' and 'Lifecycle and factories');\n- its `VulnerabilityAlertJobFactory`, the only caller of the job's constructor;\n- `VulnerabilityServices`, which assembles the repositories and services so that `api` never imports `storage`, as `BudgetServices` does.\n\n`service/vulnerabilities` ends at exactly five Python files.\n\nThe alert is recorded once per deadline and status, listed through `/v1/vulnerability-alerts`, shown in red on S-F25-22, and logged at WARNING. No email or GitHub message is sent: there is no notification channel in this service yet.\n\nSpecifications:\n- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md, E2.\n- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md: error flow 3e and the notifications.\n- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md.\n- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md.\n- D438 docs/specs/06-decisions/technical/d438-repository-layout.md.\n\nInterface (the tests and the code meet on it): 1. `erp_devops.service.vulnerabilities.vulnerability_alert_service.VulnerabilityAlertService(BaseService[VulnerabilityAlert, Tuple[str, VulnerabilityDeadlineKind, VulnerabilityDeadlineStatus], VulnerabilityAlert, NoPayload, PageFilter])`.\n- ClassVars: `LIMIT_MIN: ClassVar[int] = 1`, `LIMIT_MAX: ClassVar[int] = 50`, `CURSOR_PREFIX: ClassVar[str] = 'o'`.\n- `def __init__(self, alerts: VulnerabilityAlertRepository, cases: VulnerabilityCaseRepository, calculator: CraDeadlineCalculator, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None`. The clock defaults to `datetime.now(UTC)`.\n- `async def raise_alerts(self) -> List[VulnerabilityAlert]`:\n  - for every case of `cases.list(NoPayload())` that is not CLOSED, it stores each alert of `calculator.due_alerts(case, clock())` through `alerts.add`;\n  - it returns only the alerts newly stored, and logs each of them at WARNING with the advisory, the kind, the status and the due time;\n  - it ends with an INFO count.\n- `async def create(self, payload: VulnerabilityAlert) -> VulnerabilityAlert`: stores the alert through `add` and returns it.\n- `async def get(self, key) -> Optional[VulnerabilityAlert]`: `alerts.read(key)`.\n- `async def list(self, query: PageFilter) -> ListPage`:\n  - alerts newest first, each item `{'advisory', 'kind', 'status', 'due', 'raised_at'}` in JSON mode;\n  - `total` is `alerts.count()`, and `facets` are `kind` and `status` counted over every alert;\n  - `next_cursor` is 'o<offset>';\n  - a bad limit raises `SEReadInvalidLimitError` and a bad cursor `SEReadInvalidCursorError`.\n- `async def update(...)` and `async def delete(...)`: always raise `SEOperationNotSupportedError`.\n\n2. `erp_devops.service.vulnerabilities.vulnerability_alert_job.VulnerabilityAlertJob(AsyncRunnable)`, whose base is `erp_devops.lifecycle.runnables.async_runnable.AsyncRunnable`.\n- `def __init__(self, alerts: VulnerabilityAlertService, interval_s: float, logger: Optional[Logger] = None) -> None`.\n- Attributes: `alerts`, `interval_s`, `stop: Optional[asyncio.Event]` (None before `initialize`), `checks_count: int = 0`, `raised_count: int = 0`.\n- `async def initialize(self) -> None`: creates `stop`.\n- `async def run(self) -> None`:\n  - loops until `stop` is set: it awaits `alerts.raise_alerts()`, adds 1 to `checks_count` and the number of new alerts to `raised_count`, then waits `interval_s` seconds or until `stop` is set;\n  - any `Exception` of a check is logged at ERROR with its type name only, and the loop goes on: this is the one broad except, because a failed check must not end the job;\n  - it returns once `stop` is set.\n- `async def close(self) -> None`: sets `stop`, and is safe before `initialize`.\n\n3. `erp_devops.service.factories.vulnerabilities.vulnerability_alert_job_factory.VulnerabilityAlertJobFactory(RunnableFactory[VulnerabilityAlertJob])`, whose base is `erp_devops.lifecycle.factories.runnable_factory.RunnableFactory`.\n- `def __init__(self, alerts: VulnerabilityAlertService, interval_s: float, logger: Optional[Logger] = None) -> None`, which calls `super().__init__(logger)`.\n- `def create(self) -> VulnerabilityAlertJob`: the only place that calls the job's constructor.\n\n4. `erp_devops.service.vulnerabilities.vulnerability_services.VulnerabilityServices`: builds the repositories and the services, so that the api layer never imports storage.\n- `def __init__(self, store: StoreConfig, config: VulnerabilitiesConfig, github: GithubAppConfig, secrets_dir: Path, logger: Optional[Logger] = None) -> None`.\n- Its attributes:\n  - `cases`: a `VulnerabilityCaseRepository` at `Path(store.runs_path).parent / 'vulnerability_cases.jsonl'`;\n  - `alerts`: a `VulnerabilityAlertRepository` at `Path(store.runs_path).parent / 'vulnerability_alerts.jsonl'`;\n  - `advisories`: a `VulnerabilityRepository(github, secrets_dir)`;\n  - `calculator`: a `CraDeadlineCalculator(config)`;\n  - `case_service`: a `VulnerabilityCaseService`;\n  - `alert_service`: a `VulnerabilityAlertService`;\n  - `alert_job_factory`: a `VulnerabilityAlertJobFactory(alert_service, config.alert_check_interval_s)`.\n- `StoreConfig` comes from `erp_devops.models.store.store_config` and `GithubAppConfig` from `erp_devops.models.github_app_configs.github_app_config`.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/vulnerabilities backend/devops/tests/service/factories -n 2` passes; `uv run ruff check backend/devops` and `uv run ruff format --check` on the files pass; `uv run mypy backend/devops/src` passes; `uv run pytest tests/conventions -n 2` passes.",
    "interface": "1. `erp_devops.service.vulnerabilities.vulnerability_alert_service.VulnerabilityAlertService(BaseService[VulnerabilityAlert, Tuple[str, VulnerabilityDeadlineKind, VulnerabilityDeadlineStatus], VulnerabilityAlert, NoPayload, PageFilter])`.\n- ClassVars: `LIMIT_MIN: ClassVar[int] = 1`, `LIMIT_MAX: ClassVar[int] = 50`, `CURSOR_PREFIX: ClassVar[str] = 'o'`.\n- `def __init__(self, alerts: VulnerabilityAlertRepository, cases: VulnerabilityCaseRepository, calculator: CraDeadlineCalculator, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None`. The clock defaults to `datetime.now(UTC)`.\n- `async def raise_alerts(self) -> List[VulnerabilityAlert]`:\n  - for every case of `cases.list(NoPayload())` that is not CLOSED, it stores each alert of `calculator.due_alerts(case, clock())` through `alerts.add`;\n  - it returns only the alerts newly stored, and logs each of them at WARNING with the advisory, the kind, the status and the due time;\n  - it ends with an INFO count.\n- `async def create(self, payload: VulnerabilityAlert) -> VulnerabilityAlert`: stores the alert through `add` and returns it.\n- `async def get(self, key) -> Optional[VulnerabilityAlert]`: `alerts.read(key)`.\n- `async def list(self, query: PageFilter) -> ListPage`:\n  - alerts newest first, each item `{'advisory', 'kind', 'status', 'due', 'raised_at'}` in JSON mode;\n  - `total` is `alerts.count()`, and `facets` are `kind` and `status` counted over every alert;\n  - `next_cursor` is 'o<offset>';\n  - a bad limit raises `SEReadInvalidLimitError` and a bad cursor `SEReadInvalidCursorError`.\n- `async def update(...)` and `async def delete(...)`: always raise `SEOperationNotSupportedError`.\n\n2. `erp_devops.service.vulnerabilities.vulnerability_alert_job.VulnerabilityAlertJob(AsyncRunnable)`, whose base is `erp_devops.lifecycle.runnables.async_runnable.AsyncRunnable`.\n- `def __init__(self, alerts: VulnerabilityAlertService, interval_s: float, logger: Optional[Logger] = None) -> None`.\n- Attributes: `alerts`, `interval_s`, `stop: Optional[asyncio.Event]` (None before `initialize`), `checks_count: int = 0`, `raised_count: int = 0`.\n- `async def initialize(self) -> None`: creates `stop`.\n- `async def run(self) -> None`:\n  - loops until `stop` is set: it awaits `alerts.raise_alerts()`, adds 1 to `checks_count` and the number of new alerts to `raised_count`, then waits `interval_s` seconds or until `stop` is set;\n  - any `Exception` of a check is logged at ERROR with its type name only, and the loop goes on: this is the one broad except, because a failed check must not end the job;\n  - it returns once `stop` is set.\n- `async def close(self) -> None`: sets `stop`, and is safe before `initialize`.\n\n3. `erp_devops.service.factories.vulnerabilities.vulnerability_alert_job_factory.VulnerabilityAlertJobFactory(RunnableFactory[VulnerabilityAlertJob])`, whose base is `erp_devops.lifecycle.factories.runnable_factory.RunnableFactory`.\n- `def __init__(self, alerts: VulnerabilityAlertService, interval_s: float, logger: Optional[Logger] = None) -> None`, which calls `super().__init__(logger)`.\n- `def create(self) -> VulnerabilityAlertJob`: the only place that calls the job's constructor.\n\n4. `erp_devops.service.vulnerabilities.vulnerability_services.VulnerabilityServices`: builds the repositories and the services, so that the api layer never imports storage.\n- `def __init__(self, store: StoreConfig, config: VulnerabilitiesConfig, github: GithubAppConfig, secrets_dir: Path, logger: Optional[Logger] = None) -> None`.\n- Its attributes:\n  - `cases`: a `VulnerabilityCaseRepository` at `Path(store.runs_path).parent / 'vulnerability_cases.jsonl'`;\n  - `alerts`: a `VulnerabilityAlertRepository` at `Path(store.runs_path).parent / 'vulnerability_alerts.jsonl'`;\n  - `advisories`: a `VulnerabilityRepository(github, secrets_dir)`;\n  - `calculator`: a `CraDeadlineCalculator(config)`;\n  - `case_service`: a `VulnerabilityCaseService`;\n  - `alert_service`: a `VulnerabilityAlertService`;\n  - `alert_job_factory`: a `VulnerabilityAlertJobFactory(alert_service, config.alert_check_interval_s)`.\n- `StoreConfig` comes from `erp_devops.models.store.store_config` and `GithubAppConfig` from `erp_devops.models.github_app_configs.github_app_config`.",
    "wave": 5
  },
  {
    "id": "K24",
    "title": "Service: the intake opens the vulnerability case from its private advisory",
    "agent": "implementer",
    "depends_on": [
      "K10",
      "K22"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/request/request.py"
    ],
    "brief": "Make the intake open a Reported vulnerability case once it has filed a private advisory, so that the tests of task K10 pass and every existing test of `backend/devops/tests/service/request/` and `backend/devops/tests/api/v1/intake/` still does.\n\nAdd the keyword argument `cases`, and a private async helper called at the end of `_file_advisory`. Log at the levels of the interface. Document the new behaviour under `Notes:` in the class docstring, citing E-F25-12 and BR-F25-12.\n\nThe report itself, its private advisory and its sanitising are T1.08's and stay as they are (out of scope in the ticket).\n\nSpecifications:\n- BR-F25-12 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md.\n- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md.\n- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md.\n- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md.\n\nInterface (the tests and the code meet on it): `erp_devops.service.request.request_service.RequestService` (existing).\n\n1. Its constructor gains one keyword argument, after `vulnerabilities` and before `logger`: `def __init__(self, intake: IntakeConfig, github: GithubAppConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, cases: Optional[VulnerabilityCaseService] = None, logger: Optional[Logger] = None) -> None`. It is stored as `self.cases`.\n\n2. In `_file_advisory`, once the advisory is filed and the record stored with its `advisory_id`:\n- when `self.cases` is set and `advisory.ghsa_id` is not empty, it awaits `self.cases.create(VulnerabilityCaseOpening(advisory=advisory.ghsa_id, reported_at=datetime.now(UTC)))`;\n- an empty `ghsa_id` opens no case and logs a WARNING;\n- an `SEVulnerabilityCaseError`, an `SEVulnerabilityStorageError`, an `SEJsonLinesFileUnreadableError` or an `SEJsonLinesFileUnwritableError` raised by the opening is logged at ERROR with its type name only. It does not fail the submission, which stays received, and a maintainer opens the case from S-F25-L12's New action.\n\n3. A submission already filed is not filed again, so no second case is opened. A security report never creates a public issue (unchanged).\n\n4. `VulnerabilityCaseService.create(payload: VulnerabilityCaseOpening) -> VulnerabilityCaseDetail` is idempotent per advisory, as task K08's interface fixes it. `VulnerabilityCaseOpening(advisory: str, reported_at: datetime)` is in `erp_devops.models.vulnerabilities.changes.vulnerability_case_opening`.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/request backend/devops/tests/api/v1/intake -n 2` passes; `uv run ruff check backend/devops` and `uv run ruff format --check` on the file pass; `uv run mypy backend/devops/src` passes.",
    "interface": "`erp_devops.service.request.request_service.RequestService` (existing).\n\n1. Its constructor gains one keyword argument, after `vulnerabilities` and before `logger`: `def __init__(self, intake: IntakeConfig, github: GithubAppConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, cases: Optional[VulnerabilityCaseService] = None, logger: Optional[Logger] = None) -> None`. It is stored as `self.cases`.\n\n2. In `_file_advisory`, once the advisory is filed and the record stored with its `advisory_id`:\n- when `self.cases` is set and `advisory.ghsa_id` is not empty, it awaits `self.cases.create(VulnerabilityCaseOpening(advisory=advisory.ghsa_id, reported_at=datetime.now(UTC)))`;\n- an empty `ghsa_id` opens no case and logs a WARNING;\n- an `SEVulnerabilityCaseError`, an `SEVulnerabilityStorageError`, an `SEJsonLinesFileUnreadableError` or an `SEJsonLinesFileUnwritableError` raised by the opening is logged at ERROR with its type name only. It does not fail the submission, which stays received, and a maintainer opens the case from S-F25-L12's New action.\n\n3. A submission already filed is not filed again, so no second case is opened. A security report never creates a public issue (unchanged).\n\n4. `VulnerabilityCaseService.create(payload: VulnerabilityCaseOpening) -> VulnerabilityCaseDetail` is idempotent per advisory, as task K08's interface fixes it. `VulnerabilityCaseOpening(advisory: str, reported_at: datetime)` is in `erp_devops.models.vulnerabilities.changes.vulnerability_case_opening`.",
    "wave": 5
  },
  {
    "id": "K32",
    "title": "Front end: routes of the vulnerability screens",
    "agent": "frontend-implementer",
    "depends_on": [
      "K13",
      "K30",
      "K31"
    ],
    "files": [
      "frontend/devops/src/views/lists/listRoutes.ts"
    ],
    "brief": "Add the two routes of the vulnerability screens to `frontend/devops/src/views/lists/listRoutes.ts`, which `src/router/routes.ts` already spreads, with the paths, names and meta of the interface. Update its doc comment to name S-F25-L12 and S-F25-22.\n\nDo not touch `src/router/routes.ts`, `src/navigation/items.ts` or `src/shell/AppShell.vue`: open ticket T1.32 holds them. The menu entry 'DevOps agents (hosted edition) > Vulnerability cases' is left to a follow-up once T1.32 is done (see the assumptions).\n\nThen run the two Playwright files of task K13 against the images of `compose.e2e.yaml`, and fix only the views if a test fails. If a test needs a change outside your file, report it in `blocked_by` with the owning task (K30, K31, K28 or K13).\n\nSpecifications:\n- S-F25-L12 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l12-vulnerability-cases.md: the entry points and Row opens.\n- S-F25-22 docs/specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md: the entry points.\n- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md: the permissions.\n\nInterface (the tests and the code meet on it): Front end `frontend/devops`, the closed DevOps console.\n\n**Wire API of the devops service** (snake_case JSON; errors are problem+json: 403 for a role not allowed, 404 for an unknown advisory, 409 for a refused transition, 422 for an invalid body, 502 or 503 when GitHub fails):\n- `GET /v1/vulnerability-cases?view&state&severity&exploited&cursor&limit`:\n  - `view` is 'all', 'open' or 'recently-changed', and `limit` is 50 at most;\n  - answers `{items: [{advisory, state, severity|null, exploited, notification_due|null, notification_sent_at|null, fix|null, disclosed_at|null, changed_at, attention}], next_cursor|null, total, facets: {state: {...}, severity: {...}, exploited: {'true': n, 'false': n}, disclosed_month: {'YYYY-MM': n}}}`.\n- `POST /v1/vulnerability-cases` with `{advisory, reported_at}`: answers 201 with the detail.\n- `GET /v1/vulnerability-cases/{advisory}` answers the detail: `{case: {advisory, state, severity|null, exploited, reported_at, confirmed_at, exploited_at, closed_at, closure_reason, fix, fix_released_at, failing_test, early_warning_sent_at, notification_sent_at, final_report_sent_at, disclosed_at, changed_at, changed_by|null}, deadlines: [{kind, due, done_at|null, status}], history: [case, ...], actions: [action, ...]}`.\n- `PATCH /v1/vulnerability-cases/{advisory}` with `{severity, exploited}`.\n- `POST /v1/vulnerability-cases/{advisory}/confirm` with `{severity, exploited}`.\n- `POST .../close` with `{reason}`.\n- `POST .../reports/{early-warning|notification|final-report}`.\n- `POST .../fix` with `{release, released_at, failing_test}`.\n- `POST .../disclose`.\n- Each change answers the detail.\n\n**Values:**\n- state: 'reported', 'confirmed', 'closed', 'fixed', 'disclosed';\n- severity: 'critical', 'high', 'medium', 'low';\n- deadline kind: 'early-warning', 'notification', 'final-report', 'disclosure';\n- deadline status: 'pending', 'near', 'passed', 'done';\n- actions: 'assess', 'confirm', 'close', 'send-early-warning', 'send-notification', 'send-final-report', 'fix', 'disclose'.\n\n**1. `src/api/types/vulnerabilities.ts`** exports:\n- The string unions `VulnerabilityCaseState`, `VulnerabilitySeverity`, `VulnerabilityDeadlineKind`, `VulnerabilityDeadlineStatus`, `VulnerabilityReportKind` ('early-warning' | 'notification' | 'final-report'), `VulnerabilityCaseAction` and `VulnerabilityCaseView` ('all' | 'open' | 'recently-changed').\n- `interface VulnerabilityCase`, the camelCase fields of `case`: `advisory`, `state`, `severity: VulnerabilitySeverity | null`, `exploited: boolean`, `reportedAt: string`, `confirmedAt`, `exploitedAt`, `closedAt`, `closureReason`, `fix`, `fixReleasedAt`, `failingTest`, `earlyWarningSentAt`, `notificationSentAt`, `finalReportSentAt` and `disclosedAt` (each `string | null`), `changedAt: string`, `changedBy: string | null`.\n- `interface VulnerabilityDeadline { kind; due: string; doneAt: string | null; status }`.\n- `interface VulnerabilityCaseDetail { case: VulnerabilityCase; deadlines: VulnerabilityDeadline[]; history: VulnerabilityCase[]; actions: VulnerabilityCaseAction[] }`.\n- `interface VulnerabilityCaseRow { advisory; state; severity: ... | null; exploited: boolean; notificationDue: string | null; notificationSentAt: string | null; fix: string | null; disclosedAt: string | null; changedAt: string; attention: boolean }`.\n- `interface VulnerabilityCasePage { items: VulnerabilityCaseRow[]; total: number; facets: Record<string, Record<string, number>>; nextCursor: string | null }`.\n- `interface VulnerabilityCaseQuery { view?; state?; severity?; exploited?: boolean; cursor?: string; limit?: number }`.\n- `interface VulnerabilityAssessment { severity: VulnerabilitySeverity; exploited: boolean }`.\n- `interface VulnerabilityFix { release: string; releasedAt: string; failingTest: string }`.\n- `interface VulnerabilitiesClientOptions { baseUrl?: string; fetch?: typeof fetch }`.\n- The snake_case wire types.\n\n**2. `src/api/vulnerabilitiesClient.ts`** exports `interface VulnerabilitiesClient` and `function createVulnerabilitiesClient(options?: VulnerabilitiesClientOptions): VulnerabilitiesClient`.\n- The client's methods:\n  - `listCases(query: VulnerabilityCaseQuery): Promise<VulnerabilityCasePage>` sends limit 50 by default.\n  - `getCase(advisory: string): Promise<VulnerabilityCaseDetail>`.\n  - `openCase(advisory: string, reportedAt: string): Promise<VulnerabilityCaseDetail>`.\n  - `assess(advisory: string, assessment: VulnerabilityAssessment)`, `confirm(advisory: string, assessment: VulnerabilityAssessment)`, `close(advisory: string, reason: string)`, `sendReport(advisory: string, kind: VulnerabilityReportKind)`, `fix(advisory: string, fix: VulnerabilityFix)` and `disclose(advisory: string)`, each returning `Promise<VulnerabilityCaseDetail>`.\n- It retries once on a network failure or a 5xx, never on a 4xx, then rejects with `toApiError` of `@simpleerp/api-client`, as `src/api/triagesClient.ts` does. Advisories are encoded with `encodeURIComponent`.\n\n**3. `src/stores/vulnerabilityCaseList.ts`** exports `useVulnerabilityCaseListStore = defineStore('vulnerabilityCaseList', ...)`.\n- State: `client: VulnerabilitiesClient | null`, `rows: VulnerabilityCaseRow[]`, `total: number`, `facets`, `nextCursor: string | null`, `view: VulnerabilityCaseView` (default 'all'), `filters: { state?; severity?; exploited?: boolean }`, `status: 'idle' | 'loading' | 'ready' | 'error'`, `selected: string[]`.\n- Actions: `init(client)`, `load(): Promise<void>` (the first page), `loadMore(): Promise<void>`, `setView(view)`, `setFilter(name: 'state' | 'severity' | 'exploited', value)`, `clearFilters()`, `toggleSelected(advisory)`, and `newThisMonth(now: Date): number`, which reads `facets.disclosed_month` for the month of `now`.\n- It builds `createVulnerabilitiesClient()` when `init` was not called.\n\n**4. `src/stores/vulnerabilityCase.ts`** exports `useVulnerabilityCaseStore = defineStore('vulnerabilityCase', ...)`.\n- State: `client`, `detail: VulnerabilityCaseDetail | null`, `status: 'idle' | 'loading' | 'ready' | 'notFound' | 'error'`, `saving: boolean`, `actionError: unknown | null`.\n- Actions: `init(client)`, `load(advisory)`, `assess(assessment)`, `confirm(assessment)`, `close(reason)`, `sendReport(kind)`, `fix(fix)` and `disclose()`.\n- Each acts on `detail.case.advisory` and replaces `detail` with the answer. On failure it sets `actionError` and leaves `detail` unchanged, so what was typed stays on the screen.\n\n**5. Routes** go in `src/views/lists/listRoutes.ts`, never in `src/router/routes.ts`:\n- `{ path: '/vulnerability-cases', name: 'vulnerability-cases', component: VulnerabilityCasesListView, meta: { titleKey: 'vulnerabilities.list.title', roles: ['maintainer', 'hosting_engineer'] } }`;\n- `{ path: '/vulnerability-cases/:advisory', name: 'vulnerability-case', component: VulnerabilityCaseView, meta: { titleKey: 'vulnerabilities.case.title', roles: ['maintainer', 'hosting_engineer'] } }`.\n- The views are lazily imported from `src/views/lists/VulnerabilityCasesListView.vue` and `src/views/vulnerabilities/VulnerabilityCaseView.vue`.\n\n**6. Landmarks.**\n- The list, as on S-F25-L11:\n  - `region` 'KPI strip' and `region` 'Facets', each `aria-busy='true'` while loading;\n  - a `table` that is `aria-busy` while loading, with column headers from `vulnerabilities.list.column.*`;\n  - a `status` holding `vulnerabilities.list.resultCount`;\n  - a link 'vulnerabilities.list.open' on each row;\n  - facet checkboxes labelled with the value text and its count;\n  - chips with a remove button;\n  - a bulk bar when rows are selected, with the button 'vulnerabilities.list.export' (a CSV of the selected rows, made in the browser);\n  - the button 'vulnerabilities.list.new' for a maintainer only;\n  - the error state with 'vulnerabilities.list.retry'.\n- The case view:\n  - `h1` 'vulnerabilities.case.title';\n  - the severity and exploited fields;\n  - a `region` named 'vulnerabilities.case.deadlines', with one row per deadline: its label, 'vulnerabilities.case.due', 'vulnerabilities.case.sent' when done, and its status text. A row that is near or passed is styled as danger and carries the text 'vulnerabilities.case.status.near' or '...passed';\n  - the fix row;\n  - a state badge with 'vulnerabilities.state.<state>';\n  - the history as a timeline under 'vulnerabilities.case.history';\n  - buttons named with 'vulnerabilities.case.action.*', shown when the detail's `actions` hold them, and disabled for a hosting engineer, who also sees 'vulnerabilities.case.readOnly';\n  - offline: the existing `OfflineBanner` (`src/components/states/`, through `useConnection`) shows, and every button is disabled;\n  - loading: the frame and title at once, `PlaceholderRows` that are `aria-busy`, and `LoadProgress` after 1 s;\n  - the empty state 'vulnerabilities.case.empty' for a 404.\n\n**7. Locale files** `src/locales/en/vulnerabilities.json` and `src/locales/fr/vulnerabilities.json` hold the same keys, under one top key `vulnerabilities`:\n- `list.title`, `list.view.all`, `list.view.open`, `list.view.recentlyChanged`;\n- `list.column.advisory`, `.state`, `.notification`, `.fix`, `.disclosed`, `.severity`, `.exploited`;\n- `list.kpi.count`, `list.kpi.newThisMonth`;\n- `list.facet.state`, `.severity`, `.exploited`;\n- `list.resultCount` ('{count} of {total} results'), `list.noResult` ('Nothing matches these filters'), `list.clearFilters`, `list.empty`, `list.new`, `list.export`, `list.error`, `list.retry`, `list.open` ('Open');\n- `state.reported`, `.confirmed`, `.closed`, `.fixed`, `.disclosed`;\n- `severity.critical`, `.high`, `.medium`, `.low`;\n- `exploited.yes`, `exploited.no`;\n- `case.title` ('Vulnerability case (private)'), `case.severity`, `case.exploited`, `case.deadlines`;\n- `case.deadline.earlyWarning`, `.notification`, `.finalReport`, `.disclosure`;\n- `case.due` ('due {date}'), `case.sent` ('sent {date}');\n- `case.status.pending`, `.near`, `.passed`, `.done`;\n- `case.fix`, `case.fixReleased` ('{release} released {date}'), `case.release`, `case.releasedAt`, `case.failingTest`, `case.closureReason`;\n- `case.action.assess`, `.confirm`, `.close`, `.sendEarlyWarning`, `.sendNotification`, `.sendFinalReport`, `.fix`, `.disclose` ('Publish advisory');\n- `case.afterFix` ('(after the fix)'), `case.history`, `case.readOnly`, `case.empty`, `case.loading`, `case.error`, `case.refused`.",
    "done_when": "`pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass; `pnpm --filter ./frontend/devops exec vitest run` passes; `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts e2e/lists/vulnerability-cases.e2e.ts e2e/vulnerabilities/vulnerability-case.e2e.ts` passes against the images of `compose.e2e.yaml` (acceptance criterion 9).",
    "interface": "Front end `frontend/devops`, the closed DevOps console.\n\n**Wire API of the devops service** (snake_case JSON; errors are problem+json: 403 for a role not allowed, 404 for an unknown advisory, 409 for a refused transition, 422 for an invalid body, 502 or 503 when GitHub fails):\n- `GET /v1/vulnerability-cases?view&state&severity&exploited&cursor&limit`:\n  - `view` is 'all', 'open' or 'recently-changed', and `limit` is 50 at most;\n  - answers `{items: [{advisory, state, severity|null, exploited, notification_due|null, notification_sent_at|null, fix|null, disclosed_at|null, changed_at, attention}], next_cursor|null, total, facets: {state: {...}, severity: {...}, exploited: {'true': n, 'false': n}, disclosed_month: {'YYYY-MM': n}}}`.\n- `POST /v1/vulnerability-cases` with `{advisory, reported_at}`: answers 201 with the detail.\n- `GET /v1/vulnerability-cases/{advisory}` answers the detail: `{case: {advisory, state, severity|null, exploited, reported_at, confirmed_at, exploited_at, closed_at, closure_reason, fix, fix_released_at, failing_test, early_warning_sent_at, notification_sent_at, final_report_sent_at, disclosed_at, changed_at, changed_by|null}, deadlines: [{kind, due, done_at|null, status}], history: [case, ...], actions: [action, ...]}`.\n- `PATCH /v1/vulnerability-cases/{advisory}` with `{severity, exploited}`.\n- `POST /v1/vulnerability-cases/{advisory}/confirm` with `{severity, exploited}`.\n- `POST .../close` with `{reason}`.\n- `POST .../reports/{early-warning|notification|final-report}`.\n- `POST .../fix` with `{release, released_at, failing_test}`.\n- `POST .../disclose`.\n- Each change answers the detail.\n\n**Values:**\n- state: 'reported', 'confirmed', 'closed', 'fixed', 'disclosed';\n- severity: 'critical', 'high', 'medium', 'low';\n- deadline kind: 'early-warning', 'notification', 'final-report', 'disclosure';\n- deadline status: 'pending', 'near', 'passed', 'done';\n- actions: 'assess', 'confirm', 'close', 'send-early-warning', 'send-notification', 'send-final-report', 'fix', 'disclose'.\n\n**1. `src/api/types/vulnerabilities.ts`** exports:\n- The string unions `VulnerabilityCaseState`, `VulnerabilitySeverity`, `VulnerabilityDeadlineKind`, `VulnerabilityDeadlineStatus`, `VulnerabilityReportKind` ('early-warning' | 'notification' | 'final-report'), `VulnerabilityCaseAction` and `VulnerabilityCaseView` ('all' | 'open' | 'recently-changed').\n- `interface VulnerabilityCase`, the camelCase fields of `case`: `advisory`, `state`, `severity: VulnerabilitySeverity | null`, `exploited: boolean`, `reportedAt: string`, `confirmedAt`, `exploitedAt`, `closedAt`, `closureReason`, `fix`, `fixReleasedAt`, `failingTest`, `earlyWarningSentAt`, `notificationSentAt`, `finalReportSentAt` and `disclosedAt` (each `string | null`), `changedAt: string`, `changedBy: string | null`.\n- `interface VulnerabilityDeadline { kind; due: string; doneAt: string | null; status }`.\n- `interface VulnerabilityCaseDetail { case: VulnerabilityCase; deadlines: VulnerabilityDeadline[]; history: VulnerabilityCase[]; actions: VulnerabilityCaseAction[] }`.\n- `interface VulnerabilityCaseRow { advisory; state; severity: ... | null; exploited: boolean; notificationDue: string | null; notificationSentAt: string | null; fix: string | null; disclosedAt: string | null; changedAt: string; attention: boolean }`.\n- `interface VulnerabilityCasePage { items: VulnerabilityCaseRow[]; total: number; facets: Record<string, Record<string, number>>; nextCursor: string | null }`.\n- `interface VulnerabilityCaseQuery { view?; state?; severity?; exploited?: boolean; cursor?: string; limit?: number }`.\n- `interface VulnerabilityAssessment { severity: VulnerabilitySeverity; exploited: boolean }`.\n- `interface VulnerabilityFix { release: string; releasedAt: string; failingTest: string }`.\n- `interface VulnerabilitiesClientOptions { baseUrl?: string; fetch?: typeof fetch }`.\n- The snake_case wire types.\n\n**2. `src/api/vulnerabilitiesClient.ts`** exports `interface VulnerabilitiesClient` and `function createVulnerabilitiesClient(options?: VulnerabilitiesClientOptions): VulnerabilitiesClient`.\n- The client's methods:\n  - `listCases(query: VulnerabilityCaseQuery): Promise<VulnerabilityCasePage>` sends limit 50 by default.\n  - `getCase(advisory: string): Promise<VulnerabilityCaseDetail>`.\n  - `openCase(advisory: string, reportedAt: string): Promise<VulnerabilityCaseDetail>`.\n  - `assess(advisory: string, assessment: VulnerabilityAssessment)`, `confirm(advisory: string, assessment: VulnerabilityAssessment)`, `close(advisory: string, reason: string)`, `sendReport(advisory: string, kind: VulnerabilityReportKind)`, `fix(advisory: string, fix: VulnerabilityFix)` and `disclose(advisory: string)`, each returning `Promise<VulnerabilityCaseDetail>`.\n- It retries once on a network failure or a 5xx, never on a 4xx, then rejects with `toApiError` of `@simpleerp/api-client`, as `src/api/triagesClient.ts` does. Advisories are encoded with `encodeURIComponent`.\n\n**3. `src/stores/vulnerabilityCaseList.ts`** exports `useVulnerabilityCaseListStore = defineStore('vulnerabilityCaseList', ...)`.\n- State: `client: VulnerabilitiesClient | null`, `rows: VulnerabilityCaseRow[]`, `total: number`, `facets`, `nextCursor: string | null`, `view: VulnerabilityCaseView` (default 'all'), `filters: { state?; severity?; exploited?: boolean }`, `status: 'idle' | 'loading' | 'ready' | 'error'`, `selected: string[]`.\n- Actions: `init(client)`, `load(): Promise<void>` (the first page), `loadMore(): Promise<void>`, `setView(view)`, `setFilter(name: 'state' | 'severity' | 'exploited', value)`, `clearFilters()`, `toggleSelected(advisory)`, and `newThisMonth(now: Date): number`, which reads `facets.disclosed_month` for the month of `now`.\n- It builds `createVulnerabilitiesClient()` when `init` was not called.\n\n**4. `src/stores/vulnerabilityCase.ts`** exports `useVulnerabilityCaseStore = defineStore('vulnerabilityCase', ...)`.\n- State: `client`, `detail: VulnerabilityCaseDetail | null`, `status: 'idle' | 'loading' | 'ready' | 'notFound' | 'error'`, `saving: boolean`, `actionError: unknown | null`.\n- Actions: `init(client)`, `load(advisory)`, `assess(assessment)`, `confirm(assessment)`, `close(reason)`, `sendReport(kind)`, `fix(fix)` and `disclose()`.\n- Each acts on `detail.case.advisory` and replaces `detail` with the answer. On failure it sets `actionError` and leaves `detail` unchanged, so what was typed stays on the screen.\n\n**5. Routes** go in `src/views/lists/listRoutes.ts`, never in `src/router/routes.ts`:\n- `{ path: '/vulnerability-cases', name: 'vulnerability-cases', component: VulnerabilityCasesListView, meta: { titleKey: 'vulnerabilities.list.title', roles: ['maintainer', 'hosting_engineer'] } }`;\n- `{ path: '/vulnerability-cases/:advisory', name: 'vulnerability-case', component: VulnerabilityCaseView, meta: { titleKey: 'vulnerabilities.case.title', roles: ['maintainer', 'hosting_engineer'] } }`.\n- The views are lazily imported from `src/views/lists/VulnerabilityCasesListView.vue` and `src/views/vulnerabilities/VulnerabilityCaseView.vue`.\n\n**6. Landmarks.**\n- The list, as on S-F25-L11:\n  - `region` 'KPI strip' and `region` 'Facets', each `aria-busy='true'` while loading;\n  - a `table` that is `aria-busy` while loading, with column headers from `vulnerabilities.list.column.*`;\n  - a `status` holding `vulnerabilities.list.resultCount`;\n  - a link 'vulnerabilities.list.open' on each row;\n  - facet checkboxes labelled with the value text and its count;\n  - chips with a remove button;\n  - a bulk bar when rows are selected, with the button 'vulnerabilities.list.export' (a CSV of the selected rows, made in the browser);\n  - the button 'vulnerabilities.list.new' for a maintainer only;\n  - the error state with 'vulnerabilities.list.retry'.\n- The case view:\n  - `h1` 'vulnerabilities.case.title';\n  - the severity and exploited fields;\n  - a `region` named 'vulnerabilities.case.deadlines', with one row per deadline: its label, 'vulnerabilities.case.due', 'vulnerabilities.case.sent' when done, and its status text. A row that is near or passed is styled as danger and carries the text 'vulnerabilities.case.status.near' or '...passed';\n  - the fix row;\n  - a state badge with 'vulnerabilities.state.<state>';\n  - the history as a timeline under 'vulnerabilities.case.history';\n  - buttons named with 'vulnerabilities.case.action.*', shown when the detail's `actions` hold them, and disabled for a hosting engineer, who also sees 'vulnerabilities.case.readOnly';\n  - offline: the existing `OfflineBanner` (`src/components/states/`, through `useConnection`) shows, and every button is disabled;\n  - loading: the frame and title at once, `PlaceholderRows` that are `aria-busy`, and `LoadProgress` after 1 s;\n  - the empty state 'vulnerabilities.case.empty' for a 404.\n\n**7. Locale files** `src/locales/en/vulnerabilities.json` and `src/locales/fr/vulnerabilities.json` hold the same keys, under one top key `vulnerabilities`:\n- `list.title`, `list.view.all`, `list.view.open`, `list.view.recentlyChanged`;\n- `list.column.advisory`, `.state`, `.notification`, `.fix`, `.disclosed`, `.severity`, `.exploited`;\n- `list.kpi.count`, `list.kpi.newThisMonth`;\n- `list.facet.state`, `.severity`, `.exploited`;\n- `list.resultCount` ('{count} of {total} results'), `list.noResult` ('Nothing matches these filters'), `list.clearFilters`, `list.empty`, `list.new`, `list.export`, `list.error`, `list.retry`, `list.open` ('Open');\n- `state.reported`, `.confirmed`, `.closed`, `.fixed`, `.disclosed`;\n- `severity.critical`, `.high`, `.medium`, `.low`;\n- `exploited.yes`, `exploited.no`;\n- `case.title` ('Vulnerability case (private)'), `case.severity`, `case.exploited`, `case.deadlines`;\n- `case.deadline.earlyWarning`, `.notification`, `.finalReport`, `.disclosure`;\n- `case.due` ('due {date}'), `case.sent` ('sent {date}');\n- `case.status.pending`, `.near`, `.passed`, `.done`;\n- `case.fix`, `case.fixReleased` ('{release} released {date}'), `case.release`, `case.releasedAt`, `case.failingTest`, `case.closureReason`;\n- `case.action.assess`, `.confirm`, `.close`, `.sendEarlyWarning`, `.sendNotification`, `.sendFinalReport`, `.fix`, `.disclose` ('Publish advisory');\n- `case.afterFix` ('(after the fix)'), `case.history`, `case.readOnly`, `case.empty`, `case.loading`, `case.error`, `case.refused`.",
    "wave": 5
  },
  {
    "id": "K25",
    "title": "API: /v1/vulnerability-cases and /v1/vulnerability-alerts router and its problem answers",
    "agent": "implementer",
    "depends_on": [
      "K11",
      "K22",
      "K23"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/v1/vulnerabilities/__init__.py",
      "backend/devops/src/erp_devops/api/v1/vulnerabilities/vulnerability_cases_router.py",
      "backend/devops/src/erp_devops/api/exception_handlers/operation_problem_handler.py"
    ],
    "brief": "Implement `VulnerabilityCasesRouter`, modelled on `backend/devops/src/erp_devops/api/v1/budgets/budgets_router.py`, and extend `OperationProblemHandler`, so that the tests of task K11 pass. The router holds no business rule: it reads the role, validates the body, calls the service and answers.\n\nRead `problem_handler.py` to see whether `ANSWERS` matches exact types or subclasses, and list the errors accordingly. Read `backend/devops/conf/catalogs/error_codes.yaml`: use `ProblemHandler.REQUEST_CODE` for every new answer. If the catalogue lacks an entry a status needs, report it in `blocked_by` rather than edit the catalogue.\n\nThe owner is refused, though S-F25-L12 lists U07 and U13: UC-F25-22 and the security budget say 'maintainers and hosting engineers only', and that wins (TKT-8). Hosting engineers read only (S-F25-22 Read-only).\n\nSpecifications:\n- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md.\n- S-F25-22 docs/specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md.\n- S-F25-L12 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l12-vulnerability-cases.md.\n- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md.\n- BR-F25-12 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md.\n- BR-F25-08 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md.\n- Security docs/specs/05-non-functional/security.md.\n- Performance docs/specs/05-non-functional/performance.md.\n\nInterface (the tests and the code meet on it): `erp_devops.api.v1.vulnerabilities.vulnerability_cases_router.VulnerabilityCasesRouter`, a class router like `BudgetsRouter`.\n- ClassVars: `READERS: ClassVar[Tuple[str, ...]] = (RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER)` and `WRITERS: ClassVar[Tuple[str, ...]] = (RoleGuard.MAINTAINER,)`. `RoleGuard` comes from `erp_devops.api.role_guard`: the header `X-SimpleERP-Role`, with 'maintainer', 'hosting_engineer' and 'owner'.\n- `def __init__(self, cases: VulnerabilityCaseService, alerts: VulnerabilityAlertService, logger: Optional[Logger] = None) -> None`.\n- `@property def router(self) -> APIRouter` returns `APIRouter(tags=['Vulnerability cases'])`. Each route has a `Depends(RoleGuard(...))`, so a missing or other role answers 403. The routes:\n  - `GET /v1/vulnerability-cases` (READERS), with the query `Annotated[VulnerabilityCaseFilter, Query()]`. Answers 200 with `ListPage` JSON (`items`, `next_cursor`, `total`, `facets`).\n  - `POST /v1/vulnerability-cases` (WRITERS), with the body `{advisory, reported_at}`. Answers 201 with `VulnerabilityCaseDetail` JSON.\n  - `GET /v1/vulnerability-cases/{advisory}` (READERS). Answers 200 with the detail, or 404.\n  - `PATCH /v1/vulnerability-cases/{advisory}` (WRITERS), with the body `{severity, exploited}`, calling `assess`. Answers 200 with the detail.\n  - `POST /v1/vulnerability-cases/{advisory}/confirm` (WRITERS), with the body `{severity, exploited}`. Answers 200.\n  - `POST /v1/vulnerability-cases/{advisory}/close` (WRITERS), with the body `{reason}`. Answers 200.\n  - `POST /v1/vulnerability-cases/{advisory}/reports/{kind}` (WRITERS), where `kind` is 'early-warning', 'notification' or 'final-report' (`VulnerabilityReportKind`). Answers 200.\n  - `POST /v1/vulnerability-cases/{advisory}/fix` (WRITERS), with the body `{release, released_at, failing_test}`. Answers 200.\n  - `POST /v1/vulnerability-cases/{advisory}/disclose` (WRITERS). Answers 200.\n  - `GET /v1/vulnerability-alerts` (READERS), with the query `Annotated[PageFilter, Query()]`. Answers 200 with `ListPage` JSON.\n- The detail JSON is `VulnerabilityCaseDetail.model_dump(mode='json')`: `{case: {advisory, state, severity, exploited, reported_at, confirmed_at, exploited_at, closed_at, closure_reason, fix, fix_released_at, failing_test, early_warning_sent_at, notification_sent_at, final_report_sent_at, disclosed_at, changed_at, changed_by}, deadlines: [{kind, due, done_at, status}], history: [case, ...], actions: [...]}`.\n- Each body is read as `Dict[str, JsonValue]` and validated with `Model.model_validate`, so that the model's own `SE` exception reaches the handler, as `BudgetsRouter.amount_of` does.\n- The caller's role is `ActorRole(request.headers[RoleGuard.HEADER])`, passed as `by`.\n\n`erp_devops.api.exception_handlers.operation_problem_handler.OperationProblemHandler` extends its maps. Each status uses `ProblemHandler.REQUEST_CODE`, and each subclass is listed explicitly if the handler matches exact types.\n- `ANSWERS` adds:\n  - `SEVulnerabilityCaseNotFoundError`: 404;\n  - `SEVulnerabilityCaseTransitionRefusedError`, `SEVulnerabilityCaseDisclosureBeforeFixError` and `SEVulnerabilityCaseReportRefusedError`: 409;\n  - `SEVulnerabilityCaseAdvisoryRefusedError`: 502;\n  - `SEVulnerabilityCaseAdvisoryNotAnsweringError`: 503.\n- `INVALID_REQUESTS` (422) adds `SEInvalidVulnerabilityCaseOpeningException`, `SEInvalidVulnerabilityAssessmentException`, `SEInvalidVulnerabilityClosureException`, `SEInvalidVulnerabilityFixException` and `SEInvalidVulnerabilityCaseFilterException`, from `erp_devops.models.vulnerabilities.changes.exceptions`.\n\nThe tests build the services with `VulnerabilityServices(store, config, github, secrets_dir, logger)` of `erp_devops.service.vulnerabilities.vulnerability_services`, whose `case_service` and `alert_service` attributes they pass to the router. The clock is set by giving `case_service.clock` and `alert_service.clock` a fixed callable after construction.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/api/v1/vulnerabilities backend/devops/tests/api/v1/budgets -n 2` passes; `uv run ruff check backend/devops` and `uv run ruff format --check` on the files pass; `uv run mypy backend/devops/src` passes.",
    "interface": "`erp_devops.api.v1.vulnerabilities.vulnerability_cases_router.VulnerabilityCasesRouter`, a class router like `BudgetsRouter`.\n- ClassVars: `READERS: ClassVar[Tuple[str, ...]] = (RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER)` and `WRITERS: ClassVar[Tuple[str, ...]] = (RoleGuard.MAINTAINER,)`. `RoleGuard` comes from `erp_devops.api.role_guard`: the header `X-SimpleERP-Role`, with 'maintainer', 'hosting_engineer' and 'owner'.\n- `def __init__(self, cases: VulnerabilityCaseService, alerts: VulnerabilityAlertService, logger: Optional[Logger] = None) -> None`.\n- `@property def router(self) -> APIRouter` returns `APIRouter(tags=['Vulnerability cases'])`. Each route has a `Depends(RoleGuard(...))`, so a missing or other role answers 403. The routes:\n  - `GET /v1/vulnerability-cases` (READERS), with the query `Annotated[VulnerabilityCaseFilter, Query()]`. Answers 200 with `ListPage` JSON (`items`, `next_cursor`, `total`, `facets`).\n  - `POST /v1/vulnerability-cases` (WRITERS), with the body `{advisory, reported_at}`. Answers 201 with `VulnerabilityCaseDetail` JSON.\n  - `GET /v1/vulnerability-cases/{advisory}` (READERS). Answers 200 with the detail, or 404.\n  - `PATCH /v1/vulnerability-cases/{advisory}` (WRITERS), with the body `{severity, exploited}`, calling `assess`. Answers 200 with the detail.\n  - `POST /v1/vulnerability-cases/{advisory}/confirm` (WRITERS), with the body `{severity, exploited}`. Answers 200.\n  - `POST /v1/vulnerability-cases/{advisory}/close` (WRITERS), with the body `{reason}`. Answers 200.\n  - `POST /v1/vulnerability-cases/{advisory}/reports/{kind}` (WRITERS), where `kind` is 'early-warning', 'notification' or 'final-report' (`VulnerabilityReportKind`). Answers 200.\n  - `POST /v1/vulnerability-cases/{advisory}/fix` (WRITERS), with the body `{release, released_at, failing_test}`. Answers 200.\n  - `POST /v1/vulnerability-cases/{advisory}/disclose` (WRITERS). Answers 200.\n  - `GET /v1/vulnerability-alerts` (READERS), with the query `Annotated[PageFilter, Query()]`. Answers 200 with `ListPage` JSON.\n- The detail JSON is `VulnerabilityCaseDetail.model_dump(mode='json')`: `{case: {advisory, state, severity, exploited, reported_at, confirmed_at, exploited_at, closed_at, closure_reason, fix, fix_released_at, failing_test, early_warning_sent_at, notification_sent_at, final_report_sent_at, disclosed_at, changed_at, changed_by}, deadlines: [{kind, due, done_at, status}], history: [case, ...], actions: [...]}`.\n- Each body is read as `Dict[str, JsonValue]` and validated with `Model.model_validate`, so that the model's own `SE` exception reaches the handler, as `BudgetsRouter.amount_of` does.\n- The caller's role is `ActorRole(request.headers[RoleGuard.HEADER])`, passed as `by`.\n\n`erp_devops.api.exception_handlers.operation_problem_handler.OperationProblemHandler` extends its maps. Each status uses `ProblemHandler.REQUEST_CODE`, and each subclass is listed explicitly if the handler matches exact types.\n- `ANSWERS` adds:\n  - `SEVulnerabilityCaseNotFoundError`: 404;\n  - `SEVulnerabilityCaseTransitionRefusedError`, `SEVulnerabilityCaseDisclosureBeforeFixError` and `SEVulnerabilityCaseReportRefusedError`: 409;\n  - `SEVulnerabilityCaseAdvisoryRefusedError`: 502;\n  - `SEVulnerabilityCaseAdvisoryNotAnsweringError`: 503.\n- `INVALID_REQUESTS` (422) adds `SEInvalidVulnerabilityCaseOpeningException`, `SEInvalidVulnerabilityAssessmentException`, `SEInvalidVulnerabilityClosureException`, `SEInvalidVulnerabilityFixException` and `SEInvalidVulnerabilityCaseFilterException`, from `erp_devops.models.vulnerabilities.changes.exceptions`.\n\nThe tests build the services with `VulnerabilityServices(store, config, github, secrets_dir, logger)` of `erp_devops.service.vulnerabilities.vulnerability_services`, whose `case_service` and `alert_service` attributes they pass to the router. The clock is set by giving `case_service.clock` and `alert_service.clock` a fixed callable after construction.",
    "wave": 6
  },
  {
    "id": "K26",
    "title": "API wiring: vulnerability services, router, alert job in the lifespan and the OpenAPI snapshot",
    "agent": "implementer",
    "depends_on": [
      "K12",
      "K17",
      "K23",
      "K24",
      "K25"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/app_factory.py",
      "backend/devops/src/erp_devops/api/app_lifespan.py",
      "backend/devops/tests/api/openapi_before.json"
    ],
    "brief": "Wire the vulnerability cases into the devops application, so that the tests of task K12 pass and the whole service suite stays green:\n- build `VulnerabilityServices` in `AppFactory.build()`;\n- give its case service to `RequestService`;\n- include the router and add the tag;\n- run the alert job through the lifespan.\n\nReorder `build()` so that the services exist before `AppLifespan` is constructed. In `AppLifespan`, start the job's `run()` as a task after `initialize()`. When the lifespan ends, even after a failure, close the job, await the task, and log any task failure at ERROR. Keep the MCP session manager as it is.\n\nThen regenerate `backend/devops/tests/api/openapi_before.json` from `AppFactory(DevopsConfig()).build().openapi()`, written with `json.dumps(..., indent=2, sort_keys=True)`, as `tests/api/test_openapi.py` checks. Check the diff: it should only add the new paths, schemas and tag.\n\nSpecifications:\n- D438 docs/specs/06-decisions/technical/d438-repository-layout.md.\n- D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md.\n- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md, E2.\n- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md.\n- AGENT.md 'Layout' and 'Lifecycle and factories'.\n\nInterface (the tests and the code meet on it): 1. `erp_devops.api.app_lifespan.AppLifespan`.\n- `def __init__(self, logger: Optional[Logger] = None, mcp_server: Optional[CopyMcpServer] = None, alert_job: Optional[AsyncRunnable] = None) -> None`, where `AsyncRunnable` comes from `erp_devops.lifecycle.runnables.async_runnable`.\n- In `__call__(application)`, when `alert_job` is set:\n  - it awaits `alert_job.initialize()` and starts `alert_job.run()` as an `asyncio` task before it yields;\n  - when the lifespan ends, even after a failure, it awaits `alert_job.close()`, then the task, and logs a task failure at ERROR.\n- The MCP session manager stays as it is.\n\n2. `erp_devops.api.app_factory.AppFactory.build()`:\n- builds `VulnerabilityServices(self.config.store, self.config.vulnerabilities, self.config.github, intake.secrets_dir, self.logger)`;\n- passes `cases=vulnerabilities.case_service` to `RequestService`;\n- sets `application.state.vulnerability_case_service` and `application.state.vulnerability_alert_service`;\n- includes `VulnerabilityCasesRouter(vulnerabilities.case_service, vulnerabilities.alert_service, self.logger).router`;\n- gives `AppLifespan` the job `vulnerabilities.alert_job_factory.create()`.\n- `TAGS` gains `{'name': 'Vulnerability cases', 'description': 'The vulnerability cases under the CRA and their deadline alerts (E-F25-12).'}`.\n\n3. `DevopsConfig.vulnerabilities` is a `VulnerabilitiesConfig` (`disclosure_delay_d`, `alert_lead_h`, `alert_check_interval_s`).\n\n4. `VulnerabilityAlertJobFactory(alerts: VulnerabilityAlertService, interval_s: float, logger=None).create() -> VulnerabilityAlertJob`, whose `checks_count: int` is read after a run.",
    "done_when": "`uv run --package devops pytest backend/devops/tests -n 2` passes (the whole service suite, test_openapi.py included); `uv run ruff check backend/devops` and `uv run ruff format --check` on the edited Python files pass; `uv run mypy backend/devops/src` passes; `uv run pytest tests/conventions -n 2` passes.",
    "interface": "1. `erp_devops.api.app_lifespan.AppLifespan`.\n- `def __init__(self, logger: Optional[Logger] = None, mcp_server: Optional[CopyMcpServer] = None, alert_job: Optional[AsyncRunnable] = None) -> None`, where `AsyncRunnable` comes from `erp_devops.lifecycle.runnables.async_runnable`.\n- In `__call__(application)`, when `alert_job` is set:\n  - it awaits `alert_job.initialize()` and starts `alert_job.run()` as an `asyncio` task before it yields;\n  - when the lifespan ends, even after a failure, it awaits `alert_job.close()`, then the task, and logs a task failure at ERROR.\n- The MCP session manager stays as it is.\n\n2. `erp_devops.api.app_factory.AppFactory.build()`:\n- builds `VulnerabilityServices(self.config.store, self.config.vulnerabilities, self.config.github, intake.secrets_dir, self.logger)`;\n- passes `cases=vulnerabilities.case_service` to `RequestService`;\n- sets `application.state.vulnerability_case_service` and `application.state.vulnerability_alert_service`;\n- includes `VulnerabilityCasesRouter(vulnerabilities.case_service, vulnerabilities.alert_service, self.logger).router`;\n- gives `AppLifespan` the job `vulnerabilities.alert_job_factory.create()`.\n- `TAGS` gains `{'name': 'Vulnerability cases', 'description': 'The vulnerability cases under the CRA and their deadline alerts (E-F25-12).'}`.\n\n3. `DevopsConfig.vulnerabilities` is a `VulnerabilitiesConfig` (`disclosure_delay_d`, `alert_lead_h`, `alert_check_interval_s`).\n\n4. `VulnerabilityAlertJobFactory(alerts: VulnerabilityAlertService, interval_s: float, logger=None).create() -> VulnerabilityAlertJob`, whose `checks_count: int` is read after a run.",
    "wave": 7
  },
  {
    "id": "K33",
    "title": "README: devops service, with the vulnerability case",
    "agent": "doc-writer",
    "depends_on": [
      "K15",
      "K16",
      "K17",
      "K18",
      "K19",
      "K20",
      "K21",
      "K22",
      "K23",
      "K24",
      "K25",
      "K26"
    ],
    "files": [
      "backend/devops/README.md",
      "backend/devops/.graphify/graph.svg",
      "backend/devops/.graphify/GRAPH_REPORT.md"
    ],
    "brief": "Update `backend/devops/README.md` for the vulnerability case (TKT-29), with the `readme` skill (`.claude/skills/readme/`) and the shape of the root README. Then redraw its graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops`.\n\n**Business logic:** what the case enforces and why a company needs it, with the IDs:\n- the CRA deadlines: early warning in 24 h, notification in 72 h, final report 14 days after the fix (BR-F25-15, CR-FR-168);\n- reports stay private, with no public issue (BR-F25-12);\n- a fix starts with a failing test (BR-F25-08);\n- disclosure only once fixed, with a configurable 90-day disclosure due date;\n- closing a non-vulnerability closes its advisory, so the reporter is told (FL-F25-06 E1);\n- the maintainers' alerts before each deadline (FL-F25-06 E2).\n\n**How it works:** step by step, each step linked to its file:\n1. the intake opens a Reported case;\n2. the case service and its transitions;\n3. the CRA deadline calculator;\n4. the append-only case and alert files beside the runs file;\n5. the PATCH of the GitHub advisory;\n6. the alert job run by the lifespan;\n7. the `/v1/vulnerability-cases` and `/v1/vulnerability-alerts` routes and their rights.\n\nAdd these to the Mermaid diagram.\n\n**Configuration:** the `vulnerabilities` section of `conf/app.yaml`.\n\n**Structure:** the new folders, one comment each.\n\nDo not touch `backend/README.md`: it is a container folder, and `ticket_tree.py integrate` redraws it. `frontend/devops/README.md` and `frontend/README.md` are held by open ticket T1.32 and are left out of this ticket (see the assumptions). Write plain British English, with no em dash.\n\nSpecifications to link:\n- UC-F25-22 docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md\n- BR-F25-15 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md\n- BR-F25-12 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md\n- BR-F25-08 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md\n- E-F25-12 docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md\n- FL-F25-06 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md\n- S-F25-22 docs/specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md\n- S-F25-L12 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l12-vulnerability-cases.md\n- D438 docs/specs/06-decisions/technical/d438-repository-layout.md\n- D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md\n- the Security page docs/technical/security/security.md",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/devops` prints nothing.",
    "interface": "",
    "wave": 8
  }
]
```

</details>
