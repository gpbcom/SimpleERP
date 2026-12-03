# T1.33: Governance screens, plan

**Plan:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [🏗️ Repository layout](../../technical/architecture/repository-layout.md)
- [📝 UC-F25-12 Approve or refuse agents' tickets](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md)
- [📝 UC-F25-13 Ask the agents for changes](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md)
- [📝 UC-F25-17 Control the agents' rights and audit](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md)
- [📝 UC-F25-18 Follow the agents' costs and budgets](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md)
- [📝 UC-F25-19 Measure the quality of the agents' work](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md)
- [📏 BR-F25-05 Agents never merge or deploy](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md)
- [📏 BR-F25-07 Approval before Ready](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md)
- [📏 BR-F25-11 Agents are metered and audited](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md)
- [📏 BR-F25-16 Agents' spec pull requests checked first](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md)
- [📏 BR-F25-17 Declined requests stay public as votes](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md)
- [🗃️ E-F25-05 Agent pull request](../../specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md)
- [🗃️ E-F25-06 Agent ticket](../../specs/02-functional/f25-devops-agents/data/e-f25-06-agent-ticket.md)
- [🗃️ E-F25-08 Approval](../../specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md)
- [🗃️ E-F25-10 Agent run](../../specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md)
- [🗃️ E-F25-13 Spec check report](../../specs/02-functional/f25-devops-agents/data/e-f25-13-spec-check-report.md)
- [🗃️ E-F25-14 Vote](../../specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md)
- [📜 D434 Maintainers approve agents' work](../../specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md)
- [📜 D441 The approval label reported and reverted](../../specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md)
- [📜 D438 Repository layout](../../specs/06-decisions/technical/d438-repository-layout.md)
- [📜 D408 Performance targets and resource profiles](../../specs/06-decisions/technical/d408-performance-and-profiles.md)
- [🖥️ S-F25-12 Approvals](../../specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-12-approvals.md)
- [🖥️ S-F25-13 Revisions](../../specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-13-revisions.md)
- [🖥️ S-F25-17 Agent rights](../../specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-17-agent-rights.md)
- [🖥️ S-F25-18 Agent costs](../../specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-18-agent-costs.md)
- [🖥️ S-F25-19 Agent quality](../../specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-19-agent-quality.md)
- [🗂️ S-F25-L08 Approvals](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l08-approvals.md)
- [🗂️ S-F25-L10 Agent runs](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l10-agent-runs.md)
- [⚡ Performance](../../specs/05-non-functional/performance.md#measures)
<!-- /ticket:specs -->

## Summary

T1.33 builds the governance screens of F25 in frontend/devops: S-F25-12 Approvals, S-F25-13 Revisions, S-F25-17 Agent rights, S-F25-18 Agent costs, S-F25-19 Agent quality, and the lists S-F25-L08 Approvals and S-F25-L10 Agent runs. Each persona gets the rights the F25 permissions matrix gives it.

The plan has 21 tasks in 6 waves.

- **Wave 1 (8 test-writers):** four Playwright tasks in frontend/devops/e2e/governance/. Together they cover every screen state of the screen pages and their mock-ups (normal, empty, loading, error, read-only, offline, the entity-state badges, E1) and every list state (loading, listed, filtered, no result, empty, selected, error), plus the acceptance criteria of UC-F25-12/13/17/18/19. K01 owns the shared e2e fixtures. Four Vitest tasks cover the API modules with a stand-in devops server, the permissions matrix with the stores and routes, and the views in two groups.
- **Wave 2 (4 tasks):** the English and French texts, the two groups of API modules, and the permissions matrix.
- **Wave 3 (3 tasks):** the two shared screen parts (the screen-state frame and the aggregated list frame) and the two groups of Pinia stores.
- **Wave 4 (4 tasks):** the views, one task per screen group.
- **Wave 5 (1 task):** routes, navigation and route guards. It is the only task whose done_when runs Playwright against compose.e2e.yaml.
- **Wave 6 (1 task):** a doc-writer updates frontend/devops/README.md and frontend/README.md and their .graphify folders (TKT-29).

Shared files (locales, routes.ts, items.ts, the e2e fixtures, the stand-in server) each have one owner. No two tasks of a wave share a file. Every implementation task depends on its test-writer tasks, and the front-end tasks depend on the Playwright tasks (TKT-21).

## Assumptions

- Prerequisites per the ticket graph are T1.09, T1.23 and T1.25; the services behind the screens are taken as built by them.
- frontend/devops is the folder of the private repository of the closed hosted services (P1 page and repository-layout.md), so tooling follows this repository's layout.
- The epic row E1.6 has no anchor of its own, so the epic link points to the #epics section of the phase page.
- The use cases' acceptance criteria are terse and are written as given, with no behaviour added.
- I had no shell, so check_ticket.py and spec_ids.py were not run; links were built from the page paths and titles read directly. I also added a .gitkeep in tests-evidences/ so the folder exists.
- frontend/devops, its scaffold (Vite, Pinia, i18n set up with src/locales/en.json and fr.json, src/router/routes.ts, src/navigation/items.ts, the devops API client, the sign-in, e2e/playwright.config.ts and e2e/fixtures/test.ts), its Dockerfile, its README and its place in compose.e2e.yaml are taken as built by T1.09, a prerequisite, on the layout of frontend/backoffice. The exact file paths of this plan follow that layout. If T1.09 used other names, the workers adapt to them and report the difference.
- The code is written in this repository's frontend/devops, the area the roadmap row and the ticket graph give T1.33, even though the P1 page places the closed hosted services in a private repository laid out like this one (TICKET.md assumption).
- The devops service's endpoints and bodies (approvals, revisions, rights and audit, costs and budgets, quality figures, agent runs) are taken from its OpenAPI document as T1.12, T1.23 and T1.25 build it. A missing endpoint is reported as blocked, never invented. backend/devops is not changed by this ticket.
- The Playwright tests run against the real images of compose.e2e.yaml. They use Playwright's page.route only to force the loading, error and offline states, and to give the figures the acceptance criteria name (214.00 EUR, 71 %, failing spec checks, too few runs), because seeding the devops service is outside this ticket's area (frontend/devops). The reviewer should confirm that this reading of 'against the real images' is acceptable.
- Rights per persona, from the permissions matrix and the screens' read-only states. Approvals: maintainer acts, hosting engineer reads. Revisions: maintainer comments, the customer (owner) reads. Agent rights: hosting engineer edits, maintainer reads. Agent costs: hosting engineer sets budgets, maintainer and owner read (the matrix gives the maintainer only 'quality' on that row, though UC-F25-18 lists the maintainer, so the narrower right is taken). Agent quality: maintainer only, always read-only. A persona without a right is not offered the menu item, and the route guard refuses the route.
- The mock-up 5-quality shows 72 % approved first time while UC-F25-19 says 71 %. The tests use 71 % from the acceptance criterion, and the mock-up figure is taken as an example.
- The aggregated list building blocks (KPI strip, facet panel, data table, chips, bulk bar, chart) are reused from what T1.09 built for S-F25-L01 to L03 or from @simpleerp/ui where they exist. GovernanceListFrame only composes them. List actions whose service the devops API does not offer yet (Ask about this list, which needs the AI assistant, and pinning a chart to the home screen) are left out and recorded as follow-ups.
- The texts are added under a `governance` key of the app's existing en.json and fr.json, owned by one task (K09). A view that needs a key K09 did not write reports it as blocked, and the key goes back to K09 (TKT-19).
- The test-writers of wave 1 share two files written in the same wave: frontend/devops/e2e/fixtures/governance.ts (K01) and frontend/devops/tests/api/governance/standInGovernance.ts (K05). Their exports are fixed in every brief that uses them, so that the wave stays parallel.
- The doc-writer task owns frontend/devops/.graphify/ and frontend/.graphify/ with the two files seen in frontend/.graphify today (graph.svg, GRAPH_REPORT.md). If readmes.py graph writes other files there, they belong to the same task.

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07), [K08](#k08) | 8 of 8 |
| 2 | [K09](#k09), [K10](#k10), [K11](#k11), [K12](#k12) | 4 of 4 |
| 3 | [K13](#k13), [K14](#k14), [K15](#k15) | 3 of 3 |
| 4 | [K16](#k16), [K17](#k17), [K18](#k18), [K19](#k19) | 4 of 4 |
| 5 | [K20](#k20) | 1 of 1 |
| 6 | [K21](#k21) | 1 of 1 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Playwright tests of S-F25-12 Approvals and S-F25-L08 Approvals, with the shared governance e2e fixtures | 🧪 test-writer | none | [K09](#k09), [K16](#k16), [K20](#k20) |
| 1 | [K02](#k02) Playwright tests of S-F25-13 Revisions | 🧪 test-writer | none | [K09](#k09), [K17](#k17), [K20](#k20) |
| 1 | [K03](#k03) Playwright tests of S-F25-17 Agent rights and S-F25-L10 Agent runs | 🧪 test-writer | none | [K09](#k09), [K18](#k18), [K20](#k20) |
| 1 | [K04](#k04) Playwright tests of S-F25-18 Agent costs and S-F25-19 Agent quality | 🧪 test-writer | none | [K09](#k09), [K19](#k19), [K20](#k20) |
| 1 | [K05](#k05) Vitest tests of the governance API modules, with a stand-in devops server | 🧪 test-writer | none | [K10](#k10), [K11](#k11) |
| 1 | [K06](#k06) Vitest tests of the governance permissions, stores and routes | 🧪 test-writer | none | [K12](#k12), [K14](#k14), [K15](#k15), [K20](#k20) |
| 1 | [K07](#k07) Vitest tests of the Approvals, Revisions and Approvals list views and the screen-state frame | 🧪 test-writer | none | [K09](#k09), [K13](#k13), [K16](#k16), [K17](#k17) |
| 1 | [K08](#k08) Vitest tests of the Agent rights, costs, quality and runs list views and the list frame | 🧪 test-writer | none | [K09](#k09), [K13](#k13), [K18](#k18), [K19](#k19) |
| 2 | [K09](#k09) English and French texts of the governance screens | 🖥️ frontend-implementer | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K07](#k07), [K08](#k08) | [K13](#k13), [K16](#k16), [K17](#k17), [K18](#k18), [K19](#k19), [K21](#k21) |
| 2 | [K10](#k10) API modules of approvals and revisions | 🖥️ frontend-implementer | [K05](#k05) | [K14](#k14), [K21](#k21) |
| 2 | [K11](#k11) API modules of agent rights, costs, quality and runs | 🖥️ frontend-implementer | [K05](#k05) | [K15](#k15), [K21](#k21) |
| 2 | [K12](#k12) Governance permissions matrix | 🖥️ frontend-implementer | [K06](#k06) | [K16](#k16), [K17](#k17), [K18](#k18), [K19](#k19), [K20](#k20), [K21](#k21) |
| 3 | [K13](#k13) Shared governance screen parts: the screen-state frame and the aggregated list frame | 🖥️ frontend-implementer | [K07](#k07), [K08](#k08), [K09](#k09) | [K16](#k16), [K17](#k17), [K18](#k18), [K19](#k19), [K21](#k21) |
| 3 | [K14](#k14) Pinia stores of approvals, revisions and the approvals list | 🖥️ frontend-implementer | [K06](#k06), [K10](#k10) | [K16](#k16), [K17](#k17), [K21](#k21) |
| 3 | [K15](#k15) Pinia stores of agent rights, costs, quality and the agent runs list | 🖥️ frontend-implementer | [K06](#k06), [K11](#k11) | [K18](#k18), [K19](#k19), [K21](#k21) |
| 4 | [K16](#k16) Views of S-F25-12 Approvals and S-F25-L08 Approvals | 🖥️ frontend-implementer | [K01](#k01), [K07](#k07), [K09](#k09), [K12](#k12), [K13](#k13), [K14](#k14) | [K20](#k20), [K21](#k21) |
| 4 | [K17](#k17) View of S-F25-13 Revisions | 🖥️ frontend-implementer | [K02](#k02), [K07](#k07), [K09](#k09), [K12](#k12), [K13](#k13), [K14](#k14) | [K20](#k20), [K21](#k21) |
| 4 | [K18](#k18) Views of S-F25-17 Agent rights and S-F25-L10 Agent runs | 🖥️ frontend-implementer | [K03](#k03), [K08](#k08), [K09](#k09), [K12](#k12), [K13](#k13), [K15](#k15) | [K20](#k20), [K21](#k21) |
| 4 | [K19](#k19) Views of S-F25-18 Agent costs and S-F25-19 Agent quality | 🖥️ frontend-implementer | [K04](#k04), [K08](#k08), [K09](#k09), [K12](#k12), [K13](#k13), [K15](#k15) | [K20](#k20), [K21](#k21) |
| 5 | [K20](#k20) Routes, navigation and route guards of the governance screens | 🖥️ frontend-implementer | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K06](#k06), [K12](#k12), [K16](#k16), [K17](#k17), [K18](#k18), [K19](#k19) | [K21](#k21) |
| 6 | [K21](#k21) READMEs of frontend/devops and frontend with their graphify graphs | 📝 doc-writer | [K09](#k09), [K10](#k10), [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14), [K15](#k15), [K16](#k16), [K17](#k17), [K18](#k18), [K19](#k19), [K20](#k20) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Playwright tests of S-F25-12 Approvals and S-F25-L08 Approvals, with the shared governance e2e fixtures"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Playwright tests of S-F25-13 Revisions"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Playwright tests of S-F25-17 Agent rights and S-F25-L10 Agent runs"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Playwright tests of S-F25-18 Agent costs and S-F25-19 Agent quality"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Vitest tests of the governance API modules, with a stand-in devops server"]:::test_writer
    K06["K06 · 🧪 test-writer<br/>Vitest tests of the governance permissions, stores and routes"]:::test_writer
    K07["K07 · 🧪 test-writer<br/>Vitest tests of the Approvals, Revisions and Approvals list views and the screen-state frame"]:::test_writer
    K08["K08 · 🧪 test-writer<br/>Vitest tests of the Agent rights, costs, quality and runs list views and the list frame"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K09["K09 · 🖥️ frontend-implementer<br/>English and French texts of the governance screens"]:::frontend_implementer
    K10["K10 · 🖥️ frontend-implementer<br/>API modules of approvals and revisions"]:::frontend_implementer
    K11["K11 · 🖥️ frontend-implementer<br/>API modules of agent rights, costs, quality and runs"]:::frontend_implementer
    K12["K12 · 🖥️ frontend-implementer<br/>Governance permissions matrix"]:::frontend_implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K13["K13 · 🖥️ frontend-implementer<br/>Shared governance screen parts: the screen-state frame and the aggregated list frame"]:::frontend_implementer
    K14["K14 · 🖥️ frontend-implementer<br/>Pinia stores of approvals, revisions and the approvals list"]:::frontend_implementer
    K15["K15 · 🖥️ frontend-implementer<br/>Pinia stores of agent rights, costs, quality and the agent runs list"]:::frontend_implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K16["K16 · 🖥️ frontend-implementer<br/>Views of S-F25-12 Approvals and S-F25-L08 Approvals"]:::frontend_implementer
    K17["K17 · 🖥️ frontend-implementer<br/>View of S-F25-13 Revisions"]:::frontend_implementer
    K18["K18 · 🖥️ frontend-implementer<br/>Views of S-F25-17 Agent rights and S-F25-L10 Agent runs"]:::frontend_implementer
    K19["K19 · 🖥️ frontend-implementer<br/>Views of S-F25-18 Agent costs and S-F25-19 Agent quality"]:::frontend_implementer
  end
  subgraph W5["Wave 5"]
    direction TB
    K20["K20 · 🖥️ frontend-implementer<br/>Routes, navigation and route guards of the governance screens"]:::frontend_implementer
  end
  subgraph W6["Wave 6"]
    direction TB
    K21["K21 · 📝 doc-writer<br/>READMEs of frontend/devops and frontend with their graphify graphs"]:::doc_writer
  end
  K01 --> K09
  K02 --> K09
  K03 --> K09
  K04 --> K09
  K07 --> K09
  K08 --> K09
  K05 --> K10
  K05 --> K11
  K06 --> K12
  K07 --> K13
  K08 --> K13
  K09 --> K13
  K06 --> K14
  K10 --> K14
  K06 --> K15
  K11 --> K15
  K01 --> K16
  K07 --> K16
  K09 --> K16
  K12 --> K16
  K13 --> K16
  K14 --> K16
  K02 --> K17
  K07 --> K17
  K09 --> K17
  K12 --> K17
  K13 --> K17
  K14 --> K17
  K03 --> K18
  K08 --> K18
  K09 --> K18
  K12 --> K18
  K13 --> K18
  K15 --> K18
  K04 --> K19
  K08 --> K19
  K09 --> K19
  K12 --> K19
  K13 --> K19
  K15 --> K19
  K01 --> K20
  K02 --> K20
  K03 --> K20
  K04 --> K20
  K06 --> K20
  K12 --> K20
  K16 --> K20
  K17 --> K20
  K18 --> K20
  K19 --> K20
  K09 --> K21
  K10 --> K21
  K11 --> K21
  K12 --> K21
  K13 --> K21
  K14 --> K21
  K15 --> K21
  K16 --> K21
  K17 --> K21
  K18 --> K21
  K19 --> K21
  K20 --> K21
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef frontend_implementer fill:#e0f2f1,stroke:#0f766e,color:#053b36
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Playwright tests of S-F25-12 Approvals and S-F25-L08 Approvals, with the shared governance e2e fixtures

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K09](#k09), [K16](#k16), [K20](#k20) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/fixtures/governance.ts`
- `frontend/devops/e2e/fixtures/governance/approvalsData.ts`
- `frontend/devops/e2e/governance/approvals.e2e.ts`
- `frontend/devops/e2e/governance/approvals-list.e2e.ts`

**Done when:** `pnpm --filter ./frontend/devops exec playwright test --config e2e/playwright.config.ts --list e2e/governance/approvals.e2e.ts e2e/governance/approvals-list.e2e.ts` lists one test per state and criterion named above. `pnpm --filter ./frontend/devops run lint` reports nothing on the four files.

**Brief:**

Write the Playwright tests of the Approvals screen and the Approvals list of frontend/devops, the DevOps console that T1.09 scaffolds like frontend/backoffice. Read what T1.09 left in frontend/devops/e2e/ first (playwright.config.ts, fixtures/test.ts with its automatic accessibility check, any sign-in helper) and reuse it. The tests run against the real images of compose.e2e.yaml, never a dev server (AGENT.md, TKT-21).

1. Shared fixtures, in frontend/devops/e2e/fixtures/governance.ts. The other e2e tasks of this wave import them, so export exactly these:
- `type GovernancePersona = 'maintainer' | 'hosting-engineer' | 'owner'`
- `signInAs(page: Page, persona: GovernancePersona): Promise<void>`, using the sign-in T1.09's e2e fixtures use.
- `answerWith(page: Page, pattern: string, body: unknown, status?: number): Promise<void>`, which fulfils the devops API calls matching `pattern` with a JSON body.
- `holdLoading(page: Page, pattern: string): Promise<() => void>`, which holds the matching calls until the returned release is called.
- `failCalls(page: Page, pattern: string, code: string): Promise<void>`, which answers with an `application/problem+json` refusal carrying a D122 error code.
- `goOffline(context: BrowserContext): Promise<void>` and `goOnline(context: BrowserContext): Promise<void>`.

2. Data for this screen, in frontend/devops/e2e/fixtures/governance/approvalsData.ts: the tickets waiting for approval, for example #319 Specify invoice split and #320 Accounting entries as the mock-ups show; one ticket whose spec check report fails; the E1 refusal.

3. approvals.e2e.ts, one test per state of docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-12-approvals.md and of its mock-ups:
- docs/specs/04-ux/mockups/src/f25-devops-agents/04-approve-and-govern/u47-simpleerp-maintainer/1-approve-desktop.html and 1-approve-phone.html
- states/s-f25-12-approvals-empty-desktop.html, -loading-desktop.html, -read-only-desktop.html and -offline-phone.html
- states/u47-simpleerp-maintainer/s-f25-12-approvals-e-f25-08-approval-active-{desktop,phone}.html

The states to cover:
- Normal: tickets waiting, for the maintainer.
- Empty: "Nothing to approve".
- Loading: the frame and titles show at once with placeholder rows.
- Error: the D122 error pattern.
- Read-only: a hosting engineer reads, with no Approve.
- Offline, on the phone viewport: a banner, every action disabled, nothing queued.
- The badge "Active" of E-F25-08.

Add the acceptance criteria of docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md:
- Approved, then Ready (BR-F25-07, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md).
- Refused, then a public vote (BR-F25-17, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md, E-F25-14 docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md).
- Spec checks failing, then the ticket waits and Approve is disabled (BR-F25-16, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md, E-F25-13 docs/specs/02-functional/f25-devops-agents/data/e-f25-13-spec-check-report.md).
- Approve is not shown to a non-maintainer (docs/specs/02-functional/f25-devops-agents/permissions.md, D434 docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md, D441 docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md).
- The E1 message of mock-up 04-approve-and-govern/u47-simpleerp-maintainer/e1-ready-refused-desktop.html: "This ticket cannot move to Ready", "It still carries needs-maintainer-approval", the action "Approve it first" and "ref. F25-APPROVAL".
- The screen shows within 1 second (D408, docs/specs/06-decisions/technical/d408-performance-and-profiles.md, docs/specs/05-non-functional/performance.md).

Entities: E-F25-06 docs/specs/02-functional/f25-devops-agents/data/e-f25-06-agent-ticket.md and E-F25-08 docs/specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md.

4. approvals-list.e2e.ts, one test per state of docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l08-approvals.md (mock-ups lists/s-f25-l08-approvals-u47-simpleerp-maintainer-{desktop,phone}.html):
- Loading: placeholders.
- Listed: the first 50 rows from the server, with the KPI count and the facet State.
- Filtered: chips and result count.
- No result: "Nothing matches these filters" with Clear filters.
- Empty.
- Selected: the bulk bar.
- Error: with Retry.
- The columns Ticket and State, and Open › going to S-F25-12.
- On the phone, the facet drawer.
- The first page within 1 second.

Use role and label locators and English texts from the pages. Assert no behaviour the pages do not state (TKT-8). Repository layout: D438 docs/specs/06-decisions/technical/d438-repository-layout.md and docs/technical/architecture/repository-layout.md.

### <a id="k02"></a>K02: Playwright tests of S-F25-13 Revisions

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K09](#k09), [K17](#k17), [K20](#k20) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/fixtures/governance/revisionsData.ts`
- `frontend/devops/e2e/governance/revisions.e2e.ts`

**Done when:** `pnpm --filter ./frontend/devops exec playwright test --config e2e/playwright.config.ts --list e2e/governance/revisions.e2e.ts` lists one test per state, badge and criterion named above. `pnpm --filter ./frontend/devops run lint` reports nothing on the two files.

**Brief:**

Write the Playwright tests of the Revisions screen of frontend/devops, the DevOps console T1.09 scaffolds. They run against the real images of compose.e2e.yaml (AGENT.md, TKT-21).

Import the shared helpers from frontend/devops/e2e/fixtures/governance.ts. Task K01 writes that file in this same wave with exactly these exports:
- `GovernancePersona` ('maintainer' | 'hosting-engineer' | 'owner')
- `signInAs(page, persona)`
- `answerWith(page, pattern, body, status?)`
- `holdLoading(page, pattern)`, which returns a release function
- `failCalls(page, pattern, code)`
- `goOffline(context)` and `goOnline(context)`

Import the test and expect from T1.09's e2e/fixtures/test.ts.

Put this screen's data in frontend/devops/e2e/fixtures/governance/revisionsData.ts: an agent pull request in each state, a comment and its revision ("Comment: also cover credit notes on a split invoice.", "Agent: revised, ready for review." as in mock-up 2-changes), and an agent that cannot revise.

In revisions.e2e.ts, write one test per state of docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-13-revisions.md and its mock-ups:
- docs/specs/04-ux/mockups/src/f25-devops-agents/04-approve-and-govern/u47-simpleerp-maintainer/2-changes-{desktop,phone}.html
- states/s-f25-13-revisions-{empty,loading,read-only}-desktop.html and states/s-f25-13-revisions-offline-phone.html
- states/u47-simpleerp-maintainer/s-f25-13-revisions-e-f25-05-agent-pull-request-{in-review,proposed,declined,checked,open,waiting}-{desktop,phone}.html
- states/u47-simpleerp-maintainer/s-f25-13-revisions-e-f25-08-approval-active-{desktop,phone}.html

The states to cover:
- Normal: comments and revisions.
- Empty: "No revision asked".
- Loading: placeholder rows.
- Error: the D122 pattern.
- Read-only: always for customers, so sign in as owner.
- Offline: a banner, actions disabled, nothing queued.
- One test per badge of E-F25-05 (In review, Proposed, Declined read-only and final, Checked, Open, Waiting) and of E-F25-08 Active.

Add the acceptance criteria of docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md:
- A comment sent, then the agent revises.
- The checks run, then pass.
- An agent that cannot revise hands over to the maintainer.

Nothing on the screen lets the agent merge or deploy (BR-F25-05, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md). The screen shows within 1 second (D408, docs/specs/06-decisions/technical/d408-performance-and-profiles.md).

Entities: E-F25-05 docs/specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md and E-F25-08 docs/specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md. Permissions: docs/specs/02-functional/f25-devops-agents/permissions.md. Layout: D438 docs/specs/06-decisions/technical/d438-repository-layout.md. Assert nothing the pages do not state (TKT-8).

### <a id="k03"></a>K03: Playwright tests of S-F25-17 Agent rights and S-F25-L10 Agent runs

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K09](#k09), [K18](#k18), [K20](#k20) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/fixtures/governance/agentRightsData.ts`
- `frontend/devops/e2e/governance/agent-rights.e2e.ts`
- `frontend/devops/e2e/governance/agent-runs-list.e2e.ts`

**Done when:** `pnpm --filter ./frontend/devops exec playwright test --config e2e/playwright.config.ts --list e2e/governance/agent-rights.e2e.ts e2e/governance/agent-runs-list.e2e.ts` lists one test per state and criterion named above. `pnpm --filter ./frontend/devops run lint` reports nothing on the three files.

**Brief:**

Write the Playwright tests of the Agent rights screen and the Agent runs list of frontend/devops, the DevOps console T1.09 scaffolds. They run against the real images of compose.e2e.yaml (AGENT.md, TKT-21).

Import the shared helpers from frontend/devops/e2e/fixtures/governance.ts. Task K01 writes that file in this same wave with exactly these exports:
- `GovernancePersona` ('maintainer' | 'hosting-engineer' | 'owner')
- `signInAs`
- `answerWith(page, pattern, body, status?)`
- `holdLoading`, which returns a release function
- `failCalls(page, pattern, code)`
- `goOffline` and `goOnline`

Import the test and expect from T1.09's e2e/fixtures/test.ts. Put the data of both views in frontend/devops/e2e/fixtures/governance/agentRightsData.ts: the rights as mock-up 3-rights shows ("Read customer namespace: read-only, masked", "Open pull requests: yes", "Merge, deploy, Ready: no"), an audit trail with reads, and agent runs with their request, the state Recorded and a cost.

In agent-rights.e2e.ts, write one test per state of docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-17-agent-rights.md and its mock-ups:
- docs/specs/04-ux/mockups/src/f25-devops-agents/04-approve-and-govern/u47-simpleerp-maintainer/3-rights-{desktop,phone}.html and u48-hosting-engineer/3-rights-{desktop,phone}.html
- states/s-f25-17-agent-rights-{empty,loading,read-only}-desktop.html and states/s-f25-17-agent-rights-offline-phone.html
- states/u47-simpleerp-maintainer/ and u48-hosting-engineer/s-f25-17-agent-rights-e-f25-10-agent-run-recorded-{desktop,phone}.html

The states to cover:
- Normal: rights and the audit trail.
- Empty: "Default rights".
- Loading.
- Error: D122.
- Read-only: maintainers read.
- Offline.
- The badge Recorded of E-F25-10.

Add the acceptance criteria of docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md:
- A right removed and saved, then applied, by the hosting engineer.
- A merge right asked, then refused (BR-F25-05, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md).
- The audit opened, then every read shows (BR-F25-11, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md).
- The rights screen is the hosting engineer's and the maintainer reads it only (docs/specs/02-functional/f25-devops-agents/permissions.md).

In agent-runs-list.e2e.ts, write one test per state of docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l10-agent-runs.md for U47 and U48 (mock-ups lists/s-f25-l10-agent-runs-u47-simpleerp-maintainer-{desktop,phone}.html and -u48-hosting-engineer-{desktop,phone}.html):
- Loading.
- Listed: 50 rows from the server, the KPI count and the total of cost, the facet State.
- Filtered.
- No result: "Nothing matches these filters" with Clear filters.
- Empty.
- Selected: the bulk bar.
- Error: with Retry.
- The columns Request, State and Cost, the cost right-aligned.
- Open › going to S-F25-17.
- The phone facet drawer.
- The first page within 1 second (D408, docs/specs/06-decisions/technical/d408-performance-and-profiles.md).

Entity: E-F25-10 docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md. Layout: D438 docs/specs/06-decisions/technical/d438-repository-layout.md. Assert nothing the pages do not state (TKT-8).

### <a id="k04"></a>K04: Playwright tests of S-F25-18 Agent costs and S-F25-19 Agent quality

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K09](#k09), [K19](#k19), [K20](#k20) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/fixtures/governance/costsQualityData.ts`
- `frontend/devops/e2e/governance/agent-costs.e2e.ts`
- `frontend/devops/e2e/governance/agent-quality.e2e.ts`

**Done when:** `pnpm --filter ./frontend/devops exec playwright test --config e2e/playwright.config.ts --list e2e/governance/agent-costs.e2e.ts e2e/governance/agent-quality.e2e.ts` lists one test per state and criterion named above. `pnpm --filter ./frontend/devops run lint` reports nothing on the three files.

**Brief:**

Write the Playwright tests of the Agent costs and Agent quality screens of frontend/devops, the DevOps console T1.09 scaffolds. They run against the real images of compose.e2e.yaml (AGENT.md, TKT-21).

Import the shared helpers from frontend/devops/e2e/fixtures/governance.ts. Task K01 writes that file in this same wave with exactly these exports:
- `GovernancePersona` ('maintainer' | 'hosting-engineer' | 'owner')
- `signInAs`
- `answerWith(page, pattern, body, status?)`
- `holdLoading`, which returns a release function
- `failCalls(page, pattern, code)`
- `goOffline` and `goOnline`

Import the test and expect from T1.09's e2e/fixtures/test.ts. Put the data in frontend/devops/e2e/fixtures/governance/costsQualityData.ts:
- costs per kind for a month totalling 214.00 EUR (mock-up 4-costs shows the columns Kind, Runs and Cost)
- a budget with its warning reached
- a budget whose stop is reached
- quality figures with 71 % approved first time and a spec checks pass rate
- a month with too few runs

In agent-costs.e2e.ts, write one test per state of docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-18-agent-costs.md and its mock-ups:
- docs/specs/04-ux/mockups/src/f25-devops-agents/04-approve-and-govern/u47-simpleerp-maintainer/4-costs-{desktop,phone}.html and u48-hosting-engineer/4-costs-{desktop,phone}.html
- states/s-f25-18-agent-costs-{empty,loading,read-only}-desktop.html and states/s-f25-18-agent-costs-offline-phone.html
- states/u47-simpleerp-maintainer/ and u48-hosting-engineer/s-f25-18-agent-costs-e-f25-10-agent-run-recorded-{desktop,phone}.html

The states to cover:
- Normal: costs against budgets.
- Empty: "No run yet".
- Loading.
- Error: D122.
- Read-only: owners read costs.
- Offline.
- The badge Recorded.

Add the acceptance criteria of docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md:
- 214.00 EUR read per kind.
- A budget set, then warnings show.
- The stop reached, then the screen says it stopped.

In agent-quality.e2e.ts, write one test per state of docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-19-agent-quality.md and its mock-ups:
- 04-approve-and-govern/u47-simpleerp-maintainer/5-quality-{desktop,phone}.html
- states/s-f25-19-agent-quality-{empty,loading,read-only}-desktop.html and states/s-f25-19-agent-quality-offline-phone.html
- states/u47-simpleerp-maintainer/s-f25-19-agent-quality-e-f25-08-approval-active-{desktop,phone}.html and -e-f25-10-agent-run-recorded-{desktop,phone}.html

The states to cover:
- Normal: figures per kind of work.
- Empty: "Not enough runs".
- Loading.
- Error.
- Read-only: always.
- Offline.
- The badges.

Add the acceptance criteria of docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md:
- 71 % shown.
- The spec checks pass rate shown (BR-F25-16, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md).
- Few runs said.
- The quality screen is the maintainer's: a hosting engineer is not offered it (docs/specs/02-functional/f25-devops-agents/permissions.md).

Both screens show within 1 second (D408, docs/specs/06-decisions/technical/d408-performance-and-profiles.md). Rules: BR-F25-11 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md. Entities: E-F25-08 docs/specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md, E-F25-10 docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md and E-F25-13 docs/specs/02-functional/f25-devops-agents/data/e-f25-13-spec-check-report.md. Layout: D438 docs/specs/06-decisions/technical/d438-repository-layout.md. Assert nothing the pages do not state (TKT-8).

### <a id="k05"></a>K05: Vitest tests of the governance API modules, with a stand-in devops server

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K10](#k10), [K11](#k11) |

**Files** (only this task may change them in its wave):

- `frontend/devops/tests/api/governance/standInGovernance.ts`
- `frontend/devops/tests/api/governance/approvalsApi.test.ts`
- `frontend/devops/tests/api/governance/revisionsApi.test.ts`
- `frontend/devops/tests/api/governance/agentRightsApi.test.ts`
- `frontend/devops/tests/api/governance/agentCostsApi.test.ts`
- `frontend/devops/tests/api/governance/agentQualityApi.test.ts`
- `frontend/devops/tests/api/governance/agentRunsApi.test.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/api/governance` collects every test, which fails only because the modules under src/api/governance/ do not exist yet. `pnpm --filter ./frontend/devops run lint` reports nothing on these files.

**Brief:**

Write the Vitest tests of the six API modules that the governance screens of frontend/devops will call. The modules are frontend/devops/src/api/governance/{approvalsApi,revisionsApi,agentRightsApi,agentCostsApi,agentQualityApi,agentRunsApi}.ts. Each exports async functions built on the API client T1.09 set up for the devops service (follow frontend/backoffice/src/api/platform/platformClient.ts and its test). The endpoints and bodies are those of the devops service's OpenAPI document, built by T1.12, T1.23 and T1.25; read it from backend/devops.

Write a real local HTTP stand-in, frontend/devops/tests/api/governance/standInGovernance.ts, modelled on frontend/backoffice/tests/api/platform/standInPlatform.ts. It is a class `StandInGovernance` with:
- `static start(): Promise<StandInGovernance>`
- `url`
- `paths: string[]`
- `bodies: unknown[]`
- `answer(method: string, path: string, status: number, body: unknown): void`
- `refuseWith(status: number, code: string): void`
- `heal(): void`
- `close(): Promise<void>`

The store tests of task K06 import it with this exact shape.

Test, per module:
- approvalsApi: list the tickets waiting, paged on the server with 50 rows first (S-F25-L08); approve; refuse; read the spec check report. Docs: UC-F25-12 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md, BR-F25-07 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md, BR-F25-16 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md, BR-F25-17 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md.
- revisionsApi: read the comments and revisions of an agent pull request; send a comment. Docs: UC-F25-13 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md.
- agentRightsApi: read the rights and the audit; save a change; a refused merge right surfaces as the API problem error of @simpleerp/api-client. Docs: UC-F25-17 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md, BR-F25-05 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md.
- agentCostsApi: costs per kind; set a budget. Docs: UC-F25-18 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md.
- agentQualityApi: the quality figures. Docs: UC-F25-19 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md.
- agentRunsApi: list the runs, paged on the server (S-F25-L10). Docs: BR-F25-11 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md.

Every module turns a D122 refusal into the client's problem error, and retries a call that does not answer first, as the use cases' error flows say (BR-F3-32). Entities: docs/specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md, e-f25-06-agent-ticket.md, e-f25-08-approval.md, e-f25-10-agent-run.md, e-f25-13-spec-check-report.md and e-f25-14-vote.md. Performance: D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md. Layout: D438 docs/specs/06-decisions/technical/d438-repository-layout.md. No mocks of the client: use the stand-in.

### <a id="k06"></a>K06: Vitest tests of the governance permissions, stores and routes

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K12](#k12), [K14](#k14), [K15](#k15), [K20](#k20) |

**Files** (only this task may change them in its wave):

- `frontend/devops/tests/permissions/governanceRights.test.ts`
- `frontend/devops/tests/stores/governance/approvals.test.ts`
- `frontend/devops/tests/stores/governance/revisions.test.ts`
- `frontend/devops/tests/stores/governance/approvalsList.test.ts`
- `frontend/devops/tests/stores/governance/agentRights.test.ts`
- `frontend/devops/tests/stores/governance/agentCosts.test.ts`
- `frontend/devops/tests/stores/governance/agentQuality.test.ts`
- `frontend/devops/tests/stores/governance/agentRunsList.test.ts`
- `frontend/devops/tests/router/governanceRoutes.test.ts`
- `frontend/devops/tests/navigation/governanceItems.test.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/permissions tests/stores/governance tests/router/governanceRoutes.test.ts tests/navigation/governanceItems.test.ts` collects every test, which fails only because the modules under test do not exist yet. `pnpm --filter ./frontend/devops run lint` reports nothing on these files.

**Brief:**

Write the Vitest tests of the governance state of frontend/devops, the DevOps console T1.09 scaffolds like frontend/backoffice. Follow its tests/stores/*.test.ts.

1. tests/permissions/governanceRights.test.ts, for `frontend/devops/src/permissions/governanceRights.ts`. It exports `governanceRightsOf(roles: readonly string[]): GovernanceRights`, mapping the user's roles (as T1.09's session gives them) to booleans that follow docs/specs/02-functional/f25-devops-agents/permissions.md and the read-only states of the screen pages:
- `canApprove`: maintainer only, for Merge, Ready and removing the approval label. D434 docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md, D441 docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md.
- `canReadApprovals`: maintainer and hosting engineer.
- `canComment`: maintainer.
- `canEditRights`: hosting engineer.
- `canReadRights`: hosting engineer and maintainer.
- `canSetBudgets`: hosting engineer.
- `canReadCosts`: hosting engineer, maintainer and owner.
- `canReadQuality`: maintainer only.
- `canReadRuns`: maintainer and hosting engineer.

No role ever grants an agent merge, deploy or Ready (BR-F25-05, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md). Use parametrised cases.

2. Store tests for the Pinia stores `frontend/devops/src/stores/governance/{approvals,revisions,approvalsList,agentRights,agentCosts,agentQuality,agentRunsList}.ts`. Each holds `status: 'loading' | 'ready' | 'empty' | 'error' | 'offline'`, its data and its actions, and calls the API modules of src/api/governance/. Use the real stand-in `StandInGovernance` that task K05 writes in this wave at frontend/devops/tests/api/governance/standInGovernance.ts, with exactly this API:
- `static start()`
- `url`, `paths`, `bodies`
- `answer(method, path, status, body)`
- `refuseWith(status, code)`
- `heal()`
- `close()`

Cover, per store:
- approvals: approve leads to Ready; refuse leads to a public vote; failing spec checks keep the ticket waiting; the E1 refusal. Docs: UC-F25-12 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md, BR-F25-07 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md, BR-F25-16 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md, BR-F25-17 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md.
- revisions: send a comment and get the revision; an agent that cannot revise means a hand-over to the maintainer. Docs: UC-F25-13 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md.
- agentRights: a removed right is applied once saved; a merge right is refused; the audit lists every read. Docs: UC-F25-17 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md, BR-F25-11 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md.
- agentCosts: costs per kind and their total of 214.00 EUR; warnings once a budget is set; stopped when the stop is reached. Docs: UC-F25-18 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md.
- agentQuality: 71 % approved first time; the spec checks pass rate; few runs. Docs: UC-F25-19 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md.
- approvalsList and agentRunsList: server paging with 50 rows first; filters, chips and clearing them; selection; counts and the cost total recomputed on the visible rows; error and retry. Docs: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l08-approvals.md and s-f25-l10-agent-runs.md.
- Every store: what was typed stays after an error (the use cases' error flows); offline disables every action and queues nothing (the screen pages' Offline state).

3. tests/router/governanceRoutes.test.ts, for the routes that src/router/routes.ts will add: /governance/approvals, /governance/approvals/:ticket, /governance/revisions/:pullRequest, /governance/rights, /governance/costs, /governance/quality, /governance/runs. Test their `meta.titleKey` and `meta.right` (a key of GovernanceRights), and the guard that refuses a route to a persona without its right.

4. tests/navigation/governanceItems.test.ts: the menu offers each governance item only to the personas with its right. The quality screen is the maintainer's and the rights screen the hosting engineer's (permissions matrix).

Screens: docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-12-approvals.md, s-f25-13-revisions.md, s-f25-17-agent-rights.md, s-f25-18-agent-costs.md, s-f25-19-agent-quality.md. Layout: D438 docs/specs/06-decisions/technical/d438-repository-layout.md.

### <a id="k07"></a>K07: Vitest tests of the Approvals, Revisions and Approvals list views and the screen-state frame

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K09](#k09), [K13](#k13), [K16](#k16), [K17](#k17) |

**Files** (only this task may change them in its wave):

- `frontend/devops/tests/views/governance/parts/ScreenStateFrame.spec.ts`
- `frontend/devops/tests/views/governance/ApprovalsView.spec.ts`
- `frontend/devops/tests/views/governance/RevisionsView.spec.ts`
- `frontend/devops/tests/views/governance/ApprovalsListView.spec.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/views/governance/parts/ScreenStateFrame.spec.ts tests/views/governance/ApprovalsView.spec.ts tests/views/governance/RevisionsView.spec.ts tests/views/governance/ApprovalsListView.spec.ts` collects every test, which fails only because the components do not exist yet. `pnpm --filter ./frontend/devops run lint` reports nothing on these files.

**Brief:**

Write the Vitest component tests, with @vue/test-utils as frontend/backoffice/tests/shell/*.spec.ts and its tests/helpers/mountComponent.ts do, for these components of frontend/devops:

1. `src/views/governance/parts/ScreenStateFrame.vue`, the frame every governance screen shares. Props: `status` ('loading' | 'ready' | 'empty' | 'error' | 'offline'), `title`, `emptyText`, `readOnly`, `error` (the D122 refusal). Slots: default and actions. It shows:
- the title and placeholder rows at once while loading;
- a progress line saying what loads when loading outlasts 1 second (D408, docs/specs/06-decisions/technical/d408-performance-and-profiles.md);
- the empty text;
- the error message pattern of D122 through @simpleerp/ui's ErrorBanner;
- the offline banner, with what is on screen kept and every action disabled;
- read-only, with no action.

States and amounts are shown as text, and the controls are labelled.

2. `src/views/governance/ApprovalsView.vue`, for docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-12-approvals.md and its mock-ups docs/specs/04-ux/mockups/src/f25-devops-agents/04-approve-and-govern/u47-simpleerp-maintainer/1-approve-desktop.html and e1-ready-refused-desktop.html. It shows:
- the tickets waiting, with the columns Ticket and Decision;
- Approve and Refuse only when `canApprove`;
- Approve disabled with the failing spec check report while checks fail;
- Ready after approval;
- a public vote after refusal;
- the E1 message "This ticket cannot move to Ready" with "Approve it first";
- "Nothing to approve" when empty;
- read-only for a hosting engineer.

Docs: UC-F25-12 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md, BR-F25-07 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md, BR-F25-16 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md, BR-F25-17 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md.

3. `src/views/governance/RevisionsView.vue`, for docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-13-revisions.md (mock-up 04-approve-and-govern/u47-simpleerp-maintainer/2-changes-desktop.html). It shows:
- the comments and revisions;
- a comment box for the maintainer;
- the badge of each E-F25-05 state (In review, Proposed, Declined read-only, Checked, Open, Waiting) and E-F25-08 Active;
- the hand-over to the maintainer when the agent cannot revise;
- "No revision asked" when empty;
- read-only for customers;
- no merge or deploy action (BR-F25-05, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md).

Docs: UC-F25-13 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md.

4. `src/views/governance/ApprovalsListView.vue`, for docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l08-approvals.md. It is built on `src/views/governance/parts/GovernanceListFrame.vue`, whose spec K08 writes. Cover:
- the columns Ticket (a link) and State (badge Active);
- the facet State;
- the KPI count;
- the default chart, count by state;
- the saved views All and Recently changed;
- Open › to S-F25-12;
- the states Loading, Listed, Filtered, No result ("Nothing matches these filters" with Clear filters), Empty, Selected and Error (with Retry).

Mount the views with a real Pinia and the stores of src/stores/governance/ fed by the stand-in StandInGovernance of tests/api/governance/standInGovernance.ts. Task K05 writes it in this wave with `start`, `url`, `answer(method, path, status, body)`, `refuseWith`, `heal` and `close`. The rights come from `governanceRightsOf(roles)` of src/permissions/governanceRights.ts. Assert the English texts of the pages. Entities: docs/specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md, e-f25-06-agent-ticket.md, e-f25-08-approval.md, e-f25-13-spec-check-report.md and e-f25-14-vote.md. Permissions: docs/specs/02-functional/f25-devops-agents/permissions.md. Layout: D438 docs/specs/06-decisions/technical/d438-repository-layout.md.

### <a id="k08"></a>K08: Vitest tests of the Agent rights, costs, quality and runs list views and the list frame

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K09](#k09), [K13](#k13), [K18](#k18), [K19](#k19) |

**Files** (only this task may change them in its wave):

- `frontend/devops/tests/views/governance/parts/GovernanceListFrame.spec.ts`
- `frontend/devops/tests/views/governance/AgentRightsView.spec.ts`
- `frontend/devops/tests/views/governance/AgentCostsView.spec.ts`
- `frontend/devops/tests/views/governance/AgentQualityView.spec.ts`
- `frontend/devops/tests/views/governance/AgentRunsListView.spec.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/views/governance/parts/GovernanceListFrame.spec.ts tests/views/governance/AgentRightsView.spec.ts tests/views/governance/AgentCostsView.spec.ts tests/views/governance/AgentQualityView.spec.ts tests/views/governance/AgentRunsListView.spec.ts` collects every test, which fails only because the components do not exist yet. `pnpm --filter ./frontend/devops run lint` reports nothing on these files.

**Brief:**

Write the Vitest component tests, with @vue/test-utils as frontend/backoffice/tests/shell/*.spec.ts do, for these components of frontend/devops:

1. `src/views/governance/parts/GovernanceListFrame.vue`, the aggregated list frame of docs/specs/04-ux/design-system/patterns/aggregated-list-view.md as the two lists use it. Props: `columns`, `facets`, `kpis`, `savedViews`, `status`; it is driven by a list store. It shows:
- the KPI strip, the facet panel, the chips with a remove button each, the table, the result count and the bulk bar on selection;
- the states Loading (placeholders), Listed, Filtered, No result ("Nothing matches these filters" with Clear filters), Empty, Selected and Error (with Retry);
- named landmarks, the result count announced when the filters change, and on a phone the facet panel as a drawer that returns the focus to its button.

Docs: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l08-approvals.md and s-f25-l10-agent-runs.md.

2. `src/views/governance/AgentRightsView.vue`, for docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-17-agent-rights.md (mock-ups docs/specs/04-ux/mockups/src/f25-devops-agents/04-approve-and-govern/u48-hosting-engineer/3-rights-desktop.html and u47-simpleerp-maintainer/3-rights-desktop.html). It shows:
- the columns Right and Allowed, and the audit trail with every read;
- the hosting engineer removing a right and saving;
- a merge right asked, then refused and shown with the D122 pattern;
- merge, deploy and Ready never offered to agents;
- "Default rights" when empty;
- read-only for the maintainer.

Docs: UC-F25-17 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md, BR-F25-05 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md, BR-F25-11 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md.

3. `src/views/governance/AgentCostsView.vue`, for docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-18-agent-costs.md (mock-up 04-approve-and-govern/u48-hosting-engineer/4-costs-desktop.html). It shows:
- the columns Kind, Runs and Cost for the month, and the total of 214.00 EUR;
- setting a budget for the hosting engineer, then the warnings;
- the stop reached, shown as stopped;
- "No run yet" when empty;
- read-only for owners and maintainers.

Docs: UC-F25-18 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md.

4. `src/views/governance/AgentQualityView.vue`, for docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-19-agent-quality.md (mock-up 04-approve-and-govern/u47-simpleerp-maintainer/5-quality-desktop.html). It shows:
- the columns Measure and Value, per kind of work;
- 71 % approved first time;
- the spec checks pass rate;
- "Not enough runs" for few runs;
- always read-only.

Docs: UC-F25-19 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md, BR-F25-16 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md.

5. `src/views/governance/AgentRunsListView.vue`, for docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l10-agent-runs.md. It shows:
- the columns Request (a link), State (badge Recorded) and Cost (right-aligned);
- the facet State;
- the KPIs count and total of cost;
- the default chart, count by state with cost stacked;
- the saved views All and Recently changed;
- Open › to S-F25-17;
- for U47 and U48.

Mount the views with a real Pinia and the stores of src/stores/governance/ fed by the stand-in StandInGovernance of tests/api/governance/standInGovernance.ts. Task K05 writes it in this wave with `start`, `url`, `answer(method, path, status, body)`, `refuseWith`, `heal` and `close`. The rights come from `governanceRightsOf(roles)` of src/permissions/governanceRights.ts. Assert the English texts of the pages. Entities: docs/specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md, e-f25-10-agent-run.md and e-f25-13-spec-check-report.md. Permissions: docs/specs/02-functional/f25-devops-agents/permissions.md. Performance: D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md. Layout: D438 docs/specs/06-decisions/technical/d438-repository-layout.md.

### <a id="k09"></a>K09: English and French texts of the governance screens

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 2 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K07](#k07), [K08](#k08) | [K13](#k13), [K16](#k16), [K17](#k17), [K18](#k18), [K19](#k19), [K21](#k21) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/locales/en.json`
- `frontend/devops/src/locales/fr.json`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/locales` passes, and `pnpm --filter ./frontend/devops run lint` passes.

**Brief:**

Add, under a `governance` key of frontend/devops/src/locales/en.json and fr.json (the catalogues T1.09 created, loaded by its i18n setup), every text the governance screens and lists show. Use plain British English for en and French for fr, with the same keys in both (the catalogue test T1.09 copied from frontend/backoffice/tests/locales/shared/catalogues.spec.ts must keep passing).

Organise the keys as `governance.nav.*`, `governance.common.*`, `governance.approvals.*`, `governance.revisions.*`, `governance.rights.*`, `governance.costs.*`, `governance.quality.*`, `governance.approvalsList.*` and `governance.runsList.*`. The texts:
- the menu items and page titles: Approvals, Revisions, Agent rights, Agent costs, Agent quality, Agent runs;
- the loading progress line, and the offline banner if T1.09 has no shared one;
- the empty texts: "Nothing to approve", "No revision asked", "Default rights", "No run yet", "Not enough runs";
- the read-only notes;
- the columns of the mock-ups and list pages: Ticket, Decision, Right, Allowed, Kind, Runs, Cost, Measure, Value, Request, State;
- the badges: Active, Approved, Changes asked, In review, Proposed, Declined, Checked, Open, Waiting, Recorded, Ready;
- the actions: Approve, Refuse, Send comment, Save, Revoke, Set budget, Clear filters, Retry, Open ›, Tag, Delete, Export, Chart;
- the spec checks failing and waiting text, the public vote text and the hand-over to the maintainer;
- the budget warning and the stop;
- the measures Approved first time and Spec checks passed;
- the E1 texts "This ticket cannot move to Ready", "It still carries needs-maintainer-approval" and "Approve it first";
- the list texts "Nothing matches these filters", the result count, "Counts, totals, facets and the chart use only the records you may see.", the saved views All and Recently changed.

Take the texts from the e2e and Vitest tests of K01 to K08 (frontend/devops/e2e/governance/, frontend/devops/tests/views/governance/), which assert them, and from the pages:
- docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-12-approvals.md, s-f25-13-revisions.md, s-f25-17-agent-rights.md, s-f25-18-agent-costs.md and s-f25-19-agent-quality.md
- docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l08-approvals.md and s-f25-l10-agent-runs.md
- the mock-ups of docs/specs/04-ux/mockups/src/f25-devops-agents/04-approve-and-govern/

The error texts of D122 stay in @simpleerp/i18n and are not copied. Rules behind the texts: BR-F25-07 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md, BR-F25-17 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md, BR-F25-16 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md, D434 docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md. No em dashes. Invent no text a page or a test does not give (TKT-8).

### <a id="k10"></a>K10: API modules of approvals and revisions

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 2 | [K05](#k05) | [K14](#k14), [K21](#k21) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/api/governance/approvalsApi.ts`
- `frontend/devops/src/api/governance/revisionsApi.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/api/governance/approvalsApi.test.ts tests/api/governance/revisionsApi.test.ts` passes. `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass.

**Brief:**

Write frontend/devops/src/api/governance/approvalsApi.ts and revisionsApi.ts so that the tests frontend/devops/tests/api/governance/approvalsApi.test.ts and revisionsApi.test.ts (task K05) pass against their stand-in.

Build them on the devops API client T1.09 set up (the pattern of frontend/backoffice/src/api/platform/platformClient.ts and @simpleerp/api-client). Use the endpoints and types of the devops service's OpenAPI document (backend/devops, built by T1.12, T1.23 and T1.25).

approvalsApi:
- list the tickets waiting for approval, paged on the server, 50 rows first;
- approve and refuse a ticket;
- read its spec check report.

revisionsApi:
- read the comments and revisions of an agent pull request;
- send a comment.

Both modules:
- retry a call that does not answer once, then raise the client's problem error (D122);
- take no UI state.

Specs:
- UC-F25-12 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md
- UC-F25-13 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md
- BR-F25-07 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md
- BR-F25-16 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md
- BR-F25-17 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- E-F25-05 docs/specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md
- E-F25-06 docs/specs/02-functional/f25-devops-agents/data/e-f25-06-agent-ticket.md
- E-F25-08 docs/specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md
- E-F25-13 docs/specs/02-functional/f25-devops-agents/data/e-f25-13-spec-check-report.md
- E-F25-14 docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md
- D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md
- D438 docs/specs/06-decisions/technical/d438-repository-layout.md

If an endpoint the tests need is missing from the devops OpenAPI document, report it as blocked rather than invent it (TKT-8, TKT-19).

### <a id="k11"></a>K11: API modules of agent rights, costs, quality and runs

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 2 | [K05](#k05) | [K15](#k15), [K21](#k21) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/api/governance/agentRightsApi.ts`
- `frontend/devops/src/api/governance/agentCostsApi.ts`
- `frontend/devops/src/api/governance/agentQualityApi.ts`
- `frontend/devops/src/api/governance/agentRunsApi.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/api/governance/agentRightsApi.test.ts tests/api/governance/agentCostsApi.test.ts tests/api/governance/agentQualityApi.test.ts tests/api/governance/agentRunsApi.test.ts` passes. `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass.

**Brief:**

Write frontend/devops/src/api/governance/agentRightsApi.ts, agentCostsApi.ts, agentQualityApi.ts and agentRunsApi.ts so that their tests in frontend/devops/tests/api/governance/ (task K05) pass against the stand-in.

Build them on the devops API client T1.09 set up (the pattern of frontend/backoffice/src/api/platform/platformClient.ts and @simpleerp/api-client). Use the endpoints and types of the devops service's OpenAPI document (backend/devops: run records from T1.12 and costs and quality figures from T1.25).

agentRightsApi:
- read the rights and the audit;
- save a change; a refused merge right comes back as the client's problem error.

agentCostsApi:
- read the costs per kind for a period;
- set a budget, with its warning and stop.

agentQualityApi:
- read the figures per kind: approved first time, the spec checks pass rate, the run count.

agentRunsApi:
- list the runs, paged on the server, 50 rows first, with the filtered count and the total of cost.

Every module retries a call that does not answer once, then raises the problem error (D122).

Specs:
- UC-F25-17 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md
- UC-F25-18 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md
- UC-F25-19 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md
- BR-F25-05 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md
- BR-F25-11 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md
- BR-F25-16 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md
- E-F25-10 docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md
- E-F25-13 docs/specs/02-functional/f25-devops-agents/data/e-f25-13-spec-check-report.md
- S-F25-L10 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l10-agent-runs.md
- D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md
- D438 docs/specs/06-decisions/technical/d438-repository-layout.md

If an endpoint is missing from the devops OpenAPI document, report it as blocked rather than invent it (TKT-8, TKT-19).

### <a id="k12"></a>K12: Governance permissions matrix

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 2 | [K06](#k06) | [K16](#k16), [K17](#k17), [K18](#k18), [K19](#k19), [K20](#k20), [K21](#k21) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/permissions/governanceRights.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/permissions/governanceRights.test.ts` passes. `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass.

**Brief:**

Write frontend/devops/src/permissions/governanceRights.ts so that frontend/devops/tests/permissions/governanceRights.test.ts (task K06) passes.

It exports the type `GovernanceRights` and `governanceRightsOf(roles: readonly string[]): GovernanceRights`, a pure function from the signed-in user's roles (as T1.09's session gives them) to these booleans:
- canApprove: maintainer
- canReadApprovals: maintainer and hosting engineer
- canComment: maintainer
- canEditRights: hosting engineer
- canReadRights: hosting engineer and maintainer
- canSetBudgets: hosting engineer
- canReadCosts: hosting engineer, maintainer and owner
- canReadQuality: maintainer
- canReadRuns: maintainer and hosting engineer

They follow the persona × action matrix of docs/specs/02-functional/f25-devops-agents/permissions.md and the read-only states of these screen pages:
- docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-12-approvals.md
- s-f25-13-revisions.md
- s-f25-17-agent-rights.md
- s-f25-18-agent-costs.md
- s-f25-19-agent-quality.md

No right lets an agent merge, deploy, set Ready or remove the approval label. Rules and decisions:
- BR-F25-05 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md
- BR-F25-07 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md
- D434 docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md
- D441 docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md

This only decides what the screens offer. The server checks every action again (VR-10), so this file holds no secret and no rule beyond the matrix. Layout: D438 docs/specs/06-decisions/technical/d438-repository-layout.md.

### <a id="k13"></a>K13: Shared governance screen parts: the screen-state frame and the aggregated list frame

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K07](#k07), [K08](#k08), [K09](#k09) | [K16](#k16), [K17](#k17), [K18](#k18), [K19](#k19), [K21](#k21) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/governance/parts/ScreenStateFrame.vue`
- `frontend/devops/src/views/governance/parts/GovernanceListFrame.vue`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/views/governance/parts` passes. `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass.

**Brief:**

Write the two parts every governance screen and list shares, so that frontend/devops/tests/views/governance/parts/ScreenStateFrame.spec.ts (task K07) and GovernanceListFrame.spec.ts (task K08) pass.

ScreenStateFrame.vue shows the states of each screen page:
- The frame and title at once with placeholder rows; when loading outlasts 1 second, a progress line saying what loads (D408, docs/specs/06-decisions/technical/d408-performance-and-profiles.md).
- The empty text.
- Errors through @simpleerp/ui's ErrorBanner (D122).
- Offline: a banner, with what is on screen kept, every action disabled and nothing queued. Reuse the banner T1.09 built if there is one.
- Read-only, with no action.

GovernanceListFrame.vue builds the aggregated list of docs/specs/04-ux/design-system/patterns/aggregated-list-view.md:
- the KPI strip (C-16), the facet panel (C-15) and the data table (C-03);
- chips with a remove button each, the result count announced, the bulk bar on selection, the saved views;
- the Chart button with a C-09 chart;
- the states Loading, Listed, Filtered, No result, Empty, Selected and Error with Retry;
- the facet panel as a drawer on a phone, returning the focus to its button, and named landmarks.

First read what T1.09 built for its lists S-F25-L01 to L03 in frontend/devops and what @simpleerp/ui offers. Reuse those components rather than duplicating them, and only compose them here.

Use the design tokens (D407) and the `governance.*` texts of src/locales/en.json (task K09).

Specs:
- docs/specs/04-ux/design-system/components/c-03-data-table.md, c-10-empty-state.md, c-15-facet-panel.md and c-16-kpi-strip.md
- the screen pages docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-12-approvals.md, s-f25-13-revisions.md, s-f25-17-agent-rights.md, s-f25-18-agent-costs.md and s-f25-19-agent-quality.md
- the list pages docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l08-approvals.md and s-f25-l10-agent-runs.md
- the state mock-ups docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-12-approvals-loading-desktop.html, -empty-desktop.html, -read-only-desktop.html and -offline-phone.html
- D438 docs/specs/06-decisions/technical/d438-repository-layout.md

### <a id="k14"></a>K14: Pinia stores of approvals, revisions and the approvals list

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K06](#k06), [K10](#k10) | [K16](#k16), [K17](#k17), [K21](#k21) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/stores/governance/approvals.ts`
- `frontend/devops/src/stores/governance/revisions.ts`
- `frontend/devops/src/stores/governance/approvalsList.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/stores/governance/approvals.test.ts tests/stores/governance/revisions.test.ts tests/stores/governance/approvalsList.test.ts` passes. `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass.

**Brief:**

Write the Pinia stores frontend/devops/src/stores/governance/approvals.ts, revisions.ts and approvalsList.ts so that frontend/devops/tests/stores/governance/approvals.test.ts, revisions.test.ts and approvalsList.test.ts (task K06) pass. They call the modules of src/api/governance/approvalsApi.ts and revisionsApi.ts (task K10).

Each store holds `status: 'loading' | 'ready' | 'empty' | 'error' | 'offline'`, its data and its actions. It keeps what was typed after an error, and disables every action and queues nothing while offline. Follow the store pattern of frontend/backoffice/src/stores/.

approvals:
- approve, then the ticket is Ready;
- refuse, then it is declined and a public vote;
- failing spec checks keep the ticket waiting and approval is not possible;
- the E1 refusal is kept for the view.

revisions:
- the comments and revisions;
- send a comment, then show the agent's revision and the checks' result;
- an agent that cannot revise means a hand-over to the maintainer.

approvalsList:
- server paging with the first 50 rows of the saved view (All, Recently changed);
- filters and chips, clear filters;
- selection;
- the count recomputed on the visible rows;
- error and retry.

Specs:
- UC-F25-12 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md
- UC-F25-13 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md
- BR-F25-05 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md
- BR-F25-07 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md
- BR-F25-16 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md
- BR-F25-17 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- the list docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l08-approvals.md
- E-F25-05 docs/specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md, E-F25-08 docs/specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md, E-F25-14 docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md
- D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md
- D438 docs/specs/06-decisions/technical/d438-repository-layout.md

### <a id="k15"></a>K15: Pinia stores of agent rights, costs, quality and the agent runs list

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K06](#k06), [K11](#k11) | [K18](#k18), [K19](#k19), [K21](#k21) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/stores/governance/agentRights.ts`
- `frontend/devops/src/stores/governance/agentCosts.ts`
- `frontend/devops/src/stores/governance/agentQuality.ts`
- `frontend/devops/src/stores/governance/agentRunsList.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/stores/governance/agentRights.test.ts tests/stores/governance/agentCosts.test.ts tests/stores/governance/agentQuality.test.ts tests/stores/governance/agentRunsList.test.ts` passes. `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass.

**Brief:**

Write the Pinia stores frontend/devops/src/stores/governance/agentRights.ts, agentCosts.ts, agentQuality.ts and agentRunsList.ts so that their tests in frontend/devops/tests/stores/governance/ (task K06) pass. They call src/api/governance/agentRightsApi.ts, agentCostsApi.ts, agentQualityApi.ts and agentRunsApi.ts (task K11).

Each store holds `status: 'loading' | 'ready' | 'empty' | 'error' | 'offline'`, its data and its actions. It keeps what was typed after an error, and disables every action and queues nothing while offline (the pattern of frontend/backoffice/src/stores/).

agentRights:
- remove or revoke a right and save it, then it is applied;
- a merge right asked is refused, and the refusal is kept for the view;
- the audit with every read.

agentCosts:
- costs per kind and their total, for example 214.00 EUR;
- set a budget, then the warnings;
- the stop reached is shown as stopped.

agentQuality:
- approved first time, for example 71 %, and the spec checks pass rate per kind;
- few runs is its own state.

agentRunsList:
- server paging with 50 rows first;
- the saved views All and Recently changed;
- filters, chips and clearing them;
- selection;
- the count and the total of cost recomputed on the visible rows;
- error and retry.

Specs:
- UC-F25-17 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md
- UC-F25-18 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md
- UC-F25-19 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md
- BR-F25-05 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md
- BR-F25-11 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md
- BR-F25-16 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md
- the list docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l10-agent-runs.md
- E-F25-10 docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md, E-F25-13 docs/specs/02-functional/f25-devops-agents/data/e-f25-13-spec-check-report.md
- D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md
- D438 docs/specs/06-decisions/technical/d438-repository-layout.md

### <a id="k16"></a>K16: Views of S-F25-12 Approvals and S-F25-L08 Approvals

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 4 | [K01](#k01), [K07](#k07), [K09](#k09), [K12](#k12), [K13](#k13), [K14](#k14) | [K20](#k20), [K21](#k21) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/governance/ApprovalsView.vue`
- `frontend/devops/src/views/governance/ApprovalsListView.vue`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/views/governance/ApprovalsView.spec.ts tests/views/governance/ApprovalsListView.spec.ts` passes. `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass.

**Brief:**

Write frontend/devops/src/views/governance/ApprovalsView.vue and ApprovalsListView.vue so that frontend/devops/tests/views/governance/ApprovalsView.spec.ts and ApprovalsListView.spec.ts (task K07) pass. They must also satisfy the Playwright tests frontend/devops/e2e/governance/approvals.e2e.ts and approvals-list.e2e.ts (task K01), which run once task K20 adds the routes.

Build them on src/views/governance/parts/ScreenStateFrame.vue and GovernanceListFrame.vue (task K13), the stores src/stores/governance/approvals.ts and approvalsList.ts (task K14), `governanceRightsOf` from src/permissions/governanceRights.ts (task K12) and the `governance.*` texts (task K09).

Approvals follows docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-12-approvals.md and its mock-ups:
- docs/specs/04-ux/mockups/src/f25-devops-agents/04-approve-and-govern/u47-simpleerp-maintainer/1-approve-{desktop,phone}.html and e1-ready-refused-{desktop,phone}.html
- states/s-f25-12-approvals-*.html
- states/u47-simpleerp-maintainer/s-f25-12-approvals-e-f25-08-approval-active-*.html

What it shows:
- the tickets waiting, with Ticket and Decision;
- Approve and Refuse shown only to a maintainer;
- read-only for a hosting engineer;
- Approve disabled with the failing spec check report while checks fail;
- Ready after approval, a public vote after refusal;
- the E1 message with "Approve it first";
- the badge Active;
- the desktop layout, and on the phone too.

Approvals list follows docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l08-approvals.md and its mock-ups lists/s-f25-l08-approvals-u47-simpleerp-maintainer-{desktop,phone}.html:
- the columns Ticket and State, the facet State, the KPI count, the chart count by state;
- the saved views All and Recently changed;
- Open › to S-F25-12;
- every state.

Specs:
- UC-F25-12 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md
- BR-F25-07 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md
- BR-F25-16 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md
- BR-F25-17 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- D434 docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md
- D441 docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md
- the permissions docs/specs/02-functional/f25-devops-agents/permissions.md
- E-F25-06 docs/specs/02-functional/f25-devops-agents/data/e-f25-06-agent-ticket.md, E-F25-08 docs/specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md, E-F25-13 docs/specs/02-functional/f25-devops-agents/data/e-f25-13-spec-check-report.md, E-F25-14 docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md
- D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md
- D438 docs/specs/06-decisions/technical/d438-repository-layout.md

Do not add a list action whose service the devops OpenAPI document does not offer. Record it as a follow-up instead (TKT-8).

### <a id="k17"></a>K17: View of S-F25-13 Revisions

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 4 | [K02](#k02), [K07](#k07), [K09](#k09), [K12](#k12), [K13](#k13), [K14](#k14) | [K20](#k20), [K21](#k21) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/governance/RevisionsView.vue`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/views/governance/RevisionsView.spec.ts` passes. `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass.

**Brief:**

Write frontend/devops/src/views/governance/RevisionsView.vue so that frontend/devops/tests/views/governance/RevisionsView.spec.ts (task K07) passes. It must also satisfy frontend/devops/e2e/governance/revisions.e2e.ts (task K02), which runs once task K20 adds the routes.

Build it on src/views/governance/parts/ScreenStateFrame.vue (task K13), the store src/stores/governance/revisions.ts (task K14), `governanceRightsOf` (task K12) and the `governance.revisions.*` texts (task K09).

It follows docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-13-revisions.md and its mock-ups:
- docs/specs/04-ux/mockups/src/f25-devops-agents/04-approve-and-govern/u47-simpleerp-maintainer/2-changes-{desktop,phone}.html
- states/s-f25-13-revisions-*.html
- states/u47-simpleerp-maintainer/s-f25-13-revisions-e-f25-05-agent-pull-request-*.html and -e-f25-08-approval-active-*.html

What it shows:
- the comments and revisions;
- the maintainer's comment box and Send comment;
- the agent's revision and the checks' result;
- the hand-over to the maintainer when the agent cannot revise;
- the badge of each E-F25-05 state (In review, Proposed, Declined read-only and final with its history, Checked, Open, Waiting) and E-F25-08 Active;
- "No revision asked";
- always read-only for customers;
- offline.

No action merges or deploys (BR-F25-05).

Specs:
- UC-F25-13 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md
- BR-F25-05 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md
- E-F25-05 docs/specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md, E-F25-08 docs/specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md
- the permissions docs/specs/02-functional/f25-devops-agents/permissions.md
- D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md
- D438 docs/specs/06-decisions/technical/d438-repository-layout.md

### <a id="k18"></a>K18: Views of S-F25-17 Agent rights and S-F25-L10 Agent runs

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 4 | [K03](#k03), [K08](#k08), [K09](#k09), [K12](#k12), [K13](#k13), [K15](#k15) | [K20](#k20), [K21](#k21) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/governance/AgentRightsView.vue`
- `frontend/devops/src/views/governance/AgentRunsListView.vue`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/views/governance/AgentRightsView.spec.ts tests/views/governance/AgentRunsListView.spec.ts` passes. `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass.

**Brief:**

Write frontend/devops/src/views/governance/AgentRightsView.vue and AgentRunsListView.vue so that frontend/devops/tests/views/governance/AgentRightsView.spec.ts and AgentRunsListView.spec.ts (task K08) pass. They must also satisfy frontend/devops/e2e/governance/agent-rights.e2e.ts and agent-runs-list.e2e.ts (task K03), which run once task K20 adds the routes.

Build them on src/views/governance/parts/ScreenStateFrame.vue and GovernanceListFrame.vue (task K13), the stores src/stores/governance/agentRights.ts and agentRunsList.ts (task K15), `governanceRightsOf` (task K12) and the `governance.*` texts (task K09).

Agent rights follows docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-17-agent-rights.md and its mock-ups:
- docs/specs/04-ux/mockups/src/f25-devops-agents/04-approve-and-govern/u48-hosting-engineer/3-rights-{desktop,phone}.html and u47-simpleerp-maintainer/3-rights-{desktop,phone}.html
- states/s-f25-17-agent-rights-*.html
- the Recorded badge mock-ups of both personas

What it shows:
- the columns Right and Allowed;
- the audit trail with every read;
- the hosting engineer removing or revoking a right and saving it;
- a merge right asked, refused with the D122 pattern;
- merge, deploy and Ready never offered as grantable;
- "Default rights";
- read-only for maintainers;
- offline.

Agent runs follows docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l10-agent-runs.md and its mock-ups lists/s-f25-l10-agent-runs-u47-simpleerp-maintainer-{desktop,phone}.html and -u48-hosting-engineer-{desktop,phone}.html:
- the columns Request, State and Cost, with the cost right-aligned;
- the facet State;
- the KPIs count and total of cost;
- the chart count by state with cost stacked;
- the saved views;
- Open › to S-F25-17;
- every state.

Specs:
- UC-F25-17 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md
- BR-F25-05 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md
- BR-F25-11 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md
- E-F25-10 docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md
- the permissions docs/specs/02-functional/f25-devops-agents/permissions.md
- D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md
- D438 docs/specs/06-decisions/technical/d438-repository-layout.md

Do not add a list action whose service the devops OpenAPI document does not offer. Record it as a follow-up instead (TKT-8).

### <a id="k19"></a>K19: Views of S-F25-18 Agent costs and S-F25-19 Agent quality

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 4 | [K04](#k04), [K08](#k08), [K09](#k09), [K12](#k12), [K13](#k13), [K15](#k15) | [K20](#k20), [K21](#k21) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/governance/AgentCostsView.vue`
- `frontend/devops/src/views/governance/AgentQualityView.vue`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/views/governance/AgentCostsView.spec.ts tests/views/governance/AgentQualityView.spec.ts` passes. `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass.

**Brief:**

Write frontend/devops/src/views/governance/AgentCostsView.vue and AgentQualityView.vue so that frontend/devops/tests/views/governance/AgentCostsView.spec.ts and AgentQualityView.spec.ts (task K08) pass. They must also satisfy frontend/devops/e2e/governance/agent-costs.e2e.ts and agent-quality.e2e.ts (task K04), which run once task K20 adds the routes.

Build them on src/views/governance/parts/ScreenStateFrame.vue (task K13), the stores src/stores/governance/agentCosts.ts and agentQuality.ts (task K15), `governanceRightsOf` (task K12) and the `governance.costs.*` and `governance.quality.*` texts (task K09).

Agent costs follows docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-18-agent-costs.md and its mock-ups:
- docs/specs/04-ux/mockups/src/f25-devops-agents/04-approve-and-govern/u48-hosting-engineer/4-costs-{desktop,phone}.html and u47-simpleerp-maintainer/4-costs-{desktop,phone}.html
- states/s-f25-18-agent-costs-*.html
- the Recorded badge mock-ups

What it shows:
- the period, with Kind, Runs and Cost per kind and the total, for example 214.00 EUR;
- Set budget for the hosting engineer, then the warnings;
- the stop reached, shown as stopped;
- "No run yet";
- read-only for owners and maintainers;
- offline.

Agent quality follows docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-19-agent-quality.md and its mock-ups:
- 04-approve-and-govern/u47-simpleerp-maintainer/5-quality-{desktop,phone}.html
- states/s-f25-19-agent-quality-*.html
- the Active and Recorded badge mock-ups

What it shows:
- Measure and Value per kind;
- approved first time, for example 71 %, and the spec checks pass rate;
- "Not enough runs" for few runs;
- always read-only;
- offline.

Show amounts and percentages as text (Accessibility of the pages).

Specs:
- UC-F25-18 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md
- UC-F25-19 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md
- BR-F25-11 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md
- BR-F25-16 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md
- E-F25-08 docs/specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md, E-F25-10 docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md, E-F25-13 docs/specs/02-functional/f25-devops-agents/data/e-f25-13-spec-check-report.md
- the permissions docs/specs/02-functional/f25-devops-agents/permissions.md
- D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md
- D438 docs/specs/06-decisions/technical/d438-repository-layout.md

### <a id="k20"></a>K20: Routes, navigation and route guards of the governance screens

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 5 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K06](#k06), [K12](#k12), [K16](#k16), [K17](#k17), [K18](#k18), [K19](#k19) | [K21](#k21) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/router/routes.ts`
- `frontend/devops/src/navigation/items.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run` passes, and `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass. With the images up (`docker compose -f compose.e2e.yaml up --detach --wait`), `pnpm --filter ./frontend/devops exec playwright test --config e2e/playwright.config.ts e2e/governance` passes. Afterwards the stack is brought down with `docker compose -f compose.e2e.yaml down` (TKT-27).

**Brief:**

Add the governance screens to frontend/devops/src/router/routes.ts and src/navigation/items.ts, the files T1.09 created on the pattern of frontend/backoffice/src/router/routes.ts. frontend/devops/tests/router/governanceRoutes.test.ts and tests/navigation/governanceItems.test.ts (task K06) must pass.

The routes, each lazily importing its view of src/views/governance/ (tasks K16 to K19), with `meta.titleKey` and `meta.right`, a key of `GovernanceRights` from src/permissions/governanceRights.ts (task K12):
- /governance/approvals: ApprovalsListView, right canReadApprovals
- /governance/approvals/:ticket: ApprovalsView, right canReadApprovals
- /governance/revisions/:pullRequest: RevisionsView, right canReadApprovals or the customer's read as its test says
- /governance/rights: AgentRightsView, right canReadRights
- /governance/costs: AgentCostsView, right canReadCosts
- /governance/quality: AgentQualityView, right canReadQuality
- /governance/runs: AgentRunsListView, right canReadRuns

A guard refuses a route to a persona without its right, with the D122 refusal. The server still checks every call (VR-10).

The menu "DevOps agents" offers each item only to the personas with its right. The rights screen is the hosting engineer's and the quality screen the maintainer's, as docs/specs/02-functional/f25-devops-agents/permissions.md sets.

Then start the real images and run the whole Playwright suite of the governance screens: frontend/devops/e2e/governance/ (tasks K01 to K04). Fix only your own files. A failing view goes back to its owner task (TKT-19).

Specs:
- the screens docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-12-approvals.md, s-f25-13-revisions.md, s-f25-17-agent-rights.md, s-f25-18-agent-costs.md and s-f25-19-agent-quality.md
- the lists docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l08-approvals.md and s-f25-l10-agent-runs.md
- UC-F25-12 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md, UC-F25-17 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md, UC-F25-19 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md
- BR-F25-07 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md
- D434 docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md
- D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md
- D438 docs/specs/06-decisions/technical/d438-repository-layout.md

### <a id="k21"></a>K21: READMEs of frontend/devops and frontend with their graphify graphs

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 6 | [K09](#k09), [K10](#k10), [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14), [K15](#k15), [K16](#k16), [K17](#k17), [K18](#k18), [K19](#k19), [K20](#k20) | none |

**Files** (only this task may change them in its wave):

- `frontend/devops/README.md`
- `frontend/devops/.graphify/graph.svg`
- `frontend/devops/.graphify/GRAPH_REPORT.md`
- `frontend/README.md`
- `frontend/.graphify/graph.svg`
- `frontend/.graphify/GRAPH_REPORT.md`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder frontend/devops` and `python3 .claude/scripts/docs/readmes.py check --folder frontend` print nothing.

**Brief:**

Update frontend/devops/README.md (written by T1.09) and the container frontend/README.md for the governance screens this ticket adds (TKT-29, the `readme` skill in .claude/skills/readme/, the READMEs section of AGENT.md). Keep the shape of the root README:
- the header and status callout;
- 📑 Table of contents, 🔭 Overview, 💼 Business logic, ⚙️ How it works with a Mermaid diagram, 🕸️ Code graph and 📁 Structure;
- then Usage, Configuration, Testing and Related documentation as they apply.

In frontend/devops/README.md, describe:
- the five screens and two lists: S-F25-12 Approvals, S-F25-13 Revisions, S-F25-17 Agent rights, S-F25-18 Agent costs, S-F25-19 Agent quality, S-F25-L08 Approvals and S-F25-L10 Agent runs;
- the business rules they enforce on screen, and why a company needs them:
  - BR-F25-07 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md
  - BR-F25-05 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md
  - BR-F25-11 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md
  - BR-F25-16 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md
  - BR-F25-17 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
  - D434 docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md
- the persona rights of docs/specs/02-functional/f25-devops-agents/permissions.md;
- the mechanism step by step, each step linked to its file: the API modules of src/api/governance/, the stores of src/stores/governance/, src/permissions/governanceRights.ts, the parts and views of src/views/governance/, the routes and guard, and the texts;
- the tests: tests/ and e2e/governance/ against compose.e2e.yaml;
- the tree of the new folders, one comment per entry.

Also cite:
- the use cases UC-F25-12, UC-F25-13, UC-F25-17, UC-F25-18 and UC-F25-19 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/)
- the screen pages of docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/ and screens/00-lists/
- D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md
- D438 docs/specs/06-decisions/technical/d438-repository-layout.md
- docs/technical/architecture/repository-layout.md

In frontend/README.md, update the line and diagram entry of frontend/devops.

Redraw the graphs with `python3 .claude/scripts/docs/readmes.py graph --folder frontend/devops` and `python3 .claude/scripts/docs/readmes.py graph --folder frontend`.

Say that the data behind the screens comes from the devops service (T1.12, T1.23 and T1.25), and invent nothing the code does not do (TKT-8). Plain British English, no em dashes.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Playwright tests of S-F25-12 Approvals and S-F25-L08 Approvals, with the shared governance e2e fixtures",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/fixtures/governance.ts",
      "frontend/devops/e2e/fixtures/governance/approvalsData.ts",
      "frontend/devops/e2e/governance/approvals.e2e.ts",
      "frontend/devops/e2e/governance/approvals-list.e2e.ts"
    ],
    "brief": "Write the Playwright tests of the Approvals screen and the Approvals list of frontend/devops, the DevOps console that T1.09 scaffolds like frontend/backoffice. Read what T1.09 left in frontend/devops/e2e/ first (playwright.config.ts, fixtures/test.ts with its automatic accessibility check, any sign-in helper) and reuse it. The tests run against the real images of compose.e2e.yaml, never a dev server (AGENT.md, TKT-21).\n\n1. Shared fixtures, in frontend/devops/e2e/fixtures/governance.ts. The other e2e tasks of this wave import them, so export exactly these:\n- `type GovernancePersona = 'maintainer' | 'hosting-engineer' | 'owner'`\n- `signInAs(page: Page, persona: GovernancePersona): Promise<void>`, using the sign-in T1.09's e2e fixtures use.\n- `answerWith(page: Page, pattern: string, body: unknown, status?: number): Promise<void>`, which fulfils the devops API calls matching `pattern` with a JSON body.\n- `holdLoading(page: Page, pattern: string): Promise<() => void>`, which holds the matching calls until the returned release is called.\n- `failCalls(page: Page, pattern: string, code: string): Promise<void>`, which answers with an `application/problem+json` refusal carrying a D122 error code.\n- `goOffline(context: BrowserContext): Promise<void>` and `goOnline(context: BrowserContext): Promise<void>`.\n\n2. Data for this screen, in frontend/devops/e2e/fixtures/governance/approvalsData.ts: the tickets waiting for approval, for example #319 Specify invoice split and #320 Accounting entries as the mock-ups show; one ticket whose spec check report fails; the E1 refusal.\n\n3. approvals.e2e.ts, one test per state of docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-12-approvals.md and of its mock-ups:\n- docs/specs/04-ux/mockups/src/f25-devops-agents/04-approve-and-govern/u47-simpleerp-maintainer/1-approve-desktop.html and 1-approve-phone.html\n- states/s-f25-12-approvals-empty-desktop.html, -loading-desktop.html, -read-only-desktop.html and -offline-phone.html\n- states/u47-simpleerp-maintainer/s-f25-12-approvals-e-f25-08-approval-active-{desktop,phone}.html\n\nThe states to cover:\n- Normal: tickets waiting, for the maintainer.\n- Empty: \"Nothing to approve\".\n- Loading: the frame and titles show at once with placeholder rows.\n- Error: the D122 error pattern.\n- Read-only: a hosting engineer reads, with no Approve.\n- Offline, on the phone viewport: a banner, every action disabled, nothing queued.\n- The badge \"Active\" of E-F25-08.\n\nAdd the acceptance criteria of docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md:\n- Approved, then Ready (BR-F25-07, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md).\n- Refused, then a public vote (BR-F25-17, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md, E-F25-14 docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md).\n- Spec checks failing, then the ticket waits and Approve is disabled (BR-F25-16, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md, E-F25-13 docs/specs/02-functional/f25-devops-agents/data/e-f25-13-spec-check-report.md).\n- Approve is not shown to a non-maintainer (docs/specs/02-functional/f25-devops-agents/permissions.md, D434 docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md, D441 docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md).\n- The E1 message of mock-up 04-approve-and-govern/u47-simpleerp-maintainer/e1-ready-refused-desktop.html: \"This ticket cannot move to Ready\", \"It still carries needs-maintainer-approval\", the action \"Approve it first\" and \"ref. F25-APPROVAL\".\n- The screen shows within 1 second (D408, docs/specs/06-decisions/technical/d408-performance-and-profiles.md, docs/specs/05-non-functional/performance.md).\n\nEntities: E-F25-06 docs/specs/02-functional/f25-devops-agents/data/e-f25-06-agent-ticket.md and E-F25-08 docs/specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md.\n\n4. approvals-list.e2e.ts, one test per state of docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l08-approvals.md (mock-ups lists/s-f25-l08-approvals-u47-simpleerp-maintainer-{desktop,phone}.html):\n- Loading: placeholders.\n- Listed: the first 50 rows from the server, with the KPI count and the facet State.\n- Filtered: chips and result count.\n- No result: \"Nothing matches these filters\" with Clear filters.\n- Empty.\n- Selected: the bulk bar.\n- Error: with Retry.\n- The columns Ticket and State, and Open › going to S-F25-12.\n- On the phone, the facet drawer.\n- The first page within 1 second.\n\nUse role and label locators and English texts from the pages. Assert no behaviour the pages do not state (TKT-8). Repository layout: D438 docs/specs/06-decisions/technical/d438-repository-layout.md and docs/technical/architecture/repository-layout.md.",
    "done_when": "`pnpm --filter ./frontend/devops exec playwright test --config e2e/playwright.config.ts --list e2e/governance/approvals.e2e.ts e2e/governance/approvals-list.e2e.ts` lists one test per state and criterion named above. `pnpm --filter ./frontend/devops run lint` reports nothing on the four files.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Playwright tests of S-F25-13 Revisions",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/fixtures/governance/revisionsData.ts",
      "frontend/devops/e2e/governance/revisions.e2e.ts"
    ],
    "brief": "Write the Playwright tests of the Revisions screen of frontend/devops, the DevOps console T1.09 scaffolds. They run against the real images of compose.e2e.yaml (AGENT.md, TKT-21).\n\nImport the shared helpers from frontend/devops/e2e/fixtures/governance.ts. Task K01 writes that file in this same wave with exactly these exports:\n- `GovernancePersona` ('maintainer' | 'hosting-engineer' | 'owner')\n- `signInAs(page, persona)`\n- `answerWith(page, pattern, body, status?)`\n- `holdLoading(page, pattern)`, which returns a release function\n- `failCalls(page, pattern, code)`\n- `goOffline(context)` and `goOnline(context)`\n\nImport the test and expect from T1.09's e2e/fixtures/test.ts.\n\nPut this screen's data in frontend/devops/e2e/fixtures/governance/revisionsData.ts: an agent pull request in each state, a comment and its revision (\"Comment: also cover credit notes on a split invoice.\", \"Agent: revised, ready for review.\" as in mock-up 2-changes), and an agent that cannot revise.\n\nIn revisions.e2e.ts, write one test per state of docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-13-revisions.md and its mock-ups:\n- docs/specs/04-ux/mockups/src/f25-devops-agents/04-approve-and-govern/u47-simpleerp-maintainer/2-changes-{desktop,phone}.html\n- states/s-f25-13-revisions-{empty,loading,read-only}-desktop.html and states/s-f25-13-revisions-offline-phone.html\n- states/u47-simpleerp-maintainer/s-f25-13-revisions-e-f25-05-agent-pull-request-{in-review,proposed,declined,checked,open,waiting}-{desktop,phone}.html\n- states/u47-simpleerp-maintainer/s-f25-13-revisions-e-f25-08-approval-active-{desktop,phone}.html\n\nThe states to cover:\n- Normal: comments and revisions.\n- Empty: \"No revision asked\".\n- Loading: placeholder rows.\n- Error: the D122 pattern.\n- Read-only: always for customers, so sign in as owner.\n- Offline: a banner, actions disabled, nothing queued.\n- One test per badge of E-F25-05 (In review, Proposed, Declined read-only and final, Checked, Open, Waiting) and of E-F25-08 Active.\n\nAdd the acceptance criteria of docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md:\n- A comment sent, then the agent revises.\n- The checks run, then pass.\n- An agent that cannot revise hands over to the maintainer.\n\nNothing on the screen lets the agent merge or deploy (BR-F25-05, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md). The screen shows within 1 second (D408, docs/specs/06-decisions/technical/d408-performance-and-profiles.md).\n\nEntities: E-F25-05 docs/specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md and E-F25-08 docs/specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md. Permissions: docs/specs/02-functional/f25-devops-agents/permissions.md. Layout: D438 docs/specs/06-decisions/technical/d438-repository-layout.md. Assert nothing the pages do not state (TKT-8).",
    "done_when": "`pnpm --filter ./frontend/devops exec playwright test --config e2e/playwright.config.ts --list e2e/governance/revisions.e2e.ts` lists one test per state, badge and criterion named above. `pnpm --filter ./frontend/devops run lint` reports nothing on the two files.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Playwright tests of S-F25-17 Agent rights and S-F25-L10 Agent runs",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/fixtures/governance/agentRightsData.ts",
      "frontend/devops/e2e/governance/agent-rights.e2e.ts",
      "frontend/devops/e2e/governance/agent-runs-list.e2e.ts"
    ],
    "brief": "Write the Playwright tests of the Agent rights screen and the Agent runs list of frontend/devops, the DevOps console T1.09 scaffolds. They run against the real images of compose.e2e.yaml (AGENT.md, TKT-21).\n\nImport the shared helpers from frontend/devops/e2e/fixtures/governance.ts. Task K01 writes that file in this same wave with exactly these exports:\n- `GovernancePersona` ('maintainer' | 'hosting-engineer' | 'owner')\n- `signInAs`\n- `answerWith(page, pattern, body, status?)`\n- `holdLoading`, which returns a release function\n- `failCalls(page, pattern, code)`\n- `goOffline` and `goOnline`\n\nImport the test and expect from T1.09's e2e/fixtures/test.ts. Put the data of both views in frontend/devops/e2e/fixtures/governance/agentRightsData.ts: the rights as mock-up 3-rights shows (\"Read customer namespace: read-only, masked\", \"Open pull requests: yes\", \"Merge, deploy, Ready: no\"), an audit trail with reads, and agent runs with their request, the state Recorded and a cost.\n\nIn agent-rights.e2e.ts, write one test per state of docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-17-agent-rights.md and its mock-ups:\n- docs/specs/04-ux/mockups/src/f25-devops-agents/04-approve-and-govern/u47-simpleerp-maintainer/3-rights-{desktop,phone}.html and u48-hosting-engineer/3-rights-{desktop,phone}.html\n- states/s-f25-17-agent-rights-{empty,loading,read-only}-desktop.html and states/s-f25-17-agent-rights-offline-phone.html\n- states/u47-simpleerp-maintainer/ and u48-hosting-engineer/s-f25-17-agent-rights-e-f25-10-agent-run-recorded-{desktop,phone}.html\n\nThe states to cover:\n- Normal: rights and the audit trail.\n- Empty: \"Default rights\".\n- Loading.\n- Error: D122.\n- Read-only: maintainers read.\n- Offline.\n- The badge Recorded of E-F25-10.\n\nAdd the acceptance criteria of docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md:\n- A right removed and saved, then applied, by the hosting engineer.\n- A merge right asked, then refused (BR-F25-05, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md).\n- The audit opened, then every read shows (BR-F25-11, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md).\n- The rights screen is the hosting engineer's and the maintainer reads it only (docs/specs/02-functional/f25-devops-agents/permissions.md).\n\nIn agent-runs-list.e2e.ts, write one test per state of docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l10-agent-runs.md for U47 and U48 (mock-ups lists/s-f25-l10-agent-runs-u47-simpleerp-maintainer-{desktop,phone}.html and -u48-hosting-engineer-{desktop,phone}.html):\n- Loading.\n- Listed: 50 rows from the server, the KPI count and the total of cost, the facet State.\n- Filtered.\n- No result: \"Nothing matches these filters\" with Clear filters.\n- Empty.\n- Selected: the bulk bar.\n- Error: with Retry.\n- The columns Request, State and Cost, the cost right-aligned.\n- Open › going to S-F25-17.\n- The phone facet drawer.\n- The first page within 1 second (D408, docs/specs/06-decisions/technical/d408-performance-and-profiles.md).\n\nEntity: E-F25-10 docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md. Layout: D438 docs/specs/06-decisions/technical/d438-repository-layout.md. Assert nothing the pages do not state (TKT-8).",
    "done_when": "`pnpm --filter ./frontend/devops exec playwright test --config e2e/playwright.config.ts --list e2e/governance/agent-rights.e2e.ts e2e/governance/agent-runs-list.e2e.ts` lists one test per state and criterion named above. `pnpm --filter ./frontend/devops run lint` reports nothing on the three files.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Playwright tests of S-F25-18 Agent costs and S-F25-19 Agent quality",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/fixtures/governance/costsQualityData.ts",
      "frontend/devops/e2e/governance/agent-costs.e2e.ts",
      "frontend/devops/e2e/governance/agent-quality.e2e.ts"
    ],
    "brief": "Write the Playwright tests of the Agent costs and Agent quality screens of frontend/devops, the DevOps console T1.09 scaffolds. They run against the real images of compose.e2e.yaml (AGENT.md, TKT-21).\n\nImport the shared helpers from frontend/devops/e2e/fixtures/governance.ts. Task K01 writes that file in this same wave with exactly these exports:\n- `GovernancePersona` ('maintainer' | 'hosting-engineer' | 'owner')\n- `signInAs`\n- `answerWith(page, pattern, body, status?)`\n- `holdLoading`, which returns a release function\n- `failCalls(page, pattern, code)`\n- `goOffline` and `goOnline`\n\nImport the test and expect from T1.09's e2e/fixtures/test.ts. Put the data in frontend/devops/e2e/fixtures/governance/costsQualityData.ts:\n- costs per kind for a month totalling 214.00 EUR (mock-up 4-costs shows the columns Kind, Runs and Cost)\n- a budget with its warning reached\n- a budget whose stop is reached\n- quality figures with 71 % approved first time and a spec checks pass rate\n- a month with too few runs\n\nIn agent-costs.e2e.ts, write one test per state of docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-18-agent-costs.md and its mock-ups:\n- docs/specs/04-ux/mockups/src/f25-devops-agents/04-approve-and-govern/u47-simpleerp-maintainer/4-costs-{desktop,phone}.html and u48-hosting-engineer/4-costs-{desktop,phone}.html\n- states/s-f25-18-agent-costs-{empty,loading,read-only}-desktop.html and states/s-f25-18-agent-costs-offline-phone.html\n- states/u47-simpleerp-maintainer/ and u48-hosting-engineer/s-f25-18-agent-costs-e-f25-10-agent-run-recorded-{desktop,phone}.html\n\nThe states to cover:\n- Normal: costs against budgets.\n- Empty: \"No run yet\".\n- Loading.\n- Error: D122.\n- Read-only: owners read costs.\n- Offline.\n- The badge Recorded.\n\nAdd the acceptance criteria of docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md:\n- 214.00 EUR read per kind.\n- A budget set, then warnings show.\n- The stop reached, then the screen says it stopped.\n\nIn agent-quality.e2e.ts, write one test per state of docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-19-agent-quality.md and its mock-ups:\n- 04-approve-and-govern/u47-simpleerp-maintainer/5-quality-{desktop,phone}.html\n- states/s-f25-19-agent-quality-{empty,loading,read-only}-desktop.html and states/s-f25-19-agent-quality-offline-phone.html\n- states/u47-simpleerp-maintainer/s-f25-19-agent-quality-e-f25-08-approval-active-{desktop,phone}.html and -e-f25-10-agent-run-recorded-{desktop,phone}.html\n\nThe states to cover:\n- Normal: figures per kind of work.\n- Empty: \"Not enough runs\".\n- Loading.\n- Error.\n- Read-only: always.\n- Offline.\n- The badges.\n\nAdd the acceptance criteria of docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md:\n- 71 % shown.\n- The spec checks pass rate shown (BR-F25-16, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md).\n- Few runs said.\n- The quality screen is the maintainer's: a hosting engineer is not offered it (docs/specs/02-functional/f25-devops-agents/permissions.md).\n\nBoth screens show within 1 second (D408, docs/specs/06-decisions/technical/d408-performance-and-profiles.md). Rules: BR-F25-11 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md. Entities: E-F25-08 docs/specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md, E-F25-10 docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md and E-F25-13 docs/specs/02-functional/f25-devops-agents/data/e-f25-13-spec-check-report.md. Layout: D438 docs/specs/06-decisions/technical/d438-repository-layout.md. Assert nothing the pages do not state (TKT-8).",
    "done_when": "`pnpm --filter ./frontend/devops exec playwright test --config e2e/playwright.config.ts --list e2e/governance/agent-costs.e2e.ts e2e/governance/agent-quality.e2e.ts` lists one test per state and criterion named above. `pnpm --filter ./frontend/devops run lint` reports nothing on the three files.",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Vitest tests of the governance API modules, with a stand-in devops server",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/tests/api/governance/standInGovernance.ts",
      "frontend/devops/tests/api/governance/approvalsApi.test.ts",
      "frontend/devops/tests/api/governance/revisionsApi.test.ts",
      "frontend/devops/tests/api/governance/agentRightsApi.test.ts",
      "frontend/devops/tests/api/governance/agentCostsApi.test.ts",
      "frontend/devops/tests/api/governance/agentQualityApi.test.ts",
      "frontend/devops/tests/api/governance/agentRunsApi.test.ts"
    ],
    "brief": "Write the Vitest tests of the six API modules that the governance screens of frontend/devops will call. The modules are frontend/devops/src/api/governance/{approvalsApi,revisionsApi,agentRightsApi,agentCostsApi,agentQualityApi,agentRunsApi}.ts. Each exports async functions built on the API client T1.09 set up for the devops service (follow frontend/backoffice/src/api/platform/platformClient.ts and its test). The endpoints and bodies are those of the devops service's OpenAPI document, built by T1.12, T1.23 and T1.25; read it from backend/devops.\n\nWrite a real local HTTP stand-in, frontend/devops/tests/api/governance/standInGovernance.ts, modelled on frontend/backoffice/tests/api/platform/standInPlatform.ts. It is a class `StandInGovernance` with:\n- `static start(): Promise<StandInGovernance>`\n- `url`\n- `paths: string[]`\n- `bodies: unknown[]`\n- `answer(method: string, path: string, status: number, body: unknown): void`\n- `refuseWith(status: number, code: string): void`\n- `heal(): void`\n- `close(): Promise<void>`\n\nThe store tests of task K06 import it with this exact shape.\n\nTest, per module:\n- approvalsApi: list the tickets waiting, paged on the server with 50 rows first (S-F25-L08); approve; refuse; read the spec check report. Docs: UC-F25-12 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md, BR-F25-07 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md, BR-F25-16 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md, BR-F25-17 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md.\n- revisionsApi: read the comments and revisions of an agent pull request; send a comment. Docs: UC-F25-13 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md.\n- agentRightsApi: read the rights and the audit; save a change; a refused merge right surfaces as the API problem error of @simpleerp/api-client. Docs: UC-F25-17 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md, BR-F25-05 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md.\n- agentCostsApi: costs per kind; set a budget. Docs: UC-F25-18 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md.\n- agentQualityApi: the quality figures. Docs: UC-F25-19 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md.\n- agentRunsApi: list the runs, paged on the server (S-F25-L10). Docs: BR-F25-11 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md.\n\nEvery module turns a D122 refusal into the client's problem error, and retries a call that does not answer first, as the use cases' error flows say (BR-F3-32). Entities: docs/specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md, e-f25-06-agent-ticket.md, e-f25-08-approval.md, e-f25-10-agent-run.md, e-f25-13-spec-check-report.md and e-f25-14-vote.md. Performance: D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md. Layout: D438 docs/specs/06-decisions/technical/d438-repository-layout.md. No mocks of the client: use the stand-in.",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/api/governance` collects every test, which fails only because the modules under src/api/governance/ do not exist yet. `pnpm --filter ./frontend/devops run lint` reports nothing on these files.",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "Vitest tests of the governance permissions, stores and routes",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/tests/permissions/governanceRights.test.ts",
      "frontend/devops/tests/stores/governance/approvals.test.ts",
      "frontend/devops/tests/stores/governance/revisions.test.ts",
      "frontend/devops/tests/stores/governance/approvalsList.test.ts",
      "frontend/devops/tests/stores/governance/agentRights.test.ts",
      "frontend/devops/tests/stores/governance/agentCosts.test.ts",
      "frontend/devops/tests/stores/governance/agentQuality.test.ts",
      "frontend/devops/tests/stores/governance/agentRunsList.test.ts",
      "frontend/devops/tests/router/governanceRoutes.test.ts",
      "frontend/devops/tests/navigation/governanceItems.test.ts"
    ],
    "brief": "Write the Vitest tests of the governance state of frontend/devops, the DevOps console T1.09 scaffolds like frontend/backoffice. Follow its tests/stores/*.test.ts.\n\n1. tests/permissions/governanceRights.test.ts, for `frontend/devops/src/permissions/governanceRights.ts`. It exports `governanceRightsOf(roles: readonly string[]): GovernanceRights`, mapping the user's roles (as T1.09's session gives them) to booleans that follow docs/specs/02-functional/f25-devops-agents/permissions.md and the read-only states of the screen pages:\n- `canApprove`: maintainer only, for Merge, Ready and removing the approval label. D434 docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md, D441 docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md.\n- `canReadApprovals`: maintainer and hosting engineer.\n- `canComment`: maintainer.\n- `canEditRights`: hosting engineer.\n- `canReadRights`: hosting engineer and maintainer.\n- `canSetBudgets`: hosting engineer.\n- `canReadCosts`: hosting engineer, maintainer and owner.\n- `canReadQuality`: maintainer only.\n- `canReadRuns`: maintainer and hosting engineer.\n\nNo role ever grants an agent merge, deploy or Ready (BR-F25-05, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md). Use parametrised cases.\n\n2. Store tests for the Pinia stores `frontend/devops/src/stores/governance/{approvals,revisions,approvalsList,agentRights,agentCosts,agentQuality,agentRunsList}.ts`. Each holds `status: 'loading' | 'ready' | 'empty' | 'error' | 'offline'`, its data and its actions, and calls the API modules of src/api/governance/. Use the real stand-in `StandInGovernance` that task K05 writes in this wave at frontend/devops/tests/api/governance/standInGovernance.ts, with exactly this API:\n- `static start()`\n- `url`, `paths`, `bodies`\n- `answer(method, path, status, body)`\n- `refuseWith(status, code)`\n- `heal()`\n- `close()`\n\nCover, per store:\n- approvals: approve leads to Ready; refuse leads to a public vote; failing spec checks keep the ticket waiting; the E1 refusal. Docs: UC-F25-12 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md, BR-F25-07 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md, BR-F25-16 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md, BR-F25-17 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md.\n- revisions: send a comment and get the revision; an agent that cannot revise means a hand-over to the maintainer. Docs: UC-F25-13 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md.\n- agentRights: a removed right is applied once saved; a merge right is refused; the audit lists every read. Docs: UC-F25-17 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md, BR-F25-11 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md.\n- agentCosts: costs per kind and their total of 214.00 EUR; warnings once a budget is set; stopped when the stop is reached. Docs: UC-F25-18 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md.\n- agentQuality: 71 % approved first time; the spec checks pass rate; few runs. Docs: UC-F25-19 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md.\n- approvalsList and agentRunsList: server paging with 50 rows first; filters, chips and clearing them; selection; counts and the cost total recomputed on the visible rows; error and retry. Docs: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l08-approvals.md and s-f25-l10-agent-runs.md.\n- Every store: what was typed stays after an error (the use cases' error flows); offline disables every action and queues nothing (the screen pages' Offline state).\n\n3. tests/router/governanceRoutes.test.ts, for the routes that src/router/routes.ts will add: /governance/approvals, /governance/approvals/:ticket, /governance/revisions/:pullRequest, /governance/rights, /governance/costs, /governance/quality, /governance/runs. Test their `meta.titleKey` and `meta.right` (a key of GovernanceRights), and the guard that refuses a route to a persona without its right.\n\n4. tests/navigation/governanceItems.test.ts: the menu offers each governance item only to the personas with its right. The quality screen is the maintainer's and the rights screen the hosting engineer's (permissions matrix).\n\nScreens: docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-12-approvals.md, s-f25-13-revisions.md, s-f25-17-agent-rights.md, s-f25-18-agent-costs.md, s-f25-19-agent-quality.md. Layout: D438 docs/specs/06-decisions/technical/d438-repository-layout.md.",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/permissions tests/stores/governance tests/router/governanceRoutes.test.ts tests/navigation/governanceItems.test.ts` collects every test, which fails only because the modules under test do not exist yet. `pnpm --filter ./frontend/devops run lint` reports nothing on these files.",
    "wave": 1
  },
  {
    "id": "K07",
    "title": "Vitest tests of the Approvals, Revisions and Approvals list views and the screen-state frame",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/tests/views/governance/parts/ScreenStateFrame.spec.ts",
      "frontend/devops/tests/views/governance/ApprovalsView.spec.ts",
      "frontend/devops/tests/views/governance/RevisionsView.spec.ts",
      "frontend/devops/tests/views/governance/ApprovalsListView.spec.ts"
    ],
    "brief": "Write the Vitest component tests, with @vue/test-utils as frontend/backoffice/tests/shell/*.spec.ts and its tests/helpers/mountComponent.ts do, for these components of frontend/devops:\n\n1. `src/views/governance/parts/ScreenStateFrame.vue`, the frame every governance screen shares. Props: `status` ('loading' | 'ready' | 'empty' | 'error' | 'offline'), `title`, `emptyText`, `readOnly`, `error` (the D122 refusal). Slots: default and actions. It shows:\n- the title and placeholder rows at once while loading;\n- a progress line saying what loads when loading outlasts 1 second (D408, docs/specs/06-decisions/technical/d408-performance-and-profiles.md);\n- the empty text;\n- the error message pattern of D122 through @simpleerp/ui's ErrorBanner;\n- the offline banner, with what is on screen kept and every action disabled;\n- read-only, with no action.\n\nStates and amounts are shown as text, and the controls are labelled.\n\n2. `src/views/governance/ApprovalsView.vue`, for docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-12-approvals.md and its mock-ups docs/specs/04-ux/mockups/src/f25-devops-agents/04-approve-and-govern/u47-simpleerp-maintainer/1-approve-desktop.html and e1-ready-refused-desktop.html. It shows:\n- the tickets waiting, with the columns Ticket and Decision;\n- Approve and Refuse only when `canApprove`;\n- Approve disabled with the failing spec check report while checks fail;\n- Ready after approval;\n- a public vote after refusal;\n- the E1 message \"This ticket cannot move to Ready\" with \"Approve it first\";\n- \"Nothing to approve\" when empty;\n- read-only for a hosting engineer.\n\nDocs: UC-F25-12 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md, BR-F25-07 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md, BR-F25-16 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md, BR-F25-17 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md.\n\n3. `src/views/governance/RevisionsView.vue`, for docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-13-revisions.md (mock-up 04-approve-and-govern/u47-simpleerp-maintainer/2-changes-desktop.html). It shows:\n- the comments and revisions;\n- a comment box for the maintainer;\n- the badge of each E-F25-05 state (In review, Proposed, Declined read-only, Checked, Open, Waiting) and E-F25-08 Active;\n- the hand-over to the maintainer when the agent cannot revise;\n- \"No revision asked\" when empty;\n- read-only for customers;\n- no merge or deploy action (BR-F25-05, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md).\n\nDocs: UC-F25-13 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md.\n\n4. `src/views/governance/ApprovalsListView.vue`, for docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l08-approvals.md. It is built on `src/views/governance/parts/GovernanceListFrame.vue`, whose spec K08 writes. Cover:\n- the columns Ticket (a link) and State (badge Active);\n- the facet State;\n- the KPI count;\n- the default chart, count by state;\n- the saved views All and Recently changed;\n- Open › to S-F25-12;\n- the states Loading, Listed, Filtered, No result (\"Nothing matches these filters\" with Clear filters), Empty, Selected and Error (with Retry).\n\nMount the views with a real Pinia and the stores of src/stores/governance/ fed by the stand-in StandInGovernance of tests/api/governance/standInGovernance.ts. Task K05 writes it in this wave with `start`, `url`, `answer(method, path, status, body)`, `refuseWith`, `heal` and `close`. The rights come from `governanceRightsOf(roles)` of src/permissions/governanceRights.ts. Assert the English texts of the pages. Entities: docs/specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md, e-f25-06-agent-ticket.md, e-f25-08-approval.md, e-f25-13-spec-check-report.md and e-f25-14-vote.md. Permissions: docs/specs/02-functional/f25-devops-agents/permissions.md. Layout: D438 docs/specs/06-decisions/technical/d438-repository-layout.md.",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/views/governance/parts/ScreenStateFrame.spec.ts tests/views/governance/ApprovalsView.spec.ts tests/views/governance/RevisionsView.spec.ts tests/views/governance/ApprovalsListView.spec.ts` collects every test, which fails only because the components do not exist yet. `pnpm --filter ./frontend/devops run lint` reports nothing on these files.",
    "wave": 1
  },
  {
    "id": "K08",
    "title": "Vitest tests of the Agent rights, costs, quality and runs list views and the list frame",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/tests/views/governance/parts/GovernanceListFrame.spec.ts",
      "frontend/devops/tests/views/governance/AgentRightsView.spec.ts",
      "frontend/devops/tests/views/governance/AgentCostsView.spec.ts",
      "frontend/devops/tests/views/governance/AgentQualityView.spec.ts",
      "frontend/devops/tests/views/governance/AgentRunsListView.spec.ts"
    ],
    "brief": "Write the Vitest component tests, with @vue/test-utils as frontend/backoffice/tests/shell/*.spec.ts do, for these components of frontend/devops:\n\n1. `src/views/governance/parts/GovernanceListFrame.vue`, the aggregated list frame of docs/specs/04-ux/design-system/patterns/aggregated-list-view.md as the two lists use it. Props: `columns`, `facets`, `kpis`, `savedViews`, `status`; it is driven by a list store. It shows:\n- the KPI strip, the facet panel, the chips with a remove button each, the table, the result count and the bulk bar on selection;\n- the states Loading (placeholders), Listed, Filtered, No result (\"Nothing matches these filters\" with Clear filters), Empty, Selected and Error (with Retry);\n- named landmarks, the result count announced when the filters change, and on a phone the facet panel as a drawer that returns the focus to its button.\n\nDocs: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l08-approvals.md and s-f25-l10-agent-runs.md.\n\n2. `src/views/governance/AgentRightsView.vue`, for docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-17-agent-rights.md (mock-ups docs/specs/04-ux/mockups/src/f25-devops-agents/04-approve-and-govern/u48-hosting-engineer/3-rights-desktop.html and u47-simpleerp-maintainer/3-rights-desktop.html). It shows:\n- the columns Right and Allowed, and the audit trail with every read;\n- the hosting engineer removing a right and saving;\n- a merge right asked, then refused and shown with the D122 pattern;\n- merge, deploy and Ready never offered to agents;\n- \"Default rights\" when empty;\n- read-only for the maintainer.\n\nDocs: UC-F25-17 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md, BR-F25-05 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md, BR-F25-11 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md.\n\n3. `src/views/governance/AgentCostsView.vue`, for docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-18-agent-costs.md (mock-up 04-approve-and-govern/u48-hosting-engineer/4-costs-desktop.html). It shows:\n- the columns Kind, Runs and Cost for the month, and the total of 214.00 EUR;\n- setting a budget for the hosting engineer, then the warnings;\n- the stop reached, shown as stopped;\n- \"No run yet\" when empty;\n- read-only for owners and maintainers.\n\nDocs: UC-F25-18 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md.\n\n4. `src/views/governance/AgentQualityView.vue`, for docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-19-agent-quality.md (mock-up 04-approve-and-govern/u47-simpleerp-maintainer/5-quality-desktop.html). It shows:\n- the columns Measure and Value, per kind of work;\n- 71 % approved first time;\n- the spec checks pass rate;\n- \"Not enough runs\" for few runs;\n- always read-only.\n\nDocs: UC-F25-19 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md, BR-F25-16 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md.\n\n5. `src/views/governance/AgentRunsListView.vue`, for docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l10-agent-runs.md. It shows:\n- the columns Request (a link), State (badge Recorded) and Cost (right-aligned);\n- the facet State;\n- the KPIs count and total of cost;\n- the default chart, count by state with cost stacked;\n- the saved views All and Recently changed;\n- Open › to S-F25-17;\n- for U47 and U48.\n\nMount the views with a real Pinia and the stores of src/stores/governance/ fed by the stand-in StandInGovernance of tests/api/governance/standInGovernance.ts. Task K05 writes it in this wave with `start`, `url`, `answer(method, path, status, body)`, `refuseWith`, `heal` and `close`. The rights come from `governanceRightsOf(roles)` of src/permissions/governanceRights.ts. Assert the English texts of the pages. Entities: docs/specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md, e-f25-10-agent-run.md and e-f25-13-spec-check-report.md. Permissions: docs/specs/02-functional/f25-devops-agents/permissions.md. Performance: D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md. Layout: D438 docs/specs/06-decisions/technical/d438-repository-layout.md.",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/views/governance/parts/GovernanceListFrame.spec.ts tests/views/governance/AgentRightsView.spec.ts tests/views/governance/AgentCostsView.spec.ts tests/views/governance/AgentQualityView.spec.ts tests/views/governance/AgentRunsListView.spec.ts` collects every test, which fails only because the components do not exist yet. `pnpm --filter ./frontend/devops run lint` reports nothing on these files.",
    "wave": 1
  },
  {
    "id": "K09",
    "title": "English and French texts of the governance screens",
    "agent": "frontend-implementer",
    "depends_on": [
      "K01",
      "K02",
      "K03",
      "K04",
      "K07",
      "K08"
    ],
    "files": [
      "frontend/devops/src/locales/en.json",
      "frontend/devops/src/locales/fr.json"
    ],
    "brief": "Add, under a `governance` key of frontend/devops/src/locales/en.json and fr.json (the catalogues T1.09 created, loaded by its i18n setup), every text the governance screens and lists show. Use plain British English for en and French for fr, with the same keys in both (the catalogue test T1.09 copied from frontend/backoffice/tests/locales/shared/catalogues.spec.ts must keep passing).\n\nOrganise the keys as `governance.nav.*`, `governance.common.*`, `governance.approvals.*`, `governance.revisions.*`, `governance.rights.*`, `governance.costs.*`, `governance.quality.*`, `governance.approvalsList.*` and `governance.runsList.*`. The texts:\n- the menu items and page titles: Approvals, Revisions, Agent rights, Agent costs, Agent quality, Agent runs;\n- the loading progress line, and the offline banner if T1.09 has no shared one;\n- the empty texts: \"Nothing to approve\", \"No revision asked\", \"Default rights\", \"No run yet\", \"Not enough runs\";\n- the read-only notes;\n- the columns of the mock-ups and list pages: Ticket, Decision, Right, Allowed, Kind, Runs, Cost, Measure, Value, Request, State;\n- the badges: Active, Approved, Changes asked, In review, Proposed, Declined, Checked, Open, Waiting, Recorded, Ready;\n- the actions: Approve, Refuse, Send comment, Save, Revoke, Set budget, Clear filters, Retry, Open ›, Tag, Delete, Export, Chart;\n- the spec checks failing and waiting text, the public vote text and the hand-over to the maintainer;\n- the budget warning and the stop;\n- the measures Approved first time and Spec checks passed;\n- the E1 texts \"This ticket cannot move to Ready\", \"It still carries needs-maintainer-approval\" and \"Approve it first\";\n- the list texts \"Nothing matches these filters\", the result count, \"Counts, totals, facets and the chart use only the records you may see.\", the saved views All and Recently changed.\n\nTake the texts from the e2e and Vitest tests of K01 to K08 (frontend/devops/e2e/governance/, frontend/devops/tests/views/governance/), which assert them, and from the pages:\n- docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-12-approvals.md, s-f25-13-revisions.md, s-f25-17-agent-rights.md, s-f25-18-agent-costs.md and s-f25-19-agent-quality.md\n- docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l08-approvals.md and s-f25-l10-agent-runs.md\n- the mock-ups of docs/specs/04-ux/mockups/src/f25-devops-agents/04-approve-and-govern/\n\nThe error texts of D122 stay in @simpleerp/i18n and are not copied. Rules behind the texts: BR-F25-07 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md, BR-F25-17 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md, BR-F25-16 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md, D434 docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md. No em dashes. Invent no text a page or a test does not give (TKT-8).",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/locales` passes, and `pnpm --filter ./frontend/devops run lint` passes.",
    "wave": 2
  },
  {
    "id": "K10",
    "title": "API modules of approvals and revisions",
    "agent": "frontend-implementer",
    "depends_on": [
      "K05"
    ],
    "files": [
      "frontend/devops/src/api/governance/approvalsApi.ts",
      "frontend/devops/src/api/governance/revisionsApi.ts"
    ],
    "brief": "Write frontend/devops/src/api/governance/approvalsApi.ts and revisionsApi.ts so that the tests frontend/devops/tests/api/governance/approvalsApi.test.ts and revisionsApi.test.ts (task K05) pass against their stand-in.\n\nBuild them on the devops API client T1.09 set up (the pattern of frontend/backoffice/src/api/platform/platformClient.ts and @simpleerp/api-client). Use the endpoints and types of the devops service's OpenAPI document (backend/devops, built by T1.12, T1.23 and T1.25).\n\napprovalsApi:\n- list the tickets waiting for approval, paged on the server, 50 rows first;\n- approve and refuse a ticket;\n- read its spec check report.\n\nrevisionsApi:\n- read the comments and revisions of an agent pull request;\n- send a comment.\n\nBoth modules:\n- retry a call that does not answer once, then raise the client's problem error (D122);\n- take no UI state.\n\nSpecs:\n- UC-F25-12 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md\n- UC-F25-13 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md\n- BR-F25-07 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md\n- BR-F25-16 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md\n- BR-F25-17 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- E-F25-05 docs/specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md\n- E-F25-06 docs/specs/02-functional/f25-devops-agents/data/e-f25-06-agent-ticket.md\n- E-F25-08 docs/specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md\n- E-F25-13 docs/specs/02-functional/f25-devops-agents/data/e-f25-13-spec-check-report.md\n- E-F25-14 docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md\n- D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md\n- D438 docs/specs/06-decisions/technical/d438-repository-layout.md\n\nIf an endpoint the tests need is missing from the devops OpenAPI document, report it as blocked rather than invent it (TKT-8, TKT-19).",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/api/governance/approvalsApi.test.ts tests/api/governance/revisionsApi.test.ts` passes. `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass.",
    "wave": 2
  },
  {
    "id": "K11",
    "title": "API modules of agent rights, costs, quality and runs",
    "agent": "frontend-implementer",
    "depends_on": [
      "K05"
    ],
    "files": [
      "frontend/devops/src/api/governance/agentRightsApi.ts",
      "frontend/devops/src/api/governance/agentCostsApi.ts",
      "frontend/devops/src/api/governance/agentQualityApi.ts",
      "frontend/devops/src/api/governance/agentRunsApi.ts"
    ],
    "brief": "Write frontend/devops/src/api/governance/agentRightsApi.ts, agentCostsApi.ts, agentQualityApi.ts and agentRunsApi.ts so that their tests in frontend/devops/tests/api/governance/ (task K05) pass against the stand-in.\n\nBuild them on the devops API client T1.09 set up (the pattern of frontend/backoffice/src/api/platform/platformClient.ts and @simpleerp/api-client). Use the endpoints and types of the devops service's OpenAPI document (backend/devops: run records from T1.12 and costs and quality figures from T1.25).\n\nagentRightsApi:\n- read the rights and the audit;\n- save a change; a refused merge right comes back as the client's problem error.\n\nagentCostsApi:\n- read the costs per kind for a period;\n- set a budget, with its warning and stop.\n\nagentQualityApi:\n- read the figures per kind: approved first time, the spec checks pass rate, the run count.\n\nagentRunsApi:\n- list the runs, paged on the server, 50 rows first, with the filtered count and the total of cost.\n\nEvery module retries a call that does not answer once, then raises the problem error (D122).\n\nSpecs:\n- UC-F25-17 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md\n- UC-F25-18 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md\n- UC-F25-19 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md\n- BR-F25-05 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md\n- BR-F25-11 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md\n- BR-F25-16 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md\n- E-F25-10 docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md\n- E-F25-13 docs/specs/02-functional/f25-devops-agents/data/e-f25-13-spec-check-report.md\n- S-F25-L10 docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l10-agent-runs.md\n- D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md\n- D438 docs/specs/06-decisions/technical/d438-repository-layout.md\n\nIf an endpoint is missing from the devops OpenAPI document, report it as blocked rather than invent it (TKT-8, TKT-19).",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/api/governance/agentRightsApi.test.ts tests/api/governance/agentCostsApi.test.ts tests/api/governance/agentQualityApi.test.ts tests/api/governance/agentRunsApi.test.ts` passes. `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass.",
    "wave": 2
  },
  {
    "id": "K12",
    "title": "Governance permissions matrix",
    "agent": "frontend-implementer",
    "depends_on": [
      "K06"
    ],
    "files": [
      "frontend/devops/src/permissions/governanceRights.ts"
    ],
    "brief": "Write frontend/devops/src/permissions/governanceRights.ts so that frontend/devops/tests/permissions/governanceRights.test.ts (task K06) passes.\n\nIt exports the type `GovernanceRights` and `governanceRightsOf(roles: readonly string[]): GovernanceRights`, a pure function from the signed-in user's roles (as T1.09's session gives them) to these booleans:\n- canApprove: maintainer\n- canReadApprovals: maintainer and hosting engineer\n- canComment: maintainer\n- canEditRights: hosting engineer\n- canReadRights: hosting engineer and maintainer\n- canSetBudgets: hosting engineer\n- canReadCosts: hosting engineer, maintainer and owner\n- canReadQuality: maintainer\n- canReadRuns: maintainer and hosting engineer\n\nThey follow the persona × action matrix of docs/specs/02-functional/f25-devops-agents/permissions.md and the read-only states of these screen pages:\n- docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-12-approvals.md\n- s-f25-13-revisions.md\n- s-f25-17-agent-rights.md\n- s-f25-18-agent-costs.md\n- s-f25-19-agent-quality.md\n\nNo right lets an agent merge, deploy, set Ready or remove the approval label. Rules and decisions:\n- BR-F25-05 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md\n- BR-F25-07 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md\n- D434 docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md\n- D441 docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md\n\nThis only decides what the screens offer. The server checks every action again (VR-10), so this file holds no secret and no rule beyond the matrix. Layout: D438 docs/specs/06-decisions/technical/d438-repository-layout.md.",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/permissions/governanceRights.test.ts` passes. `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass.",
    "wave": 2
  },
  {
    "id": "K13",
    "title": "Shared governance screen parts: the screen-state frame and the aggregated list frame",
    "agent": "frontend-implementer",
    "depends_on": [
      "K07",
      "K08",
      "K09"
    ],
    "files": [
      "frontend/devops/src/views/governance/parts/ScreenStateFrame.vue",
      "frontend/devops/src/views/governance/parts/GovernanceListFrame.vue"
    ],
    "brief": "Write the two parts every governance screen and list shares, so that frontend/devops/tests/views/governance/parts/ScreenStateFrame.spec.ts (task K07) and GovernanceListFrame.spec.ts (task K08) pass.\n\nScreenStateFrame.vue shows the states of each screen page:\n- The frame and title at once with placeholder rows; when loading outlasts 1 second, a progress line saying what loads (D408, docs/specs/06-decisions/technical/d408-performance-and-profiles.md).\n- The empty text.\n- Errors through @simpleerp/ui's ErrorBanner (D122).\n- Offline: a banner, with what is on screen kept, every action disabled and nothing queued. Reuse the banner T1.09 built if there is one.\n- Read-only, with no action.\n\nGovernanceListFrame.vue builds the aggregated list of docs/specs/04-ux/design-system/patterns/aggregated-list-view.md:\n- the KPI strip (C-16), the facet panel (C-15) and the data table (C-03);\n- chips with a remove button each, the result count announced, the bulk bar on selection, the saved views;\n- the Chart button with a C-09 chart;\n- the states Loading, Listed, Filtered, No result, Empty, Selected and Error with Retry;\n- the facet panel as a drawer on a phone, returning the focus to its button, and named landmarks.\n\nFirst read what T1.09 built for its lists S-F25-L01 to L03 in frontend/devops and what @simpleerp/ui offers. Reuse those components rather than duplicating them, and only compose them here.\n\nUse the design tokens (D407) and the `governance.*` texts of src/locales/en.json (task K09).\n\nSpecs:\n- docs/specs/04-ux/design-system/components/c-03-data-table.md, c-10-empty-state.md, c-15-facet-panel.md and c-16-kpi-strip.md\n- the screen pages docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-12-approvals.md, s-f25-13-revisions.md, s-f25-17-agent-rights.md, s-f25-18-agent-costs.md and s-f25-19-agent-quality.md\n- the list pages docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l08-approvals.md and s-f25-l10-agent-runs.md\n- the state mock-ups docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-12-approvals-loading-desktop.html, -empty-desktop.html, -read-only-desktop.html and -offline-phone.html\n- D438 docs/specs/06-decisions/technical/d438-repository-layout.md",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/views/governance/parts` passes. `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass.",
    "wave": 3
  },
  {
    "id": "K14",
    "title": "Pinia stores of approvals, revisions and the approvals list",
    "agent": "frontend-implementer",
    "depends_on": [
      "K06",
      "K10"
    ],
    "files": [
      "frontend/devops/src/stores/governance/approvals.ts",
      "frontend/devops/src/stores/governance/revisions.ts",
      "frontend/devops/src/stores/governance/approvalsList.ts"
    ],
    "brief": "Write the Pinia stores frontend/devops/src/stores/governance/approvals.ts, revisions.ts and approvalsList.ts so that frontend/devops/tests/stores/governance/approvals.test.ts, revisions.test.ts and approvalsList.test.ts (task K06) pass. They call the modules of src/api/governance/approvalsApi.ts and revisionsApi.ts (task K10).\n\nEach store holds `status: 'loading' | 'ready' | 'empty' | 'error' | 'offline'`, its data and its actions. It keeps what was typed after an error, and disables every action and queues nothing while offline. Follow the store pattern of frontend/backoffice/src/stores/.\n\napprovals:\n- approve, then the ticket is Ready;\n- refuse, then it is declined and a public vote;\n- failing spec checks keep the ticket waiting and approval is not possible;\n- the E1 refusal is kept for the view.\n\nrevisions:\n- the comments and revisions;\n- send a comment, then show the agent's revision and the checks' result;\n- an agent that cannot revise means a hand-over to the maintainer.\n\napprovalsList:\n- server paging with the first 50 rows of the saved view (All, Recently changed);\n- filters and chips, clear filters;\n- selection;\n- the count recomputed on the visible rows;\n- error and retry.\n\nSpecs:\n- UC-F25-12 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md\n- UC-F25-13 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md\n- BR-F25-05 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md\n- BR-F25-07 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md\n- BR-F25-16 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md\n- BR-F25-17 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- the list docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l08-approvals.md\n- E-F25-05 docs/specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md, E-F25-08 docs/specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md, E-F25-14 docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md\n- D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md\n- D438 docs/specs/06-decisions/technical/d438-repository-layout.md",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/stores/governance/approvals.test.ts tests/stores/governance/revisions.test.ts tests/stores/governance/approvalsList.test.ts` passes. `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass.",
    "wave": 3
  },
  {
    "id": "K15",
    "title": "Pinia stores of agent rights, costs, quality and the agent runs list",
    "agent": "frontend-implementer",
    "depends_on": [
      "K06",
      "K11"
    ],
    "files": [
      "frontend/devops/src/stores/governance/agentRights.ts",
      "frontend/devops/src/stores/governance/agentCosts.ts",
      "frontend/devops/src/stores/governance/agentQuality.ts",
      "frontend/devops/src/stores/governance/agentRunsList.ts"
    ],
    "brief": "Write the Pinia stores frontend/devops/src/stores/governance/agentRights.ts, agentCosts.ts, agentQuality.ts and agentRunsList.ts so that their tests in frontend/devops/tests/stores/governance/ (task K06) pass. They call src/api/governance/agentRightsApi.ts, agentCostsApi.ts, agentQualityApi.ts and agentRunsApi.ts (task K11).\n\nEach store holds `status: 'loading' | 'ready' | 'empty' | 'error' | 'offline'`, its data and its actions. It keeps what was typed after an error, and disables every action and queues nothing while offline (the pattern of frontend/backoffice/src/stores/).\n\nagentRights:\n- remove or revoke a right and save it, then it is applied;\n- a merge right asked is refused, and the refusal is kept for the view;\n- the audit with every read.\n\nagentCosts:\n- costs per kind and their total, for example 214.00 EUR;\n- set a budget, then the warnings;\n- the stop reached is shown as stopped.\n\nagentQuality:\n- approved first time, for example 71 %, and the spec checks pass rate per kind;\n- few runs is its own state.\n\nagentRunsList:\n- server paging with 50 rows first;\n- the saved views All and Recently changed;\n- filters, chips and clearing them;\n- selection;\n- the count and the total of cost recomputed on the visible rows;\n- error and retry.\n\nSpecs:\n- UC-F25-17 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md\n- UC-F25-18 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md\n- UC-F25-19 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md\n- BR-F25-05 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md\n- BR-F25-11 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md\n- BR-F25-16 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md\n- the list docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l10-agent-runs.md\n- E-F25-10 docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md, E-F25-13 docs/specs/02-functional/f25-devops-agents/data/e-f25-13-spec-check-report.md\n- D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md\n- D438 docs/specs/06-decisions/technical/d438-repository-layout.md",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/stores/governance/agentRights.test.ts tests/stores/governance/agentCosts.test.ts tests/stores/governance/agentQuality.test.ts tests/stores/governance/agentRunsList.test.ts` passes. `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass.",
    "wave": 3
  },
  {
    "id": "K16",
    "title": "Views of S-F25-12 Approvals and S-F25-L08 Approvals",
    "agent": "frontend-implementer",
    "depends_on": [
      "K01",
      "K07",
      "K09",
      "K12",
      "K13",
      "K14"
    ],
    "files": [
      "frontend/devops/src/views/governance/ApprovalsView.vue",
      "frontend/devops/src/views/governance/ApprovalsListView.vue"
    ],
    "brief": "Write frontend/devops/src/views/governance/ApprovalsView.vue and ApprovalsListView.vue so that frontend/devops/tests/views/governance/ApprovalsView.spec.ts and ApprovalsListView.spec.ts (task K07) pass. They must also satisfy the Playwright tests frontend/devops/e2e/governance/approvals.e2e.ts and approvals-list.e2e.ts (task K01), which run once task K20 adds the routes.\n\nBuild them on src/views/governance/parts/ScreenStateFrame.vue and GovernanceListFrame.vue (task K13), the stores src/stores/governance/approvals.ts and approvalsList.ts (task K14), `governanceRightsOf` from src/permissions/governanceRights.ts (task K12) and the `governance.*` texts (task K09).\n\nApprovals follows docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-12-approvals.md and its mock-ups:\n- docs/specs/04-ux/mockups/src/f25-devops-agents/04-approve-and-govern/u47-simpleerp-maintainer/1-approve-{desktop,phone}.html and e1-ready-refused-{desktop,phone}.html\n- states/s-f25-12-approvals-*.html\n- states/u47-simpleerp-maintainer/s-f25-12-approvals-e-f25-08-approval-active-*.html\n\nWhat it shows:\n- the tickets waiting, with Ticket and Decision;\n- Approve and Refuse shown only to a maintainer;\n- read-only for a hosting engineer;\n- Approve disabled with the failing spec check report while checks fail;\n- Ready after approval, a public vote after refusal;\n- the E1 message with \"Approve it first\";\n- the badge Active;\n- the desktop layout, and on the phone too.\n\nApprovals list follows docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l08-approvals.md and its mock-ups lists/s-f25-l08-approvals-u47-simpleerp-maintainer-{desktop,phone}.html:\n- the columns Ticket and State, the facet State, the KPI count, the chart count by state;\n- the saved views All and Recently changed;\n- Open › to S-F25-12;\n- every state.\n\nSpecs:\n- UC-F25-12 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md\n- BR-F25-07 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md\n- BR-F25-16 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md\n- BR-F25-17 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- D434 docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md\n- D441 docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md\n- the permissions docs/specs/02-functional/f25-devops-agents/permissions.md\n- E-F25-06 docs/specs/02-functional/f25-devops-agents/data/e-f25-06-agent-ticket.md, E-F25-08 docs/specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md, E-F25-13 docs/specs/02-functional/f25-devops-agents/data/e-f25-13-spec-check-report.md, E-F25-14 docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md\n- D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md\n- D438 docs/specs/06-decisions/technical/d438-repository-layout.md\n\nDo not add a list action whose service the devops OpenAPI document does not offer. Record it as a follow-up instead (TKT-8).",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/views/governance/ApprovalsView.spec.ts tests/views/governance/ApprovalsListView.spec.ts` passes. `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass.",
    "wave": 4
  },
  {
    "id": "K17",
    "title": "View of S-F25-13 Revisions",
    "agent": "frontend-implementer",
    "depends_on": [
      "K02",
      "K07",
      "K09",
      "K12",
      "K13",
      "K14"
    ],
    "files": [
      "frontend/devops/src/views/governance/RevisionsView.vue"
    ],
    "brief": "Write frontend/devops/src/views/governance/RevisionsView.vue so that frontend/devops/tests/views/governance/RevisionsView.spec.ts (task K07) passes. It must also satisfy frontend/devops/e2e/governance/revisions.e2e.ts (task K02), which runs once task K20 adds the routes.\n\nBuild it on src/views/governance/parts/ScreenStateFrame.vue (task K13), the store src/stores/governance/revisions.ts (task K14), `governanceRightsOf` (task K12) and the `governance.revisions.*` texts (task K09).\n\nIt follows docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-13-revisions.md and its mock-ups:\n- docs/specs/04-ux/mockups/src/f25-devops-agents/04-approve-and-govern/u47-simpleerp-maintainer/2-changes-{desktop,phone}.html\n- states/s-f25-13-revisions-*.html\n- states/u47-simpleerp-maintainer/s-f25-13-revisions-e-f25-05-agent-pull-request-*.html and -e-f25-08-approval-active-*.html\n\nWhat it shows:\n- the comments and revisions;\n- the maintainer's comment box and Send comment;\n- the agent's revision and the checks' result;\n- the hand-over to the maintainer when the agent cannot revise;\n- the badge of each E-F25-05 state (In review, Proposed, Declined read-only and final with its history, Checked, Open, Waiting) and E-F25-08 Active;\n- \"No revision asked\";\n- always read-only for customers;\n- offline.\n\nNo action merges or deploys (BR-F25-05).\n\nSpecs:\n- UC-F25-13 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md\n- BR-F25-05 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md\n- E-F25-05 docs/specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md, E-F25-08 docs/specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md\n- the permissions docs/specs/02-functional/f25-devops-agents/permissions.md\n- D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md\n- D438 docs/specs/06-decisions/technical/d438-repository-layout.md",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/views/governance/RevisionsView.spec.ts` passes. `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass.",
    "wave": 4
  },
  {
    "id": "K18",
    "title": "Views of S-F25-17 Agent rights and S-F25-L10 Agent runs",
    "agent": "frontend-implementer",
    "depends_on": [
      "K03",
      "K08",
      "K09",
      "K12",
      "K13",
      "K15"
    ],
    "files": [
      "frontend/devops/src/views/governance/AgentRightsView.vue",
      "frontend/devops/src/views/governance/AgentRunsListView.vue"
    ],
    "brief": "Write frontend/devops/src/views/governance/AgentRightsView.vue and AgentRunsListView.vue so that frontend/devops/tests/views/governance/AgentRightsView.spec.ts and AgentRunsListView.spec.ts (task K08) pass. They must also satisfy frontend/devops/e2e/governance/agent-rights.e2e.ts and agent-runs-list.e2e.ts (task K03), which run once task K20 adds the routes.\n\nBuild them on src/views/governance/parts/ScreenStateFrame.vue and GovernanceListFrame.vue (task K13), the stores src/stores/governance/agentRights.ts and agentRunsList.ts (task K15), `governanceRightsOf` (task K12) and the `governance.*` texts (task K09).\n\nAgent rights follows docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-17-agent-rights.md and its mock-ups:\n- docs/specs/04-ux/mockups/src/f25-devops-agents/04-approve-and-govern/u48-hosting-engineer/3-rights-{desktop,phone}.html and u47-simpleerp-maintainer/3-rights-{desktop,phone}.html\n- states/s-f25-17-agent-rights-*.html\n- the Recorded badge mock-ups of both personas\n\nWhat it shows:\n- the columns Right and Allowed;\n- the audit trail with every read;\n- the hosting engineer removing or revoking a right and saving it;\n- a merge right asked, refused with the D122 pattern;\n- merge, deploy and Ready never offered as grantable;\n- \"Default rights\";\n- read-only for maintainers;\n- offline.\n\nAgent runs follows docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l10-agent-runs.md and its mock-ups lists/s-f25-l10-agent-runs-u47-simpleerp-maintainer-{desktop,phone}.html and -u48-hosting-engineer-{desktop,phone}.html:\n- the columns Request, State and Cost, with the cost right-aligned;\n- the facet State;\n- the KPIs count and total of cost;\n- the chart count by state with cost stacked;\n- the saved views;\n- Open › to S-F25-17;\n- every state.\n\nSpecs:\n- UC-F25-17 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md\n- BR-F25-05 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md\n- BR-F25-11 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md\n- E-F25-10 docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md\n- the permissions docs/specs/02-functional/f25-devops-agents/permissions.md\n- D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md\n- D438 docs/specs/06-decisions/technical/d438-repository-layout.md\n\nDo not add a list action whose service the devops OpenAPI document does not offer. Record it as a follow-up instead (TKT-8).",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/views/governance/AgentRightsView.spec.ts tests/views/governance/AgentRunsListView.spec.ts` passes. `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass.",
    "wave": 4
  },
  {
    "id": "K19",
    "title": "Views of S-F25-18 Agent costs and S-F25-19 Agent quality",
    "agent": "frontend-implementer",
    "depends_on": [
      "K04",
      "K08",
      "K09",
      "K12",
      "K13",
      "K15"
    ],
    "files": [
      "frontend/devops/src/views/governance/AgentCostsView.vue",
      "frontend/devops/src/views/governance/AgentQualityView.vue"
    ],
    "brief": "Write frontend/devops/src/views/governance/AgentCostsView.vue and AgentQualityView.vue so that frontend/devops/tests/views/governance/AgentCostsView.spec.ts and AgentQualityView.spec.ts (task K08) pass. They must also satisfy frontend/devops/e2e/governance/agent-costs.e2e.ts and agent-quality.e2e.ts (task K04), which run once task K20 adds the routes.\n\nBuild them on src/views/governance/parts/ScreenStateFrame.vue (task K13), the stores src/stores/governance/agentCosts.ts and agentQuality.ts (task K15), `governanceRightsOf` (task K12) and the `governance.costs.*` and `governance.quality.*` texts (task K09).\n\nAgent costs follows docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-18-agent-costs.md and its mock-ups:\n- docs/specs/04-ux/mockups/src/f25-devops-agents/04-approve-and-govern/u48-hosting-engineer/4-costs-{desktop,phone}.html and u47-simpleerp-maintainer/4-costs-{desktop,phone}.html\n- states/s-f25-18-agent-costs-*.html\n- the Recorded badge mock-ups\n\nWhat it shows:\n- the period, with Kind, Runs and Cost per kind and the total, for example 214.00 EUR;\n- Set budget for the hosting engineer, then the warnings;\n- the stop reached, shown as stopped;\n- \"No run yet\";\n- read-only for owners and maintainers;\n- offline.\n\nAgent quality follows docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-19-agent-quality.md and its mock-ups:\n- 04-approve-and-govern/u47-simpleerp-maintainer/5-quality-{desktop,phone}.html\n- states/s-f25-19-agent-quality-*.html\n- the Active and Recorded badge mock-ups\n\nWhat it shows:\n- Measure and Value per kind;\n- approved first time, for example 71 %, and the spec checks pass rate;\n- \"Not enough runs\" for few runs;\n- always read-only;\n- offline.\n\nShow amounts and percentages as text (Accessibility of the pages).\n\nSpecs:\n- UC-F25-18 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md\n- UC-F25-19 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md\n- BR-F25-11 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md\n- BR-F25-16 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md\n- E-F25-08 docs/specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md, E-F25-10 docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md, E-F25-13 docs/specs/02-functional/f25-devops-agents/data/e-f25-13-spec-check-report.md\n- the permissions docs/specs/02-functional/f25-devops-agents/permissions.md\n- D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md\n- D438 docs/specs/06-decisions/technical/d438-repository-layout.md",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/views/governance/AgentCostsView.spec.ts tests/views/governance/AgentQualityView.spec.ts` passes. `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass.",
    "wave": 4
  },
  {
    "id": "K20",
    "title": "Routes, navigation and route guards of the governance screens",
    "agent": "frontend-implementer",
    "depends_on": [
      "K01",
      "K02",
      "K03",
      "K04",
      "K06",
      "K12",
      "K16",
      "K17",
      "K18",
      "K19"
    ],
    "files": [
      "frontend/devops/src/router/routes.ts",
      "frontend/devops/src/navigation/items.ts"
    ],
    "brief": "Add the governance screens to frontend/devops/src/router/routes.ts and src/navigation/items.ts, the files T1.09 created on the pattern of frontend/backoffice/src/router/routes.ts. frontend/devops/tests/router/governanceRoutes.test.ts and tests/navigation/governanceItems.test.ts (task K06) must pass.\n\nThe routes, each lazily importing its view of src/views/governance/ (tasks K16 to K19), with `meta.titleKey` and `meta.right`, a key of `GovernanceRights` from src/permissions/governanceRights.ts (task K12):\n- /governance/approvals: ApprovalsListView, right canReadApprovals\n- /governance/approvals/:ticket: ApprovalsView, right canReadApprovals\n- /governance/revisions/:pullRequest: RevisionsView, right canReadApprovals or the customer's read as its test says\n- /governance/rights: AgentRightsView, right canReadRights\n- /governance/costs: AgentCostsView, right canReadCosts\n- /governance/quality: AgentQualityView, right canReadQuality\n- /governance/runs: AgentRunsListView, right canReadRuns\n\nA guard refuses a route to a persona without its right, with the D122 refusal. The server still checks every call (VR-10).\n\nThe menu \"DevOps agents\" offers each item only to the personas with its right. The rights screen is the hosting engineer's and the quality screen the maintainer's, as docs/specs/02-functional/f25-devops-agents/permissions.md sets.\n\nThen start the real images and run the whole Playwright suite of the governance screens: frontend/devops/e2e/governance/ (tasks K01 to K04). Fix only your own files. A failing view goes back to its owner task (TKT-19).\n\nSpecs:\n- the screens docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-12-approvals.md, s-f25-13-revisions.md, s-f25-17-agent-rights.md, s-f25-18-agent-costs.md and s-f25-19-agent-quality.md\n- the lists docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l08-approvals.md and s-f25-l10-agent-runs.md\n- UC-F25-12 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md, UC-F25-17 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md, UC-F25-19 docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md\n- BR-F25-07 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md\n- D434 docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md\n- D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md\n- D438 docs/specs/06-decisions/technical/d438-repository-layout.md",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run` passes, and `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass. With the images up (`docker compose -f compose.e2e.yaml up --detach --wait`), `pnpm --filter ./frontend/devops exec playwright test --config e2e/playwright.config.ts e2e/governance` passes. Afterwards the stack is brought down with `docker compose -f compose.e2e.yaml down` (TKT-27).",
    "wave": 5
  },
  {
    "id": "K21",
    "title": "READMEs of frontend/devops and frontend with their graphify graphs",
    "agent": "doc-writer",
    "depends_on": [
      "K09",
      "K10",
      "K11",
      "K12",
      "K13",
      "K14",
      "K15",
      "K16",
      "K17",
      "K18",
      "K19",
      "K20"
    ],
    "files": [
      "frontend/devops/README.md",
      "frontend/devops/.graphify/graph.svg",
      "frontend/devops/.graphify/GRAPH_REPORT.md",
      "frontend/README.md",
      "frontend/.graphify/graph.svg",
      "frontend/.graphify/GRAPH_REPORT.md"
    ],
    "brief": "Update frontend/devops/README.md (written by T1.09) and the container frontend/README.md for the governance screens this ticket adds (TKT-29, the `readme` skill in .claude/skills/readme/, the READMEs section of AGENT.md). Keep the shape of the root README:\n- the header and status callout;\n- 📑 Table of contents, 🔭 Overview, 💼 Business logic, ⚙️ How it works with a Mermaid diagram, 🕸️ Code graph and 📁 Structure;\n- then Usage, Configuration, Testing and Related documentation as they apply.\n\nIn frontend/devops/README.md, describe:\n- the five screens and two lists: S-F25-12 Approvals, S-F25-13 Revisions, S-F25-17 Agent rights, S-F25-18 Agent costs, S-F25-19 Agent quality, S-F25-L08 Approvals and S-F25-L10 Agent runs;\n- the business rules they enforce on screen, and why a company needs them:\n  - BR-F25-07 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md\n  - BR-F25-05 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md\n  - BR-F25-11 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md\n  - BR-F25-16 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md\n  - BR-F25-17 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n  - D434 docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md\n- the persona rights of docs/specs/02-functional/f25-devops-agents/permissions.md;\n- the mechanism step by step, each step linked to its file: the API modules of src/api/governance/, the stores of src/stores/governance/, src/permissions/governanceRights.ts, the parts and views of src/views/governance/, the routes and guard, and the texts;\n- the tests: tests/ and e2e/governance/ against compose.e2e.yaml;\n- the tree of the new folders, one comment per entry.\n\nAlso cite:\n- the use cases UC-F25-12, UC-F25-13, UC-F25-17, UC-F25-18 and UC-F25-19 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/)\n- the screen pages of docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/ and screens/00-lists/\n- D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md\n- D438 docs/specs/06-decisions/technical/d438-repository-layout.md\n- docs/technical/architecture/repository-layout.md\n\nIn frontend/README.md, update the line and diagram entry of frontend/devops.\n\nRedraw the graphs with `python3 .claude/scripts/docs/readmes.py graph --folder frontend/devops` and `python3 .claude/scripts/docs/readmes.py graph --folder frontend`.\n\nSay that the data behind the screens comes from the devops service (T1.12, T1.23 and T1.25), and invent nothing the code does not do (TKT-8). Plain British English, no em dashes.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder frontend/devops` and `python3 .claude/scripts/docs/readmes.py check --folder frontend` print nothing.",
    "wave": 6
  }
]
```

</details>
