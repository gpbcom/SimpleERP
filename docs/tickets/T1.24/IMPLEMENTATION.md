# T1.24: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- The three screens match their pages and mock-ups, in every state, tested with Playwright against the real image (TKT-21, [PLAN.md](PLAN.md) assumptions 9 and 10).
- The first page shows within 1 s and lists are paged on the server (D408, criterion 9 of [TICKET.md](TICKET.md)).
- The targets, the Late state and the read-only and unsure flags belong to the service (BR-F25-14, [PLAN.md](PLAN.md) assumptions 11 to 13).
- Every action is disabled offline and nothing is queued ([PLAN.md](PLAN.md) assumption 14 and the screen pages).
- No `/v1/triages` or `/v1/requests/{id}/duplicates` endpoint exists in `backend/devops` yet ([PLAN.md](PLAN.md) assumption 8).
- The accessibility scan (axe) runs on every Playwright test, in light and dark themes.
- The console is a closed service whose repository holds no skeleton ticket T1.09 plan ([PLAN.md](PLAN.md) assumptions 3, 6 and 7).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | Where the `/v1` contract comes from | An assumed contract, stood in with `page.route` | Wait for T1.11 and T1.16 | In production the screens get 404 until the service exists |
| [D2](#d2) | Who computes targets and Late | The service, the console only formats | Compute in the console from severity | The console cannot show a target the service does not send |
| [D3](#d3) | How the console reads API errors | Depend on `@simpleerp/api-client` for `toApiError` | Write its own error mapping | The closed console bundles an AGPL package |
| [D4](#d4) | Retry on a failed call | Once, on a network error or a 5xx, never on a 4xx | No retry, or several | One extra call under failure |
| [D5](#d5) | Offline and read-only actions | Refused in the store before any call | Queue them for later | Nothing done offline is kept |
| [D6](#d6) | Loading, offline and connection pieces | The ticket's own copies | Reuse T1.09's pieces | Duplicated code to merge later |
| [D7](#d7) | The Selected test and the axe scan | Press Escape before the scan | Disable the target-size rule, or click an item | The open menu is never scanned |
| [D8](#d8) | The back-office language test | Wait for the first nav item before asserting | Change the shared fixture, or disable axe, or fix styles | Each test must wait on its own |
| [D9](#d9) | The S-F25-L11 scope | Built without New, Tag, Delete, Export, Ask, chart | Build all its actions | Part of the page is missing |
| [D10](#d10) | The image build | `vue-tsc` and `vite` called directly | Keep `pnpm run build` | Image and script can drift |

## <a id="d1"></a>D1: Where the `/v1` contract comes from

**Chosen:** the contract fixed in [PLAN.md](PLAN.md) assumption 8, typed in [`frontend/devops/src/api/triages/triagesTypes.ts`](../../../frontend/devops/src/api/triages/triagesTypes.ts) and stood in by `page.route` · **Where:** [`frontend/devops/src/api/triages/triagesClient.ts:55`](../../../frontend/devops/src/api/triages/triagesClient.ts#L55) · **Source:** plan, accepted by the person

| Option | For | Against |
| --- | --- | --- |
| ✅ Assumed contract with stand-ins | Tests first can be written before the service. The states loading, error, read-only and offline are easy to force with `page.route` | In production the screens get 404 until T1.11 and T1.16 build the routes. The wire types already say strings where the stand-ins send numbers |
| Wait for T1.11 and T1.16 | No contract to align later | T1.24 could not be tested or delivered, and neither of them has a plan yet |

**Trade-off:** a contract that may change, in exchange for a testable front end now.

**Revisit when:** T1.11 and T1.16 publish their routes. The follow-up aligns the types.

## <a id="d2"></a>D2: Who computes targets and Late

**Chosen:** the service computes, the console formats · **Where:** [`frontend/devops/src/format/formatTarget.ts:28`](../../../frontend/devops/src/format/formatTarget.ts#L28), [`formatTimeLeft.ts:25`](../../../frontend/devops/src/format/formatTimeLeft.ts#L25) · **Source:** plan ([PLAN.md](PLAN.md) assumption 13)

| Option | For | Against |
| --- | --- | --- |
| ✅ Service computes | One source for BR-F25-14 (4 h and 2 d for critical and so on), so the board and the list agree. Changing severity recomputes on the server | A null target is all the console can show (`-` or "next release") |
| Console computes from severity | Works without the service's targets | Duplicates BR-F25-14 in the front end, and could disagree with the service on Late |

**Trade-off:** the console trusts the service for the Late badge, so acceptance 4 only shows what the stand-in sends.

**Revisit when:** the service exists and BR-F25-14 changes its values.

## <a id="d3"></a>D3: How the console reads API errors

**Chosen:** `toApiError` of `@simpleerp/api-client` · **Where:** [`frontend/devops/package.json:19`](../../../frontend/devops/package.json#L19), [`frontend/devops/src/api/triages/triagesClient.ts:87`](../../../frontend/devops/src/api/triages/triagesClient.ts#L87) · **Source:** plan change approved by the person

| Option | For | Against |
| --- | --- | --- |
| ✅ Use the shared package | The typed `ApiProblemError` and the D122 banner are the same as the back office. No second mapping to maintain | The closed console now bundles the AGPL package, and the image has to copy `frontend/packages/`. The README still says it is self-contained |
| Own error mapping | The console stays self-contained | A second implementation of the problem-detail mapping to keep in step |

**Trade-off:** the open-core boundary (D388) is crossed in the console's image.

**Revisit when:** the lawyer review of D388 ends, or the console moves to the private repository ([PLAN.md](PLAN.md) assumption 6). The README follow-up records this.

## <a id="d4"></a>D4: Retry on a failed call

**Chosen:** one retry, on a network failure or a 5xx, never on a 4xx · **Where:** [`frontend/devops/src/api/triages/triagesClient.ts:75-88`](../../../frontend/devops/src/api/triages/triagesClient.ts#L75-L88), [`duplicatesClient.ts:36`](../../../frontend/devops/src/api/duplicates/duplicatesClient.ts#L36) · **Source:** plan (UC-F25-04 and UC-F25-21 retry first, then D122)

| Option | For | Against |
| --- | --- | --- |
| ✅ One retry | Matches the use cases ("retried first, then the error") and BR-F3-32 as the plan reads it | A mutation sent twice if the first reached the service. Whether the endpoints are idempotent is not known |
| No retry | Never sends twice | Contradicts the use cases |

**Trade-off:** the POST and PATCH calls are retried as well. Whether that is safe depends on the service, which is an open point for T1.11.

**Revisit when:** the service states which calls are idempotent.

## <a id="d5"></a>D5: Offline and read-only actions

**Chosen:** the store refuses the action before any call · **Where:** [`frontend/devops/src/stores/triageBoard/triageBoard.ts:70`](../../../frontend/devops/src/stores/triageBoard/triageBoard.ts#L70), [`duplicates.ts:51`](../../../frontend/devops/src/stores/duplicates/duplicates.ts#L51) · **Source:** plan, the Offline state of the screen pages

| Option | For | Against |
| --- | --- | --- |
| ✅ Refuse, queue nothing | The screen pages say "every action is disabled and nothing is queued". The test checks no request is sent | A person offline loses the action |
| Queue and replay | Nothing lost | Not specified, and a replay after the state changed could act on stale data |

**Trade-off:** the bulk Change state does not refuse offline yet ([`triageList.ts:187`](../../../frontend/devops/src/stores/triageList/triageList.ts#L187)), a recorded follow-up.

**Revisit when:** an offline-first mobile app needs a queue.

## <a id="d6"></a>D6: Loading, offline and connection pieces

**Chosen:** own pieces in `components/states/` and `useConnection` · **Where:** [`frontend/devops/src/composables/connection/useConnection.ts:8`](../../../frontend/devops/src/composables/connection/useConnection.ts#L8) · **Source:** plan ([PLAN.md](PLAN.md) assumption 17)

| Option | For | Against |
| --- | --- | --- |
| ✅ Own copies | T1.24 does not edit T1.09's files, and the start rule keeps files per ticket (TKT-16, TKT-19) | `useConnection` copies `network/useOnline.ts`, and the board still imports the old PlaceholderRows |
| Reuse T1.09's | One piece of each | Needs T1.09's names to be settled, and its files are another ticket's |

**Trade-off:** duplication now, a merge later.

**Revisit when:** the next ticket in `frontend/devops` touches these views.

## <a id="d7"></a>D7: The Selected test and the axe scan

**Chosen:** press Escape and assert the menu is gone · **Where:** [`frontend/devops/e2e/lists/triages.e2e.ts:119-120`](../../../frontend/devops/e2e/lists/triages.e2e.ts#L119-L120) · **Source:** task K03

| Option | For | Against |
| --- | --- | --- |
| ✅ Escape before the scan | Keeps the scan on and exercises the real Escape behaviour | The open menu is never scanned, so an undersized item stays hidden |
| Disable the target-size rule | The test passes at once | Turns off a rule for the whole test |
| Click a menu item | Closes the menu | Changes state, which the test does not mean to do |

**Trade-off:** the likely cause (menu items under 24 px) is not fixed.

**Revisit when:** the follow-up gives the items 24 px targets and scans with the menu open.

## <a id="d8"></a>D8: The back-office language test

**Chosen:** wait for the first home nav item before asserting `html lang` · **Where:** [`frontend/backoffice/e2e/preferences/language.e2e.ts:23`](../../../frontend/backoffice/e2e/preferences/language.e2e.ts#L23) · **Source:** the fix worker

| Option | For | Against |
| --- | --- | --- |
| ✅ Wait in the test | Smallest change in the one file allowed. Keeps axe on. The final run shows 120 passed, dark-en included | Hides a timing issue if the violations were real |
| Change the fixture [`test.ts`](../../../frontend/backoffice/e2e/fixtures/test.ts) | Fixes every test | Outside the file allowed |
| Disable the accessibility fixture | Passes | Loses the scan for this test |
| Fix the styles | Right if violations were real | The final run shows none |

**Trade-off:** each test must wait for itself. **Revisit when:** another back-office test fails the same way, then fix the fixture.

## <a id="d9"></a>D9: The S-F25-L11 scope

**Chosen:** the columns, facets, chips, KPIs, saved views, sorting, paging, inline edit, bulk Change state and Open > · **Where:** [`frontend/devops/src/views/triages/TriagesListView.vue`](../../../frontend/devops/src/views/triages/TriagesListView.vue) · **Source:** plan ([PLAN.md](PLAN.md) assumptions 15 and 16)

| Option | For | Against |
| --- | --- | --- |
| ✅ Build what exists | The left-out actions need record pages, audit T3, the assistant D489 and the C-09 chart, none of which exist | The page is incomplete |
| Build everything | Whole page | Would invent those capabilities, against TKT-8 |

**Trade-off:** a recorded follow-up. **Revisit when:** those capabilities land.

## <a id="d10"></a>D10: The image build

**Chosen:** call `vue-tsc --build tsconfig.app.json` and `vite build` directly · **Where:** [`frontend/devops/Dockerfile`](../../../frontend/devops/Dockerfile) · **Source:** read from the diff

| Option | For | Against |
| --- | --- | --- |
| ✅ Direct calls | The diff shows this is what the Dockerfile now runs after copying `frontend/packages/` | The image and `pnpm run build` can drift |
| Keep `pnpm --filter ./frontend/devops run build` | One build definition | The reason the worker left it is not recorded (open point) |

**Trade-off:** the reviewer asked for either the script to change or a note. **Revisit when:** the follow-up on the Dockerfile is done.

## 📝 Assumptions behind the choices

- PLAN assumption 8 (assumed contract): supports [D1](#d1) and [D4](#d4).
- PLAN assumptions 11 to 14 (flags and targets from the service, read-only states): support [D2](#d2) and [D5](#d5).
- PLAN assumption 17 (own state pieces): supports [D6](#d6).
- PLAN assumptions 15 and 16: support [D9](#d9).
- K03 and the language test assumptions: support [D7](#d7) and [D8](#d8).
