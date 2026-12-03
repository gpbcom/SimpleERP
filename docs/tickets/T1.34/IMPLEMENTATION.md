# T1.34: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- Each of the fourteen screens has a Playwright test against the specification images, and the verification screen names its commit, the resume screen is the hosting engineer's, and a contract overlap is flagged ([TICKET.md](TICKET.md), criteria 1 to 4; [D120](../../specs/06-decisions/ux/d120-png-mockups.md), [BR-F25-27](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)).
- No ticket builds the service endpoints the screens read, so the ticket builds no back-end code ([PLAN.md](PLAN.md), assumptions).
- Parallel tasks must not share a file in one wave (TKT-4), so each screen owns its folder and its text files ([PLAN.md](PLAN.md)).
- A refusal is shown through the app's D122 error state, with no body of the problem kept beyond its scalar values ([`agentTeamClient.ts:45-47`](../../../frontend/devops/src/api/agentTeam/agentTeamClient.ts#L45-L47)).
- Front end follows [D407](../../specs/06-decisions/technical/d407-front-end.md) and each screen follows its screen page (AGENT.md, "Front ends").

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | Where the data comes from, with no service | Plan-pinned `/v1/agent-team` contract, tests serve it with `page.route` | Build the service endpoints in this ticket | Screens are untested against a real service, and show the error state in production until one exists |
| [D2](#d2) | How a role is checked | One router guard on `meta.roles`, roles from `GET /v1/me` | A check inside each view | Client side only, fails closed |
| [D3](#d3) | Texts | One catalogue file per screen, merged by a glob | One big catalogue per language | A glob and one more indirection |
| [D4](#d4) | The five lists | A shared `AgentTeamList` frame | Five copies of the list logic | A larger shared component |
| [D5](#d5) | Open on an Agent roles row | A routed `/agent-team/workers` screen, run `current` | No target, or a per-run route only | An implied `current` run contract |
| [D6](#d6) | The route count test (task K02) | Each of 14 pinned names registered once | Count 15 routes, or forbid extra routes | Tolerates extra unpinned routes |
| [D7](#d7) | `DataTable.vue` and `KpiStrip.vue` edits | Shared components changed in place | Not stated | Reason not recorded |

## <a id="d1"></a>D1: Where the data comes from, with no service

**Chosen:** the plan pins a `/v1/agent-team` read and action contract and the tests answer it with `page.route` · **Where:** [`frontend/devops/src/api/agentTeam/agentTeamClient.ts:20`](../../../frontend/devops/src/api/agentTeam/agentTeamClient.ts#L20), [`frontend/devops/e2e/agent-team/support/agentTeam.ts:68`](../../../frontend/devops/e2e/agent-team/support/agentTeam.ts#L68) · **Source:** PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ Pinned contract plus `page.route` stand-ins | The ticket builds no back end ([PLAN.md](PLAN.md)). The backoffice already does the same in its refused-call test. | Nothing proves the real service will match. Without it `/v1/me` returns 404, so the menu is hidden and routes send the person home. |
| Build the endpoints here | A real service to test against | The plan states the ticket builds no back-end code, and E-F25-23 puts the checkpoint in the DevOps agents' service, which no ticket delivers. |

**Trade-off:** the screens ship ahead of the service, and the READMEs say so.

**Revisit when:** a ticket builds the agent-team endpoints: replace the stand-ins with the service and check the contract.

## <a id="d2"></a>D2: How a role is checked

**Chosen:** a `beforeEach` guard reading `meta.roles` · **Where:** [`frontend/devops/src/router/requireRole.ts:6`](../../../frontend/devops/src/router/requireRole.ts#L6) · **Source:** read from the diff, with routes roles from PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ One router guard, roles loaded once | The roles of each screen are written in one place, [`routes.ts`](../../../frontend/devops/src/router/routes.ts), and the menu reads the same lists ([`items.ts:35-41`](../../../frontend/devops/src/navigation/items.ts#L35-L41)). A failed `/v1/me` gives no role, so it fails closed ([`fetchCurrentRoles.ts:13`](../../../frontend/devops/src/api/session/fetchCurrentRoles.ts#L13)). | The check is client side. The service must enforce rights itself. |
| A check in each view | No router change | Fourteen copies, and a view could forget it. |

**Trade-off:** the guard is only a courtesy to the person; the real refusal belongs to the service.

**Revisit when:** the service exposes the person's rights in a richer form than role names.

## <a id="d3"></a>D3: Texts, one catalogue per screen

**Chosen:** `src/locales/agentTeam/<key>.{en,fr}.json`, merged by [`index.ts:6`](../../../frontend/devops/src/locales/agentTeam/index.ts#L6) · **Source:** PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ One file per screen and language | Parallel screen tasks never share a file ([PLAN.md](PLAN.md)). | A glob merges them, and a bad file name is silently skipped. |
| One catalogue per language | One place to read | Every screen task would edit it in the same wave, against TKT-4. |

**Trade-off:** more files for no shared edit.

**Revisit when:** work is no longer parallel and one file would be simpler.

## <a id="d4"></a>D4: The five lists share one frame

**Chosen:** [`AgentTeamList.vue`](../../../frontend/devops/src/views/agentTeam/shared/list/AgentTeamList.vue) with [`useAgentTeamList.ts:44`](../../../frontend/devops/src/views/agentTeam/shared/list/useAgentTeamList.ts#L44) · **Source:** PLAN.md (K04, K23)

| Option | For | Against |
| --- | --- | --- |
| ✅ Shared frame, each view adds columns, views and actions | The list states are the same on S-F25-L19 to L23 and are tested once with Vitest. | A change to the frame touches five lists. |
| One implementation per list | Independent lists | The states Loading, Listed, Filtered, No result, Empty and Error repeat five times. |

**Trade-off:** coupling of the five lists to one frame.

**Revisit when:** a list needs a behaviour the frame cannot take.

## <a id="d5"></a>D5: Open on an Agent roles row

**Chosen:** a `/agent-team/workers` route, run `current` · **Where:** [`routes.ts:43-47`](../../../frontend/devops/src/router/routes.ts#L43-L47), [`AgentWorkersView.vue:24`](../../../frontend/devops/src/views/agentTeam/agentWorkers/AgentWorkersView.vue#L24), [`AgentRolesListView.vue:70`](../../../frontend/devops/src/views/agentTeam/agentRoles/AgentRolesListView.vue#L70) · **Source:** review round 1 (fix)

| Option | For | Against |
| --- | --- | --- |
| ✅ A routed screen with the sentinel `current` | S-F25-L20 "Row opens" names S-F25-31 and gives no run. | `current` is a contract no specification states, and `?role=` is not read. Stop actions go to `runs/current`. |
| The per-run route only | No sentinel | The list has no run to give. The review found the link led nowhere. |

**Trade-off:** a working Open, with an implied contract.

**Revisit when:** a specification names the run, or the `?role=` filter is used (follow-up).

## <a id="d6"></a>D6: The route count test

**Chosen:** each of the 14 pinned names is registered exactly once · **Where:** [`agentTeamRoutes.spec.ts:74`](../../../frontend/devops/tests/router/agentTeamRoutes.spec.ts#L74) · **Source:** K02

| Option | For | Against |
| --- | --- | --- |
| ✅ Pinned names, each once | Still catches a missing or duplicated pinned route. | Tolerates extra unpinned routes such as `agentTeamWorkersOfRole`. |
| Count 15 routes | Strict | Breaks each time a route is added. |
| Require no additional routes | Strict | Would have rejected the `/agent-team/workers` route the review asked for. |

**Trade-off:** an extra route is not caught by this test.

**Revisit when:** the set of routes is final.

## <a id="d7"></a>D7: Edits to `DataTable.vue` and `KpiStrip.vue`

**Chosen:** the open column gets an `aria-label` and inline items are separated by spaces · **Where:** [`DataTable.vue:115-117`](../../../frontend/devops/src/components/shared/DataTable.vue#L115-L117), [`KpiStrip.vue:22`](../../../frontend/devops/src/components/shared/KpiStrip.vue#L22) · **Source:** read from the diff

No worker reported why. This is an open point: the diff shows the visually hidden text of the open column replaced by an `aria-label`, and spaces added between inline elements, which suggests a change to what a test or a reader of the text sees. The alternatives and their costs are not known.

## 📝 Assumptions behind the choices

- No back end, data served by `page.route`: supports [D1](#d1).
- Opening Agent workers from Agent roles without a run: supports [D5](#d5).
