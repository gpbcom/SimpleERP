# T1.47: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- Folders of `service/`, `storage/` and five `erp_models` kinds are grouped by domain, and no file repeats its folders' prefix ([D582](../../specs/06-decisions/technical/d582-folders-grouped-by-domain.md), criterion 2 of [TICKET.md](TICKET.md)).
- Enum values, codes, keys and non-Python file names are kebab case, with the spellings another system fixes kept ([D583](../../specs/06-decisions/technical/d583-hyphens-not-underscores-in-values-and-file-names.md)).
- No file name ends in one of ten kind words, and each router is named after its entity ([D584](../../specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md)).
- One class per entity per layer ([`AGENT.md`](../../../AGENT.md), D581), so a move renames files and folders only, never classes.
- The `devops` OpenAPI paths stay unchanged (criterion 7), and the other services need no change to `tests/conventions/` ([`AGENT.md`](../../../AGENT.md), "Mono-repo").
- Each move rewrites imports in `backend/devops`, so two cannot run in the same wave ([PLAN.md](PLAN.md), TKT-4).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | Where the domain tree is declared | An explicit allow-list per area | Infer domains from the tree | A new top folder needs an edit of the helper |
| [D2](#d2) | The ticket draft | Stays in `UserTicketService` | A `draft.py` file as D582 shows | Criterion 4 does not name `draft.py` |
| [D3](#d3) | Structural file names | Keep their full names | Drop the domain prefix | Names stay longer |
| [D4](#d4) | Values another system fixes | Listed exceptions | Convert everything | A short list of underscores remains |
| [D5](#d5) | Own values such as `pull_request` | Kebab case | Keep them | Readers change with the values |
| [D6](#d6) | Pairs that collapse to one name | Renamed by the plan | Keep one suffix | Targets listed by the plan |
| [D7](#d7) | Order of moves and renames | One after another (K12 to K16) | Parallel | Longer run |
| [D8](#d8) | `frontend/packages/i18n` | Converted too | Leave it | A package D583 does not name changes |
| [D9](#d9) | The README fix of the backend folder | Three references only | Rewrite the section | Other wording may be stale |
| [D10](#d10) | Harness readers of renamed files | Paths only | Rename the harness too | Harness keeps its naming |

## <a id="d1"></a>D1: Where the domain tree is declared

**Chosen:** `DOMAIN_AREAS` · **Where:** [`tests/conventions/helpers.py:97`](../../../tests/conventions/helpers.py#L97) · **Source:** plan, K09

| Option | For | Against |
| --- | --- | --- |
| ✅ A list of allowed top folders per area | Fails on a stale area and on a folder not listed ([`entity_folder_scanner.py:213`](../../../tests/conventions/entity_folders/entity_folder_scanner.py#L213)); other services keep D580 | Adding a top folder changes `helpers.py` |
| Infer domains from the tree | No list to keep | A flat row of entity folders could not be told from a domain, which criterion 1 requires to fail |

**Trade-off:** the plan accepts that a new top folder means a change to [`tests/conventions/helpers.py`](../../../tests/conventions/helpers.py), only for `devops` and the five kinds.

**Revisit when:** another service adopts D582.

## <a id="d2"></a>D2: The ticket draft

**Chosen:** `draft()` stays in `UserTicketService` · **Where:** [`ticket.py:465`](../../../backend/devops/src/erp_devops/service/github/user/ticket/ticket.py#L465) · **Source:** plan, owner choice of 2026-12-04

| Option | For | Against |
| --- | --- | --- |
| ✅ Keep it in the service | Every operation on one entity is in one class ([`AGENT.md`](../../../AGENT.md)); D581 had already merged `TicketDraftService` | D582's example file `draft.py` is not created |
| A `draft.py` helper class | Matches D582's example | Splits one entity's operations across two classes |

**Trade-off:** criterion 4 names no `draft.py`, and a test checks the method stays ([`test_domain_layout.py:47`](../../../tests/conventions/layouts/test_domain_layout.py#L47)).

**Revisit when:** the owner changes the one-class-per-entity rule.

## <a id="d3"></a>D3: Structural file names

**Chosen:** `enums.py`, `exceptions/<model>_exceptions.py`, `conftest.py` and `helpers.py` keep their full names · **Source:** plan assumption

| Option | For | Against |
| --- | --- | --- |
| ✅ Keep the full name | The prefix rule skips everything below `exceptions/`; the names match [`AGENT.md`](../../../AGENT.md)'s File shape | Longer names |
| Drop the prefix | Shorter | Contradicts the exception file naming of AGENT.md |

**Trade-off:** none beyond length.

**Revisit when:** D582 is revised.

## <a id="d4"></a>D4: Values another system fixes

**Chosen:** a listed set of exceptions, in [`kebab_case_scanner.py:44-56`](../../../tests/conventions/kebab_case/kebab_case_scanner.py#L44-L56) · **Source:** plan

| Option | For | Against |
| --- | --- | --- |
| ✅ Keep `pull_requests` (GitHub App permission), the copy MCP tool names, `GRAPH_REPORT.md`, Helm `_helpers.tpl`, FastAPI operation ids | Each is addressed by a system outside the repository | The test carries a list |
| Convert everything | No list | Would break GitHub, Claude Code's allowed tools (`mcp__<server>__<tool>`), graphify and Helm |

**Trade-off:** a short list of underscores is accepted, approved with the plan.

**Revisit when:** one of those systems accepts hyphens.

## <a id="d5"></a>D5: SimpleERP's own values

**Chosen:** convert them, for example `"pull-request"` in [`enums.py:52`](../../../backend/models/src/erp_models/records/agent/devops_agent_run/enums.py#L52) · **Source:** plan

| Option | For | Against |
| --- | --- | --- |
| ✅ Kebab case | D583 and [`AGENT.md`](../../../AGENT.md), "Data and enums" | Every reader changes: the front end, e2e specs and the devops README ([`backend/devops/README.md`](../../../backend/devops/README.md)), which the reviewer had corrected in round 2 |
| Keep them | No reader changes | Breaks criterion 5 |

**Trade-off:** a wide diff for one consistent rule.

**Revisit when:** none foreseen.

## <a id="d6"></a>D6: Pairs that collapse to one name

**Chosen:** `app_factory.py` to [`app.py`](../../../backend/devops/src/erp_devops/api/app.py), `app_lifespan.py` to [`lifespan.py`](../../../backend/devops/src/erp_devops/api/lifespan.py), `stand_in_handler.py` to `stand_in.py`, `refusal_handler/` to `refusal/`; the routers `health.py` and `resource_router.py` become `health/health.py` and `resource.py` · **Source:** plan

| Option | For | Against |
| --- | --- | --- |
| ✅ Rename with the plan's list | D584 asks for it, and `AppFactory.create` keeps its name ([`app.py:205`](../../../backend/devops/src/erp_devops/api/app.py#L205)) | The images and their tests follow ([`Dockerfile:50`](../../../backend/devops/Dockerfile#L50)) |
| Keep one suffix | No rename | Would fail the ten-word rule |

**Trade-off:** if a target name is taken, the task stops and reports it.

**Revisit when:** a later ticket adds a second class to one of these files.

## <a id="d7"></a>D7: Order of moves and renames

**Chosen:** K12 to K16 one after another, front end K17 beside them · **Source:** plan

| Option | For | Against |
| --- | --- | --- |
| ✅ Sequential waves | Each rewrites imports in `backend/devops`, so no two share a file (TKT-4) | A longer run |
| Parallel | Faster | Conflicting edits to the same imports |

**Trade-off:** time for no conflict.

**Revisit when:** the moves touch disjoint files.

## <a id="d8"></a>D8: `frontend/packages/i18n`

**Chosen:** convert it with the back end · **Source:** plan

| Option | For | Against |
| --- | --- | --- |
| ✅ Convert | It mirrors the back-end message keys ([`tests/ci/detect_changes/catalogs/test_catalog_mirrors.py`](../../../tests/ci/detect_changes/catalogs/test_catalog_mirrors.py)) | D583 does not name it |
| Leave it | Smaller diff | The mirror test would fail |

**Trade-off:** one package outside the named list changes.

**Revisit when:** none foreseen.

## <a id="d9"></a>D9: The README fix of the backend folder

**Chosen:** only the three references named in the brief of [`backend/README.md`](../../../backend/README.md) ([`:148`](../../../backend/README.md#L148), [`:202`](../../../backend/README.md#L202), [`:210`](../../../backend/README.md#L210)) · **Source:** K25

| Option | For | Against |
| --- | --- | --- |
| ✅ Three references | Keeps the diff to the approved fix | Other wording may be stale |
| Rewrite the section | Cleaner text | Beyond the review finding |
| Also reword "its own models" at line 4 of the layers list | Removes a stale phrase | Not in the brief |

**Trade-off:** other wording may still be stale and needs its own task.

**Revisit when:** the README is next touched.

## <a id="d10"></a>D10: Harness readers of renamed files

**Chosen:** update paths only in [`change_selector.py`](../../../.github/scripts/erp_ci/changes/change_selector.py), [`ci_selection.py`](../../../.claude/scripts/erp_harness/layout/ci_selection.py) and [`enforcement.json`](../../../.claude/rules/enforcement.json) · **Source:** plan

| Option | For | Against |
| --- | --- | --- |
| ✅ Paths only | D584 leaves the harness its own naming | Harness files keep suffixes |
| Rename the harness files | Uniform | Out of scope, and workflows call them by path |

**Trade-off:** two naming rules coexist.

**Revisit when:** a ticket aligns the harness naming.

## 📝 Assumptions behind the choices

None accepted by the reviewer. The plan's own assumptions (D582 covers only `devops` and five kinds, class names do not change) support [D1](#d1) and [D2](#d2).
