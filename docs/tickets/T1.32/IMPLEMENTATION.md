# T1.32: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- Each screen passes in every state against its images, with a Playwright test (acceptance criterion 1 of [TICKET.md](TICKET.md), [D120](../../specs/06-decisions/ux/d120-png-mockups.md)).
- The agents never merge or deploy and production is read-only, so the screens have no write method ([BR-F25-04](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), [BR-F25-05](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md)).
- A SPECS feature with its approval label on is in Backlog, not Ready ([BR-F25-07](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md)).
- A README that describes a folder is updated with its code and its graph redrawn (TKT-29, [AGENT.md](../../../AGENT.md)).
- The screens fit the existing console shell of [`../../../frontend/devops/src/shell/AppShell.vue`](../../../frontend/devops/src/shell/AppShell.vue).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | Fix the page overflow on a phone | `minmax(0, 1fr)` columns and `min-width: 0` on `.content` | `min-width: 0` on `.content` only | Two guards for one fault |
| [D2](#d2) | Board status in the L15 tests | Capitalised values, matched by a case-insensitive regex | Make the app emit lower-case values | The tests accept two spellings |
| [D3](#d3) | Phone scroll check | `expect.poll` | One-shot `evaluate` | Slightly longer failure |
| [D4](#d4) | Graph redraw | Only `frontend/devops/.graphify` | Also redraw `frontend/.graphify` | The wider README work is left out |
| [D5](#d5) | Correcting the README | Three claims fixed in place | Rewrite the Work screens section | Long lines remain |

## <a id="d1"></a>D1: Fix the page overflow on a phone

**Chosen:** grid columns `minmax(0, 1fr)` plus `min-width: 0` on `.content` · **Where:** [`../../../frontend/devops/src/shell/AppShell.vue:88`](../../../frontend/devops/src/shell/AppShell.vue#L88), [`:122`](../../../frontend/devops/src/shell/AppShell.vue#L122) and [`:127`](../../../frontend/devops/src/shell/AppShell.vue#L127) · **Source:** K12

| Option | For | Against |
| --- | --- | --- |
| ✅ `minmax(0, 1fr)` and `min-width: 0` | The column keeps the viewport width, so the table scroller clips and scrolls. The second rule is a guard | Two changes to a shared shell file |
| `min-width: 0` on `.content` only | One line | Not chosen by the worker; the reason is not recorded |
| `overflow-x: hidden` on the shell | Smallest change | Hides content instead of fixing the layout |

**Trade-off:** two small edits in a file other screens use, for a fix at the cause.

**Revisit when:** another screen needs a different shell layout.

## <a id="d2"></a>D2: Board status in the L15 tests

**Chosen:** capitalised values (Backlog, Ready) in the test data, matched with a case-insensitive regex · **Where:** [`../../../frontend/devops/e2e/work/lists/specs-features.e2e.ts:355-358`](../../../frontend/devops/e2e/work/lists/specs-features.e2e.ts#L355-L358) and [`:384-387`](../../../frontend/devops/e2e/work/lists/specs-features.e2e.ts#L384-L387) · **Source:** K06

| Option | For | Against |
| --- | --- | --- |
| ✅ Capitalised data, regex match | The tests follow the data page and accept both the ids and the labels. They keep working if the app normalises the attribute later | The test is looser than an exact match |
| Change the app to emit lower-case values | One spelling everywhere | Outside the test files, and it would invent a lower-case API value |
| Compare with the exact capitalised strings | Strict | Breaks if the attribute is normalised |

**Trade-off:** a looser assertion for stability.

**Revisit when:** the API fixes one spelling of the board status.

## <a id="d3"></a>D3: Phone scroll check

**Chosen:** `expect.poll` in the phone test of each list · **Where:** [`../../../frontend/devops/e2e/work/lists/specs-features.e2e.ts`](../../../frontend/devops/e2e/work/lists/specs-features.e2e.ts), [`reproductions.e2e.ts`](../../../frontend/devops/e2e/work/lists/reproductions.e2e.ts), [`spec-check-reports.e2e.ts`](../../../frontend/devops/e2e/work/lists/spec-check-reports.e2e.ts) · **Source:** K06

| Option | For | Against |
| --- | --- | --- |
| ✅ `expect.poll` | Retries until the layout settles, free when it passes at once | A failing check takes longer to report |
| One-shot `evaluate` | Simple | Could fail before the layout was applied |
| A fixed timeout | Simple | Slow and fragile |

**Trade-off:** a longer failure for a stable pass.

**Revisit when:** a layout check needs to run in a unit test.

## <a id="d4"></a>D4: Graph redraw

**Chosen:** redraw only `frontend/devops/.graphify` · **Where:** [`../../../frontend/devops/.graphify/graph.svg`](../../../frontend/devops/.graphify/graph.svg), [`../../../frontend/devops/.graphify/GRAPH_REPORT.md`](../../../frontend/devops/.graphify/GRAPH_REPORT.md) · **Source:** K29

| Option | For | Against |
| --- | --- | --- |
| ✅ Only the devops graph | Smallest change that clears the stale-graph finding. The `frontend/.graphify` check already passed | Leaves the broader README work undone |
| Also rewrite the README and redraw `frontend/.graphify` | More complete | Beyond a fix-only run |

**Trade-off:** a minimal fix now.

**Revisit when:** a run is asked to rewrite the README for the work screens.

## <a id="d5"></a>D5: Correcting the README

**Chosen:** the three claims corrected in place · **Where:** [`../../../frontend/devops/README.md:34`](../../../frontend/devops/README.md#L34), [`:129-130`](../../../frontend/devops/README.md#L129-L130), [`:320-323`](../../../frontend/devops/README.md#L320-L323) · **Source:** K29, review round 1

| Option | For | Against |
| --- | --- | --- |
| ✅ Edit the three claims | A minimal diff that is easy to review | The new lines run past the 120-column wrap (follow-up) |
| Rewrite the whole Work screens section | Consistent wrapping | A larger diff to review for a fix |

**Trade-off:** a rewrap is left as a follow-up.

**Revisit when:** the README is next rewritten.

## 📝 Assumptions behind the choices

None.
