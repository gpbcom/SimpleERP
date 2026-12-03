# T1.32: Feature and bug work screens

**Status:** ✅ Done · **Ticket:** [TICKET.md](TICKET.md) · **Choices and trade-offs:** [IMPLEMENTATION.md](IMPLEMENTATION.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🔭 What it does

- Adds to the DevOps console four feature-request screens (Study, Spec pull request, SPECS feature, Spec checks) and four bug screens (Reproduce, Root cause, Fix pull request, PRODUCT ticket).
- Adds six lists of the agents' records: study notes, agent pull requests, agent tickets, reproductions, spec check reports and SPECS features.
- Every screen is read-only: it shows what the agents did and never writes. It has loading, error, empty, offline and read-only states.
- Logs and health data are shown masked, and a SPECS feature with its approval label on is shown in Backlog, never Ready (BR-F25-07).
- Every screen and list has a Playwright test in every state, in light and dark, in English and French, and on a phone.

## ⚙️ How it works

1. **Menu and routes:** the six lists get menu items in [`../../../frontend/devops/src/navigation/items.ts:47-52`](../../../frontend/devops/src/navigation/items.ts#L47-L52) and routes from [`../../../frontend/devops/src/router/routes.ts:121`](../../../frontend/devops/src/router/routes.ts#L121), then the record routes such as [`../../../frontend/devops/src/router/routes.ts:157`](../../../frontend/devops/src/router/routes.ts#L157) and the root cause route [`../../../frontend/devops/src/router/routes.ts:199`](../../../frontend/devops/src/router/routes.ts#L199). Each route loads its view lazily.
2. **Read-only client:** [`../../../frontend/devops/src/api/work/workClient.ts:43`](../../../frontend/devops/src/api/work/workClient.ts#L43) builds a client that only sends GET. [`read`](../../../frontend/devops/src/api/work/workClient.ts#L53) retries once on a network failure or a 5xx, answers null on a 404 and throws a typed error otherwise. The shared instance is at [`../../../frontend/devops/src/api/work/workClient.ts:86`](../../../frontend/devops/src/api/work/workClient.ts#L86); the record types are in [`../../../frontend/devops/src/api/work/workTypes.ts`](../../../frontend/devops/src/api/work/workTypes.ts).
3. **List view:** each list view is a thin file under [`../../../frontend/devops/src/views/work/lists/`](../../../frontend/devops/src/views/work/lists/StudyNotesListView.vue) that gives its columns, facets and resource to [`../../../frontend/devops/src/work/WorkListView.vue`](../../../frontend/devops/src/work/WorkListView.vue). That component loads the page through the client and computes its state (loading, error, selected, empty, no-result, filtered, listed) in [`../../../frontend/devops/src/work/WorkListView.vue:89-95`](../../../frontend/devops/src/work/WorkListView.vue#L89-L95).
4. **Screen frame:** each record screen under [`../../../frontend/devops/src/views/work/bugs/`](../../../frontend/devops/src/views/work/bugs/ReproduceView.vue) or [`../../../frontend/devops/src/views/work/feature-requests/`](../../../frontend/devops/src/views/work/featureRequests/StudyView.vue) wraps its content in [`../../../frontend/devops/src/work/WorkScreenFrame.vue`](../../../frontend/devops/src/work/WorkScreenFrame.vue). Its `run` at [`../../../frontend/devops/src/work/WorkScreenFrame.vue:52`](../../../frontend/devops/src/work/WorkScreenFrame.vue#L52) loads the record and drops a stale answer. The `state` computed at [`../../../frontend/devops/src/work/WorkScreenFrame.vue:41-47`](../../../frontend/devops/src/work/WorkScreenFrame.vue#L41-L47) gives the six `data-screen-state` values, and [`showReadOnly`](../../../frontend/devops/src/work/WorkScreenFrame.vue#L50) shows the lock only when the record is read-only.
5. **Offline:** [`../../../frontend/devops/src/network/useOnline.ts:4`](../../../frontend/devops/src/network/useOnline.ts#L4) follows the browser's online and offline events, so the frame shows its offline state.
6. **Masking and badges:** [`../../../frontend/devops/src/work/MaskedText.vue`](../../../frontend/devops/src/work/MaskedText.vue) shows a masked log as masked text (BR-F25-04, BR-F25-13), used for example at [`../../../frontend/devops/src/views/work/bugs/ReproduceView.vue:65`](../../../frontend/devops/src/views/work/bugs/ReproduceView.vue#L65). [`../../../frontend/devops/src/components/shared/StateBadge.vue`](../../../frontend/devops/src/components/shared/StateBadge.vue) draws the state of a record.
7. **Approval before Ready:** [`boardStatusOf`](../../../frontend/devops/src/work/boardStatus.ts#L9) returns Backlog while the approval label is on, and the API's status once it is removed (BR-F25-07).
8. **Tests:** the stand-in helper of [`../../../frontend/devops/e2e/fixtures/work.ts:28`](../../../frontend/devops/e2e/fixtures/work.ts#L28) stubs the console API with `page.route`, and each screen has its own file in [`../../../frontend/devops/e2e/work/`](../../../frontend/devops/e2e/work/lists/study-notes.e2e.ts). The unit tests are in [`../../../frontend/devops/tests/work/`](../../../frontend/devops/tests/work/WorkScreenFrame.spec.ts) and [`../../../frontend/devops/tests/api/work/workClient.test.ts`](../../../frontend/devops/tests/api/work/workClient.test.ts).

## 🧱 Files and lines changed

<!-- changes -->
| File | Change | Lines in the new version | Added | Removed |
| --- | --- | --- | --- | --- |
| [`frontend/README.md`](../../../frontend/README.md) | Modified | [28](../../../frontend/README.md#L28), [53](../../../frontend/README.md#L53), [143](../../../frontend/README.md#L143) | +3 | −3 |
| [`frontend/devops/.graphify/GRAPH_REPORT.md`](../../../frontend/devops/.graphify/GRAPH_REPORT.md) | Modified | 🔄 generated | +252 | −231 |
| [`frontend/devops/.graphify/graph.svg`](../../../frontend/devops/.graphify/graph.svg) | Modified | 🔄 generated | +26286 | −21225 |
| [`frontend/devops/README.md`](../../../frontend/devops/README.md) | Modified | [32-34](../../../frontend/devops/README.md#L32), [75-76](../../../frontend/devops/README.md#L75), [115-147](../../../frontend/devops/README.md#L115), [294-336](../../../frontend/devops/README.md#L294), [354-355](../../../frontend/devops/README.md#L354), [359](../../../frontend/devops/README.md#L359), [380](../../../frontend/devops/README.md#L380), [388-389](../../../frontend/devops/README.md#L388), [391](../../../frontend/devops/README.md#L391), [429-431](../../../frontend/devops/README.md#L429) | +91 | −3 |
| [`frontend/devops/e2e/fixtures/work.ts`](../../../frontend/devops/e2e/fixtures/work.ts) | Added | [1-65](../../../frontend/devops/e2e/fixtures/work.ts#L1) | +65 | −0 |
| [`frontend/devops/e2e/intake/report-a-bug.e2e.ts`](../../../frontend/devops/e2e/intake/report-a-bug.e2e.ts) | Modified | [44](../../../frontend/devops/e2e/intake/report-a-bug.e2e.ts#L44) | +1 | −0 |
| [`frontend/devops/e2e/work/bugs/fix-pull-request.e2e.ts`](../../../frontend/devops/e2e/work/bugs/fix-pull-request.e2e.ts) | Added | [1-183](../../../frontend/devops/e2e/work/bugs/fix-pull-request.e2e.ts#L1) | +183 | −0 |
| [`frontend/devops/e2e/work/bugs/product-ticket.e2e.ts`](../../../frontend/devops/e2e/work/bugs/product-ticket.e2e.ts) | Added | [1-171](../../../frontend/devops/e2e/work/bugs/product-ticket.e2e.ts#L1) | +171 | −0 |
| [`frontend/devops/e2e/work/bugs/reproduce.e2e.ts`](../../../frontend/devops/e2e/work/bugs/reproduce.e2e.ts) | Added | [1-154](../../../frontend/devops/e2e/work/bugs/reproduce.e2e.ts#L1) | +154 | −0 |
| [`frontend/devops/e2e/work/bugs/root-cause.e2e.ts`](../../../frontend/devops/e2e/work/bugs/root-cause.e2e.ts) | Added | [1-101](../../../frontend/devops/e2e/work/bugs/root-cause.e2e.ts#L1) | +101 | −0 |
| [`frontend/devops/e2e/work/feature-requests/spec-checks.e2e.ts`](../../../frontend/devops/e2e/work/feature-requests/spec-checks.e2e.ts) | Added | [1-129](../../../frontend/devops/e2e/work/feature-requests/spec-checks.e2e.ts#L1) | +129 | −0 |
| [`frontend/devops/e2e/work/feature-requests/spec-pull-request.e2e.ts`](../../../frontend/devops/e2e/work/feature-requests/spec-pull-request.e2e.ts) | Added | [1-175](../../../frontend/devops/e2e/work/feature-requests/spec-pull-request.e2e.ts#L1) | +175 | −0 |
| [`frontend/devops/e2e/work/feature-requests/specs-feature.e2e.ts`](../../../frontend/devops/e2e/work/feature-requests/specs-feature.e2e.ts) | Added | [1-176](../../../frontend/devops/e2e/work/feature-requests/specs-feature.e2e.ts#L1) | +176 | −0 |
| [`frontend/devops/e2e/work/feature-requests/study.e2e.ts`](../../../frontend/devops/e2e/work/feature-requests/study.e2e.ts) | Added | [1-138](../../../frontend/devops/e2e/work/feature-requests/study.e2e.ts#L1) | +138 | −0 |
| [`frontend/devops/e2e/work/lists/agent-pull-requests.e2e.ts`](../../../frontend/devops/e2e/work/lists/agent-pull-requests.e2e.ts) | Added | [1-273](../../../frontend/devops/e2e/work/lists/agent-pull-requests.e2e.ts#L1) | +273 | −0 |
| [`frontend/devops/e2e/work/lists/agent-tickets.e2e.ts`](../../../frontend/devops/e2e/work/lists/agent-tickets.e2e.ts) | Added | [1-262](../../../frontend/devops/e2e/work/lists/agent-tickets.e2e.ts#L1) | +262 | −0 |
| [`frontend/devops/e2e/work/lists/reproductions.e2e.ts`](../../../frontend/devops/e2e/work/lists/reproductions.e2e.ts) | Added | [1-334](../../../frontend/devops/e2e/work/lists/reproductions.e2e.ts#L1) | +334 | −0 |
| [`frontend/devops/e2e/work/lists/spec-check-reports.e2e.ts`](../../../frontend/devops/e2e/work/lists/spec-check-reports.e2e.ts) | Added | [1-341](../../../frontend/devops/e2e/work/lists/spec-check-reports.e2e.ts#L1) | +341 | −0 |
| [`frontend/devops/e2e/work/lists/specs-features.e2e.ts`](../../../frontend/devops/e2e/work/lists/specs-features.e2e.ts) | Added | [1-419](../../../frontend/devops/e2e/work/lists/specs-features.e2e.ts#L1) | +419 | −0 |
| [`frontend/devops/e2e/work/lists/study-notes.e2e.ts`](../../../frontend/devops/e2e/work/lists/study-notes.e2e.ts) | Added | [1-253](../../../frontend/devops/e2e/work/lists/study-notes.e2e.ts#L1) | +253 | −0 |
| [`frontend/devops/src/api/work/workClient.ts`](../../../frontend/devops/src/api/work/workClient.ts) | Added | [1-86](../../../frontend/devops/src/api/work/workClient.ts#L1) | +86 | −0 |
| [`frontend/devops/src/api/work/workTypes.ts`](../../../frontend/devops/src/api/work/workTypes.ts) | Added | [1-118](../../../frontend/devops/src/api/work/workTypes.ts#L1) | +118 | −0 |
| [`frontend/devops/src/locales/work/work.en.json`](../../../frontend/devops/src/locales/work/work.en.json) | Added | [1-297](../../../frontend/devops/src/locales/work/work.en.json#L1) | +297 | −0 |
| [`frontend/devops/src/locales/work/work.fr.json`](../../../frontend/devops/src/locales/work/work.fr.json) | Added | [1-297](../../../frontend/devops/src/locales/work/work.fr.json#L1) | +297 | −0 |
| [`frontend/devops/src/navigation/items.ts`](../../../frontend/devops/src/navigation/items.ts) | Modified | [3](../../../frontend/devops/src/navigation/items.ts#L3), [7](../../../frontend/devops/src/navigation/items.ts#L7), [9](../../../frontend/devops/src/navigation/items.ts#L9), [13-14](../../../frontend/devops/src/navigation/items.ts#L13), [47-52](../../../frontend/devops/src/navigation/items.ts#L47) | +11 | −0 |
| [`frontend/devops/src/router/routes.ts`](../../../frontend/devops/src/router/routes.ts) | Modified | [120-203](../../../frontend/devops/src/router/routes.ts#L120) | +84 | −0 |
| [`frontend/devops/src/shell/AppShell.vue`](../../../frontend/devops/src/shell/AppShell.vue) | Modified | [88](../../../frontend/devops/src/shell/AppShell.vue#L88), [122](../../../frontend/devops/src/shell/AppShell.vue#L122), [127](../../../frontend/devops/src/shell/AppShell.vue#L127) | +3 | −2 |
| [`frontend/devops/src/views/work/bugs/FixPullRequestView.vue`](../../../frontend/devops/src/views/work/bugs/FixPullRequestView.vue) | Added | [1-152](../../../frontend/devops/src/views/work/bugs/FixPullRequestView.vue#L1) | +152 | −0 |
| [`frontend/devops/src/views/work/bugs/ProductTicketView.vue`](../../../frontend/devops/src/views/work/bugs/ProductTicketView.vue) | Added | [1-123](../../../frontend/devops/src/views/work/bugs/ProductTicketView.vue#L1) | +123 | −0 |
| [`frontend/devops/src/views/work/bugs/ReproduceView.vue`](../../../frontend/devops/src/views/work/bugs/ReproduceView.vue) | Added | [1-107](../../../frontend/devops/src/views/work/bugs/ReproduceView.vue#L1) | +107 | −0 |
| [`frontend/devops/src/views/work/bugs/RootCauseView.vue`](../../../frontend/devops/src/views/work/bugs/RootCauseView.vue) | Added | [1-81](../../../frontend/devops/src/views/work/bugs/RootCauseView.vue#L1) | +81 | −0 |
| [`frontend/devops/src/views/work/featureRequests/SpecChecksView.vue`](../../../frontend/devops/src/views/work/featureRequests/SpecChecksView.vue) | Added | [1-116](../../../frontend/devops/src/views/work/featureRequests/SpecChecksView.vue#L1) | +116 | −0 |
| [`frontend/devops/src/views/work/featureRequests/SpecPullRequestView.vue`](../../../frontend/devops/src/views/work/featureRequests/SpecPullRequestView.vue) | Added | [1-130](../../../frontend/devops/src/views/work/featureRequests/SpecPullRequestView.vue#L1) | +130 | −0 |
| [`frontend/devops/src/views/work/featureRequests/SpecsFeatureView.vue`](../../../frontend/devops/src/views/work/featureRequests/SpecsFeatureView.vue) | Added | [1-127](../../../frontend/devops/src/views/work/featureRequests/SpecsFeatureView.vue#L1) | +127 | −0 |
| [`frontend/devops/src/views/work/featureRequests/StudyView.vue`](../../../frontend/devops/src/views/work/featureRequests/StudyView.vue) | Added | [1-99](../../../frontend/devops/src/views/work/featureRequests/StudyView.vue#L1) | +99 | −0 |
| [`frontend/devops/src/views/work/lists/AgentPullRequestsListView.vue`](../../../frontend/devops/src/views/work/lists/AgentPullRequestsListView.vue) | Added | [1-33](../../../frontend/devops/src/views/work/lists/AgentPullRequestsListView.vue#L1) | +33 | −0 |
| [`frontend/devops/src/views/work/lists/AgentTicketsListView.vue`](../../../frontend/devops/src/views/work/lists/AgentTicketsListView.vue) | Added | [1-27](../../../frontend/devops/src/views/work/lists/AgentTicketsListView.vue#L1) | +27 | −0 |
| [`frontend/devops/src/views/work/lists/ReproductionsListView.vue`](../../../frontend/devops/src/views/work/lists/ReproductionsListView.vue) | Added | [1-29](../../../frontend/devops/src/views/work/lists/ReproductionsListView.vue#L1) | +29 | −0 |
| [`frontend/devops/src/views/work/lists/SpecCheckReportsListView.vue`](../../../frontend/devops/src/views/work/lists/SpecCheckReportsListView.vue) | Added | [1-65](../../../frontend/devops/src/views/work/lists/SpecCheckReportsListView.vue#L1) | +65 | −0 |
| [`frontend/devops/src/views/work/lists/SpecsFeaturesListView.vue`](../../../frontend/devops/src/views/work/lists/SpecsFeaturesListView.vue) | Added | [1-34](../../../frontend/devops/src/views/work/lists/SpecsFeaturesListView.vue#L1) | +34 | −0 |
| [`frontend/devops/src/views/work/lists/StudyNotesListView.vue`](../../../frontend/devops/src/views/work/lists/StudyNotesListView.vue) | Added | [1-29](../../../frontend/devops/src/views/work/lists/StudyNotesListView.vue#L1) | +29 | −0 |
| [`frontend/devops/src/work/MaskedText.vue`](../../../frontend/devops/src/work/MaskedText.vue) | Added | [1-24](../../../frontend/devops/src/work/MaskedText.vue#L1) | +24 | −0 |
| [`frontend/devops/src/components/shared/StateBadge.vue`](../../../frontend/devops/src/components/shared/StateBadge.vue) | Added | [1-22](../../../frontend/devops/src/components/shared/StateBadge.vue#L1) | +22 | −0 |
| [`frontend/devops/src/work/WorkListView.vue`](../../../frontend/devops/src/work/WorkListView.vue) | Added | [1-613](../../../frontend/devops/src/work/WorkListView.vue#L1) | +613 | −0 |
| [`frontend/devops/src/work/WorkScreenFrame.vue`](../../../frontend/devops/src/work/WorkScreenFrame.vue) | Added | [1-140](../../../frontend/devops/src/work/WorkScreenFrame.vue#L1) | +140 | −0 |
| [`frontend/devops/src/work/boardStatus.ts`](../../../frontend/devops/src/work/boardStatus.ts) | Added | [1-11](../../../frontend/devops/src/work/boardStatus.ts#L1) | +11 | −0 |
| [`frontend/devops/src/network/useOnline.ts`](../../../frontend/devops/src/network/useOnline.ts) | Added | [1-23](../../../frontend/devops/src/network/useOnline.ts#L1) | +23 | −0 |
| [`frontend/devops/src/work/workListTypes.ts`](../../../frontend/devops/src/work/workListTypes.ts) | Added | [1-20](../../../frontend/devops/src/work/workListTypes.ts#L1) | +20 | −0 |
| [`frontend/devops/tests/api/work/standInConsole.ts`](../../../frontend/devops/tests/api/work/standInConsole.ts) | Added | [1-59](../../../frontend/devops/tests/api/work/standInConsole.ts#L1) | +59 | −0 |
| [`frontend/devops/tests/api/work/workClient.test.ts`](../../../frontend/devops/tests/api/work/workClient.test.ts) | Added | [1-131](../../../frontend/devops/tests/api/work/workClient.test.ts#L1) | +131 | −0 |
| [`frontend/devops/tests/work/MaskedText.spec.ts`](../../../frontend/devops/tests/work/MaskedText.spec.ts) | Added | [1-31](../../../frontend/devops/tests/work/MaskedText.spec.ts#L1) | +31 | −0 |
| [`frontend/devops/tests/components/shared/StateBadge.spec.ts`](../../../frontend/devops/tests/components/shared/StateBadge.spec.ts) | Added | [1-27](../../../frontend/devops/tests/components/shared/StateBadge.spec.ts#L1) | +27 | −0 |
| [`frontend/devops/tests/work/WorkListView.spec.ts`](../../../frontend/devops/tests/work/WorkListView.spec.ts) | Added | [1-288](../../../frontend/devops/tests/work/WorkListView.spec.ts#L1) | +288 | −0 |
| [`frontend/devops/tests/work/WorkScreenFrame.spec.ts`](../../../frontend/devops/tests/work/WorkScreenFrame.spec.ts) | Added | [1-186](../../../frontend/devops/tests/work/WorkScreenFrame.spec.ts#L1) | +186 | −0 |
| [`frontend/devops/tests/work/boardStatus.spec.ts`](../../../frontend/devops/tests/work/boardStatus.spec.ts) | Added | [1-17](../../../frontend/devops/tests/work/boardStatus.spec.ts#L1) | +17 | −0 |
| [`frontend/devops/tests/network/useOnline.test.ts`](../../../frontend/devops/tests/network/useOnline.test.ts) | Added | [1-99](../../../frontend/devops/tests/network/useOnline.test.ts#L1) | +56 | −0 |
| **56 files** | | | **+33503** | **−21464** |
<!-- /changes -->

- [`../../../frontend/devops/src/work/`](../../../frontend/devops/src/work/WorkScreenFrame.vue) (new): the shared frame, list view, masked text, badge, online hook and board status described above.
- [`../../../frontend/devops/src/views/work/`](../../../frontend/devops/src/views/work/lists/StudyNotesListView.vue) (new): the eight screens and six lists, one view each.
- [`../../../frontend/devops/src/api/work/`](../../../frontend/devops/src/api/work/workClient.ts) (new): the read-only client and its types.
- [`../../../frontend/devops/src/locales/work/work.en.json`](../../../frontend/devops/src/locales/work/work.en.json) and [`../../../frontend/devops/src/locales/work/work.fr.json`](../../../frontend/devops/src/locales/work/work.fr.json): the texts of the work screens in both languages.
- [`../../../frontend/devops/src/router/routes.ts`](../../../frontend/devops/src/router/routes.ts#L121) and [`../../../frontend/devops/src/navigation/items.ts`](../../../frontend/devops/src/navigation/items.ts#L47-L52): the new routes and menu items.
- [`../../../frontend/devops/src/shell/AppShell.vue`](../../../frontend/devops/src/shell/AppShell.vue#L88): the grid columns become `minmax(0, 1fr)` at lines [`88`](../../../frontend/devops/src/shell/AppShell.vue#L88) and [`127`](../../../frontend/devops/src/shell/AppShell.vue#L127), and `.content` gets `min-width: 0` at [`122`](../../../frontend/devops/src/shell/AppShell.vue#L122), so a wide table scrolls inside its box on a phone instead of widening the page.
- [`../../../frontend/devops/e2e/work/`](../../../frontend/devops/e2e/work/lists/study-notes.e2e.ts), [`../../../frontend/devops/e2e/fixtures/work.ts`](../../../frontend/devops/e2e/fixtures/work.ts) and [`../../../frontend/devops/e2e/intake/report-a-bug.e2e.ts`](../../../frontend/devops/e2e/intake/report-a-bug.e2e.ts): the Playwright tests of the fourteen screens and the shared stub helper.
- [`../../../frontend/devops/tests/`](../../../frontend/devops/tests/work/WorkListView.spec.ts): the Vitest tests of the client and the frame pieces.
- [`../../../frontend/devops/README.md`](../../../frontend/devops/README.md), [`frontend/README.md`](../../../frontend/README.md), [`../../../frontend/devops/.graphify/GRAPH_REPORT.md`](../../../frontend/devops/.graphify/GRAPH_REPORT.md) and [`../../../frontend/devops/.graphify/graph.svg`](../../../frontend/devops/.graphify/graph.svg): the folder's documentation and its redrawn code graph (TKT-29). The README's corrected claims are at lines [`34`](../../../frontend/devops/README.md#L34), [`129-130`](../../../frontend/devops/README.md#L129-L130) and [`320-323`](../../../frontend/devops/README.md#L320-L323).

## 🧪 How to test it

```bash
pnpm --filter ./frontend/devops run lint
pnpm --filter ./frontend/devops run typecheck
pnpm --filter ./frontend/devops run test
python3 .claude/scripts/docs/readmes.py check
```

The Playwright tests run against the image started by [`compose.e2e.yaml`](../../../compose.e2e.yaml), as the evidence below shows.

## 🔗 Evidence

- [Lint](tests-evidences/lint.txt), [type check](tests-evidences/typecheck.txt): the checks of the devops front end.
- [Unit tests](tests-evidences/test.txt): 39 files, 525 tests passed.
- [Playwright, devops](tests-evidences/playwright-frontend-devops.txt): 1484 passed, 2 skipped. [Playwright, back office](tests-evidences/playwright-frontend-backoffice.txt) and the install logs [devops](tests-evidences/playwright-install-frontend-devops.txt), [back office](tests-evidences/playwright-install-frontend-backoffice.txt).
- [Image build](tests-evidences/docker-build-frontend-devops.txt), [compose start](tests-evidences/compose-up.txt) and [Trivy scan](tests-evidences/trivy-frontend-devops.txt).
- [README check](tests-evidences/readmes.txt), [ticket references](tests-evidences/ticket-refs.txt), [structure](tests-evidences/structure-with-open-tickets.txt), [pnpm install](tests-evidences/pnpm-install.txt), [onto develop](tests-evidences/onto-develop.txt) and [plan view](tests-evidences/plan-view.txt).

## 📝 Assumptions accepted

None.

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| [`ReproduceView.vue`](../../../frontend/devops/src/views/work/bugs/ReproduceView.vue), [`RootCauseView.vue`](../../../frontend/devops/src/views/work/bugs/RootCauseView.vue), [`reproduce.e2e.ts`](../../../frontend/devops/e2e/work/bugs/reproduce.e2e.ts), [`root-cause.e2e.ts`](../../../frontend/devops/e2e/work/bugs/root-cause.e2e.ts) | Nothing in the console links to S-F25-09 (`/reproductions/:id/root-cause`) or S-F25-10 (`/agent-pull-requests/:id/fix`). They open only by typed URL, and the e2e tests reach them with `page.goto`. Add a link from Reproduce to its root cause, and from Root cause (or the reproduction) to its fix pull request, each with a test. The screen pages give only "DevOps agents in the menu" as the entry. |
| [`RootCauseView.vue`](../../../frontend/devops/src/views/work/bugs/RootCauseView.vue), [`ProductTicketView.vue`](../../../frontend/devops/src/views/work/bugs/ProductTicketView.vue), [`FixPullRequestView.vue`](../../../frontend/devops/src/views/work/bugs/FixPullRequestView.vue), [`SpecPullRequestView.vue`](../../../frontend/devops/src/views/work/featureRequests/SpecPullRequestView.vue), [`SpecsFeatureView.vue`](../../../frontend/devops/src/views/work/featureRequests/SpecsFeatureView.vue) | URLs read from the API (`record.url`, `location.url`, `link.url`) are bound straight into `:href`. Vue does not filter `javascript:` URLs, and these records are written by agents, some from customer input. Allow only http(s) URLs, through one shared helper, with a unit test. |
| [`SpecsFeatureView.vue`](../../../frontend/devops/src/views/work/featureRequests/SpecsFeatureView.vue#L12) | The GitHub repository URL is hard-coded as a constant (`REPOSITORY_URL`). Read it from the record or the configuration. Internal links use a plain `<a href>`, which reloads the whole page. Use `RouterLink`. |
| [`workClient.ts`](../../../frontend/devops/src/api/work/workClient.ts), [`FixPullRequestView.vue`](../../../frontend/devops/src/views/work/bugs/FixPullRequestView.vue), [`SpecsFeatureView.vue`](../../../frontend/devops/src/views/work/featureRequests/SpecsFeatureView.vue), [`SpecPullRequestView.vue`](../../../frontend/devops/src/views/work/featureRequests/SpecPullRequestView.vue) | Some views use the shared `workClient` and others call `createWorkClient()` in each component. Use the shared instance everywhere. |
| [`README.md`](../../../frontend/devops/README.md) | The rewritten lines (the status callout at line 34, the BR-F25-07 bullet at lines 129-130, the screen-frame step at lines 321-323) run past the 120-column wrap the rest of the README keeps. Rewrap them. Wording only. |
