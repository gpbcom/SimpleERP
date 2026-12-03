# T1.33: Governance screens

**Status:** ✅ Done · **Ticket:** [TICKET.md](TICKET.md) · **Choices and trade-offs:** [IMPLEMENTATION.md](IMPLEMENTATION.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🔭 What it does

- The DevOps console gets the five governance screens of F25 (Approvals, Revisions, Agent rights, Agent costs, Agent quality) and the two lists (Approvals, Agent runs).
- Only a maintainer sees Approve and Refuse. The hosting engineer reads the approvals, and edits the rights. The quality screen is the maintainer's.
- Each screen shows its states (normal, empty, loading, error, read-only, offline), and a Playwright test covers each screen and list.

## ⚙️ How it works

1. **Routes and role guard:** seven routes are appended, each with its `meta.roles`, in [`frontend/devops/src/router/routes.ts:205-245`](../../../frontend/devops/src/router/routes.ts#L205-L245). The existing guard [`requireRole.ts:7`](../../../frontend/devops/src/router/requireRole.ts#L7) sends a user without one of the roles to `home`.
2. **Menu:** six items (no item for the review route) with the same roles, in [`items.ts:59-64`](../../../frontend/devops/src/navigation/items.ts#L59-L64).
3. **Clients:** each kind of call has its own client, with one retry of a network failure and the typed error of `toApiError`: [`approvalClient.ts`](../../../frontend/devops/src/api/approval/approvalClient.ts), [`revisionClient.ts`](../../../frontend/devops/src/api/agentPullRequest/revisionClient.ts), [`agentRightClient.ts`](../../../frontend/devops/src/api/agentRun/agentRightClient.ts), [`agentCostClient.ts`](../../../frontend/devops/src/api/agentRun/agentCostClient.ts) and [`agentQualityClient.ts`](../../../frontend/devops/src/api/agentRun/agentQualityClient.ts).
4. **Frame and load:** each view gives its `load` function to `WorkScreenFrame`, which shows loading, error, empty, read-only and offline. `load` reads the roles and sets `readOnly`, for example [`ApprovalsView.vue:32-37`](../../../frontend/devops/src/views/approval/ApprovalsView.vue#L32-L37) (maintainer) and [`AgentRightsView.vue:59-71`](../../../frontend/devops/src/views/agentRun/AgentRightsView.vue#L59-L71) (hosting engineer).
5. **Approve and refuse:** Approve is disabled unless the spec checks passed ([`ApprovalsView.vue:52-54`](../../../frontend/devops/src/views/approval/ApprovalsView.vue#L52-L54)). The buttons show only when not read-only ([`ApprovalsView.vue:132`](../../../frontend/devops/src/views/approval/ApprovalsView.vue#L132)). The answer replaces the row ([`ApprovalsView.vue:60-70`](../../../frontend/devops/src/views/approval/ApprovalsView.vue#L60-L70)).
6. **Revisions:** the maintainer's comment is sent and the answer replaces the revision with its new round ([`RevisionsView.vue:50-63`](../../../frontend/devops/src/views/agentPullRequest/RevisionsView.vue#L50-L63)). The form shows only when not read-only ([`RevisionsView.vue:133`](../../../frontend/devops/src/views/agentPullRequest/RevisionsView.vue#L133)). The owner reads only.
7. **Rights:** the two maps `granted` and `saved` hold the state ([`AgentRightsView.vue:31-33`](../../../frontend/devops/src/views/agentRun/AgentRightsView.vue#L31-L33)). [`save`](../../../frontend/devops/src/views/agentRun/AgentRightsView.vue#L87-L110) sends one change per toggled permission, one after the other, and a refused one reverts and is marked refused (a merge right is refused by the service). [`AgentRightsEditor.vue`](../../../frontend/devops/src/views/agentRun/AgentRightsEditor.vue) draws the toggles, and the audit is read with a kind filter and paging ([`AgentRightsView.vue:47-57`](../../../frontend/devops/src/views/agentRun/AgentRightsView.vue#L47-L57)). The frame is remounted by `:key="repository"` ([`AgentRightsView.vue:124`](../../../frontend/devops/src/views/agentRun/AgentRightsView.vue#L124)).
8. **Costs:** costs and notices are read together, then one budget per request ([`AgentCostsView.vue:53-65`](../../../frontend/devops/src/views/agentRun/AgentCostsView.vue#L53-L65)). The budget state (warned, stopped) is written by [`stateText`](../../../frontend/devops/src/views/agentRun/AgentCostsView.vue#L33-L38).
9. **Quality:** [`AgentQualityView.vue:26`](../../../frontend/devops/src/views/approval/AgentQualityView.vue#L26) loads the figures. The first-time approval and the spec check pass rate show, with a "few runs" note ([`AgentQualityView.vue:136`](../../../frontend/devops/src/views/approval/AgentQualityView.vue#L136)).
10. **Lists:** the two lists reuse `WorkListView`: [`AgentRunsListView.vue`](../../../frontend/devops/src/views/agentRun/AgentRunsListView.vue) and [`ApprovalsListView.vue`](../../../frontend/devops/src/views/approval/ApprovalsListView.vue). `WorkListView` and its types gain the `amount` format for the cost column ([`workListTypes.ts:4`](../../../frontend/devops/src/work/workListTypes.ts#L4)).

```mermaid
flowchart LR
  Route[routes.ts and requireRole] --> View[Governance view]
  View --> Frame[WorkScreenFrame: states]
  View --> Client[Client with one retry]
  Client --> Service[DevOps service]
```

## 🧱 Files and lines changed

<!-- changes -->
| File | Change | Lines in the new version | Added | Removed |
| --- | --- | --- | --- | --- |
| [`frontend/devops/.graphify/GRAPH_REPORT.md`](../../../frontend/devops/.graphify/GRAPH_REPORT.md) | Modified | 🔄 generated | +267 | −223 |
| [`frontend/devops/.graphify/graph.svg`](../../../frontend/devops/.graphify/graph.svg) | Modified | 🔄 generated | +28668 | −24026 |
| [`frontend/devops/README.md`](../../../frontend/devops/README.md) | Modified | [34](../../../frontend/devops/README.md#L34), [77](../../../frontend/devops/README.md#L77), [177-208](../../../frontend/devops/README.md#L177), [286-320](../../../frontend/devops/README.md#L286), [433-435](../../../frontend/devops/README.md#L433), [453-456](../../../frontend/devops/README.md#L453), [467-469](../../../frontend/devops/README.md#L467) | +79 | −2 |
| [`frontend/devops/e2e/agentPullRequest/revisions.e2e.ts`](../../../frontend/devops/e2e/agentPullRequest/revisions.e2e.ts) | Added | [1-213](../../../frontend/devops/e2e/agentPullRequest/revisions.e2e.ts#L1) | +213 | −0 |
| [`frontend/devops/e2e/agentRun/agent-costs.e2e.ts`](../../../frontend/devops/e2e/agentRun/agent-costs.e2e.ts) | Added | [1-239](../../../frontend/devops/e2e/agentRun/agent-costs.e2e.ts#L1) | +239 | −0 |
| [`frontend/devops/e2e/agentRun/agent-rights.e2e.ts`](../../../frontend/devops/e2e/agentRun/agent-rights.e2e.ts) | Added | [1-362](../../../frontend/devops/e2e/agentRun/agent-rights.e2e.ts#L1) | +362 | −0 |
| [`frontend/devops/e2e/agentRun/agent-runs-list.e2e.ts`](../../../frontend/devops/e2e/agentRun/agent-runs-list.e2e.ts) | Added | [1-270](../../../frontend/devops/e2e/agentRun/agent-runs-list.e2e.ts#L1) | +270 | −0 |
| [`frontend/devops/e2e/approval/agent-quality.e2e.ts`](../../../frontend/devops/e2e/approval/agent-quality.e2e.ts) | Added | [1-209](../../../frontend/devops/e2e/approval/agent-quality.e2e.ts#L1) | +209 | −0 |
| [`frontend/devops/e2e/approval/approvals-list.e2e.ts`](../../../frontend/devops/e2e/approval/approvals-list.e2e.ts) | Added | [1-249](../../../frontend/devops/e2e/approval/approvals-list.e2e.ts#L1) | +249 | −0 |
| [`frontend/devops/e2e/approval/approvals.e2e.ts`](../../../frontend/devops/e2e/approval/approvals.e2e.ts) | Added | [1-204](../../../frontend/devops/e2e/approval/approvals.e2e.ts#L1) | +204 | −0 |
| [`frontend/devops/src/api/agentPullRequest/revisionClient.ts`](../../../frontend/devops/src/api/agentPullRequest/revisionClient.ts) | Added | [1-64](../../../frontend/devops/src/api/agentPullRequest/revisionClient.ts#L1) | +64 | −0 |
| [`frontend/devops/src/api/agentPullRequest/revisionTypes.ts`](../../../frontend/devops/src/api/agentPullRequest/revisionTypes.ts) | Added | [1-31](../../../frontend/devops/src/api/agentPullRequest/revisionTypes.ts#L1) | +31 | −0 |
| [`frontend/devops/src/api/agentRun/agentCostClient.ts`](../../../frontend/devops/src/api/agentRun/agentCostClient.ts) | Added | [1-82](../../../frontend/devops/src/api/agentRun/agentCostClient.ts#L1) | +82 | −0 |
| [`frontend/devops/src/api/agentRun/agentCostTypes.ts`](../../../frontend/devops/src/api/agentRun/agentCostTypes.ts) | Added | [1-63](../../../frontend/devops/src/api/agentRun/agentCostTypes.ts#L1) | +63 | −0 |
| [`frontend/devops/src/api/agentRun/agentQualityClient.ts`](../../../frontend/devops/src/api/agentRun/agentQualityClient.ts) | Added | [1-53](../../../frontend/devops/src/api/agentRun/agentQualityClient.ts#L1) | +53 | −0 |
| [`frontend/devops/src/api/agentRun/agentQualityTypes.ts`](../../../frontend/devops/src/api/agentRun/agentQualityTypes.ts) | Added | [1-36](../../../frontend/devops/src/api/agentRun/agentQualityTypes.ts#L1) | +36 | −0 |
| [`frontend/devops/src/api/agentRun/agentRightClient.ts`](../../../frontend/devops/src/api/agentRun/agentRightClient.ts) | Added | [1-82](../../../frontend/devops/src/api/agentRun/agentRightClient.ts#L1) | +82 | −0 |
| [`frontend/devops/src/api/agentRun/agentRightTypes.ts`](../../../frontend/devops/src/api/agentRun/agentRightTypes.ts) | Added | [1-77](../../../frontend/devops/src/api/agentRun/agentRightTypes.ts#L1) | +77 | −0 |
| [`frontend/devops/src/api/approval/approvalClient.ts`](../../../frontend/devops/src/api/approval/approvalClient.ts) | Added | [1-64](../../../frontend/devops/src/api/approval/approvalClient.ts#L1) | +64 | −0 |
| [`frontend/devops/src/api/approval/approvalTypes.ts`](../../../frontend/devops/src/api/approval/approvalTypes.ts) | Added | [1-21](../../../frontend/devops/src/api/approval/approvalTypes.ts#L1) | +21 | −0 |
| [`frontend/devops/src/api/work/workTypes.ts`](../../../frontend/devops/src/api/work/workTypes.ts) | Modified | [85-99](../../../frontend/devops/src/api/work/workTypes.ts#L85), [108-109](../../../frontend/devops/src/api/work/workTypes.ts#L108), [119-120](../../../frontend/devops/src/api/work/workTypes.ts#L119), [137](../../../frontend/devops/src/api/work/workTypes.ts#L137) | +20 | −0 |
| [`frontend/devops/src/locales/agentPullRequest/revisions.en.json`](../../../frontend/devops/src/locales/agentPullRequest/revisions.en.json) | Added | [1-30](../../../frontend/devops/src/locales/agentPullRequest/revisions.en.json#L1) | +30 | −0 |
| [`frontend/devops/src/locales/agentPullRequest/revisions.fr.json`](../../../frontend/devops/src/locales/agentPullRequest/revisions.fr.json) | Added | [1-30](../../../frontend/devops/src/locales/agentPullRequest/revisions.fr.json#L1) | +30 | −0 |
| [`frontend/devops/src/locales/agentRun/agentCosts.en.json`](../../../frontend/devops/src/locales/agentRun/agentCosts.en.json) | Added | [1-26](../../../frontend/devops/src/locales/agentRun/agentCosts.en.json#L1) | +26 | −0 |
| [`frontend/devops/src/locales/agentRun/agentCosts.fr.json`](../../../frontend/devops/src/locales/agentRun/agentCosts.fr.json) | Added | [1-26](../../../frontend/devops/src/locales/agentRun/agentCosts.fr.json#L1) | +26 | −0 |
| [`frontend/devops/src/locales/agentRun/agentRights.en.json`](../../../frontend/devops/src/locales/agentRun/agentRights.en.json) | Added | [1-44](../../../frontend/devops/src/locales/agentRun/agentRights.en.json#L1) | +44 | −0 |
| [`frontend/devops/src/locales/agentRun/agentRights.fr.json`](../../../frontend/devops/src/locales/agentRun/agentRights.fr.json) | Added | [1-44](../../../frontend/devops/src/locales/agentRun/agentRights.fr.json#L1) | +44 | −0 |
| [`frontend/devops/src/locales/agentRun/agentRuns.en.json`](../../../frontend/devops/src/locales/agentRun/agentRuns.en.json) | Added | [1-16](../../../frontend/devops/src/locales/agentRun/agentRuns.en.json#L1) | +16 | −0 |
| [`frontend/devops/src/locales/agentRun/agentRuns.fr.json`](../../../frontend/devops/src/locales/agentRun/agentRuns.fr.json) | Added | [1-16](../../../frontend/devops/src/locales/agentRun/agentRuns.fr.json#L1) | +16 | −0 |
| [`frontend/devops/src/locales/approval/agentQuality.en.json`](../../../frontend/devops/src/locales/approval/agentQuality.en.json) | Added | [1-26](../../../frontend/devops/src/locales/approval/agentQuality.en.json#L1) | +26 | −0 |
| [`frontend/devops/src/locales/approval/agentQuality.fr.json`](../../../frontend/devops/src/locales/approval/agentQuality.fr.json) | Added | [1-26](../../../frontend/devops/src/locales/approval/agentQuality.fr.json#L1) | +26 | −0 |
| [`frontend/devops/src/locales/approval/approvals.en.json`](../../../frontend/devops/src/locales/approval/approvals.en.json) | Added | [1-34](../../../frontend/devops/src/locales/approval/approvals.en.json#L1) | +34 | −0 |
| [`frontend/devops/src/locales/approval/approvals.fr.json`](../../../frontend/devops/src/locales/approval/approvals.fr.json) | Added | [1-34](../../../frontend/devops/src/locales/approval/approvals.fr.json#L1) | +34 | −0 |
| [`frontend/devops/src/navigation/items.ts`](../../../frontend/devops/src/navigation/items.ts) | Modified | [2-3](../../../frontend/devops/src/navigation/items.ts#L2), [7](../../../frontend/devops/src/navigation/items.ts#L7), [9](../../../frontend/devops/src/navigation/items.ts#L9), [18](../../../frontend/devops/src/navigation/items.ts#L18), [22](../../../frontend/devops/src/navigation/items.ts#L22), [59-64](../../../frontend/devops/src/navigation/items.ts#L59) | +12 | −0 |
| [`frontend/devops/src/router/routes.ts`](../../../frontend/devops/src/router/routes.ts) | Modified | [204-245](../../../frontend/devops/src/router/routes.ts#L204) | +42 | −0 |
| [`frontend/devops/src/views/agentPullRequest/RevisionsView.vue`](../../../frontend/devops/src/views/agentPullRequest/RevisionsView.vue) | Added | [1-175](../../../frontend/devops/src/views/agentPullRequest/RevisionsView.vue#L1) | +175 | −0 |
| [`frontend/devops/src/views/agentRun/AgentCostsView.vue`](../../../frontend/devops/src/views/agentRun/AgentCostsView.vue) | Added | [1-188](../../../frontend/devops/src/views/agentRun/AgentCostsView.vue#L1) | +188 | −0 |
| [`frontend/devops/src/views/agentRun/AgentRightsEditor.vue`](../../../frontend/devops/src/views/agentRun/AgentRightsEditor.vue) | Added | [1-98](../../../frontend/devops/src/views/agentRun/AgentRightsEditor.vue#L1) | +98 | −0 |
| [`frontend/devops/src/views/agentRun/AgentRightsView.vue`](../../../frontend/devops/src/views/agentRun/AgentRightsView.vue) | Added | [1-225](../../../frontend/devops/src/views/agentRun/AgentRightsView.vue#L1) | +225 | −0 |
| [`frontend/devops/src/views/agentRun/AgentRunsListView.vue`](../../../frontend/devops/src/views/agentRun/AgentRunsListView.vue) | Added | [1-33](../../../frontend/devops/src/views/agentRun/AgentRunsListView.vue#L1) | +33 | −0 |
| [`frontend/devops/src/views/approval/AgentQualityView.vue`](../../../frontend/devops/src/views/approval/AgentQualityView.vue) | Added | [1-186](../../../frontend/devops/src/views/approval/AgentQualityView.vue#L1) | +186 | −0 |
| [`frontend/devops/src/views/approval/ApprovalsListView.vue`](../../../frontend/devops/src/views/approval/ApprovalsListView.vue) | Added | [1-29](../../../frontend/devops/src/views/approval/ApprovalsListView.vue#L1) | +29 | −0 |
| [`frontend/devops/src/views/approval/ApprovalsView.vue`](../../../frontend/devops/src/views/approval/ApprovalsView.vue) | Added | [1-171](../../../frontend/devops/src/views/approval/ApprovalsView.vue#L1) | +171 | −0 |
| [`frontend/devops/src/work/WorkListView.vue`](../../../frontend/devops/src/work/WorkListView.vue) | Modified | [117-119](../../../frontend/devops/src/work/WorkListView.vue#L117), [195-199](../../../frontend/devops/src/work/WorkListView.vue#L195), [537](../../../frontend/devops/src/work/WorkListView.vue#L537), [561-565](../../../frontend/devops/src/work/WorkListView.vue#L561), [615-617](../../../frontend/devops/src/work/WorkListView.vue#L615) | +17 | −1 |
| [`frontend/devops/src/work/workListTypes.ts`](../../../frontend/devops/src/work/workListTypes.ts) | Modified | [4](../../../frontend/devops/src/work/workListTypes.ts#L4), [13](../../../frontend/devops/src/work/workListTypes.ts#L13), [17](../../../frontend/devops/src/work/workListTypes.ts#L17) | +3 | −2 |
| [`frontend/devops/tests/api/agentPullRequest/revisionClient.spec.ts`](../../../frontend/devops/tests/api/agentPullRequest/revisionClient.spec.ts) | Added | [1-106](../../../frontend/devops/tests/api/agentPullRequest/revisionClient.spec.ts#L1) | +106 | −0 |
| [`frontend/devops/tests/api/agentRun/agentCostClient.spec.ts`](../../../frontend/devops/tests/api/agentRun/agentCostClient.spec.ts) | Added | [1-121](../../../frontend/devops/tests/api/agentRun/agentCostClient.spec.ts#L1) | +121 | −0 |
| [`frontend/devops/tests/api/agentRun/agentQualityClient.spec.ts`](../../../frontend/devops/tests/api/agentRun/agentQualityClient.spec.ts) | Added | [1-92](../../../frontend/devops/tests/api/agentRun/agentQualityClient.spec.ts#L1) | +92 | −0 |
| [`frontend/devops/tests/api/agentRun/agentRightClient.spec.ts`](../../../frontend/devops/tests/api/agentRun/agentRightClient.spec.ts) | Added | [1-142](../../../frontend/devops/tests/api/agentRun/agentRightClient.spec.ts#L1) | +142 | −0 |
| [`frontend/devops/tests/api/approval/approvalClient.spec.ts`](../../../frontend/devops/tests/api/approval/approvalClient.spec.ts) | Added | [1-119](../../../frontend/devops/tests/api/approval/approvalClient.spec.ts#L1) | +119 | −0 |
| [`frontend/devops/tests/navigation/governanceItems.spec.ts`](../../../frontend/devops/tests/navigation/governanceItems.spec.ts) | Added | [1-45](../../../frontend/devops/tests/navigation/governanceItems.spec.ts#L1) | +45 | −0 |
| [`frontend/devops/tests/router/governanceRoutes.spec.ts`](../../../frontend/devops/tests/router/governanceRoutes.spec.ts) | Added | [1-59](../../../frontend/devops/tests/router/governanceRoutes.spec.ts#L1) | +59 | −0 |
| [`frontend/devops/tests/work/WorkListView.spec.ts`](../../../frontend/devops/tests/work/WorkListView.spec.ts) | Modified | [16](../../../frontend/devops/tests/work/WorkListView.spec.ts#L16), [60-77](../../../frontend/devops/tests/work/WorkListView.spec.ts#L60), [93](../../../frontend/devops/tests/work/WorkListView.spec.ts#L93), [95](../../../frontend/devops/tests/work/WorkListView.spec.ts#L95), [306-327](../../../frontend/devops/tests/work/WorkListView.spec.ts#L306) | +43 | −3 |
| **53 files** | | | **+33611** | **−24257** |
<!-- /changes -->

- [`frontend/devops/src/router/routes.ts`](../../../frontend/devops/src/router/routes.ts), lines [`205-245`](../../../frontend/devops/src/router/routes.ts#L205-L245): seven routes with their roles. [`items.ts`](../../../frontend/devops/src/navigation/items.ts), lines [`59-64`](../../../frontend/devops/src/navigation/items.ts#L59-L64): six menu items.
- [`frontend/devops/src/api/approval/`](../../../frontend/devops/src/api/approval/approvalClient.ts), [`agentPullRequest/`](../../../frontend/devops/src/api/agentPullRequest/revisionClient.ts) and [`agentRun/`](../../../frontend/devops/src/api/agentRun/agentRightClient.ts): five clients and their types. [`workTypes.ts`](../../../frontend/devops/src/api/work/workTypes.ts) gains the governance fields.
- [`frontend/devops/src/views/approval/`](../../../frontend/devops/src/views/approval/ApprovalsView.vue), [`agentPullRequest/`](../../../frontend/devops/src/views/agentPullRequest/RevisionsView.vue) and [`agentRun/`](../../../frontend/devops/src/views/agentRun/AgentRightsView.vue): the five screens, the two lists and the rights editor component.
- [`frontend/devops/src/work/WorkListView.vue`](../../../frontend/devops/src/work/WorkListView.vue) and [`workListTypes.ts`](../../../frontend/devops/src/work/workListTypes.ts): the `amount` column format for the agent runs list.
- [`frontend/devops/src/locales/`](../../../frontend/devops/src/locales/approval/approvals.en.json): English and French catalogues in `approval`, `agentRun` and `agentPullRequest`.
- [`frontend/devops/e2e/`](../../../frontend/devops/e2e/approval/approvals.e2e.ts) and [`tests/`](../../../frontend/devops/tests/api/approval/approvalClient.spec.ts): Playwright tests of every screen and list, unit tests of the clients, routes and menu items, and an updated [`WorkListView.spec.ts`](../../../frontend/devops/tests/work/WorkListView.spec.ts).
- [`frontend/devops/README.md`](../../../frontend/devops/README.md), lines [`177-208`](../../../frontend/devops/README.md#L177-L208) and [`286-320`](../../../frontend/devops/README.md#L286-L320): the governance rules and screens. The graph in [`.graphify/graph.svg`](../../../frontend/devops/.graphify/graph.svg) is redrawn.

## 🧪 How to test it

```bash
pnpm --filter ./frontend/devops run lint
pnpm --filter ./frontend/devops run typecheck
pnpm --filter ./frontend/devops run test
python3 .claude/scripts/docs/readmes.py check --folder frontend/devops
```

The Playwright suite runs against the real image started by [`compose.e2e.yaml`](../../../compose.e2e.yaml).

## 🔗 Evidence

- [Playwright, devops](tests-evidences/playwright-frontend-devops.txt): 1830 passed.
- [Playwright, backoffice](tests-evidences/playwright-frontend-backoffice.txt): 120 passed.
- [Lint](tests-evidences/lint.txt): 0 errors, 3 warnings.
- [Type check](tests-evidences/typecheck.txt): done.
- [Unit tests](tests-evidences/test.txt): devops 44 files passed.
- [Image scan](tests-evidences/trivy-frontend-devops.txt) and [image build](tests-evidences/docker-build-frontend-devops.txt).
- [README check](tests-evidences/readmes.txt): prints nothing.

## 📝 Assumptions accepted

- The services behind the screens (T1.09, T1.23, T1.25) are taken as built. That is conservative and in line with the roadmap graph.
- `frontend/devops` follows this repository's layout as the private repository's front end. The P1 page says so.
- The terse acceptance criteria of the use cases are written as given, with no behaviour added (TKT-8).
- The entities' lifecycles are not restated in TICKET.md. They stay in the screen pages.

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| [`AgentRightsView.vue`](../../../frontend/devops/src/views/agentRun/AgentRightsView.vue), [`agent-rights.e2e.ts`](../../../frontend/devops/e2e/agentRun/agent-rights.e2e.ts) | (K13) Show right-refused only for a 403 ApiError. Show any other failure in the error message pattern (ErrorMessage), and add one e2e case for it. |
| [`AgentRightsView.vue`](../../../frontend/devops/src/views/agentRun/AgentRightsView.vue) | (K13) Add a previous-page action when offset > 0. |
| [`AgentCostsView.vue`](../../../frontend/devops/src/views/agentRun/AgentCostsView.vue) | (K14) Once the service has a batch read, read the budgets in one call (or load them after the first paint), and add paging for more than 50 requests. This needs a service endpoint, so it is out of this ticket's scope. |
| [`revisionClient.ts`](../../../frontend/devops/src/api/agentPullRequest/revisionClient.ts), [`approvalClient.ts`](../../../frontend/devops/src/api/approval/approvalClient.ts) | (K08) Send an Idempotency-Key with the comment and approve/refuse POSTs, or skip the retry when the POST may have reached the service. Align the retry policy with BR-F3-32 across the console's clients in a separate ticket. |
| [`RevisionsView.vue`](../../../frontend/devops/src/views/agentPullRequest/RevisionsView.vue), [`ApprovalsView.vue`](../../../frontend/devops/src/views/approval/ApprovalsView.vue) | (K11, K12) Only bind href when the URL is http(s), for example https://github.com/. |
| [`items.ts`](../../../frontend/devops/src/navigation/items.ts) | (K16) Consider a read-only way in for the hosting engineer, or record it as an open question. |
| [`ApprovalsView.vue`](../../../frontend/devops/src/views/approval/ApprovalsView.vue) | (K11) Show the answered state, or drop the row once it is answered. |
| [`tests-evidences/readmes.txt`](tests-evidences/readmes.txt) | (K17) Re-run `readmes.py check --folder frontend --folder frontend/devops` with the next checks run so that the evidence is dated after the README fix. |
