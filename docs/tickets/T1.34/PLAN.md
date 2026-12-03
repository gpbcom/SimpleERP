# T1.34: Agent team screens, plan

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [🔀 FL-F25-08](../../specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md)
- [📏 BR-F25-27](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)
- [📜 D120](../../specs/06-decisions/ux/d120-png-mockups.md)
- [📝 UC-F25-29: Write the work contract of a ticket](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-29-write-the-work-contract-of-a-ticket.md)
- [📝 UC-F25-30: Approve the work contract](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-30-approve-the-work-contract.md)
- [📝 UC-F25-31: Build in isolated worktrees](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md)
- [📝 UC-F25-32: Hand over a worker's result](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md)
- [📝 UC-F25-33: Integrate the workers' commits](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-33-integrate-the-workers-commits.md)
- [📝 UC-F25-34: Verify the candidate commit](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)
- [📝 UC-F25-35: Repair a rejected candidate](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md)
- [📝 UC-F25-36: Open the draft pull request with its evidence](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md)
- [📝 UC-F25-37: Resume an interrupted run](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md)
- [📏 BR-F25-22: A contract gives each role its own files](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md)
- [📏 BR-F25-23: No worker starts before the contract is approved](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-23-no-worker-starts-before-the-contract-is-approved.md)
- [📏 BR-F25-24: One role, one worktree, one starting commit](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md)
- [📏 BR-F25-25: A handoff without its commits and checks is refused](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md)
- [📏 BR-F25-26: A conflict goes back to the architect, never guessed](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-26-a-conflict-goes-back-to-the-architect-never-guessed.md)
- [📏 BR-F25-28: Two repair cycles at most, then a maintainer decides](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md)
- [📏 BR-F25-29: A draft pull request carries its evidence and screenshots](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-29-a-draft-pull-request-carries-its-evidence-and-screenshots.md)
- [📏 BR-F25-30: One active run per repository, resumed from its checkpoint](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md)
- [🗃️ E-F25-19: Work contract](../../specs/02-functional/f25-devops-agents/data/e-f25-19-work-contract.md)
- [🗃️ E-F25-20: Agent role](../../specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md)
- [🗃️ E-F25-21: Worker handoff](../../specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md)
- [🗃️ E-F25-22: Verification](../../specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md)
- [🗃️ E-F25-23: Run checkpoint](../../specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md)
- [📜 D567: The agent team: roles, contract, worktrees, one-commit verification](../../specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)
- [📜 D407: Front end](../../specs/06-decisions/technical/d407-front-end.md)
- [🏗️ DevOps](../../technical/operations/devops.md)
- [🏗️ Repository layout](../../technical/architecture/repository-layout.md)
- [🖥️ S-F25-29: Work contract](../../specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-29-work-contract.md)
- [🖥️ S-F25-30: Contract approval](../../specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-30-contract-approval.md)
- [🖥️ S-F25-31: Agent workers](../../specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-31-agent-workers.md)
- [🖥️ S-F25-32: Worker handoff](../../specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-32-worker-handoff.md)
- [🖥️ S-F25-33: Integration](../../specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-33-integration.md)
- [🖥️ S-F25-34: Candidate verification](../../specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-34-candidate-verification.md)
- [🖥️ S-F25-35: Repair cycles](../../specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-35-repair-cycles.md)
- [🖥️ S-F25-36: Draft pull request](../../specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-36-draft-pull-request.md)
- [🖥️ S-F25-37: Run resume](../../specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-37-run-resume.md)
- [🗂️ S-F25-L19: Work contracts](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l19-work-contracts.md)
- [🗂️ S-F25-L20: Agent roles](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l20-agent-roles.md)
- [🗂️ S-F25-L21: Worker handoffs](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l21-worker-handoffs.md)
- [🗂️ S-F25-L22: Verifications](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l22-verifications.md)
- [🗂️ S-F25-L23: Run checkpoints](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l23-run-checkpoints.md)
<!-- /ticket:specs -->

## Summary

T1.34 builds 14 screens of the agent team in `frontend/devops`: the nine of FL-F25-08 (S-F25-29 to S-F25-37) and the five lists S-F25-L19 to S-F25-L23. The graph has 38 tasks in 4 waves.

Wave 1 has 19 test-writer tasks:
- K01: Vitest tests for the agent-team API client.
- K02: Vitest tests for the routes, the navigation, the role guard and the merging of the text catalogues.
- K03: Vitest tests for the shared screen components.
- K04: Vitest tests for the shared list frame.
- K05: the shared Playwright helpers, with signatures pinned so the other test tasks can use them in parallel.
- K06 to K19: one Playwright test task per screen, in `frontend/devops/e2e/agent-team/<screen>/`, with one test per state shown by the screen page and its HTML mock-ups, plus the ticket's acceptance criteria. Required by TKT-21.

Wave 2 has 4 frontend-implementer tasks, each depending on its tests:
- K20: the API client.
- K21: the routes, the navigation, the role guard, the catalogue merging and a placeholder view per screen.
- K22: the shared components (shortened commit with a full copy, state badge, desktop-only and offline notices, loading placeholder, screen state composable).
- K23: the list frame.

Wave 3 has 14 frontend-implementer tasks, one screen each. Each owns its view file, its own sub-component folder and its own text files, so no two tasks in a wave share a file.

Wave 4 is the doc-writer task K38. It updates `frontend/devops/README.md` and `frontend/README.md` and their `.graphify` graphs (TKT-29).

To let parallel tasks agree, the plan pins:
- the route names and paths;
- the text key convention;
- the `/v1/agent-team` API contract;
- the `/v1/me` roles call;
- the signatures of the Playwright helpers.

All of these are recorded as assumptions. The most important one: no ticket builds the service endpoints these screens read, so the Playwright tests serve the data through `page.route` on the real front-end image. The reviewer should check this gap first.

## Assumptions

- Prerequisites T1.09, T1.12 and T1.15 come from the ticket graph; the ticket builds no back-end code.
- Each screen is desktop only, as its screen page states.
- Playwright tests are one file per screen in `frontend/devops/e2e/`; the roadmap names only the folder `frontend/devops`.
- The roadmap row and specifications give the ticket no non-functional budget, so Budgets touched says none.
- The five lists S-F25-L19 to L23 are counted as screens the ticket builds, as the roadmap row names them.
- The criteria are the done-when of the roadmap row plus one Given/when/then per use case UC-F25-29 to UC-F25-37 (and BR-F25-22 to 30), chosen from each use case's own acceptance list.
- `tests-evidences/` holds a `.gitkeep` so the empty folder can be tracked.
- `frontend/devops` belongs to the private repository of the closed hosted services (P1 page). It is planned at its path in the layout of D438, and T1.09 creates it laid out like `frontend/backoffice`: `src/router/routes.ts`, `src/navigation/items.ts`, the i18n factory `src/i18n/createDevopsI18n.ts`, a `home` route, the error store and refusal pattern, `e2e/fixtures/test.ts` and `e2e/playwright.config.ts`. A task that finds another name reports it as blocked (TKT-19) and does not create a second one.
- No ticket builds the devops service endpoints that these screens read. T1.07, T1.10, T1.13, T1.14 and T1.15 are `.claude` and `.github` work, and T1.12 records agent runs. E-F25-23 states the checkpoint is stored by the DevOps agents' service. The plan pins a read and action contract under `/v1/agent-team` (snake_case entity fields, `{items,total,page,page_size}` lists, `{item, context}` details, problem+json refusals) and a roles call `GET /v1/me`. The service must serve them. Until it does, this is a follow-up for the person.
- The Playwright tests run against the real front-end image of `compose.e2e.yaml`. They serve the devops data with `page.route`, as `frontend/backoffice/e2e/errors/refused-call.e2e.ts` does, since this ticket builds no back-end code. "Against the specification images" (D120) means each test checks the state, texts, badges and actions its mock-up shows. Pixels are not compared.
- One test per state is written for each screen: the screen page's states (Normal, Empty, Loading, Error, Read-only, Offline), each entity-state mock-up per persona, and the phone "Continue on a larger screen" notice. Lists get their list states (Loading, Listed, Filtered, No result, Empty, Selected, Error) and their per-persona mock-ups. The offline mock-ups are drawn on a phone, so the offline notice takes precedence over the desktop-only notice.
- S-F25-36 is not desktop-only: its page gives the owner (U13) a phone card with Follow. The plan follows the screen page over the TICKET assumption that every screen is desktop-only.
- Criterion 3 ("the resume screen is the hosting engineer's") means Rerun from the checkpoint and Move in the queue are offered only to the hosting engineer, as the Actions table of S-F25-37 sets. A maintainer can still open the screen for Open the checkpoint and Abandon. The owner U13 can open it read-only, because S-F25-L23's Open goes there for every persona of the list.
- Route roles follow the screen pages' personas and the F25 permissions matrix: maintainer for S-F25-29, 30, 32 to 35, L19, L21 and L22; maintainer and hosting engineer for S-F25-31 and L20; maintainer and owner for S-F25-36; all three for S-F25-37 and L23. A user without a role listed is redirected home.
- A refused approval (criterion 5) shows the app's D122 refusal, with the overlap named from the contract's own `gaps_and_overlaps`. No new error code is added to `@simpleerp/i18n`, so the shared package `frontend/packages/i18n` is not touched.
- Each screen's texts live in their own catalogue files, `src/locales/agentTeam/<key>.{en,fr}.json`, merged by `index.ts`. That way the parallel screen tasks never share a file. Keys are the camelCase of the screen page's English labels.
- Each list's toolbar controls that rely on the AI assistant (plain-words filter, Ask about this list) are shown as T1.09's lists show them. A control T1.09 leaves out is left out here too and named as a follow-up.
- The screens and lists are 14 tasks in wave 3, more than the 8 agents allowed at once. The workflow's own limit (MAX_PARALLEL = 8 in `.claude/workflows/ticket-run.js`) runs them in batches.

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07), [K08](#k08), [K09](#k09), [K10](#k10), [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14), [K15](#k15), [K16](#k16), [K17](#k17), [K18](#k18), [K19](#k19) | 8 of 19 |
| 2 | [K20](#k20), [K21](#k21), [K22](#k22), [K23](#k23) | 4 of 4 |
| 3 | [K24](#k24), [K25](#k25), [K26](#k26), [K27](#k27), [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32), [K33](#k33), [K34](#k34), [K35](#k35), [K36](#k36), [K37](#k37) | 8 of 14 |
| 4 | [K38](#k38) | 1 of 1 |
| 5 | [K39](#k39) | 1 of 1 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Vitest tests of the agent-team API client | 🧪 test-writer | none | [K20](#k20) |
| 1 | [K02](#k02) Vitest tests of the agent-team routes, navigation, role guard and catalogues | 🧪 test-writer | none | [K21](#k21) |
| 1 | [K03](#k03) Vitest tests of the shared agent-team screen components | 🧪 test-writer | none | [K22](#k22) |
| 1 | [K04](#k04) Vitest tests of the shared agent-team list frame | 🧪 test-writer | none | [K23](#k23) |
| 1 | [K05](#k05) Playwright helpers shared by the agent-team screen tests | 🧪 test-writer | none | [K24](#k24), [K25](#k25), [K26](#k26), [K27](#k27), [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32), [K33](#k33), [K34](#k34), [K35](#k35), [K36](#k36), [K37](#k37) |
| 1 | [K06](#k06) Playwright tests of S-F25-29 Work contract | 🧪 test-writer | none | [K24](#k24) |
| 1 | [K07](#k07) Playwright tests of S-F25-30 Contract approval | 🧪 test-writer | none | [K25](#k25) |
| 1 | [K08](#k08) Playwright tests of S-F25-31 Agent workers | 🧪 test-writer | none | [K26](#k26) |
| 1 | [K09](#k09) Playwright tests of S-F25-32 Worker handoff | 🧪 test-writer | none | [K27](#k27) |
| 1 | [K10](#k10) Playwright tests of S-F25-33 Integration | 🧪 test-writer | none | [K28](#k28) |
| 1 | [K11](#k11) Playwright tests of S-F25-34 Candidate verification | 🧪 test-writer | none | [K29](#k29) |
| 1 | [K12](#k12) Playwright tests of S-F25-35 Repair cycles | 🧪 test-writer | none | [K30](#k30) |
| 1 | [K13](#k13) Playwright tests of S-F25-36 Draft pull request | 🧪 test-writer | none | [K31](#k31), [K39](#k39) |
| 1 | [K14](#k14) Playwright tests of S-F25-37 Run resume | 🧪 test-writer | none | [K32](#k32) |
| 1 | [K15](#k15) Playwright tests of S-F25-L19 Work contracts | 🧪 test-writer | none | [K33](#k33) |
| 1 | [K16](#k16) Playwright tests of S-F25-L20 Agent roles | 🧪 test-writer | none | [K34](#k34) |
| 1 | [K17](#k17) Playwright tests of S-F25-L21 Worker handoffs | 🧪 test-writer | none | [K35](#k35) |
| 1 | [K18](#k18) Playwright tests of S-F25-L22 Verifications | 🧪 test-writer | none | [K36](#k36) |
| 1 | [K19](#k19) Playwright tests of S-F25-L23 Run checkpoints | 🧪 test-writer | none | [K37](#k37) |
| 2 | [K20](#k20) Agent-team API client | 🖥️ frontend-implementer | [K01](#k01) | [K24](#k24), [K25](#k25), [K26](#k26), [K27](#k27), [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32), [K33](#k33), [K34](#k34), [K35](#k35), [K36](#k36), [K37](#k37), [K38](#k38) |
| 2 | [K21](#k21) Agent-team routes, navigation, role guard and catalogues | 🖥️ frontend-implementer | [K02](#k02) | [K24](#k24), [K25](#k25), [K26](#k26), [K27](#k27), [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32), [K33](#k33), [K34](#k34), [K35](#k35), [K36](#k36), [K37](#k37), [K38](#k38) |
| 2 | [K22](#k22) Shared agent-team screen components | 🖥️ frontend-implementer | [K03](#k03) | [K24](#k24), [K25](#k25), [K26](#k26), [K27](#k27), [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32), [K33](#k33), [K34](#k34), [K35](#k35), [K36](#k36), [K37](#k37), [K38](#k38) |
| 2 | [K23](#k23) Shared agent-team list frame | 🖥️ frontend-implementer | [K04](#k04) | [K33](#k33), [K34](#k34), [K35](#k35), [K36](#k36), [K37](#k37), [K38](#k38) |
| 3 | [K24](#k24) Screen S-F25-29 Work contract | 🖥️ frontend-implementer | [K06](#k06), [K05](#k05), [K20](#k20), [K21](#k21), [K22](#k22) | [K38](#k38) |
| 3 | [K25](#k25) Screen S-F25-30 Contract approval | 🖥️ frontend-implementer | [K07](#k07), [K05](#k05), [K20](#k20), [K21](#k21), [K22](#k22) | [K38](#k38) |
| 3 | [K26](#k26) Screen S-F25-31 Agent workers | 🖥️ frontend-implementer | [K08](#k08), [K05](#k05), [K20](#k20), [K21](#k21), [K22](#k22) | [K38](#k38) |
| 3 | [K27](#k27) Screen S-F25-32 Worker handoff | 🖥️ frontend-implementer | [K09](#k09), [K05](#k05), [K20](#k20), [K21](#k21), [K22](#k22) | [K38](#k38) |
| 3 | [K28](#k28) Screen S-F25-33 Integration | 🖥️ frontend-implementer | [K10](#k10), [K05](#k05), [K20](#k20), [K21](#k21), [K22](#k22) | [K38](#k38) |
| 3 | [K29](#k29) Screen S-F25-34 Candidate verification | 🖥️ frontend-implementer | [K11](#k11), [K05](#k05), [K20](#k20), [K21](#k21), [K22](#k22) | [K38](#k38) |
| 3 | [K30](#k30) Screen S-F25-35 Repair cycles | 🖥️ frontend-implementer | [K12](#k12), [K05](#k05), [K20](#k20), [K21](#k21), [K22](#k22) | [K38](#k38) |
| 3 | [K31](#k31) Screen S-F25-36 Draft pull request | 🖥️ frontend-implementer | [K13](#k13), [K05](#k05), [K20](#k20), [K21](#k21), [K22](#k22) | [K38](#k38), [K39](#k39) |
| 3 | [K32](#k32) Screen S-F25-37 Run resume | 🖥️ frontend-implementer | [K14](#k14), [K05](#k05), [K20](#k20), [K21](#k21), [K22](#k22) | [K38](#k38) |
| 3 | [K33](#k33) List S-F25-L19 Work contracts | 🖥️ frontend-implementer | [K15](#k15), [K05](#k05), [K20](#k20), [K21](#k21), [K22](#k22), [K23](#k23) | [K38](#k38) |
| 3 | [K34](#k34) List S-F25-L20 Agent roles | 🖥️ frontend-implementer | [K16](#k16), [K05](#k05), [K20](#k20), [K21](#k21), [K22](#k22), [K23](#k23) | [K38](#k38) |
| 3 | [K35](#k35) List S-F25-L21 Worker handoffs | 🖥️ frontend-implementer | [K17](#k17), [K05](#k05), [K20](#k20), [K21](#k21), [K22](#k22), [K23](#k23) | [K38](#k38) |
| 3 | [K36](#k36) List S-F25-L22 Verifications | 🖥️ frontend-implementer | [K18](#k18), [K05](#k05), [K20](#k20), [K21](#k21), [K22](#k22), [K23](#k23) | [K38](#k38) |
| 3 | [K37](#k37) List S-F25-L23 Run checkpoints | 🖥️ frontend-implementer | [K19](#k19), [K05](#k05), [K20](#k20), [K21](#k21), [K22](#k22), [K23](#k23) | [K38](#k38) |
| 4 | [K38](#k38) READMEs of frontend/devops and frontend | 📝 doc-writer | [K20](#k20), [K21](#k21), [K22](#k22), [K23](#k23), [K24](#k24), [K25](#k25), [K26](#k26), [K27](#k27), [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32), [K33](#k33), [K34](#k34), [K35](#k35), [K36](#k36), [K37](#k37) | none |
| 5 | [K39](#k39) Draft pull request screen: primary text on var(--color-surface) instead of the undefined var(--color-on-primary) (plan change asked by the person) | 🖥️ frontend-implementer | [K31](#k31), [K13](#k13) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Vitest tests of the agent-team API client"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Vitest tests of the agent-team routes, navigation, role guard and catalogues"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Vitest tests of the shared agent-team screen components"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Vitest tests of the shared agent-team list frame"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Playwright helpers shared by the agent-team screen tests"]:::test_writer
    K06["K06 · 🧪 test-writer<br/>Playwright tests of S-F25-29 Work contract"]:::test_writer
    K07["K07 · 🧪 test-writer<br/>Playwright tests of S-F25-30 Contract approval"]:::test_writer
    K08["K08 · 🧪 test-writer<br/>Playwright tests of S-F25-31 Agent workers"]:::test_writer
    K09["K09 · 🧪 test-writer<br/>Playwright tests of S-F25-32 Worker handoff"]:::test_writer
    K10["K10 · 🧪 test-writer<br/>Playwright tests of S-F25-33 Integration"]:::test_writer
    K11["K11 · 🧪 test-writer<br/>Playwright tests of S-F25-34 Candidate verification"]:::test_writer
    K12["K12 · 🧪 test-writer<br/>Playwright tests of S-F25-35 Repair cycles"]:::test_writer
    K13["K13 · 🧪 test-writer<br/>Playwright tests of S-F25-36 Draft pull request"]:::test_writer
    K14["K14 · 🧪 test-writer<br/>Playwright tests of S-F25-37 Run resume"]:::test_writer
    K15["K15 · 🧪 test-writer<br/>Playwright tests of S-F25-L19 Work contracts"]:::test_writer
    K16["K16 · 🧪 test-writer<br/>Playwright tests of S-F25-L20 Agent roles"]:::test_writer
    K17["K17 · 🧪 test-writer<br/>Playwright tests of S-F25-L21 Worker handoffs"]:::test_writer
    K18["K18 · 🧪 test-writer<br/>Playwright tests of S-F25-L22 Verifications"]:::test_writer
    K19["K19 · 🧪 test-writer<br/>Playwright tests of S-F25-L23 Run checkpoints"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K20["K20 · 🖥️ frontend-implementer<br/>Agent-team API client"]:::frontend_implementer
    K21["K21 · 🖥️ frontend-implementer<br/>Agent-team routes, navigation, role guard and catalogues"]:::frontend_implementer
    K22["K22 · 🖥️ frontend-implementer<br/>Shared agent-team screen components"]:::frontend_implementer
    K23["K23 · 🖥️ frontend-implementer<br/>Shared agent-team list frame"]:::frontend_implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K24["K24 · 🖥️ frontend-implementer<br/>Screen S-F25-29 Work contract"]:::frontend_implementer
    K25["K25 · 🖥️ frontend-implementer<br/>Screen S-F25-30 Contract approval"]:::frontend_implementer
    K26["K26 · 🖥️ frontend-implementer<br/>Screen S-F25-31 Agent workers"]:::frontend_implementer
    K27["K27 · 🖥️ frontend-implementer<br/>Screen S-F25-32 Worker handoff"]:::frontend_implementer
    K28["K28 · 🖥️ frontend-implementer<br/>Screen S-F25-33 Integration"]:::frontend_implementer
    K29["K29 · 🖥️ frontend-implementer<br/>Screen S-F25-34 Candidate verification"]:::frontend_implementer
    K30["K30 · 🖥️ frontend-implementer<br/>Screen S-F25-35 Repair cycles"]:::frontend_implementer
    K31["K31 · 🖥️ frontend-implementer<br/>Screen S-F25-36 Draft pull request"]:::frontend_implementer
    K32["K32 · 🖥️ frontend-implementer<br/>Screen S-F25-37 Run resume"]:::frontend_implementer
    K33["K33 · 🖥️ frontend-implementer<br/>List S-F25-L19 Work contracts"]:::frontend_implementer
    K34["K34 · 🖥️ frontend-implementer<br/>List S-F25-L20 Agent roles"]:::frontend_implementer
    K35["K35 · 🖥️ frontend-implementer<br/>List S-F25-L21 Worker handoffs"]:::frontend_implementer
    K36["K36 · 🖥️ frontend-implementer<br/>List S-F25-L22 Verifications"]:::frontend_implementer
    K37["K37 · 🖥️ frontend-implementer<br/>List S-F25-L23 Run checkpoints"]:::frontend_implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K38["K38 · 📝 doc-writer<br/>READMEs of frontend/devops and frontend"]:::doc_writer
  end
  subgraph W5["Wave 5"]
    direction TB
    K39["K39 · 🖥️ frontend-implementer<br/>Draft pull request screen: primary text on var(--color-surface) instead of the undefined var(--color-on-primary) (plan change asked by the person)"]:::frontend_implementer
  end
  K01 --> K20
  K02 --> K21
  K03 --> K22
  K04 --> K23
  K06 --> K24
  K05 --> K24
  K20 --> K24
  K21 --> K24
  K22 --> K24
  K07 --> K25
  K05 --> K25
  K20 --> K25
  K21 --> K25
  K22 --> K25
  K08 --> K26
  K05 --> K26
  K20 --> K26
  K21 --> K26
  K22 --> K26
  K09 --> K27
  K05 --> K27
  K20 --> K27
  K21 --> K27
  K22 --> K27
  K10 --> K28
  K05 --> K28
  K20 --> K28
  K21 --> K28
  K22 --> K28
  K11 --> K29
  K05 --> K29
  K20 --> K29
  K21 --> K29
  K22 --> K29
  K12 --> K30
  K05 --> K30
  K20 --> K30
  K21 --> K30
  K22 --> K30
  K13 --> K31
  K05 --> K31
  K20 --> K31
  K21 --> K31
  K22 --> K31
  K14 --> K32
  K05 --> K32
  K20 --> K32
  K21 --> K32
  K22 --> K32
  K15 --> K33
  K05 --> K33
  K20 --> K33
  K21 --> K33
  K22 --> K33
  K23 --> K33
  K16 --> K34
  K05 --> K34
  K20 --> K34
  K21 --> K34
  K22 --> K34
  K23 --> K34
  K17 --> K35
  K05 --> K35
  K20 --> K35
  K21 --> K35
  K22 --> K35
  K23 --> K35
  K18 --> K36
  K05 --> K36
  K20 --> K36
  K21 --> K36
  K22 --> K36
  K23 --> K36
  K19 --> K37
  K05 --> K37
  K20 --> K37
  K21 --> K37
  K22 --> K37
  K23 --> K37
  K20 --> K38
  K21 --> K38
  K22 --> K38
  K23 --> K38
  K24 --> K38
  K25 --> K38
  K26 --> K38
  K27 --> K38
  K28 --> K38
  K29 --> K38
  K30 --> K38
  K31 --> K38
  K32 --> K38
  K33 --> K38
  K34 --> K38
  K35 --> K38
  K36 --> K38
  K37 --> K38
  K31 --> K39
  K13 --> K39
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef frontend_implementer fill:#e0f2f1,stroke:#0f766e,color:#053b36
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Vitest tests of the agent-team API client

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K20](#k20) |

**Files** (only this task may change them in its wave):

- `frontend/devops/tests/api/agentTeam/agentTeamClient.test.ts`
- `frontend/devops/tests/api/agentTeam/agentTeamActions.test.ts`
- `frontend/devops/tests/api/agentTeam/standInDevops.ts`

**Done when:** `pnpm --filter ./frontend/devops exec eslint tests/api/agentTeam` passes, and the files hold one `describe` per module with a test for every read, every action, a refusal and a network failure (they fail until K20 lands).

**Brief:**

Write the Vitest tests of the typed client that the agent team screens of T1.34 read and act through. It will live in `frontend/devops/src/api/agentTeam/agentTeamClient.ts` (reads), `agentTeamActions.ts` (POST actions) and `agentTeamTypes.ts` (types), built by task K20. Specifications: [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md), the entities [E-F25-19](docs/specs/02-functional/f25-devops-agents/data/e-f25-19-work-contract.md), [E-F25-20](docs/specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md), [E-F25-21](docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md), [E-F25-22](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md) and [E-F25-23](docs/specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md), [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md) and [D407](docs/specs/06-decisions/technical/d407-front-end.md), with the design page [DevOps](docs/technical/operations/devops.md).

The app `frontend/devops` comes from T1.09 and is laid out like `frontend/backoffice`. Mirror `frontend/backoffice/tests/api/platform/platformClient.test.ts` and its real stand-in server `standInPlatform.ts`, and do not use mocks. `standInDevops.ts` is a small local HTTP server that answers the paths below and records each request's method, path, query and JSON body.

The API contract is pinned for the whole ticket (the devops service of T1.12 and T1.15 serves it, and this ticket builds no back-end code):
- Base path: `/v1/agent-team`. JSON is snake_case, named after the entity fields. States are the snake_case of the lifecycle names (`changes_requested`).
- A list answers `{items, total, page, page_size}` and takes `page`, `page_size` (default 50), `sort`, `view` and one parameter per facet.
- A detail answers `{item, context}`. `item` is null in the screen's Empty state. `context` carries `run`, `ticket` `{number, title}`, `cost_so_far` `{amount, currency}` and what the Empty state names.
- Reads: GET `contracts`, `contracts/{contract_id}`, `contracts?state=proposed`, `roles`, `runs?repository=`, `runs/{run_id}/checkpoint`, `runs/{run_id}/workers`, `runs/{run_id}/integration`, `runs/{run_id}/repairs`, `runs/{run_id}/draft`, `handoffs`, `handoffs/{handoff_id}`, `verifications`, `verifications/{verification_id}`, `checkpoints`.
- Actions, each a POST answering the updated `{item, context}`:
  - `contracts/{id}/approve` `{version}`, `contracts/{id}/revise` `{comment}`, `contracts/{id}/refuse` `{comment}`, `contracts/{id}/stop`;
  - `runs/{run_id}/stop`, `runs/{run_id}/workers/{role}/stop`, `runs/{run_id}/rerun`, `runs/{run_id}/abandon`, `runs/{run_id}/move` `{position}`;
  - `handoffs/{id}/clear-blocker` `{decision}`;
  - `verifications/{id}/repair`, `verifications/{id}/send-blockers`;
  - `runs/{run_id}/repairs/decision` `{decision: change_contract|ask_changes|take_over|decline, comment}`;
  - `runs/{run_id}/draft/ask-changes` `{comment}`, `runs/{run_id}/draft/follow`.
- A refusal is problem+json with `code` and `values`. The client throws it as `ApiProblemError` through `toApiError` of `@simpleerp/api-client`.

Test these behaviours:
- every read calls its path with its query, and a list passes the page, sort, view and facet parameters;
- every action posts its body;
- a refusal becomes an `ApiProblemError` with its code and values, and never carries the raw body;
- a network failure is reported as such;
- the full 40-character commit identifiers come back unchanged (BR-F25-27, [br-f25-27](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)).

Functions are named after the reads and actions: `fetchContract`, `fetchContracts`, `fetchApprovals`, `fetchRoles`, `fetchRuns`, `fetchCheckpoint`, `fetchWorkers`, `fetchIntegration`, `fetchRepairs`, `fetchDraft`, `fetchHandoff`, `fetchHandoffs`, `fetchVerification`, `fetchVerifications`, `fetchCheckpoints`; `approveContract`, `reviseContract`, `refuseContract`, `stopContractRun`, `stopRun`, `stopWorker`, `rerunRun`, `abandonRun`, `moveRun`, `clearBlocker`, `sendToRepair`, `sendBlockers`, `decideRepairs`, `askDraftChanges`, `followDraft`. Each takes a `baseUrl` option the way the app's client does. Change no file outside this task.

### <a id="k02"></a>K02: Vitest tests of the agent-team routes, navigation, role guard and catalogues

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K21](#k21) |

**Files** (only this task may change them in its wave):

- `frontend/devops/tests/router/agentTeamRoutes.spec.ts`
- `frontend/devops/tests/router/requireRole.spec.ts`
- `frontend/devops/tests/navigation/agentTeamItems.spec.ts`
- `frontend/devops/tests/stores/currentRoles/currentRoles.spec.ts`
- `frontend/devops/tests/locales/agentTeamCatalogs.spec.ts`

**Done when:** `pnpm --filter ./frontend/devops exec eslint tests/router tests/navigation tests/stores/currentRoles.spec.ts tests/locales/agentTeamCatalogs.spec.ts` passes, and every route, role rule and the catalogue merge has its own test (they fail until K21 lands).

**Brief:**

Write the Vitest tests of the wiring that task K21 builds for the 14 screens of T1.34 in `frontend/devops`. The app comes from T1.09 and is laid out like `frontend/backoffice`. Follow its tests in `frontend/backoffice/tests/` and the helpers there (`mountApp.ts`). Specifications: [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) and the screens' entry points and personas: [S-F25-29](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-29-work-contract.md) to [S-F25-37](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-37-run-resume.md), and [S-F25-L19](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l19-work-contracts.md) to [S-F25-L23](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l23-run-checkpoints.md). The run resume screen is the hosting engineer's ([UC-F25-37](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md)). Also see [D407](docs/specs/06-decisions/technical/d407-front-end.md).

Routes are pinned as name, path, then view in `src/views/agentTeam/`:
- S-F25-29: `agentTeamWorkContract`, `/agent-team/contracts/:contractId`, WorkContractView.vue
- S-F25-30: `agentTeamContractApproval`, `/agent-team/approvals`, ContractApprovalView.vue
- S-F25-31: `agentTeamWorkers`, `/agent-team/runs/:runId/workers`, AgentWorkersView.vue
- S-F25-32: `agentTeamWorkerHandoff`, `/agent-team/handoffs/:handoffId`, WorkerHandoffView.vue
- S-F25-33: `agentTeamIntegration`, `/agent-team/runs/:runId/integration`, IntegrationView.vue
- S-F25-34: `agentTeamVerification`, `/agent-team/verifications/:verificationId`, CandidateVerificationView.vue
- S-F25-35: `agentTeamRepairCycles`, `/agent-team/runs/:runId/repairs`, RepairCyclesView.vue
- S-F25-36: `agentTeamDraftPullRequest`, `/agent-team/runs/:runId/draft`, DraftPullRequestView.vue
- S-F25-37: `agentTeamRunResume`, `/agent-team/runs`, RunResumeView.vue
- L19: `agentTeamWorkContracts`, `/agent-team/work-contracts`, WorkContractsListView.vue
- L20: `agentTeamAgentRoles`, `/agent-team/agent-roles`, AgentRolesListView.vue
- L21: `agentTeamWorkerHandoffs`, `/agent-team/worker-handoffs`, WorkerHandoffsListView.vue
- L22: `agentTeamVerifications`, `/agent-team/verifications`, VerificationsListView.vue
- L23: `agentTeamRunCheckpoints`, `/agent-team/run-checkpoints`, RunCheckpointsListView.vue

Each route has meta `titleKey` `agentTeam.navigation.<screenKey>` and meta `roles`:
- `maintainer` for S-F25-29, 30, 32, 33, 34, 35, L19, L21 and L22;
- `maintainer` and `hosting_engineer` for S-F25-31 and L20;
- `maintainer` and `owner` for S-F25-36;
- `hosting_engineer`, `maintainer` and `owner` for S-F25-37 and L23.

The guard `src/router/requireRole.ts` reads the roles from the Pinia store `src/stores/currentRoles.ts`. The store loads them once from `GET /v1/me` → `{roles: [...]}` through `src/api/session/fetchCurrentRoles.ts`. The guard redirects a user without a listed role to the route `home` and loads no data.

The navigation adds sidebar entries to `src/navigation/items.ts`, labelled `agentTeam.navigation.<key>` and shown only to the roles above: run resume, contract approval and the five lists.

`src/locales/agentTeam/index.ts` merges every `<key>.en.json` and `<key>.fr.json` of its folder under `agentTeam.<key>`, and the app's i18n factory adds them to its catalogues.

Test:
- each route resolves to its name, path and view;
- the guard lets each allowed role in and turns each other role away;
- the store calls `/v1/me` once;
- the sidebar shows the entries per role;
- a file `x.en.json` placed in the folder shows under `agentTeam.x`, and English and French hold the same keys.

Change no file outside this task.

### <a id="k03"></a>K03: Vitest tests of the shared agent-team screen components

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K22](#k22) |

**Files** (only this task may change them in its wave):

- `frontend/devops/tests/views/agentTeam/shared/CommitId.spec.ts`
- `frontend/devops/tests/views/agentTeam/shared/StateBadge.spec.ts`
- `frontend/devops/tests/views/agentTeam/shared/DesktopOnlyNotice.spec.ts`
- `frontend/devops/tests/views/agentTeam/shared/OfflineNotice.spec.ts`
- `frontend/devops/tests/views/agentTeam/shared/LoadingPlaceholder.spec.ts`
- `frontend/devops/tests/views/agentTeam/shared/useScreenState.spec.ts`

**Done when:** `pnpm --filter ./frontend/devops exec eslint tests/views/agentTeam/shared` passes, with one test file per component and a test per behaviour listed (they fail until K22 lands).

**Brief:**

Write the Vitest tests (with `@vue/test-utils`, as `frontend/backoffice/tests/shell/*.spec.ts` do) of the components shared by the nine agent-team screens of T1.34. Task K22 builds them in `frontend/devops/src/views/agentTeam/shared/`. Their behaviour comes from the screen pages [S-F25-29](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-29-work-contract.md) to [S-F25-37](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-37-run-resume.md). Read their States, Responsive behaviour and Accessibility sections, and the mock-ups in `docs/specs/04-ux/mockups/src/f25-devops-agents/states/` ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md), [D407](docs/specs/06-decisions/technical/d407-front-end.md)).

Components and what to test:
- `CommitId.vue` (prop `commit`, a full 40-character identifier): shows the first 7 characters, gives the full identifier to screen readers and in its title, and its Copy full button copies the full identifier to the clipboard. [S-F25-34](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-34-candidate-verification.md) "Copy full", [BR-F25-27](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md).
- `StateBadge.vue` (props `label`, `tone`): the state's name is always written as text, never shown by colour alone.
- `DesktopOnlyNotice.vue`: below 768 px it shows `agentTeam.shared.desktopOnly` ("Continue on a larger screen", as the phone mock-ups write it) and hides the slot. From 768 px up it shows the slot.
- `OfflineNotice.vue`: while `navigator.onLine` is false it shows `agentTeam.shared.offline` ("Not available offline" with "A back-office screen on live, shared data. The app shows that it is offline and reloads the screen when the network is back."). On the `online` event it calls its `reload` prop. It takes precedence over the desktop-only notice.
- `LoadingPlaceholder.vue`: the headings and table rows as placeholders, marked `aria-busy`.
- `useScreenState.ts` (`useScreenState(load, isReadOnly)`): returns `state` (`loading`, `normal`, `empty` when `item` is null, `readOnly`, `error`, `offline`), `item`, `context` and `reload`. It goes to `error` on a thrown `ApiProblemError` and puts the refusal in the app's error store (D122), and it reloads when the network comes back.

Texts are read through the keys of `frontend/devops/src/locales/agentTeam/shared.en.json` and `shared.fr.json`. Change no file outside this task.

### <a id="k04"></a>K04: Vitest tests of the shared agent-team list frame

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K23](#k23) |

**Files** (only this task may change them in its wave):

- `frontend/devops/tests/views/agentTeam/shared/list/AgentTeamList.spec.ts`
- `frontend/devops/tests/views/agentTeam/shared/list/useAgentTeamList.spec.ts`

**Done when:** `pnpm --filter ./frontend/devops exec eslint tests/views/agentTeam/shared/list` passes, with a test per list state and behaviour listed (they fail until K23 lands).

**Brief:**

Write the Vitest tests of the aggregated list frame that the five lists of T1.34 share. Task K23 builds it as `frontend/devops/src/views/agentTeam/shared/list/AgentTeamList.vue` and `useAgentTeamList.ts`. The behaviour comes from the list pages [S-F25-L19](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l19-work-contracts.md), [S-F25-L20](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l20-agent-roles.md), [S-F25-L21](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l21-worker-handoffs.md), [S-F25-L22](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l22-verifications.md) and [S-F25-L23](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l23-run-checkpoints.md), the [list view template](docs/specs/_templates/list-view.md) and the [aggregated list view pattern](docs/specs/04-ux/design-system/patterns/aggregated-list-view.md), with [D407](docs/specs/06-decisions/technical/d407-front-end.md).

The frame takes props `columns` (label key, field, sortable), `facets`, `kpis`, `savedViews` and `actions` (each with the roles that may use it), plus a `load(query)` returning `{items, total, page, page_size}`. Rows and cells render through slots, so each list draws its own state badges.

Test the list states the pages list:
- Loading: KPI strip, facets and table as placeholders.
- Listed: the first 50 rows of the saved view, the KPI strip, the facet counts, and the line "n of N results".
- Filtered: one chip per filter, each with its remove button, and the result count announced.
- No result: "Nothing matches these filters" with Clear filters.
- Empty: the create action only when allowed.
- Selected: the bulk bar offers only the actions allowed on every selected row.
- Error: the query failed, with Retry.

Also test that:
- sorting a sortable column reloads with `sort`, and choosing a saved view reloads with `view`;
- Open › on a row emits `open` with the row;
- the KPI strip, the facet panel, the toolbar and the table are named landmarks;
- below 768 px the facet panel is a drawer that returns the focus to its button;
- the footnote "Counts, totals, facets and the chart use only the records you may see." is shown.

If T1.09 already built a list pattern in `frontend/devops` or `@simpleerp/ui`, test the frame as a thin wrapper over it. Texts come from `frontend/devops/src/locales/agentTeam/list.en.json` and `list.fr.json`. Change no file outside this task.

### <a id="k05"></a>K05: Playwright helpers shared by the agent-team screen tests

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K24](#k24), [K25](#k25), [K26](#k26), [K27](#k27), [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32), [K33](#k33), [K34](#k34), [K35](#k35), [K36](#k36), [K37](#k37) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/agent-team/support/agentTeam.ts`
- `frontend/devops/e2e/agent-team/support/texts.ts`

**Done when:** `pnpm --filter ./frontend/devops exec eslint e2e/agent-team/support` passes and both files export exactly the signatures above.

**Brief:**

Write the Playwright helpers that the 14 screen tests of T1.34 (tasks K06 to K19, written at the same time) import. Keep exactly these signatures, which those tasks rely on. The tests run against the real front-end image of `compose.e2e.yaml` ([Repository layout](docs/technical/architecture/repository-layout.md), [D120](docs/specs/06-decisions/ux/d120-png-mockups.md)). The data of the devops service is served at the browser with `page.route`, as `frontend/backoffice/e2e/errors/refused-call.e2e.ts` reroutes its calls, because this ticket builds no back-end code ([DevOps](docs/technical/operations/devops.md), [E-F25-19](docs/specs/02-functional/f25-devops-agents/data/e-f25-19-work-contract.md) to [E-F25-23](docs/specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md)).

`agentTeam.ts` exports:
- `type Persona = 'U47' | 'U48' | 'U13'`
- `asPersona(page: Page, persona: Persona): Promise<void>`: serves `GET **/v1/me` with `{roles: ['maintainer']}` for U47, `['hosting_engineer']` for U48 and `['owner']` for U13.
- `serve(page: Page, path: string, body: unknown, options?: { method?: 'GET' | 'POST'; status?: number }): Promise<void>`: answers JSON for `**/v1/agent-team/<path>`. The query is ignored unless `path` holds one, in which case it must match.
- `hold(page: Page, path: string): Promise<(body: unknown) => Promise<void>>`: keeps a GET pending until the returned release is called, so the loading state can be seen.
- `refuse(page: Page, path: string, code: string, values?: Record<string, string>, options?: { method?: 'GET' | 'POST'; status?: number }): Promise<void>`: answers `application/problem+json` with `code` and `values` (status 409 by default).
- `record(page: Page, path: string, method?: 'GET' | 'POST'): Promise<unknown[]>`: returns an array that fills with the JSON body of each matching request (POST by default) and answers it with the last served body.
- `PHONE = { width: 390, height: 844 } as const`.

`texts.ts` exports:
- `type Texts = Record<string, unknown>`
- `screenTexts(screenKey: string): Texts`: reads `frontend/devops/src/locales/agentTeam/<screenKey>.<lang>.json` with `fs`.
- `sharedTexts(): Texts` (`shared.<lang>.json`) and `listTexts(): Texts` (`list.<lang>.json`).
- `text(texts: Texts, path: string, values?: Record<string, string>): string`: walks a dotted path, replaces `{name}` placeholders, and throws when the text is missing.

The language is `fr` when `test.info().project.use.locale` starts with `fr`, else `en`, as in `refused-call.e2e.ts`. These files hold no test. Change no file outside this task.

### <a id="k06"></a>K06: Playwright tests of S-F25-29 Work contract

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K24](#k24) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/agent-team/work-contract/work-contract.e2e.ts`
- `frontend/devops/e2e/agent-team/work-contract/work-contract.data.ts`

**Done when:** `pnpm --filter ./frontend/devops exec eslint e2e/agent-team/work-contract` passes and the file holds one test per state, per entity state and per acceptance check listed (they run once K24 lands, against the images of `compose.e2e.yaml`).

**Brief:**

Write the Playwright tests of [S-F25-29 Work contract](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-29-work-contract.md) for persona U47, with the records in `work-contract.data.ts`. Records are shaped as [E-F25-19](docs/specs/02-functional/f25-devops-agents/data/e-f25-19-work-contract.md) in snake_case: `ticket {number, title}`, `study_note_url`, `starting_commit` (40 hex), `acceptance_criteria [{number, text, check}]`, `shared_contracts`, `file_ownership [{role, paths, tasks, depends_on}]`, `required_checks`, `handoff_evidence`, `gaps_and_overlaps [{kind: 'gap'|'overlap', criterion?, path?, roles?}]`, `version`, `state`. They are served as `{item, context}` by `GET contracts/{contract_id}`. `item` is null for Empty, and `context` then carries the run's `progress` and `cost_so_far`.

The route is `/agent-team/contracts/:contractId`. Use `test` and `expect` of `frontend/devops/e2e/fixtures/test.ts` (accessibility checked on every page) and the helpers of K05: `asPersona`, `serve`, `hold`, `refuse`, `record`, `PHONE`, `screenTexts('workContract')`, `sharedTexts`, `text`. Assert texts by keys `agentTeam.workContract.*`, never as written strings. Keys are the camelCase of the English label: `title`, `states.empty`, `states.error`, `actions.openTheStudyNote`, `actions.askForARevision`, `actions.approveTheContract`, `actions.stopTheRun`, `fields.*`, `badges.draft|proposed|approved|refused|closed|abandoned`, `flags.gap`, `flags.overlap`.

One test per state, named as a sentence and matching its mock-up:
- Normal: [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) step 1. Criteria with their checks, shared contracts, roles with their files and tasks, required checks and evidence.
- Empty: `states/s-f25-29-work-contract-empty-desktop.html`.
- Loading: `...-loading-desktop.html`, using `hold`.
- Error: the D122 alert, plus the Architect's reason when the contract cannot be written.
- Read-only: `...-read-only-desktop.html`. No action is offered.
- Offline: `...-offline-phone.html` at `PHONE`, using `page.context().setOffline`. The screen reloads when the network is back.
- One test per entity state in `docs/specs/04-ux/mockups/src/f25-devops-agents/states/u47-simpleerp-maintainer/s-f25-29-work-contract-e-f25-19-work-contract-{draft,proposed,approved,refused,closed,abandoned}-desktop.html`, each with its badge, its actions as the page's Entity states table says, and Refused, Closed and Abandoned read-only.
- At `PHONE` the screen asks to continue on a larger screen.

Acceptance tests:
- Criterion 4 ([BR-F25-22](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md), [UC-F25-29](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-29-write-the-work-contract-of-a-ticket.md)): a file owned by two roles is flagged with the file and both roles.
- A criterion without a check is flagged as a gap.
- Ask for a revision posts `contracts/{id}/revise` with the comment.
- Stop the run posts `contracts/{id}/stop`.
- Approve the contract opens `/agent-team/approvals`.

Also read [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md). Change no file outside this task.

### <a id="k07"></a>K07: Playwright tests of S-F25-30 Contract approval

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K25](#k25) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/agent-team/contract-approval/contract-approval.e2e.ts`
- `frontend/devops/e2e/agent-team/contract-approval/contract-approval.data.ts`

**Done when:** `pnpm --filter ./frontend/devops exec eslint e2e/agent-team/contract-approval` passes and the file holds one test per state and acceptance check listed (they run once K25 lands).

**Brief:**

Write the Playwright tests of [S-F25-30 Contract approval](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-30-contract-approval.md) for persona U47, with the records in `contract-approval.data.ts`. Records are shaped as [E-F25-19](docs/specs/02-functional/f25-devops-agents/data/e-f25-19-work-contract.md) in snake_case (`ticket`, `version`, `starting_commit`, `file_ownership`, `gaps_and_overlaps`, `tasks`, `required_checks`, `handoff_evidence`, `changes_since_last_version`, `cost_so_far {amount, currency}`, `state`). They are served by `GET contracts?state=proposed` as `{items, total, page, page_size}`.

The route is `/agent-team/approvals`. Use `test` and `expect` of `frontend/devops/e2e/fixtures/test.ts` and the helpers of K05 (`asPersona`, `serve`, `hold`, `refuse`, `record`, `PHONE`, `screenTexts('contractApproval')`, `sharedTexts`, `text`). Assert texts by keys `agentTeam.contractApproval.*` (camelCase of the English labels: `actions.approveVersion` with `{version}`, `actions.askForARevision`, `actions.refuseAndStopTheRun`, `actions.openTheContract`, `columns.*`, `fields.comment`, `states.empty`, `states.error`).

One test per state, named as a sentence:
- Normal: [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) step 2. The waiting contracts and the selected one with its criteria, order, checks, evidence and changes since the last version.
- Empty: `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-30-contract-approval-empty-desktop.html`.
- Loading: `...-loading-desktop.html`.
- Error: D122.
- Read-only: `...-read-only-desktop.html`.
- Offline: `...-offline-phone.html` at `PHONE`.
- At `PHONE` the screen asks to continue on a larger screen.

Acceptance tests:
- Criterion 5 ([BR-F25-23](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-23-no-worker-starts-before-the-contract-is-approved.md), [UC-F25-30](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-30-approve-the-work-contract.md), flow error E1): approving a contract with an overlap, refused by `refuse(page, 'contracts/<id>/approve', ...)`, shows the refusal and the overlap with its file and both roles ([BR-F25-22](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md)).
- Approve posts `{version}` of the shown version.
- Ask for a revision and Refuse and stop the run post the comment, and both refuse an empty comment before posting.
- A user who is not a maintainer (U48) is not let in.

Change no file outside this task.

### <a id="k08"></a>K08: Playwright tests of S-F25-31 Agent workers

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K26](#k26) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/agent-team/agent-workers/agent-workers.e2e.ts`
- `frontend/devops/e2e/agent-team/agent-workers/agent-workers.data.ts`

**Done when:** `pnpm --filter ./frontend/devops exec eslint e2e/agent-team/agent-workers` passes and the file holds one test per state, role state and persona, and acceptance check listed (they run once K26 lands).

**Brief:**

Write the Playwright tests of [S-F25-31 Agent workers](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-31-agent-workers.md) for personas U47 and U48. Records go in `agent-workers.data.ts`: workers built from [E-F25-20](docs/specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md) (`role {name, tools, writes, max_turns, time_limit_min, budget, state}`) with `branch`, `worktree`, `task`, `turns`, `cost`, `worker_state` and `blockers`. They are served by `GET runs/{run_id}/workers` as `{item: {run, ticket, starting_commit, contract {version, state}, workers, run_budget, time}, context}`, with `item` null for Empty.

The route is `/agent-team/runs/:runId/workers`. Use `frontend/devops/e2e/fixtures/test.ts` and the helpers of K05 (`asPersona`, `serve`, `hold`, `refuse`, `record`, `PHONE`, `screenTexts('agentWorkers')`, `sharedTexts`, `text`). Assert texts by keys `agentTeam.agentWorkers.*` (`actions.stopThisWorker`, `actions.stopTheRun`, `actions.open`, `actions.openTheRole`, `columns.*`, `badges.active|suspended|retired`, `states.*`).

One test per state, named as a sentence:
- Normal: [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) step 3.
- Empty: `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-31-agent-workers-empty-desktop.html`.
- Loading: `...-loading-desktop.html`.
- Error: D122. A stopped worker shows its blocker and its last check with the exit code.
- Read-only: `...-read-only-desktop.html`.
- Offline: `...-offline-phone.html` at `PHONE`.
- One test per role state Active, Suspended and Retired, for U47 and for U48, from `states/u47-simpleerp-maintainer/` and `states/u48-hosting-engineer/` `s-f25-31-agent-workers-e-f25-20-agent-role-{active,suspended,retired}-desktop.html`.
- At `PHONE` the screen asks to continue on a larger screen.

Acceptance tests:
- Criterion 6 ([BR-F25-24](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md), [UC-F25-31](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md)): an approved contract with three roles shows three workers, each with its own worktree and branch, all from the one starting commit shown in the header.
- A refused write to a file of another role shows as a blocker with Open ([BR-F25-22](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md)).
- Stop this worker posts `runs/{run_id}/workers/{role}/stop`.
- Stop the run posts `runs/{run_id}/stop`, for both personas.
- Open the role goes to `/agent-team/agent-roles`.

Change no file outside this task.

### <a id="k09"></a>K09: Playwright tests of S-F25-32 Worker handoff

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K27](#k27) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/agent-team/worker-handoff/worker-handoff.e2e.ts`
- `frontend/devops/e2e/agent-team/worker-handoff/worker-handoff.data.ts`

**Done when:** `pnpm --filter ./frontend/devops exec eslint e2e/agent-team/worker-handoff` passes and the file holds one test per state, entity state and acceptance check listed (they run once K27 lands).

**Brief:**

Write the Playwright tests of [S-F25-32 Worker handoff](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-32-worker-handoff.md) for persona U47. Records go in `worker-handoff.data.ts`, shaped as [E-F25-21](docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md) in snake_case: `contract {id, version}`, `role`, `worktree`, `branch`, `branch_url`, `starting_commit`, `commits [{id, message}]`, `branch_commits`, `changed_files`, `checks [{name, command, exit_code, matches_recorded_run}]`, `blockers`, `reason`, `handed_over_at`, `state`. They are served by `GET handoffs/{handoff_id}` as `{item, context}`, with `item` null and `context.turns` and `context.cost_so_far` for Empty.

The route is `/agent-team/handoffs/:handoffId`. Use `frontend/devops/e2e/fixtures/test.ts` and the helpers of K05 (`asPersona`, `serve`, `hold`, `refuse`, `record`, `PHONE`, `screenTexts('workerHandoff')`, `sharedTexts`, `text`). Assert texts by keys `agentTeam.workerHandoff.*` (`actions.openTheBranch`, `actions.openTheContract`, `actions.clearTheBlocker`, `actions.stopTheRun`, `fields.*`, `badges.submitted|accepted|refused|blocked|integrated|abandoned`).

One test per state, named as a sentence:
- Normal: [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) step 4.
- Empty: `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-32-worker-handoff-empty-desktop.html`.
- Loading: `...-loading-desktop.html`.
- Error: D122.
- Read-only: `...-read-only-desktop.html` (Accepted or Integrated, nothing editable).
- Offline: `...-offline-phone.html` at `PHONE`.
- One test per entity state in `states/u47-simpleerp-maintainer/s-f25-32-worker-handoff-e-f25-21-worker-handoff-{submitted,accepted,refused,blocked,integrated,abandoned}-desktop.html`.
- At `PHONE` the screen asks to continue on a larger screen.

Acceptance tests:
- Criterion 7 ([BR-F25-25](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md), [UC-F25-32](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md)): a Refused handoff listing 2 commits while its branch holds 3 after the starting commit names the missing commit in its reason.
- A changed file of another role is named ([BR-F25-22](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md)).
- Clear the blocker posts `handoffs/{id}/clear-blocker` with the decision, and only on a Blocked handoff.
- Stop the run posts `runs/{run}/stop`.
- Open the contract goes to `/agent-team/contracts/<id>`.

Change no file outside this task.

### <a id="k10"></a>K10: Playwright tests of S-F25-33 Integration

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K28](#k28) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/agent-team/integration/integration.e2e.ts`
- `frontend/devops/e2e/agent-team/integration/integration.data.ts`

**Done when:** `pnpm --filter ./frontend/devops exec eslint e2e/agent-team/integration` passes and the file holds one test per state and acceptance check listed (they run once K28 lands).

**Brief:**

Write the Playwright tests of [S-F25-33 Integration](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-33-integration.md) for persona U47. Records go in `integration.data.ts`: `{run, ticket, branch, branch_url, starting_commit, state, picks [{order, role, commit, message, result: 'applied'|'conflict_aborted'|'waiting'}], conflict {files, roles, commits, sent_to_architect_at, contract_version_waiting} or null, candidate_commit or null, checks [{command, exit_code}], verification_id or null}`, in snake_case, after [E-F25-21](docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md). They are served by `GET runs/{run_id}/integration` as `{item, context}`, with `item` null and `context.roles_waiting` for Empty.

The route is `/agent-team/runs/:runId/integration`. Use `frontend/devops/e2e/fixtures/test.ts` and the helpers of K05 (`asPersona`, `serve`, `hold`, `refuse`, `record`, `PHONE`, `screenTexts('integration')`, `sharedTexts`, `text`). Assert texts by keys `agentTeam.integration.*` (`actions.openTheContract`, `actions.openTheBranch`, `actions.stopTheRun`, `actions.openTheVerification`, `results.applied|conflictAborted|waiting`, `columns.*`, `states.*`).

One test per state, named as a sentence:
- Normal: [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) step 5.
- Empty: `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-33-integration-empty-desktop.html`, waiting for handoffs, with the roles whose handoff is not Accepted.
- Loading: `...-loading-desktop.html`.
- Error: D122.
- Read-only: `...-read-only-desktop.html`.
- Offline: `...-offline-phone.html` at `PHONE`.
- At `PHONE` the screen asks to continue on a larger screen.

Acceptance tests:
- Criterion 8 ([BR-F25-26](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-26-a-conflict-goes-back-to-the-architect-never-guessed.md), [UC-F25-33](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-33-integrate-the-workers-commits.md)): a conflicting pick shows "conflict, aborted", its files, both roles and commits, the time it was sent to the Architect and the contract version that waits for approval. The screen offers no action that edits or resolves the conflict.
- Open the contract goes to `/agent-team/approvals`.
- Open the verification appears only once a verification is recorded and goes to `/agent-team/verifications/<id>`.
- Stop the run posts `runs/{run}/stop`.

Also read [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md). Change no file outside this task.

### <a id="k11"></a>K11: Playwright tests of S-F25-34 Candidate verification

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K29](#k29) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/agent-team/candidate-verification/candidate-verification.e2e.ts`
- `frontend/devops/e2e/agent-team/candidate-verification/candidate-verification.data.ts`

**Done when:** `pnpm --filter ./frontend/devops exec eslint e2e/agent-team/candidate-verification` passes and the file holds one test per state, entity state and acceptance check listed (they run once K29 lands).

**Brief:**

Write the Playwright tests of [S-F25-34 Candidate verification](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-34-candidate-verification.md) for persona U47. Records go in `candidate-verification.data.ts`, shaped as [E-F25-22](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md) in snake_case: `ticket {number, title}`, `candidate_commit` (40 hex), `cycle`, `checks [{name, command, exit_code, evidence {label, url}, result}]`, `signals`, `verdict` (`PASS` or `CHANGES_REQUESTED`), `findings [{file, line, consequence, correction}]`, `started_at`, `state`, `superseded_by` `{verification_id, candidate_commit}` or null. They are served by `GET verifications/{verification_id}` as `{item, context}`, with `item` null for Empty.

The route is `/agent-team/verifications/:verificationId`. Use `frontend/devops/e2e/fixtures/test.ts` and the helpers of K05 (`asPersona`, `serve`, `hold`, `refuse`, `record`, `PHONE`, `screenTexts('candidateVerification')`, `sharedTexts`, `text`). Assert texts by keys `agentTeam.candidateVerification.*` (`actions.openEvidence`, `actions.sendToRepair`, `actions.sendTheBlockersToTheMaintainer`, `badges.running|checked|changesRequested|blocked|passed|superseded`, `fields.*`) and `agentTeam.shared.copyFull`.

One test per state, named as a sentence:
- Normal: [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) step 6.
- Empty: `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-34-candidate-verification-empty-desktop.html`.
- Loading: `...-loading-desktop.html`.
- Error: D122. A Blocked check names what could not run and why.
- Read-only: `...-read-only-desktop.html`.
- Offline: `...-offline-phone.html` at `PHONE`.
- One test per entity state in `states/u47-simpleerp-maintainer/s-f25-34-candidate-verification-e-f25-22-verification-{running,checked,changes-requested,blocked,passed,superseded}-desktop.html`.
- At `PHONE` the screen asks to continue on a larger screen.

Acceptance tests:
- Criterion 2 ([BR-F25-27](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md), [UC-F25-34](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)): a Passed verification names its exact commit. The verdict line reads PASS for that commit, the shortened identifier is shown, the full 40 characters are in the accessible name, and Copy full puts them on the clipboard (grant `clipboard-read`).
- Criterion 9: a Superseded verification is read-only, offers no action, and links to the verification of the new commit.
- Send to repair appears only after CHANGES_REQUESTED and posts `verifications/{id}/repair`.
- Send the blockers to the maintainer appears when Blocked or out of cycles and posts `send-blockers`.
- Open evidence shows the raw output.

Change no file outside this task.

### <a id="k12"></a>K12: Playwright tests of S-F25-35 Repair cycles

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K30](#k30) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/agent-team/repair-cycles/repair-cycles.e2e.ts`
- `frontend/devops/e2e/agent-team/repair-cycles/repair-cycles.data.ts`

**Done when:** `pnpm --filter ./frontend/devops exec eslint e2e/agent-team/repair-cycles` passes and the file holds one test per state and acceptance check listed (they run once K30 lands).

**Brief:**

Write the Playwright tests of [S-F25-35 Repair cycles](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-35-repair-cycles.md) for persona U47. Records go in `repair-cycles.data.ts`: `{ticket, cycles_used, cycles_max: 2, repairs [{cycle, finding {file, line, text}, role, new_commit, result}], blockers [text], decision or null}`, in snake_case, after [E-F25-22](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md). They are served by `GET runs/{run_id}/repairs` as `{item, context}`, with `item` null for Empty.

The route is `/agent-team/runs/:runId/repairs`. Use `frontend/devops/e2e/fixtures/test.ts` and the helpers of K05 (`asPersona`, `serve`, `hold`, `refuse`, `record`, `PHONE`, `screenTexts('repairCycles')`, `sharedTexts`, `text`). Assert texts by keys `agentTeam.repairCycles.*` (`actions.changeTheContract`, `actions.askForChangesByHand`, `actions.takeOver`, `actions.declineTheRun`, `fields.cycleOf` with `{used}` and `{max}`, `columns.*`, `states.*`).

One test per state, named as a sentence:
- Normal: [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) step 7.
- Empty: `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-35-repair-cycles-empty-desktop.html`.
- Loading: `...-loading-desktop.html`.
- Error: D122. A refused handoff shows the weakened test and the finding kept open.
- Read-only: `...-read-only-desktop.html` (the maintainer has decided, no action offered).
- Offline: `...-offline-phone.html` at `PHONE`.
- At `PHONE` the screen asks to continue on a larger screen.

Acceptance tests:
- Criterion 10 ([BR-F25-28](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md), [UC-F25-35](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md)): with two cycles used and a further rejection, the header reads 2 of 2 used, no third cycle is offered, and the blockers for the maintainer are listed with the four decisions.
- Each decision posts `runs/{run}/repairs/decision` with `change_contract`, `ask_changes`, `take_over` or `decline`.
- Change the contract goes to the contract approval.

Change no file outside this task.

### <a id="k13"></a>K13: Playwright tests of S-F25-36 Draft pull request

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K31](#k31), [K39](#k39) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/agent-team/draft-pull-request/draft-pull-request.e2e.ts`
- `frontend/devops/e2e/agent-team/draft-pull-request/draft-pull-request.data.ts`

**Done when:** `pnpm --filter ./frontend/devops exec eslint e2e/agent-team/draft-pull-request` passes and the file holds one test per state, persona view and acceptance check listed (they run once K31 lands).

**Brief:**

Write the Playwright tests of [S-F25-36 Draft pull request](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-36-draft-pull-request.md) for persona U47 on desktop and U13 on a phone. Records go in `draft-pull-request.data.ts`: `{number, url, state: 'draft'|'merged'|'closed', ticket {number, title, kind}, head_commit, verified_commit, verification_id, issue_and_problem, changes, acceptance {passed, total}, commands [{name, exit_code}], evidence_url, specification_screenshots [{label, url}], known_limits, how_to_review, github_ci {state, summary}, plain_status, status_read_at}`, in snake_case. They are served by `GET runs/{run_id}/draft` as `{item, context}`, with `item` null for Empty.

The route is `/agent-team/runs/:runId/draft`. Use `frontend/devops/e2e/fixtures/test.ts` and the helpers of K05 (`asPersona`, `serve`, `hold`, `refuse`, `record`, `PHONE`, `screenTexts('draftPullRequest')`, `sharedTexts`, `text`). Assert texts by keys `agentTeam.draftPullRequest.*` (`actions.openInGitHub`, `actions.openTheVerification`, `actions.askForChanges`, `actions.follow`, `sections.*`, `badges.draft`, `states.*`).

One test per state, named as a sentence:
- Normal: [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) step 8. Head = verified, the body sections, GitHub CI shown apart.
- Empty: `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-36-draft-pull-request-empty-desktop.html`.
- Loading: `...-loading-desktop.html`.
- Error: D122. A head that differs from the verified commit, or a missing section, is named.
- Read-only: `...-read-only-desktop.html` (merged or closed, no action).
- Offline: `...-offline-phone.html` at `PHONE` for U13. The last status read is shown with its date and Follow waits for the network.
- For U13 at `PHONE`, the owner's one card as the page's Responsive behaviour says, with Follow posting `runs/{run}/draft/follow`.

Acceptance tests:
- Criterion 11 ([BR-F25-29](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-29-a-draft-pull-request-carries-its-evidence-and-screenshots.md), [UC-F25-36](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md)): a FRONTEND ticket shows its specification screenshots, and a non-FRONTEND ticket shows no such section.
- The head and verified commits are shown equal ([BR-F25-27](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)).
- The screen offers no merge action.
- Open the verification goes to `/agent-team/verifications/<id>`.
- Ask for changes posts the comment.

Change no file outside this task.

### <a id="k14"></a>K14: Playwright tests of S-F25-37 Run resume

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K32](#k32) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/agent-team/run-resume/run-resume.e2e.ts`
- `frontend/devops/e2e/agent-team/run-resume/run-resume.data.ts`

**Done when:** `pnpm --filter ./frontend/devops exec eslint e2e/agent-team/run-resume` passes and the file holds one test per state, entity state, persona rule and acceptance check listed (they run once K32 lands).

**Brief:**

Write the Playwright tests of [S-F25-37 Run resume](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-37-run-resume.md), the hosting engineer's screen (persona U48). Records go in `run-resume.data.ts`, shaped as [E-F25-23](docs/specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md) in snake_case: `run`, `ticket`, `repository`, `starting_commit`, `worker_branches [{branch, commits}]`, `stage` (`started|workers_done|integrated|verified|pull_request_open`), `next_stage`, `verified_commit`, `draft_pull_request`, `stop_cause`, `metrics {elapsed_min, cost {amount, currency}, repair_cycles, maintainer_interventions}`, `saved_at`, `state`. They are served by `GET runs?repository=SimpleERP` as `{items, total, page, page_size}` and `GET runs/{run_id}/checkpoint` as `{item, context}`.

The route is `/agent-team/runs`. Use `frontend/devops/e2e/fixtures/test.ts` and the helpers of K05 (`asPersona`, `serve`, `hold`, `refuse`, `record`, `PHONE`, `screenTexts('runResume')`, `sharedTexts`, `text`). Assert texts by keys `agentTeam.runResume.*` (`actions.rerunFromTheCheckpoint`, `actions.openTheCheckpoint`, `actions.abandon`, `actions.moveInTheQueue`, `badges.queued|active|interrupted|finished|abandoned`, `columns.*`, `kpi.active|queued|interrupted`, `states.*`).

One test per state, named as a sentence:
- Normal: [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) step 9.
- Empty: `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-37-run-resume-empty-desktop.html`.
- Loading: `...-loading-desktop.html`.
- Error: D122. A run that cannot resume names the missing commit or the unreadable checkpoint.
- Read-only: `...-read-only-desktop.html` (Finished or Abandoned, no action).
- Offline: `...-offline-phone.html` at `PHONE`.
- One test per entity state in `states/u48-hosting-engineer/s-f25-37-run-resume-e-f25-23-run-checkpoint-{queued,active,interrupted,finished,abandoned}-desktop.html`.
- At `PHONE` the screen asks to continue on a larger screen.

Acceptance tests:
- Criterion 3: the screen is the hosting engineer's. For U48 an Interrupted run offers Rerun from the checkpoint and Move in the queue. For U47 those two are not offered, while Open the checkpoint and Abandon are, as the Actions table says. U13 sees the runs with no action.
- Criterion 12 ([BR-F25-30](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), [UC-F25-37](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md)): rerunning a run interrupted after the integration posts `runs/{run}/rerun`. The answered checkpoint shows the run Active at the verification stage, with the same starting commit, worker branches and commit count.
- Only one run per repository is Active and the others are Queued.
- Move in the queue posts `{position}`.

Change no file outside this task.

### <a id="k15"></a>K15: Playwright tests of S-F25-L19 Work contracts

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K33](#k33) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/agent-team/work-contracts-list/work-contracts-list.e2e.ts`
- `frontend/devops/e2e/agent-team/work-contracts-list/work-contracts-list.data.ts`

**Done when:** `pnpm --filter ./frontend/devops exec eslint e2e/agent-team/work-contracts-list` passes and the file holds one test per list state, column, facet, saved view, KPI and mock-up listed (they run once K33 lands).

**Brief:**

Write the Playwright tests of the list [S-F25-L19 Work contracts](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l19-work-contracts.md) for persona U47, with the rows of [E-F25-19](docs/specs/02-functional/f25-devops-agents/data/e-f25-19-work-contract.md) in snake_case in `work-contracts-list.data.ts`. Rows are served by `GET contracts` as `{items, total, page, page_size}`, taking `page`, `page_size`, `sort`, `view` and one parameter per facet.

The route is `/agent-team/work-contracts`. Use `frontend/devops/e2e/fixtures/test.ts` and the helpers of K05 (`asPersona`, `serve`, `hold`, `refuse`, `record`, `PHONE`, `screenTexts('workContracts')`, `listTexts`, `text`). Assert texts by keys `agentTeam.workContracts.*` (`title`, `columns.*`, `facets.*`, `views.*`, `kpi.*`, `badges.*`) and `agentTeam.list.*`.

One test per list state of the page: Loading, Listed (the first 50 of the saved view, KPI strip, facet counts), Filtered, No result, Empty, Selected (bulk bar with the allowed actions only) and Error with Retry. Also test:
- each column the page lists, and sorting;
- each facet and saved view;
- each KPI recomputed on the filtered rows;
- Open › goes to `/agent-team/contracts/<id>` ([S-F25-29](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-29-work-contract.md));
- no hidden field (owner) is a column or a facet;
- the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l19-work-contracts-u47-simpleerp-maintainer-desktop.html` and, at `PHONE`, `...-phone.html` (the table scrolls sideways, the facets are a drawer, the KPI strip stays).

Also read the [aggregated list view pattern](docs/specs/04-ux/design-system/patterns/aggregated-list-view.md), [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) and [D120](docs/specs/06-decisions/ux/d120-png-mockups.md). Change no file outside this task.

### <a id="k16"></a>K16: Playwright tests of S-F25-L20 Agent roles

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K34](#k34) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/agent-team/agent-roles-list/agent-roles-list.e2e.ts`
- `frontend/devops/e2e/agent-team/agent-roles-list/agent-roles-list.data.ts`

**Done when:** `pnpm --filter ./frontend/devops exec eslint e2e/agent-team/agent-roles-list` passes and the file holds one test per list state, persona, column, facet, saved view, KPI and mock-up listed (they run once K34 lands).

**Brief:**

Write the Playwright tests of the list [S-F25-L20 Agent roles](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l20-agent-roles.md) for personas U47 and U48, with the rows of [E-F25-20](docs/specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md) in snake_case (`name`, `purpose`, `tools`, `writes`, `max_turns`, `time_limit_min`, `budget`, `changed_on`, `state`) in `agent-roles-list.data.ts`. Rows are served by `GET roles` as `{items, total, page, page_size}`.

The route is `/agent-team/agent-roles`. Use `frontend/devops/e2e/fixtures/test.ts` and the helpers of K05 (`asPersona`, `serve`, `hold`, `refuse`, `record`, `PHONE`, `screenTexts('agentRoles')`, `listTexts`, `text`). Assert texts by keys `agentTeam.agentRoles.*` and `agentTeam.list.*`.

One test per list state of the page: Loading, Listed, Filtered, No result, Empty, Selected and Error. Also test:
- each column, facet, saved view and KPI the page lists, and what differs per persona as its Personas table says;
- the Code Reviewer is shown read-only (writes: no, [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md));
- Open › as the page's Row opens says;
- no hidden field is a column;
- the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l20-agent-roles-u47-simpleerp-maintainer-desktop.html`, `...-u48-hosting-engineer-desktop.html` and both `-phone.html` at `PHONE`.

Also read the [aggregated list view pattern](docs/specs/04-ux/design-system/patterns/aggregated-list-view.md), [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md), [UC-F25-31](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md) and [D120](docs/specs/06-decisions/ux/d120-png-mockups.md). Change no file outside this task.

### <a id="k17"></a>K17: Playwright tests of S-F25-L21 Worker handoffs

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K35](#k35) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/agent-team/worker-handoffs-list/worker-handoffs-list.e2e.ts`
- `frontend/devops/e2e/agent-team/worker-handoffs-list/worker-handoffs-list.data.ts`

**Done when:** `pnpm --filter ./frontend/devops exec eslint e2e/agent-team/worker-handoffs-list` passes and the file holds one test per list state, column, facet, saved view, KPI and mock-up listed (they run once K35 lands).

**Brief:**

Write the Playwright tests of the list [S-F25-L21 Worker handoffs](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l21-worker-handoffs.md) for persona U47, with the rows of [E-F25-21](docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md) in snake_case in `worker-handoffs-list.data.ts`. Rows are served by `GET handoffs` as `{items, total, page, page_size}`.

The route is `/agent-team/worker-handoffs`. Use `frontend/devops/e2e/fixtures/test.ts` and the helpers of K05 (`asPersona`, `serve`, `hold`, `refuse`, `record`, `PHONE`, `screenTexts('workerHandoffs')`, `listTexts`, `text`). Assert texts by keys `agentTeam.workerHandoffs.*` and `agentTeam.list.*`.

One test per list state of the page: Loading, Listed, Filtered, No result, Empty, Selected and Error. Also test:
- each column, facet, saved view and KPI the page lists (a Refused handoff counts where the page says it needs attention, [BR-F25-25](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md));
- Open › goes to `/agent-team/handoffs/<id>`;
- no hidden field is a column;
- the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l21-worker-handoffs-u47-simpleerp-maintainer-desktop.html` and `-phone.html` at `PHONE`.

Also read the [aggregated list view pattern](docs/specs/04-ux/design-system/patterns/aggregated-list-view.md), [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md), [UC-F25-32](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md) and [D120](docs/specs/06-decisions/ux/d120-png-mockups.md). Change no file outside this task.

### <a id="k18"></a>K18: Playwright tests of S-F25-L22 Verifications

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K36](#k36) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/agent-team/verifications-list/verifications-list.e2e.ts`
- `frontend/devops/e2e/agent-team/verifications-list/verifications-list.data.ts`

**Done when:** `pnpm --filter ./frontend/devops exec eslint e2e/agent-team/verifications-list` passes and the file holds one test per list state, column, facet, saved view, KPI, acceptance check and mock-up listed (they run once K36 lands).

**Brief:**

Write the Playwright tests of the list [S-F25-L22 Verifications](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l22-verifications.md) for persona U47, with the rows of [E-F25-22](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md) in snake_case in `verifications-list.data.ts`. Rows are served by `GET verifications` as `{items, total, page, page_size}`.

The route is `/agent-team/verifications`. Use `frontend/devops/e2e/fixtures/test.ts` and the helpers of K05 (`asPersona`, `serve`, `hold`, `refuse`, `record`, `PHONE`, `screenTexts('verifications')`, `listTexts`, `text`). Assert texts by keys `agentTeam.verifications.*` and `agentTeam.list.*`.

One test per list state of the page: Loading, Listed, Filtered, No result, Empty, Selected and Error. Also test:
- each column, facet, saved view and KPI the page lists;
- criterion 9 on the list ([BR-F25-27](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md), [UC-F25-34](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)): a Passed verification of one commit shown as Superseded beside a Running verification of the new commit of the same ticket;
- Open › goes to `/agent-team/verifications/<id>`;
- no hidden field is a column;
- the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l22-verifications-u47-simpleerp-maintainer-desktop.html` and `-phone.html` at `PHONE`.

Also read the [aggregated list view pattern](docs/specs/04-ux/design-system/patterns/aggregated-list-view.md), [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) and [D120](docs/specs/06-decisions/ux/d120-png-mockups.md). Change no file outside this task.

### <a id="k19"></a>K19: Playwright tests of S-F25-L23 Run checkpoints

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K37](#k37) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/agent-team/run-checkpoints-list/run-checkpoints-list.e2e.ts`
- `frontend/devops/e2e/agent-team/run-checkpoints-list/run-checkpoints-list.data.ts`

**Done when:** `pnpm --filter ./frontend/devops exec eslint e2e/agent-team/run-checkpoints-list` passes and the file holds one test per list state, persona, column, facet, saved view, KPI and mock-up listed (they run once K37 lands).

**Brief:**

Write the Playwright tests of the list [S-F25-L23 Run checkpoints](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l23-run-checkpoints.md) for personas U48, U13 and U47, with the rows of [E-F25-23](docs/specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md) in snake_case in `run-checkpoints-list.data.ts`. Rows are served by `GET checkpoints` as `{items, total, page, page_size}`.

The route is `/agent-team/run-checkpoints`. Use `frontend/devops/e2e/fixtures/test.ts` and the helpers of K05 (`asPersona`, `serve`, `hold`, `refuse`, `record`, `PHONE`, `screenTexts('runCheckpoints')`, `listTexts`, `text`). Assert texts by keys `agentTeam.runCheckpoints.*` and `agentTeam.list.*`.

One test per list state of the page: Loading, Listed, Filtered, No result, Empty, Selected and Error. Also test:
- the columns Run, Repository, Stage, Stop cause, Saved at and State, with the badge Queued, Active, Interrupted, Finished or Abandoned, and sorting;
- the facets Repository, Stop cause and State;
- the saved views All, Needs attention and Recently changed;
- the KPIs count, Needs attention (Interrupted) and New this month, on the filtered rows;
- the owner field is never a column or a facet;
- Open › goes to `/agent-team/runs` ([S-F25-37](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-37-run-resume.md));
- the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l23-run-checkpoints-u48-hosting-engineer-desktop.html` (view All), `...-u13-owner-desktop.html` (view Needs attention), `...-u47-simpleerp-maintainer-desktop.html` (view All), and the three `-phone.html` at `PHONE`.

Also read [BR-F25-30](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), the [aggregated list view pattern](docs/specs/04-ux/design-system/patterns/aggregated-list-view.md), [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) and [D120](docs/specs/06-decisions/ux/d120-png-mockups.md). Change no file outside this task.

### <a id="k20"></a>K20: Agent-team API client

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 2 | [K01](#k01) | [K24](#k24), [K25](#k25), [K26](#k26), [K27](#k27), [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32), [K33](#k33), [K34](#k34), [K35](#k35), [K36](#k36), [K37](#k37), [K38](#k38) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/api/agentTeam/agentTeamTypes.ts`
- `frontend/devops/src/api/agentTeam/agentTeamClient.ts`
- `frontend/devops/src/api/agentTeam/agentTeamActions.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/api/agentTeam`, `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass.

**Brief:**

Build the typed client that the agent team screens of T1.34 read and act through, so that the tests of K01 in `frontend/devops/tests/api/agentTeam/` pass.

`agentTeamTypes.ts` holds the TypeScript types of the records and their states:
- the five entities in snake_case: [E-F25-19 Work contract](docs/specs/02-functional/f25-devops-agents/data/e-f25-19-work-contract.md), [E-F25-20 Agent role](docs/specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md), [E-F25-21 Worker handoff](docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md), [E-F25-22 Verification](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md) and [E-F25-23 Run checkpoint](docs/specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md);
- the screen resources (workers, integration, repairs, draft);
- `ListPage<T>` `{items, total, page, page_size}`, `Detail<T>` `{item: T | null, context}` and `CurrentRoles`.

`agentTeamClient.ts` holds the reads and `agentTeamActions.ts` the POST actions. Their names, paths and bodies are the pinned contract that K01's brief and tests state: base `/v1/agent-team`, a refusal thrown as `ApiProblemError` through `toApiError` of `@simpleerp/api-client`, and the base URL the page's own origin, as `frontend/backoffice/src/api/platform/platformClient.ts` does. A refused call goes into the app's error store as a refusal (D122), never with its body, through the app's existing wrapper (T1.09's equivalent of `callPlatform`). Keep the full commit identifiers as they come ([BR-F25-27](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)).

The client reads what T1.12 and T1.15 record through the devops service ([DevOps](docs/technical/operations/devops.md), [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)). If the service's OpenAPI document of T1.12 or T1.15 already declares these resources under other paths or names, report it as blocked (TKT-19) instead of diverging silently. Follow [D407](docs/specs/06-decisions/technical/d407-front-end.md) and `AGENT.md` (front-end rules: `@simpleerp` scope). Change no file outside this task.

### <a id="k21"></a>K21: Agent-team routes, navigation, role guard and catalogues

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 2 | [K02](#k02) | [K24](#k24), [K25](#k25), [K26](#k26), [K27](#k27), [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32), [K33](#k33), [K34](#k34), [K35](#k35), [K36](#k36), [K37](#k37), [K38](#k38) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/router/routes.ts`
- `frontend/devops/src/router/requireRole.ts`
- `frontend/devops/src/navigation/items.ts`
- `frontend/devops/src/api/session/fetchCurrentRoles.ts`
- `frontend/devops/src/stores/currentRoles/currentRoles.ts`
- `frontend/devops/src/locales/agentTeam/index.ts`
- `frontend/devops/src/locales/agentTeam/navigation.en.json`
- `frontend/devops/src/locales/agentTeam/navigation.fr.json`
- `frontend/devops/src/i18n/createDevopsI18n.ts`
- `frontend/devops/src/views/agentTeam/workContract/WorkContractView.vue`
- `frontend/devops/src/views/agentTeam/contractApproval/ContractApprovalView.vue`
- `frontend/devops/src/views/agentTeam/agentWorkers/AgentWorkersView.vue`
- `frontend/devops/src/views/agentTeam/workerHandoff/WorkerHandoffView.vue`
- `frontend/devops/src/views/agentTeam/integration/IntegrationView.vue`
- `frontend/devops/src/views/agentTeam/candidateVerification/CandidateVerificationView.vue`
- `frontend/devops/src/views/agentTeam/repairCycles/RepairCyclesView.vue`
- `frontend/devops/src/views/agentTeam/draftPullRequest/DraftPullRequestView.vue`
- `frontend/devops/src/views/agentTeam/runResume/RunResumeView.vue`
- `frontend/devops/src/views/agentTeam/workContracts/WorkContractsListView.vue`
- `frontend/devops/src/views/agentTeam/agentRoles/AgentRolesListView.vue`
- `frontend/devops/src/views/agentTeam/workerHandoffs/WorkerHandoffsListView.vue`
- `frontend/devops/src/views/agentTeam/verifications/VerificationsListView.vue`
- `frontend/devops/src/views/agentTeam/runCheckpoints/RunCheckpointsListView.vue`
- `frontend/devops/src/shell/AppShell.vue`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/router tests/navigation tests/stores/currentRoles.spec.ts tests/locales/agentTeamCatalogs.spec.ts`, `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass. The sidebar tests of frontend/devops/tests/navigation/agentTeamItems.spec.ts pass.

**Brief:**

Wire the 14 screens of T1.34 into `frontend/devops` (built by T1.09 like `frontend/backoffice`), so that the tests of K02 pass. The routes, their meta `titleKey` and `roles`, the guard, the store, the `GET /v1/me` call, the sidebar entries and the catalogue merge are exactly those K02's brief pins.

Steps:
1. Add the 14 routes to `src/router/routes.ts`, lazy-loading the views of `src/views/agentTeam/`.
2. Write `src/router/requireRole.ts`, which uses the store `src/stores/currentRoles.ts`, loaded once through `src/api/session/fetchCurrentRoles.ts`, and redirects to `home`.
3. Add the sidebar entries to `src/navigation/items.ts`, shown per role. The screens are desktop only, so the entries go in the sidebar, not the tabs.
4. Write `src/locales/agentTeam/index.ts`, which merges every `<key>.en.json` and `<key>.fr.json` of its folder under `agentTeam.<key>` with `import.meta.glob`, and tolerates a folder that holds only some screens.
5. Merge it into the app's i18n factory `src/i18n/createDevopsI18n.ts`.
6. Write the navigation texts in `navigation.en.json` and `navigation.fr.json`, named after the screen pages: [S-F25-29](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-29-work-contract.md) to [S-F25-37](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-37-run-resume.md) and [S-F25-L19](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l19-work-contracts.md) to [S-F25-L23](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l23-run-checkpoints.md).
7. Write each of the 14 view files as a minimal placeholder (the title only), which the screen tasks of the next wave replace.

The run resume screen is the hosting engineer's ([UC-F25-37](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md)). If T1.09's app already knows the signed-in user's roles, or names its i18n factory or home route differently, use what exists and report the difference (TKT-19) rather than adding a second one. Follow [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md), [D407](docs/specs/06-decisions/technical/d407-front-end.md) and `AGENT.md`. Change no file outside this task. Plan change approved by the person on 2026-12-01: K21 also owns frontend/devops/src/shell/AppShell.vue. The shell calls `useCurrentRolesStore().load()` on mount (the guard does not load the store for routes without meta.roles) and renders only the navigationItems entries whose `roles` is absent or intersects `store.roles`, so that the sidebar tests of tests/navigation/agentTeamItems.spec.ts pass. Change nothing else in the shell.

### <a id="k22"></a>K22: Shared agent-team screen components

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 2 | [K03](#k03) | [K24](#k24), [K25](#k25), [K26](#k26), [K27](#k27), [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32), [K33](#k33), [K34](#k34), [K35](#k35), [K36](#k36), [K37](#k37), [K38](#k38) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/agentTeam/shared/CommitId.vue`
- `frontend/devops/src/components/shared/StateBadge.vue`
- `frontend/devops/src/views/agentTeam/shared/DesktopOnlyNotice.vue`
- `frontend/devops/src/views/agentTeam/shared/OfflineNotice.vue`
- `frontend/devops/src/views/agentTeam/shared/LoadingPlaceholder.vue`
- `frontend/devops/src/views/agentTeam/shared/useScreenState.ts`
- `frontend/devops/src/locales/agentTeam/shared.en.json`
- `frontend/devops/src/locales/agentTeam/shared.fr.json`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/views/agentTeam/shared --exclude 'tests/views/agentTeam/shared/list/**'`, `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass.

**Brief:**

Build the components shared by the nine agent-team screens of T1.34, so that the tests of K03 in `frontend/devops/tests/views/agentTeam/shared/` pass. They are `CommitId.vue`, `StateBadge.vue`, `DesktopOnlyNotice.vue`, `OfflineNotice.vue`, `LoadingPlaceholder.vue` and `useScreenState.ts`, with the behaviour and props K03's brief pins:
- the commit shortened to 7 characters, with the full identifier in its accessible name and a Copy full button ([S-F25-34](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-34-candidate-verification.md), [BR-F25-27](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md));
- badges that write the state, never colour alone;
- the desktop-only notice below 768 px;
- the offline notice that wins over it and reloads the screen when the network is back ([D38](docs/specs/06-decisions/ux/d38-offline-field-tasks.md));
- loading placeholders;
- the screen state composable, which sends refusals to the app's error store (D122).

Build on `@simpleerp/ui` components and `@simpleerp/tokens` ([D407](docs/specs/06-decisions/technical/d407-front-end.md)). Match the mock-ups in `docs/specs/04-ux/mockups/src/f25-devops-agents/states/` (`*-offline-phone.html`, `*-loading-desktop.html`, and the phone entity states that say "Continue on a larger screen") ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md)).

Write the texts in `shared.en.json` and `shared.fr.json` (keys `offline`, `offlineWhy`, `desktopOnly`, `desktopOnlyWhy`, `copyFull`, `copied`, `loading`), with the English wording of the mock-ups. The screens of [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) use these. Change no file outside this task.

### <a id="k23"></a>K23: Shared agent-team list frame

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 2 | [K04](#k04) | [K33](#k33), [K34](#k34), [K35](#k35), [K36](#k36), [K37](#k37), [K38](#k38) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/agentTeam/shared/list/AgentTeamList.vue`
- `frontend/devops/src/views/agentTeam/shared/list/useAgentTeamList.ts`
- `frontend/devops/src/locales/agentTeam/list.en.json`
- `frontend/devops/src/locales/agentTeam/list.fr.json`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/views/agentTeam/shared/list`, `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass.

**Brief:**

Build the aggregated list frame shared by the five lists of T1.34, so that the tests of K04 in `frontend/devops/tests/views/agentTeam/shared/list/` pass. It is `AgentTeamList.vue` and `useAgentTeamList.ts`, with the props, slots, states (Loading, Listed, Filtered, No result, Empty, Selected, Error), landmarks, phone drawer and footnote that K04's brief pins.

It follows the [aggregated list view pattern](docs/specs/04-ux/design-system/patterns/aggregated-list-view.md) and the [list view template](docs/specs/_templates/list-view.md), as the list pages [S-F25-L19](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l19-work-contracts.md) to [S-F25-L23](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l23-run-checkpoints.md) apply it. It is built on the C-03 Data table, C-15 Facet panel, C-16 KPI strip and C-09 Chart components of `@simpleerp/ui` ([D407](docs/specs/06-decisions/technical/d407-front-end.md)).

If T1.09 already built a list pattern for S-F25-L01 to L03 in `frontend/devops` or `@simpleerp/ui`, make this frame a thin wrapper over it, not a second copy. Show the toolbar controls (plain-words filter, Ask about this list, Chart, Export) exactly as T1.09's lists show them. A control that T1.09's lists leave out is left out here too, and named in your result.

Write the texts in `list.en.json` and `list.fr.json` with the English wording of the pattern and of the mock-ups in `docs/specs/04-ux/mockups/src/f25-devops-agents/lists/`, such as "Nothing matches these filters" and "Counts, totals, facets and the chart use only the records you may see." ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md)). These lists belong to [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md). Change no file outside this task.

### <a id="k24"></a>K24: Screen S-F25-29 Work contract

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K06](#k06), [K05](#k05), [K20](#k20), [K21](#k21), [K22](#k22) | [K38](#k38) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/agentTeam/workContract/WorkContractView.vue`
- `frontend/devops/src/views/agentTeam/workContract/`
- `frontend/devops/src/locales/agentTeam/workContract.en.json`
- `frontend/devops/src/locales/agentTeam/workContract.fr.json`

**Done when:** `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts agent-team/work-contract` passes against the images of `compose.e2e.yaml`.

**Brief:**

Build [S-F25-29 Work contract](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-29-work-contract.md) in `frontend/devops/src/views/agentTeam/workContract/WorkContractView.vue`. It replaces K21's placeholder, and its parts go in `src/views/agentTeam/workContract/`.

Follow the page's wireframe, Fields and columns, Actions, States and Entity states, and the mock-ups in `docs/specs/04-ux/mockups/src/f25-devops-agents/states/` (`s-f25-29-work-contract-*` and `u47-simpleerp-maintainer/s-f25-29-*`) ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md)). Read the record with `fetchContract` of K20 and drive the states with `useScreenState` of K22. Use `CommitId`, `StateBadge`, `DesktopOnlyNotice`, `OfflineNotice` and `LoadingPlaceholder` of K22, and the C-03 and C-01 components of `@simpleerp/ui`.

What the screen shows and does:
- Gaps and overlaps are flagged where they are: a criterion without a check, and a file owned by two roles with the file and both roles ([BR-F25-22](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md), [UC-F25-29](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-29-write-the-work-contract-of-a-ticket.md)).
- Actions are for the maintainer only: Open the study note (the record's `study_note_url`), Ask for a revision (`reviseContract` with a comment), Approve the contract (goes to `agentTeamContractApproval`) and Stop the run (`stopContractRun`).
- Refused, Closed and Abandoned are read-only.
- The Empty state shows the Architect writing, with the run's progress and cost.

Write the texts in `workContract.en.json` and `workContract.fr.json` with the keys K06's brief names: camelCase of the page's English labels, under `title`, `states`, `actions`, `fields`, `badges` and `flags`. The tests of K06 in `frontend/devops/e2e/agent-team/work-contract/` and their data file are the contract: make them pass without changing them, and report a wrong test as blocked (TKT-19). Also follow [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md), [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md) and [D407](docs/specs/06-decisions/technical/d407-front-end.md). Change no file outside this task.

### <a id="k25"></a>K25: Screen S-F25-30 Contract approval

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K07](#k07), [K05](#k05), [K20](#k20), [K21](#k21), [K22](#k22) | [K38](#k38) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/agentTeam/contractApproval/ContractApprovalView.vue`
- `frontend/devops/src/views/agentTeam/contractApproval/`
- `frontend/devops/src/locales/agentTeam/contractApproval.en.json`
- `frontend/devops/src/locales/agentTeam/contractApproval.fr.json`
- `frontend/devops/src/router/createDevopsRouter.ts`

**Done when:** `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts agent-team/contract-approval` passes against the images of `compose.e2e.yaml`.

**Brief:**

Build [S-F25-30 Contract approval](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-30-contract-approval.md) in `frontend/devops/src/views/agentTeam/contractApproval/ContractApprovalView.vue`. It replaces K21's placeholder, and its parts go in `src/views/agentTeam/contractApproval/`.

Follow the page's wireframe, Fields and columns, Actions and States, and the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-30-contract-approval-*` ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md)). Read the waiting contracts with `fetchApprovals` of K20 and use the components of K22.

What the screen shows and does:
- The waiting contracts, and the selected one with its criteria, order, checks, evidence and changes since the last version.
- A Comment field, required for a revision or a refusal.
- Approve version N (`approveContract` with that version), Ask for a revision (`reviseContract`), Refuse and stop the run (`refuseContract`) and Open the contract, all for the maintainer only.
- A refused approval keeps the screen and shows the refusal through the app's error pattern (D122), with the overlap left named from the record's `gaps_and_overlaps` (file and both roles) ([BR-F25-23](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-23-no-worker-starts-before-the-contract-is-approved.md), [BR-F25-22](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md), [UC-F25-30](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-30-approve-the-work-contract.md), flow error E1).

Write the texts in `contractApproval.en.json` and `contractApproval.fr.json` with the keys K07's brief names. The tests of K07 in `frontend/devops/e2e/agent-team/contract-approval/` are the contract: make them pass without changing them, and report a wrong test as blocked (TKT-19). Also follow [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) and [D407](docs/specs/06-decisions/technical/d407-front-end.md). Change no file outside this task. Plan change approved by the person on 2026-12-01: K25 also owns frontend/devops/src/router/createDevopsRouter.ts. K21's guard frontend/devops/src/router/requireRole.ts is never installed, so a user who is not a maintainer still sees the maintainer screens (U48). Install it with `router.beforeEach(requireRole)` right after createRouter, and change nothing else in that file.

### <a id="k26"></a>K26: Screen S-F25-31 Agent workers

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K08](#k08), [K05](#k05), [K20](#k20), [K21](#k21), [K22](#k22) | [K38](#k38) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/agentTeam/agentWorkers/AgentWorkersView.vue`
- `frontend/devops/src/views/agentTeam/agentWorkers/`
- `frontend/devops/src/locales/agentTeam/agentWorkers.en.json`
- `frontend/devops/src/locales/agentTeam/agentWorkers.fr.json`

**Done when:** `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts agent-team/agent-workers` passes against the images of `compose.e2e.yaml`.

**Brief:**

Build [S-F25-31 Agent workers](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-31-agent-workers.md) in `frontend/devops/src/views/agentTeam/agentWorkers/AgentWorkersView.vue`. It replaces K21's placeholder, and its parts go in `src/views/agentTeam/agentWorkers/`.

Follow the page's wireframe, Fields and columns, Actions, States and Entity states for U47 and U48, and the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-31-agent-workers-*`, `states/u47-simpleerp-maintainer/s-f25-31-*` and `states/u48-hosting-engineer/s-f25-31-*` ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md)). Read with `fetchWorkers` of K20 and use the components of K22.

What the screen shows and does:
- The header: run, ticket, the one starting commit (`CommitId`), and the contract's version and state.
- One row per worker: role, own branch and worktree, task, tools, turns of max, cost and state. Each role's state is a badge Active, Suspended or Retired ([E-F25-20](docs/specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md)).
- The blockers under them, with Open.
- The run's budget and time.
- Stop this worker (`stopWorker`), Stop the run (`stopRun`) and Open the role (goes to `agentTeamAgentRoles`), for the maintainer and the hosting engineer.

Every worker shows its own worktree and branch from the same starting commit ([BR-F25-24](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md), [UC-F25-31](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md)).

Write the texts in `agentWorkers.en.json` and `agentWorkers.fr.json` with the keys K08's brief names. The tests of K08 in `frontend/devops/e2e/agent-team/agent-workers/` are the contract: make them pass without changing them, and report a wrong test as blocked (TKT-19). Also follow [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md), [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md) and [D407](docs/specs/06-decisions/technical/d407-front-end.md). Change no file outside this task.

### <a id="k27"></a>K27: Screen S-F25-32 Worker handoff

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K09](#k09), [K05](#k05), [K20](#k20), [K21](#k21), [K22](#k22) | [K38](#k38) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/agentTeam/workerHandoff/WorkerHandoffView.vue`
- `frontend/devops/src/views/agentTeam/workerHandoff/`
- `frontend/devops/src/locales/agentTeam/workerHandoff.en.json`
- `frontend/devops/src/locales/agentTeam/workerHandoff.fr.json`

**Done when:** `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts agent-team/worker-handoff` passes against the images of `compose.e2e.yaml`.

**Brief:**

Build [S-F25-32 Worker handoff](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-32-worker-handoff.md) in `frontend/devops/src/views/agentTeam/workerHandoff/WorkerHandoffView.vue`. It replaces K21's placeholder, and its parts go in `src/views/agentTeam/workerHandoff/`.

Follow the page's wireframe, Fields and columns, Actions, States and Entity states, and the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-32-worker-handoff-*` and `states/u47-simpleerp-maintainer/s-f25-32-*` ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md)). Read with `fetchHandoff` of K20 and use the components of K22.

What the screen shows and does:
- The handoff of [E-F25-21](docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md): worktree, branch, the starting commit marked as the contract's, the commits in order with their messages, the changed files, and the checks with their command, exit code and match with the recorded run.
- The blockers, and the refusal reason when Refused, naming what is missing or wrong: a commit, a check, an exit code, a file of another role or the starting commit ([BR-F25-25](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md), [BR-F25-22](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md), [UC-F25-32](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md)).
- Open the branch (`branch_url`), Open the contract, Clear the blocker (`clearBlocker`, only when Blocked) and Stop the run (`stopRun`), for the maintainer only.
- Accepted and Integrated are read-only.

Write the texts in `workerHandoff.en.json` and `workerHandoff.fr.json` with the keys K09's brief names. The tests of K09 in `frontend/devops/e2e/agent-team/worker-handoff/` are the contract: make them pass without changing them, and report a wrong test as blocked (TKT-19). Also follow [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) and [D407](docs/specs/06-decisions/technical/d407-front-end.md). Change no file outside this task.

### <a id="k28"></a>K28: Screen S-F25-33 Integration

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K10](#k10), [K05](#k05), [K20](#k20), [K21](#k21), [K22](#k22) | [K38](#k38) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/agentTeam/integration/IntegrationView.vue`
- `frontend/devops/src/views/agentTeam/integration/`
- `frontend/devops/src/locales/agentTeam/integration.en.json`
- `frontend/devops/src/locales/agentTeam/integration.fr.json`

**Done when:** `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts agent-team/integration` passes against the images of `compose.e2e.yaml`.

**Brief:**

Build [S-F25-33 Integration](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-33-integration.md) in `frontend/devops/src/views/agentTeam/integration/IntegrationView.vue`. It replaces K21's placeholder, and its parts go in `src/views/agentTeam/integration/`.

Follow the page's wireframe, Fields and columns, Actions and States, and the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-33-integration-*` ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md)). Read with `fetchIntegration` of K20 and use the components of K22.

What the screen shows and does:
- The header: run, ticket, integration branch, the starting commit and the state.
- The picks in the contract's dependency order, each with its role, commit, message and result badge (applied, conflict and aborted, waiting).
- A conflict panel with its files, the two roles, the commits, the time it was sent to the Architect and the contract version that waits for approval. The panel offers Open the contract (goes to `agentTeamContractApproval`) and never an action that edits or resolves the conflict ([BR-F25-26](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-26-a-conflict-goes-back-to-the-architect-never-guessed.md), [UC-F25-33](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-33-integrate-the-workers-commits.md)).
- The candidate commit and the checks with their exit codes.
- Open the branch, Stop the run (`stopRun`), and Open the verification once one is recorded, for the maintainer only.
- The Empty state names the roles whose handoff is not Accepted yet.

Write the texts in `integration.en.json` and `integration.fr.json` with the keys K10's brief names. The tests of K10 in `frontend/devops/e2e/agent-team/integration/` are the contract: make them pass without changing them, and report a wrong test as blocked (TKT-19). Also follow [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md), [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md) and [D407](docs/specs/06-decisions/technical/d407-front-end.md). Change no file outside this task.

### <a id="k29"></a>K29: Screen S-F25-34 Candidate verification

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K11](#k11), [K05](#k05), [K20](#k20), [K21](#k21), [K22](#k22) | [K38](#k38) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/agentTeam/candidateVerification/CandidateVerificationView.vue`
- `frontend/devops/src/views/agentTeam/candidateVerification/`
- `frontend/devops/src/locales/agentTeam/candidateVerification.en.json`
- `frontend/devops/src/locales/agentTeam/candidateVerification.fr.json`

**Done when:** `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts agent-team/candidate-verification` passes against the images of `compose.e2e.yaml`.

**Brief:**

Build [S-F25-34 Candidate verification](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-34-candidate-verification.md) in `frontend/devops/src/views/agentTeam/candidateVerification/CandidateVerificationView.vue`. It replaces K21's placeholder, and its parts go in `src/views/agentTeam/candidateVerification/`.

Follow the page's wireframe, Fields and columns, Actions, States and Entity states, and the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-34-candidate-verification-*` and `states/u47-simpleerp-maintainer/s-f25-34-*` ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md)). Read with `fetchVerification` of K20 and use the components of K22.

What the screen shows and does:
- The screen names the exact commit its verdict holds for. The header shows the candidate commit through `CommitId` with Copy full, and the verdict line reads "Verdict: PASS for &lt;commit>" or CHANGES_REQUESTED for that commit ([BR-F25-27](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md), [UC-F25-34](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)).
- The cycle "of 2".
- Each required check with its command, exit code, evidence (Open evidence) and result.
- The false-confidence signals, and the code reviewer's findings with their file and line, consequence and correction.
- The badge of [E-F25-22](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md): Running, Checked, Changes requested, Blocked, Passed or Superseded.
- Send to repair (`sendToRepair`) only after CHANGES_REQUESTED, and Send the blockers to the maintainer (`sendBlockers`) when Blocked or out of cycles ([BR-F25-28](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md)).
- Passed and Superseded are read-only. A Superseded verification links to the verification of the new commit.

Write the texts in `candidateVerification.en.json` and `candidateVerification.fr.json` with the keys K11's brief names. The tests of K11 in `frontend/devops/e2e/agent-team/candidate-verification/` are the contract: make them pass without changing them, and report a wrong test as blocked (TKT-19). Also follow [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) and [D407](docs/specs/06-decisions/technical/d407-front-end.md). Change no file outside this task.

### <a id="k30"></a>K30: Screen S-F25-35 Repair cycles

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K12](#k12), [K05](#k05), [K20](#k20), [K21](#k21), [K22](#k22) | [K38](#k38) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/agentTeam/repairCycles/RepairCyclesView.vue`
- `frontend/devops/src/views/agentTeam/repairCycles/`
- `frontend/devops/src/locales/agentTeam/repairCycles.en.json`
- `frontend/devops/src/locales/agentTeam/repairCycles.fr.json`

**Done when:** `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts agent-team/repair-cycles` passes against the images of `compose.e2e.yaml`.

**Brief:**

Build [S-F25-35 Repair cycles](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-35-repair-cycles.md) in `frontend/devops/src/views/agentTeam/repairCycles/RepairCyclesView.vue`. It replaces K21's placeholder, and its parts go in `src/views/agentTeam/repairCycles/`.

Follow the page's wireframe, Fields and columns, Actions and States, and the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-35-repair-cycles-*` ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md)). Read with `fetchRepairs` of K20 and use the components of K22.

What the screen shows and does:
- The header: ticket, "Cycle N of 2 used" and the count of blockers.
- One row per repair: cycle, finding with its file and line, role, new commit and result.
- Once two cycles are used and the candidate is rejected again, no third cycle is offered. The blockers for the maintainer are listed with Change the contract, Ask for changes by hand, Take over and Decline the run, each through `decideRepairs` (`change_contract`, `ask_changes`, `take_over`, `decline`), for the maintainer only ([BR-F25-28](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md), [UC-F25-35](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md)).
- Once the maintainer has decided, the screen is read-only.

Write the texts in `repairCycles.en.json` and `repairCycles.fr.json` with the keys K12's brief names. The tests of K12 in `frontend/devops/e2e/agent-team/repair-cycles/` are the contract: make them pass without changing them, and report a wrong test as blocked (TKT-19). Also follow [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md), [E-F25-22](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md) and [D407](docs/specs/06-decisions/technical/d407-front-end.md). Change no file outside this task.

### <a id="k31"></a>K31: Screen S-F25-36 Draft pull request

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K13](#k13), [K05](#k05), [K20](#k20), [K21](#k21), [K22](#k22) | [K38](#k38), [K39](#k39) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/agentTeam/draftPullRequest/DraftPullRequestView.vue`
- `frontend/devops/src/views/agentTeam/draftPullRequest/`
- `frontend/devops/src/locales/agentTeam/draftPullRequest.en.json`
- `frontend/devops/src/locales/agentTeam/draftPullRequest.fr.json`

**Done when:** `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts agent-team/draft-pull-request` passes against the images of `compose.e2e.yaml`.

**Brief:**

Build [S-F25-36 Draft pull request](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-36-draft-pull-request.md) in `frontend/devops/src/views/agentTeam/draftPullRequest/DraftPullRequestView.vue`. It replaces K21's placeholder, and its parts go in `src/views/agentTeam/draftPullRequest/`.

Follow the page's wireframe, Fields and columns, Actions, States and Responsive behaviour, and the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-36-draft-pull-request-*` ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md)). Read with `fetchDraft` of K20 and use the components of K22.

What the maintainer (U47) sees on desktop:
- The header: pull request number, the DRAFT badge, and the head and verified commits shown equal (`CommitId`) ([BR-F25-27](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)).
- The body's sections: issue and problem, changes, acceptance, commands with exit codes and Evidence, the specification screenshots for a FRONTEND ticket only, known limits and how to review ([BR-F25-29](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-29-a-draft-pull-request-carries-its-evidence-and-screenshots.md), [UC-F25-36](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md)).
- GitHub CI, shown apart.
- Open in GitHub, Open the verification and Ask for changes (`askDraftChanges`). There is no merge action ([BR-F25-05](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md)).

What the owner (U13) sees on a phone, as the page's Responsive behaviour says:
- One card with the request's title and status in plain words, and Follow (`followDraft`).
- Offline, the last status read with its date, and Follow waits for the network.

This screen is not desktop-only for U13, so do not show `DesktopOnlyNotice` to the owner. A merged or closed pull request is read-only.

Write the texts in `draftPullRequest.en.json` and `draftPullRequest.fr.json` with the keys K13's brief names. The tests of K13 in `frontend/devops/e2e/agent-team/draft-pull-request/` are the contract: make them pass without changing them, and report a wrong test as blocked (TKT-19). Also follow [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) and [D407](docs/specs/06-decisions/technical/d407-front-end.md). Change no file outside this task. Plan change approved by the person on 2026-12-02 (on-primary): frontend/devops/src/styles/tokens.css defines no --color-on-primary, so the primary buttons of this screen fail axe colour contrast (36 violations in S-F25-36). In DraftActions.vue (.draft-actions__button--primary, line ~66) and OwnerCard.vue (.owner-card__follow, line ~52), and anywhere else in your views, replace var(--color-on-primary) with var(--color-surface), as every other devops screen colours text on a primary background. Do not change tokens.css.

### <a id="k32"></a>K32: Screen S-F25-37 Run resume

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K14](#k14), [K05](#k05), [K20](#k20), [K21](#k21), [K22](#k22) | [K38](#k38) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/agentTeam/runResume/RunResumeView.vue`
- `frontend/devops/src/views/agentTeam/runResume/`
- `frontend/devops/src/locales/agentTeam/runResume.en.json`
- `frontend/devops/src/locales/agentTeam/runResume.fr.json`

**Done when:** `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts agent-team/run-resume` passes against the images of `compose.e2e.yaml`.

**Brief:**

Build [S-F25-37 Run resume](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-37-run-resume.md), the hosting engineer's screen (U48), in `frontend/devops/src/views/agentTeam/runResume/RunResumeView.vue`. It replaces K21's placeholder, and its parts go in `src/views/agentTeam/runResume/`.

Follow the page's wireframe, Fields and columns, Actions, States and Entity states, and the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-37-run-resume-*` and `states/u48-hosting-engineer/s-f25-37-*` ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md)). Read with `fetchRuns` and `fetchCheckpoint` of K20 and use the components of K22.

What the screen shows:
- The counts Active, Queued and Interrupted, and the Repository picker.
- One row per run: run, ticket, state badge (Queued, Active, Interrupted, Finished, Abandoned), cause, last checkpoint, elapsed time and cost.
- The selected run's checkpoint: starting commit, worker branches and commits, integration, draft pull request, repair cycles and maintainer interventions ([E-F25-23](docs/specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md)).

Actions, gated by the roles of the store of K21:
- Rerun from the checkpoint (`rerunRun`) and Move in the queue (`moveRun`): hosting engineer only.
- Open the checkpoint: hosting engineer and maintainer.
- Abandon (`abandonRun`): maintainer.
- An owner sees the runs with no action.

A rerun shows the run resumed at its first unfinished stage, with nothing lost ([BR-F25-30](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), [UC-F25-37](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md)). Finished and Abandoned are read-only. A run that cannot resume names the missing commit or the unreadable checkpoint.

Write the texts in `runResume.en.json` and `runResume.fr.json` with the keys K14's brief names. The tests of K14 in `frontend/devops/e2e/agent-team/run-resume/` are the contract: make them pass without changing them, and report a wrong test as blocked (TKT-19). Also follow [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) and [D407](docs/specs/06-decisions/technical/d407-front-end.md). Change no file outside this task.

### <a id="k33"></a>K33: List S-F25-L19 Work contracts

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K15](#k15), [K05](#k05), [K20](#k20), [K21](#k21), [K22](#k22), [K23](#k23) | [K38](#k38) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/agentTeam/workContracts/WorkContractsListView.vue`
- `frontend/devops/src/views/agentTeam/workContracts/`
- `frontend/devops/src/locales/agentTeam/workContracts.en.json`
- `frontend/devops/src/locales/agentTeam/workContracts.fr.json`

**Done when:** `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts agent-team/work-contracts-list` passes against the images of `compose.e2e.yaml`.

**Brief:**

Build the list [S-F25-L19 Work contracts](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l19-work-contracts.md) in `frontend/devops/src/views/agentTeam/workContracts/WorkContractsListView.vue`. It replaces K21's placeholder, and its parts go in `src/views/agentTeam/workContracts/`.

Build it on the list frame `AgentTeamList` of K23 and the `StateBadge` of K22, reading with `fetchContracts` of K20. Use the page's columns, facets, related-record filters, KPI strip, default chart, saved views, actions (each within the role), hidden fields and Row opens (goes to `agentTeamWorkContract`). Match the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l19-work-contracts-u47-simpleerp-maintainer-{desktop,phone}.html` ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md)) and the [aggregated list view pattern](docs/specs/04-ux/design-system/patterns/aggregated-list-view.md). The rows are [E-F25-19](docs/specs/02-functional/f25-devops-agents/data/e-f25-19-work-contract.md) records.

Write the texts in `workContracts.en.json` and `workContracts.fr.json` with the keys K15's brief names. The tests of K15 in `frontend/devops/e2e/agent-team/work-contracts-list/` are the contract: make them pass without changing them, and report a wrong test as blocked (TKT-19). Also follow [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) and [D407](docs/specs/06-decisions/technical/d407-front-end.md). Change no file outside this task.

### <a id="k34"></a>K34: List S-F25-L20 Agent roles

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K16](#k16), [K05](#k05), [K20](#k20), [K21](#k21), [K22](#k22), [K23](#k23) | [K38](#k38) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/agentTeam/agentRoles/AgentRolesListView.vue`
- `frontend/devops/src/views/agentTeam/agentRoles/`
- `frontend/devops/src/locales/agentTeam/agentRoles.en.json`
- `frontend/devops/src/locales/agentTeam/agentRoles.fr.json`

**Done when:** `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts agent-team/agent-roles-list` passes against the images of `compose.e2e.yaml`.

**Brief:**

Build the list [S-F25-L20 Agent roles](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l20-agent-roles.md) for U47 and U48 in `frontend/devops/src/views/agentTeam/agentRoles/AgentRolesListView.vue`. It replaces K21's placeholder, and its parts go in `src/views/agentTeam/agentRoles/`.

Build it on `AgentTeamList` of K23 and `StateBadge` of K22, reading with `fetchRoles` of K20. Use the page's columns, facets, KPI strip, saved views, actions within each persona's role, hidden fields and Row opens. The Code Reviewer is shown with writes: no ([E-F25-20](docs/specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md), [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)). Match the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l20-agent-roles-{u47-simpleerp-maintainer,u48-hosting-engineer}-{desktop,phone}.html` ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md)) and the [aggregated list view pattern](docs/specs/04-ux/design-system/patterns/aggregated-list-view.md).

Write the texts in `agentRoles.en.json` and `agentRoles.fr.json` with the keys K16's brief names. The tests of K16 in `frontend/devops/e2e/agent-team/agent-roles-list/` are the contract: make them pass without changing them, and report a wrong test as blocked (TKT-19). Also follow [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md), [UC-F25-31](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md) and [D407](docs/specs/06-decisions/technical/d407-front-end.md). Change no file outside this task.

### <a id="k35"></a>K35: List S-F25-L21 Worker handoffs

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K17](#k17), [K05](#k05), [K20](#k20), [K21](#k21), [K22](#k22), [K23](#k23) | [K38](#k38) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/agentTeam/workerHandoffs/WorkerHandoffsListView.vue`
- `frontend/devops/src/views/agentTeam/workerHandoffs/`
- `frontend/devops/src/locales/agentTeam/workerHandoffs.en.json`
- `frontend/devops/src/locales/agentTeam/workerHandoffs.fr.json`

**Done when:** `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts agent-team/worker-handoffs-list` passes against the images of `compose.e2e.yaml`.

**Brief:**

Build the list [S-F25-L21 Worker handoffs](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l21-worker-handoffs.md) in `frontend/devops/src/views/agentTeam/workerHandoffs/WorkerHandoffsListView.vue`. It replaces K21's placeholder, and its parts go in `src/views/agentTeam/workerHandoffs/`.

Build it on `AgentTeamList` of K23 and `StateBadge` of K22, reading with `fetchHandoffs` of K20. Use the page's columns, facets, KPI strip, saved views, actions within the role, hidden fields and Row opens (goes to `agentTeamWorkerHandoff`). The rows are [E-F25-21](docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md) records, and a Refused one counts as the page says ([BR-F25-25](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md)). Match the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l21-worker-handoffs-u47-simpleerp-maintainer-{desktop,phone}.html` ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md)) and the [aggregated list view pattern](docs/specs/04-ux/design-system/patterns/aggregated-list-view.md).

Write the texts in `workerHandoffs.en.json` and `workerHandoffs.fr.json` with the keys K17's brief names. The tests of K17 in `frontend/devops/e2e/agent-team/worker-handoffs-list/` are the contract: make them pass without changing them, and report a wrong test as blocked (TKT-19). Also follow [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md), [UC-F25-32](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md) and [D407](docs/specs/06-decisions/technical/d407-front-end.md). Change no file outside this task.

### <a id="k36"></a>K36: List S-F25-L22 Verifications

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K18](#k18), [K05](#k05), [K20](#k20), [K21](#k21), [K22](#k22), [K23](#k23) | [K38](#k38) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/agentTeam/verifications/VerificationsListView.vue`
- `frontend/devops/src/views/agentTeam/verifications/`
- `frontend/devops/src/locales/agentTeam/verifications.en.json`
- `frontend/devops/src/locales/agentTeam/verifications.fr.json`

**Done when:** `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts agent-team/verifications-list` passes against the images of `compose.e2e.yaml`.

**Brief:**

Build the list [S-F25-L22 Verifications](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l22-verifications.md) in `frontend/devops/src/views/agentTeam/verifications/VerificationsListView.vue`. It replaces K21's placeholder, and its parts go in `src/views/agentTeam/verifications/`.

Build it on `AgentTeamList` of K23, with `StateBadge` and `CommitId` of K22, reading with `fetchVerifications` of K20. Use the page's columns, facets, KPI strip, saved views, actions within the role, hidden fields and Row opens (goes to `agentTeamVerification`). The rows are [E-F25-22](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md) records: a Superseded verification of one commit sits beside the Running verification of the new commit ([BR-F25-27](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md), [UC-F25-34](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)). Match the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l22-verifications-u47-simpleerp-maintainer-{desktop,phone}.html` ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md)) and the [aggregated list view pattern](docs/specs/04-ux/design-system/patterns/aggregated-list-view.md).

Write the texts in `verifications.en.json` and `verifications.fr.json` with the keys K18's brief names. The tests of K18 in `frontend/devops/e2e/agent-team/verifications-list/` are the contract: make them pass without changing them, and report a wrong test as blocked (TKT-19). Also follow [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) and [D407](docs/specs/06-decisions/technical/d407-front-end.md). Change no file outside this task.

### <a id="k37"></a>K37: List S-F25-L23 Run checkpoints

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K19](#k19), [K05](#k05), [K20](#k20), [K21](#k21), [K22](#k22), [K23](#k23) | [K38](#k38) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/agentTeam/runCheckpoints/RunCheckpointsListView.vue`
- `frontend/devops/src/views/agentTeam/runCheckpoints/`
- `frontend/devops/src/locales/agentTeam/runCheckpoints.en.json`
- `frontend/devops/src/locales/agentTeam/runCheckpoints.fr.json`
- `frontend/devops/src/components/shared/DataTable.vue`
- `frontend/devops/src/components/shared/KpiStrip.vue`

**Done when:** `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts agent-team/run-checkpoints-list` passes against the images of `compose.e2e.yaml`.

**Brief:**

Build the list [S-F25-L23 Run checkpoints](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l23-run-checkpoints.md) for U48, U13 and U47 in `frontend/devops/src/views/agentTeam/runCheckpoints/RunCheckpointsListView.vue`. It replaces K21's placeholder, and its parts go in `src/views/agentTeam/runCheckpoints/`.

Build it on `AgentTeamList` of K23 and `StateBadge` of K22, reading with `fetchCheckpoints` of K20. The page sets:
- the columns Run, Repository, Stage, Stop cause, Saved at and State, with the badge Queued, Active, Interrupted, Finished or Abandoned;
- the facets Repository, Stop cause and State;
- the related-record filters (agent run, draft pull request, verification);
- the KPIs count, Needs attention (Interrupted) and New this month;
- the chart count by state;
- the saved views All, Needs attention and Recently changed, with each persona's default as its workspace sets;
- the actions within each role;
- the owner field hidden;
- Row opens going to `agentTeamRunResume`.

The rows are [E-F25-23](docs/specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md) records ([BR-F25-30](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md)). Match the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l23-run-checkpoints-{u48-hosting-engineer,u13-owner,u47-simpleerp-maintainer}-{desktop,phone}.html` ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md)) and the [aggregated list view pattern](docs/specs/04-ux/design-system/patterns/aggregated-list-view.md).

Write the texts in `runCheckpoints.en.json` and `runCheckpoints.fr.json` with the keys K19's brief names. The tests of K19 in `frontend/devops/e2e/agent-team/run-checkpoints-list/` are the contract: make them pass without changing them, and report a wrong test as blocked (TKT-19). Also follow [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) and [D407](docs/specs/06-decisions/technical/d407-front-end.md). Change no file outside this task. Plan change approved by the person on 2026-12-01: K37 also owns the shared frontend/devops/src/components/shared/DataTable.vue (from T1.09). With open-href it adds a header cell whose sr-only text is 'Open', so Playwright counts one column header too many. Name that header with an aria-label and leave it with no text, and put a separator between the cells' text so a row's text does not run together. Keep every other screen that uses DataTable working: run the devops unit tests and the e2e tests of the screens that render it. Plan change approved by the person on 2026-12-02: K37 also owns the shared frontend/devops/src/components/shared/KpiStrip.vue. Its text runs together ('31Run checkpoints7Needs attention'), so the K19 tests that match /(^|\s)31\s+Run checkpoints/ fail. Put whitespace between an item's value and its label and between items, and change nothing else. Keep every other screen that uses the strip working (AgentTeamList, RunsHeader, TriagesListView, AggregatedList): run the devops unit tests and the e2e tests of those screens.

### <a id="k38"></a>K38: READMEs of frontend/devops and frontend

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 4 | [K20](#k20), [K21](#k21), [K22](#k22), [K23](#k23), [K24](#k24), [K25](#k25), [K26](#k26), [K27](#k27), [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32), [K33](#k33), [K34](#k34), [K35](#k35), [K36](#k36), [K37](#k37) | none |

**Files** (only this task may change them in its wave):

- `frontend/devops/README.md`
- `frontend/devops/.graphify/`
- `frontend/README.md`
- `frontend/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder frontend/devops` and `python3 .claude/scripts/docs/readmes.py check --folder frontend` both print nothing.

**Brief:**

Update the README of `frontend/devops` and the README of the folder above it, `frontend/`, for the agent team screens that T1.34 adds (TKT-29). Use the `readme` skill (`.claude/skills/readme/`) and its template, keeping the shape of the root `README.md`: header, status callout, then 📑 Table of contents, 🔭 Overview, 💼 Business logic, ⚙️ How it works (with a Mermaid diagram), 🕸️ Code graph and 📁 Structure, then Usage, Configuration, Testing and Related documentation as they apply.

In `frontend/devops/README.md`, add or extend these parts:
- **Business logic:** the agent team's screens and what they let the maintainer (U47) and the hosting engineer (U48) do, with the rules they show: [BR-F25-22](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md) to [BR-F25-30](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md), [UC-F25-29](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-29-write-the-work-contract-of-a-ticket.md) to [UC-F25-37](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md), and [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md).
- **How it works:** step by step, each step linked to its file:
  - routes and role guard: `src/router/routes.ts`, `src/router/requireRole.ts`;
  - roles store: `src/stores/currentRoles.ts`;
  - client: `src/api/agentTeam/`;
  - screen state and shared components: `src/views/agentTeam/shared/`;
  - the 14 views of `src/views/agentTeam/`;
  - the catalogues of `src/locales/agentTeam/`;
  - the Playwright tests of `e2e/agent-team/` against the images of `compose.e2e.yaml` ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md)).
- **Structure:** the tree of the new folders, one comment per entry.

In `frontend/README.md`, update what it says of `frontend/devops`.

State what is not built yet and where it comes from (TKT-8), such as the service endpoints the screens read (T1.12, T1.15). Redraw both graphs with `python3 .claude/scripts/docs/readmes.py graph --folder frontend/devops` and `--folder frontend`. Also read [DevOps](docs/technical/operations/devops.md) and [Repository layout](docs/technical/architecture/repository-layout.md). Change no file outside this task.

### <a id="k39"></a>K39: Draft pull request screen: primary text on var(--color-surface) instead of the undefined var(--color-on-primary) (plan change asked by the person)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 5 | [K31](#k31), [K13](#k13) | none |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/agentTeam/draftPullRequest/DraftActions.vue`
- `frontend/devops/src/views/agentTeam/draftPullRequest/OwnerCard.vue`

**Done when:** grep -rn 'color-on-primary' frontend/devops/src prints nothing; pnpm --filter ./frontend/devops run lint and typecheck pass; the S-F25-36 Playwright tests (e2e/agent-team/draft-pull-request) pass in light and dark with no accessibility violation.

**Brief:**

Ticket T1.34 (docs/tickets/T1.34/TICKET.md), plan change approved by the person on 2026-12-02: frontend/devops/src/styles/tokens.css defines no --color-on-primary, so the primary buttons of S-F25-36 fail axe colour contrast. In DraftActions.vue (.draft-actions__button--primary, line ~66) and OwnerCard.vue (.owner-card__follow, line ~52), replace var(--color-on-primary) with var(--color-surface), as every other devops screen colours text on a primary background. Change nothing else. Do not change tokens.css or any test.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Vitest tests of the agent-team API client",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/tests/api/agentTeam/agentTeamClient.test.ts",
      "frontend/devops/tests/api/agentTeam/agentTeamActions.test.ts",
      "frontend/devops/tests/api/agentTeam/standInDevops.ts"
    ],
    "brief": "Write the Vitest tests of the typed client that the agent team screens of T1.34 read and act through. It will live in `frontend/devops/src/api/agentTeam/agentTeamClient.ts` (reads), `agentTeamActions.ts` (POST actions) and `agentTeamTypes.ts` (types), built by task K20. Specifications: [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md), the entities [E-F25-19](docs/specs/02-functional/f25-devops-agents/data/e-f25-19-work-contract.md), [E-F25-20](docs/specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md), [E-F25-21](docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md), [E-F25-22](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md) and [E-F25-23](docs/specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md), [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md) and [D407](docs/specs/06-decisions/technical/d407-front-end.md), with the design page [DevOps](docs/technical/operations/devops.md).\n\nThe app `frontend/devops` comes from T1.09 and is laid out like `frontend/backoffice`. Mirror `frontend/backoffice/tests/api/platform/platformClient.test.ts` and its real stand-in server `standInPlatform.ts`, and do not use mocks. `standInDevops.ts` is a small local HTTP server that answers the paths below and records each request's method, path, query and JSON body.\n\nThe API contract is pinned for the whole ticket (the devops service of T1.12 and T1.15 serves it, and this ticket builds no back-end code):\n- Base path: `/v1/agent-team`. JSON is snake_case, named after the entity fields. States are the snake_case of the lifecycle names (`changes_requested`).\n- A list answers `{items, total, page, page_size}` and takes `page`, `page_size` (default 50), `sort`, `view` and one parameter per facet.\n- A detail answers `{item, context}`. `item` is null in the screen's Empty state. `context` carries `run`, `ticket` `{number, title}`, `cost_so_far` `{amount, currency}` and what the Empty state names.\n- Reads: GET `contracts`, `contracts/{contract_id}`, `contracts?state=proposed`, `roles`, `runs?repository=`, `runs/{run_id}/checkpoint`, `runs/{run_id}/workers`, `runs/{run_id}/integration`, `runs/{run_id}/repairs`, `runs/{run_id}/draft`, `handoffs`, `handoffs/{handoff_id}`, `verifications`, `verifications/{verification_id}`, `checkpoints`.\n- Actions, each a POST answering the updated `{item, context}`:\n  - `contracts/{id}/approve` `{version}`, `contracts/{id}/revise` `{comment}`, `contracts/{id}/refuse` `{comment}`, `contracts/{id}/stop`;\n  - `runs/{run_id}/stop`, `runs/{run_id}/workers/{role}/stop`, `runs/{run_id}/rerun`, `runs/{run_id}/abandon`, `runs/{run_id}/move` `{position}`;\n  - `handoffs/{id}/clear-blocker` `{decision}`;\n  - `verifications/{id}/repair`, `verifications/{id}/send-blockers`;\n  - `runs/{run_id}/repairs/decision` `{decision: change_contract|ask_changes|take_over|decline, comment}`;\n  - `runs/{run_id}/draft/ask-changes` `{comment}`, `runs/{run_id}/draft/follow`.\n- A refusal is problem+json with `code` and `values`. The client throws it as `ApiProblemError` through `toApiError` of `@simpleerp/api-client`.\n\nTest these behaviours:\n- every read calls its path with its query, and a list passes the page, sort, view and facet parameters;\n- every action posts its body;\n- a refusal becomes an `ApiProblemError` with its code and values, and never carries the raw body;\n- a network failure is reported as such;\n- the full 40-character commit identifiers come back unchanged (BR-F25-27, [br-f25-27](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)).\n\nFunctions are named after the reads and actions: `fetchContract`, `fetchContracts`, `fetchApprovals`, `fetchRoles`, `fetchRuns`, `fetchCheckpoint`, `fetchWorkers`, `fetchIntegration`, `fetchRepairs`, `fetchDraft`, `fetchHandoff`, `fetchHandoffs`, `fetchVerification`, `fetchVerifications`, `fetchCheckpoints`; `approveContract`, `reviseContract`, `refuseContract`, `stopContractRun`, `stopRun`, `stopWorker`, `rerunRun`, `abandonRun`, `moveRun`, `clearBlocker`, `sendToRepair`, `sendBlockers`, `decideRepairs`, `askDraftChanges`, `followDraft`. Each takes a `baseUrl` option the way the app's client does. Change no file outside this task.",
    "done_when": "`pnpm --filter ./frontend/devops exec eslint tests/api/agentTeam` passes, and the files hold one `describe` per module with a test for every read, every action, a refusal and a network failure (they fail until K20 lands).",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Vitest tests of the agent-team routes, navigation, role guard and catalogues",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/tests/router/agentTeamRoutes.spec.ts",
      "frontend/devops/tests/router/requireRole.spec.ts",
      "frontend/devops/tests/navigation/agentTeamItems.spec.ts",
      "frontend/devops/tests/stores/currentRoles/currentRoles.spec.ts",
      "frontend/devops/tests/locales/agentTeamCatalogs.spec.ts"
    ],
    "brief": "Write the Vitest tests of the wiring that task K21 builds for the 14 screens of T1.34 in `frontend/devops`. The app comes from T1.09 and is laid out like `frontend/backoffice`. Follow its tests in `frontend/backoffice/tests/` and the helpers there (`mountApp.ts`). Specifications: [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) and the screens' entry points and personas: [S-F25-29](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-29-work-contract.md) to [S-F25-37](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-37-run-resume.md), and [S-F25-L19](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l19-work-contracts.md) to [S-F25-L23](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l23-run-checkpoints.md). The run resume screen is the hosting engineer's ([UC-F25-37](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md)). Also see [D407](docs/specs/06-decisions/technical/d407-front-end.md).\n\nRoutes are pinned as name, path, then view in `src/views/agentTeam/`:\n- S-F25-29: `agentTeamWorkContract`, `/agent-team/contracts/:contractId`, WorkContractView.vue\n- S-F25-30: `agentTeamContractApproval`, `/agent-team/approvals`, ContractApprovalView.vue\n- S-F25-31: `agentTeamWorkers`, `/agent-team/runs/:runId/workers`, AgentWorkersView.vue\n- S-F25-32: `agentTeamWorkerHandoff`, `/agent-team/handoffs/:handoffId`, WorkerHandoffView.vue\n- S-F25-33: `agentTeamIntegration`, `/agent-team/runs/:runId/integration`, IntegrationView.vue\n- S-F25-34: `agentTeamVerification`, `/agent-team/verifications/:verificationId`, CandidateVerificationView.vue\n- S-F25-35: `agentTeamRepairCycles`, `/agent-team/runs/:runId/repairs`, RepairCyclesView.vue\n- S-F25-36: `agentTeamDraftPullRequest`, `/agent-team/runs/:runId/draft`, DraftPullRequestView.vue\n- S-F25-37: `agentTeamRunResume`, `/agent-team/runs`, RunResumeView.vue\n- L19: `agentTeamWorkContracts`, `/agent-team/work-contracts`, WorkContractsListView.vue\n- L20: `agentTeamAgentRoles`, `/agent-team/agent-roles`, AgentRolesListView.vue\n- L21: `agentTeamWorkerHandoffs`, `/agent-team/worker-handoffs`, WorkerHandoffsListView.vue\n- L22: `agentTeamVerifications`, `/agent-team/verifications`, VerificationsListView.vue\n- L23: `agentTeamRunCheckpoints`, `/agent-team/run-checkpoints`, RunCheckpointsListView.vue\n\nEach route has meta `titleKey` `agentTeam.navigation.<screenKey>` and meta `roles`:\n- `maintainer` for S-F25-29, 30, 32, 33, 34, 35, L19, L21 and L22;\n- `maintainer` and `hosting_engineer` for S-F25-31 and L20;\n- `maintainer` and `owner` for S-F25-36;\n- `hosting_engineer`, `maintainer` and `owner` for S-F25-37 and L23.\n\nThe guard `src/router/requireRole.ts` reads the roles from the Pinia store `src/stores/currentRoles.ts`. The store loads them once from `GET /v1/me` → `{roles: [...]}` through `src/api/session/fetchCurrentRoles.ts`. The guard redirects a user without a listed role to the route `home` and loads no data.\n\nThe navigation adds sidebar entries to `src/navigation/items.ts`, labelled `agentTeam.navigation.<key>` and shown only to the roles above: run resume, contract approval and the five lists.\n\n`src/locales/agentTeam/index.ts` merges every `<key>.en.json` and `<key>.fr.json` of its folder under `agentTeam.<key>`, and the app's i18n factory adds them to its catalogues.\n\nTest:\n- each route resolves to its name, path and view;\n- the guard lets each allowed role in and turns each other role away;\n- the store calls `/v1/me` once;\n- the sidebar shows the entries per role;\n- a file `x.en.json` placed in the folder shows under `agentTeam.x`, and English and French hold the same keys.\n\nChange no file outside this task.",
    "done_when": "`pnpm --filter ./frontend/devops exec eslint tests/router tests/navigation tests/stores/currentRoles.spec.ts tests/locales/agentTeamCatalogs.spec.ts` passes, and every route, role rule and the catalogue merge has its own test (they fail until K21 lands).",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Vitest tests of the shared agent-team screen components",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/tests/views/agentTeam/shared/CommitId.spec.ts",
      "frontend/devops/tests/views/agentTeam/shared/StateBadge.spec.ts",
      "frontend/devops/tests/views/agentTeam/shared/DesktopOnlyNotice.spec.ts",
      "frontend/devops/tests/views/agentTeam/shared/OfflineNotice.spec.ts",
      "frontend/devops/tests/views/agentTeam/shared/LoadingPlaceholder.spec.ts",
      "frontend/devops/tests/views/agentTeam/shared/useScreenState.spec.ts"
    ],
    "brief": "Write the Vitest tests (with `@vue/test-utils`, as `frontend/backoffice/tests/shell/*.spec.ts` do) of the components shared by the nine agent-team screens of T1.34. Task K22 builds them in `frontend/devops/src/views/agentTeam/shared/`. Their behaviour comes from the screen pages [S-F25-29](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-29-work-contract.md) to [S-F25-37](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-37-run-resume.md). Read their States, Responsive behaviour and Accessibility sections, and the mock-ups in `docs/specs/04-ux/mockups/src/f25-devops-agents/states/` ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md), [D407](docs/specs/06-decisions/technical/d407-front-end.md)).\n\nComponents and what to test:\n- `CommitId.vue` (prop `commit`, a full 40-character identifier): shows the first 7 characters, gives the full identifier to screen readers and in its title, and its Copy full button copies the full identifier to the clipboard. [S-F25-34](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-34-candidate-verification.md) \"Copy full\", [BR-F25-27](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md).\n- `StateBadge.vue` (props `label`, `tone`): the state's name is always written as text, never shown by colour alone.\n- `DesktopOnlyNotice.vue`: below 768 px it shows `agentTeam.shared.desktopOnly` (\"Continue on a larger screen\", as the phone mock-ups write it) and hides the slot. From 768 px up it shows the slot.\n- `OfflineNotice.vue`: while `navigator.onLine` is false it shows `agentTeam.shared.offline` (\"Not available offline\" with \"A back-office screen on live, shared data. The app shows that it is offline and reloads the screen when the network is back.\"). On the `online` event it calls its `reload` prop. It takes precedence over the desktop-only notice.\n- `LoadingPlaceholder.vue`: the headings and table rows as placeholders, marked `aria-busy`.\n- `useScreenState.ts` (`useScreenState(load, isReadOnly)`): returns `state` (`loading`, `normal`, `empty` when `item` is null, `readOnly`, `error`, `offline`), `item`, `context` and `reload`. It goes to `error` on a thrown `ApiProblemError` and puts the refusal in the app's error store (D122), and it reloads when the network comes back.\n\nTexts are read through the keys of `frontend/devops/src/locales/agentTeam/shared.en.json` and `shared.fr.json`. Change no file outside this task.",
    "done_when": "`pnpm --filter ./frontend/devops exec eslint tests/views/agentTeam/shared` passes, with one test file per component and a test per behaviour listed (they fail until K22 lands).",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Vitest tests of the shared agent-team list frame",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/tests/views/agentTeam/shared/list/AgentTeamList.spec.ts",
      "frontend/devops/tests/views/agentTeam/shared/list/useAgentTeamList.spec.ts"
    ],
    "brief": "Write the Vitest tests of the aggregated list frame that the five lists of T1.34 share. Task K23 builds it as `frontend/devops/src/views/agentTeam/shared/list/AgentTeamList.vue` and `useAgentTeamList.ts`. The behaviour comes from the list pages [S-F25-L19](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l19-work-contracts.md), [S-F25-L20](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l20-agent-roles.md), [S-F25-L21](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l21-worker-handoffs.md), [S-F25-L22](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l22-verifications.md) and [S-F25-L23](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l23-run-checkpoints.md), the [list view template](docs/specs/_templates/list-view.md) and the [aggregated list view pattern](docs/specs/04-ux/design-system/patterns/aggregated-list-view.md), with [D407](docs/specs/06-decisions/technical/d407-front-end.md).\n\nThe frame takes props `columns` (label key, field, sortable), `facets`, `kpis`, `savedViews` and `actions` (each with the roles that may use it), plus a `load(query)` returning `{items, total, page, page_size}`. Rows and cells render through slots, so each list draws its own state badges.\n\nTest the list states the pages list:\n- Loading: KPI strip, facets and table as placeholders.\n- Listed: the first 50 rows of the saved view, the KPI strip, the facet counts, and the line \"n of N results\".\n- Filtered: one chip per filter, each with its remove button, and the result count announced.\n- No result: \"Nothing matches these filters\" with Clear filters.\n- Empty: the create action only when allowed.\n- Selected: the bulk bar offers only the actions allowed on every selected row.\n- Error: the query failed, with Retry.\n\nAlso test that:\n- sorting a sortable column reloads with `sort`, and choosing a saved view reloads with `view`;\n- Open › on a row emits `open` with the row;\n- the KPI strip, the facet panel, the toolbar and the table are named landmarks;\n- below 768 px the facet panel is a drawer that returns the focus to its button;\n- the footnote \"Counts, totals, facets and the chart use only the records you may see.\" is shown.\n\nIf T1.09 already built a list pattern in `frontend/devops` or `@simpleerp/ui`, test the frame as a thin wrapper over it. Texts come from `frontend/devops/src/locales/agentTeam/list.en.json` and `list.fr.json`. Change no file outside this task.",
    "done_when": "`pnpm --filter ./frontend/devops exec eslint tests/views/agentTeam/shared/list` passes, with a test per list state and behaviour listed (they fail until K23 lands).",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Playwright helpers shared by the agent-team screen tests",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/agent-team/support/agentTeam.ts",
      "frontend/devops/e2e/agent-team/support/texts.ts"
    ],
    "brief": "Write the Playwright helpers that the 14 screen tests of T1.34 (tasks K06 to K19, written at the same time) import. Keep exactly these signatures, which those tasks rely on. The tests run against the real front-end image of `compose.e2e.yaml` ([Repository layout](docs/technical/architecture/repository-layout.md), [D120](docs/specs/06-decisions/ux/d120-png-mockups.md)). The data of the devops service is served at the browser with `page.route`, as `frontend/backoffice/e2e/errors/refused-call.e2e.ts` reroutes its calls, because this ticket builds no back-end code ([DevOps](docs/technical/operations/devops.md), [E-F25-19](docs/specs/02-functional/f25-devops-agents/data/e-f25-19-work-contract.md) to [E-F25-23](docs/specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md)).\n\n`agentTeam.ts` exports:\n- `type Persona = 'U47' | 'U48' | 'U13'`\n- `asPersona(page: Page, persona: Persona): Promise<void>`: serves `GET **/v1/me` with `{roles: ['maintainer']}` for U47, `['hosting_engineer']` for U48 and `['owner']` for U13.\n- `serve(page: Page, path: string, body: unknown, options?: { method?: 'GET' | 'POST'; status?: number }): Promise<void>`: answers JSON for `**/v1/agent-team/<path>`. The query is ignored unless `path` holds one, in which case it must match.\n- `hold(page: Page, path: string): Promise<(body: unknown) => Promise<void>>`: keeps a GET pending until the returned release is called, so the loading state can be seen.\n- `refuse(page: Page, path: string, code: string, values?: Record<string, string>, options?: { method?: 'GET' | 'POST'; status?: number }): Promise<void>`: answers `application/problem+json` with `code` and `values` (status 409 by default).\n- `record(page: Page, path: string, method?: 'GET' | 'POST'): Promise<unknown[]>`: returns an array that fills with the JSON body of each matching request (POST by default) and answers it with the last served body.\n- `PHONE = { width: 390, height: 844 } as const`.\n\n`texts.ts` exports:\n- `type Texts = Record<string, unknown>`\n- `screenTexts(screenKey: string): Texts`: reads `frontend/devops/src/locales/agentTeam/<screenKey>.<lang>.json` with `fs`.\n- `sharedTexts(): Texts` (`shared.<lang>.json`) and `listTexts(): Texts` (`list.<lang>.json`).\n- `text(texts: Texts, path: string, values?: Record<string, string>): string`: walks a dotted path, replaces `{name}` placeholders, and throws when the text is missing.\n\nThe language is `fr` when `test.info().project.use.locale` starts with `fr`, else `en`, as in `refused-call.e2e.ts`. These files hold no test. Change no file outside this task.",
    "done_when": "`pnpm --filter ./frontend/devops exec eslint e2e/agent-team/support` passes and both files export exactly the signatures above.",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "Playwright tests of S-F25-29 Work contract",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/agent-team/work-contract/work-contract.e2e.ts",
      "frontend/devops/e2e/agent-team/work-contract/work-contract.data.ts"
    ],
    "brief": "Write the Playwright tests of [S-F25-29 Work contract](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-29-work-contract.md) for persona U47, with the records in `work-contract.data.ts`. Records are shaped as [E-F25-19](docs/specs/02-functional/f25-devops-agents/data/e-f25-19-work-contract.md) in snake_case: `ticket {number, title}`, `study_note_url`, `starting_commit` (40 hex), `acceptance_criteria [{number, text, check}]`, `shared_contracts`, `file_ownership [{role, paths, tasks, depends_on}]`, `required_checks`, `handoff_evidence`, `gaps_and_overlaps [{kind: 'gap'|'overlap', criterion?, path?, roles?}]`, `version`, `state`. They are served as `{item, context}` by `GET contracts/{contract_id}`. `item` is null for Empty, and `context` then carries the run's `progress` and `cost_so_far`.\n\nThe route is `/agent-team/contracts/:contractId`. Use `test` and `expect` of `frontend/devops/e2e/fixtures/test.ts` (accessibility checked on every page) and the helpers of K05: `asPersona`, `serve`, `hold`, `refuse`, `record`, `PHONE`, `screenTexts('workContract')`, `sharedTexts`, `text`. Assert texts by keys `agentTeam.workContract.*`, never as written strings. Keys are the camelCase of the English label: `title`, `states.empty`, `states.error`, `actions.openTheStudyNote`, `actions.askForARevision`, `actions.approveTheContract`, `actions.stopTheRun`, `fields.*`, `badges.draft|proposed|approved|refused|closed|abandoned`, `flags.gap`, `flags.overlap`.\n\nOne test per state, named as a sentence and matching its mock-up:\n- Normal: [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) step 1. Criteria with their checks, shared contracts, roles with their files and tasks, required checks and evidence.\n- Empty: `states/s-f25-29-work-contract-empty-desktop.html`.\n- Loading: `...-loading-desktop.html`, using `hold`.\n- Error: the D122 alert, plus the Architect's reason when the contract cannot be written.\n- Read-only: `...-read-only-desktop.html`. No action is offered.\n- Offline: `...-offline-phone.html` at `PHONE`, using `page.context().setOffline`. The screen reloads when the network is back.\n- One test per entity state in `docs/specs/04-ux/mockups/src/f25-devops-agents/states/u47-simpleerp-maintainer/s-f25-29-work-contract-e-f25-19-work-contract-{draft,proposed,approved,refused,closed,abandoned}-desktop.html`, each with its badge, its actions as the page's Entity states table says, and Refused, Closed and Abandoned read-only.\n- At `PHONE` the screen asks to continue on a larger screen.\n\nAcceptance tests:\n- Criterion 4 ([BR-F25-22](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md), [UC-F25-29](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-29-write-the-work-contract-of-a-ticket.md)): a file owned by two roles is flagged with the file and both roles.\n- A criterion without a check is flagged as a gap.\n- Ask for a revision posts `contracts/{id}/revise` with the comment.\n- Stop the run posts `contracts/{id}/stop`.\n- Approve the contract opens `/agent-team/approvals`.\n\nAlso read [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md). Change no file outside this task.",
    "done_when": "`pnpm --filter ./frontend/devops exec eslint e2e/agent-team/work-contract` passes and the file holds one test per state, per entity state and per acceptance check listed (they run once K24 lands, against the images of `compose.e2e.yaml`).",
    "wave": 1
  },
  {
    "id": "K07",
    "title": "Playwright tests of S-F25-30 Contract approval",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/agent-team/contract-approval/contract-approval.e2e.ts",
      "frontend/devops/e2e/agent-team/contract-approval/contract-approval.data.ts"
    ],
    "brief": "Write the Playwright tests of [S-F25-30 Contract approval](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-30-contract-approval.md) for persona U47, with the records in `contract-approval.data.ts`. Records are shaped as [E-F25-19](docs/specs/02-functional/f25-devops-agents/data/e-f25-19-work-contract.md) in snake_case (`ticket`, `version`, `starting_commit`, `file_ownership`, `gaps_and_overlaps`, `tasks`, `required_checks`, `handoff_evidence`, `changes_since_last_version`, `cost_so_far {amount, currency}`, `state`). They are served by `GET contracts?state=proposed` as `{items, total, page, page_size}`.\n\nThe route is `/agent-team/approvals`. Use `test` and `expect` of `frontend/devops/e2e/fixtures/test.ts` and the helpers of K05 (`asPersona`, `serve`, `hold`, `refuse`, `record`, `PHONE`, `screenTexts('contractApproval')`, `sharedTexts`, `text`). Assert texts by keys `agentTeam.contractApproval.*` (camelCase of the English labels: `actions.approveVersion` with `{version}`, `actions.askForARevision`, `actions.refuseAndStopTheRun`, `actions.openTheContract`, `columns.*`, `fields.comment`, `states.empty`, `states.error`).\n\nOne test per state, named as a sentence:\n- Normal: [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) step 2. The waiting contracts and the selected one with its criteria, order, checks, evidence and changes since the last version.\n- Empty: `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-30-contract-approval-empty-desktop.html`.\n- Loading: `...-loading-desktop.html`.\n- Error: D122.\n- Read-only: `...-read-only-desktop.html`.\n- Offline: `...-offline-phone.html` at `PHONE`.\n- At `PHONE` the screen asks to continue on a larger screen.\n\nAcceptance tests:\n- Criterion 5 ([BR-F25-23](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-23-no-worker-starts-before-the-contract-is-approved.md), [UC-F25-30](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-30-approve-the-work-contract.md), flow error E1): approving a contract with an overlap, refused by `refuse(page, 'contracts/<id>/approve', ...)`, shows the refusal and the overlap with its file and both roles ([BR-F25-22](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md)).\n- Approve posts `{version}` of the shown version.\n- Ask for a revision and Refuse and stop the run post the comment, and both refuse an empty comment before posting.\n- A user who is not a maintainer (U48) is not let in.\n\nChange no file outside this task.",
    "done_when": "`pnpm --filter ./frontend/devops exec eslint e2e/agent-team/contract-approval` passes and the file holds one test per state and acceptance check listed (they run once K25 lands).",
    "wave": 1
  },
  {
    "id": "K08",
    "title": "Playwright tests of S-F25-31 Agent workers",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/agent-team/agent-workers/agent-workers.e2e.ts",
      "frontend/devops/e2e/agent-team/agent-workers/agent-workers.data.ts"
    ],
    "brief": "Write the Playwright tests of [S-F25-31 Agent workers](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-31-agent-workers.md) for personas U47 and U48. Records go in `agent-workers.data.ts`: workers built from [E-F25-20](docs/specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md) (`role {name, tools, writes, max_turns, time_limit_min, budget, state}`) with `branch`, `worktree`, `task`, `turns`, `cost`, `worker_state` and `blockers`. They are served by `GET runs/{run_id}/workers` as `{item: {run, ticket, starting_commit, contract {version, state}, workers, run_budget, time}, context}`, with `item` null for Empty.\n\nThe route is `/agent-team/runs/:runId/workers`. Use `frontend/devops/e2e/fixtures/test.ts` and the helpers of K05 (`asPersona`, `serve`, `hold`, `refuse`, `record`, `PHONE`, `screenTexts('agentWorkers')`, `sharedTexts`, `text`). Assert texts by keys `agentTeam.agentWorkers.*` (`actions.stopThisWorker`, `actions.stopTheRun`, `actions.open`, `actions.openTheRole`, `columns.*`, `badges.active|suspended|retired`, `states.*`).\n\nOne test per state, named as a sentence:\n- Normal: [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) step 3.\n- Empty: `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-31-agent-workers-empty-desktop.html`.\n- Loading: `...-loading-desktop.html`.\n- Error: D122. A stopped worker shows its blocker and its last check with the exit code.\n- Read-only: `...-read-only-desktop.html`.\n- Offline: `...-offline-phone.html` at `PHONE`.\n- One test per role state Active, Suspended and Retired, for U47 and for U48, from `states/u47-simpleerp-maintainer/` and `states/u48-hosting-engineer/` `s-f25-31-agent-workers-e-f25-20-agent-role-{active,suspended,retired}-desktop.html`.\n- At `PHONE` the screen asks to continue on a larger screen.\n\nAcceptance tests:\n- Criterion 6 ([BR-F25-24](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md), [UC-F25-31](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md)): an approved contract with three roles shows three workers, each with its own worktree and branch, all from the one starting commit shown in the header.\n- A refused write to a file of another role shows as a blocker with Open ([BR-F25-22](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md)).\n- Stop this worker posts `runs/{run_id}/workers/{role}/stop`.\n- Stop the run posts `runs/{run_id}/stop`, for both personas.\n- Open the role goes to `/agent-team/agent-roles`.\n\nChange no file outside this task.",
    "done_when": "`pnpm --filter ./frontend/devops exec eslint e2e/agent-team/agent-workers` passes and the file holds one test per state, role state and persona, and acceptance check listed (they run once K26 lands).",
    "wave": 1
  },
  {
    "id": "K09",
    "title": "Playwright tests of S-F25-32 Worker handoff",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/agent-team/worker-handoff/worker-handoff.e2e.ts",
      "frontend/devops/e2e/agent-team/worker-handoff/worker-handoff.data.ts"
    ],
    "brief": "Write the Playwright tests of [S-F25-32 Worker handoff](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-32-worker-handoff.md) for persona U47. Records go in `worker-handoff.data.ts`, shaped as [E-F25-21](docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md) in snake_case: `contract {id, version}`, `role`, `worktree`, `branch`, `branch_url`, `starting_commit`, `commits [{id, message}]`, `branch_commits`, `changed_files`, `checks [{name, command, exit_code, matches_recorded_run}]`, `blockers`, `reason`, `handed_over_at`, `state`. They are served by `GET handoffs/{handoff_id}` as `{item, context}`, with `item` null and `context.turns` and `context.cost_so_far` for Empty.\n\nThe route is `/agent-team/handoffs/:handoffId`. Use `frontend/devops/e2e/fixtures/test.ts` and the helpers of K05 (`asPersona`, `serve`, `hold`, `refuse`, `record`, `PHONE`, `screenTexts('workerHandoff')`, `sharedTexts`, `text`). Assert texts by keys `agentTeam.workerHandoff.*` (`actions.openTheBranch`, `actions.openTheContract`, `actions.clearTheBlocker`, `actions.stopTheRun`, `fields.*`, `badges.submitted|accepted|refused|blocked|integrated|abandoned`).\n\nOne test per state, named as a sentence:\n- Normal: [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) step 4.\n- Empty: `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-32-worker-handoff-empty-desktop.html`.\n- Loading: `...-loading-desktop.html`.\n- Error: D122.\n- Read-only: `...-read-only-desktop.html` (Accepted or Integrated, nothing editable).\n- Offline: `...-offline-phone.html` at `PHONE`.\n- One test per entity state in `states/u47-simpleerp-maintainer/s-f25-32-worker-handoff-e-f25-21-worker-handoff-{submitted,accepted,refused,blocked,integrated,abandoned}-desktop.html`.\n- At `PHONE` the screen asks to continue on a larger screen.\n\nAcceptance tests:\n- Criterion 7 ([BR-F25-25](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md), [UC-F25-32](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md)): a Refused handoff listing 2 commits while its branch holds 3 after the starting commit names the missing commit in its reason.\n- A changed file of another role is named ([BR-F25-22](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md)).\n- Clear the blocker posts `handoffs/{id}/clear-blocker` with the decision, and only on a Blocked handoff.\n- Stop the run posts `runs/{run}/stop`.\n- Open the contract goes to `/agent-team/contracts/<id>`.\n\nChange no file outside this task.",
    "done_when": "`pnpm --filter ./frontend/devops exec eslint e2e/agent-team/worker-handoff` passes and the file holds one test per state, entity state and acceptance check listed (they run once K27 lands).",
    "wave": 1
  },
  {
    "id": "K10",
    "title": "Playwright tests of S-F25-33 Integration",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/agent-team/integration/integration.e2e.ts",
      "frontend/devops/e2e/agent-team/integration/integration.data.ts"
    ],
    "brief": "Write the Playwright tests of [S-F25-33 Integration](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-33-integration.md) for persona U47. Records go in `integration.data.ts`: `{run, ticket, branch, branch_url, starting_commit, state, picks [{order, role, commit, message, result: 'applied'|'conflict_aborted'|'waiting'}], conflict {files, roles, commits, sent_to_architect_at, contract_version_waiting} or null, candidate_commit or null, checks [{command, exit_code}], verification_id or null}`, in snake_case, after [E-F25-21](docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md). They are served by `GET runs/{run_id}/integration` as `{item, context}`, with `item` null and `context.roles_waiting` for Empty.\n\nThe route is `/agent-team/runs/:runId/integration`. Use `frontend/devops/e2e/fixtures/test.ts` and the helpers of K05 (`asPersona`, `serve`, `hold`, `refuse`, `record`, `PHONE`, `screenTexts('integration')`, `sharedTexts`, `text`). Assert texts by keys `agentTeam.integration.*` (`actions.openTheContract`, `actions.openTheBranch`, `actions.stopTheRun`, `actions.openTheVerification`, `results.applied|conflictAborted|waiting`, `columns.*`, `states.*`).\n\nOne test per state, named as a sentence:\n- Normal: [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) step 5.\n- Empty: `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-33-integration-empty-desktop.html`, waiting for handoffs, with the roles whose handoff is not Accepted.\n- Loading: `...-loading-desktop.html`.\n- Error: D122.\n- Read-only: `...-read-only-desktop.html`.\n- Offline: `...-offline-phone.html` at `PHONE`.\n- At `PHONE` the screen asks to continue on a larger screen.\n\nAcceptance tests:\n- Criterion 8 ([BR-F25-26](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-26-a-conflict-goes-back-to-the-architect-never-guessed.md), [UC-F25-33](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-33-integrate-the-workers-commits.md)): a conflicting pick shows \"conflict, aborted\", its files, both roles and commits, the time it was sent to the Architect and the contract version that waits for approval. The screen offers no action that edits or resolves the conflict.\n- Open the contract goes to `/agent-team/approvals`.\n- Open the verification appears only once a verification is recorded and goes to `/agent-team/verifications/<id>`.\n- Stop the run posts `runs/{run}/stop`.\n\nAlso read [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md). Change no file outside this task.",
    "done_when": "`pnpm --filter ./frontend/devops exec eslint e2e/agent-team/integration` passes and the file holds one test per state and acceptance check listed (they run once K28 lands).",
    "wave": 1
  },
  {
    "id": "K11",
    "title": "Playwright tests of S-F25-34 Candidate verification",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/agent-team/candidate-verification/candidate-verification.e2e.ts",
      "frontend/devops/e2e/agent-team/candidate-verification/candidate-verification.data.ts"
    ],
    "brief": "Write the Playwright tests of [S-F25-34 Candidate verification](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-34-candidate-verification.md) for persona U47. Records go in `candidate-verification.data.ts`, shaped as [E-F25-22](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md) in snake_case: `ticket {number, title}`, `candidate_commit` (40 hex), `cycle`, `checks [{name, command, exit_code, evidence {label, url}, result}]`, `signals`, `verdict` (`PASS` or `CHANGES_REQUESTED`), `findings [{file, line, consequence, correction}]`, `started_at`, `state`, `superseded_by` `{verification_id, candidate_commit}` or null. They are served by `GET verifications/{verification_id}` as `{item, context}`, with `item` null for Empty.\n\nThe route is `/agent-team/verifications/:verificationId`. Use `frontend/devops/e2e/fixtures/test.ts` and the helpers of K05 (`asPersona`, `serve`, `hold`, `refuse`, `record`, `PHONE`, `screenTexts('candidateVerification')`, `sharedTexts`, `text`). Assert texts by keys `agentTeam.candidateVerification.*` (`actions.openEvidence`, `actions.sendToRepair`, `actions.sendTheBlockersToTheMaintainer`, `badges.running|checked|changesRequested|blocked|passed|superseded`, `fields.*`) and `agentTeam.shared.copyFull`.\n\nOne test per state, named as a sentence:\n- Normal: [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) step 6.\n- Empty: `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-34-candidate-verification-empty-desktop.html`.\n- Loading: `...-loading-desktop.html`.\n- Error: D122. A Blocked check names what could not run and why.\n- Read-only: `...-read-only-desktop.html`.\n- Offline: `...-offline-phone.html` at `PHONE`.\n- One test per entity state in `states/u47-simpleerp-maintainer/s-f25-34-candidate-verification-e-f25-22-verification-{running,checked,changes-requested,blocked,passed,superseded}-desktop.html`.\n- At `PHONE` the screen asks to continue on a larger screen.\n\nAcceptance tests:\n- Criterion 2 ([BR-F25-27](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md), [UC-F25-34](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)): a Passed verification names its exact commit. The verdict line reads PASS for that commit, the shortened identifier is shown, the full 40 characters are in the accessible name, and Copy full puts them on the clipboard (grant `clipboard-read`).\n- Criterion 9: a Superseded verification is read-only, offers no action, and links to the verification of the new commit.\n- Send to repair appears only after CHANGES_REQUESTED and posts `verifications/{id}/repair`.\n- Send the blockers to the maintainer appears when Blocked or out of cycles and posts `send-blockers`.\n- Open evidence shows the raw output.\n\nChange no file outside this task.",
    "done_when": "`pnpm --filter ./frontend/devops exec eslint e2e/agent-team/candidate-verification` passes and the file holds one test per state, entity state and acceptance check listed (they run once K29 lands).",
    "wave": 1
  },
  {
    "id": "K12",
    "title": "Playwright tests of S-F25-35 Repair cycles",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/agent-team/repair-cycles/repair-cycles.e2e.ts",
      "frontend/devops/e2e/agent-team/repair-cycles/repair-cycles.data.ts"
    ],
    "brief": "Write the Playwright tests of [S-F25-35 Repair cycles](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-35-repair-cycles.md) for persona U47. Records go in `repair-cycles.data.ts`: `{ticket, cycles_used, cycles_max: 2, repairs [{cycle, finding {file, line, text}, role, new_commit, result}], blockers [text], decision or null}`, in snake_case, after [E-F25-22](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md). They are served by `GET runs/{run_id}/repairs` as `{item, context}`, with `item` null for Empty.\n\nThe route is `/agent-team/runs/:runId/repairs`. Use `frontend/devops/e2e/fixtures/test.ts` and the helpers of K05 (`asPersona`, `serve`, `hold`, `refuse`, `record`, `PHONE`, `screenTexts('repairCycles')`, `sharedTexts`, `text`). Assert texts by keys `agentTeam.repairCycles.*` (`actions.changeTheContract`, `actions.askForChangesByHand`, `actions.takeOver`, `actions.declineTheRun`, `fields.cycleOf` with `{used}` and `{max}`, `columns.*`, `states.*`).\n\nOne test per state, named as a sentence:\n- Normal: [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) step 7.\n- Empty: `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-35-repair-cycles-empty-desktop.html`.\n- Loading: `...-loading-desktop.html`.\n- Error: D122. A refused handoff shows the weakened test and the finding kept open.\n- Read-only: `...-read-only-desktop.html` (the maintainer has decided, no action offered).\n- Offline: `...-offline-phone.html` at `PHONE`.\n- At `PHONE` the screen asks to continue on a larger screen.\n\nAcceptance tests:\n- Criterion 10 ([BR-F25-28](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md), [UC-F25-35](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md)): with two cycles used and a further rejection, the header reads 2 of 2 used, no third cycle is offered, and the blockers for the maintainer are listed with the four decisions.\n- Each decision posts `runs/{run}/repairs/decision` with `change_contract`, `ask_changes`, `take_over` or `decline`.\n- Change the contract goes to the contract approval.\n\nChange no file outside this task.",
    "done_when": "`pnpm --filter ./frontend/devops exec eslint e2e/agent-team/repair-cycles` passes and the file holds one test per state and acceptance check listed (they run once K30 lands).",
    "wave": 1
  },
  {
    "id": "K13",
    "title": "Playwright tests of S-F25-36 Draft pull request",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/agent-team/draft-pull-request/draft-pull-request.e2e.ts",
      "frontend/devops/e2e/agent-team/draft-pull-request/draft-pull-request.data.ts"
    ],
    "brief": "Write the Playwright tests of [S-F25-36 Draft pull request](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-36-draft-pull-request.md) for persona U47 on desktop and U13 on a phone. Records go in `draft-pull-request.data.ts`: `{number, url, state: 'draft'|'merged'|'closed', ticket {number, title, kind}, head_commit, verified_commit, verification_id, issue_and_problem, changes, acceptance {passed, total}, commands [{name, exit_code}], evidence_url, specification_screenshots [{label, url}], known_limits, how_to_review, github_ci {state, summary}, plain_status, status_read_at}`, in snake_case. They are served by `GET runs/{run_id}/draft` as `{item, context}`, with `item` null for Empty.\n\nThe route is `/agent-team/runs/:runId/draft`. Use `frontend/devops/e2e/fixtures/test.ts` and the helpers of K05 (`asPersona`, `serve`, `hold`, `refuse`, `record`, `PHONE`, `screenTexts('draftPullRequest')`, `sharedTexts`, `text`). Assert texts by keys `agentTeam.draftPullRequest.*` (`actions.openInGitHub`, `actions.openTheVerification`, `actions.askForChanges`, `actions.follow`, `sections.*`, `badges.draft`, `states.*`).\n\nOne test per state, named as a sentence:\n- Normal: [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) step 8. Head = verified, the body sections, GitHub CI shown apart.\n- Empty: `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-36-draft-pull-request-empty-desktop.html`.\n- Loading: `...-loading-desktop.html`.\n- Error: D122. A head that differs from the verified commit, or a missing section, is named.\n- Read-only: `...-read-only-desktop.html` (merged or closed, no action).\n- Offline: `...-offline-phone.html` at `PHONE` for U13. The last status read is shown with its date and Follow waits for the network.\n- For U13 at `PHONE`, the owner's one card as the page's Responsive behaviour says, with Follow posting `runs/{run}/draft/follow`.\n\nAcceptance tests:\n- Criterion 11 ([BR-F25-29](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-29-a-draft-pull-request-carries-its-evidence-and-screenshots.md), [UC-F25-36](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md)): a FRONTEND ticket shows its specification screenshots, and a non-FRONTEND ticket shows no such section.\n- The head and verified commits are shown equal ([BR-F25-27](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)).\n- The screen offers no merge action.\n- Open the verification goes to `/agent-team/verifications/<id>`.\n- Ask for changes posts the comment.\n\nChange no file outside this task.",
    "done_when": "`pnpm --filter ./frontend/devops exec eslint e2e/agent-team/draft-pull-request` passes and the file holds one test per state, persona view and acceptance check listed (they run once K31 lands).",
    "wave": 1
  },
  {
    "id": "K14",
    "title": "Playwright tests of S-F25-37 Run resume",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/agent-team/run-resume/run-resume.e2e.ts",
      "frontend/devops/e2e/agent-team/run-resume/run-resume.data.ts"
    ],
    "brief": "Write the Playwright tests of [S-F25-37 Run resume](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-37-run-resume.md), the hosting engineer's screen (persona U48). Records go in `run-resume.data.ts`, shaped as [E-F25-23](docs/specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md) in snake_case: `run`, `ticket`, `repository`, `starting_commit`, `worker_branches [{branch, commits}]`, `stage` (`started|workers_done|integrated|verified|pull_request_open`), `next_stage`, `verified_commit`, `draft_pull_request`, `stop_cause`, `metrics {elapsed_min, cost {amount, currency}, repair_cycles, maintainer_interventions}`, `saved_at`, `state`. They are served by `GET runs?repository=SimpleERP` as `{items, total, page, page_size}` and `GET runs/{run_id}/checkpoint` as `{item, context}`.\n\nThe route is `/agent-team/runs`. Use `frontend/devops/e2e/fixtures/test.ts` and the helpers of K05 (`asPersona`, `serve`, `hold`, `refuse`, `record`, `PHONE`, `screenTexts('runResume')`, `sharedTexts`, `text`). Assert texts by keys `agentTeam.runResume.*` (`actions.rerunFromTheCheckpoint`, `actions.openTheCheckpoint`, `actions.abandon`, `actions.moveInTheQueue`, `badges.queued|active|interrupted|finished|abandoned`, `columns.*`, `kpi.active|queued|interrupted`, `states.*`).\n\nOne test per state, named as a sentence:\n- Normal: [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) step 9.\n- Empty: `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-37-run-resume-empty-desktop.html`.\n- Loading: `...-loading-desktop.html`.\n- Error: D122. A run that cannot resume names the missing commit or the unreadable checkpoint.\n- Read-only: `...-read-only-desktop.html` (Finished or Abandoned, no action).\n- Offline: `...-offline-phone.html` at `PHONE`.\n- One test per entity state in `states/u48-hosting-engineer/s-f25-37-run-resume-e-f25-23-run-checkpoint-{queued,active,interrupted,finished,abandoned}-desktop.html`.\n- At `PHONE` the screen asks to continue on a larger screen.\n\nAcceptance tests:\n- Criterion 3: the screen is the hosting engineer's. For U48 an Interrupted run offers Rerun from the checkpoint and Move in the queue. For U47 those two are not offered, while Open the checkpoint and Abandon are, as the Actions table says. U13 sees the runs with no action.\n- Criterion 12 ([BR-F25-30](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), [UC-F25-37](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md)): rerunning a run interrupted after the integration posts `runs/{run}/rerun`. The answered checkpoint shows the run Active at the verification stage, with the same starting commit, worker branches and commit count.\n- Only one run per repository is Active and the others are Queued.\n- Move in the queue posts `{position}`.\n\nChange no file outside this task.",
    "done_when": "`pnpm --filter ./frontend/devops exec eslint e2e/agent-team/run-resume` passes and the file holds one test per state, entity state, persona rule and acceptance check listed (they run once K32 lands).",
    "wave": 1
  },
  {
    "id": "K15",
    "title": "Playwright tests of S-F25-L19 Work contracts",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/agent-team/work-contracts-list/work-contracts-list.e2e.ts",
      "frontend/devops/e2e/agent-team/work-contracts-list/work-contracts-list.data.ts"
    ],
    "brief": "Write the Playwright tests of the list [S-F25-L19 Work contracts](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l19-work-contracts.md) for persona U47, with the rows of [E-F25-19](docs/specs/02-functional/f25-devops-agents/data/e-f25-19-work-contract.md) in snake_case in `work-contracts-list.data.ts`. Rows are served by `GET contracts` as `{items, total, page, page_size}`, taking `page`, `page_size`, `sort`, `view` and one parameter per facet.\n\nThe route is `/agent-team/work-contracts`. Use `frontend/devops/e2e/fixtures/test.ts` and the helpers of K05 (`asPersona`, `serve`, `hold`, `refuse`, `record`, `PHONE`, `screenTexts('workContracts')`, `listTexts`, `text`). Assert texts by keys `agentTeam.workContracts.*` (`title`, `columns.*`, `facets.*`, `views.*`, `kpi.*`, `badges.*`) and `agentTeam.list.*`.\n\nOne test per list state of the page: Loading, Listed (the first 50 of the saved view, KPI strip, facet counts), Filtered, No result, Empty, Selected (bulk bar with the allowed actions only) and Error with Retry. Also test:\n- each column the page lists, and sorting;\n- each facet and saved view;\n- each KPI recomputed on the filtered rows;\n- Open › goes to `/agent-team/contracts/<id>` ([S-F25-29](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-29-work-contract.md));\n- no hidden field (owner) is a column or a facet;\n- the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l19-work-contracts-u47-simpleerp-maintainer-desktop.html` and, at `PHONE`, `...-phone.html` (the table scrolls sideways, the facets are a drawer, the KPI strip stays).\n\nAlso read the [aggregated list view pattern](docs/specs/04-ux/design-system/patterns/aggregated-list-view.md), [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) and [D120](docs/specs/06-decisions/ux/d120-png-mockups.md). Change no file outside this task.",
    "done_when": "`pnpm --filter ./frontend/devops exec eslint e2e/agent-team/work-contracts-list` passes and the file holds one test per list state, column, facet, saved view, KPI and mock-up listed (they run once K33 lands).",
    "wave": 1
  },
  {
    "id": "K16",
    "title": "Playwright tests of S-F25-L20 Agent roles",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/agent-team/agent-roles-list/agent-roles-list.e2e.ts",
      "frontend/devops/e2e/agent-team/agent-roles-list/agent-roles-list.data.ts"
    ],
    "brief": "Write the Playwright tests of the list [S-F25-L20 Agent roles](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l20-agent-roles.md) for personas U47 and U48, with the rows of [E-F25-20](docs/specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md) in snake_case (`name`, `purpose`, `tools`, `writes`, `max_turns`, `time_limit_min`, `budget`, `changed_on`, `state`) in `agent-roles-list.data.ts`. Rows are served by `GET roles` as `{items, total, page, page_size}`.\n\nThe route is `/agent-team/agent-roles`. Use `frontend/devops/e2e/fixtures/test.ts` and the helpers of K05 (`asPersona`, `serve`, `hold`, `refuse`, `record`, `PHONE`, `screenTexts('agentRoles')`, `listTexts`, `text`). Assert texts by keys `agentTeam.agentRoles.*` and `agentTeam.list.*`.\n\nOne test per list state of the page: Loading, Listed, Filtered, No result, Empty, Selected and Error. Also test:\n- each column, facet, saved view and KPI the page lists, and what differs per persona as its Personas table says;\n- the Code Reviewer is shown read-only (writes: no, [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md));\n- Open › as the page's Row opens says;\n- no hidden field is a column;\n- the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l20-agent-roles-u47-simpleerp-maintainer-desktop.html`, `...-u48-hosting-engineer-desktop.html` and both `-phone.html` at `PHONE`.\n\nAlso read the [aggregated list view pattern](docs/specs/04-ux/design-system/patterns/aggregated-list-view.md), [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md), [UC-F25-31](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md) and [D120](docs/specs/06-decisions/ux/d120-png-mockups.md). Change no file outside this task.",
    "done_when": "`pnpm --filter ./frontend/devops exec eslint e2e/agent-team/agent-roles-list` passes and the file holds one test per list state, persona, column, facet, saved view, KPI and mock-up listed (they run once K34 lands).",
    "wave": 1
  },
  {
    "id": "K17",
    "title": "Playwright tests of S-F25-L21 Worker handoffs",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/agent-team/worker-handoffs-list/worker-handoffs-list.e2e.ts",
      "frontend/devops/e2e/agent-team/worker-handoffs-list/worker-handoffs-list.data.ts"
    ],
    "brief": "Write the Playwright tests of the list [S-F25-L21 Worker handoffs](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l21-worker-handoffs.md) for persona U47, with the rows of [E-F25-21](docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md) in snake_case in `worker-handoffs-list.data.ts`. Rows are served by `GET handoffs` as `{items, total, page, page_size}`.\n\nThe route is `/agent-team/worker-handoffs`. Use `frontend/devops/e2e/fixtures/test.ts` and the helpers of K05 (`asPersona`, `serve`, `hold`, `refuse`, `record`, `PHONE`, `screenTexts('workerHandoffs')`, `listTexts`, `text`). Assert texts by keys `agentTeam.workerHandoffs.*` and `agentTeam.list.*`.\n\nOne test per list state of the page: Loading, Listed, Filtered, No result, Empty, Selected and Error. Also test:\n- each column, facet, saved view and KPI the page lists (a Refused handoff counts where the page says it needs attention, [BR-F25-25](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md));\n- Open › goes to `/agent-team/handoffs/<id>`;\n- no hidden field is a column;\n- the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l21-worker-handoffs-u47-simpleerp-maintainer-desktop.html` and `-phone.html` at `PHONE`.\n\nAlso read the [aggregated list view pattern](docs/specs/04-ux/design-system/patterns/aggregated-list-view.md), [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md), [UC-F25-32](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md) and [D120](docs/specs/06-decisions/ux/d120-png-mockups.md). Change no file outside this task.",
    "done_when": "`pnpm --filter ./frontend/devops exec eslint e2e/agent-team/worker-handoffs-list` passes and the file holds one test per list state, column, facet, saved view, KPI and mock-up listed (they run once K35 lands).",
    "wave": 1
  },
  {
    "id": "K18",
    "title": "Playwright tests of S-F25-L22 Verifications",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/agent-team/verifications-list/verifications-list.e2e.ts",
      "frontend/devops/e2e/agent-team/verifications-list/verifications-list.data.ts"
    ],
    "brief": "Write the Playwright tests of the list [S-F25-L22 Verifications](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l22-verifications.md) for persona U47, with the rows of [E-F25-22](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md) in snake_case in `verifications-list.data.ts`. Rows are served by `GET verifications` as `{items, total, page, page_size}`.\n\nThe route is `/agent-team/verifications`. Use `frontend/devops/e2e/fixtures/test.ts` and the helpers of K05 (`asPersona`, `serve`, `hold`, `refuse`, `record`, `PHONE`, `screenTexts('verifications')`, `listTexts`, `text`). Assert texts by keys `agentTeam.verifications.*` and `agentTeam.list.*`.\n\nOne test per list state of the page: Loading, Listed, Filtered, No result, Empty, Selected and Error. Also test:\n- each column, facet, saved view and KPI the page lists;\n- criterion 9 on the list ([BR-F25-27](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md), [UC-F25-34](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)): a Passed verification of one commit shown as Superseded beside a Running verification of the new commit of the same ticket;\n- Open › goes to `/agent-team/verifications/<id>`;\n- no hidden field is a column;\n- the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l22-verifications-u47-simpleerp-maintainer-desktop.html` and `-phone.html` at `PHONE`.\n\nAlso read the [aggregated list view pattern](docs/specs/04-ux/design-system/patterns/aggregated-list-view.md), [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) and [D120](docs/specs/06-decisions/ux/d120-png-mockups.md). Change no file outside this task.",
    "done_when": "`pnpm --filter ./frontend/devops exec eslint e2e/agent-team/verifications-list` passes and the file holds one test per list state, column, facet, saved view, KPI, acceptance check and mock-up listed (they run once K36 lands).",
    "wave": 1
  },
  {
    "id": "K19",
    "title": "Playwright tests of S-F25-L23 Run checkpoints",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/agent-team/run-checkpoints-list/run-checkpoints-list.e2e.ts",
      "frontend/devops/e2e/agent-team/run-checkpoints-list/run-checkpoints-list.data.ts"
    ],
    "brief": "Write the Playwright tests of the list [S-F25-L23 Run checkpoints](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l23-run-checkpoints.md) for personas U48, U13 and U47, with the rows of [E-F25-23](docs/specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md) in snake_case in `run-checkpoints-list.data.ts`. Rows are served by `GET checkpoints` as `{items, total, page, page_size}`.\n\nThe route is `/agent-team/run-checkpoints`. Use `frontend/devops/e2e/fixtures/test.ts` and the helpers of K05 (`asPersona`, `serve`, `hold`, `refuse`, `record`, `PHONE`, `screenTexts('runCheckpoints')`, `listTexts`, `text`). Assert texts by keys `agentTeam.runCheckpoints.*` and `agentTeam.list.*`.\n\nOne test per list state of the page: Loading, Listed, Filtered, No result, Empty, Selected and Error. Also test:\n- the columns Run, Repository, Stage, Stop cause, Saved at and State, with the badge Queued, Active, Interrupted, Finished or Abandoned, and sorting;\n- the facets Repository, Stop cause and State;\n- the saved views All, Needs attention and Recently changed;\n- the KPIs count, Needs attention (Interrupted) and New this month, on the filtered rows;\n- the owner field is never a column or a facet;\n- Open › goes to `/agent-team/runs` ([S-F25-37](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-37-run-resume.md));\n- the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l23-run-checkpoints-u48-hosting-engineer-desktop.html` (view All), `...-u13-owner-desktop.html` (view Needs attention), `...-u47-simpleerp-maintainer-desktop.html` (view All), and the three `-phone.html` at `PHONE`.\n\nAlso read [BR-F25-30](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), the [aggregated list view pattern](docs/specs/04-ux/design-system/patterns/aggregated-list-view.md), [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) and [D120](docs/specs/06-decisions/ux/d120-png-mockups.md). Change no file outside this task.",
    "done_when": "`pnpm --filter ./frontend/devops exec eslint e2e/agent-team/run-checkpoints-list` passes and the file holds one test per list state, persona, column, facet, saved view, KPI and mock-up listed (they run once K37 lands).",
    "wave": 1
  },
  {
    "id": "K20",
    "title": "Agent-team API client",
    "agent": "frontend-implementer",
    "depends_on": [
      "K01"
    ],
    "files": [
      "frontend/devops/src/api/agentTeam/agentTeamTypes.ts",
      "frontend/devops/src/api/agentTeam/agentTeamClient.ts",
      "frontend/devops/src/api/agentTeam/agentTeamActions.ts"
    ],
    "brief": "Build the typed client that the agent team screens of T1.34 read and act through, so that the tests of K01 in `frontend/devops/tests/api/agentTeam/` pass.\n\n`agentTeamTypes.ts` holds the TypeScript types of the records and their states:\n- the five entities in snake_case: [E-F25-19 Work contract](docs/specs/02-functional/f25-devops-agents/data/e-f25-19-work-contract.md), [E-F25-20 Agent role](docs/specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md), [E-F25-21 Worker handoff](docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md), [E-F25-22 Verification](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md) and [E-F25-23 Run checkpoint](docs/specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md);\n- the screen resources (workers, integration, repairs, draft);\n- `ListPage<T>` `{items, total, page, page_size}`, `Detail<T>` `{item: T | null, context}` and `CurrentRoles`.\n\n`agentTeamClient.ts` holds the reads and `agentTeamActions.ts` the POST actions. Their names, paths and bodies are the pinned contract that K01's brief and tests state: base `/v1/agent-team`, a refusal thrown as `ApiProblemError` through `toApiError` of `@simpleerp/api-client`, and the base URL the page's own origin, as `frontend/backoffice/src/api/platform/platformClient.ts` does. A refused call goes into the app's error store as a refusal (D122), never with its body, through the app's existing wrapper (T1.09's equivalent of `callPlatform`). Keep the full commit identifiers as they come ([BR-F25-27](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)).\n\nThe client reads what T1.12 and T1.15 record through the devops service ([DevOps](docs/technical/operations/devops.md), [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)). If the service's OpenAPI document of T1.12 or T1.15 already declares these resources under other paths or names, report it as blocked (TKT-19) instead of diverging silently. Follow [D407](docs/specs/06-decisions/technical/d407-front-end.md) and `AGENT.md` (front-end rules: `@simpleerp` scope). Change no file outside this task.",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/api/agentTeam`, `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass.",
    "wave": 2
  },
  {
    "id": "K21",
    "title": "Agent-team routes, navigation, role guard and catalogues",
    "agent": "frontend-implementer",
    "depends_on": [
      "K02"
    ],
    "files": [
      "frontend/devops/src/router/routes.ts",
      "frontend/devops/src/router/requireRole.ts",
      "frontend/devops/src/navigation/items.ts",
      "frontend/devops/src/api/session/fetchCurrentRoles.ts",
      "frontend/devops/src/stores/currentRoles/currentRoles.ts",
      "frontend/devops/src/locales/agentTeam/index.ts",
      "frontend/devops/src/locales/agentTeam/navigation.en.json",
      "frontend/devops/src/locales/agentTeam/navigation.fr.json",
      "frontend/devops/src/i18n/createDevopsI18n.ts",
      "frontend/devops/src/views/agentTeam/workContract/WorkContractView.vue",
      "frontend/devops/src/views/agentTeam/contractApproval/ContractApprovalView.vue",
      "frontend/devops/src/views/agentTeam/agentWorkers/AgentWorkersView.vue",
      "frontend/devops/src/views/agentTeam/workerHandoff/WorkerHandoffView.vue",
      "frontend/devops/src/views/agentTeam/integration/IntegrationView.vue",
      "frontend/devops/src/views/agentTeam/candidateVerification/CandidateVerificationView.vue",
      "frontend/devops/src/views/agentTeam/repairCycles/RepairCyclesView.vue",
      "frontend/devops/src/views/agentTeam/draftPullRequest/DraftPullRequestView.vue",
      "frontend/devops/src/views/agentTeam/runResume/RunResumeView.vue",
      "frontend/devops/src/views/agentTeam/workContracts/WorkContractsListView.vue",
      "frontend/devops/src/views/agentTeam/agentRoles/AgentRolesListView.vue",
      "frontend/devops/src/views/agentTeam/workerHandoffs/WorkerHandoffsListView.vue",
      "frontend/devops/src/views/agentTeam/verifications/VerificationsListView.vue",
      "frontend/devops/src/views/agentTeam/runCheckpoints/RunCheckpointsListView.vue",
      "frontend/devops/src/shell/AppShell.vue"
    ],
    "brief": "Wire the 14 screens of T1.34 into `frontend/devops` (built by T1.09 like `frontend/backoffice`), so that the tests of K02 pass. The routes, their meta `titleKey` and `roles`, the guard, the store, the `GET /v1/me` call, the sidebar entries and the catalogue merge are exactly those K02's brief pins.\n\nSteps:\n1. Add the 14 routes to `src/router/routes.ts`, lazy-loading the views of `src/views/agentTeam/`.\n2. Write `src/router/requireRole.ts`, which uses the store `src/stores/currentRoles.ts`, loaded once through `src/api/session/fetchCurrentRoles.ts`, and redirects to `home`.\n3. Add the sidebar entries to `src/navigation/items.ts`, shown per role. The screens are desktop only, so the entries go in the sidebar, not the tabs.\n4. Write `src/locales/agentTeam/index.ts`, which merges every `<key>.en.json` and `<key>.fr.json` of its folder under `agentTeam.<key>` with `import.meta.glob`, and tolerates a folder that holds only some screens.\n5. Merge it into the app's i18n factory `src/i18n/createDevopsI18n.ts`.\n6. Write the navigation texts in `navigation.en.json` and `navigation.fr.json`, named after the screen pages: [S-F25-29](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-29-work-contract.md) to [S-F25-37](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-37-run-resume.md) and [S-F25-L19](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l19-work-contracts.md) to [S-F25-L23](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l23-run-checkpoints.md).\n7. Write each of the 14 view files as a minimal placeholder (the title only), which the screen tasks of the next wave replace.\n\nThe run resume screen is the hosting engineer's ([UC-F25-37](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md)). If T1.09's app already knows the signed-in user's roles, or names its i18n factory or home route differently, use what exists and report the difference (TKT-19) rather than adding a second one. Follow [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md), [D407](docs/specs/06-decisions/technical/d407-front-end.md) and `AGENT.md`. Change no file outside this task. Plan change approved by the person on 2026-12-01: K21 also owns frontend/devops/src/shell/AppShell.vue. The shell calls `useCurrentRolesStore().load()` on mount (the guard does not load the store for routes without meta.roles) and renders only the navigationItems entries whose `roles` is absent or intersects `store.roles`, so that the sidebar tests of tests/navigation/agentTeamItems.spec.ts pass. Change nothing else in the shell.",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/router tests/navigation tests/stores/currentRoles.spec.ts tests/locales/agentTeamCatalogs.spec.ts`, `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass. The sidebar tests of frontend/devops/tests/navigation/agentTeamItems.spec.ts pass.",
    "wave": 2
  },
  {
    "id": "K22",
    "title": "Shared agent-team screen components",
    "agent": "frontend-implementer",
    "depends_on": [
      "K03"
    ],
    "files": [
      "frontend/devops/src/views/agentTeam/shared/CommitId.vue",
      "frontend/devops/src/components/shared/StateBadge.vue",
      "frontend/devops/src/views/agentTeam/shared/DesktopOnlyNotice.vue",
      "frontend/devops/src/views/agentTeam/shared/OfflineNotice.vue",
      "frontend/devops/src/views/agentTeam/shared/LoadingPlaceholder.vue",
      "frontend/devops/src/views/agentTeam/shared/useScreenState.ts",
      "frontend/devops/src/locales/agentTeam/shared.en.json",
      "frontend/devops/src/locales/agentTeam/shared.fr.json"
    ],
    "brief": "Build the components shared by the nine agent-team screens of T1.34, so that the tests of K03 in `frontend/devops/tests/views/agentTeam/shared/` pass. They are `CommitId.vue`, `StateBadge.vue`, `DesktopOnlyNotice.vue`, `OfflineNotice.vue`, `LoadingPlaceholder.vue` and `useScreenState.ts`, with the behaviour and props K03's brief pins:\n- the commit shortened to 7 characters, with the full identifier in its accessible name and a Copy full button ([S-F25-34](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-34-candidate-verification.md), [BR-F25-27](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md));\n- badges that write the state, never colour alone;\n- the desktop-only notice below 768 px;\n- the offline notice that wins over it and reloads the screen when the network is back ([D38](docs/specs/06-decisions/ux/d38-offline-field-tasks.md));\n- loading placeholders;\n- the screen state composable, which sends refusals to the app's error store (D122).\n\nBuild on `@simpleerp/ui` components and `@simpleerp/tokens` ([D407](docs/specs/06-decisions/technical/d407-front-end.md)). Match the mock-ups in `docs/specs/04-ux/mockups/src/f25-devops-agents/states/` (`*-offline-phone.html`, `*-loading-desktop.html`, and the phone entity states that say \"Continue on a larger screen\") ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md)).\n\nWrite the texts in `shared.en.json` and `shared.fr.json` (keys `offline`, `offlineWhy`, `desktopOnly`, `desktopOnlyWhy`, `copyFull`, `copied`, `loading`), with the English wording of the mock-ups. The screens of [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) use these. Change no file outside this task.",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/views/agentTeam/shared --exclude 'tests/views/agentTeam/shared/list/**'`, `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass.",
    "wave": 2
  },
  {
    "id": "K23",
    "title": "Shared agent-team list frame",
    "agent": "frontend-implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      "frontend/devops/src/views/agentTeam/shared/list/AgentTeamList.vue",
      "frontend/devops/src/views/agentTeam/shared/list/useAgentTeamList.ts",
      "frontend/devops/src/locales/agentTeam/list.en.json",
      "frontend/devops/src/locales/agentTeam/list.fr.json"
    ],
    "brief": "Build the aggregated list frame shared by the five lists of T1.34, so that the tests of K04 in `frontend/devops/tests/views/agentTeam/shared/list/` pass. It is `AgentTeamList.vue` and `useAgentTeamList.ts`, with the props, slots, states (Loading, Listed, Filtered, No result, Empty, Selected, Error), landmarks, phone drawer and footnote that K04's brief pins.\n\nIt follows the [aggregated list view pattern](docs/specs/04-ux/design-system/patterns/aggregated-list-view.md) and the [list view template](docs/specs/_templates/list-view.md), as the list pages [S-F25-L19](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l19-work-contracts.md) to [S-F25-L23](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l23-run-checkpoints.md) apply it. It is built on the C-03 Data table, C-15 Facet panel, C-16 KPI strip and C-09 Chart components of `@simpleerp/ui` ([D407](docs/specs/06-decisions/technical/d407-front-end.md)).\n\nIf T1.09 already built a list pattern for S-F25-L01 to L03 in `frontend/devops` or `@simpleerp/ui`, make this frame a thin wrapper over it, not a second copy. Show the toolbar controls (plain-words filter, Ask about this list, Chart, Export) exactly as T1.09's lists show them. A control that T1.09's lists leave out is left out here too, and named in your result.\n\nWrite the texts in `list.en.json` and `list.fr.json` with the English wording of the pattern and of the mock-ups in `docs/specs/04-ux/mockups/src/f25-devops-agents/lists/`, such as \"Nothing matches these filters\" and \"Counts, totals, facets and the chart use only the records you may see.\" ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md)). These lists belong to [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md). Change no file outside this task.",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/views/agentTeam/shared/list`, `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass.",
    "wave": 2
  },
  {
    "id": "K24",
    "title": "Screen S-F25-29 Work contract",
    "agent": "frontend-implementer",
    "depends_on": [
      "K06",
      "K05",
      "K20",
      "K21",
      "K22"
    ],
    "files": [
      "frontend/devops/src/views/agentTeam/workContract/WorkContractView.vue",
      "frontend/devops/src/views/agentTeam/workContract/",
      "frontend/devops/src/locales/agentTeam/workContract.en.json",
      "frontend/devops/src/locales/agentTeam/workContract.fr.json"
    ],
    "brief": "Build [S-F25-29 Work contract](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-29-work-contract.md) in `frontend/devops/src/views/agentTeam/workContract/WorkContractView.vue`. It replaces K21's placeholder, and its parts go in `src/views/agentTeam/workContract/`.\n\nFollow the page's wireframe, Fields and columns, Actions, States and Entity states, and the mock-ups in `docs/specs/04-ux/mockups/src/f25-devops-agents/states/` (`s-f25-29-work-contract-*` and `u47-simpleerp-maintainer/s-f25-29-*`) ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md)). Read the record with `fetchContract` of K20 and drive the states with `useScreenState` of K22. Use `CommitId`, `StateBadge`, `DesktopOnlyNotice`, `OfflineNotice` and `LoadingPlaceholder` of K22, and the C-03 and C-01 components of `@simpleerp/ui`.\n\nWhat the screen shows and does:\n- Gaps and overlaps are flagged where they are: a criterion without a check, and a file owned by two roles with the file and both roles ([BR-F25-22](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md), [UC-F25-29](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-29-write-the-work-contract-of-a-ticket.md)).\n- Actions are for the maintainer only: Open the study note (the record's `study_note_url`), Ask for a revision (`reviseContract` with a comment), Approve the contract (goes to `agentTeamContractApproval`) and Stop the run (`stopContractRun`).\n- Refused, Closed and Abandoned are read-only.\n- The Empty state shows the Architect writing, with the run's progress and cost.\n\nWrite the texts in `workContract.en.json` and `workContract.fr.json` with the keys K06's brief names: camelCase of the page's English labels, under `title`, `states`, `actions`, `fields`, `badges` and `flags`. The tests of K06 in `frontend/devops/e2e/agent-team/work-contract/` and their data file are the contract: make them pass without changing them, and report a wrong test as blocked (TKT-19). Also follow [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md), [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md) and [D407](docs/specs/06-decisions/technical/d407-front-end.md). Change no file outside this task.",
    "done_when": "`pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts agent-team/work-contract` passes against the images of `compose.e2e.yaml`.",
    "wave": 3
  },
  {
    "id": "K25",
    "title": "Screen S-F25-30 Contract approval",
    "agent": "frontend-implementer",
    "depends_on": [
      "K07",
      "K05",
      "K20",
      "K21",
      "K22"
    ],
    "files": [
      "frontend/devops/src/views/agentTeam/contractApproval/ContractApprovalView.vue",
      "frontend/devops/src/views/agentTeam/contractApproval/",
      "frontend/devops/src/locales/agentTeam/contractApproval.en.json",
      "frontend/devops/src/locales/agentTeam/contractApproval.fr.json",
      "frontend/devops/src/router/createDevopsRouter.ts"
    ],
    "brief": "Build [S-F25-30 Contract approval](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-30-contract-approval.md) in `frontend/devops/src/views/agentTeam/contractApproval/ContractApprovalView.vue`. It replaces K21's placeholder, and its parts go in `src/views/agentTeam/contractApproval/`.\n\nFollow the page's wireframe, Fields and columns, Actions and States, and the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-30-contract-approval-*` ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md)). Read the waiting contracts with `fetchApprovals` of K20 and use the components of K22.\n\nWhat the screen shows and does:\n- The waiting contracts, and the selected one with its criteria, order, checks, evidence and changes since the last version.\n- A Comment field, required for a revision or a refusal.\n- Approve version N (`approveContract` with that version), Ask for a revision (`reviseContract`), Refuse and stop the run (`refuseContract`) and Open the contract, all for the maintainer only.\n- A refused approval keeps the screen and shows the refusal through the app's error pattern (D122), with the overlap left named from the record's `gaps_and_overlaps` (file and both roles) ([BR-F25-23](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-23-no-worker-starts-before-the-contract-is-approved.md), [BR-F25-22](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md), [UC-F25-30](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-30-approve-the-work-contract.md), flow error E1).\n\nWrite the texts in `contractApproval.en.json` and `contractApproval.fr.json` with the keys K07's brief names. The tests of K07 in `frontend/devops/e2e/agent-team/contract-approval/` are the contract: make them pass without changing them, and report a wrong test as blocked (TKT-19). Also follow [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) and [D407](docs/specs/06-decisions/technical/d407-front-end.md). Change no file outside this task. Plan change approved by the person on 2026-12-01: K25 also owns frontend/devops/src/router/createDevopsRouter.ts. K21's guard frontend/devops/src/router/requireRole.ts is never installed, so a user who is not a maintainer still sees the maintainer screens (U48). Install it with `router.beforeEach(requireRole)` right after createRouter, and change nothing else in that file.",
    "done_when": "`pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts agent-team/contract-approval` passes against the images of `compose.e2e.yaml`.",
    "wave": 3
  },
  {
    "id": "K26",
    "title": "Screen S-F25-31 Agent workers",
    "agent": "frontend-implementer",
    "depends_on": [
      "K08",
      "K05",
      "K20",
      "K21",
      "K22"
    ],
    "files": [
      "frontend/devops/src/views/agentTeam/agentWorkers/AgentWorkersView.vue",
      "frontend/devops/src/views/agentTeam/agentWorkers/",
      "frontend/devops/src/locales/agentTeam/agentWorkers.en.json",
      "frontend/devops/src/locales/agentTeam/agentWorkers.fr.json"
    ],
    "brief": "Build [S-F25-31 Agent workers](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-31-agent-workers.md) in `frontend/devops/src/views/agentTeam/agentWorkers/AgentWorkersView.vue`. It replaces K21's placeholder, and its parts go in `src/views/agentTeam/agentWorkers/`.\n\nFollow the page's wireframe, Fields and columns, Actions, States and Entity states for U47 and U48, and the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-31-agent-workers-*`, `states/u47-simpleerp-maintainer/s-f25-31-*` and `states/u48-hosting-engineer/s-f25-31-*` ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md)). Read with `fetchWorkers` of K20 and use the components of K22.\n\nWhat the screen shows and does:\n- The header: run, ticket, the one starting commit (`CommitId`), and the contract's version and state.\n- One row per worker: role, own branch and worktree, task, tools, turns of max, cost and state. Each role's state is a badge Active, Suspended or Retired ([E-F25-20](docs/specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md)).\n- The blockers under them, with Open.\n- The run's budget and time.\n- Stop this worker (`stopWorker`), Stop the run (`stopRun`) and Open the role (goes to `agentTeamAgentRoles`), for the maintainer and the hosting engineer.\n\nEvery worker shows its own worktree and branch from the same starting commit ([BR-F25-24](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md), [UC-F25-31](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md)).\n\nWrite the texts in `agentWorkers.en.json` and `agentWorkers.fr.json` with the keys K08's brief names. The tests of K08 in `frontend/devops/e2e/agent-team/agent-workers/` are the contract: make them pass without changing them, and report a wrong test as blocked (TKT-19). Also follow [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md), [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md) and [D407](docs/specs/06-decisions/technical/d407-front-end.md). Change no file outside this task.",
    "done_when": "`pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts agent-team/agent-workers` passes against the images of `compose.e2e.yaml`.",
    "wave": 3
  },
  {
    "id": "K27",
    "title": "Screen S-F25-32 Worker handoff",
    "agent": "frontend-implementer",
    "depends_on": [
      "K09",
      "K05",
      "K20",
      "K21",
      "K22"
    ],
    "files": [
      "frontend/devops/src/views/agentTeam/workerHandoff/WorkerHandoffView.vue",
      "frontend/devops/src/views/agentTeam/workerHandoff/",
      "frontend/devops/src/locales/agentTeam/workerHandoff.en.json",
      "frontend/devops/src/locales/agentTeam/workerHandoff.fr.json"
    ],
    "brief": "Build [S-F25-32 Worker handoff](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-32-worker-handoff.md) in `frontend/devops/src/views/agentTeam/workerHandoff/WorkerHandoffView.vue`. It replaces K21's placeholder, and its parts go in `src/views/agentTeam/workerHandoff/`.\n\nFollow the page's wireframe, Fields and columns, Actions, States and Entity states, and the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-32-worker-handoff-*` and `states/u47-simpleerp-maintainer/s-f25-32-*` ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md)). Read with `fetchHandoff` of K20 and use the components of K22.\n\nWhat the screen shows and does:\n- The handoff of [E-F25-21](docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md): worktree, branch, the starting commit marked as the contract's, the commits in order with their messages, the changed files, and the checks with their command, exit code and match with the recorded run.\n- The blockers, and the refusal reason when Refused, naming what is missing or wrong: a commit, a check, an exit code, a file of another role or the starting commit ([BR-F25-25](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md), [BR-F25-22](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md), [UC-F25-32](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md)).\n- Open the branch (`branch_url`), Open the contract, Clear the blocker (`clearBlocker`, only when Blocked) and Stop the run (`stopRun`), for the maintainer only.\n- Accepted and Integrated are read-only.\n\nWrite the texts in `workerHandoff.en.json` and `workerHandoff.fr.json` with the keys K09's brief names. The tests of K09 in `frontend/devops/e2e/agent-team/worker-handoff/` are the contract: make them pass without changing them, and report a wrong test as blocked (TKT-19). Also follow [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) and [D407](docs/specs/06-decisions/technical/d407-front-end.md). Change no file outside this task.",
    "done_when": "`pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts agent-team/worker-handoff` passes against the images of `compose.e2e.yaml`.",
    "wave": 3
  },
  {
    "id": "K28",
    "title": "Screen S-F25-33 Integration",
    "agent": "frontend-implementer",
    "depends_on": [
      "K10",
      "K05",
      "K20",
      "K21",
      "K22"
    ],
    "files": [
      "frontend/devops/src/views/agentTeam/integration/IntegrationView.vue",
      "frontend/devops/src/views/agentTeam/integration/",
      "frontend/devops/src/locales/agentTeam/integration.en.json",
      "frontend/devops/src/locales/agentTeam/integration.fr.json"
    ],
    "brief": "Build [S-F25-33 Integration](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-33-integration.md) in `frontend/devops/src/views/agentTeam/integration/IntegrationView.vue`. It replaces K21's placeholder, and its parts go in `src/views/agentTeam/integration/`.\n\nFollow the page's wireframe, Fields and columns, Actions and States, and the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-33-integration-*` ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md)). Read with `fetchIntegration` of K20 and use the components of K22.\n\nWhat the screen shows and does:\n- The header: run, ticket, integration branch, the starting commit and the state.\n- The picks in the contract's dependency order, each with its role, commit, message and result badge (applied, conflict and aborted, waiting).\n- A conflict panel with its files, the two roles, the commits, the time it was sent to the Architect and the contract version that waits for approval. The panel offers Open the contract (goes to `agentTeamContractApproval`) and never an action that edits or resolves the conflict ([BR-F25-26](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-26-a-conflict-goes-back-to-the-architect-never-guessed.md), [UC-F25-33](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-33-integrate-the-workers-commits.md)).\n- The candidate commit and the checks with their exit codes.\n- Open the branch, Stop the run (`stopRun`), and Open the verification once one is recorded, for the maintainer only.\n- The Empty state names the roles whose handoff is not Accepted yet.\n\nWrite the texts in `integration.en.json` and `integration.fr.json` with the keys K10's brief names. The tests of K10 in `frontend/devops/e2e/agent-team/integration/` are the contract: make them pass without changing them, and report a wrong test as blocked (TKT-19). Also follow [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md), [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md) and [D407](docs/specs/06-decisions/technical/d407-front-end.md). Change no file outside this task.",
    "done_when": "`pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts agent-team/integration` passes against the images of `compose.e2e.yaml`.",
    "wave": 3
  },
  {
    "id": "K29",
    "title": "Screen S-F25-34 Candidate verification",
    "agent": "frontend-implementer",
    "depends_on": [
      "K11",
      "K05",
      "K20",
      "K21",
      "K22"
    ],
    "files": [
      "frontend/devops/src/views/agentTeam/candidateVerification/CandidateVerificationView.vue",
      "frontend/devops/src/views/agentTeam/candidateVerification/",
      "frontend/devops/src/locales/agentTeam/candidateVerification.en.json",
      "frontend/devops/src/locales/agentTeam/candidateVerification.fr.json"
    ],
    "brief": "Build [S-F25-34 Candidate verification](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-34-candidate-verification.md) in `frontend/devops/src/views/agentTeam/candidateVerification/CandidateVerificationView.vue`. It replaces K21's placeholder, and its parts go in `src/views/agentTeam/candidateVerification/`.\n\nFollow the page's wireframe, Fields and columns, Actions, States and Entity states, and the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-34-candidate-verification-*` and `states/u47-simpleerp-maintainer/s-f25-34-*` ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md)). Read with `fetchVerification` of K20 and use the components of K22.\n\nWhat the screen shows and does:\n- The screen names the exact commit its verdict holds for. The header shows the candidate commit through `CommitId` with Copy full, and the verdict line reads \"Verdict: PASS for <commit>\" or CHANGES_REQUESTED for that commit ([BR-F25-27](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md), [UC-F25-34](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)).\n- The cycle \"of 2\".\n- Each required check with its command, exit code, evidence (Open evidence) and result.\n- The false-confidence signals, and the code reviewer's findings with their file and line, consequence and correction.\n- The badge of [E-F25-22](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md): Running, Checked, Changes requested, Blocked, Passed or Superseded.\n- Send to repair (`sendToRepair`) only after CHANGES_REQUESTED, and Send the blockers to the maintainer (`sendBlockers`) when Blocked or out of cycles ([BR-F25-28](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md)).\n- Passed and Superseded are read-only. A Superseded verification links to the verification of the new commit.\n\nWrite the texts in `candidateVerification.en.json` and `candidateVerification.fr.json` with the keys K11's brief names. The tests of K11 in `frontend/devops/e2e/agent-team/candidate-verification/` are the contract: make them pass without changing them, and report a wrong test as blocked (TKT-19). Also follow [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) and [D407](docs/specs/06-decisions/technical/d407-front-end.md). Change no file outside this task.",
    "done_when": "`pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts agent-team/candidate-verification` passes against the images of `compose.e2e.yaml`.",
    "wave": 3
  },
  {
    "id": "K30",
    "title": "Screen S-F25-35 Repair cycles",
    "agent": "frontend-implementer",
    "depends_on": [
      "K12",
      "K05",
      "K20",
      "K21",
      "K22"
    ],
    "files": [
      "frontend/devops/src/views/agentTeam/repairCycles/RepairCyclesView.vue",
      "frontend/devops/src/views/agentTeam/repairCycles/",
      "frontend/devops/src/locales/agentTeam/repairCycles.en.json",
      "frontend/devops/src/locales/agentTeam/repairCycles.fr.json"
    ],
    "brief": "Build [S-F25-35 Repair cycles](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-35-repair-cycles.md) in `frontend/devops/src/views/agentTeam/repairCycles/RepairCyclesView.vue`. It replaces K21's placeholder, and its parts go in `src/views/agentTeam/repairCycles/`.\n\nFollow the page's wireframe, Fields and columns, Actions and States, and the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-35-repair-cycles-*` ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md)). Read with `fetchRepairs` of K20 and use the components of K22.\n\nWhat the screen shows and does:\n- The header: ticket, \"Cycle N of 2 used\" and the count of blockers.\n- One row per repair: cycle, finding with its file and line, role, new commit and result.\n- Once two cycles are used and the candidate is rejected again, no third cycle is offered. The blockers for the maintainer are listed with Change the contract, Ask for changes by hand, Take over and Decline the run, each through `decideRepairs` (`change_contract`, `ask_changes`, `take_over`, `decline`), for the maintainer only ([BR-F25-28](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md), [UC-F25-35](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md)).\n- Once the maintainer has decided, the screen is read-only.\n\nWrite the texts in `repairCycles.en.json` and `repairCycles.fr.json` with the keys K12's brief names. The tests of K12 in `frontend/devops/e2e/agent-team/repair-cycles/` are the contract: make them pass without changing them, and report a wrong test as blocked (TKT-19). Also follow [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md), [E-F25-22](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md) and [D407](docs/specs/06-decisions/technical/d407-front-end.md). Change no file outside this task.",
    "done_when": "`pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts agent-team/repair-cycles` passes against the images of `compose.e2e.yaml`.",
    "wave": 3
  },
  {
    "id": "K31",
    "title": "Screen S-F25-36 Draft pull request",
    "agent": "frontend-implementer",
    "depends_on": [
      "K13",
      "K05",
      "K20",
      "K21",
      "K22"
    ],
    "files": [
      "frontend/devops/src/views/agentTeam/draftPullRequest/DraftPullRequestView.vue",
      "frontend/devops/src/views/agentTeam/draftPullRequest/",
      "frontend/devops/src/locales/agentTeam/draftPullRequest.en.json",
      "frontend/devops/src/locales/agentTeam/draftPullRequest.fr.json"
    ],
    "brief": "Build [S-F25-36 Draft pull request](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-36-draft-pull-request.md) in `frontend/devops/src/views/agentTeam/draftPullRequest/DraftPullRequestView.vue`. It replaces K21's placeholder, and its parts go in `src/views/agentTeam/draftPullRequest/`.\n\nFollow the page's wireframe, Fields and columns, Actions, States and Responsive behaviour, and the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-36-draft-pull-request-*` ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md)). Read with `fetchDraft` of K20 and use the components of K22.\n\nWhat the maintainer (U47) sees on desktop:\n- The header: pull request number, the DRAFT badge, and the head and verified commits shown equal (`CommitId`) ([BR-F25-27](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)).\n- The body's sections: issue and problem, changes, acceptance, commands with exit codes and Evidence, the specification screenshots for a FRONTEND ticket only, known limits and how to review ([BR-F25-29](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-29-a-draft-pull-request-carries-its-evidence-and-screenshots.md), [UC-F25-36](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md)).\n- GitHub CI, shown apart.\n- Open in GitHub, Open the verification and Ask for changes (`askDraftChanges`). There is no merge action ([BR-F25-05](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md)).\n\nWhat the owner (U13) sees on a phone, as the page's Responsive behaviour says:\n- One card with the request's title and status in plain words, and Follow (`followDraft`).\n- Offline, the last status read with its date, and Follow waits for the network.\n\nThis screen is not desktop-only for U13, so do not show `DesktopOnlyNotice` to the owner. A merged or closed pull request is read-only.\n\nWrite the texts in `draftPullRequest.en.json` and `draftPullRequest.fr.json` with the keys K13's brief names. The tests of K13 in `frontend/devops/e2e/agent-team/draft-pull-request/` are the contract: make them pass without changing them, and report a wrong test as blocked (TKT-19). Also follow [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) and [D407](docs/specs/06-decisions/technical/d407-front-end.md). Change no file outside this task. Plan change approved by the person on 2026-12-02 (on-primary): frontend/devops/src/styles/tokens.css defines no --color-on-primary, so the primary buttons of this screen fail axe colour contrast (36 violations in S-F25-36). In DraftActions.vue (.draft-actions__button--primary, line ~66) and OwnerCard.vue (.owner-card__follow, line ~52), and anywhere else in your views, replace var(--color-on-primary) with var(--color-surface), as every other devops screen colours text on a primary background. Do not change tokens.css.",
    "done_when": "`pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts agent-team/draft-pull-request` passes against the images of `compose.e2e.yaml`.",
    "wave": 3
  },
  {
    "id": "K32",
    "title": "Screen S-F25-37 Run resume",
    "agent": "frontend-implementer",
    "depends_on": [
      "K14",
      "K05",
      "K20",
      "K21",
      "K22"
    ],
    "files": [
      "frontend/devops/src/views/agentTeam/runResume/RunResumeView.vue",
      "frontend/devops/src/views/agentTeam/runResume/",
      "frontend/devops/src/locales/agentTeam/runResume.en.json",
      "frontend/devops/src/locales/agentTeam/runResume.fr.json"
    ],
    "brief": "Build [S-F25-37 Run resume](docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-37-run-resume.md), the hosting engineer's screen (U48), in `frontend/devops/src/views/agentTeam/runResume/RunResumeView.vue`. It replaces K21's placeholder, and its parts go in `src/views/agentTeam/runResume/`.\n\nFollow the page's wireframe, Fields and columns, Actions, States and Entity states, and the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-37-run-resume-*` and `states/u48-hosting-engineer/s-f25-37-*` ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md)). Read with `fetchRuns` and `fetchCheckpoint` of K20 and use the components of K22.\n\nWhat the screen shows:\n- The counts Active, Queued and Interrupted, and the Repository picker.\n- One row per run: run, ticket, state badge (Queued, Active, Interrupted, Finished, Abandoned), cause, last checkpoint, elapsed time and cost.\n- The selected run's checkpoint: starting commit, worker branches and commits, integration, draft pull request, repair cycles and maintainer interventions ([E-F25-23](docs/specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md)).\n\nActions, gated by the roles of the store of K21:\n- Rerun from the checkpoint (`rerunRun`) and Move in the queue (`moveRun`): hosting engineer only.\n- Open the checkpoint: hosting engineer and maintainer.\n- Abandon (`abandonRun`): maintainer.\n- An owner sees the runs with no action.\n\nA rerun shows the run resumed at its first unfinished stage, with nothing lost ([BR-F25-30](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), [UC-F25-37](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md)). Finished and Abandoned are read-only. A run that cannot resume names the missing commit or the unreadable checkpoint.\n\nWrite the texts in `runResume.en.json` and `runResume.fr.json` with the keys K14's brief names. The tests of K14 in `frontend/devops/e2e/agent-team/run-resume/` are the contract: make them pass without changing them, and report a wrong test as blocked (TKT-19). Also follow [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) and [D407](docs/specs/06-decisions/technical/d407-front-end.md). Change no file outside this task.",
    "done_when": "`pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts agent-team/run-resume` passes against the images of `compose.e2e.yaml`.",
    "wave": 3
  },
  {
    "id": "K33",
    "title": "List S-F25-L19 Work contracts",
    "agent": "frontend-implementer",
    "depends_on": [
      "K15",
      "K05",
      "K20",
      "K21",
      "K22",
      "K23"
    ],
    "files": [
      "frontend/devops/src/views/agentTeam/workContracts/WorkContractsListView.vue",
      "frontend/devops/src/views/agentTeam/workContracts/",
      "frontend/devops/src/locales/agentTeam/workContracts.en.json",
      "frontend/devops/src/locales/agentTeam/workContracts.fr.json"
    ],
    "brief": "Build the list [S-F25-L19 Work contracts](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l19-work-contracts.md) in `frontend/devops/src/views/agentTeam/workContracts/WorkContractsListView.vue`. It replaces K21's placeholder, and its parts go in `src/views/agentTeam/workContracts/`.\n\nBuild it on the list frame `AgentTeamList` of K23 and the `StateBadge` of K22, reading with `fetchContracts` of K20. Use the page's columns, facets, related-record filters, KPI strip, default chart, saved views, actions (each within the role), hidden fields and Row opens (goes to `agentTeamWorkContract`). Match the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l19-work-contracts-u47-simpleerp-maintainer-{desktop,phone}.html` ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md)) and the [aggregated list view pattern](docs/specs/04-ux/design-system/patterns/aggregated-list-view.md). The rows are [E-F25-19](docs/specs/02-functional/f25-devops-agents/data/e-f25-19-work-contract.md) records.\n\nWrite the texts in `workContracts.en.json` and `workContracts.fr.json` with the keys K15's brief names. The tests of K15 in `frontend/devops/e2e/agent-team/work-contracts-list/` are the contract: make them pass without changing them, and report a wrong test as blocked (TKT-19). Also follow [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) and [D407](docs/specs/06-decisions/technical/d407-front-end.md). Change no file outside this task.",
    "done_when": "`pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts agent-team/work-contracts-list` passes against the images of `compose.e2e.yaml`.",
    "wave": 3
  },
  {
    "id": "K34",
    "title": "List S-F25-L20 Agent roles",
    "agent": "frontend-implementer",
    "depends_on": [
      "K16",
      "K05",
      "K20",
      "K21",
      "K22",
      "K23"
    ],
    "files": [
      "frontend/devops/src/views/agentTeam/agentRoles/AgentRolesListView.vue",
      "frontend/devops/src/views/agentTeam/agentRoles/",
      "frontend/devops/src/locales/agentTeam/agentRoles.en.json",
      "frontend/devops/src/locales/agentTeam/agentRoles.fr.json"
    ],
    "brief": "Build the list [S-F25-L20 Agent roles](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l20-agent-roles.md) for U47 and U48 in `frontend/devops/src/views/agentTeam/agentRoles/AgentRolesListView.vue`. It replaces K21's placeholder, and its parts go in `src/views/agentTeam/agentRoles/`.\n\nBuild it on `AgentTeamList` of K23 and `StateBadge` of K22, reading with `fetchRoles` of K20. Use the page's columns, facets, KPI strip, saved views, actions within each persona's role, hidden fields and Row opens. The Code Reviewer is shown with writes: no ([E-F25-20](docs/specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md), [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)). Match the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l20-agent-roles-{u47-simpleerp-maintainer,u48-hosting-engineer}-{desktop,phone}.html` ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md)) and the [aggregated list view pattern](docs/specs/04-ux/design-system/patterns/aggregated-list-view.md).\n\nWrite the texts in `agentRoles.en.json` and `agentRoles.fr.json` with the keys K16's brief names. The tests of K16 in `frontend/devops/e2e/agent-team/agent-roles-list/` are the contract: make them pass without changing them, and report a wrong test as blocked (TKT-19). Also follow [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md), [UC-F25-31](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md) and [D407](docs/specs/06-decisions/technical/d407-front-end.md). Change no file outside this task.",
    "done_when": "`pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts agent-team/agent-roles-list` passes against the images of `compose.e2e.yaml`.",
    "wave": 3
  },
  {
    "id": "K35",
    "title": "List S-F25-L21 Worker handoffs",
    "agent": "frontend-implementer",
    "depends_on": [
      "K17",
      "K05",
      "K20",
      "K21",
      "K22",
      "K23"
    ],
    "files": [
      "frontend/devops/src/views/agentTeam/workerHandoffs/WorkerHandoffsListView.vue",
      "frontend/devops/src/views/agentTeam/workerHandoffs/",
      "frontend/devops/src/locales/agentTeam/workerHandoffs.en.json",
      "frontend/devops/src/locales/agentTeam/workerHandoffs.fr.json"
    ],
    "brief": "Build the list [S-F25-L21 Worker handoffs](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l21-worker-handoffs.md) in `frontend/devops/src/views/agentTeam/workerHandoffs/WorkerHandoffsListView.vue`. It replaces K21's placeholder, and its parts go in `src/views/agentTeam/workerHandoffs/`.\n\nBuild it on `AgentTeamList` of K23 and `StateBadge` of K22, reading with `fetchHandoffs` of K20. Use the page's columns, facets, KPI strip, saved views, actions within the role, hidden fields and Row opens (goes to `agentTeamWorkerHandoff`). The rows are [E-F25-21](docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md) records, and a Refused one counts as the page says ([BR-F25-25](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md)). Match the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l21-worker-handoffs-u47-simpleerp-maintainer-{desktop,phone}.html` ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md)) and the [aggregated list view pattern](docs/specs/04-ux/design-system/patterns/aggregated-list-view.md).\n\nWrite the texts in `workerHandoffs.en.json` and `workerHandoffs.fr.json` with the keys K17's brief names. The tests of K17 in `frontend/devops/e2e/agent-team/worker-handoffs-list/` are the contract: make them pass without changing them, and report a wrong test as blocked (TKT-19). Also follow [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md), [UC-F25-32](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md) and [D407](docs/specs/06-decisions/technical/d407-front-end.md). Change no file outside this task.",
    "done_when": "`pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts agent-team/worker-handoffs-list` passes against the images of `compose.e2e.yaml`.",
    "wave": 3
  },
  {
    "id": "K36",
    "title": "List S-F25-L22 Verifications",
    "agent": "frontend-implementer",
    "depends_on": [
      "K18",
      "K05",
      "K20",
      "K21",
      "K22",
      "K23"
    ],
    "files": [
      "frontend/devops/src/views/agentTeam/verifications/VerificationsListView.vue",
      "frontend/devops/src/views/agentTeam/verifications/",
      "frontend/devops/src/locales/agentTeam/verifications.en.json",
      "frontend/devops/src/locales/agentTeam/verifications.fr.json"
    ],
    "brief": "Build the list [S-F25-L22 Verifications](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l22-verifications.md) in `frontend/devops/src/views/agentTeam/verifications/VerificationsListView.vue`. It replaces K21's placeholder, and its parts go in `src/views/agentTeam/verifications/`.\n\nBuild it on `AgentTeamList` of K23, with `StateBadge` and `CommitId` of K22, reading with `fetchVerifications` of K20. Use the page's columns, facets, KPI strip, saved views, actions within the role, hidden fields and Row opens (goes to `agentTeamVerification`). The rows are [E-F25-22](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md) records: a Superseded verification of one commit sits beside the Running verification of the new commit ([BR-F25-27](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md), [UC-F25-34](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)). Match the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l22-verifications-u47-simpleerp-maintainer-{desktop,phone}.html` ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md)) and the [aggregated list view pattern](docs/specs/04-ux/design-system/patterns/aggregated-list-view.md).\n\nWrite the texts in `verifications.en.json` and `verifications.fr.json` with the keys K18's brief names. The tests of K18 in `frontend/devops/e2e/agent-team/verifications-list/` are the contract: make them pass without changing them, and report a wrong test as blocked (TKT-19). Also follow [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) and [D407](docs/specs/06-decisions/technical/d407-front-end.md). Change no file outside this task.",
    "done_when": "`pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts agent-team/verifications-list` passes against the images of `compose.e2e.yaml`.",
    "wave": 3
  },
  {
    "id": "K37",
    "title": "List S-F25-L23 Run checkpoints",
    "agent": "frontend-implementer",
    "depends_on": [
      "K19",
      "K05",
      "K20",
      "K21",
      "K22",
      "K23"
    ],
    "files": [
      "frontend/devops/src/views/agentTeam/runCheckpoints/RunCheckpointsListView.vue",
      "frontend/devops/src/views/agentTeam/runCheckpoints/",
      "frontend/devops/src/locales/agentTeam/runCheckpoints.en.json",
      "frontend/devops/src/locales/agentTeam/runCheckpoints.fr.json",
      "frontend/devops/src/components/shared/DataTable.vue",
      "frontend/devops/src/components/shared/KpiStrip.vue"
    ],
    "brief": "Build the list [S-F25-L23 Run checkpoints](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l23-run-checkpoints.md) for U48, U13 and U47 in `frontend/devops/src/views/agentTeam/runCheckpoints/RunCheckpointsListView.vue`. It replaces K21's placeholder, and its parts go in `src/views/agentTeam/runCheckpoints/`.\n\nBuild it on `AgentTeamList` of K23 and `StateBadge` of K22, reading with `fetchCheckpoints` of K20. The page sets:\n- the columns Run, Repository, Stage, Stop cause, Saved at and State, with the badge Queued, Active, Interrupted, Finished or Abandoned;\n- the facets Repository, Stop cause and State;\n- the related-record filters (agent run, draft pull request, verification);\n- the KPIs count, Needs attention (Interrupted) and New this month;\n- the chart count by state;\n- the saved views All, Needs attention and Recently changed, with each persona's default as its workspace sets;\n- the actions within each role;\n- the owner field hidden;\n- Row opens going to `agentTeamRunResume`.\n\nThe rows are [E-F25-23](docs/specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md) records ([BR-F25-30](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md)). Match the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l23-run-checkpoints-{u48-hosting-engineer,u13-owner,u47-simpleerp-maintainer}-{desktop,phone}.html` ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md)) and the [aggregated list view pattern](docs/specs/04-ux/design-system/patterns/aggregated-list-view.md).\n\nWrite the texts in `runCheckpoints.en.json` and `runCheckpoints.fr.json` with the keys K19's brief names. The tests of K19 in `frontend/devops/e2e/agent-team/run-checkpoints-list/` are the contract: make them pass without changing them, and report a wrong test as blocked (TKT-19). Also follow [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) and [D407](docs/specs/06-decisions/technical/d407-front-end.md). Change no file outside this task. Plan change approved by the person on 2026-12-01: K37 also owns the shared frontend/devops/src/components/shared/DataTable.vue (from T1.09). With open-href it adds a header cell whose sr-only text is 'Open', so Playwright counts one column header too many. Name that header with an aria-label and leave it with no text, and put a separator between the cells' text so a row's text does not run together. Keep every other screen that uses DataTable working: run the devops unit tests and the e2e tests of the screens that render it. Plan change approved by the person on 2026-12-02: K37 also owns the shared frontend/devops/src/components/shared/KpiStrip.vue. Its text runs together ('31Run checkpoints7Needs attention'), so the K19 tests that match /(^|\\s)31\\s+Run checkpoints/ fail. Put whitespace between an item's value and its label and between items, and change nothing else. Keep every other screen that uses the strip working (AgentTeamList, RunsHeader, TriagesListView, AggregatedList): run the devops unit tests and the e2e tests of those screens.",
    "done_when": "`pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts agent-team/run-checkpoints-list` passes against the images of `compose.e2e.yaml`.",
    "wave": 3
  },
  {
    "id": "K38",
    "title": "READMEs of frontend/devops and frontend",
    "agent": "doc-writer",
    "depends_on": [
      "K20",
      "K21",
      "K22",
      "K23",
      "K24",
      "K25",
      "K26",
      "K27",
      "K28",
      "K29",
      "K30",
      "K31",
      "K32",
      "K33",
      "K34",
      "K35",
      "K36",
      "K37"
    ],
    "files": [
      "frontend/devops/README.md",
      "frontend/devops/.graphify/",
      "frontend/README.md",
      "frontend/.graphify/"
    ],
    "brief": "Update the README of `frontend/devops` and the README of the folder above it, `frontend/`, for the agent team screens that T1.34 adds (TKT-29). Use the `readme` skill (`.claude/skills/readme/`) and its template, keeping the shape of the root `README.md`: header, status callout, then 📑 Table of contents, 🔭 Overview, 💼 Business logic, ⚙️ How it works (with a Mermaid diagram), 🕸️ Code graph and 📁 Structure, then Usage, Configuration, Testing and Related documentation as they apply.\n\nIn `frontend/devops/README.md`, add or extend these parts:\n- **Business logic:** the agent team's screens and what they let the maintainer (U47) and the hosting engineer (U48) do, with the rules they show: [BR-F25-22](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md) to [BR-F25-30](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), [FL-F25-08](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md), [UC-F25-29](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-29-write-the-work-contract-of-a-ticket.md) to [UC-F25-37](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md), and [D567](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md).\n- **How it works:** step by step, each step linked to its file:\n  - routes and role guard: `src/router/routes.ts`, `src/router/requireRole.ts`;\n  - roles store: `src/stores/currentRoles.ts`;\n  - client: `src/api/agentTeam/`;\n  - screen state and shared components: `src/views/agentTeam/shared/`;\n  - the 14 views of `src/views/agentTeam/`;\n  - the catalogues of `src/locales/agentTeam/`;\n  - the Playwright tests of `e2e/agent-team/` against the images of `compose.e2e.yaml` ([D120](docs/specs/06-decisions/ux/d120-png-mockups.md)).\n- **Structure:** the tree of the new folders, one comment per entry.\n\nIn `frontend/README.md`, update what it says of `frontend/devops`.\n\nState what is not built yet and where it comes from (TKT-8), such as the service endpoints the screens read (T1.12, T1.15). Redraw both graphs with `python3 .claude/scripts/docs/readmes.py graph --folder frontend/devops` and `--folder frontend`. Also read [DevOps](docs/technical/operations/devops.md) and [Repository layout](docs/technical/architecture/repository-layout.md). Change no file outside this task.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder frontend/devops` and `python3 .claude/scripts/docs/readmes.py check --folder frontend` both print nothing.",
    "wave": 4
  },
  {
    "id": "K39",
    "title": "Draft pull request screen: primary text on var(--color-surface) instead of the undefined var(--color-on-primary) (plan change asked by the person)",
    "agent": "frontend-implementer",
    "depends_on": [
      "K31",
      "K13"
    ],
    "files": [
      "frontend/devops/src/views/agentTeam/draftPullRequest/DraftActions.vue",
      "frontend/devops/src/views/agentTeam/draftPullRequest/OwnerCard.vue"
    ],
    "brief": "Ticket T1.34 (docs/tickets/T1.34/TICKET.md), plan change approved by the person on 2026-12-02: frontend/devops/src/styles/tokens.css defines no --color-on-primary, so the primary buttons of S-F25-36 fail axe colour contrast. In DraftActions.vue (.draft-actions__button--primary, line ~66) and OwnerCard.vue (.owner-card__follow, line ~52), replace var(--color-on-primary) with var(--color-surface), as every other devops screen colours text on a primary background. Change nothing else. Do not change tokens.css or any test.",
    "done_when": "grep -rn 'color-on-primary' frontend/devops/src prints nothing; pnpm --filter ./frontend/devops run lint and typecheck pass; the S-F25-36 Playwright tests (e2e/agent-team/draft-pull-request) pass in light and dark with no accessibility violation.",
    "wave": 5
  }
]
```

</details>
