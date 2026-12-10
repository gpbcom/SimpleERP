# T1.51: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- No public method, endpoint or generic base class takes or returns `Dict[str, JsonValue]`, with `FORCED_ANNOTATIONS` as the only allow-list ([D590](../../specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md), [TICKET.md](TICKET.md)).
- A refused body stays a 422 `DEVOPS-REQUEST-01`, and OpenAPI changes only by added request schemas ([TICKET.md](TICKET.md)).
- Each model has its own file, one folder per entity and domain grouping ([D588](../../specs/06-decisions/technical/d588-erp-models-grouped-by-entity.md), [`AGENT.md`](../../../AGENT.md)).
- The always-loaded files stay under `ALWAYS_LOADED_BUDGET` ([`tests/harness/rules/helpers.py`](../../../tests/harness/rules/helpers.py), TKT-22).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | Free-form JSON documents | Named `RootModel`s | Keep dictionaries, allow-listed | One small model and six tests per document |
| [D2](#d2) | Which refusals name their fields | Every route | Keep `UNNAMED_BODIES` | Field names now reach customer callers |
| [D3](#d3) | Vulnerability-case bodies | `body/` models extended by the existing ones | One model with `changed_by` optional | More files, one rule written once |
| [D4](#d4) | Condensing AGENT.md for the budget | Condense prose | Move a section, or raise the budget | Three rules lost, a follow-up |
| [D5](#d5) | AGENT.md and conventions wording | Keep the first attempt's text | Rewrite from the brief | Not re-read line by line against D590 |
| [D6](#d6) | `DevOpsAgentRun` schema mode | Serialization override | Accept `-Input` and `-Output` split | Description text of the component changed |

## <a id="d1"></a>D1: Free-form JSON documents

**Chosen:** a named `RootModel[Dict[str, JsonValue]]` per document · **Where:** [`backend/models/src/erp_models/configuration/raw.py:13`](../../../backend/models/src/erp_models/configuration/raw.py#L13) · **Source:** plan, D590

| Option | For | Against |
| --- | --- | --- |
| ✅ Named RootModel | D590 names it; signatures stay typed; the scanner leaves `RootModel` bases alone | Each needs a file, exceptions and a `Test<Model>` |
| Dictionary kept in `FORCED_ANNOTATIONS` | No new model | The allow-list is for forced signatures only |

**Trade-off:** more files in `erp_models` for typed signatures everywhere.

**Revisit when:** D590 changes, or a document gains a fixed shape (then a field model).

## <a id="d2"></a>D2: Which refusals name their fields

**Chosen:** every route names fields, from `loc` only · **Where:** [`run_problem.py:171`](../../../backend/devops/src/erp_devops/api/exception_handlers/run_problem.py#L171) · **Source:** plan (person's choice, 2026-12-10)

| Option | For | Against |
| --- | --- | --- |
| ✅ All routes | One behaviour, no route list; the review accepted it | Customer, budget, rights and case bodies, and the vote (`request_id`), now return fields |
| Keep `UNNAMED_BODIES` | Responses unchanged | A list to maintain; criterion 4 asks for the same fields at fault |

**Trade-off:** an unknown key's name returns to its own sender, never a value.

**Revisit when:** a front end reads `fields`, or a body field name becomes sensitive.

## <a id="d3"></a>D3: Vulnerability-case bodies

**Chosen:** `body/` models without `changed_by`, extended by the existing models · **Where:** [`backend/models/src/erp_models/schema/requests/github/vulnerability_case/body/`](../../../backend/models/src/erp_models/schema/requests/github/vulnerability_case/body/creation.py) · **Source:** plan

| Option | For | Against |
| --- | --- | --- |
| ✅ Separate bodies | `changed_by` comes from the role header, so a body value is refused as an unknown key; rules written once | Three more models and a sub-folder |
| Reuse the full models | No new files | A caller could send `changed_by` |

**Trade-off:** more files for a body that cannot forge the actor.

**Revisit when:** the actor stops coming from the role header.

## <a id="d4"></a>D4: Condensing AGENT.md for the budget

**Chosen:** condense prose, keep every rule and link target · **Where:** [`AGENT.md`](../../../AGENT.md) · **Source:** FIX-AGENT.md

| Option | For | Against |
| --- | --- | --- |
| ✅ Condense | No new page; the budget tests pass | Three rules were lost (review follow-up) |
| Move a section to a linked page | Cuts more | New files outside the brief |
| Raise `ALWAYS_LOADED_BUDGET` | No edit | Weakens TKT-22's intent |

**Trade-off:** tighter wording now, three sentences restored later.

**Revisit when:** the follow-up restores them, or AGENT.md grows again.

## <a id="d5"></a>D5: AGENT.md and conventions wording

**Chosen:** keep the first attempt's text, rewrapped · **Where:** [`AGENT.md:405-408`](../../../AGENT.md#L405-L408), [`conventions.md:58`](../../../docs/technical/architecture/conventions.md#L58) · **Source:** K17

| Option | For | Against |
| --- | --- | --- |
| ✅ Keep | Less churn; already matched the brief | Not re-checked line by line against D590 beyond link and rule |
| Rewrite all three bullets | Fresh check | More churn, same content |

**Trade-off:** the reviewer accepted the match to D590.

**Revisit when:** D590 changes.

## <a id="d6"></a>D6: `DevOpsAgentRun` schema mode

**Chosen:** `json_schema_mode_override="serialization"` · **Where:** [`run.py:94`](../../../backend/models/src/erp_models/records/agent/devops_agent/run/run.py#L94) · **Source:** plan

| Option | For | Against |
| --- | --- | --- |
| ✅ Override | Its Decimal field would split the component into `-Input` and `-Output` as a request body; the override keeps the response schema | The docstring line changed the published description |
| Accept the split | No override | Changes a response schema, against criterion 7 |

**Trade-off:** a description text change, which the review accepted as documentation only.

**Revisit when:** the description should stay as it was: move the line to Notes.

## 📝 Assumptions behind the choices

- Fields named on every route, `request_id` for the vote: supports [D2](#d2).
- `DevOpsAgentRun` serialization mode: supports [D6](#d6).
- The RootModel placements and the `spend` request domain follow D590 and D582: supports [D1](#d1).
- K17 wording accepted by the reviewer: supports [D5](#d5).
- FIX-AGENT.md: only AGENT.md shrunk, the harness rules tests pass: supports [D4](#d4).
