# T1.09: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- Every screen and list is tested in each of its states, against the images (criterion 1, [D120](../../specs/06-decisions/ux/d120-png-mockups.md)).
- A security report is private (criterion 3, [BR-F25-12](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md)).
- A screenshot is masked before it is sent (criterion 4, [UC-F25-01](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md)).
- The first page of each list shows within 1 second, and lists are paged on the server (criterion 7, [D408](../../specs/06-decisions/technical/d408-performance-and-profiles.md)).
- T1.08 built only the intake `POST`, so this ticket adds the read API its screens call (the 2026-11-28 addition of [TICKET.md](TICKET.md)).
- Layers, one class per file, five files per folder and the rest of [`AGENT.md`](../../../AGENT.md). No two images may share a name in CI.

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | Where the console is written | `frontend/devops` in this checkout | The private repository of the P1 page | Code that must move later |
| [D2](#d2) | Where a security report is made private | Model and reader both | The reader alone | A duplicated check |
| [D3](#d3) | Source of the lists | Intake records and GitHub search, cut by one pager | A database or index of its own | GitHub read cost per list |
| [D4](#d4) | Image name of the console | `devops-console` by `IMAGE_NAMES` | Renaming the service image | One more rule in the discovery |
| [D5](#d5) | Screenshot masking | In the browser, on a canvas | On the server | Trust in the browser |
| [D6](#d6) | `state` and `case_state` types | Checked strings | `StrEnum`s | Inconsistent with the other enums |
| [D7](#d7) | Client retries | Network errors and 502, 503, 504 only | No retry | A slower failure |

## <a id="d1"></a>D1: Where the console is written

**Chosen:** a self-contained package in this checkout · **Where:** [`frontend/devops/package.json`](../../../frontend/devops/package.json) · **Source:** the plan's open point, approved with the plan ([PLAN.md](PLAN.md))

| Option | For | Against |
| --- | --- | --- |
| ✅ `frontend/devops` here | The pnpm workspace, CI and Playwright of this repository run it now; [`compose.e2e.yaml`](../../../compose.e2e.yaml) starts it | The P1 page puts it in a private repository |
| The private repository | Matches the P1 page | This ticket's checks and review run here only |

**Trade-off:** the folder is laid out so it can move as is, at the price of a later move.

**Revisit when:** the closed hosted services get their repository.

## <a id="d2"></a>D2: Where a security report is made private

**Chosen:** both the model and the reader · **Where:** [`backend/services/devops/src/erp_devops/models/reads/items/request_item.py:317`](../../../backend/services/devops/src/erp_devops/models/reads/items/request_item.py#L317) and [`backend/services/devops/src/erp_devops/service/reads/request_reader.py:64`](../../../backend/services/devops/src/erp_devops/service/reads/request_reader.py#L64) · **Source:** reviewer, round 1 blocking findings

| Option | For | Against |
| --- | --- | --- |
| ✅ Reader blanks, model refuses | A later code path cannot build a private item with a text, an issue or an example; models are the layer that validates ([`AGENT.md`](../../../AGENT.md)) | Two places to read |
| Reader only | One place | A new reader or router could leak a private text |

**Trade-off:** one extra validator, because BR-F25-12 is the rule whose breach does the most harm.

**Revisit when:** the E-F25-12 case gets its own triage.

## <a id="d3"></a>D3: Source of the lists

**Chosen:** requests from the stored intake records, features and tickets from GitHub search, all cut by one `ListPager` · **Where:** [`backend/services/devops/src/erp_devops/service/reads/list_pager.py:159`](../../../backend/services/devops/src/erp_devops/service/reads/list_pager.py#L159), [`backend/services/devops/src/erp_devops/storage/github/github_app_client.py:422`](../../../backend/services/devops/src/erp_devops/storage/github/github_app_client.py#L422) · **Source:** plan tasks K18 to K20

| Option | For | Against |
| --- | --- | --- |
| ✅ Records and GitHub, paged in memory | Needs no new store; the issues are the source of truth for state | Each page re-reads and re-filters every row; GitHub is read on each list |
| A store of its own | Server-side filtering and paging scale | A new storage layer the ticket did not plan |

**Trade-off:** simple now. The 1-second budget is measured on the console side only, not on the service (review follow-up).

**Revisit when:** a list grows large enough to miss the budget of D408.

## <a id="d4"></a>D4: Image name of the console

**Chosen:** `IMAGE_NAMES` maps `frontend/devops` to `devops-console` · **Where:** [`.github/scripts/erp_ci/changes/change_discovery.py:46`](../../../.github/scripts/erp_ci/changes/change_discovery.py#L46) · **Source:** reviewer, round 1 blocking finding

| Option | For | Against |
| --- | --- | --- |
| ✅ Rename the console | The service image `devops` is unchanged; the console was never published; matches its compose service ([`compose.e2e.yaml:59`](../../../compose.e2e.yaml#L59)) | A special case in discovery |
| Rename the service | No special case | Changes a name already used for the service |

**Trade-off:** one mapping, so SBOM artifacts and pushes stop colliding. A test of unique names for the whole real layout is a follow-up.

**Revisit when:** another folder shares a name with an image.

## <a id="d5"></a>D5: Screenshot masking

**Chosen:** in the browser, before the send · **Where:** [`frontend/devops/src/screenshot/maskScreenshot.ts:8`](../../../frontend/devops/src/screenshot/maskScreenshot.ts#L8), [`frontend/devops/src/screenshot/maskPixels.ts:15`](../../../frontend/devops/src/screenshot/maskPixels.ts#L15) · **Source:** read from the diff

| Option | For | Against |
| --- | --- | --- |
| ✅ Browser canvas | The unmasked pixels never leave the customer's machine (criterion 4 says "masked before sending"); the pure `maskPixels` is unit tested | The server cannot tell a masked image from a raw one |
| Server | One place to audit | Fails the criterion: the raw image is already sent |

**Trade-off:** trust in the client for the pixels. The request also carries the regions (see [`frontend/devops/src/api/intakeClient.ts:95`](../../../frontend/devops/src/api/intakeClient.ts#L95)).

**Revisit when:** the intake API checks a screenshot itself.

## <a id="d6"></a>D6: `state` and `case_state` as checked strings

**Chosen:** `ClassVar` tuples and validators · **Where:** [`backend/services/devops/src/erp_devops/models/reads/items/request_item.py:54-55`](../../../backend/services/devops/src/erp_devops/models/reads/items/request_item.py#L54-L55) · **Source:** reviewer's fix, round 1

| Option | For | Against |
| --- | --- | --- |
| ✅ Strings | A new state is a new value, not a contract change | [`AGENT.md`](../../../AGENT.md) wants a `StrEnum` for a string that selects behaviour |
| `StrEnum`s | Matches `RequestState` and `RequestKind` | Not done in the fix round |

**Trade-off:** inconsistent with the rule, accepted by the review as a follow-up.

**Revisit when:** the next state is added.

## <a id="d7"></a>D7: Client retries

**Chosen:** retry network errors and 502, 503, 504 twice with the same body, never a 4xx · **Where:** [`frontend/devops/src/api/intakeClient.ts:64-93`](../../../frontend/devops/src/api/intakeClient.ts#L64-L93) · **Source:** read from the diff

| Option | For | Against |
| --- | --- | --- |
| ✅ Limited retry | The service answers 503 and 502 when GitHub fails ([`backend/services/devops/src/erp_devops/api/http/reads/read_problem_handler.py:38-39`](../../../backend/services/devops/src/erp_devops/api/http/reads/read_problem_handler.py#L38-L39)), which a retry may clear | A failure shows after the retries |
| No retry | Immediate error | A brief blip shows the error state |

**Trade-off:** the reason for two retries is not recorded. Open point.

**Revisit when:** the 1-second budget is measured on a real failing source.

## 📝 Assumptions behind the choices

- `state` is always `Active` for now: supports [D6](#d6).
- `case_state` starts at `reported` for a private request: supports [D2](#d2) and [D6](#d6).
- The console's image is `devops-console`, never published: supports [D4](#d4).
