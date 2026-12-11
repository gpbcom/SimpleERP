# T1.35: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- Every operation on one entity is in one class and one file, and a service builds its own repositories (AGENT.md, "Layout"; D578).
- Every new route is also an assistant tool (BR-F3-34), checked by [`test_tool_runner_catalog.py`](../../../backend/devops/tests/api/tool_runner/test_tool_runner_catalog.py).
- The public declined list shows no company or person name (BR-F25-17).
- The first page of a list shows within 1 second (D408).
- Routers are module-level FastAPI endpoints with `Depends` providers (D585, plan change of 2026-12-09).
- Methods under a banner keep sync before async, a folder holds at most five Python files, and every function logs (AGENT.md, "File shape", "Logging").
- Customer screens follow their screen pages and Playwright tests them (TKT-21). F19's priced offer and the free-text assistant of F3 are later phases.

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | Where the new records live | Request-status repository, JSON lines | A new entity folder | Status class grows |
| [D2](#d2) | What the assistant sends | Structured A2A skill calls | Free text | No question box in P1 |
| [D3](#d3) | Silent helpers of the status service | DEBUG line in each | Mark them exempt | More DEBUG noise |
| [D4](#d4) | Nested test functions of the status API tests | `RequestOpener` class | Fixture factory of nested functions | One more file, folder at its limit |
| [D5](#d5) | Test file and order in the vote and status service tests | Rename, sync tests first | Keep the name and order | Renames only |
| [D6](#d6) | Routes and menu | Inline in `routes.ts` | A new routes file | Longer file |
| [D7](#d7) | READMEs | New sub-sections | Rewrite or separate README | Longer pages |
| [D8](#d8) | Rows of the status list into DataTable | Spread into `Record<string, unknown>` | Cast or generic DataTable | One copy per render |
| [D9](#d9) | Typing of the badge spec props | Component props type with a cast | Import the state type or `@ts-expect-error` | Loose helper |
| [D10](#d10) | Assistant e2e tests | Drive the structured UI | A free-text input | No free-text coverage |
| [D11](#d11) | Error-state e2e tests | Two failures | Change the client retry | Tied to the retry count |
| [D12](#d12) | Facet check in e2e | Scoped to the facet group | `.first()` | Longer locator |
| [D13](#d13) | Vote-refused e2e wording | Catalogue text and code | Add a locale entry | Server title never shows |

## <a id="d1"></a>D1: Where the new records live

**Chosen:** comments, ratings and offer choices as JSON-lines files of the request-status repository · **Where:** [`storage/request/status.py:584`](../../../backend/devops/src/erp_devops/storage/request/status.py#L584) · **Source:** PLAN.md (read from the diff for the detail)

| Option | For | Against |
| --- | --- | --- |
| ✅ Same repository | Follows the T1.26 pattern and D578: every operation on one entity in one class | The status class and repository are long |
| New entity folders | Smaller classes | Contradicts the one-class-per-entity rule, and the plan says no new entity folder |

**Trade-off:** long files for one place per entity.

**Revisit when:** a real database replaces JSON lines, or a record gets its own life cycle.

## <a id="d2"></a>D2: What the Requests assistant sends

**Chosen:** structured skill calls to `POST /a2a/` · **Where:** [`requestsAssistantClient.ts:81`](../../../frontend/devops/src/api/requestsAssistant/requestsAssistantClient.ts#L81) · **Source:** PLAN.md, K27

| Option | For | Against |
| --- | --- | --- |
| ✅ Structured skills, confirmed writes | The assistant that understands free text (F3) is P3. T1.27's agent and ToolRunner already enforce `confirmed` | No question box in P1 |
| Free text | Looks like a chat | No back-end path exists in P1, and it would invent one |

**Trade-off:** the screen is buttons and a request number.

**Revisit when:** F3 lands in P3.

## <a id="d3"></a>D3: Silent helpers of the status service

**Chosen:** a DEBUG line in each, in [`service/request/status.py:185-290`](../../../backend/devops/src/erp_devops/service/request/status.py#L185-L290) · **Source:** K35

| Option | For | Against |
| --- | --- | --- |
| ✅ DEBUG lines | Follows "every function logs" and costs little | More DEBUG output |
| Mark them exempt | No new lines | Exempt kinds are one-line getters and predicates only |
| INFO | More visible | Helpers do not report what was done |

**Trade-off:** noise at DEBUG. `RequestVoteService._row` still logs nothing, a follow-up.

**Revisit when:** the DEBUG volume is a problem.

## <a id="d4"></a>D4: Nested test functions of the status API tests

**Chosen:** a `RequestOpener` class with `open` and `ship`, in [`opener.py:11`](../../../backend/devops/tests/api/v1/request/status/opener.py#L11) · **Source:** K31

| Option | For | Against |
| --- | --- | --- |
| ✅ Class, with top-level fixtures returning bound methods | Test signatures and call sites stay | One more file, so the folder holds five |
| Fixture factory of nested functions | No new file | The flagged pattern |
| Call the client in every test | No helper | Rewrites every test |
| One fixture per request via parametrize | Declarative | Not stated why it lost |

**Trade-off:** the folder is at its five-file limit.

**Revisit when:** another helper is needed there.

## <a id="d5"></a>D5: Test rename and order

**Chosen:** `test_company_list.py` to `test_list.py`, and the sync test above the async helper in `test_list_views_and_filters.py` · **Where:** [`test_list.py`](../../../backend/devops/tests/service/request/vote/company/test_list.py), [`test_list_views_and_filters.py:20-24`](../../../backend/devops/tests/service/request/status/customer/test_list_views_and_filters.py#L20-L24) · **Source:** K30

| Option | For | Against |
| --- | --- | --- |
| ✅ Rename and move | D582 drops the folder prefix, and the layout rule puts sync first | None found |
| `test_company.py`, or keep the name | Not argued | The name repeats the folder |
| Make the test async | Keeps the order | Changes the test |

**Trade-off:** none beyond a rename. **Revisit when:** never expected.

## <a id="d6"></a>D6: Routes and menu

**Chosen:** seven routes inline in [`routes.ts:259`](../../../frontend/devops/src/router/routes.ts#L259) · **Source:** K26

| Option | For | Against |
| --- | --- | --- |
| ✅ Inline | The brief fixes the interface of `routes.ts`, and a new file was outside K26's list | File grows. No `meta.roles` yet |
| A routes file like `intakeRoutes` | Smaller file | Outside the task's files |

**Trade-off:** longer file, and no roles (a follow-up). **Revisit when:** a role map exists.

## <a id="d7"></a>D7: READMEs

**Chosen:** new sub-sections in the three READMEs · **Where:** [`backend/devops/README.md`](../../../backend/devops/README.md), [`backend/models/README.md`](../../../backend/models/README.md), [`frontend/devops/README.md`](../../../frontend/devops/README.md) · **Source:** K37, K27

| Option | For | Against |
| --- | --- | --- |
| ✅ Sub-sections | Keeps commands, configuration and earlier sections | Longer pages |
| Rewrite in template order | Uniform | Loses untouched sections |
| A separate README | Short pages | TKT-29 wants one README per folder |

**Trade-off:** length. **Revisit when:** a page gets hard to read.

## <a id="d8"></a>D8: Rows of the status list into DataTable

**Chosen:** a computed spread of each row · **Where:** [`RequestStatusListView.vue:44`](../../../frontend/devops/src/views/lists/RequestStatusListView.vue#L44) · **Source:** K24

| Option | For | Against |
| --- | --- | --- |
| ✅ Spread copy | No cast, no change to shared files | One shallow copy per render |
| Index signature on the contract | Direct | Outside K24's files |
| Cast with `as` | Short | A cast |
| Generic DataTable | Cleanest | Outside K24's files |

**Trade-off:** a copy per render. **Revisit when:** DataTable becomes generic.

## <a id="d9"></a>D9: Typing of the badge spec

**Chosen:** the component's props type with a cast from `Record<string, string>` · **Where:** [`RequestStatusBadge.spec.ts:7-11`](../../../frontend/devops/tests/components/requests/RequestStatusBadge.spec.ts#L7-L11) · **Source:** K07

| Option | For | Against |
| --- | --- | --- |
| ✅ Props type and cast | Tests can pass an unknown locale or status | A cast, in one place |
| Import `RequestState` | Typed | Not pinned by the brief |
| `@ts-expect-error` | Quick | Hides errors |

**Trade-off:** a loose helper. **Revisit when:** the type is exported for tests.

## <a id="d10"></a>D10: Assistant e2e tests

**Chosen:** drive the structured UI, in [`requests-assistant.e2e.ts`](../../../frontend/devops/e2e/tell-the-customer/requests-assistant.e2e.ts) · **Source:** FIX

| Option | For | Against |
| --- | --- | --- |
| ✅ Example button, request number, Ask, Confirm | Matches the P1 screen and the real client | No free-text coverage |
| Free-text input | Original tests | The app has none |

**Trade-off:** none for P1. **Revisit when:** F3 adds free text.

## <a id="d11"></a>D11: Error-state e2e tests

**Chosen:** two failures, in [`votes.e2e.ts:237`](../../../frontend/devops/e2e/lists/votes.e2e.ts#L237) and [`request-status.e2e.ts:217`](../../../frontend/devops/e2e/lists/request-status.e2e.ts#L217) · **Source:** FIX

| Option | For | Against |
| --- | --- | --- |
| ✅ `failures: 2` | The client retries a 5xx once, and `triages.e2e.ts` does the same | Tied to the retry count |
| Change the client's retry | One failure | Changes product code to fit a test |

**Trade-off:** coupling to the retry. **Revisit when:** the retry policy changes.

## <a id="d12"></a>D12: Facet check in e2e

**Chosen:** scoped to the group, in [`request-status.e2e.ts:150`](../../../frontend/devops/e2e/lists/request-status.e2e.ts#L150) · **Source:** FIX

| Option | For | Against |
| --- | --- | --- |
| ✅ Group scope | `state` and `status` hold the same values, so an unscoped locator matched two | Longer locator |
| `.first()` | Short | Checks one group only |

**Trade-off:** verbosity. **Revisit when:** the stand-in values differ.

## <a id="d13"></a>D13: Vote-refused wording in e2e

**Chosen:** the catalogue title and why, plus the code · **Where:** [`public-requests.e2e.ts:248`](../../../frontend/devops/e2e/tell-the-customer/public-requests.e2e.ts#L248) · **Source:** FIX

| Option | For | Against |
| --- | --- | --- |
| ✅ Catalogue text | The view translates by code and falls back to the generic text | The server's title never shows |
| Add `errors.devops-vote-01` to the locales | Specific text | The worker may not edit locales |

**Trade-off:** generic wording. **Revisit when:** the product wants specific text, which needs a locale entry.

## 📝 Assumptions behind the choices

- New records as JSON-lines files, no new entity folder: supports [D1](#d1).
- No free text in P1, confirmed writes: supports [D2](#d2) and [D10](#d10).
- Routes without roles for P1: supports [D6](#d6).
- Graph files and `importers.yaml` regenerated at finish: supports [D7](#d7).
- Typecheck evidence passes: supports [D8](#d8) and [D9](#d9).
- The four e2e fixes match the screen pages and the P1 scope: supports [D10](#d10) to [D13](#d13).
