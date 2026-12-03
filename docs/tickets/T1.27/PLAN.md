# T1.27: Requests through MCP and A2A, plan

**Plan:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [MCP](../../technical/interfaces/mcp.md#target-design-specified-in-gh-2-not-built-yet)
- [A2A](../../technical/interfaces/a2a.md#target-design-specified-in-gh-2-not-built-yet)
- [D412](../../specs/06-decisions/technical/d412-a2a-agents.md)
- [UC-F25-20](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md)
- [📝 UC-F25-14: Follow my request's status](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md)
- [📝 UC-F25-16: Offer the feature factory for a custom need](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md)
- [📝 UC-F25-24: Vote on declined requests](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md)
- [📏 BR-F3-34: All capabilities via the AI assistant](../../specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md)
- [📏 BR-F25-09: The customer is told in plain words](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md)
- [📏 BR-F25-10: Custom needs go to the feature factory](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md)
- [📏 BR-F25-17: Declined requests stay public as votes](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md)
- [🗄️ E-F25-01: Bug or feature request](../../specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md)
- [🗄️ E-F25-09: Request status](../../specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md)
- [🗄️ E-F25-14: Vote](../../specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md)
- [🔀 FL-F25-05: Tell the customer](../../specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md)
- [📜 D411: MCP server and client](../../specs/06-decisions/technical/d411-mcp-server-and-client.md)
- [S-F25-20](../../specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-20-requests-assistant.md)
<!-- /ticket:specs -->

## Summary

I planned T1.27 as 28 tasks over 8 waves, all in `backend/devops` (package `erp_devops`): 13 test-writer tasks in wave 1, 13 implementer tasks, then 2 doc-writer tasks.

**Approach.** Every F25 action becomes an MCP tool. A tool is built from one route of the service's own OpenAPI document, as the MCP design page says. The data file `conf/catalogs/assistant_tools.yaml` lists each tool with its route and the roles allowed to call it. The A2A agents use the same tools and the same rules (D412).

**Checks on every call.** A new `AssistantToolService` in the service layer does four things:

- It shows a caller only the tools its role allows, and refuses any other tool (acceptance criterion 1).
- It asks the user to confirm every tool that changes something (criterion 2).
- It writes each call to the audit trail with the caller. The audit entry gets a new kind, `tool_called`, and a new `caller` field.
- It checks that every catalogue entry names a real route. A test also checks that every `/v1/` route has a tool.

**Running a tool.** A new `RouteDispatcher` calls the route inside the same process and passes on the caller's role, company and user headers. The route then applies its own rights and company checks, so another company's request is refused (criterion 4).

**MCP.** A new `AssistantMcpServer` is served at `/assistant/mcp`, next to the existing copy server at `/mcp`. Both now share a new base class, `McpServer`. Confirmation uses MCP elicitation, so this server keeps a session per client.

**A2A.** `A2aRouter` serves the agent card at `/.well-known/agent-card.json` and JSON-RPC `message/send` at `/a2a`. A tool that changes something is held as an `input-required` task until the same caller confirms it. The held tasks are kept in memory, in `A2aTaskService` and `A2aTaskRepository`. These two routes are left out of the OpenAPI document.

**Dependency on T1.26.** T1.26 is not merged, so its Python interface is unknown. This plan therefore reaches T1.26 only through its HTTP routes, never its classes. The acceptance tests call the tools by name only: `report_request`, `my_requests`, `request_status`, `public_requests`, `vote`, `withdraw_vote`, `factory_offer` and `answer_factory_offer`. They run against the real application and cover criteria 3 to 8. Only two tasks depend on T1.26's code:

- K25 maps the tool names to T1.26's merged routes in the catalogue.
- K13 creates its test data through T1.26's merged public interface.

**Wiring and docs.** K26 wires everything into `AppFactory` and `AppLifespan` and regenerates the OpenAPI snapshot. Afterwards, `backend/devops/README.md` is updated with its graph (TKT-29), and so are the "Today" sections of `docs/technical/interfaces/mcp.md` and `a2a.md`. The ticket lists no screen, so the plan has no Playwright task.

**Layout.**

- New services and repositories follow the D576 shape (`service/<entity>/<entity>_service.py`), ready for when T1.40 converts `devops`.
- New code goes in new sub-packages: `api/tools`, `api/a2a`, `models/assistant`, `models/a2a/{cards,tasks}`, `service/assistant_tool`, `service/a2a_task` and `storage/a2a_task`. No folder goes past five files.
- No task changes a file T1.32 holds, or the container README `backend/README.md`.

## Assumptions

- Existing TICKET.md and PROGRESS.md in docs/tickets/T1.27/ were complete, so they were kept unchanged.
- Acceptance criteria 3 to 6 are derived from the use case's own criteria and the roadmap's 'Done when', not from a measure the specifications give.
- Criterion 7 takes 'the same tools and rules for every agent' of D412 as the rule the A2A agents follow.
- T1.26 is assumed to provide the status, offer and vote services that the tools call, as the ticket graph orders it.
- No budget is listed, because none is named for this ticket.
- No screen is built: the roadmap row puts this ticket in backend/devops only.
- T1.26 is not committed yet, so its Python interface is unknown (planner facts). Its approved PLAN.md predates T1.06, T1.08 and D576, and plans to use erp_context and erp_outbox, which the closed devops service may not link (D388). The plan therefore reaches T1.26 only through its HTTP routes. The tools are built from the service's OpenAPI document, as docs/technical/interfaces/mcp.md says. Only K25 (catalogue) and K13 (acceptance) read T1.26's merged code. The seven T1.26 tool names are pinned. Their paths are taken from T1.26's PLAN.md (K13, K14): GET /v1/requests, GET /v1/requests/{number}, GET /v1/public-requests, POST and DELETE /v1/public-requests/{number}/vote, GET /v1/requests/{number}/factory-offer and POST .../answer. K25 maps the names to the routes actually merged.
- Every F25 action is one MCP tool per /v1/ route of the devops application, listed with its roles in backend/devops/conf/catalogs/assistant_tools.yaml. Only GET /v1/health is hidden. A test fails when a /v1/ route has no tool (BR-F3-34). A catalogue entry with no route stops the application from building.
- The caller identifies itself with headers: X-SimpleERP-Role (the existing RoleGuard header), X-Company-Id and X-User-Id. These headers are forwarded to the route, so each route applies its own rights and company checks, and another company's request is refused by the route. The company and user header names sit only in ToolCaller's ClassVars, to be aligned with T1.26's merged routes. The specifications do not settle these names.
- The ticket does not build OAuth 2.1 sign-in, signed agent cards, mutual TLS for partners, KEDA pods behind Kubernetes Services, the tool-search tool, or SimpleERP as an MCP client. The ticket's area is backend/devops only, and its roadmap row names none of them.
- Write tools are always confirmed through MCP elicitation. Per-session pre-approval is not built, which is the most conservative choice. A client without the elicitation capability cannot run a write tool. So the assistant MCP server is stateful, at /assistant/mcp, next to the existing copy server at /mcp.
- Over A2A, a write skill answers 'input-required' and runs only when the same caller (same role, company and user) confirms it in the same task. Held tasks are kept in memory in the service until they are answered or the service restarts. A store shared between pods is a follow-up.
- The customer tools of UC-F25-20 (report_request, my_requests, request_status, public_requests, vote, withdraw_vote, factory_offer, answer_factory_offer) get the roles owner and administrator, the personas of UC-F25-20. Agent routes keep the roles of their RoleGuard. The specifications name no other role for these tools.
- The intake route takes the company from its request body. The tools forward the body unchanged, so checking that a reported request names the caller's company stays with the intake route. This is a follow-up if the reviewer wants it enforced.
- Each tool call is audited with a new audit kind, 'tool_called'. The tool name is the subject, and a new 'caller' field holds 'role:company:user'. No arguments, answers or secrets are stored or logged.
- The A2A side uses protocol version 0.3.0, the card path /.well-known/agent-card.json, and JSON-RPC 'message/send' at /a2a, kept out of the OpenAPI document so that every OpenAPI path stays under /v1/. The card lists every tool as a skill, and rights apply when a skill is called. These are facts of the A2A protocol, not of SimpleERP's specifications.
- New services and repositories follow the D576 entity shape (service/<entity>/<entity>_service.py on devops's own BaseService or AuditingService), although devops is still in ENTITY_LAYERS_PENDING, so that T1.40 has nothing to convert.
- The ticket lists no screen (screens come with T1.35), so the plan has no Playwright task (TKT-21). backend/README.md is a container README that ticket_tree.py integrate redraws, so no task owns it (TKT-29).
- No relayed user request was given to this planner beyond the workflow's task, so nothing was set aside under TKT-19.

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07), [K08](#k08), [K09](#k09), [K10](#k10), [K11](#k11), [K12](#k12), [K13](#k13) | 8 of 13 |
| 2 | [K14](#k14), [K16](#k16), [K17](#k17) | 3 of 3 |
| 3 | [K15](#k15), [K18](#k18) | 2 of 2 |
| 4 | [K19](#k19), [K20](#k20) | 2 of 2 |
| 5 | [K21](#k21), [K22](#k22) | 2 of 2 |
| 6 | [K23](#k23), [K24](#k24), [K25](#k25) | 3 of 3 |
| 7 | [K26](#k26) | 1 of 1 |
| 8 | [K27](#k27), [K28](#k28) | 2 of 2 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests: audit entry of a tool call (models) | 🧪 test-writer | none | [K14](#k14) |
| 1 | [K02](#k02) Tests: the auditing service records the caller | 🧪 test-writer | none | [K15](#k15) |
| 1 | [K03](#k03) Tests: assistant tool models (rule, catalogue, caller, method) | 🧪 test-writer | none | [K16](#k16) |
| 1 | [K04](#k04) Tests: A2A agent card models | 🧪 test-writer | none | [K17](#k17) |
| 1 | [K05](#k05) Tests: A2A task models (state, skill call, task, held call) | 🧪 test-writer | none | [K18](#k18) |
| 1 | [K06](#k06) Tests: assistant tool service (rights, confirmation, audit, routes) | 🧪 test-writer | none | [K19](#k19) |
| 1 | [K07](#k07) Tests: A2A task repository (held write skills, in memory) | 🧪 test-writer | none | [K20](#k20) |
| 1 | [K08](#k08) Tests: A2A task service (hold and take a write skill) | 🧪 test-writer | none | [K21](#k21) |
| 1 | [K09](#k09) Tests: route dispatcher, tool schema builder and their test support | 🧪 test-writer | none | [K22](#k22) |
| 1 | [K10](#k10) Tests: MCP server base and the assistant MCP server (rights, confirmation, audit) | 🧪 test-writer | none | [K23](#k23) |
| 1 | [K11](#k11) Tests: A2A router (agent card, message/send, confirmation) | 🧪 test-writer | none | [K24](#k24) |
| 1 | [K12](#k12) Tests: wiring of the assistant MCP server and the A2A agents into the application | 🧪 test-writer | none | [K26](#k26) |
| 1 | [K13](#k13) Tests: the tools and A2A agents against the real service (acceptance) and catalogue coverage | 🧪 test-writer | none | [K25](#k25), [K26](#k26) |
| 2 | [K14](#k14) Models: the tool-call audit kind and the caller of an audit entry | 🐍 implementer | [K01](#k01) | [K15](#k15), [K19](#k19), [K26](#k26) |
| 2 | [K16](#k16) Models: assistant tool rule, catalogue, caller and method | 🐍 implementer | [K03](#k03) | [K18](#k18), [K19](#k19), [K22](#k22), [K25](#k25) |
| 2 | [K17](#k17) Models: A2A agent card and skill | 🐍 implementer | [K04](#k04) | [K24](#k24) |
| 3 | [K15](#k15) Service: the auditing service records the caller | 🐍 implementer | [K02](#k02), [K14](#k14) | [K19](#k19) |
| 3 | [K18](#k18) Models: A2A task state, skill call, task and held call | 🐍 implementer | [K05](#k05), [K16](#k16) | [K20](#k20), [K24](#k24) |
| 4 | [K19](#k19) Service: assistant tool rights, confirmation and audit | 🐍 implementer | [K06](#k06), [K14](#k14), [K15](#k15), [K16](#k16) | [K22](#k22), [K23](#k23), [K24](#k24), [K25](#k25) |
| 4 | [K20](#k20) Storage: A2A task repository (in memory) | 🐍 implementer | [K07](#k07), [K18](#k18) | [K21](#k21) |
| 5 | [K21](#k21) Service: A2A task service (hold a write skill until its caller confirms) | 🐍 implementer | [K08](#k08), [K20](#k20) | [K24](#k24) |
| 5 | [K22](#k22) API: route dispatcher and tool schema builder | 🐍 implementer | [K09](#k09), [K16](#k16), [K19](#k19) | [K23](#k23), [K24](#k24), [K25](#k25) |
| 6 | [K23](#k23) API: MCP server base and the assistant MCP server | 🐍 implementer | [K10](#k10), [K19](#k19), [K22](#k22) | [K26](#k26) |
| 6 | [K24](#k24) API: A2A router (agent card and message/send) | 🐍 implementer | [K11](#k11), [K17](#k17), [K18](#k18), [K19](#k19), [K21](#k21), [K22](#k22) | [K26](#k26) |
| 6 | [K25](#k25) Catalogue: every F25 action as a tool (conf/catalogs/assistant_tools.yaml) | 🐍 implementer | [K13](#k13), [K16](#k16), [K19](#k19), [K22](#k22) | [K26](#k26) |
| 7 | [K26](#k26) API: wire the assistant MCP server and the A2A agents into the devops application | 🐍 implementer | [K12](#k12), [K13](#k13), [K14](#k14), [K23](#k23), [K24](#k24), [K25](#k25) | [K27](#k27), [K28](#k28) |
| 8 | [K27](#k27) README of the devops service: the tools and the A2A agents | 📝 doc-writer | [K26](#k26) | none |
| 8 | [K28](#k28) Design pages: what is built of MCP and A2A | 📝 doc-writer | [K26](#k26) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests: audit entry of a tool call (models)"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests: the auditing service records the caller"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests: assistant tool models (rule, catalogue, caller, method)"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Tests: A2A agent card models"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Tests: A2A task models (state, skill call, task, held call)"]:::test_writer
    K06["K06 · 🧪 test-writer<br/>Tests: assistant tool service (rights, confirmation, audit, routes)"]:::test_writer
    K07["K07 · 🧪 test-writer<br/>Tests: A2A task repository (held write skills, in memory)"]:::test_writer
    K08["K08 · 🧪 test-writer<br/>Tests: A2A task service (hold and take a write skill)"]:::test_writer
    K09["K09 · 🧪 test-writer<br/>Tests: route dispatcher, tool schema builder and their test support"]:::test_writer
    K10["K10 · 🧪 test-writer<br/>Tests: MCP server base and the assistant MCP server (rights, confirmation, audit)"]:::test_writer
    K11["K11 · 🧪 test-writer<br/>Tests: A2A router (agent card, message/send, confirmation)"]:::test_writer
    K12["K12 · 🧪 test-writer<br/>Tests: wiring of the assistant MCP server and the A2A agents into the application"]:::test_writer
    K13["K13 · 🧪 test-writer<br/>Tests: the tools and A2A agents against the real service (acceptance) and catalogue coverage"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K14["K14 · 🐍 implementer<br/>Models: the tool-call audit kind and the caller of an audit entry"]:::implementer
    K16["K16 · 🐍 implementer<br/>Models: assistant tool rule, catalogue, caller and method"]:::implementer
    K17["K17 · 🐍 implementer<br/>Models: A2A agent card and skill"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K15["K15 · 🐍 implementer<br/>Service: the auditing service records the caller"]:::implementer
    K18["K18 · 🐍 implementer<br/>Models: A2A task state, skill call, task and held call"]:::implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K19["K19 · 🐍 implementer<br/>Service: assistant tool rights, confirmation and audit"]:::implementer
    K20["K20 · 🐍 implementer<br/>Storage: A2A task repository (in memory)"]:::implementer
  end
  subgraph W5["Wave 5"]
    direction TB
    K21["K21 · 🐍 implementer<br/>Service: A2A task service (hold a write skill until its caller confirms)"]:::implementer
    K22["K22 · 🐍 implementer<br/>API: route dispatcher and tool schema builder"]:::implementer
  end
  subgraph W6["Wave 6"]
    direction TB
    K23["K23 · 🐍 implementer<br/>API: MCP server base and the assistant MCP server"]:::implementer
    K24["K24 · 🐍 implementer<br/>API: A2A router (agent card and message/send)"]:::implementer
    K25["K25 · 🐍 implementer<br/>Catalogue: every F25 action as a tool (conf/catalogs/assistant_tools.yaml)"]:::implementer
  end
  subgraph W7["Wave 7"]
    direction TB
    K26["K26 · 🐍 implementer<br/>API: wire the assistant MCP server and the A2A agents into the devops application"]:::implementer
  end
  subgraph W8["Wave 8"]
    direction TB
    K27["K27 · 📝 doc-writer<br/>README of the devops service: the tools and the A2A agents"]:::doc_writer
    K28["K28 · 📝 doc-writer<br/>Design pages: what is built of MCP and A2A"]:::doc_writer
  end
  K01 --> K14
  K03 --> K16
  K04 --> K17
  K02 --> K15
  K14 --> K15
  K05 --> K18
  K16 --> K18
  K06 --> K19
  K14 --> K19
  K15 --> K19
  K16 --> K19
  K07 --> K20
  K18 --> K20
  K08 --> K21
  K20 --> K21
  K09 --> K22
  K16 --> K22
  K19 --> K22
  K10 --> K23
  K19 --> K23
  K22 --> K23
  K11 --> K24
  K17 --> K24
  K18 --> K24
  K19 --> K24
  K21 --> K24
  K22 --> K24
  K13 --> K25
  K16 --> K25
  K19 --> K25
  K22 --> K25
  K12 --> K26
  K13 --> K26
  K14 --> K26
  K23 --> K26
  K24 --> K26
  K25 --> K26
  K26 --> K27
  K26 --> K28
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests: audit entry of a tool call (models)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K14](#k14) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/models/audit/test_audit_entry.py`
- `backend/devops/tests/models/audit/test_enums.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the two files, and `uv run --all-packages pytest --collect-only -q backend/devops/tests/models/audit/test_audit_entry.py backend/devops/tests/models/audit/test_enums.py` collects them.

**Brief:**

Extend the existing model tests of the audit trail so that every MCP tool or A2A skill call can be audited with its caller. The MCP design page (docs/technical/interfaces/mcp.md) says every call is audited with its caller, and BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md) and UC-F25-20 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md, 'Audit events') apply. Keep every existing test. Add tests for:
- the new member `AuditKind.TOOL_CALLED` ('tool_called');
- the new `caller` field: defaults to None, None stays None, it is stripped, and white space, an empty text, a bool, an int or a text over CALLER_MAX are refused with SEAuditEntryInvalidCaller;
- a TOOL_CALLED entry without a caller raises SEAuditEntryInvalidCaller, and one without a subject raises SEAuditEntryInvalidSubject;
- a TOOL_CALLED entry needs no run_id;
- the round trip through model_dump_json keeps the caller.
The six model tests (AGENT.md 'Tests') must still hold with the new field. Test rules (AGENT.md): one Test&lt;Subject> class per file, sentence names, specific pytest.raises, parametrize, no mocks, no __init__.py. Prove the files load (TKT-4) with `uv run --all-packages pytest --collect-only -q <files>`.

Interface (the tests and the code meet on it): erp_devops.models.audit.enums.AuditKind (StrEnum, @unique): the existing members are unchanged (RUN_RECORDED 'run_recorded', READ 'read', WRITE 'write', RIGHT_CHANGED 'right_changed', RIGHT_REFUSED 'right_refused'), plus TOOL_CALLED = 'tool_called' (an MCP tool or an A2A skill was called, BR-F3-34).
erp_devops.models.audit.audit_entry.AuditEntry (BaseModel, extra='forbid', frozen=True): the existing fields and rules are unchanged, plus:
  CALLER_MAX: ClassVar[int] = 256
  CALLER_KINDS: ClassVar[Tuple[AuditKind, ...]] = (AuditKind.TOOL_CALLED,)
  SUBJECT_KINDS also holds AuditKind.TOOL_CALLED (a tool-call entry names the tool as its subject). TOOL_CALLED is in neither RUN_KINDS nor RIGHT_KINDS.
  caller: Optional[str] = Field(default=None, description='Who called the tool, as role:company:user.')
  @field_validator('caller', mode='before') validate_caller: None stays None. A str is stripped and must fullmatch TOKEN_PATTERN (no white space) and be at most CALLER_MAX long. Anything else (bool, int, empty, white space, too long) raises SEAuditEntryInvalidCaller.
  The existing model validator validate_kind_fields also refuses a kind of CALLER_KINDS whose caller is None with SEAuditEntryInvalidCaller, and a TOOL_CALLED entry without a subject with SEAuditEntryInvalidSubject.
erp_devops.models.audit.exceptions.SEAuditEntryInvalidCaller: a subclass of SEInvalidAuditEntryException in exceptions/audit_entry_exceptions.py, sorted among the others and re-exported by exceptions/__init__.py in its sorted __all__.

### <a id="k02"></a>K02: Tests: the auditing service records the caller

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K15](#k15) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/entities/services/test_auditing.py`
- `backend/devops/tests/support/audit/sample_auditing.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the two files, and `uv run --all-packages pytest --collect-only -q backend/devops/tests/entities/services/test_auditing.py` collects them.

**Brief:**

Extend the tests of `AuditingService._record` so that a tool call is recorded with its caller. The MCP design page (docs/technical/interfaces/mcp.md: every call is audited with its caller) and BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md) apply. Add to the test helper `SampleAuditingService` (tests/service/audit/sample_auditing_service.py) an async method `record_tool_call(subject: str, caller: str, decision: AuditDecision = AuditDecision.ALLOWED) -> AuditEntry`, which calls `self._record(AuditKind.TOOL_CALLED, decision, subject=subject, caller=caller)`. Then test that:
- the stored entry carries the caller, the subject and the decision;
- the existing recordings still store `caller` None.
Keep every existing test. Test rules (AGENT.md): one Test&lt;Subject> class per file, sentence names, no mocks, real AuditRepository under tmp_path, no __init__.py. Prove the files load (TKT-4).

Interface (the tests and the code meet on it): erp_devops.service.audit.auditing_service.AuditingService[ResourceT, KeyT, CreateT, ChangeT, QueryT](BaseService[...]): its constructor is unchanged, (audit: AuditRepository, logger: Optional[Logger] = None).
  async _record(self, kind: AuditKind, decision: AuditDecision, run_id: Optional[str] = None, request: Optional[int] = None, repository: Optional[str] = None, subject: Optional[str] = None, actor: Optional[ActorRole] = None, caller: Optional[str] = None) -> AuditEntry. The new last keyword `caller` is written to AuditEntry.caller. Everything else is unchanged: entry_id is uuid4().hex, at is datetime.now(UTC), and the entry is appended with audit.create.
erp_devops.service.audit.audit_service.AuditService.record keeps its signature.
Models used: erp_devops.models.audit.enums.AuditKind.TOOL_CALLED and AuditEntry.caller (K14).

### <a id="k03"></a>K03: Tests: assistant tool models (rule, catalogue, caller, method)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K16](#k16) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/models/assistant/test_enums.py`
- `backend/devops/tests/models/assistant/test_tool_rule.py`
- `backend/devops/tests/models/assistant/test_tool_catalog.py`
- `backend/devops/tests/models/assistant/test_tool_caller.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the four files, and `uv run --all-packages pytest --collect-only -q backend/devops/tests/models/assistant` fails only on imports of the pinned erp_devops.models.assistant modules not written yet.

**Brief:**

Write the model tests of the MCP tools and A2A skills. Each tool maps one F25 action, a route of the service, to the roles allowed to call it. Specs: BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md: every capability within the user's rights), the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md, 'MCP tools'), D411 (docs/specs/06-decisions/technical/d411-mcp-server-and-client.md), the MCP design page (docs/technical/interfaces/mcp.md: tools generated from the service's OpenAPI and filtered by rights), UC-F25-20 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md, 'Permissions: own company').
Cover:
- each model's six tests (AGENT.md 'Tests'), plus the cross-field and duplicate cases of the interface;
- `ToolCaller.from_headers` with a Starlette `Headers` and a plain dict, including a missing role;
- `forwarded_headers` and `audit_label`;
- `ToolCatalog.load` on a good file, a missing file and a broken file, written under tmp_path;
- `test_enums.py` with one TestEnums class checking the members and values of ToolMethod.
Test rules (AGENT.md): one Test&lt;Subject> class per file, sentence names, specific pytest.raises, parametrize, no mocks, no __init__.py. The code does not exist yet: write against the pinned names. Prove the files load (TKT-4).

Interface (the tests and the code meet on it): Package erp_devops.models.assistant (devops keeps its own models, D388). Each exception base is built like SEInvalidAuditEntryException of erp_devops.models.audit.exceptions, so that it is raised as is through pydantic.
- erp_devops.models.assistant.enums.ToolMethod (StrEnum, @unique): DELETE='DELETE', GET='GET', PATCH='PATCH', POST='POST', PUT='PUT'.
- erp_devops.models.assistant.tool_rule.ToolRule(BaseModel; extra='forbid', frozen=True): one MCP tool and A2A skill, mapped to one route of the service.
  ClassVars: NAME_PATTERN = re.compile(r'[a-z][a-z0-9_]*'), NAME_MAX = 64, PATH_PREFIX = '/v1/'.
  Fields:
    name: str (fullmatch NAME_PATTERN, at most NAME_MAX)
    method: ToolMethod (text in any case accepted, e.g. 'get')
    path: str (stripped, starts with PATH_PREFIX, no white space)
    roles: List[str] (non-empty list of stripped non-empty role names, no duplicates)
    description: str (stripped, non-empty)
  Property route -> str: f'{method.value} {path}', e.g. 'GET /v1/requests/{number}'.
  Validators validate_name, validate_method, validate_path, validate_roles and validate_description (mode='before') refuse a bool wherever text is expected.
  Exceptions (erp_devops.models.assistant.exceptions, file exceptions/tool_rule_exceptions.py): SEInvalidToolRuleException first, then SEToolRuleInvalidDescription, SEToolRuleInvalidMethod, SEToolRuleInvalidName, SEToolRuleInvalidPath, SEToolRuleInvalidRoles.
- erp_devops.models.assistant.tool_catalog.ToolCatalog(erp_devops.models.sanitising.yaml_catalog.YamlCatalog), with UNREADABLE = SEToolCatalogUnreadable.
  Fields:
    tools: List[ToolRule] (non-empty; two rules with the same name or the same route raise SEToolCatalogInvalidTools)
    hidden: List[str] = [] (the routes deliberately not exposed, each 'METHOD /path' with METHOD a ToolMethod value; a malformed entry, or one that is also a tool's route, raises SEToolCatalogInvalidHidden)
  load(path: Path) -> ToolCatalog (inherited classmethod): a missing or broken file raises SEToolCatalogUnreadable.
  Exceptions (exceptions/tool_catalog_exceptions.py): SEInvalidToolCatalogException first, then SEToolCatalogInvalidHidden, SEToolCatalogInvalidTools, SEToolCatalogUnreadable.
- erp_devops.models.assistant.tool_caller.ToolCaller(BaseModel; extra='forbid', frozen=True): who calls a tool.
  ClassVars: ROLE_HEADER = 'X-SimpleERP-Role' (the same as erp_devops.api.role_guard.RoleGuard.HEADER), COMPANY_HEADER = 'X-Company-Id', USER_HEADER = 'X-User-Id', TOKEN_PATTERN = re.compile(r'\S+'), ANONYMOUS = '-'.
  Fields:
    role: str (stripped token, required)
    company_id: Optional[str] = None (stripped token; None stays None; empty refused)
    user_id: Optional[str] = None (stripped token; None stays None; empty refused)
  classmethod from_headers(headers: Mapping[str, str]) -> ToolCaller: reads the three headers, case-insensitively when the mapping is Starlette's Headers. A missing or blank role raises SEToolCallerInvalidRole, and a missing company or user stays None.
  forwarded_headers() -> Dict[str, str]: {ROLE_HEADER: role}, plus COMPANY_HEADER and USER_HEADER when they are set.
  Property audit_label -> str: f'{role}:{company_id or ANONYMOUS}:{user_id or ANONYMOUS}'.
  Exceptions (exceptions/tool_caller_exceptions.py): SEInvalidToolCallerException first, then SEToolCallerInvalidCompanyId, SEToolCallerInvalidRole, SEToolCallerInvalidUserId.

### <a id="k04"></a>K04: Tests: A2A agent card models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/models/a2a/cards/test_agent_skill.py`
- `backend/devops/tests/models/a2a/cards/test_agent_card.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the two files, and `uv run --all-packages pytest --collect-only -q backend/devops/tests/models/a2a/cards` fails only on imports of the pinned modules not written yet.

**Brief:**

Write the model tests of the A2A agent card. Specs: D412 (docs/specs/06-decisions/technical/d412-a2a-agents.md: agent cards with skills built from the use cases, the same tools and rules for every agent), the A2A design page (docs/technical/interfaces/a2a.md), the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md, 'A2A skills'). Cover:
- the six model tests of each model (AGENT.md 'Tests');
- the duplicate skill ids of a card;
- a relative or non-http URL;
- the camelCase keys of `model_dump(by_alias=True, mode='json')` (protocolVersion, defaultInputModes, defaultOutputModes), and that a card is built from either the snake-case or the camelCase names.
Test rules (AGENT.md): one Test&lt;Subject> class per file, sentence names, specific pytest.raises, parametrize, no mocks, no __init__.py. The code does not exist yet: write against the pinned names. Prove the files load (TKT-4).

Interface (the tests and the code meet on it): Package erp_devops.models.a2a.cards. Each exception base is built like SEInvalidAuditEntryException of erp_devops.models.audit.exceptions.
- erp_devops.models.a2a.cards.agent_skill.AgentSkill(BaseModel; extra='forbid', frozen=True): one A2A skill of the agent card.
  Fields:
    id: str (fullmatch r'[a-z][a-z0-9_]*', the tool name)
    name: str (stripped, non-empty)
    description: str (stripped, non-empty)
    tags: List[str] = [] (default_factory; stripped non-empty items; None becomes [])
  Exceptions (erp_devops.models.a2a.cards.exceptions, file exceptions/agent_skill_exceptions.py): SEInvalidAgentSkillException first, then SEAgentSkillInvalidDescription, SEAgentSkillInvalidId, SEAgentSkillInvalidName, SEAgentSkillInvalidTags.
- erp_devops.models.a2a.cards.agent_card.AgentCard(BaseModel; extra='forbid', frozen=True, alias_generator=pydantic.alias_generators.to_camel, populate_by_name=True): the A2A agent card.
  ClassVars: PROTOCOL_VERSION = '0.3.0', MODE = 'application/json'.
  Fields:
    name: str (stripped, non-empty)
    description: str (stripped, non-empty)
    url: str (absolute http or https URL)
    version: str (stripped, non-empty)
    protocol_version: str = PROTOCOL_VERSION
    capabilities: Dict[str, bool] = {'streaming': False, 'pushNotifications': False}
    default_input_modes: List[str] = ['application/json']
    default_output_modes: List[str] = ['application/json']
    skills: List[AgentSkill] (may be empty; duplicate ids refused)
  model_dump(by_alias=True, mode='json') writes the keys in camelCase: protocolVersion, defaultInputModes, defaultOutputModes.
  Exceptions (exceptions/agent_card_exceptions.py): SEInvalidAgentCardException first, then SEAgentCardInvalidCapabilities, SEAgentCardInvalidDescription, SEAgentCardInvalidModes, SEAgentCardInvalidName, SEAgentCardInvalidProtocolVersion, SEAgentCardInvalidSkills, SEAgentCardInvalidUrl, SEAgentCardInvalidVersion.

### <a id="k05"></a>K05: Tests: A2A task models (state, skill call, task, held call)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K18](#k18) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/models/a2a/tasks/test_enums.py`
- `backend/devops/tests/models/a2a/tasks/test_skill_call.py`
- `backend/devops/tests/models/a2a/tasks/test_a2a_task.py`
- `backend/devops/tests/models/a2a/tasks/test_pending_skill_call.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the four files, and `uv run --all-packages pytest --collect-only -q backend/devops/tests/models/a2a/tasks` fails only on imports of the pinned modules not written yet.

**Brief:**

Write the model tests of the A2A tasks. In D412 (docs/specs/06-decisions/technical/d412-a2a-agents.md) and the A2A design page (docs/technical/interfaces/a2a.md), tasks run with the caller's rights, and every agent acts under the same rights and confirmations. The MCP design page (docs/technical/interfaces/mcp.md: write tools ask the user's confirmation) and BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md) also apply. Cover:
- the six model tests of each model (AGENT.md 'Tests');
- both valid shapes of SkillCall (a new call, an answer to a held task) and every invalid mix (SESkillCallInvalidShape);
- a PendingSkillCall whose call is an answer, which is refused;
- the A2aTaskState members and values in TestEnums.
Test rules (AGENT.md): one Test&lt;Subject> class per file, sentence names, specific pytest.raises, parametrize, no mocks, no __init__.py. The code does not exist yet: write against the pinned names. Prove the files load (TKT-4).

Interface (the tests and the code meet on it): Package erp_devops.models.a2a.tasks. Each exception base is built like SEInvalidAuditEntryException of erp_devops.models.audit.exceptions.
- erp_devops.models.a2a.tasks.enums.A2aTaskState (StrEnum, @unique): CANCELED='canceled', COMPLETED='completed', FAILED='failed', INPUT_REQUIRED='input-required', REJECTED='rejected'.
- erp_devops.models.a2a.tasks.skill_call.SkillCall(BaseModel; extra='forbid', frozen=True): what one A2A message asks.
  Fields:
    skill: Optional[str] = None (fullmatch r'[a-z][a-z0-9_]*')
    arguments: Dict[str, JsonValue] = {} (default_factory; None becomes {}; a non-mapping raises SESkillCallInvalidArguments)
    task_id: Optional[str] = None (stripped token)
    confirm: Optional[bool] = None (bool only)
  model_validator(mode='after'): a call has exactly one of two shapes. A new call has skill set and task_id and confirm None. An answer to a held task has task_id and confirm set and skill None. Anything else raises SESkillCallInvalidShape.
  Property is_answer -> bool: task_id is not None.
  Exceptions (erp_devops.models.a2a.tasks.exceptions, file exceptions/skill_call_exceptions.py): SEInvalidSkillCallException first, then SESkillCallInvalidArguments, SESkillCallInvalidConfirm, SESkillCallInvalidShape, SESkillCallInvalidSkill, SESkillCallInvalidTaskId.
- erp_devops.models.a2a.tasks.a2a_task.A2aTask(BaseModel; extra='forbid', frozen=True): the agent's answer to one message.
  Fields:
    id: str (stripped token)
    state: A2aTaskState
    message: Optional[str] = None (stripped, non-empty when given)
    result: Optional[JsonValue] = None
  Exceptions (exceptions/a2a_task_exceptions.py): SEInvalidA2aTaskException first, then SEA2aTaskInvalidId, SEA2aTaskInvalidMessage, SEA2aTaskInvalidResult, SEA2aTaskInvalidState.
- erp_devops.models.a2a.tasks.pending_skill_call.PendingSkillCall(BaseModel; extra='forbid', frozen=True): a write skill held until its caller confirms it.
  ClassVar TASK_ID_PATTERN = re.compile(r'[0-9a-f]{32}').
  Fields:
    task_id: str (32 lowercase hexadecimal characters)
    caller: erp_devops.models.assistant.tool_caller.ToolCaller
    call: SkillCall (must be a new call, never an answer)
  Exceptions (exceptions/pending_skill_call_exceptions.py): SEInvalidPendingSkillCallException first, then SEPendingSkillCallInvalidCall, SEPendingSkillCallInvalidCaller, SEPendingSkillCallInvalidTaskId.
ToolCaller (K16): erp_devops.models.assistant.tool_caller.ToolCaller(role: str, company_id: Optional[str] = None, user_id: Optional[str] = None), frozen.

### <a id="k06"></a>K06: Tests: assistant tool service (rights, confirmation, audit, routes)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K19](#k19) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/assistant_tool/test_assistant_tool_service.py`
- `backend/devops/tests/service/assistant_tool/conftest.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the two files, and `uv run --all-packages pytest --collect-only -q backend/devops/tests/service/assistant_tool` fails only on imports of the pinned modules not written yet.

**Brief:**

Write the service tests of the rules every tool follows. BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md) requires every capability within the user's rights. The MCP design page (docs/technical/interfaces/mcp.md) has read tools run directly, write tools ask confirmation, and every call audited with its caller. D411 (docs/specs/06-decisions/technical/d411-mcp-server-and-client.md), D412 (docs/specs/06-decisions/technical/d412-a2a-agents.md: the same tools and rules for every agent) and UC-F25-20 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md) also apply. Cover:
- ticket acceptance criterion 1: a role not in a rule is refused with SEAssistantToolForbiddenError and audited REFUSED with the caller label;
- an unknown tool is refused with SEAssistantToolUnknownError and audited with subject 'unknown' when its name is not a tool name;
- visible() filters by role;
- needs_confirmation, parametrised over every ToolMethod (criterion 2: GET runs directly, every other method needs the user's confirmation);
- audit_call writes a TOOL_CALLED entry with subject and caller;
- check_routes raises SEAssistantToolRouteMissingError for a rule without its route;
- uncovered() lists the /v1/ routes that are neither tool nor hidden, and ignores the others;
- create, update, delete and list raise SEOperationNotSupportedError.
In conftest.py, build a ToolCatalog in code and a real AuditRepository on a StoreConfig(audit_path=str(tmp_path / 'audit.jsonl')). Read the audit back with AuditRepository.list(AuditQuery()). Test rules (AGENT.md): one Test&lt;Subject> class, sentence names, specific pytest.raises, parametrize, no mocks, no __init__.py. Prove the files load (TKT-4).

Interface (the tests and the code meet on it): erp_devops.service.assistant_tool.assistant_tool_service.AssistantToolService(erp_devops.service.audit.auditing_service.AuditingService[ToolRule, str, NoPayload, NoPayload, ToolCaller]): the rights, confirmations and audit of the MCP tools and A2A skills (BR-F3-34).
  __init__(self, catalog: ToolCatalog, store: StoreConfig, repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None). The repository defaults to AuditRepository(Path(store.audit_path), logger), as AuditService does. Attributes: catalog, store, audit, logger.
  Sync public methods:
    rules() -> List[ToolRule]: every rule of the catalogue, in its order.
    visible(caller: ToolCaller) -> List[ToolRule]: the rules whose roles hold caller.role, in catalogue order.
    needs_confirmation(rule: ToolRule) -> bool: False for ToolMethod.GET, True for POST, PUT, PATCH and DELETE (match/case).
    check_routes(routes: Set[Tuple[ToolMethod, str]]) -> None: raises SEAssistantToolRouteMissingError when a rule's (method, path) is not in routes.
    uncovered(routes: Set[Tuple[ToolMethod, str]]) -> List[str]: the sorted 'METHOD /path' of the routes whose path starts with '/v1/' and that are neither a rule's route nor in catalog.hidden.
  Async public methods:
    get(key: str) -> Optional[ToolRule]: the rule of that name, or None.
    create(payload: NoPayload), update(key: str, change: NoPayload), delete(key: str), list(query: ToolCaller): each raises self._unsupported('&lt;operation>'), an erp_devops SEOperationNotSupportedError.
    authorise(caller: ToolCaller, name: str) -> ToolRule: for an unknown name, audits TOOL_CALLED REFUSED then raises SEAssistantToolUnknownError. When caller.role is not in rule.roles, audits TOOL_CALLED REFUSED then raises SEAssistantToolForbiddenError. Otherwise returns the rule and audits nothing.
    audit_call(caller: ToolCaller, name: str, decision: AuditDecision) -> AuditEntry: records AuditKind.TOOL_CALLED through self._record(..., subject=&lt;subject>, caller=caller.audit_label). The subject is the name when it fullmatches ToolRule.NAME_PATTERN and is at most ToolRule.NAME_MAX long, else 'unknown'.
  Exceptions (erp_devops.service.assistant_tool.exceptions, file exceptions/assistant_tool_errors.py): SEAssistantToolError(Exception) is the base, then SEAssistantToolForbiddenError, SEAssistantToolRouteMissingError and SEAssistantToolUnknownError, each a subclass of SEAssistantToolError. The messages never quote the caller's company or user.
Uses:
- ToolCatalog, ToolRule, ToolCaller and ToolMethod of erp_devops.models.assistant (K16);
- AuditKind.TOOL_CALLED and AuditEntry.caller (K14), and AuditingService._record(..., caller=...) (K15);
- erp_devops.models.store.store_config.StoreConfig(audit_path: str);
- erp_devops.models.audit.enums.AuditDecision, erp_devops.models.base.no_payload.NoPayload, erp_devops.storage.audit.audit_repository.AuditRepository and erp_devops.models.audit.audit_query.AuditQuery.

### <a id="k07"></a>K07: Tests: A2A task repository (held write skills, in memory)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K20](#k20) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/storage/a2a_task/test_a2a_task_repository.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the file, and `uv run --all-packages pytest --collect-only -q backend/devops/tests/storage/a2a_task` fails only on imports of the pinned modules not written yet.

**Brief:**

Write the storage tests of the A2A write skills held until their caller confirms them. D412 (docs/specs/06-decisions/technical/d412-a2a-agents.md) and the A2A design page (docs/technical/interfaces/a2a.md) say confirmations apply to every agent. The MCP design page (docs/technical/interfaces/mcp.md) has write tools ask confirmation. Cover:
- create then read;
- a second create with the same task id raises SEA2aTaskStorageDuplicateError;
- read of an unknown key returns None;
- delete removes the record, and deleting an unknown key does nothing;
- update and list raise SEOperationNotSupportedError.
Build the PendingSkillCall and ToolCaller in the test. Test rules (AGENT.md): one Test&lt;Subject> class, sentence names, specific pytest.raises, no mocks, no __init__.py. Prove the file loads (TKT-4).

Interface (the tests and the code meet on it): erp_devops.storage.a2a_task.a2a_task_repository.A2aTaskRepository(erp_devops.entities.base_repository.BaseRepository[PendingSkillCall, str, PendingSkillCall, NoPayload, NoPayload]): keeps the held write skills in memory, by task id.
  __init__(self, logger: Optional[Logger] = None). Attributes: records (Dict[str, PendingSkillCall]) and logger.
  async create(payload: PendingSkillCall) -> PendingSkillCall: stores it under payload.task_id. A task id already held raises SEA2aTaskStorageDuplicateError.
  async read(key: str) -> Optional[PendingSkillCall].
  async delete(key: str) -> None: removes the record. An unknown key does nothing.
  async update(key: str, change: NoPayload) and async list(query: NoPayload): raise self._unsupported('update') and self._unsupported('list') (SEOperationNotSupportedError).
  Exceptions (erp_devops.storage.a2a_task.exceptions, file exceptions/a2a_task_storage_errors.py): SEA2aTaskStorageError(Exception) base, then SEA2aTaskStorageDuplicateError.
Models: erp_devops.models.a2a.tasks.pending_skill_call.PendingSkillCall(task_id: str of 32 lowercase hex, caller: ToolCaller, call: SkillCall) (K18). erp_devops.models.assistant.tool_caller.ToolCaller(role, company_id=None, user_id=None) (K16). erp_devops.models.a2a.tasks.skill_call.SkillCall(skill=..., arguments={...}) (K18). erp_devops.models.base.no_payload.NoPayload.

### <a id="k08"></a>K08: Tests: A2A task service (hold and take a write skill)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K21](#k21) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/a2a_task/test_a2a_task_service.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the file, and `uv run --all-packages pytest --collect-only -q backend/devops/tests/service/a2a_task` fails only on imports of the pinned modules not written yet.

**Brief:**

Write the service tests of the A2A confirmations. D412 (docs/specs/06-decisions/technical/d412-a2a-agents.md: the same tools and rules for every agent) and the A2A design page (docs/technical/interfaces/a2a.md) apply: tasks run with the caller's rights, and no agent acts across companies. The MCP design page (docs/technical/interfaces/mcp.md) has write tools ask the user's confirmation, and BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md) also applies. Cover:
- hold returns an INPUT_REQUIRED task with a 32-hex id and a message naming the skill;
- get returns that task;
- take by the same caller returns the call and forgets it, so a second take raises SEA2aTaskNotFoundError;
- take by another caller (another role, company or user) raises SEA2aTaskNotFoundError with the same message as an unknown id, and the task stays held for its own caller;
- create and delete work through the repository;
- update and list raise SEOperationNotSupportedError.
Use the real A2aTaskRepository. Test rules (AGENT.md): one Test&lt;Subject> class, sentence names, specific pytest.raises, parametrize the other callers, no mocks, no __init__.py. Prove the file loads (TKT-4).

Interface (the tests and the code meet on it): erp_devops.service.a2a_task.a2a_task_service.A2aTaskService(erp_devops.entities.base_service.BaseService[A2aTask, str, PendingSkillCall, NoPayload, NoPayload]): holds a write skill until the same caller confirms it (D412, BR-F3-34).
  __init__(self, repository: Optional[A2aTaskRepository] = None, logger: Optional[Logger] = None). The repository defaults to A2aTaskRepository(logger).
  Async public methods:
    get(key: str) -> Optional[A2aTask]: the INPUT_REQUIRED A2aTask of a held task, else None.
    create(payload: PendingSkillCall) -> A2aTask: stores it and returns its INPUT_REQUIRED task.
    update(key: str, change: NoPayload) and list(query: NoPayload): raise self._unsupported(...) (SEOperationNotSupportedError).
    delete(key: str) -> None: forgets a held task.
    hold(caller: ToolCaller, call: SkillCall) -> A2aTask: stores PendingSkillCall(task_id=uuid4().hex, caller=caller, call=call) and returns A2aTask(id=task_id, state=A2aTaskState.INPUT_REQUIRED, message=&lt;one sentence asking to confirm the skill, naming it>).
    take(caller: ToolCaller, task_id: str) -> SkillCall: returns the held call and forgets it. An unknown task, or one held for another caller (role, company_id or user_id differ), raises SEA2aTaskNotFoundError with the same message, and another caller's task stays held.
  Exceptions (erp_devops.service.a2a_task.exceptions, file exceptions/a2a_task_errors.py): SEA2aTaskError(Exception) base, then SEA2aTaskNotFoundError.
Uses: A2aTaskRepository (K20), A2aTask, A2aTaskState, SkillCall and PendingSkillCall of erp_devops.models.a2a.tasks (K18), and ToolCaller (K16).

### <a id="k09"></a>K09: Tests: route dispatcher, tool schema builder and their test support

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K22](#k22) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/api/tools/test_route_dispatcher.py`
- `backend/devops/tests/api/tools/test_tool_schema_builder.py`
- `backend/devops/tests/support/tool_app/stand_in_tool_app.py`
- `backend/devops/tests/support/live/live_app_server.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the four files, and `uv run --all-packages pytest --collect-only -q backend/devops/tests/api/tools` fails only on imports of the pinned modules not written yet.

**Brief:**

Write the API tests of how a tool is built from the service's OpenAPI document and how it calls its route with the caller's rights. The MCP design page (docs/technical/interfaces/mcp.md) has tools generated from each service's OpenAPI and filtered by the user's company and rights. D411 (docs/specs/06-decisions/technical/d411-mcp-server-and-client.md), BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md) and the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md) also apply. Also write the two test helpers of the interface, which other test tasks of this ticket import:
- StandInToolApp, a real FastAPI app with real routes;
- LiveAppServer, a real uvicorn server in a thread.
Each helper is one class in its own file, with no nested functions and no start, stop or run method. Cover for ToolSchemaBuilder:
- routes() of the stand-in app;
- the input schema of a path parameter, a query parameter and a JSON body with a $ref rewritten to $defs;
- a rule without its route raises SEAssistantToolRouteMissingError.
Cover for RouteDispatcher:
- a GET of the caller's company answers 200 with the JSON body, and of another company 404 (ticket acceptance criterion 4 at this level);
- a POST sends arguments['body'] as JSON (201, StandInToolApp.created grows);
- a DELETE answers 204 with None;
- the forwarded headers reach the route;
- a missing path argument answers 422 without calling the route;
- dispatch before attach answers 503.
Test rules (AGENT.md): one Test&lt;Subject> class per test file, sentence names, no mocks, no __init__.py. Prove the files load (TKT-4).

Interface (the tests and the code meet on it): erp_devops.api.tools.tool_schema_builder.ToolSchemaBuilder: the input schemas of the tools, from the application's OpenAPI document.
  __init__(self, openapi: Dict[str, JsonValue], logger: Optional[Logger] = None).
  routes() -> Set[Tuple[ToolMethod, str]]: every (method, path) of openapi['paths'] whose method is a ToolMethod (the document's lower-case keys, upper-cased).
  input_schema(rule: ToolRule) -> Dict[str, JsonValue]: returns {'type': 'object', 'properties': {...}, 'required': [...], 'additionalProperties': False}. The properties are:
    - one per path parameter (required), with its schema;
    - one per query parameter (required as the document says), with its schema;
    - when the operation has an application/json requestBody, a 'body' property with that schema (required when the body is).
  Every '#/components/schemas/X' $ref is rewritten to '#/$defs/X', and the components it references are copied under '$defs', transitively. A rule whose route is not in the document raises erp_devops.service.assistant_tool.exceptions.SEAssistantToolRouteMissingError.
erp_devops.api.tools.route_dispatcher.RouteDispatcher: calls a tool's route in-process with the caller's headers, so that the route applies its own rights and company checks.
  BASE_URL: ClassVar[str] = 'http://devops.internal'.
  __init__(self, logger: Optional[Logger] = None). Attribute: application (Optional[ASGIApp]) = None.
  attach(application: ASGIApp) -> None.
  async dispatch(rule: ToolRule, caller: ToolCaller, arguments: Dict[str, JsonValue]) -> Tuple[int, JsonValue]:
    - fills the {name} placeholders of rule.path from arguments, URL-quoted;
    - sends the other arguments except 'body' as the query string, repeating lists;
    - for POST, PUT and PATCH, sends arguments['body'] as JSON;
    - sends caller.forwarded_headers() as the headers;
    - uses httpx.AsyncClient(transport=httpx.ASGITransport(app=application), base_url=BASE_URL), and runs no lifespan.
  It returns the HTTP status and the parsed JSON body: None for an empty body, the text for a body that is not JSON. A missing path argument answers (422, {'detail': "Missing argument: '&lt;name>'."}) without calling the route. Before attach, it answers (503, {'detail': 'The application is not attached yet.'}) and logs an ERROR.
Test support, written by K09 and imported by K10, K11 and K13:
  tests.support.tool_app.stand_in_tool_app.StandInToolApp: __init__(self) builds its attributes:
    application: a FastAPI whose endpoints are methods of the class (no nested functions), each route tagged 'Things':
      - GET /v1/things: the things of the X-Company-Id company;
      - GET /v1/things/{number}: one thing, 404 for another company's or an unknown number;
      - POST /v1/things: body {'title': str}, answers 201 and appends the body to `created`;
      - DELETE /v1/things/{number}: answers 204 and appends the number to `deleted`;
      - GET /v1/health: to be hidden.
    created: List[Dict[str, JsonValue]] and deleted: List[int].
    Things 1 (company 'C-acme') and 2 (company 'C-other') are seeded.
  catalog() -> ToolCatalog, with hidden ['GET /v1/health'] and these rules:
    - list_things: GET /v1/things, roles owner and administrator;
    - thing_status: GET /v1/things/{number}, roles owner and administrator;
    - create_thing: POST /v1/things, role owner;
    - delete_thing: DELETE /v1/things/{number}, role maintainer.
  tests.support.live.live_app_server.LiveAppServer: __init__(self, application: ASGIApp). A context manager: __enter__ returns self once uvicorn serves the application on 127.0.0.1 and a free port, in a background thread with the lifespan on; __exit__ makes it exit and joins the thread. Attribute url: str, e.g. 'http://127.0.0.1:54321'. It has no start, stop or run method (AGENT.md lifecycle rule).
Models: ToolRule, ToolCatalog, ToolCaller and ToolMethod of erp_devops.models.assistant (K16).

### <a id="k10"></a>K10: Tests: MCP server base and the assistant MCP server (rights, confirmation, audit)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K23](#k23) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/api/mcp/test_mcp_server.py`
- `backend/devops/tests/api/mcp/assistant_mcp_server/conftest.py`
- `backend/devops/tests/api/mcp/assistant_mcp_server/helpers.py`
- `backend/devops/tests/api/mcp/assistant_mcp_server/test_tool_listing.py`
- `backend/devops/tests/api/mcp/assistant_mcp_server/test_tool_rights.py`
- `backend/devops/tests/api/mcp/assistant_mcp_server/test_tool_confirmation.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the six files, and `uv run --all-packages pytest --collect-only -q backend/devops/tests/api/mcp` fails only on imports of the pinned modules not written yet.

**Brief:**

Write the MCP tests of the tools the AI assistant calls. Specs:
- BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md);
- UC-F25-20 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md: own company, another company's refused);
- D411 (docs/specs/06-decisions/technical/d411-mcp-server-and-client.md);
- the MCP design page (docs/technical/interfaces/mcp.md: read tools run directly, write tools ask the user's confirmation through MCP elicitation, every call audited with its caller);
- the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md, 'MCP tools').
Use the real MCP client of the SDK (mcp.client.streamable_http.streamablehttp_client and mcp.ClientSession, with an elicitation_callback that accepts with confirm true, accepts with confirm false, declines or cancels) against a LiveAppServer. The server serves StandInToolApp's application with an AssistantMcpServer mounted at '/assistant/mcp', its lifespan entered, use_schemas(ToolSchemaBuilder(app.openapi())), and the dispatcher attached. The audit goes to a real AuditRepository under tmp_path. In helpers.py, put the functions several classes share; in conftest.py, the fixtures.
- test_mcp_server.py: CopyMcpServer and AssistantMcpServer are McpServer subclasses, and McpServer is abstract.
- test_tool_listing.py: an owner lists list_things, thing_status and create_thing, not delete_thing. A caller without a role lists nothing. Each tool has the generated input schema and readOnlyHint true only for GET.
- test_tool_rights.py (ticket acceptance criteria 1, 3 and 4 at this level):
  - an owner calling delete_thing gets an error result (isError), the route is not called, and a REFUSED TOOL_CALLED entry with the caller label is audited;
  - an unknown tool is refused;
  - no role header is refused;
  - thing_status for the caller's company returns the thing and is audited ALLOWED;
  - for another company's thing it is refused.
- test_tool_confirmation.py (criterion 2):
  - create_thing runs only after an accepted confirmation;
  - decline, cancel, confirm false and a client without the elicitation capability each leave StandInToolApp.created empty and audit REFUSED;
  - a read tool asks no confirmation.
Test rules (AGENT.md): one Test&lt;Subject> class per file, sentence names, no mocks, no __init__.py; async tests need no marker. Prove the files load (TKT-4).

Interface (the tests and the code meet on it): erp_devops.api.mcp.mcp_server.McpServer(ABC): the base of the service's MCP servers, which share asgi_app, lifespan and call_tool.
  abstract asgi_app() -> ASGIApp
  abstract lifespan() -> AbstractAsyncContextManager[None]
  abstract async call_tool(name: str, arguments: Dict[str, JsonValue]) -> Sequence[mcp.types.ContentBlock]
erp_devops.api.mcp.copy_mcp_server.CopyMcpServer(McpServer): its behaviour is unchanged; it is now a subclass.
erp_devops.api.mcp.assistant_mcp_server.AssistantMcpServer(McpServer): every F25 action as an MCP tool, within the caller's roles (BR-F3-34, D411).
  NAME: ClassVar[str] = 'simpleerp-devops'.
  CONFIRM_SCHEMA: ClassVar[Dict[str, JsonValue]] = {'type': 'object', 'properties': {'confirm': {'type': 'boolean', 'title': 'Confirm'}}, 'required': ['confirm']}.
  __init__(self, tools: AssistantToolService, dispatcher: RouteDispatcher, logger: Optional[Logger] = None). Attributes:
    tools, dispatcher and logger;
    schemas (Optional[ToolSchemaBuilder]) = None;
    server: an mcp.server.lowlevel.Server;
    session_manager: an mcp.server.streamable_http_manager.StreamableHTTPSessionManager(app=server, stateless=False), stateful so that elicitation reaches the client.
  use_schemas(schemas: ToolSchemaBuilder) -> None.
  asgi_app() -> ASGIApp: the streamable HTTP endpoint (self.handle), mounted by the application at '/assistant/mcp'. Clients post to '/assistant/mcp/'.
  lifespan() -> AbstractAsyncContextManager[None]: session_manager.run().
  async list_tools() -> List[mcp.types.Tool]: the caller is ToolCaller.from_headers(&lt;headers of the HTTP request of the MCP call>). With no role, or a blank one, it lists nothing. Otherwise it lists one Tool per tools.visible(caller): name=rule.name, description=rule.description, inputSchema=schemas.input_schema(rule), annotations=ToolAnnotations(readOnlyHint=(method is GET), destructiveHint=(method is DELETE)). Before use_schemas it lists nothing and logs a WARNING.
  async call_tool(name: str, arguments: Dict[str, JsonValue]) -> Sequence[ContentBlock]:
    1. It reads the caller from the headers. SEInvalidToolCallerException becomes ToolError('Refused: ...').
    2. rule = await tools.authorise(caller, name). SEAssistantToolError becomes ToolError('Refused: ...').
    3. When tools.needs_confirmation(rule), it asks the user through MCP elicitation, with CONFIRM_SCHEMA and a message naming the tool and its arguments. Only action 'accept' with confirm true goes on. A decline, a cancel, confirm false, or a client without the elicitation capability audits TOOL_CALLED REFUSED (tools.audit_call) and raises ToolError('Not confirmed: ...'), and the route is never called.
    4. status, body = await dispatcher.dispatch(rule, caller, arguments). A status of 400 or more audits REFUSED and raises ToolError('Refused: the service answered &lt;status>.' plus the problem's detail when there is one). Otherwise it audits ALLOWED and returns [TextContent(type='text', text=json.dumps(body))].
    Every refusal is a tool error result (isError true), never an HTTP error.
  async handle(scope: Scope, receive: Receive, send: Send) -> None: hands the request to session_manager.handle_request.
Callers identify themselves with the ToolCaller headers X-SimpleERP-Role, X-Company-Id and X-User-Id, and the dispatcher forwards them to the route.
Uses:
- AssistantToolService and its exceptions (K19);
- RouteDispatcher and ToolSchemaBuilder (K22);
- the test support of K09: tests.support.tool_app.stand_in_tool_app.StandInToolApp (attributes application, created, deleted; catalog() with list_things, thing_status, create_thing, delete_thing, hidden 'GET /v1/health'; things 1 of 'C-acme' and 2 of 'C-other') and tests.support.live.live_app_server.LiveAppServer(application), a context manager with url.

### <a id="k11"></a>K11: Tests: A2A router (agent card, message/send, confirmation)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K24](#k24) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/api/a2a/a2a_router/conftest.py`
- `backend/devops/tests/api/a2a/a2a_router/test_agent_card.py`
- `backend/devops/tests/api/a2a/a2a_router/test_message_send.py`
- `backend/devops/tests/api/a2a/a2a_router/test_confirmation.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the four files, and `uv run --all-packages pytest --collect-only -q backend/devops/tests/api/a2a` fails only on imports of the pinned modules not written yet.

**Brief:**

Write the HTTP tests of the DevOps agents as A2A agents of the hosted edition. D412 (docs/specs/06-decisions/technical/d412-a2a-agents.md) asks for agent cards with skills and the same tools and rules for every agent. The A2A design page (docs/technical/interfaces/a2a.md) has tasks run with the caller's rights, and no agent acts across companies. The integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md, 'A2A skills'), BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md) and the MCP design page (docs/technical/interfaces/mcp.md: write tools ask confirmation, every call audited) also apply. Use FastAPI's TestClient on StandInToolApp's application with A2aRouter(...).router included and the dispatcher attached to that application. The services are real, with the audit under tmp_path; fixtures go in conftest.py. Cover:
- test_agent_card.py: the card lists one skill per catalogue rule, with camelCase keys and url ending in '/a2a'. The two routes are absent from the OpenAPI document.
- test_message_send.py (ticket acceptance criterion 7):
  - a read skill of the caller's company COMPLETES with the result as a data artifact;
  - another company's thing FAILS;
  - a role without the skill, an unknown skill and no role header are REJECTED;
  - each refusal and each call is audited with the caller label;
  - JSON-RPC errors -32600, -32601 and -32602 come back with HTTP 200.
- test_confirmation.py:
  - a write skill answers INPUT_REQUIRED and calls no route;
  - the same caller confirming with the task id COMPLETES it and calls the route once;
  - confirm false CANCELS it;
  - another caller's answer, or an unknown task id, is REJECTED and leaves the task held.
Test rules (AGENT.md): one Test&lt;Subject> class per file, sentence names, no mocks, no __init__.py. Prove the files load (TKT-4).

Interface (the tests and the code meet on it): erp_devops.api.a2a.a2a_router.A2aRouter: the DevOps agents as A2A agents of the hosted edition (D412), on the same tools and rules as MCP.
  ClassVars: AGENT_NAME = 'SimpleERP DevOps agents', AGENT_DESCRIPTION (str), AGENT_VERSION = '0.1.0', CARD_PATH = '/.well-known/agent-card.json', RPC_PATH = '/a2a'.
  __init__(self, tools: AssistantToolService, tasks: A2aTaskService, dispatcher: RouteDispatcher, logger: Optional[Logger] = None). Attribute router: an APIRouter whose two routes have include_in_schema=False and tags ['A2A'].
  GET /.well-known/agent-card.json: answers 200 with AgentCard.model_dump(by_alias=True, mode='json'). Its url is str(request.base_url) without the trailing slash, followed by RPC_PATH. It has one AgentSkill per tools.rules(): id=rule.name, name=rule.name, description=rule.description, tags=[rule.method.value.lower()].
  POST /a2a: JSON-RPC 2.0, always HTTP 200.
    Errors: a body that is not a JSON-RPC 2.0 request gets error -32600. A method other than 'message/send' gets -32601. params.message.parts without a part {'kind': 'data', 'data': {...}}, or data that makes no valid SkillCall, gets -32602.
    The call is SkillCall(skill=data.get('skill'), arguments=data.get('arguments', {}), confirm=data.get('confirm'), task_id=params.message.get('taskId')).
    The caller is ToolCaller.from_headers(request.headers). SEInvalidToolCallerException gives a REJECTED task.
    The result is {'kind': 'task', 'id': &lt;task id>, 'contextId': &lt;task id>, 'status': {'state': &lt;A2aTaskState value>, 'message': {'kind': 'message', 'role': 'agent', 'messageId': &lt;uuid4 hex>, 'parts': [{'kind': 'text', 'text': &lt;task message>}]}}, 'artifacts': [{'artifactId': &lt;uuid4 hex>, 'parts': [{'kind': 'data', 'data': &lt;result>}]}]}. 'artifacts' is present only when the result is not None, and status.message only when there is a message.
  Flow of a new call:
    - rule = await tools.authorise(caller, skill); SEAssistantToolError gives REJECTED;
    - a write (tools.needs_confirmation(rule)) calls await tasks.hold(caller, call) and answers its INPUT_REQUIRED task, without calling the route;
    - a read calls the dispatcher. A status of 400 or more gives FAILED, with the detail as message, and audits REFUSED. Otherwise it gives COMPLETED with result = body, and audits ALLOWED (tools.audit_call).
    - The id of a task that is not held is uuid4().hex.
  Flow of an answer (task_id set):
    - call = await tasks.take(caller, task_id); SEA2aTaskNotFoundError gives REJECTED;
    - confirm false gives CANCELED, audits REFUSED, and calls no route;
    - confirm true authorises again, dispatches, and answers COMPLETED or FAILED as above, with the same task id.
Uses:
- AgentCard and AgentSkill of erp_devops.models.a2a.cards (K17);
- A2aTask, A2aTaskState and SkillCall of erp_devops.models.a2a.tasks (K18);
- ToolCaller (K16), AssistantToolService (K19), A2aTaskService and SEA2aTaskNotFoundError (K21), RouteDispatcher (K22);
- the test support of K09: tests.support.tool_app.stand_in_tool_app.StandInToolApp (application, created, deleted, catalog() with list_things, thing_status, create_thing, delete_thing; things 1 of 'C-acme' and 2 of 'C-other').

### <a id="k12"></a>K12: Tests: wiring of the assistant MCP server and the A2A agents into the application

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K26](#k26) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/api/test_app_factory.py`
- `backend/devops/tests/api/test_app_lifespan.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the two files, and `uv run --all-packages pytest --collect-only -q backend/devops/tests/api/test_app_factory.py backend/devops/tests/api/test_app_lifespan.py` fails only on imports of the pinned modules not written yet.

**Brief:**

Extend the existing tests of AppFactory and AppLifespan for the wiring of this ticket. Specs: BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md), D411 (docs/specs/06-decisions/technical/d411-mcp-server-and-client.md), D412 (docs/specs/06-decisions/technical/d412-a2a-agents.md), the MCP design page (docs/technical/interfaces/mcp.md) and the A2A design page (docs/technical/interfaces/a2a.md). Keep every existing test, including that every OpenAPI path is under /v1/ and tagged. Add tests that:
- the assistant MCP server is mounted at '/assistant/mcp' before the copy server's '/mcp';
- GET /.well-known/agent-card.json of the built application answers a card whose skills are the tools of conf/catalogs/assistant_tools.yaml;
- POST /a2a answers JSON-RPC;
- application.state holds assistant_tool_service, assistant_mcp_server and a2a_task_service;
- an assistant catalogue naming a route the application lacks stops the build with SEAssistantToolRouteMissingError (write such a catalogue under tmp_path and point the configuration's catalogue folder there, as the existing tests do for the other catalogues);
- in test_app_lifespan.py, AppLifespan(logger, mcp_server, assistant_server) runs both session managers while the application serves.
Test rules (AGENT.md): one Test&lt;Subject> class per file, sentence names, no mocks, no __init__.py. Prove the files load (TKT-4).

Interface (the tests and the code meet on it): erp_devops.api.app_factory.AppFactory (existing) gets two new ClassVars: TOOLS_FILE = 'assistant_tools.yaml', beside error_codes.yaml in conf/catalogs/, and ASSISTANT_MCP_PATH = '/assistant/mcp'. build() also:
  - loads ToolCatalog.load(&lt;catalogue folder>/TOOLS_FILE), the folder found through _locate like the sanitiser catalogue's;
  - builds AssistantToolService(catalog, self.config.store, logger=self.logger), RouteDispatcher(self.logger), AssistantMcpServer(tools, dispatcher, self.logger), A2aTaskService(logger=self.logger) and A2aRouter(tools, tasks, dispatcher, self.logger);
  - passes both MCP servers to AppLifespan(self.logger, mcp_server, assistant_server);
  - stores application.state.assistant_tool_service, application.state.assistant_mcp_server and application.state.a2a_task_service;
  - includes A2aRouter.router (GET /.well-known/agent-card.json and POST /a2a, both out of the OpenAPI document), and mounts the assistant server at ASSISTANT_MCP_PATH before the copy server's '/mcp';
  - last: schemas = ToolSchemaBuilder(application.openapi(), self.logger); tools.check_routes(schemas.routes()), whose SEAssistantToolRouteMissingError stops the build; assistant_server.use_schemas(schemas); dispatcher.attach(application).
erp_devops.api.app_lifespan.AppLifespan.__init__(self, logger: Optional[Logger] = None, mcp_server: Optional[McpServer] = None, assistant_server: Optional[McpServer] = None): enters the lifespan() of every server given, for the life of the application.
backend/devops/conf/catalogs/assistant_tools.yaml is the ToolCatalog of every route under /v1/ of the application:
  - tools: one per F25 action;
  - hidden: only 'GET /v1/health'.
  The UC-F25-20 tools are, each with roles ['owner', 'administrator']:
    - report_request: POST /v1/intake/requests;
    - my_requests, request_status, public_requests, vote, withdraw_vote, factory_offer and answer_factory_offer: the routes T1.26 serves for the caller's requests, a request's status, the public declined requests, the vote and its withdrawal, the feature-factory offer and its answer.
  The agent routes keep the roles their RoleGuard allows.
The acceptance tests call tools by these names only, never by path.
Uses:
- ToolCatalog (K16), AssistantToolService and SEAssistantToolRouteMissingError (K19);
- RouteDispatcher and ToolSchemaBuilder (K22);
- McpServer and AssistantMcpServer (K23), A2aRouter (K24), A2aTaskService (K21);
- erp_devops.models.config.devops_config.DevopsConfig.

### <a id="k13"></a>K13: Tests: the tools and A2A agents against the real service (acceptance) and catalogue coverage

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K25](#k25), [K26](#k26) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/api/assistant/conftest.py`
- `backend/devops/tests/api/assistant/helpers.py`
- `backend/devops/tests/api/assistant/test_tool_catalog_coverage.py`
- `backend/devops/tests/api/assistant/test_assistant_tools_against_the_service.py`
- `backend/devops/tests/api/assistant/test_a2a_agents_against_the_service.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the five files, and `uv run --all-packages pytest --collect-only -q backend/devops/tests/api/assistant` fails only on imports of the pinned modules not written yet.

**Brief:**

Write the acceptance tests of docs/tickets/T1.27/TICKET.md against the real application, built by AppFactory(DevopsConfig(...)).build() with its store and catalogues under tmp_path, as tests/api/test_app_factory.py does. Specs:
- UC-F25-20 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md);
- UC-F25-14 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md);
- UC-F25-16 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md);
- UC-F25-24 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md);
- BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md);
- BR-F25-09 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md);
- BR-F25-10 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md);
- BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md);
- E-F25-01 (docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md), E-F25-09 (docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md) and E-F25-14 (docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md);
- FL-F25-05 (docs/specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md);
- D411 (docs/specs/06-decisions/technical/d411-mcp-server-and-client.md) and D412 (docs/specs/06-decisions/technical/d412-a2a-agents.md).
T1.26 is merged before this ticket runs (start rule). Read its code and tests for how a request is tracked, declined, voted on and offered the feature factory. Create the test data only through T1.26's public interface, reusing its test helpers where they fit, and never by writing its storage files. Call the tools by name only (report_request, my_requests, request_status, public_requests, vote, withdraw_vote, factory_offer, answer_factory_offer), never by path.
- test_tool_catalog_coverage.py: conf/catalogs/assistant_tools.yaml loads; check_routes passes on ToolSchemaBuilder(app.openapi()).routes(); uncovered(...) is empty, so every F25 action of the service is a tool (BR-F3-34); the eight UC-F25-20 tools exist with roles owner and administrator.
- test_assistant_tools_against_the_service.py: through the real MCP client (streamablehttp_client and ClientSession with an elicitation_callback) on a LiveAppServer of the real application, at '/assistant/mcp/':
  - AC1: a caller whose role lacks a tool is refused (e.g. an owner calling an agent-rights tool, and a maintainer calling vote);
  - AC2: vote with a declined confirmation counts nothing, and with an accepted one counts the vote;
  - AC3: request_status of the caller's company's request returns its status;
  - AC4: another company's request is refused;
  - AC5: a vote on a declined request is counted;
  - AC6: factory_offer and answer_factory_offer go through tools within the caller's roles;
  - every call is audited with the caller.
- test_a2a_agents_against_the_service.py (AC7): the agent card at /.well-known/agent-card.json lists the tools as skills; message/send runs request_status with the caller's rights; another company's request FAILS; a role without the skill is REJECTED; vote answers INPUT_REQUIRED and is counted only after the same caller confirms.
Test rules (AGENT.md): one Test&lt;Subject> class per file, sentence names, no mocks, real services, no __init__.py; shared functions in helpers.py, fixtures in conftest.py. Prove the files load (TKT-4).

Interface (the tests and the code meet on it): erp_devops.api.app_factory.AppFactory (existing) gets two new ClassVars: TOOLS_FILE = 'assistant_tools.yaml', beside error_codes.yaml in conf/catalogs/, and ASSISTANT_MCP_PATH = '/assistant/mcp'. build() also:
  - loads ToolCatalog.load(&lt;catalogue folder>/TOOLS_FILE), the folder found through _locate like the sanitiser catalogue's;
  - builds AssistantToolService(catalog, self.config.store, logger=self.logger), RouteDispatcher(self.logger), AssistantMcpServer(tools, dispatcher, self.logger), A2aTaskService(logger=self.logger) and A2aRouter(tools, tasks, dispatcher, self.logger);
  - passes both MCP servers to AppLifespan(self.logger, mcp_server, assistant_server);
  - stores application.state.assistant_tool_service, application.state.assistant_mcp_server and application.state.a2a_task_service;
  - includes A2aRouter.router (GET /.well-known/agent-card.json and POST /a2a, both out of the OpenAPI document), and mounts the assistant server at ASSISTANT_MCP_PATH before the copy server's '/mcp';
  - last: schemas = ToolSchemaBuilder(application.openapi(), self.logger); tools.check_routes(schemas.routes()), whose SEAssistantToolRouteMissingError stops the build; assistant_server.use_schemas(schemas); dispatcher.attach(application).
erp_devops.api.app_lifespan.AppLifespan.__init__(self, logger: Optional[Logger] = None, mcp_server: Optional[McpServer] = None, assistant_server: Optional[McpServer] = None): enters the lifespan() of every server given, for the life of the application.
backend/devops/conf/catalogs/assistant_tools.yaml is the ToolCatalog of every route under /v1/ of the application:
  - tools: one per F25 action;
  - hidden: only 'GET /v1/health'.
  The UC-F25-20 tools are, each with roles ['owner', 'administrator']:
    - report_request: POST /v1/intake/requests;
    - my_requests, request_status, public_requests, vote, withdraw_vote, factory_offer and answer_factory_offer: the routes T1.26 serves for the caller's requests, a request's status, the public declined requests, the vote and its withdrawal, the feature-factory offer and its answer.
  The agent routes keep the roles their RoleGuard allows.
The acceptance tests call tools by these names only, never by path.
Uses:
- ToolCatalog (K16), AssistantToolService and SEAssistantToolRouteMissingError (K19);
- RouteDispatcher and ToolSchemaBuilder (K22);
- McpServer and AssistantMcpServer (K23), A2aRouter (K24), A2aTaskService (K21);
- erp_devops.models.config.devops_config.DevopsConfig.

### <a id="k14"></a>K14: Models: the tool-call audit kind and the caller of an audit entry

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01) | [K15](#k15), [K19](#k19), [K26](#k26) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/models/audit/enums.py`
- `backend/devops/src/erp_devops/models/audit/audit_entry.py`
- `backend/devops/src/erp_devops/models/audit/exceptions/audit_entry_exceptions.py`
- `backend/devops/src/erp_devops/models/audit/exceptions/__init__.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/models/audit -n 2`, `uv run ruff check backend/devops/src/erp_devops/models/audit` and `uv run mypy backend/devops/src` pass.

**Brief:**

Add the tool-call audit kind and the caller field to the audit trail, as K01's tests say. The MCP design page (docs/technical/interfaces/mcp.md) requires every call to be audited with its caller. BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md) and UC-F25-20 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md, 'Audit events') also apply. Keep every existing rule. List the new ClassVars and field under 'Attributes:'. The new exception is sorted in its grouped file and in __all__. Rules: AGENT.md 'Pydantic models' (Field description, a validator raising its own exception, bool refused), 'Exceptions' and 'Messages' (the exception-and-log-messages skill); models never log. The layering of D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) applies. Do not change the tests (TKT-19).

Interface (the tests and the code meet on it): erp_devops.models.audit.enums.AuditKind (StrEnum, @unique): the existing members are unchanged (RUN_RECORDED 'run_recorded', READ 'read', WRITE 'write', RIGHT_CHANGED 'right_changed', RIGHT_REFUSED 'right_refused'), plus TOOL_CALLED = 'tool_called' (an MCP tool or an A2A skill was called, BR-F3-34).
erp_devops.models.audit.audit_entry.AuditEntry (BaseModel, extra='forbid', frozen=True): the existing fields and rules are unchanged, plus:
  CALLER_MAX: ClassVar[int] = 256
  CALLER_KINDS: ClassVar[Tuple[AuditKind, ...]] = (AuditKind.TOOL_CALLED,)
  SUBJECT_KINDS also holds AuditKind.TOOL_CALLED (a tool-call entry names the tool as its subject). TOOL_CALLED is in neither RUN_KINDS nor RIGHT_KINDS.
  caller: Optional[str] = Field(default=None, description='Who called the tool, as role:company:user.')
  @field_validator('caller', mode='before') validate_caller: None stays None. A str is stripped and must fullmatch TOKEN_PATTERN (no white space) and be at most CALLER_MAX long. Anything else (bool, int, empty, white space, too long) raises SEAuditEntryInvalidCaller.
  The existing model validator validate_kind_fields also refuses a kind of CALLER_KINDS whose caller is None with SEAuditEntryInvalidCaller, and a TOOL_CALLED entry without a subject with SEAuditEntryInvalidSubject.
erp_devops.models.audit.exceptions.SEAuditEntryInvalidCaller: a subclass of SEInvalidAuditEntryException in exceptions/audit_entry_exceptions.py, sorted among the others and re-exported by exceptions/__init__.py in its sorted __all__.

### <a id="k16"></a>K16: Models: assistant tool rule, catalogue, caller and method

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K03](#k03) | [K18](#k18), [K19](#k19), [K22](#k22), [K25](#k25) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/models/assistant/__init__.py`
- `backend/devops/src/erp_devops/models/assistant/enums.py`
- `backend/devops/src/erp_devops/models/assistant/tool_rule.py`
- `backend/devops/src/erp_devops/models/assistant/tool_catalog.py`
- `backend/devops/src/erp_devops/models/assistant/tool_caller.py`
- `backend/devops/src/erp_devops/models/assistant/exceptions/__init__.py`
- `backend/devops/src/erp_devops/models/assistant/exceptions/tool_rule_exceptions.py`
- `backend/devops/src/erp_devops/models/assistant/exceptions/tool_catalog_exceptions.py`
- `backend/devops/src/erp_devops/models/assistant/exceptions/tool_caller_exceptions.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/models/assistant -n 2`, `uv run ruff check backend/devops/src/erp_devops/models/assistant` and `uv run mypy backend/devops/src` pass.

**Brief:**

Implement the models of K03's tests in the new package `erp_devops.models.assistant`. The closed devops service keeps its own models (AGENT.md 'Layout', D388), and the YamlCatalog base is devops's own `erp_devops.models.sanitising.yaml_catalog.YamlCatalog`. Specs: BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md), the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md), D411 (docs/specs/06-decisions/technical/d411-mcp-server-and-client.md), the MCP design page (docs/technical/interfaces/mcp.md), UC-F25-20 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md). Shape each exception file like erp_devops/models/audit/exceptions/audit_entry_exceptions.py: base first, then sorted by name. Each exceptions/__init__.py re-exports them in a sorted __all__. Rules:
- AGENT.md 'Pydantic models': Field descriptions, a validator per field raising its own exception, strip strings, refuse bool, extra forbid, frozen;
- 'Data and enums': StrEnum with @unique, members under 'Attributes:';
- 'File shape': one class per file, ClassVars in UPPER_CASE;
- 'Messages': the exception-and-log-messages skill;
- models never log;
- the layering of D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).
Do not change the tests (TKT-19).

Interface (the tests and the code meet on it): Package erp_devops.models.assistant (devops keeps its own models, D388). Each exception base is built like SEInvalidAuditEntryException of erp_devops.models.audit.exceptions, so that it is raised as is through pydantic.
- erp_devops.models.assistant.enums.ToolMethod (StrEnum, @unique): DELETE='DELETE', GET='GET', PATCH='PATCH', POST='POST', PUT='PUT'.
- erp_devops.models.assistant.tool_rule.ToolRule(BaseModel; extra='forbid', frozen=True): one MCP tool and A2A skill, mapped to one route of the service.
  ClassVars: NAME_PATTERN = re.compile(r'[a-z][a-z0-9_]*'), NAME_MAX = 64, PATH_PREFIX = '/v1/'.
  Fields:
    name: str (fullmatch NAME_PATTERN, at most NAME_MAX)
    method: ToolMethod (text in any case accepted, e.g. 'get')
    path: str (stripped, starts with PATH_PREFIX, no white space)
    roles: List[str] (non-empty list of stripped non-empty role names, no duplicates)
    description: str (stripped, non-empty)
  Property route -> str: f'{method.value} {path}', e.g. 'GET /v1/requests/{number}'.
  Validators validate_name, validate_method, validate_path, validate_roles and validate_description (mode='before') refuse a bool wherever text is expected.
  Exceptions (erp_devops.models.assistant.exceptions, file exceptions/tool_rule_exceptions.py): SEInvalidToolRuleException first, then SEToolRuleInvalidDescription, SEToolRuleInvalidMethod, SEToolRuleInvalidName, SEToolRuleInvalidPath, SEToolRuleInvalidRoles.
- erp_devops.models.assistant.tool_catalog.ToolCatalog(erp_devops.models.sanitising.yaml_catalog.YamlCatalog), with UNREADABLE = SEToolCatalogUnreadable.
  Fields:
    tools: List[ToolRule] (non-empty; two rules with the same name or the same route raise SEToolCatalogInvalidTools)
    hidden: List[str] = [] (the routes deliberately not exposed, each 'METHOD /path' with METHOD a ToolMethod value; a malformed entry, or one that is also a tool's route, raises SEToolCatalogInvalidHidden)
  load(path: Path) -> ToolCatalog (inherited classmethod): a missing or broken file raises SEToolCatalogUnreadable.
  Exceptions (exceptions/tool_catalog_exceptions.py): SEInvalidToolCatalogException first, then SEToolCatalogInvalidHidden, SEToolCatalogInvalidTools, SEToolCatalogUnreadable.
- erp_devops.models.assistant.tool_caller.ToolCaller(BaseModel; extra='forbid', frozen=True): who calls a tool.
  ClassVars: ROLE_HEADER = 'X-SimpleERP-Role' (the same as erp_devops.api.role_guard.RoleGuard.HEADER), COMPANY_HEADER = 'X-Company-Id', USER_HEADER = 'X-User-Id', TOKEN_PATTERN = re.compile(r'\S+'), ANONYMOUS = '-'.
  Fields:
    role: str (stripped token, required)
    company_id: Optional[str] = None (stripped token; None stays None; empty refused)
    user_id: Optional[str] = None (stripped token; None stays None; empty refused)
  classmethod from_headers(headers: Mapping[str, str]) -> ToolCaller: reads the three headers, case-insensitively when the mapping is Starlette's Headers. A missing or blank role raises SEToolCallerInvalidRole, and a missing company or user stays None.
  forwarded_headers() -> Dict[str, str]: {ROLE_HEADER: role}, plus COMPANY_HEADER and USER_HEADER when they are set.
  Property audit_label -> str: f'{role}:{company_id or ANONYMOUS}:{user_id or ANONYMOUS}'.
  Exceptions (exceptions/tool_caller_exceptions.py): SEInvalidToolCallerException first, then SEToolCallerInvalidCompanyId, SEToolCallerInvalidRole, SEToolCallerInvalidUserId.

### <a id="k17"></a>K17: Models: A2A agent card and skill

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K04](#k04) | [K24](#k24) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/models/a2a/__init__.py`
- `backend/devops/src/erp_devops/models/a2a/cards/__init__.py`
- `backend/devops/src/erp_devops/models/a2a/cards/agent_skill.py`
- `backend/devops/src/erp_devops/models/a2a/cards/agent_card.py`
- `backend/devops/src/erp_devops/models/a2a/cards/exceptions/__init__.py`
- `backend/devops/src/erp_devops/models/a2a/cards/exceptions/agent_skill_exceptions.py`
- `backend/devops/src/erp_devops/models/a2a/cards/exceptions/agent_card_exceptions.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/models/a2a/cards -n 2`, `uv run ruff check backend/devops/src/erp_devops/models/a2a/cards` and `uv run mypy backend/devops/src` pass.

**Brief:**

Implement AgentSkill and AgentCard of K04's tests in the new package `erp_devops.models.a2a.cards`. Specs: D412 (docs/specs/06-decisions/technical/d412-a2a-agents.md: agent cards with skills from the use cases), the A2A design page (docs/technical/interfaces/a2a.md), the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md, 'A2A skills'). Use default_factory for the list and dict defaults. Use pydantic's to_camel alias generator with populate_by_name, so that the card dumps in A2A's camelCase. Shape the exception files like erp_devops/models/audit/exceptions/audit_entry_exceptions.py. Rules: AGENT.md 'Pydantic models', 'File shape', 'Exceptions' and 'Messages'; models never log; the layering of D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). Do not change the tests (TKT-19).

Interface (the tests and the code meet on it): Package erp_devops.models.a2a.cards. Each exception base is built like SEInvalidAuditEntryException of erp_devops.models.audit.exceptions.
- erp_devops.models.a2a.cards.agent_skill.AgentSkill(BaseModel; extra='forbid', frozen=True): one A2A skill of the agent card.
  Fields:
    id: str (fullmatch r'[a-z][a-z0-9_]*', the tool name)
    name: str (stripped, non-empty)
    description: str (stripped, non-empty)
    tags: List[str] = [] (default_factory; stripped non-empty items; None becomes [])
  Exceptions (erp_devops.models.a2a.cards.exceptions, file exceptions/agent_skill_exceptions.py): SEInvalidAgentSkillException first, then SEAgentSkillInvalidDescription, SEAgentSkillInvalidId, SEAgentSkillInvalidName, SEAgentSkillInvalidTags.
- erp_devops.models.a2a.cards.agent_card.AgentCard(BaseModel; extra='forbid', frozen=True, alias_generator=pydantic.alias_generators.to_camel, populate_by_name=True): the A2A agent card.
  ClassVars: PROTOCOL_VERSION = '0.3.0', MODE = 'application/json'.
  Fields:
    name: str (stripped, non-empty)
    description: str (stripped, non-empty)
    url: str (absolute http or https URL)
    version: str (stripped, non-empty)
    protocol_version: str = PROTOCOL_VERSION
    capabilities: Dict[str, bool] = {'streaming': False, 'pushNotifications': False}
    default_input_modes: List[str] = ['application/json']
    default_output_modes: List[str] = ['application/json']
    skills: List[AgentSkill] (may be empty; duplicate ids refused)
  model_dump(by_alias=True, mode='json') writes the keys in camelCase: protocolVersion, defaultInputModes, defaultOutputModes.
  Exceptions (exceptions/agent_card_exceptions.py): SEInvalidAgentCardException first, then SEAgentCardInvalidCapabilities, SEAgentCardInvalidDescription, SEAgentCardInvalidModes, SEAgentCardInvalidName, SEAgentCardInvalidProtocolVersion, SEAgentCardInvalidSkills, SEAgentCardInvalidUrl, SEAgentCardInvalidVersion.

### <a id="k15"></a>K15: Service: the auditing service records the caller

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K02](#k02), [K14](#k14) | [K19](#k19) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/entities/services/auditing.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/audit -n 2`, `uv run ruff check backend/devops/src/erp_devops/service/audit` and `uv run mypy backend/devops/src` pass.

**Brief:**

Add the keyword `caller` to `AuditingService._record`, last, as K02's tests say, and write it to AuditEntry.caller. The MCP design page (docs/technical/interfaces/mcp.md) requires every call to be audited with its caller, and BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md) applies. Update the docstring (Args). The debug log names the kind and the decision, never the caller (AGENT.md 'Logging': no typed value). Every existing subclass keeps working unchanged. Rules: AGENT.md, and the layering of D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). Do not change the tests (TKT-19).

Interface (the tests and the code meet on it): erp_devops.service.audit.auditing_service.AuditingService[ResourceT, KeyT, CreateT, ChangeT, QueryT](BaseService[...]): its constructor is unchanged, (audit: AuditRepository, logger: Optional[Logger] = None).
  async _record(self, kind: AuditKind, decision: AuditDecision, run_id: Optional[str] = None, request: Optional[int] = None, repository: Optional[str] = None, subject: Optional[str] = None, actor: Optional[ActorRole] = None, caller: Optional[str] = None) -> AuditEntry. The new last keyword `caller` is written to AuditEntry.caller. Everything else is unchanged: entry_id is uuid4().hex, at is datetime.now(UTC), and the entry is appended with audit.create.
erp_devops.service.audit.audit_service.AuditService.record keeps its signature.
Models used: erp_devops.models.audit.enums.AuditKind.TOOL_CALLED and AuditEntry.caller (K14).

### <a id="k18"></a>K18: Models: A2A task state, skill call, task and held call

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K05](#k05), [K16](#k16) | [K20](#k20), [K24](#k24) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/models/a2a/tasks/__init__.py`
- `backend/devops/src/erp_devops/models/a2a/tasks/enums.py`
- `backend/devops/src/erp_devops/models/a2a/tasks/skill_call.py`
- `backend/devops/src/erp_devops/models/a2a/tasks/a2a_task.py`
- `backend/devops/src/erp_devops/models/a2a/tasks/pending_skill_call.py`
- `backend/devops/src/erp_devops/models/a2a/tasks/exceptions/__init__.py`
- `backend/devops/src/erp_devops/models/a2a/tasks/exceptions/skill_call_exceptions.py`
- `backend/devops/src/erp_devops/models/a2a/tasks/exceptions/a2a_task_exceptions.py`
- `backend/devops/src/erp_devops/models/a2a/tasks/exceptions/pending_skill_call_exceptions.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/models/a2a/tasks -n 2`, `uv run ruff check backend/devops/src/erp_devops/models/a2a/tasks` and `uv run mypy backend/devops/src` pass.

**Brief:**

Implement the A2A task models of K05's tests in the new package `erp_devops.models.a2a.tasks`. The package `erp_devops.models.a2a` itself is created by K17. Specs: D412 (docs/specs/06-decisions/technical/d412-a2a-agents.md), the A2A design page (docs/technical/interfaces/a2a.md: tasks run with the caller's rights), the MCP design page (docs/technical/interfaces/mcp.md: write tools ask confirmation), BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md). PendingSkillCall holds a ToolCaller of K16. Shape the exception files like erp_devops/models/audit/exceptions/audit_entry_exceptions.py. Rules: AGENT.md 'Pydantic models' (a model_validator for the shape of a SkillCall), 'Data and enums', 'File shape', 'Exceptions' and 'Messages'; models never log; the layering of D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). Do not change the tests (TKT-19).

Interface (the tests and the code meet on it): Package erp_devops.models.a2a.tasks. Each exception base is built like SEInvalidAuditEntryException of erp_devops.models.audit.exceptions.
- erp_devops.models.a2a.tasks.enums.A2aTaskState (StrEnum, @unique): CANCELED='canceled', COMPLETED='completed', FAILED='failed', INPUT_REQUIRED='input-required', REJECTED='rejected'.
- erp_devops.models.a2a.tasks.skill_call.SkillCall(BaseModel; extra='forbid', frozen=True): what one A2A message asks.
  Fields:
    skill: Optional[str] = None (fullmatch r'[a-z][a-z0-9_]*')
    arguments: Dict[str, JsonValue] = {} (default_factory; None becomes {}; a non-mapping raises SESkillCallInvalidArguments)
    task_id: Optional[str] = None (stripped token)
    confirm: Optional[bool] = None (bool only)
  model_validator(mode='after'): a call has exactly one of two shapes. A new call has skill set and task_id and confirm None. An answer to a held task has task_id and confirm set and skill None. Anything else raises SESkillCallInvalidShape.
  Property is_answer -> bool: task_id is not None.
  Exceptions (erp_devops.models.a2a.tasks.exceptions, file exceptions/skill_call_exceptions.py): SEInvalidSkillCallException first, then SESkillCallInvalidArguments, SESkillCallInvalidConfirm, SESkillCallInvalidShape, SESkillCallInvalidSkill, SESkillCallInvalidTaskId.
- erp_devops.models.a2a.tasks.a2a_task.A2aTask(BaseModel; extra='forbid', frozen=True): the agent's answer to one message.
  Fields:
    id: str (stripped token)
    state: A2aTaskState
    message: Optional[str] = None (stripped, non-empty when given)
    result: Optional[JsonValue] = None
  Exceptions (exceptions/a2a_task_exceptions.py): SEInvalidA2aTaskException first, then SEA2aTaskInvalidId, SEA2aTaskInvalidMessage, SEA2aTaskInvalidResult, SEA2aTaskInvalidState.
- erp_devops.models.a2a.tasks.pending_skill_call.PendingSkillCall(BaseModel; extra='forbid', frozen=True): a write skill held until its caller confirms it.
  ClassVar TASK_ID_PATTERN = re.compile(r'[0-9a-f]{32}').
  Fields:
    task_id: str (32 lowercase hexadecimal characters)
    caller: erp_devops.models.assistant.tool_caller.ToolCaller
    call: SkillCall (must be a new call, never an answer)
  Exceptions (exceptions/pending_skill_call_exceptions.py): SEInvalidPendingSkillCallException first, then SEPendingSkillCallInvalidCall, SEPendingSkillCallInvalidCaller, SEPendingSkillCallInvalidTaskId.
ToolCaller (K16): erp_devops.models.assistant.tool_caller.ToolCaller(role: str, company_id: Optional[str] = None, user_id: Optional[str] = None), frozen.

### <a id="k19"></a>K19: Service: assistant tool rights, confirmation and audit

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K06](#k06), [K14](#k14), [K15](#k15), [K16](#k16) | [K22](#k22), [K23](#k23), [K24](#k24), [K25](#k25) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/assistant_tool/__init__.py`
- `backend/devops/src/erp_devops/service/assistant_tool/assistant_tool_service.py`
- `backend/devops/src/erp_devops/service/assistant_tool/exceptions/__init__.py`
- `backend/devops/src/erp_devops/service/assistant_tool/exceptions/assistant_tool_errors.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/assistant_tool -n 2`, `uv run ruff check backend/devops/src/erp_devops/service/assistant_tool` and `uv run mypy backend/devops/src` pass.

**Brief:**

Implement `AssistantToolService` of K06's tests, in the D576 entity shape (service/&lt;entity>/&lt;entity>_service.py, see docs/technical/architecture/service-and-repository-layers.md), on devops's own AuditingService, as AuditService and AgentRightsService do. It holds the rules every tool and skill follows. BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md) requires every capability within the user's rights. The MCP design page (docs/technical/interfaces/mcp.md) has read tools run directly, write tools confirmed, and every call audited with its caller. D411 (docs/specs/06-decisions/technical/d411-mcp-server-and-client.md), D412 (docs/specs/06-decisions/technical/d412-a2a-agents.md: the same tools and rules for every agent) and UC-F25-20 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md) also apply. Use match/case on ToolMethod. Logging:
- DEBUG for decisions, INFO for each call audited, WARNING for each refusal, ERROR before raising SEAssistantToolRouteMissingError;
- never log the company, the user or the arguments (AGENT.md 'Logging').
The family exceptions share exceptions/assistant_tool_errors.py, re-exported by exceptions/__init__.py. Rules: AGENT.md (sync methods before async in each banner section, logger last, Google docstrings, no `|` unions) and the layering of D438 (docs/specs/06-decisions/technical/d438-repository-layout.md): service imports storage and models only. Do not change the tests (TKT-19).

Interface (the tests and the code meet on it): erp_devops.service.assistant_tool.assistant_tool_service.AssistantToolService(erp_devops.service.audit.auditing_service.AuditingService[ToolRule, str, NoPayload, NoPayload, ToolCaller]): the rights, confirmations and audit of the MCP tools and A2A skills (BR-F3-34).
  __init__(self, catalog: ToolCatalog, store: StoreConfig, repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None). The repository defaults to AuditRepository(Path(store.audit_path), logger), as AuditService does. Attributes: catalog, store, audit, logger.
  Sync public methods:
    rules() -> List[ToolRule]: every rule of the catalogue, in its order.
    visible(caller: ToolCaller) -> List[ToolRule]: the rules whose roles hold caller.role, in catalogue order.
    needs_confirmation(rule: ToolRule) -> bool: False for ToolMethod.GET, True for POST, PUT, PATCH and DELETE (match/case).
    check_routes(routes: Set[Tuple[ToolMethod, str]]) -> None: raises SEAssistantToolRouteMissingError when a rule's (method, path) is not in routes.
    uncovered(routes: Set[Tuple[ToolMethod, str]]) -> List[str]: the sorted 'METHOD /path' of the routes whose path starts with '/v1/' and that are neither a rule's route nor in catalog.hidden.
  Async public methods:
    get(key: str) -> Optional[ToolRule]: the rule of that name, or None.
    create(payload: NoPayload), update(key: str, change: NoPayload), delete(key: str), list(query: ToolCaller): each raises self._unsupported('&lt;operation>'), an erp_devops SEOperationNotSupportedError.
    authorise(caller: ToolCaller, name: str) -> ToolRule: for an unknown name, audits TOOL_CALLED REFUSED then raises SEAssistantToolUnknownError. When caller.role is not in rule.roles, audits TOOL_CALLED REFUSED then raises SEAssistantToolForbiddenError. Otherwise returns the rule and audits nothing.
    audit_call(caller: ToolCaller, name: str, decision: AuditDecision) -> AuditEntry: records AuditKind.TOOL_CALLED through self._record(..., subject=&lt;subject>, caller=caller.audit_label). The subject is the name when it fullmatches ToolRule.NAME_PATTERN and is at most ToolRule.NAME_MAX long, else 'unknown'.
  Exceptions (erp_devops.service.assistant_tool.exceptions, file exceptions/assistant_tool_errors.py): SEAssistantToolError(Exception) is the base, then SEAssistantToolForbiddenError, SEAssistantToolRouteMissingError and SEAssistantToolUnknownError, each a subclass of SEAssistantToolError. The messages never quote the caller's company or user.
Uses:
- ToolCatalog, ToolRule, ToolCaller and ToolMethod of erp_devops.models.assistant (K16);
- AuditKind.TOOL_CALLED and AuditEntry.caller (K14), and AuditingService._record(..., caller=...) (K15);
- erp_devops.models.store.store_config.StoreConfig(audit_path: str);
- erp_devops.models.audit.enums.AuditDecision, erp_devops.models.base.no_payload.NoPayload, erp_devops.storage.audit.audit_repository.AuditRepository and erp_devops.models.audit.audit_query.AuditQuery.

### <a id="k20"></a>K20: Storage: A2A task repository (in memory)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K07](#k07), [K18](#k18) | [K21](#k21) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/a2a_task/__init__.py`
- `backend/devops/src/erp_devops/storage/a2a_task/a2a_task_repository.py`
- `backend/devops/src/erp_devops/storage/a2a_task/exceptions/__init__.py`
- `backend/devops/src/erp_devops/storage/a2a_task/exceptions/a2a_task_storage_errors.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/a2a_task -n 2`, `uv run ruff check backend/devops/src/erp_devops/storage/a2a_task` and `uv run mypy backend/devops/src` pass.

**Brief:**

Implement `A2aTaskRepository` of K07's tests, in the D576 entity shape (storage/&lt;entity>/&lt;entity>_repository.py, see docs/technical/architecture/service-and-repository-layers.md), on devops's own BaseRepository (erp_devops.entities.repositories.base). It is an in-memory dict of the write skills held until their caller confirms them. Specs: D412 (docs/specs/06-decisions/technical/d412-a2a-agents.md), the A2A design page (docs/technical/interfaces/a2a.md), the MCP design page (docs/technical/interfaces/mcp.md: write tools ask confirmation). Its only public methods are the five of the base: update and list raise self._unsupported(...). Logging: log the task id, never the caller or the arguments, and log ERROR before raising SEA2aTaskStorageDuplicateError. Rules: AGENT.md (storage reads and writes only, logger last, sync before async, no attribute with a leading underscore) and the layering of D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). Do not change the tests (TKT-19).

Interface (the tests and the code meet on it): erp_devops.storage.a2a_task.a2a_task_repository.A2aTaskRepository(erp_devops.entities.base_repository.BaseRepository[PendingSkillCall, str, PendingSkillCall, NoPayload, NoPayload]): keeps the held write skills in memory, by task id.
  __init__(self, logger: Optional[Logger] = None). Attributes: records (Dict[str, PendingSkillCall]) and logger.
  async create(payload: PendingSkillCall) -> PendingSkillCall: stores it under payload.task_id. A task id already held raises SEA2aTaskStorageDuplicateError.
  async read(key: str) -> Optional[PendingSkillCall].
  async delete(key: str) -> None: removes the record. An unknown key does nothing.
  async update(key: str, change: NoPayload) and async list(query: NoPayload): raise self._unsupported('update') and self._unsupported('list') (SEOperationNotSupportedError).
  Exceptions (erp_devops.storage.a2a_task.exceptions, file exceptions/a2a_task_storage_errors.py): SEA2aTaskStorageError(Exception) base, then SEA2aTaskStorageDuplicateError.
Models: erp_devops.models.a2a.tasks.pending_skill_call.PendingSkillCall(task_id: str of 32 lowercase hex, caller: ToolCaller, call: SkillCall) (K18). erp_devops.models.assistant.tool_caller.ToolCaller(role, company_id=None, user_id=None) (K16). erp_devops.models.a2a.tasks.skill_call.SkillCall(skill=..., arguments={...}) (K18). erp_devops.models.base.no_payload.NoPayload.

### <a id="k21"></a>K21: Service: A2A task service (hold a write skill until its caller confirms)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K08](#k08), [K20](#k20) | [K24](#k24) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/a2a_task/__init__.py`
- `backend/devops/src/erp_devops/service/a2a_task/a2a_task_service.py`
- `backend/devops/src/erp_devops/service/a2a_task/exceptions/__init__.py`
- `backend/devops/src/erp_devops/service/a2a_task/exceptions/a2a_task_errors.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/a2a_task -n 2`, `uv run ruff check backend/devops/src/erp_devops/service/a2a_task` and `uv run mypy backend/devops/src` pass.

**Brief:**

Implement `A2aTaskService` of K08's tests, in the D576 entity shape (service/&lt;entity>/&lt;entity>_service.py), on devops's own BaseService (erp_devops.entities.services.base). It holds a write skill until the same caller confirms it, and refuses another caller exactly as an unknown task, so that no agent acts across companies or users. Specs: D412 (docs/specs/06-decisions/technical/d412-a2a-agents.md), the A2A design page (docs/technical/interfaces/a2a.md), the MCP design page (docs/technical/interfaces/mcp.md: write tools ask confirmation), BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md). Logging: INFO for each task held and taken (task id and skill name only), WARNING then raise for a refused take, never the caller's company, user or arguments. Rules: AGENT.md (sync before async, logger last, Google docstrings, grouped exceptions) and the layering of D438 (docs/specs/06-decisions/technical/d438-repository-layout.md): the service builds its own repository by default, so that api never imports storage. Do not change the tests (TKT-19).

Interface (the tests and the code meet on it): erp_devops.service.a2a_task.a2a_task_service.A2aTaskService(erp_devops.entities.base_service.BaseService[A2aTask, str, PendingSkillCall, NoPayload, NoPayload]): holds a write skill until the same caller confirms it (D412, BR-F3-34).
  __init__(self, repository: Optional[A2aTaskRepository] = None, logger: Optional[Logger] = None). The repository defaults to A2aTaskRepository(logger).
  Async public methods:
    get(key: str) -> Optional[A2aTask]: the INPUT_REQUIRED A2aTask of a held task, else None.
    create(payload: PendingSkillCall) -> A2aTask: stores it and returns its INPUT_REQUIRED task.
    update(key: str, change: NoPayload) and list(query: NoPayload): raise self._unsupported(...) (SEOperationNotSupportedError).
    delete(key: str) -> None: forgets a held task.
    hold(caller: ToolCaller, call: SkillCall) -> A2aTask: stores PendingSkillCall(task_id=uuid4().hex, caller=caller, call=call) and returns A2aTask(id=task_id, state=A2aTaskState.INPUT_REQUIRED, message=&lt;one sentence asking to confirm the skill, naming it>).
    take(caller: ToolCaller, task_id: str) -> SkillCall: returns the held call and forgets it. An unknown task, or one held for another caller (role, company_id or user_id differ), raises SEA2aTaskNotFoundError with the same message, and another caller's task stays held.
  Exceptions (erp_devops.service.a2a_task.exceptions, file exceptions/a2a_task_errors.py): SEA2aTaskError(Exception) base, then SEA2aTaskNotFoundError.
Uses: A2aTaskRepository (K20), A2aTask, A2aTaskState, SkillCall and PendingSkillCall of erp_devops.models.a2a.tasks (K18), and ToolCaller (K16).

### <a id="k22"></a>K22: API: route dispatcher and tool schema builder

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K09](#k09), [K16](#k16), [K19](#k19) | [K23](#k23), [K24](#k24), [K25](#k25) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/tools/__init__.py`
- `backend/devops/src/erp_devops/api/tools/route_dispatcher.py`
- `backend/devops/src/erp_devops/api/tools/tool_schema_builder.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/api/tools/test_route_dispatcher.py backend/devops/tests/api/tools/test_tool_schema_builder.py -n 2`, `uv run ruff check backend/devops/src/erp_devops/api/tools` and `uv run mypy backend/devops/src` pass.

**Brief:**

Implement `ToolSchemaBuilder` and `RouteDispatcher` of K09's tests in the new package `erp_devops.api.tools`. The tools are built from the service's own OpenAPI document. Each call runs the route in-process with the caller's headers, so that the route's RoleGuard and company checks apply, as the MCP design page (docs/technical/interfaces/mcp.md) says: tools generated from each service's OpenAPI and filtered by rights. D411 (docs/specs/06-decisions/technical/d411-mcp-server-and-client.md), BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md) and the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md) also apply. httpx is already a dependency of the service. The two classes share no public method name. Logging:
- DEBUG for the route called and its status, ERROR before raising and for dispatch before attach;
- never log the arguments, the body or the headers.
Rules: AGENT.md (one class per file, no module-level code, logger last, sync before async, Google docstrings, no `|` unions) and the layering of D438 (docs/specs/06-decisions/technical/d438-repository-layout.md): api imports service and models, never storage. Do not change the tests (TKT-19).

Interface (the tests and the code meet on it): erp_devops.api.tools.tool_schema_builder.ToolSchemaBuilder: the input schemas of the tools, from the application's OpenAPI document.
  __init__(self, openapi: Dict[str, JsonValue], logger: Optional[Logger] = None).
  routes() -> Set[Tuple[ToolMethod, str]]: every (method, path) of openapi['paths'] whose method is a ToolMethod (the document's lower-case keys, upper-cased).
  input_schema(rule: ToolRule) -> Dict[str, JsonValue]: returns {'type': 'object', 'properties': {...}, 'required': [...], 'additionalProperties': False}. The properties are:
    - one per path parameter (required), with its schema;
    - one per query parameter (required as the document says), with its schema;
    - when the operation has an application/json requestBody, a 'body' property with that schema (required when the body is).
  Every '#/components/schemas/X' $ref is rewritten to '#/$defs/X', and the components it references are copied under '$defs', transitively. A rule whose route is not in the document raises erp_devops.service.assistant_tool.exceptions.SEAssistantToolRouteMissingError.
erp_devops.api.tools.route_dispatcher.RouteDispatcher: calls a tool's route in-process with the caller's headers, so that the route applies its own rights and company checks.
  BASE_URL: ClassVar[str] = 'http://devops.internal'.
  __init__(self, logger: Optional[Logger] = None). Attribute: application (Optional[ASGIApp]) = None.
  attach(application: ASGIApp) -> None.
  async dispatch(rule: ToolRule, caller: ToolCaller, arguments: Dict[str, JsonValue]) -> Tuple[int, JsonValue]:
    - fills the {name} placeholders of rule.path from arguments, URL-quoted;
    - sends the other arguments except 'body' as the query string, repeating lists;
    - for POST, PUT and PATCH, sends arguments['body'] as JSON;
    - sends caller.forwarded_headers() as the headers;
    - uses httpx.AsyncClient(transport=httpx.ASGITransport(app=application), base_url=BASE_URL), and runs no lifespan.
  It returns the HTTP status and the parsed JSON body: None for an empty body, the text for a body that is not JSON. A missing path argument answers (422, {'detail': "Missing argument: '&lt;name>'."}) without calling the route. Before attach, it answers (503, {'detail': 'The application is not attached yet.'}) and logs an ERROR.
Test support, written by K09 and imported by K10, K11 and K13:
  tests.support.tool_app.stand_in_tool_app.StandInToolApp: __init__(self) builds its attributes:
    application: a FastAPI whose endpoints are methods of the class (no nested functions), each route tagged 'Things':
      - GET /v1/things: the things of the X-Company-Id company;
      - GET /v1/things/{number}: one thing, 404 for another company's or an unknown number;
      - POST /v1/things: body {'title': str}, answers 201 and appends the body to `created`;
      - DELETE /v1/things/{number}: answers 204 and appends the number to `deleted`;
      - GET /v1/health: to be hidden.
    created: List[Dict[str, JsonValue]] and deleted: List[int].
    Things 1 (company 'C-acme') and 2 (company 'C-other') are seeded.
  catalog() -> ToolCatalog, with hidden ['GET /v1/health'] and these rules:
    - list_things: GET /v1/things, roles owner and administrator;
    - thing_status: GET /v1/things/{number}, roles owner and administrator;
    - create_thing: POST /v1/things, role owner;
    - delete_thing: DELETE /v1/things/{number}, role maintainer.
  tests.support.live.live_app_server.LiveAppServer: __init__(self, application: ASGIApp). A context manager: __enter__ returns self once uvicorn serves the application on 127.0.0.1 and a free port, in a background thread with the lifespan on; __exit__ makes it exit and joins the thread. Attribute url: str, e.g. 'http://127.0.0.1:54321'. It has no start, stop or run method (AGENT.md lifecycle rule).
Models: ToolRule, ToolCatalog, ToolCaller and ToolMethod of erp_devops.models.assistant (K16).

### <a id="k23"></a>K23: API: MCP server base and the assistant MCP server

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 6 | [K10](#k10), [K19](#k19), [K22](#k22) | [K26](#k26) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/mcp/mcp_server.py`
- `backend/devops/src/erp_devops/api/copy_mcp_servers/copy_mcp_server.py`
- `backend/devops/src/erp_devops/api/mcp/assistant_mcp_server.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/api/mcp -n 2`, `uv run ruff check backend/devops/src/erp_devops/api/mcp` and `uv run mypy backend/devops/src` pass.

**Brief:**

Implement K10's tests in three steps:
- Add the abstract base `McpServer` (api/mcp/mcp_server.py). The two MCP servers share asgi_app, lifespan and call_tool, so they share a base (AGENT.md 'File shape').
- Make the existing `CopyMcpServer` subclass it, with no change of behaviour: tests/api/mcp/test_copy_mcp_server.py must still pass.
- Implement `AssistantMcpServer` on the SDK's low-level server (mcp.server.lowlevel.Server) and a stateful StreamableHTTPSessionManager, so that MCP elicitation reaches the client.
The pinned mcp package is 1.30 (mcp>=1.9,&lt;2 in backend/devops/pyproject.toml); use its elicitation API through the request context's session, and its client-capability check. Read the caller from the HTTP request of the request context (server.request_context.request). Specs:
- BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md);
- UC-F25-20 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md);
- D411 (docs/specs/06-decisions/technical/d411-mcp-server-and-client.md);
- the MCP design page (docs/technical/interfaces/mcp.md: read tools run directly, write tools ask confirmation through MCP elicitation, every call audited with its caller);
- the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md, 'MCP tools').
The server holds no business rule: rights, confirmation need and audit come from AssistantToolService (AGENT.md 'Layout'). Logging:
- INFO for each tool answered, WARNING for each refusal or unconfirmed call;
- log only the tool name and the kind of failure, never the arguments, the company, the user or the answer.
Rules: AGENT.md (one class per file, no nested functions, no attribute with a leading underscore except where the SDK owns the name, sync before async, logger last, Google docstrings) and the layering of D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). Do not change the tests (TKT-19).

Interface (the tests and the code meet on it): erp_devops.api.mcp.mcp_server.McpServer(ABC): the base of the service's MCP servers, which share asgi_app, lifespan and call_tool.
  abstract asgi_app() -> ASGIApp
  abstract lifespan() -> AbstractAsyncContextManager[None]
  abstract async call_tool(name: str, arguments: Dict[str, JsonValue]) -> Sequence[mcp.types.ContentBlock]
erp_devops.api.mcp.copy_mcp_server.CopyMcpServer(McpServer): its behaviour is unchanged; it is now a subclass.
erp_devops.api.mcp.assistant_mcp_server.AssistantMcpServer(McpServer): every F25 action as an MCP tool, within the caller's roles (BR-F3-34, D411).
  NAME: ClassVar[str] = 'simpleerp-devops'.
  CONFIRM_SCHEMA: ClassVar[Dict[str, JsonValue]] = {'type': 'object', 'properties': {'confirm': {'type': 'boolean', 'title': 'Confirm'}}, 'required': ['confirm']}.
  __init__(self, tools: AssistantToolService, dispatcher: RouteDispatcher, logger: Optional[Logger] = None). Attributes:
    tools, dispatcher and logger;
    schemas (Optional[ToolSchemaBuilder]) = None;
    server: an mcp.server.lowlevel.Server;
    session_manager: an mcp.server.streamable_http_manager.StreamableHTTPSessionManager(app=server, stateless=False), stateful so that elicitation reaches the client.
  use_schemas(schemas: ToolSchemaBuilder) -> None.
  asgi_app() -> ASGIApp: the streamable HTTP endpoint (self.handle), mounted by the application at '/assistant/mcp'. Clients post to '/assistant/mcp/'.
  lifespan() -> AbstractAsyncContextManager[None]: session_manager.run().
  async list_tools() -> List[mcp.types.Tool]: the caller is ToolCaller.from_headers(&lt;headers of the HTTP request of the MCP call>). With no role, or a blank one, it lists nothing. Otherwise it lists one Tool per tools.visible(caller): name=rule.name, description=rule.description, inputSchema=schemas.input_schema(rule), annotations=ToolAnnotations(readOnlyHint=(method is GET), destructiveHint=(method is DELETE)). Before use_schemas it lists nothing and logs a WARNING.
  async call_tool(name: str, arguments: Dict[str, JsonValue]) -> Sequence[ContentBlock]:
    1. It reads the caller from the headers. SEInvalidToolCallerException becomes ToolError('Refused: ...').
    2. rule = await tools.authorise(caller, name). SEAssistantToolError becomes ToolError('Refused: ...').
    3. When tools.needs_confirmation(rule), it asks the user through MCP elicitation, with CONFIRM_SCHEMA and a message naming the tool and its arguments. Only action 'accept' with confirm true goes on. A decline, a cancel, confirm false, or a client without the elicitation capability audits TOOL_CALLED REFUSED (tools.audit_call) and raises ToolError('Not confirmed: ...'), and the route is never called.
    4. status, body = await dispatcher.dispatch(rule, caller, arguments). A status of 400 or more audits REFUSED and raises ToolError('Refused: the service answered &lt;status>.' plus the problem's detail when there is one). Otherwise it audits ALLOWED and returns [TextContent(type='text', text=json.dumps(body))].
    Every refusal is a tool error result (isError true), never an HTTP error.
  async handle(scope: Scope, receive: Receive, send: Send) -> None: hands the request to session_manager.handle_request.
Callers identify themselves with the ToolCaller headers X-SimpleERP-Role, X-Company-Id and X-User-Id, and the dispatcher forwards them to the route.
Uses:
- AssistantToolService and its exceptions (K19);
- RouteDispatcher and ToolSchemaBuilder (K22);
- the test support of K09: tests.support.tool_app.stand_in_tool_app.StandInToolApp (attributes application, created, deleted; catalog() with list_things, thing_status, create_thing, delete_thing, hidden 'GET /v1/health'; things 1 of 'C-acme' and 2 of 'C-other') and tests.support.live.live_app_server.LiveAppServer(application), a context manager with url.

### <a id="k24"></a>K24: API: A2A router (agent card and message/send)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 6 | [K11](#k11), [K17](#k17), [K18](#k18), [K19](#k19), [K21](#k21), [K22](#k22) | [K26](#k26) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/a2a/__init__.py`
- `backend/devops/src/erp_devops/api/a2a/a2a_router.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/api/a2a -n 2`, `uv run ruff check backend/devops/src/erp_devops/api/a2a` and `uv run mypy backend/devops/src` pass.

**Brief:**

Implement `A2aRouter` of K11's tests in the new package `erp_devops.api.a2a`, as a class with a `router` APIRouter, in the shape of the class routers of backend/devops/src/erp_devops/api/v1/ (e.g. costs/costs_router.py). It serves:
- the agent card at /.well-known/agent-card.json;
- JSON-RPC 2.0 'message/send' at /a2a, both with include_in_schema=False.
It uses the same AssistantToolService rules and the same RouteDispatcher as MCP: D412 asks for the same tools and rules for every agent. Specs:
- D412 (docs/specs/06-decisions/technical/d412-a2a-agents.md);
- the A2A design page (docs/technical/interfaces/a2a.md: tasks run with the caller's rights, no agent acts across companies);
- the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md, 'A2A skills');
- BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md);
- the MCP design page (docs/technical/interfaces/mcp.md: write tools ask confirmation, every call audited).
The router holds no business rule (AGENT.md 'Layout'). Build the task's JSON from A2aTask in a helper method. Use match/case on A2aTaskState where it branches. Logging: INFO for each task answered with its state, WARNING for each refusal or JSON-RPC error, never the arguments, the company or the user. Rules: AGENT.md (no module-level code in this class-router shape, logger last, sync before async, Google docstrings) and the layering of D438 (docs/specs/06-decisions/technical/d438-repository-layout.md): api imports service and models, never storage. Do not change the tests (TKT-19).

Interface (the tests and the code meet on it): erp_devops.api.a2a.a2a_router.A2aRouter: the DevOps agents as A2A agents of the hosted edition (D412), on the same tools and rules as MCP.
  ClassVars: AGENT_NAME = 'SimpleERP DevOps agents', AGENT_DESCRIPTION (str), AGENT_VERSION = '0.1.0', CARD_PATH = '/.well-known/agent-card.json', RPC_PATH = '/a2a'.
  __init__(self, tools: AssistantToolService, tasks: A2aTaskService, dispatcher: RouteDispatcher, logger: Optional[Logger] = None). Attribute router: an APIRouter whose two routes have include_in_schema=False and tags ['A2A'].
  GET /.well-known/agent-card.json: answers 200 with AgentCard.model_dump(by_alias=True, mode='json'). Its url is str(request.base_url) without the trailing slash, followed by RPC_PATH. It has one AgentSkill per tools.rules(): id=rule.name, name=rule.name, description=rule.description, tags=[rule.method.value.lower()].
  POST /a2a: JSON-RPC 2.0, always HTTP 200.
    Errors: a body that is not a JSON-RPC 2.0 request gets error -32600. A method other than 'message/send' gets -32601. params.message.parts without a part {'kind': 'data', 'data': {...}}, or data that makes no valid SkillCall, gets -32602.
    The call is SkillCall(skill=data.get('skill'), arguments=data.get('arguments', {}), confirm=data.get('confirm'), task_id=params.message.get('taskId')).
    The caller is ToolCaller.from_headers(request.headers). SEInvalidToolCallerException gives a REJECTED task.
    The result is {'kind': 'task', 'id': &lt;task id>, 'contextId': &lt;task id>, 'status': {'state': &lt;A2aTaskState value>, 'message': {'kind': 'message', 'role': 'agent', 'messageId': &lt;uuid4 hex>, 'parts': [{'kind': 'text', 'text': &lt;task message>}]}}, 'artifacts': [{'artifactId': &lt;uuid4 hex>, 'parts': [{'kind': 'data', 'data': &lt;result>}]}]}. 'artifacts' is present only when the result is not None, and status.message only when there is a message.
  Flow of a new call:
    - rule = await tools.authorise(caller, skill); SEAssistantToolError gives REJECTED;
    - a write (tools.needs_confirmation(rule)) calls await tasks.hold(caller, call) and answers its INPUT_REQUIRED task, without calling the route;
    - a read calls the dispatcher. A status of 400 or more gives FAILED, with the detail as message, and audits REFUSED. Otherwise it gives COMPLETED with result = body, and audits ALLOWED (tools.audit_call).
    - The id of a task that is not held is uuid4().hex.
  Flow of an answer (task_id set):
    - call = await tasks.take(caller, task_id); SEA2aTaskNotFoundError gives REJECTED;
    - confirm false gives CANCELED, audits REFUSED, and calls no route;
    - confirm true authorises again, dispatches, and answers COMPLETED or FAILED as above, with the same task id.
Uses:
- AgentCard and AgentSkill of erp_devops.models.a2a.cards (K17);
- A2aTask, A2aTaskState and SkillCall of erp_devops.models.a2a.tasks (K18);
- ToolCaller (K16), AssistantToolService (K19), A2aTaskService and SEA2aTaskNotFoundError (K21), RouteDispatcher (K22);
- the test support of K09: tests.support.tool_app.stand_in_tool_app.StandInToolApp (application, created, deleted, catalog() with list_things, thing_status, create_thing, delete_thing; things 1 of 'C-acme' and 2 of 'C-other').

### <a id="k25"></a>K25: Catalogue: every F25 action as a tool (conf/catalogs/assistant_tools.yaml)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 6 | [K13](#k13), [K16](#k16), [K19](#k19), [K22](#k22) | [K26](#k26) |

**Files** (only this task may change them in its wave):

- `backend/devops/conf/catalogs/assistant_tools.yaml`

**Done when:** `uv run --package devops pytest backend/devops/tests/api/assistant/test_tool_catalog_coverage.py -n 2` passes: the catalogue loads, check_routes passes and uncovered() is empty.

**Brief:**

Write the data file `backend/devops/conf/catalogs/assistant_tools.yaml`: the ToolCatalog of every route under /v1/ of the devops application. Data is never hard-coded in Python (AGENT.md 'Data and enums'). Steps:
- List the routes from `AppFactory(DevopsConfig(...)).build().openapi()['paths']`, as K13's coverage test does.
- Give each route one tool: a snake_case name saying the action, the method, the path, a one-sentence description in plain British English for the AI assistant, and its roles.
- An agent route keeps exactly the roles its RoleGuard allows (read each router of backend/devops/src/erp_devops/api/v1/).
- The customer tools of UC-F25-20 have the roles ['owner', 'administrator'] (the personas of UC-F25-20): report_request (POST /v1/intake/requests), and my_requests, request_status, public_requests, vote, withdraw_vote, factory_offer and answer_factory_offer. Map these seven to the routes T1.26 merged for the caller's requests, one request's status, the public declined requests, the vote and its withdrawal, the feature-factory offer and the answer to it. Read T1.26's routers under backend/devops/src/erp_devops/api/v1/.
- A route served by no role guard and not a customer action, if any, gets the narrowest roles its use case states, recorded in a YAML comment.
- hidden holds only 'GET /v1/health'.
Specs:
- BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md: every capability reachable within rights);
- the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md, 'MCP tools');
- UC-F25-20 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md);
- UC-F25-14 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md);
- UC-F25-16 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md);
- UC-F25-24 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md);
- BR-F25-10 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md);
- BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md);
- E-F25-01 (docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md);
- the MCP design page (docs/technical/interfaces/mcp.md: each tool's description is generated and tested).
Invent no role or route (TKT-8). Report any route whose roles the specifications do not settle. Do not change the tests (TKT-19).

Interface (the tests and the code meet on it): erp_devops.api.app_factory.AppFactory (existing) gets two new ClassVars: TOOLS_FILE = 'assistant_tools.yaml', beside error_codes.yaml in conf/catalogs/, and ASSISTANT_MCP_PATH = '/assistant/mcp'. build() also:
  - loads ToolCatalog.load(&lt;catalogue folder>/TOOLS_FILE), the folder found through _locate like the sanitiser catalogue's;
  - builds AssistantToolService(catalog, self.config.store, logger=self.logger), RouteDispatcher(self.logger), AssistantMcpServer(tools, dispatcher, self.logger), A2aTaskService(logger=self.logger) and A2aRouter(tools, tasks, dispatcher, self.logger);
  - passes both MCP servers to AppLifespan(self.logger, mcp_server, assistant_server);
  - stores application.state.assistant_tool_service, application.state.assistant_mcp_server and application.state.a2a_task_service;
  - includes A2aRouter.router (GET /.well-known/agent-card.json and POST /a2a, both out of the OpenAPI document), and mounts the assistant server at ASSISTANT_MCP_PATH before the copy server's '/mcp';
  - last: schemas = ToolSchemaBuilder(application.openapi(), self.logger); tools.check_routes(schemas.routes()), whose SEAssistantToolRouteMissingError stops the build; assistant_server.use_schemas(schemas); dispatcher.attach(application).
erp_devops.api.app_lifespan.AppLifespan.__init__(self, logger: Optional[Logger] = None, mcp_server: Optional[McpServer] = None, assistant_server: Optional[McpServer] = None): enters the lifespan() of every server given, for the life of the application.
backend/devops/conf/catalogs/assistant_tools.yaml is the ToolCatalog of every route under /v1/ of the application:
  - tools: one per F25 action;
  - hidden: only 'GET /v1/health'.
  The UC-F25-20 tools are, each with roles ['owner', 'administrator']:
    - report_request: POST /v1/intake/requests;
    - my_requests, request_status, public_requests, vote, withdraw_vote, factory_offer and answer_factory_offer: the routes T1.26 serves for the caller's requests, a request's status, the public declined requests, the vote and its withdrawal, the feature-factory offer and its answer.
  The agent routes keep the roles their RoleGuard allows.
The acceptance tests call tools by these names only, never by path.
Uses:
- ToolCatalog (K16), AssistantToolService and SEAssistantToolRouteMissingError (K19);
- RouteDispatcher and ToolSchemaBuilder (K22);
- McpServer and AssistantMcpServer (K23), A2aRouter (K24), A2aTaskService (K21);
- erp_devops.models.config.devops_config.DevopsConfig.

### <a id="k26"></a>K26: API: wire the assistant MCP server and the A2A agents into the devops application

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 7 | [K12](#k12), [K13](#k13), [K14](#k14), [K23](#k23), [K24](#k24), [K25](#k25) | [K27](#k27), [K28](#k28) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/app_factory.py`
- `backend/devops/src/erp_devops/api/app_lifespan.py`
- `backend/devops/tests/api/openapi_before.json`

**Done when:** `uv run --package devops pytest backend/devops/tests -n 2`, `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` pass, including backend/devops/tests/api/assistant, tests/api/test_app_factory.py, tests/api/test_app_lifespan.py and tests/api/test_openapi.py.

**Brief:**

Wire this ticket into the application, as K12's and K13's tests say:
- AppFactory.build() loads the assistant catalogue, builds the services, the dispatcher, the assistant MCP server and the A2A router, mounts the server at '/assistant/mcp' before '/mcp', and includes the A2A routes outside the OpenAPI document. Last, it builds the ToolSchemaBuilder from application.openapi(), checks the routes, hands the schemas to the server and attaches the dispatcher.
- AppLifespan runs both MCP session managers.
Update the TAGS of AppFactory if the A2A tag needs one, and the docstrings ('Notes': the catalogue sits beside the other catalogues and is found through _locate). Regenerate `backend/devops/tests/api/openapi_before.json`, the snapshot that tests/api/test_openapi.py compares with the OpenAPI document. It changes through AuditEntry.caller and AuditKind.tool_called. Write it from `AppFactory(DevopsConfig()).build().openapi()` with sorted keys and a two-space indent, in the way the file was written before (read test_openapi.py).
Specs: BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md), D411 (docs/specs/06-decisions/technical/d411-mcp-server-and-client.md), D412 (docs/specs/06-decisions/technical/d412-a2a-agents.md), the MCP design page (docs/technical/interfaces/mcp.md), the A2A design page (docs/technical/interfaces/a2a.md), UC-F25-20 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md) and FL-F25-05 (docs/specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md).
Rules: AGENT.md 'Layout' (no CLI, uvicorn serves the factory, api never imports storage), 'Logging' (INFO for what was built), and the layering of D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). If the acceptance tests of K13 fail on an assumption about T1.26's routes, report it in blocked_by rather than working around it (TKT-19). Do not change the tests (TKT-19).

Interface (the tests and the code meet on it): erp_devops.api.app_factory.AppFactory (existing) gets two new ClassVars: TOOLS_FILE = 'assistant_tools.yaml', beside error_codes.yaml in conf/catalogs/, and ASSISTANT_MCP_PATH = '/assistant/mcp'. build() also:
  - loads ToolCatalog.load(&lt;catalogue folder>/TOOLS_FILE), the folder found through _locate like the sanitiser catalogue's;
  - builds AssistantToolService(catalog, self.config.store, logger=self.logger), RouteDispatcher(self.logger), AssistantMcpServer(tools, dispatcher, self.logger), A2aTaskService(logger=self.logger) and A2aRouter(tools, tasks, dispatcher, self.logger);
  - passes both MCP servers to AppLifespan(self.logger, mcp_server, assistant_server);
  - stores application.state.assistant_tool_service, application.state.assistant_mcp_server and application.state.a2a_task_service;
  - includes A2aRouter.router (GET /.well-known/agent-card.json and POST /a2a, both out of the OpenAPI document), and mounts the assistant server at ASSISTANT_MCP_PATH before the copy server's '/mcp';
  - last: schemas = ToolSchemaBuilder(application.openapi(), self.logger); tools.check_routes(schemas.routes()), whose SEAssistantToolRouteMissingError stops the build; assistant_server.use_schemas(schemas); dispatcher.attach(application).
erp_devops.api.app_lifespan.AppLifespan.__init__(self, logger: Optional[Logger] = None, mcp_server: Optional[McpServer] = None, assistant_server: Optional[McpServer] = None): enters the lifespan() of every server given, for the life of the application.
backend/devops/conf/catalogs/assistant_tools.yaml is the ToolCatalog of every route under /v1/ of the application:
  - tools: one per F25 action;
  - hidden: only 'GET /v1/health'.
  The UC-F25-20 tools are, each with roles ['owner', 'administrator']:
    - report_request: POST /v1/intake/requests;
    - my_requests, request_status, public_requests, vote, withdraw_vote, factory_offer and answer_factory_offer: the routes T1.26 serves for the caller's requests, a request's status, the public declined requests, the vote and its withdrawal, the feature-factory offer and its answer.
  The agent routes keep the roles their RoleGuard allows.
The acceptance tests call tools by these names only, never by path.
Uses:
- ToolCatalog (K16), AssistantToolService and SEAssistantToolRouteMissingError (K19);
- RouteDispatcher and ToolSchemaBuilder (K22);
- McpServer and AssistantMcpServer (K23), A2aRouter (K24), A2aTaskService (K21);
- erp_devops.models.config.devops_config.DevopsConfig.

### <a id="k27"></a>K27: README of the devops service: the tools and the A2A agents

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 8 | [K26](#k26) | none |

**Files** (only this task may change them in its wave):

- `backend/devops/README.md`
- `backend/devops/.graphify/graph.svg`
- `backend/devops/.graphify/GRAPH_REPORT.md`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/devops` prints nothing.

**Brief:**

Update `backend/devops/README.md` with the `readme` skill (.claude/skills/readme/) and TKT-29, keeping its shape and its existing sections.
- Business logic: every F25 action is reachable as an MCP tool within the caller's roles (BR-F3-34, docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md, and the integrations page, docs/specs/02-functional/f25-devops-agents/integrations.md). Write tools are confirmed by the user, and every call is audited with its caller (docs/technical/interfaces/mcp.md, D411 docs/specs/06-decisions/technical/d411-mcp-server-and-client.md). The AI assistant can report a request, explain its status, offer the feature factory and take a vote (UC-F25-20, docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md, UC-F25-16, docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md, and UC-F25-24, docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md). The agents are A2A agents with the caller's rights (D412, docs/specs/06-decisions/technical/d412-a2a-agents.md).
- How it works: a Mermaid diagram of an MCP or A2A call: the caller headers, then AssistantToolService (rights and audit), elicitation or input-required, RouteDispatcher, and the route's own checks. Link each step to its file under backend/devops/src/erp_devops/ (api/mcp/assistant_mcp_server.py, api/a2a/a2a_router.py, api/tools/, service/assistant_tool/, service/a2a_task/, storage/a2a_task/, models/assistant/, models/a2a/).
- Usage: the endpoints /assistant/mcp/, /.well-known/agent-card.json and /a2a, with the headers X-SimpleERP-Role, X-Company-Id and X-User-Id.
- Configuration: the catalogue conf/catalogs/assistant_tools.yaml.
- The tree, with one comment per new entry, and Testing (tests/api/assistant, tests/api/mcp, tests/api/a2a).
- What comes later: the in-app assistant of F3 (P3), OAuth sign-in, signed cards, mutual TLS and the KEDA pods, as docs/tickets/T1.27/TICKET.md and its assumptions say.
Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops`. Do not touch backend/README.md, a container README that `ticket_tree.py integrate` redraws. Invent nothing (TKT-8). Write in British English, with no em dash.

### <a id="k28"></a>K28: Design pages: what is built of MCP and A2A

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 8 | [K26](#k26) | none |

**Files** (only this task may change them in its wave):

- `docs/technical/interfaces/mcp.md`
- `docs/technical/interfaces/a2a.md`

**Done when:** Both pages' 'Today' sections describe what T1.27 built, with working links to the code files, and `python3 .claude/scripts/tickets/ticket_refs.py check` prints nothing for T1.27.

**Brief:**

Update the 'Today' section of the two design pages, which now say 'Nothing built yet'. Leave each 'Target design' section unchanged, and update the 'Last reviewed' line with T1.27.
- docs/technical/interfaces/mcp.md, Today: the devops service serves its F25 actions as MCP tools at /assistant/mcp/, built from its own OpenAPI document and listed in backend/devops/conf/catalogs/assistant_tools.yaml. Tools are filtered by the caller's role and run with the caller's headers, so that each route applies its own rights and company checks. Write tools are confirmed through MCP elicitation, and every call is audited with its caller (kind tool_called). Link the code files.
- docs/technical/interfaces/a2a.md, Today: the devops agents serve an agent card at /.well-known/agent-card.json and JSON-RPC message/send at /a2a, on the same tools and rules. A write skill is held as input-required until the same caller confirms it.
- In both pages, say what is not built yet: OAuth 2.1 sign-in, signed cards, mutual TLS, KEDA pods, the tool-search tool, the MCP client side, and per-session pre-approval.
Specs: D411 (docs/specs/06-decisions/technical/d411-mcp-server-and-client.md), D412 (docs/specs/06-decisions/technical/d412-a2a-agents.md), BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md), UC-F25-20 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md). The specifications under docs/specs/ are read-only. Invent nothing (TKT-8). Write in British English, with no em dash.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests: audit entry of a tool call (models)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/models/audit/test_audit_entry.py",
      "backend/devops/tests/models/audit/test_enums.py"
    ],
    "brief": "Extend the existing model tests of the audit trail so that every MCP tool or A2A skill call can be audited with its caller. The MCP design page (docs/technical/interfaces/mcp.md) says every call is audited with its caller, and BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md) and UC-F25-20 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md, 'Audit events') apply. Keep every existing test. Add tests for:\n- the new member `AuditKind.TOOL_CALLED` ('tool_called');\n- the new `caller` field: defaults to None, None stays None, it is stripped, and white space, an empty text, a bool, an int or a text over CALLER_MAX are refused with SEAuditEntryInvalidCaller;\n- a TOOL_CALLED entry without a caller raises SEAuditEntryInvalidCaller, and one without a subject raises SEAuditEntryInvalidSubject;\n- a TOOL_CALLED entry needs no run_id;\n- the round trip through model_dump_json keeps the caller.\nThe six model tests (AGENT.md 'Tests') must still hold with the new field. Test rules (AGENT.md): one Test<Subject> class per file, sentence names, specific pytest.raises, parametrize, no mocks, no __init__.py. Prove the files load (TKT-4) with `uv run --all-packages pytest --collect-only -q <files>`.\n\nInterface (the tests and the code meet on it): erp_devops.models.audit.enums.AuditKind (StrEnum, @unique): the existing members are unchanged (RUN_RECORDED 'run_recorded', READ 'read', WRITE 'write', RIGHT_CHANGED 'right_changed', RIGHT_REFUSED 'right_refused'), plus TOOL_CALLED = 'tool_called' (an MCP tool or an A2A skill was called, BR-F3-34).\nerp_devops.models.audit.audit_entry.AuditEntry (BaseModel, extra='forbid', frozen=True): the existing fields and rules are unchanged, plus:\n  CALLER_MAX: ClassVar[int] = 256\n  CALLER_KINDS: ClassVar[Tuple[AuditKind, ...]] = (AuditKind.TOOL_CALLED,)\n  SUBJECT_KINDS also holds AuditKind.TOOL_CALLED (a tool-call entry names the tool as its subject). TOOL_CALLED is in neither RUN_KINDS nor RIGHT_KINDS.\n  caller: Optional[str] = Field(default=None, description='Who called the tool, as role:company:user.')\n  @field_validator('caller', mode='before') validate_caller: None stays None. A str is stripped and must fullmatch TOKEN_PATTERN (no white space) and be at most CALLER_MAX long. Anything else (bool, int, empty, white space, too long) raises SEAuditEntryInvalidCaller.\n  The existing model validator validate_kind_fields also refuses a kind of CALLER_KINDS whose caller is None with SEAuditEntryInvalidCaller, and a TOOL_CALLED entry without a subject with SEAuditEntryInvalidSubject.\nerp_devops.models.audit.exceptions.SEAuditEntryInvalidCaller: a subclass of SEInvalidAuditEntryException in exceptions/audit_entry_exceptions.py, sorted among the others and re-exported by exceptions/__init__.py in its sorted __all__.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the two files, and `uv run --all-packages pytest --collect-only -q backend/devops/tests/models/audit/test_audit_entry.py backend/devops/tests/models/audit/test_enums.py` collects them.",
    "interface": "erp_devops.models.audit.enums.AuditKind (StrEnum, @unique): the existing members are unchanged (RUN_RECORDED 'run_recorded', READ 'read', WRITE 'write', RIGHT_CHANGED 'right_changed', RIGHT_REFUSED 'right_refused'), plus TOOL_CALLED = 'tool_called' (an MCP tool or an A2A skill was called, BR-F3-34).\nerp_devops.models.audit.audit_entry.AuditEntry (BaseModel, extra='forbid', frozen=True): the existing fields and rules are unchanged, plus:\n  CALLER_MAX: ClassVar[int] = 256\n  CALLER_KINDS: ClassVar[Tuple[AuditKind, ...]] = (AuditKind.TOOL_CALLED,)\n  SUBJECT_KINDS also holds AuditKind.TOOL_CALLED (a tool-call entry names the tool as its subject). TOOL_CALLED is in neither RUN_KINDS nor RIGHT_KINDS.\n  caller: Optional[str] = Field(default=None, description='Who called the tool, as role:company:user.')\n  @field_validator('caller', mode='before') validate_caller: None stays None. A str is stripped and must fullmatch TOKEN_PATTERN (no white space) and be at most CALLER_MAX long. Anything else (bool, int, empty, white space, too long) raises SEAuditEntryInvalidCaller.\n  The existing model validator validate_kind_fields also refuses a kind of CALLER_KINDS whose caller is None with SEAuditEntryInvalidCaller, and a TOOL_CALLED entry without a subject with SEAuditEntryInvalidSubject.\nerp_devops.models.audit.exceptions.SEAuditEntryInvalidCaller: a subclass of SEInvalidAuditEntryException in exceptions/audit_entry_exceptions.py, sorted among the others and re-exported by exceptions/__init__.py in its sorted __all__.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests: the auditing service records the caller",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/entities/services/test_auditing.py",
      "backend/devops/tests/support/audit/sample_auditing.py"
    ],
    "brief": "Extend the tests of `AuditingService._record` so that a tool call is recorded with its caller. The MCP design page (docs/technical/interfaces/mcp.md: every call is audited with its caller) and BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md) apply. Add to the test helper `SampleAuditingService` (tests/service/audit/sample_auditing_service.py) an async method `record_tool_call(subject: str, caller: str, decision: AuditDecision = AuditDecision.ALLOWED) -> AuditEntry`, which calls `self._record(AuditKind.TOOL_CALLED, decision, subject=subject, caller=caller)`. Then test that:\n- the stored entry carries the caller, the subject and the decision;\n- the existing recordings still store `caller` None.\nKeep every existing test. Test rules (AGENT.md): one Test<Subject> class per file, sentence names, no mocks, real AuditRepository under tmp_path, no __init__.py. Prove the files load (TKT-4).\n\nInterface (the tests and the code meet on it): erp_devops.service.audit.auditing_service.AuditingService[ResourceT, KeyT, CreateT, ChangeT, QueryT](BaseService[...]): its constructor is unchanged, (audit: AuditRepository, logger: Optional[Logger] = None).\n  async _record(self, kind: AuditKind, decision: AuditDecision, run_id: Optional[str] = None, request: Optional[int] = None, repository: Optional[str] = None, subject: Optional[str] = None, actor: Optional[ActorRole] = None, caller: Optional[str] = None) -> AuditEntry. The new last keyword `caller` is written to AuditEntry.caller. Everything else is unchanged: entry_id is uuid4().hex, at is datetime.now(UTC), and the entry is appended with audit.create.\nerp_devops.service.audit.audit_service.AuditService.record keeps its signature.\nModels used: erp_devops.models.audit.enums.AuditKind.TOOL_CALLED and AuditEntry.caller (K14).",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the two files, and `uv run --all-packages pytest --collect-only -q backend/devops/tests/entities/services/test_auditing.py` collects them.",
    "interface": "erp_devops.service.audit.auditing_service.AuditingService[ResourceT, KeyT, CreateT, ChangeT, QueryT](BaseService[...]): its constructor is unchanged, (audit: AuditRepository, logger: Optional[Logger] = None).\n  async _record(self, kind: AuditKind, decision: AuditDecision, run_id: Optional[str] = None, request: Optional[int] = None, repository: Optional[str] = None, subject: Optional[str] = None, actor: Optional[ActorRole] = None, caller: Optional[str] = None) -> AuditEntry. The new last keyword `caller` is written to AuditEntry.caller. Everything else is unchanged: entry_id is uuid4().hex, at is datetime.now(UTC), and the entry is appended with audit.create.\nerp_devops.service.audit.audit_service.AuditService.record keeps its signature.\nModels used: erp_devops.models.audit.enums.AuditKind.TOOL_CALLED and AuditEntry.caller (K14).",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests: assistant tool models (rule, catalogue, caller, method)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/models/assistant/test_enums.py",
      "backend/devops/tests/models/assistant/test_tool_rule.py",
      "backend/devops/tests/models/assistant/test_tool_catalog.py",
      "backend/devops/tests/models/assistant/test_tool_caller.py"
    ],
    "brief": "Write the model tests of the MCP tools and A2A skills. Each tool maps one F25 action, a route of the service, to the roles allowed to call it. Specs: BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md: every capability within the user's rights), the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md, 'MCP tools'), D411 (docs/specs/06-decisions/technical/d411-mcp-server-and-client.md), the MCP design page (docs/technical/interfaces/mcp.md: tools generated from the service's OpenAPI and filtered by rights), UC-F25-20 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md, 'Permissions: own company').\nCover:\n- each model's six tests (AGENT.md 'Tests'), plus the cross-field and duplicate cases of the interface;\n- `ToolCaller.from_headers` with a Starlette `Headers` and a plain dict, including a missing role;\n- `forwarded_headers` and `audit_label`;\n- `ToolCatalog.load` on a good file, a missing file and a broken file, written under tmp_path;\n- `test_enums.py` with one TestEnums class checking the members and values of ToolMethod.\nTest rules (AGENT.md): one Test<Subject> class per file, sentence names, specific pytest.raises, parametrize, no mocks, no __init__.py. The code does not exist yet: write against the pinned names. Prove the files load (TKT-4).\n\nInterface (the tests and the code meet on it): Package erp_devops.models.assistant (devops keeps its own models, D388). Each exception base is built like SEInvalidAuditEntryException of erp_devops.models.audit.exceptions, so that it is raised as is through pydantic.\n- erp_devops.models.assistant.enums.ToolMethod (StrEnum, @unique): DELETE='DELETE', GET='GET', PATCH='PATCH', POST='POST', PUT='PUT'.\n- erp_devops.models.assistant.tool_rule.ToolRule(BaseModel; extra='forbid', frozen=True): one MCP tool and A2A skill, mapped to one route of the service.\n  ClassVars: NAME_PATTERN = re.compile(r'[a-z][a-z0-9_]*'), NAME_MAX = 64, PATH_PREFIX = '/v1/'.\n  Fields:\n    name: str (fullmatch NAME_PATTERN, at most NAME_MAX)\n    method: ToolMethod (text in any case accepted, e.g. 'get')\n    path: str (stripped, starts with PATH_PREFIX, no white space)\n    roles: List[str] (non-empty list of stripped non-empty role names, no duplicates)\n    description: str (stripped, non-empty)\n  Property route -> str: f'{method.value} {path}', e.g. 'GET /v1/requests/{number}'.\n  Validators validate_name, validate_method, validate_path, validate_roles and validate_description (mode='before') refuse a bool wherever text is expected.\n  Exceptions (erp_devops.models.assistant.exceptions, file exceptions/tool_rule_exceptions.py): SEInvalidToolRuleException first, then SEToolRuleInvalidDescription, SEToolRuleInvalidMethod, SEToolRuleInvalidName, SEToolRuleInvalidPath, SEToolRuleInvalidRoles.\n- erp_devops.models.assistant.tool_catalog.ToolCatalog(erp_devops.models.sanitising.yaml_catalog.YamlCatalog), with UNREADABLE = SEToolCatalogUnreadable.\n  Fields:\n    tools: List[ToolRule] (non-empty; two rules with the same name or the same route raise SEToolCatalogInvalidTools)\n    hidden: List[str] = [] (the routes deliberately not exposed, each 'METHOD /path' with METHOD a ToolMethod value; a malformed entry, or one that is also a tool's route, raises SEToolCatalogInvalidHidden)\n  load(path: Path) -> ToolCatalog (inherited classmethod): a missing or broken file raises SEToolCatalogUnreadable.\n  Exceptions (exceptions/tool_catalog_exceptions.py): SEInvalidToolCatalogException first, then SEToolCatalogInvalidHidden, SEToolCatalogInvalidTools, SEToolCatalogUnreadable.\n- erp_devops.models.assistant.tool_caller.ToolCaller(BaseModel; extra='forbid', frozen=True): who calls a tool.\n  ClassVars: ROLE_HEADER = 'X-SimpleERP-Role' (the same as erp_devops.api.role_guard.RoleGuard.HEADER), COMPANY_HEADER = 'X-Company-Id', USER_HEADER = 'X-User-Id', TOKEN_PATTERN = re.compile(r'\\S+'), ANONYMOUS = '-'.\n  Fields:\n    role: str (stripped token, required)\n    company_id: Optional[str] = None (stripped token; None stays None; empty refused)\n    user_id: Optional[str] = None (stripped token; None stays None; empty refused)\n  classmethod from_headers(headers: Mapping[str, str]) -> ToolCaller: reads the three headers, case-insensitively when the mapping is Starlette's Headers. A missing or blank role raises SEToolCallerInvalidRole, and a missing company or user stays None.\n  forwarded_headers() -> Dict[str, str]: {ROLE_HEADER: role}, plus COMPANY_HEADER and USER_HEADER when they are set.\n  Property audit_label -> str: f'{role}:{company_id or ANONYMOUS}:{user_id or ANONYMOUS}'.\n  Exceptions (exceptions/tool_caller_exceptions.py): SEInvalidToolCallerException first, then SEToolCallerInvalidCompanyId, SEToolCallerInvalidRole, SEToolCallerInvalidUserId.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the four files, and `uv run --all-packages pytest --collect-only -q backend/devops/tests/models/assistant` fails only on imports of the pinned erp_devops.models.assistant modules not written yet.",
    "interface": "Package erp_devops.models.assistant (devops keeps its own models, D388). Each exception base is built like SEInvalidAuditEntryException of erp_devops.models.audit.exceptions, so that it is raised as is through pydantic.\n- erp_devops.models.assistant.enums.ToolMethod (StrEnum, @unique): DELETE='DELETE', GET='GET', PATCH='PATCH', POST='POST', PUT='PUT'.\n- erp_devops.models.assistant.tool_rule.ToolRule(BaseModel; extra='forbid', frozen=True): one MCP tool and A2A skill, mapped to one route of the service.\n  ClassVars: NAME_PATTERN = re.compile(r'[a-z][a-z0-9_]*'), NAME_MAX = 64, PATH_PREFIX = '/v1/'.\n  Fields:\n    name: str (fullmatch NAME_PATTERN, at most NAME_MAX)\n    method: ToolMethod (text in any case accepted, e.g. 'get')\n    path: str (stripped, starts with PATH_PREFIX, no white space)\n    roles: List[str] (non-empty list of stripped non-empty role names, no duplicates)\n    description: str (stripped, non-empty)\n  Property route -> str: f'{method.value} {path}', e.g. 'GET /v1/requests/{number}'.\n  Validators validate_name, validate_method, validate_path, validate_roles and validate_description (mode='before') refuse a bool wherever text is expected.\n  Exceptions (erp_devops.models.assistant.exceptions, file exceptions/tool_rule_exceptions.py): SEInvalidToolRuleException first, then SEToolRuleInvalidDescription, SEToolRuleInvalidMethod, SEToolRuleInvalidName, SEToolRuleInvalidPath, SEToolRuleInvalidRoles.\n- erp_devops.models.assistant.tool_catalog.ToolCatalog(erp_devops.models.sanitising.yaml_catalog.YamlCatalog), with UNREADABLE = SEToolCatalogUnreadable.\n  Fields:\n    tools: List[ToolRule] (non-empty; two rules with the same name or the same route raise SEToolCatalogInvalidTools)\n    hidden: List[str] = [] (the routes deliberately not exposed, each 'METHOD /path' with METHOD a ToolMethod value; a malformed entry, or one that is also a tool's route, raises SEToolCatalogInvalidHidden)\n  load(path: Path) -> ToolCatalog (inherited classmethod): a missing or broken file raises SEToolCatalogUnreadable.\n  Exceptions (exceptions/tool_catalog_exceptions.py): SEInvalidToolCatalogException first, then SEToolCatalogInvalidHidden, SEToolCatalogInvalidTools, SEToolCatalogUnreadable.\n- erp_devops.models.assistant.tool_caller.ToolCaller(BaseModel; extra='forbid', frozen=True): who calls a tool.\n  ClassVars: ROLE_HEADER = 'X-SimpleERP-Role' (the same as erp_devops.api.role_guard.RoleGuard.HEADER), COMPANY_HEADER = 'X-Company-Id', USER_HEADER = 'X-User-Id', TOKEN_PATTERN = re.compile(r'\\S+'), ANONYMOUS = '-'.\n  Fields:\n    role: str (stripped token, required)\n    company_id: Optional[str] = None (stripped token; None stays None; empty refused)\n    user_id: Optional[str] = None (stripped token; None stays None; empty refused)\n  classmethod from_headers(headers: Mapping[str, str]) -> ToolCaller: reads the three headers, case-insensitively when the mapping is Starlette's Headers. A missing or blank role raises SEToolCallerInvalidRole, and a missing company or user stays None.\n  forwarded_headers() -> Dict[str, str]: {ROLE_HEADER: role}, plus COMPANY_HEADER and USER_HEADER when they are set.\n  Property audit_label -> str: f'{role}:{company_id or ANONYMOUS}:{user_id or ANONYMOUS}'.\n  Exceptions (exceptions/tool_caller_exceptions.py): SEInvalidToolCallerException first, then SEToolCallerInvalidCompanyId, SEToolCallerInvalidRole, SEToolCallerInvalidUserId.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Tests: A2A agent card models",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/models/a2a/cards/test_agent_skill.py",
      "backend/devops/tests/models/a2a/cards/test_agent_card.py"
    ],
    "brief": "Write the model tests of the A2A agent card. Specs: D412 (docs/specs/06-decisions/technical/d412-a2a-agents.md: agent cards with skills built from the use cases, the same tools and rules for every agent), the A2A design page (docs/technical/interfaces/a2a.md), the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md, 'A2A skills'). Cover:\n- the six model tests of each model (AGENT.md 'Tests');\n- the duplicate skill ids of a card;\n- a relative or non-http URL;\n- the camelCase keys of `model_dump(by_alias=True, mode='json')` (protocolVersion, defaultInputModes, defaultOutputModes), and that a card is built from either the snake-case or the camelCase names.\nTest rules (AGENT.md): one Test<Subject> class per file, sentence names, specific pytest.raises, parametrize, no mocks, no __init__.py. The code does not exist yet: write against the pinned names. Prove the files load (TKT-4).\n\nInterface (the tests and the code meet on it): Package erp_devops.models.a2a.cards. Each exception base is built like SEInvalidAuditEntryException of erp_devops.models.audit.exceptions.\n- erp_devops.models.a2a.cards.agent_skill.AgentSkill(BaseModel; extra='forbid', frozen=True): one A2A skill of the agent card.\n  Fields:\n    id: str (fullmatch r'[a-z][a-z0-9_]*', the tool name)\n    name: str (stripped, non-empty)\n    description: str (stripped, non-empty)\n    tags: List[str] = [] (default_factory; stripped non-empty items; None becomes [])\n  Exceptions (erp_devops.models.a2a.cards.exceptions, file exceptions/agent_skill_exceptions.py): SEInvalidAgentSkillException first, then SEAgentSkillInvalidDescription, SEAgentSkillInvalidId, SEAgentSkillInvalidName, SEAgentSkillInvalidTags.\n- erp_devops.models.a2a.cards.agent_card.AgentCard(BaseModel; extra='forbid', frozen=True, alias_generator=pydantic.alias_generators.to_camel, populate_by_name=True): the A2A agent card.\n  ClassVars: PROTOCOL_VERSION = '0.3.0', MODE = 'application/json'.\n  Fields:\n    name: str (stripped, non-empty)\n    description: str (stripped, non-empty)\n    url: str (absolute http or https URL)\n    version: str (stripped, non-empty)\n    protocol_version: str = PROTOCOL_VERSION\n    capabilities: Dict[str, bool] = {'streaming': False, 'pushNotifications': False}\n    default_input_modes: List[str] = ['application/json']\n    default_output_modes: List[str] = ['application/json']\n    skills: List[AgentSkill] (may be empty; duplicate ids refused)\n  model_dump(by_alias=True, mode='json') writes the keys in camelCase: protocolVersion, defaultInputModes, defaultOutputModes.\n  Exceptions (exceptions/agent_card_exceptions.py): SEInvalidAgentCardException first, then SEAgentCardInvalidCapabilities, SEAgentCardInvalidDescription, SEAgentCardInvalidModes, SEAgentCardInvalidName, SEAgentCardInvalidProtocolVersion, SEAgentCardInvalidSkills, SEAgentCardInvalidUrl, SEAgentCardInvalidVersion.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the two files, and `uv run --all-packages pytest --collect-only -q backend/devops/tests/models/a2a/cards` fails only on imports of the pinned modules not written yet.",
    "interface": "Package erp_devops.models.a2a.cards. Each exception base is built like SEInvalidAuditEntryException of erp_devops.models.audit.exceptions.\n- erp_devops.models.a2a.cards.agent_skill.AgentSkill(BaseModel; extra='forbid', frozen=True): one A2A skill of the agent card.\n  Fields:\n    id: str (fullmatch r'[a-z][a-z0-9_]*', the tool name)\n    name: str (stripped, non-empty)\n    description: str (stripped, non-empty)\n    tags: List[str] = [] (default_factory; stripped non-empty items; None becomes [])\n  Exceptions (erp_devops.models.a2a.cards.exceptions, file exceptions/agent_skill_exceptions.py): SEInvalidAgentSkillException first, then SEAgentSkillInvalidDescription, SEAgentSkillInvalidId, SEAgentSkillInvalidName, SEAgentSkillInvalidTags.\n- erp_devops.models.a2a.cards.agent_card.AgentCard(BaseModel; extra='forbid', frozen=True, alias_generator=pydantic.alias_generators.to_camel, populate_by_name=True): the A2A agent card.\n  ClassVars: PROTOCOL_VERSION = '0.3.0', MODE = 'application/json'.\n  Fields:\n    name: str (stripped, non-empty)\n    description: str (stripped, non-empty)\n    url: str (absolute http or https URL)\n    version: str (stripped, non-empty)\n    protocol_version: str = PROTOCOL_VERSION\n    capabilities: Dict[str, bool] = {'streaming': False, 'pushNotifications': False}\n    default_input_modes: List[str] = ['application/json']\n    default_output_modes: List[str] = ['application/json']\n    skills: List[AgentSkill] (may be empty; duplicate ids refused)\n  model_dump(by_alias=True, mode='json') writes the keys in camelCase: protocolVersion, defaultInputModes, defaultOutputModes.\n  Exceptions (exceptions/agent_card_exceptions.py): SEInvalidAgentCardException first, then SEAgentCardInvalidCapabilities, SEAgentCardInvalidDescription, SEAgentCardInvalidModes, SEAgentCardInvalidName, SEAgentCardInvalidProtocolVersion, SEAgentCardInvalidSkills, SEAgentCardInvalidUrl, SEAgentCardInvalidVersion.",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Tests: A2A task models (state, skill call, task, held call)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/models/a2a/tasks/test_enums.py",
      "backend/devops/tests/models/a2a/tasks/test_skill_call.py",
      "backend/devops/tests/models/a2a/tasks/test_a2a_task.py",
      "backend/devops/tests/models/a2a/tasks/test_pending_skill_call.py"
    ],
    "brief": "Write the model tests of the A2A tasks. In D412 (docs/specs/06-decisions/technical/d412-a2a-agents.md) and the A2A design page (docs/technical/interfaces/a2a.md), tasks run with the caller's rights, and every agent acts under the same rights and confirmations. The MCP design page (docs/technical/interfaces/mcp.md: write tools ask the user's confirmation) and BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md) also apply. Cover:\n- the six model tests of each model (AGENT.md 'Tests');\n- both valid shapes of SkillCall (a new call, an answer to a held task) and every invalid mix (SESkillCallInvalidShape);\n- a PendingSkillCall whose call is an answer, which is refused;\n- the A2aTaskState members and values in TestEnums.\nTest rules (AGENT.md): one Test<Subject> class per file, sentence names, specific pytest.raises, parametrize, no mocks, no __init__.py. The code does not exist yet: write against the pinned names. Prove the files load (TKT-4).\n\nInterface (the tests and the code meet on it): Package erp_devops.models.a2a.tasks. Each exception base is built like SEInvalidAuditEntryException of erp_devops.models.audit.exceptions.\n- erp_devops.models.a2a.tasks.enums.A2aTaskState (StrEnum, @unique): CANCELED='canceled', COMPLETED='completed', FAILED='failed', INPUT_REQUIRED='input-required', REJECTED='rejected'.\n- erp_devops.models.a2a.tasks.skill_call.SkillCall(BaseModel; extra='forbid', frozen=True): what one A2A message asks.\n  Fields:\n    skill: Optional[str] = None (fullmatch r'[a-z][a-z0-9_]*')\n    arguments: Dict[str, JsonValue] = {} (default_factory; None becomes {}; a non-mapping raises SESkillCallInvalidArguments)\n    task_id: Optional[str] = None (stripped token)\n    confirm: Optional[bool] = None (bool only)\n  model_validator(mode='after'): a call has exactly one of two shapes. A new call has skill set and task_id and confirm None. An answer to a held task has task_id and confirm set and skill None. Anything else raises SESkillCallInvalidShape.\n  Property is_answer -> bool: task_id is not None.\n  Exceptions (erp_devops.models.a2a.tasks.exceptions, file exceptions/skill_call_exceptions.py): SEInvalidSkillCallException first, then SESkillCallInvalidArguments, SESkillCallInvalidConfirm, SESkillCallInvalidShape, SESkillCallInvalidSkill, SESkillCallInvalidTaskId.\n- erp_devops.models.a2a.tasks.a2a_task.A2aTask(BaseModel; extra='forbid', frozen=True): the agent's answer to one message.\n  Fields:\n    id: str (stripped token)\n    state: A2aTaskState\n    message: Optional[str] = None (stripped, non-empty when given)\n    result: Optional[JsonValue] = None\n  Exceptions (exceptions/a2a_task_exceptions.py): SEInvalidA2aTaskException first, then SEA2aTaskInvalidId, SEA2aTaskInvalidMessage, SEA2aTaskInvalidResult, SEA2aTaskInvalidState.\n- erp_devops.models.a2a.tasks.pending_skill_call.PendingSkillCall(BaseModel; extra='forbid', frozen=True): a write skill held until its caller confirms it.\n  ClassVar TASK_ID_PATTERN = re.compile(r'[0-9a-f]{32}').\n  Fields:\n    task_id: str (32 lowercase hexadecimal characters)\n    caller: erp_devops.models.assistant.tool_caller.ToolCaller\n    call: SkillCall (must be a new call, never an answer)\n  Exceptions (exceptions/pending_skill_call_exceptions.py): SEInvalidPendingSkillCallException first, then SEPendingSkillCallInvalidCall, SEPendingSkillCallInvalidCaller, SEPendingSkillCallInvalidTaskId.\nToolCaller (K16): erp_devops.models.assistant.tool_caller.ToolCaller(role: str, company_id: Optional[str] = None, user_id: Optional[str] = None), frozen.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the four files, and `uv run --all-packages pytest --collect-only -q backend/devops/tests/models/a2a/tasks` fails only on imports of the pinned modules not written yet.",
    "interface": "Package erp_devops.models.a2a.tasks. Each exception base is built like SEInvalidAuditEntryException of erp_devops.models.audit.exceptions.\n- erp_devops.models.a2a.tasks.enums.A2aTaskState (StrEnum, @unique): CANCELED='canceled', COMPLETED='completed', FAILED='failed', INPUT_REQUIRED='input-required', REJECTED='rejected'.\n- erp_devops.models.a2a.tasks.skill_call.SkillCall(BaseModel; extra='forbid', frozen=True): what one A2A message asks.\n  Fields:\n    skill: Optional[str] = None (fullmatch r'[a-z][a-z0-9_]*')\n    arguments: Dict[str, JsonValue] = {} (default_factory; None becomes {}; a non-mapping raises SESkillCallInvalidArguments)\n    task_id: Optional[str] = None (stripped token)\n    confirm: Optional[bool] = None (bool only)\n  model_validator(mode='after'): a call has exactly one of two shapes. A new call has skill set and task_id and confirm None. An answer to a held task has task_id and confirm set and skill None. Anything else raises SESkillCallInvalidShape.\n  Property is_answer -> bool: task_id is not None.\n  Exceptions (erp_devops.models.a2a.tasks.exceptions, file exceptions/skill_call_exceptions.py): SEInvalidSkillCallException first, then SESkillCallInvalidArguments, SESkillCallInvalidConfirm, SESkillCallInvalidShape, SESkillCallInvalidSkill, SESkillCallInvalidTaskId.\n- erp_devops.models.a2a.tasks.a2a_task.A2aTask(BaseModel; extra='forbid', frozen=True): the agent's answer to one message.\n  Fields:\n    id: str (stripped token)\n    state: A2aTaskState\n    message: Optional[str] = None (stripped, non-empty when given)\n    result: Optional[JsonValue] = None\n  Exceptions (exceptions/a2a_task_exceptions.py): SEInvalidA2aTaskException first, then SEA2aTaskInvalidId, SEA2aTaskInvalidMessage, SEA2aTaskInvalidResult, SEA2aTaskInvalidState.\n- erp_devops.models.a2a.tasks.pending_skill_call.PendingSkillCall(BaseModel; extra='forbid', frozen=True): a write skill held until its caller confirms it.\n  ClassVar TASK_ID_PATTERN = re.compile(r'[0-9a-f]{32}').\n  Fields:\n    task_id: str (32 lowercase hexadecimal characters)\n    caller: erp_devops.models.assistant.tool_caller.ToolCaller\n    call: SkillCall (must be a new call, never an answer)\n  Exceptions (exceptions/pending_skill_call_exceptions.py): SEInvalidPendingSkillCallException first, then SEPendingSkillCallInvalidCall, SEPendingSkillCallInvalidCaller, SEPendingSkillCallInvalidTaskId.\nToolCaller (K16): erp_devops.models.assistant.tool_caller.ToolCaller(role: str, company_id: Optional[str] = None, user_id: Optional[str] = None), frozen.",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "Tests: assistant tool service (rights, confirmation, audit, routes)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/assistant_tool/test_assistant_tool_service.py",
      "backend/devops/tests/service/assistant_tool/conftest.py"
    ],
    "brief": "Write the service tests of the rules every tool follows. BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md) requires every capability within the user's rights. The MCP design page (docs/technical/interfaces/mcp.md) has read tools run directly, write tools ask confirmation, and every call audited with its caller. D411 (docs/specs/06-decisions/technical/d411-mcp-server-and-client.md), D412 (docs/specs/06-decisions/technical/d412-a2a-agents.md: the same tools and rules for every agent) and UC-F25-20 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md) also apply. Cover:\n- ticket acceptance criterion 1: a role not in a rule is refused with SEAssistantToolForbiddenError and audited REFUSED with the caller label;\n- an unknown tool is refused with SEAssistantToolUnknownError and audited with subject 'unknown' when its name is not a tool name;\n- visible() filters by role;\n- needs_confirmation, parametrised over every ToolMethod (criterion 2: GET runs directly, every other method needs the user's confirmation);\n- audit_call writes a TOOL_CALLED entry with subject and caller;\n- check_routes raises SEAssistantToolRouteMissingError for a rule without its route;\n- uncovered() lists the /v1/ routes that are neither tool nor hidden, and ignores the others;\n- create, update, delete and list raise SEOperationNotSupportedError.\nIn conftest.py, build a ToolCatalog in code and a real AuditRepository on a StoreConfig(audit_path=str(tmp_path / 'audit.jsonl')). Read the audit back with AuditRepository.list(AuditQuery()). Test rules (AGENT.md): one Test<Subject> class, sentence names, specific pytest.raises, parametrize, no mocks, no __init__.py. Prove the files load (TKT-4).\n\nInterface (the tests and the code meet on it): erp_devops.service.assistant_tool.assistant_tool_service.AssistantToolService(erp_devops.service.audit.auditing_service.AuditingService[ToolRule, str, NoPayload, NoPayload, ToolCaller]): the rights, confirmations and audit of the MCP tools and A2A skills (BR-F3-34).\n  __init__(self, catalog: ToolCatalog, store: StoreConfig, repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None). The repository defaults to AuditRepository(Path(store.audit_path), logger), as AuditService does. Attributes: catalog, store, audit, logger.\n  Sync public methods:\n    rules() -> List[ToolRule]: every rule of the catalogue, in its order.\n    visible(caller: ToolCaller) -> List[ToolRule]: the rules whose roles hold caller.role, in catalogue order.\n    needs_confirmation(rule: ToolRule) -> bool: False for ToolMethod.GET, True for POST, PUT, PATCH and DELETE (match/case).\n    check_routes(routes: Set[Tuple[ToolMethod, str]]) -> None: raises SEAssistantToolRouteMissingError when a rule's (method, path) is not in routes.\n    uncovered(routes: Set[Tuple[ToolMethod, str]]) -> List[str]: the sorted 'METHOD /path' of the routes whose path starts with '/v1/' and that are neither a rule's route nor in catalog.hidden.\n  Async public methods:\n    get(key: str) -> Optional[ToolRule]: the rule of that name, or None.\n    create(payload: NoPayload), update(key: str, change: NoPayload), delete(key: str), list(query: ToolCaller): each raises self._unsupported('<operation>'), an erp_devops SEOperationNotSupportedError.\n    authorise(caller: ToolCaller, name: str) -> ToolRule: for an unknown name, audits TOOL_CALLED REFUSED then raises SEAssistantToolUnknownError. When caller.role is not in rule.roles, audits TOOL_CALLED REFUSED then raises SEAssistantToolForbiddenError. Otherwise returns the rule and audits nothing.\n    audit_call(caller: ToolCaller, name: str, decision: AuditDecision) -> AuditEntry: records AuditKind.TOOL_CALLED through self._record(..., subject=<subject>, caller=caller.audit_label). The subject is the name when it fullmatches ToolRule.NAME_PATTERN and is at most ToolRule.NAME_MAX long, else 'unknown'.\n  Exceptions (erp_devops.service.assistant_tool.exceptions, file exceptions/assistant_tool_errors.py): SEAssistantToolError(Exception) is the base, then SEAssistantToolForbiddenError, SEAssistantToolRouteMissingError and SEAssistantToolUnknownError, each a subclass of SEAssistantToolError. The messages never quote the caller's company or user.\nUses:\n- ToolCatalog, ToolRule, ToolCaller and ToolMethod of erp_devops.models.assistant (K16);\n- AuditKind.TOOL_CALLED and AuditEntry.caller (K14), and AuditingService._record(..., caller=...) (K15);\n- erp_devops.models.store.store_config.StoreConfig(audit_path: str);\n- erp_devops.models.audit.enums.AuditDecision, erp_devops.models.base.no_payload.NoPayload, erp_devops.storage.audit.audit_repository.AuditRepository and erp_devops.models.audit.audit_query.AuditQuery.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the two files, and `uv run --all-packages pytest --collect-only -q backend/devops/tests/service/assistant_tool` fails only on imports of the pinned modules not written yet.",
    "interface": "erp_devops.service.assistant_tool.assistant_tool_service.AssistantToolService(erp_devops.service.audit.auditing_service.AuditingService[ToolRule, str, NoPayload, NoPayload, ToolCaller]): the rights, confirmations and audit of the MCP tools and A2A skills (BR-F3-34).\n  __init__(self, catalog: ToolCatalog, store: StoreConfig, repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None). The repository defaults to AuditRepository(Path(store.audit_path), logger), as AuditService does. Attributes: catalog, store, audit, logger.\n  Sync public methods:\n    rules() -> List[ToolRule]: every rule of the catalogue, in its order.\n    visible(caller: ToolCaller) -> List[ToolRule]: the rules whose roles hold caller.role, in catalogue order.\n    needs_confirmation(rule: ToolRule) -> bool: False for ToolMethod.GET, True for POST, PUT, PATCH and DELETE (match/case).\n    check_routes(routes: Set[Tuple[ToolMethod, str]]) -> None: raises SEAssistantToolRouteMissingError when a rule's (method, path) is not in routes.\n    uncovered(routes: Set[Tuple[ToolMethod, str]]) -> List[str]: the sorted 'METHOD /path' of the routes whose path starts with '/v1/' and that are neither a rule's route nor in catalog.hidden.\n  Async public methods:\n    get(key: str) -> Optional[ToolRule]: the rule of that name, or None.\n    create(payload: NoPayload), update(key: str, change: NoPayload), delete(key: str), list(query: ToolCaller): each raises self._unsupported('<operation>'), an erp_devops SEOperationNotSupportedError.\n    authorise(caller: ToolCaller, name: str) -> ToolRule: for an unknown name, audits TOOL_CALLED REFUSED then raises SEAssistantToolUnknownError. When caller.role is not in rule.roles, audits TOOL_CALLED REFUSED then raises SEAssistantToolForbiddenError. Otherwise returns the rule and audits nothing.\n    audit_call(caller: ToolCaller, name: str, decision: AuditDecision) -> AuditEntry: records AuditKind.TOOL_CALLED through self._record(..., subject=<subject>, caller=caller.audit_label). The subject is the name when it fullmatches ToolRule.NAME_PATTERN and is at most ToolRule.NAME_MAX long, else 'unknown'.\n  Exceptions (erp_devops.service.assistant_tool.exceptions, file exceptions/assistant_tool_errors.py): SEAssistantToolError(Exception) is the base, then SEAssistantToolForbiddenError, SEAssistantToolRouteMissingError and SEAssistantToolUnknownError, each a subclass of SEAssistantToolError. The messages never quote the caller's company or user.\nUses:\n- ToolCatalog, ToolRule, ToolCaller and ToolMethod of erp_devops.models.assistant (K16);\n- AuditKind.TOOL_CALLED and AuditEntry.caller (K14), and AuditingService._record(..., caller=...) (K15);\n- erp_devops.models.store.store_config.StoreConfig(audit_path: str);\n- erp_devops.models.audit.enums.AuditDecision, erp_devops.models.base.no_payload.NoPayload, erp_devops.storage.audit.audit_repository.AuditRepository and erp_devops.models.audit.audit_query.AuditQuery.",
    "wave": 1
  },
  {
    "id": "K07",
    "title": "Tests: A2A task repository (held write skills, in memory)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/storage/a2a_task/test_a2a_task_repository.py"
    ],
    "brief": "Write the storage tests of the A2A write skills held until their caller confirms them. D412 (docs/specs/06-decisions/technical/d412-a2a-agents.md) and the A2A design page (docs/technical/interfaces/a2a.md) say confirmations apply to every agent. The MCP design page (docs/technical/interfaces/mcp.md) has write tools ask confirmation. Cover:\n- create then read;\n- a second create with the same task id raises SEA2aTaskStorageDuplicateError;\n- read of an unknown key returns None;\n- delete removes the record, and deleting an unknown key does nothing;\n- update and list raise SEOperationNotSupportedError.\nBuild the PendingSkillCall and ToolCaller in the test. Test rules (AGENT.md): one Test<Subject> class, sentence names, specific pytest.raises, no mocks, no __init__.py. Prove the file loads (TKT-4).\n\nInterface (the tests and the code meet on it): erp_devops.storage.a2a_task.a2a_task_repository.A2aTaskRepository(erp_devops.entities.base_repository.BaseRepository[PendingSkillCall, str, PendingSkillCall, NoPayload, NoPayload]): keeps the held write skills in memory, by task id.\n  __init__(self, logger: Optional[Logger] = None). Attributes: records (Dict[str, PendingSkillCall]) and logger.\n  async create(payload: PendingSkillCall) -> PendingSkillCall: stores it under payload.task_id. A task id already held raises SEA2aTaskStorageDuplicateError.\n  async read(key: str) -> Optional[PendingSkillCall].\n  async delete(key: str) -> None: removes the record. An unknown key does nothing.\n  async update(key: str, change: NoPayload) and async list(query: NoPayload): raise self._unsupported('update') and self._unsupported('list') (SEOperationNotSupportedError).\n  Exceptions (erp_devops.storage.a2a_task.exceptions, file exceptions/a2a_task_storage_errors.py): SEA2aTaskStorageError(Exception) base, then SEA2aTaskStorageDuplicateError.\nModels: erp_devops.models.a2a.tasks.pending_skill_call.PendingSkillCall(task_id: str of 32 lowercase hex, caller: ToolCaller, call: SkillCall) (K18). erp_devops.models.assistant.tool_caller.ToolCaller(role, company_id=None, user_id=None) (K16). erp_devops.models.a2a.tasks.skill_call.SkillCall(skill=..., arguments={...}) (K18). erp_devops.models.base.no_payload.NoPayload.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the file, and `uv run --all-packages pytest --collect-only -q backend/devops/tests/storage/a2a_task` fails only on imports of the pinned modules not written yet.",
    "interface": "erp_devops.storage.a2a_task.a2a_task_repository.A2aTaskRepository(erp_devops.entities.base_repository.BaseRepository[PendingSkillCall, str, PendingSkillCall, NoPayload, NoPayload]): keeps the held write skills in memory, by task id.\n  __init__(self, logger: Optional[Logger] = None). Attributes: records (Dict[str, PendingSkillCall]) and logger.\n  async create(payload: PendingSkillCall) -> PendingSkillCall: stores it under payload.task_id. A task id already held raises SEA2aTaskStorageDuplicateError.\n  async read(key: str) -> Optional[PendingSkillCall].\n  async delete(key: str) -> None: removes the record. An unknown key does nothing.\n  async update(key: str, change: NoPayload) and async list(query: NoPayload): raise self._unsupported('update') and self._unsupported('list') (SEOperationNotSupportedError).\n  Exceptions (erp_devops.storage.a2a_task.exceptions, file exceptions/a2a_task_storage_errors.py): SEA2aTaskStorageError(Exception) base, then SEA2aTaskStorageDuplicateError.\nModels: erp_devops.models.a2a.tasks.pending_skill_call.PendingSkillCall(task_id: str of 32 lowercase hex, caller: ToolCaller, call: SkillCall) (K18). erp_devops.models.assistant.tool_caller.ToolCaller(role, company_id=None, user_id=None) (K16). erp_devops.models.a2a.tasks.skill_call.SkillCall(skill=..., arguments={...}) (K18). erp_devops.models.base.no_payload.NoPayload.",
    "wave": 1
  },
  {
    "id": "K08",
    "title": "Tests: A2A task service (hold and take a write skill)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/a2a_task/test_a2a_task_service.py"
    ],
    "brief": "Write the service tests of the A2A confirmations. D412 (docs/specs/06-decisions/technical/d412-a2a-agents.md: the same tools and rules for every agent) and the A2A design page (docs/technical/interfaces/a2a.md) apply: tasks run with the caller's rights, and no agent acts across companies. The MCP design page (docs/technical/interfaces/mcp.md) has write tools ask the user's confirmation, and BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md) also applies. Cover:\n- hold returns an INPUT_REQUIRED task with a 32-hex id and a message naming the skill;\n- get returns that task;\n- take by the same caller returns the call and forgets it, so a second take raises SEA2aTaskNotFoundError;\n- take by another caller (another role, company or user) raises SEA2aTaskNotFoundError with the same message as an unknown id, and the task stays held for its own caller;\n- create and delete work through the repository;\n- update and list raise SEOperationNotSupportedError.\nUse the real A2aTaskRepository. Test rules (AGENT.md): one Test<Subject> class, sentence names, specific pytest.raises, parametrize the other callers, no mocks, no __init__.py. Prove the file loads (TKT-4).\n\nInterface (the tests and the code meet on it): erp_devops.service.a2a_task.a2a_task_service.A2aTaskService(erp_devops.entities.base_service.BaseService[A2aTask, str, PendingSkillCall, NoPayload, NoPayload]): holds a write skill until the same caller confirms it (D412, BR-F3-34).\n  __init__(self, repository: Optional[A2aTaskRepository] = None, logger: Optional[Logger] = None). The repository defaults to A2aTaskRepository(logger).\n  Async public methods:\n    get(key: str) -> Optional[A2aTask]: the INPUT_REQUIRED A2aTask of a held task, else None.\n    create(payload: PendingSkillCall) -> A2aTask: stores it and returns its INPUT_REQUIRED task.\n    update(key: str, change: NoPayload) and list(query: NoPayload): raise self._unsupported(...) (SEOperationNotSupportedError).\n    delete(key: str) -> None: forgets a held task.\n    hold(caller: ToolCaller, call: SkillCall) -> A2aTask: stores PendingSkillCall(task_id=uuid4().hex, caller=caller, call=call) and returns A2aTask(id=task_id, state=A2aTaskState.INPUT_REQUIRED, message=<one sentence asking to confirm the skill, naming it>).\n    take(caller: ToolCaller, task_id: str) -> SkillCall: returns the held call and forgets it. An unknown task, or one held for another caller (role, company_id or user_id differ), raises SEA2aTaskNotFoundError with the same message, and another caller's task stays held.\n  Exceptions (erp_devops.service.a2a_task.exceptions, file exceptions/a2a_task_errors.py): SEA2aTaskError(Exception) base, then SEA2aTaskNotFoundError.\nUses: A2aTaskRepository (K20), A2aTask, A2aTaskState, SkillCall and PendingSkillCall of erp_devops.models.a2a.tasks (K18), and ToolCaller (K16).",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the file, and `uv run --all-packages pytest --collect-only -q backend/devops/tests/service/a2a_task` fails only on imports of the pinned modules not written yet.",
    "interface": "erp_devops.service.a2a_task.a2a_task_service.A2aTaskService(erp_devops.entities.base_service.BaseService[A2aTask, str, PendingSkillCall, NoPayload, NoPayload]): holds a write skill until the same caller confirms it (D412, BR-F3-34).\n  __init__(self, repository: Optional[A2aTaskRepository] = None, logger: Optional[Logger] = None). The repository defaults to A2aTaskRepository(logger).\n  Async public methods:\n    get(key: str) -> Optional[A2aTask]: the INPUT_REQUIRED A2aTask of a held task, else None.\n    create(payload: PendingSkillCall) -> A2aTask: stores it and returns its INPUT_REQUIRED task.\n    update(key: str, change: NoPayload) and list(query: NoPayload): raise self._unsupported(...) (SEOperationNotSupportedError).\n    delete(key: str) -> None: forgets a held task.\n    hold(caller: ToolCaller, call: SkillCall) -> A2aTask: stores PendingSkillCall(task_id=uuid4().hex, caller=caller, call=call) and returns A2aTask(id=task_id, state=A2aTaskState.INPUT_REQUIRED, message=<one sentence asking to confirm the skill, naming it>).\n    take(caller: ToolCaller, task_id: str) -> SkillCall: returns the held call and forgets it. An unknown task, or one held for another caller (role, company_id or user_id differ), raises SEA2aTaskNotFoundError with the same message, and another caller's task stays held.\n  Exceptions (erp_devops.service.a2a_task.exceptions, file exceptions/a2a_task_errors.py): SEA2aTaskError(Exception) base, then SEA2aTaskNotFoundError.\nUses: A2aTaskRepository (K20), A2aTask, A2aTaskState, SkillCall and PendingSkillCall of erp_devops.models.a2a.tasks (K18), and ToolCaller (K16).",
    "wave": 1
  },
  {
    "id": "K09",
    "title": "Tests: route dispatcher, tool schema builder and their test support",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/api/tools/test_route_dispatcher.py",
      "backend/devops/tests/api/tools/test_tool_schema_builder.py",
      "backend/devops/tests/support/tool_app/stand_in_tool_app.py",
      "backend/devops/tests/support/live/live_app_server.py"
    ],
    "brief": "Write the API tests of how a tool is built from the service's OpenAPI document and how it calls its route with the caller's rights. The MCP design page (docs/technical/interfaces/mcp.md) has tools generated from each service's OpenAPI and filtered by the user's company and rights. D411 (docs/specs/06-decisions/technical/d411-mcp-server-and-client.md), BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md) and the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md) also apply. Also write the two test helpers of the interface, which other test tasks of this ticket import:\n- StandInToolApp, a real FastAPI app with real routes;\n- LiveAppServer, a real uvicorn server in a thread.\nEach helper is one class in its own file, with no nested functions and no start, stop or run method. Cover for ToolSchemaBuilder:\n- routes() of the stand-in app;\n- the input schema of a path parameter, a query parameter and a JSON body with a $ref rewritten to $defs;\n- a rule without its route raises SEAssistantToolRouteMissingError.\nCover for RouteDispatcher:\n- a GET of the caller's company answers 200 with the JSON body, and of another company 404 (ticket acceptance criterion 4 at this level);\n- a POST sends arguments['body'] as JSON (201, StandInToolApp.created grows);\n- a DELETE answers 204 with None;\n- the forwarded headers reach the route;\n- a missing path argument answers 422 without calling the route;\n- dispatch before attach answers 503.\nTest rules (AGENT.md): one Test<Subject> class per test file, sentence names, no mocks, no __init__.py. Prove the files load (TKT-4).\n\nInterface (the tests and the code meet on it): erp_devops.api.tools.tool_schema_builder.ToolSchemaBuilder: the input schemas of the tools, from the application's OpenAPI document.\n  __init__(self, openapi: Dict[str, JsonValue], logger: Optional[Logger] = None).\n  routes() -> Set[Tuple[ToolMethod, str]]: every (method, path) of openapi['paths'] whose method is a ToolMethod (the document's lower-case keys, upper-cased).\n  input_schema(rule: ToolRule) -> Dict[str, JsonValue]: returns {'type': 'object', 'properties': {...}, 'required': [...], 'additionalProperties': False}. The properties are:\n    - one per path parameter (required), with its schema;\n    - one per query parameter (required as the document says), with its schema;\n    - when the operation has an application/json requestBody, a 'body' property with that schema (required when the body is).\n  Every '#/components/schemas/X' $ref is rewritten to '#/$defs/X', and the components it references are copied under '$defs', transitively. A rule whose route is not in the document raises erp_devops.service.assistant_tool.exceptions.SEAssistantToolRouteMissingError.\nerp_devops.api.tools.route_dispatcher.RouteDispatcher: calls a tool's route in-process with the caller's headers, so that the route applies its own rights and company checks.\n  BASE_URL: ClassVar[str] = 'http://devops.internal'.\n  __init__(self, logger: Optional[Logger] = None). Attribute: application (Optional[ASGIApp]) = None.\n  attach(application: ASGIApp) -> None.\n  async dispatch(rule: ToolRule, caller: ToolCaller, arguments: Dict[str, JsonValue]) -> Tuple[int, JsonValue]:\n    - fills the {name} placeholders of rule.path from arguments, URL-quoted;\n    - sends the other arguments except 'body' as the query string, repeating lists;\n    - for POST, PUT and PATCH, sends arguments['body'] as JSON;\n    - sends caller.forwarded_headers() as the headers;\n    - uses httpx.AsyncClient(transport=httpx.ASGITransport(app=application), base_url=BASE_URL), and runs no lifespan.\n  It returns the HTTP status and the parsed JSON body: None for an empty body, the text for a body that is not JSON. A missing path argument answers (422, {'detail': \"Missing argument: '<name>'.\"}) without calling the route. Before attach, it answers (503, {'detail': 'The application is not attached yet.'}) and logs an ERROR.\nTest support, written by K09 and imported by K10, K11 and K13:\n  tests.support.tool_app.stand_in_tool_app.StandInToolApp: __init__(self) builds its attributes:\n    application: a FastAPI whose endpoints are methods of the class (no nested functions), each route tagged 'Things':\n      - GET /v1/things: the things of the X-Company-Id company;\n      - GET /v1/things/{number}: one thing, 404 for another company's or an unknown number;\n      - POST /v1/things: body {'title': str}, answers 201 and appends the body to `created`;\n      - DELETE /v1/things/{number}: answers 204 and appends the number to `deleted`;\n      - GET /v1/health: to be hidden.\n    created: List[Dict[str, JsonValue]] and deleted: List[int].\n    Things 1 (company 'C-acme') and 2 (company 'C-other') are seeded.\n  catalog() -> ToolCatalog, with hidden ['GET /v1/health'] and these rules:\n    - list_things: GET /v1/things, roles owner and administrator;\n    - thing_status: GET /v1/things/{number}, roles owner and administrator;\n    - create_thing: POST /v1/things, role owner;\n    - delete_thing: DELETE /v1/things/{number}, role maintainer.\n  tests.support.live.live_app_server.LiveAppServer: __init__(self, application: ASGIApp). A context manager: __enter__ returns self once uvicorn serves the application on 127.0.0.1 and a free port, in a background thread with the lifespan on; __exit__ makes it exit and joins the thread. Attribute url: str, e.g. 'http://127.0.0.1:54321'. It has no start, stop or run method (AGENT.md lifecycle rule).\nModels: ToolRule, ToolCatalog, ToolCaller and ToolMethod of erp_devops.models.assistant (K16).",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the four files, and `uv run --all-packages pytest --collect-only -q backend/devops/tests/api/tools` fails only on imports of the pinned modules not written yet.",
    "interface": "erp_devops.api.tools.tool_schema_builder.ToolSchemaBuilder: the input schemas of the tools, from the application's OpenAPI document.\n  __init__(self, openapi: Dict[str, JsonValue], logger: Optional[Logger] = None).\n  routes() -> Set[Tuple[ToolMethod, str]]: every (method, path) of openapi['paths'] whose method is a ToolMethod (the document's lower-case keys, upper-cased).\n  input_schema(rule: ToolRule) -> Dict[str, JsonValue]: returns {'type': 'object', 'properties': {...}, 'required': [...], 'additionalProperties': False}. The properties are:\n    - one per path parameter (required), with its schema;\n    - one per query parameter (required as the document says), with its schema;\n    - when the operation has an application/json requestBody, a 'body' property with that schema (required when the body is).\n  Every '#/components/schemas/X' $ref is rewritten to '#/$defs/X', and the components it references are copied under '$defs', transitively. A rule whose route is not in the document raises erp_devops.service.assistant_tool.exceptions.SEAssistantToolRouteMissingError.\nerp_devops.api.tools.route_dispatcher.RouteDispatcher: calls a tool's route in-process with the caller's headers, so that the route applies its own rights and company checks.\n  BASE_URL: ClassVar[str] = 'http://devops.internal'.\n  __init__(self, logger: Optional[Logger] = None). Attribute: application (Optional[ASGIApp]) = None.\n  attach(application: ASGIApp) -> None.\n  async dispatch(rule: ToolRule, caller: ToolCaller, arguments: Dict[str, JsonValue]) -> Tuple[int, JsonValue]:\n    - fills the {name} placeholders of rule.path from arguments, URL-quoted;\n    - sends the other arguments except 'body' as the query string, repeating lists;\n    - for POST, PUT and PATCH, sends arguments['body'] as JSON;\n    - sends caller.forwarded_headers() as the headers;\n    - uses httpx.AsyncClient(transport=httpx.ASGITransport(app=application), base_url=BASE_URL), and runs no lifespan.\n  It returns the HTTP status and the parsed JSON body: None for an empty body, the text for a body that is not JSON. A missing path argument answers (422, {'detail': \"Missing argument: '<name>'.\"}) without calling the route. Before attach, it answers (503, {'detail': 'The application is not attached yet.'}) and logs an ERROR.\nTest support, written by K09 and imported by K10, K11 and K13:\n  tests.support.tool_app.stand_in_tool_app.StandInToolApp: __init__(self) builds its attributes:\n    application: a FastAPI whose endpoints are methods of the class (no nested functions), each route tagged 'Things':\n      - GET /v1/things: the things of the X-Company-Id company;\n      - GET /v1/things/{number}: one thing, 404 for another company's or an unknown number;\n      - POST /v1/things: body {'title': str}, answers 201 and appends the body to `created`;\n      - DELETE /v1/things/{number}: answers 204 and appends the number to `deleted`;\n      - GET /v1/health: to be hidden.\n    created: List[Dict[str, JsonValue]] and deleted: List[int].\n    Things 1 (company 'C-acme') and 2 (company 'C-other') are seeded.\n  catalog() -> ToolCatalog, with hidden ['GET /v1/health'] and these rules:\n    - list_things: GET /v1/things, roles owner and administrator;\n    - thing_status: GET /v1/things/{number}, roles owner and administrator;\n    - create_thing: POST /v1/things, role owner;\n    - delete_thing: DELETE /v1/things/{number}, role maintainer.\n  tests.support.live.live_app_server.LiveAppServer: __init__(self, application: ASGIApp). A context manager: __enter__ returns self once uvicorn serves the application on 127.0.0.1 and a free port, in a background thread with the lifespan on; __exit__ makes it exit and joins the thread. Attribute url: str, e.g. 'http://127.0.0.1:54321'. It has no start, stop or run method (AGENT.md lifecycle rule).\nModels: ToolRule, ToolCatalog, ToolCaller and ToolMethod of erp_devops.models.assistant (K16).",
    "wave": 1
  },
  {
    "id": "K10",
    "title": "Tests: MCP server base and the assistant MCP server (rights, confirmation, audit)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/api/mcp/test_mcp_server.py",
      "backend/devops/tests/api/mcp/assistant_mcp_server/conftest.py",
      "backend/devops/tests/api/mcp/assistant_mcp_server/helpers.py",
      "backend/devops/tests/api/mcp/assistant_mcp_server/test_tool_listing.py",
      "backend/devops/tests/api/mcp/assistant_mcp_server/test_tool_rights.py",
      "backend/devops/tests/api/mcp/assistant_mcp_server/test_tool_confirmation.py"
    ],
    "brief": "Write the MCP tests of the tools the AI assistant calls. Specs:\n- BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md);\n- UC-F25-20 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md: own company, another company's refused);\n- D411 (docs/specs/06-decisions/technical/d411-mcp-server-and-client.md);\n- the MCP design page (docs/technical/interfaces/mcp.md: read tools run directly, write tools ask the user's confirmation through MCP elicitation, every call audited with its caller);\n- the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md, 'MCP tools').\nUse the real MCP client of the SDK (mcp.client.streamable_http.streamablehttp_client and mcp.ClientSession, with an elicitation_callback that accepts with confirm true, accepts with confirm false, declines or cancels) against a LiveAppServer. The server serves StandInToolApp's application with an AssistantMcpServer mounted at '/assistant/mcp', its lifespan entered, use_schemas(ToolSchemaBuilder(app.openapi())), and the dispatcher attached. The audit goes to a real AuditRepository under tmp_path. In helpers.py, put the functions several classes share; in conftest.py, the fixtures.\n- test_mcp_server.py: CopyMcpServer and AssistantMcpServer are McpServer subclasses, and McpServer is abstract.\n- test_tool_listing.py: an owner lists list_things, thing_status and create_thing, not delete_thing. A caller without a role lists nothing. Each tool has the generated input schema and readOnlyHint true only for GET.\n- test_tool_rights.py (ticket acceptance criteria 1, 3 and 4 at this level):\n  - an owner calling delete_thing gets an error result (isError), the route is not called, and a REFUSED TOOL_CALLED entry with the caller label is audited;\n  - an unknown tool is refused;\n  - no role header is refused;\n  - thing_status for the caller's company returns the thing and is audited ALLOWED;\n  - for another company's thing it is refused.\n- test_tool_confirmation.py (criterion 2):\n  - create_thing runs only after an accepted confirmation;\n  - decline, cancel, confirm false and a client without the elicitation capability each leave StandInToolApp.created empty and audit REFUSED;\n  - a read tool asks no confirmation.\nTest rules (AGENT.md): one Test<Subject> class per file, sentence names, no mocks, no __init__.py; async tests need no marker. Prove the files load (TKT-4).\n\nInterface (the tests and the code meet on it): erp_devops.api.mcp.mcp_server.McpServer(ABC): the base of the service's MCP servers, which share asgi_app, lifespan and call_tool.\n  abstract asgi_app() -> ASGIApp\n  abstract lifespan() -> AbstractAsyncContextManager[None]\n  abstract async call_tool(name: str, arguments: Dict[str, JsonValue]) -> Sequence[mcp.types.ContentBlock]\nerp_devops.api.mcp.copy_mcp_server.CopyMcpServer(McpServer): its behaviour is unchanged; it is now a subclass.\nerp_devops.api.mcp.assistant_mcp_server.AssistantMcpServer(McpServer): every F25 action as an MCP tool, within the caller's roles (BR-F3-34, D411).\n  NAME: ClassVar[str] = 'simpleerp-devops'.\n  CONFIRM_SCHEMA: ClassVar[Dict[str, JsonValue]] = {'type': 'object', 'properties': {'confirm': {'type': 'boolean', 'title': 'Confirm'}}, 'required': ['confirm']}.\n  __init__(self, tools: AssistantToolService, dispatcher: RouteDispatcher, logger: Optional[Logger] = None). Attributes:\n    tools, dispatcher and logger;\n    schemas (Optional[ToolSchemaBuilder]) = None;\n    server: an mcp.server.lowlevel.Server;\n    session_manager: an mcp.server.streamable_http_manager.StreamableHTTPSessionManager(app=server, stateless=False), stateful so that elicitation reaches the client.\n  use_schemas(schemas: ToolSchemaBuilder) -> None.\n  asgi_app() -> ASGIApp: the streamable HTTP endpoint (self.handle), mounted by the application at '/assistant/mcp'. Clients post to '/assistant/mcp/'.\n  lifespan() -> AbstractAsyncContextManager[None]: session_manager.run().\n  async list_tools() -> List[mcp.types.Tool]: the caller is ToolCaller.from_headers(<headers of the HTTP request of the MCP call>). With no role, or a blank one, it lists nothing. Otherwise it lists one Tool per tools.visible(caller): name=rule.name, description=rule.description, inputSchema=schemas.input_schema(rule), annotations=ToolAnnotations(readOnlyHint=(method is GET), destructiveHint=(method is DELETE)). Before use_schemas it lists nothing and logs a WARNING.\n  async call_tool(name: str, arguments: Dict[str, JsonValue]) -> Sequence[ContentBlock]:\n    1. It reads the caller from the headers. SEInvalidToolCallerException becomes ToolError('Refused: ...').\n    2. rule = await tools.authorise(caller, name). SEAssistantToolError becomes ToolError('Refused: ...').\n    3. When tools.needs_confirmation(rule), it asks the user through MCP elicitation, with CONFIRM_SCHEMA and a message naming the tool and its arguments. Only action 'accept' with confirm true goes on. A decline, a cancel, confirm false, or a client without the elicitation capability audits TOOL_CALLED REFUSED (tools.audit_call) and raises ToolError('Not confirmed: ...'), and the route is never called.\n    4. status, body = await dispatcher.dispatch(rule, caller, arguments). A status of 400 or more audits REFUSED and raises ToolError('Refused: the service answered <status>.' plus the problem's detail when there is one). Otherwise it audits ALLOWED and returns [TextContent(type='text', text=json.dumps(body))].\n    Every refusal is a tool error result (isError true), never an HTTP error.\n  async handle(scope: Scope, receive: Receive, send: Send) -> None: hands the request to session_manager.handle_request.\nCallers identify themselves with the ToolCaller headers X-SimpleERP-Role, X-Company-Id and X-User-Id, and the dispatcher forwards them to the route.\nUses:\n- AssistantToolService and its exceptions (K19);\n- RouteDispatcher and ToolSchemaBuilder (K22);\n- the test support of K09: tests.support.tool_app.stand_in_tool_app.StandInToolApp (attributes application, created, deleted; catalog() with list_things, thing_status, create_thing, delete_thing, hidden 'GET /v1/health'; things 1 of 'C-acme' and 2 of 'C-other') and tests.support.live.live_app_server.LiveAppServer(application), a context manager with url.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the six files, and `uv run --all-packages pytest --collect-only -q backend/devops/tests/api/mcp` fails only on imports of the pinned modules not written yet.",
    "interface": "erp_devops.api.mcp.mcp_server.McpServer(ABC): the base of the service's MCP servers, which share asgi_app, lifespan and call_tool.\n  abstract asgi_app() -> ASGIApp\n  abstract lifespan() -> AbstractAsyncContextManager[None]\n  abstract async call_tool(name: str, arguments: Dict[str, JsonValue]) -> Sequence[mcp.types.ContentBlock]\nerp_devops.api.mcp.copy_mcp_server.CopyMcpServer(McpServer): its behaviour is unchanged; it is now a subclass.\nerp_devops.api.mcp.assistant_mcp_server.AssistantMcpServer(McpServer): every F25 action as an MCP tool, within the caller's roles (BR-F3-34, D411).\n  NAME: ClassVar[str] = 'simpleerp-devops'.\n  CONFIRM_SCHEMA: ClassVar[Dict[str, JsonValue]] = {'type': 'object', 'properties': {'confirm': {'type': 'boolean', 'title': 'Confirm'}}, 'required': ['confirm']}.\n  __init__(self, tools: AssistantToolService, dispatcher: RouteDispatcher, logger: Optional[Logger] = None). Attributes:\n    tools, dispatcher and logger;\n    schemas (Optional[ToolSchemaBuilder]) = None;\n    server: an mcp.server.lowlevel.Server;\n    session_manager: an mcp.server.streamable_http_manager.StreamableHTTPSessionManager(app=server, stateless=False), stateful so that elicitation reaches the client.\n  use_schemas(schemas: ToolSchemaBuilder) -> None.\n  asgi_app() -> ASGIApp: the streamable HTTP endpoint (self.handle), mounted by the application at '/assistant/mcp'. Clients post to '/assistant/mcp/'.\n  lifespan() -> AbstractAsyncContextManager[None]: session_manager.run().\n  async list_tools() -> List[mcp.types.Tool]: the caller is ToolCaller.from_headers(<headers of the HTTP request of the MCP call>). With no role, or a blank one, it lists nothing. Otherwise it lists one Tool per tools.visible(caller): name=rule.name, description=rule.description, inputSchema=schemas.input_schema(rule), annotations=ToolAnnotations(readOnlyHint=(method is GET), destructiveHint=(method is DELETE)). Before use_schemas it lists nothing and logs a WARNING.\n  async call_tool(name: str, arguments: Dict[str, JsonValue]) -> Sequence[ContentBlock]:\n    1. It reads the caller from the headers. SEInvalidToolCallerException becomes ToolError('Refused: ...').\n    2. rule = await tools.authorise(caller, name). SEAssistantToolError becomes ToolError('Refused: ...').\n    3. When tools.needs_confirmation(rule), it asks the user through MCP elicitation, with CONFIRM_SCHEMA and a message naming the tool and its arguments. Only action 'accept' with confirm true goes on. A decline, a cancel, confirm false, or a client without the elicitation capability audits TOOL_CALLED REFUSED (tools.audit_call) and raises ToolError('Not confirmed: ...'), and the route is never called.\n    4. status, body = await dispatcher.dispatch(rule, caller, arguments). A status of 400 or more audits REFUSED and raises ToolError('Refused: the service answered <status>.' plus the problem's detail when there is one). Otherwise it audits ALLOWED and returns [TextContent(type='text', text=json.dumps(body))].\n    Every refusal is a tool error result (isError true), never an HTTP error.\n  async handle(scope: Scope, receive: Receive, send: Send) -> None: hands the request to session_manager.handle_request.\nCallers identify themselves with the ToolCaller headers X-SimpleERP-Role, X-Company-Id and X-User-Id, and the dispatcher forwards them to the route.\nUses:\n- AssistantToolService and its exceptions (K19);\n- RouteDispatcher and ToolSchemaBuilder (K22);\n- the test support of K09: tests.support.tool_app.stand_in_tool_app.StandInToolApp (attributes application, created, deleted; catalog() with list_things, thing_status, create_thing, delete_thing, hidden 'GET /v1/health'; things 1 of 'C-acme' and 2 of 'C-other') and tests.support.live.live_app_server.LiveAppServer(application), a context manager with url.",
    "wave": 1
  },
  {
    "id": "K11",
    "title": "Tests: A2A router (agent card, message/send, confirmation)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/api/a2a/a2a_router/conftest.py",
      "backend/devops/tests/api/a2a/a2a_router/test_agent_card.py",
      "backend/devops/tests/api/a2a/a2a_router/test_message_send.py",
      "backend/devops/tests/api/a2a/a2a_router/test_confirmation.py"
    ],
    "brief": "Write the HTTP tests of the DevOps agents as A2A agents of the hosted edition. D412 (docs/specs/06-decisions/technical/d412-a2a-agents.md) asks for agent cards with skills and the same tools and rules for every agent. The A2A design page (docs/technical/interfaces/a2a.md) has tasks run with the caller's rights, and no agent acts across companies. The integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md, 'A2A skills'), BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md) and the MCP design page (docs/technical/interfaces/mcp.md: write tools ask confirmation, every call audited) also apply. Use FastAPI's TestClient on StandInToolApp's application with A2aRouter(...).router included and the dispatcher attached to that application. The services are real, with the audit under tmp_path; fixtures go in conftest.py. Cover:\n- test_agent_card.py: the card lists one skill per catalogue rule, with camelCase keys and url ending in '/a2a'. The two routes are absent from the OpenAPI document.\n- test_message_send.py (ticket acceptance criterion 7):\n  - a read skill of the caller's company COMPLETES with the result as a data artifact;\n  - another company's thing FAILS;\n  - a role without the skill, an unknown skill and no role header are REJECTED;\n  - each refusal and each call is audited with the caller label;\n  - JSON-RPC errors -32600, -32601 and -32602 come back with HTTP 200.\n- test_confirmation.py:\n  - a write skill answers INPUT_REQUIRED and calls no route;\n  - the same caller confirming with the task id COMPLETES it and calls the route once;\n  - confirm false CANCELS it;\n  - another caller's answer, or an unknown task id, is REJECTED and leaves the task held.\nTest rules (AGENT.md): one Test<Subject> class per file, sentence names, no mocks, no __init__.py. Prove the files load (TKT-4).\n\nInterface (the tests and the code meet on it): erp_devops.api.a2a.a2a_router.A2aRouter: the DevOps agents as A2A agents of the hosted edition (D412), on the same tools and rules as MCP.\n  ClassVars: AGENT_NAME = 'SimpleERP DevOps agents', AGENT_DESCRIPTION (str), AGENT_VERSION = '0.1.0', CARD_PATH = '/.well-known/agent-card.json', RPC_PATH = '/a2a'.\n  __init__(self, tools: AssistantToolService, tasks: A2aTaskService, dispatcher: RouteDispatcher, logger: Optional[Logger] = None). Attribute router: an APIRouter whose two routes have include_in_schema=False and tags ['A2A'].\n  GET /.well-known/agent-card.json: answers 200 with AgentCard.model_dump(by_alias=True, mode='json'). Its url is str(request.base_url) without the trailing slash, followed by RPC_PATH. It has one AgentSkill per tools.rules(): id=rule.name, name=rule.name, description=rule.description, tags=[rule.method.value.lower()].\n  POST /a2a: JSON-RPC 2.0, always HTTP 200.\n    Errors: a body that is not a JSON-RPC 2.0 request gets error -32600. A method other than 'message/send' gets -32601. params.message.parts without a part {'kind': 'data', 'data': {...}}, or data that makes no valid SkillCall, gets -32602.\n    The call is SkillCall(skill=data.get('skill'), arguments=data.get('arguments', {}), confirm=data.get('confirm'), task_id=params.message.get('taskId')).\n    The caller is ToolCaller.from_headers(request.headers). SEInvalidToolCallerException gives a REJECTED task.\n    The result is {'kind': 'task', 'id': <task id>, 'contextId': <task id>, 'status': {'state': <A2aTaskState value>, 'message': {'kind': 'message', 'role': 'agent', 'messageId': <uuid4 hex>, 'parts': [{'kind': 'text', 'text': <task message>}]}}, 'artifacts': [{'artifactId': <uuid4 hex>, 'parts': [{'kind': 'data', 'data': <result>}]}]}. 'artifacts' is present only when the result is not None, and status.message only when there is a message.\n  Flow of a new call:\n    - rule = await tools.authorise(caller, skill); SEAssistantToolError gives REJECTED;\n    - a write (tools.needs_confirmation(rule)) calls await tasks.hold(caller, call) and answers its INPUT_REQUIRED task, without calling the route;\n    - a read calls the dispatcher. A status of 400 or more gives FAILED, with the detail as message, and audits REFUSED. Otherwise it gives COMPLETED with result = body, and audits ALLOWED (tools.audit_call).\n    - The id of a task that is not held is uuid4().hex.\n  Flow of an answer (task_id set):\n    - call = await tasks.take(caller, task_id); SEA2aTaskNotFoundError gives REJECTED;\n    - confirm false gives CANCELED, audits REFUSED, and calls no route;\n    - confirm true authorises again, dispatches, and answers COMPLETED or FAILED as above, with the same task id.\nUses:\n- AgentCard and AgentSkill of erp_devops.models.a2a.cards (K17);\n- A2aTask, A2aTaskState and SkillCall of erp_devops.models.a2a.tasks (K18);\n- ToolCaller (K16), AssistantToolService (K19), A2aTaskService and SEA2aTaskNotFoundError (K21), RouteDispatcher (K22);\n- the test support of K09: tests.support.tool_app.stand_in_tool_app.StandInToolApp (application, created, deleted, catalog() with list_things, thing_status, create_thing, delete_thing; things 1 of 'C-acme' and 2 of 'C-other').",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the four files, and `uv run --all-packages pytest --collect-only -q backend/devops/tests/api/a2a` fails only on imports of the pinned modules not written yet.",
    "interface": "erp_devops.api.a2a.a2a_router.A2aRouter: the DevOps agents as A2A agents of the hosted edition (D412), on the same tools and rules as MCP.\n  ClassVars: AGENT_NAME = 'SimpleERP DevOps agents', AGENT_DESCRIPTION (str), AGENT_VERSION = '0.1.0', CARD_PATH = '/.well-known/agent-card.json', RPC_PATH = '/a2a'.\n  __init__(self, tools: AssistantToolService, tasks: A2aTaskService, dispatcher: RouteDispatcher, logger: Optional[Logger] = None). Attribute router: an APIRouter whose two routes have include_in_schema=False and tags ['A2A'].\n  GET /.well-known/agent-card.json: answers 200 with AgentCard.model_dump(by_alias=True, mode='json'). Its url is str(request.base_url) without the trailing slash, followed by RPC_PATH. It has one AgentSkill per tools.rules(): id=rule.name, name=rule.name, description=rule.description, tags=[rule.method.value.lower()].\n  POST /a2a: JSON-RPC 2.0, always HTTP 200.\n    Errors: a body that is not a JSON-RPC 2.0 request gets error -32600. A method other than 'message/send' gets -32601. params.message.parts without a part {'kind': 'data', 'data': {...}}, or data that makes no valid SkillCall, gets -32602.\n    The call is SkillCall(skill=data.get('skill'), arguments=data.get('arguments', {}), confirm=data.get('confirm'), task_id=params.message.get('taskId')).\n    The caller is ToolCaller.from_headers(request.headers). SEInvalidToolCallerException gives a REJECTED task.\n    The result is {'kind': 'task', 'id': <task id>, 'contextId': <task id>, 'status': {'state': <A2aTaskState value>, 'message': {'kind': 'message', 'role': 'agent', 'messageId': <uuid4 hex>, 'parts': [{'kind': 'text', 'text': <task message>}]}}, 'artifacts': [{'artifactId': <uuid4 hex>, 'parts': [{'kind': 'data', 'data': <result>}]}]}. 'artifacts' is present only when the result is not None, and status.message only when there is a message.\n  Flow of a new call:\n    - rule = await tools.authorise(caller, skill); SEAssistantToolError gives REJECTED;\n    - a write (tools.needs_confirmation(rule)) calls await tasks.hold(caller, call) and answers its INPUT_REQUIRED task, without calling the route;\n    - a read calls the dispatcher. A status of 400 or more gives FAILED, with the detail as message, and audits REFUSED. Otherwise it gives COMPLETED with result = body, and audits ALLOWED (tools.audit_call).\n    - The id of a task that is not held is uuid4().hex.\n  Flow of an answer (task_id set):\n    - call = await tasks.take(caller, task_id); SEA2aTaskNotFoundError gives REJECTED;\n    - confirm false gives CANCELED, audits REFUSED, and calls no route;\n    - confirm true authorises again, dispatches, and answers COMPLETED or FAILED as above, with the same task id.\nUses:\n- AgentCard and AgentSkill of erp_devops.models.a2a.cards (K17);\n- A2aTask, A2aTaskState and SkillCall of erp_devops.models.a2a.tasks (K18);\n- ToolCaller (K16), AssistantToolService (K19), A2aTaskService and SEA2aTaskNotFoundError (K21), RouteDispatcher (K22);\n- the test support of K09: tests.support.tool_app.stand_in_tool_app.StandInToolApp (application, created, deleted, catalog() with list_things, thing_status, create_thing, delete_thing; things 1 of 'C-acme' and 2 of 'C-other').",
    "wave": 1
  },
  {
    "id": "K12",
    "title": "Tests: wiring of the assistant MCP server and the A2A agents into the application",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/api/test_app_factory.py",
      "backend/devops/tests/api/test_app_lifespan.py"
    ],
    "brief": "Extend the existing tests of AppFactory and AppLifespan for the wiring of this ticket. Specs: BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md), D411 (docs/specs/06-decisions/technical/d411-mcp-server-and-client.md), D412 (docs/specs/06-decisions/technical/d412-a2a-agents.md), the MCP design page (docs/technical/interfaces/mcp.md) and the A2A design page (docs/technical/interfaces/a2a.md). Keep every existing test, including that every OpenAPI path is under /v1/ and tagged. Add tests that:\n- the assistant MCP server is mounted at '/assistant/mcp' before the copy server's '/mcp';\n- GET /.well-known/agent-card.json of the built application answers a card whose skills are the tools of conf/catalogs/assistant_tools.yaml;\n- POST /a2a answers JSON-RPC;\n- application.state holds assistant_tool_service, assistant_mcp_server and a2a_task_service;\n- an assistant catalogue naming a route the application lacks stops the build with SEAssistantToolRouteMissingError (write such a catalogue under tmp_path and point the configuration's catalogue folder there, as the existing tests do for the other catalogues);\n- in test_app_lifespan.py, AppLifespan(logger, mcp_server, assistant_server) runs both session managers while the application serves.\nTest rules (AGENT.md): one Test<Subject> class per file, sentence names, no mocks, no __init__.py. Prove the files load (TKT-4).\n\nInterface (the tests and the code meet on it): erp_devops.api.app_factory.AppFactory (existing) gets two new ClassVars: TOOLS_FILE = 'assistant_tools.yaml', beside error_codes.yaml in conf/catalogs/, and ASSISTANT_MCP_PATH = '/assistant/mcp'. build() also:\n  - loads ToolCatalog.load(<catalogue folder>/TOOLS_FILE), the folder found through _locate like the sanitiser catalogue's;\n  - builds AssistantToolService(catalog, self.config.store, logger=self.logger), RouteDispatcher(self.logger), AssistantMcpServer(tools, dispatcher, self.logger), A2aTaskService(logger=self.logger) and A2aRouter(tools, tasks, dispatcher, self.logger);\n  - passes both MCP servers to AppLifespan(self.logger, mcp_server, assistant_server);\n  - stores application.state.assistant_tool_service, application.state.assistant_mcp_server and application.state.a2a_task_service;\n  - includes A2aRouter.router (GET /.well-known/agent-card.json and POST /a2a, both out of the OpenAPI document), and mounts the assistant server at ASSISTANT_MCP_PATH before the copy server's '/mcp';\n  - last: schemas = ToolSchemaBuilder(application.openapi(), self.logger); tools.check_routes(schemas.routes()), whose SEAssistantToolRouteMissingError stops the build; assistant_server.use_schemas(schemas); dispatcher.attach(application).\nerp_devops.api.app_lifespan.AppLifespan.__init__(self, logger: Optional[Logger] = None, mcp_server: Optional[McpServer] = None, assistant_server: Optional[McpServer] = None): enters the lifespan() of every server given, for the life of the application.\nbackend/devops/conf/catalogs/assistant_tools.yaml is the ToolCatalog of every route under /v1/ of the application:\n  - tools: one per F25 action;\n  - hidden: only 'GET /v1/health'.\n  The UC-F25-20 tools are, each with roles ['owner', 'administrator']:\n    - report_request: POST /v1/intake/requests;\n    - my_requests, request_status, public_requests, vote, withdraw_vote, factory_offer and answer_factory_offer: the routes T1.26 serves for the caller's requests, a request's status, the public declined requests, the vote and its withdrawal, the feature-factory offer and its answer.\n  The agent routes keep the roles their RoleGuard allows.\nThe acceptance tests call tools by these names only, never by path.\nUses:\n- ToolCatalog (K16), AssistantToolService and SEAssistantToolRouteMissingError (K19);\n- RouteDispatcher and ToolSchemaBuilder (K22);\n- McpServer and AssistantMcpServer (K23), A2aRouter (K24), A2aTaskService (K21);\n- erp_devops.models.config.devops_config.DevopsConfig.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the two files, and `uv run --all-packages pytest --collect-only -q backend/devops/tests/api/test_app_factory.py backend/devops/tests/api/test_app_lifespan.py` fails only on imports of the pinned modules not written yet.",
    "interface": "erp_devops.api.app_factory.AppFactory (existing) gets two new ClassVars: TOOLS_FILE = 'assistant_tools.yaml', beside error_codes.yaml in conf/catalogs/, and ASSISTANT_MCP_PATH = '/assistant/mcp'. build() also:\n  - loads ToolCatalog.load(<catalogue folder>/TOOLS_FILE), the folder found through _locate like the sanitiser catalogue's;\n  - builds AssistantToolService(catalog, self.config.store, logger=self.logger), RouteDispatcher(self.logger), AssistantMcpServer(tools, dispatcher, self.logger), A2aTaskService(logger=self.logger) and A2aRouter(tools, tasks, dispatcher, self.logger);\n  - passes both MCP servers to AppLifespan(self.logger, mcp_server, assistant_server);\n  - stores application.state.assistant_tool_service, application.state.assistant_mcp_server and application.state.a2a_task_service;\n  - includes A2aRouter.router (GET /.well-known/agent-card.json and POST /a2a, both out of the OpenAPI document), and mounts the assistant server at ASSISTANT_MCP_PATH before the copy server's '/mcp';\n  - last: schemas = ToolSchemaBuilder(application.openapi(), self.logger); tools.check_routes(schemas.routes()), whose SEAssistantToolRouteMissingError stops the build; assistant_server.use_schemas(schemas); dispatcher.attach(application).\nerp_devops.api.app_lifespan.AppLifespan.__init__(self, logger: Optional[Logger] = None, mcp_server: Optional[McpServer] = None, assistant_server: Optional[McpServer] = None): enters the lifespan() of every server given, for the life of the application.\nbackend/devops/conf/catalogs/assistant_tools.yaml is the ToolCatalog of every route under /v1/ of the application:\n  - tools: one per F25 action;\n  - hidden: only 'GET /v1/health'.\n  The UC-F25-20 tools are, each with roles ['owner', 'administrator']:\n    - report_request: POST /v1/intake/requests;\n    - my_requests, request_status, public_requests, vote, withdraw_vote, factory_offer and answer_factory_offer: the routes T1.26 serves for the caller's requests, a request's status, the public declined requests, the vote and its withdrawal, the feature-factory offer and its answer.\n  The agent routes keep the roles their RoleGuard allows.\nThe acceptance tests call tools by these names only, never by path.\nUses:\n- ToolCatalog (K16), AssistantToolService and SEAssistantToolRouteMissingError (K19);\n- RouteDispatcher and ToolSchemaBuilder (K22);\n- McpServer and AssistantMcpServer (K23), A2aRouter (K24), A2aTaskService (K21);\n- erp_devops.models.config.devops_config.DevopsConfig.",
    "wave": 1
  },
  {
    "id": "K13",
    "title": "Tests: the tools and A2A agents against the real service (acceptance) and catalogue coverage",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/api/assistant/conftest.py",
      "backend/devops/tests/api/assistant/helpers.py",
      "backend/devops/tests/api/assistant/test_tool_catalog_coverage.py",
      "backend/devops/tests/api/assistant/test_assistant_tools_against_the_service.py",
      "backend/devops/tests/api/assistant/test_a2a_agents_against_the_service.py"
    ],
    "brief": "Write the acceptance tests of docs/tickets/T1.27/TICKET.md against the real application, built by AppFactory(DevopsConfig(...)).build() with its store and catalogues under tmp_path, as tests/api/test_app_factory.py does. Specs:\n- UC-F25-20 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md);\n- UC-F25-14 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md);\n- UC-F25-16 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md);\n- UC-F25-24 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md);\n- BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md);\n- BR-F25-09 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md);\n- BR-F25-10 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md);\n- BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md);\n- E-F25-01 (docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md), E-F25-09 (docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md) and E-F25-14 (docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md);\n- FL-F25-05 (docs/specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md);\n- D411 (docs/specs/06-decisions/technical/d411-mcp-server-and-client.md) and D412 (docs/specs/06-decisions/technical/d412-a2a-agents.md).\nT1.26 is merged before this ticket runs (start rule). Read its code and tests for how a request is tracked, declined, voted on and offered the feature factory. Create the test data only through T1.26's public interface, reusing its test helpers where they fit, and never by writing its storage files. Call the tools by name only (report_request, my_requests, request_status, public_requests, vote, withdraw_vote, factory_offer, answer_factory_offer), never by path.\n- test_tool_catalog_coverage.py: conf/catalogs/assistant_tools.yaml loads; check_routes passes on ToolSchemaBuilder(app.openapi()).routes(); uncovered(...) is empty, so every F25 action of the service is a tool (BR-F3-34); the eight UC-F25-20 tools exist with roles owner and administrator.\n- test_assistant_tools_against_the_service.py: through the real MCP client (streamablehttp_client and ClientSession with an elicitation_callback) on a LiveAppServer of the real application, at '/assistant/mcp/':\n  - AC1: a caller whose role lacks a tool is refused (e.g. an owner calling an agent-rights tool, and a maintainer calling vote);\n  - AC2: vote with a declined confirmation counts nothing, and with an accepted one counts the vote;\n  - AC3: request_status of the caller's company's request returns its status;\n  - AC4: another company's request is refused;\n  - AC5: a vote on a declined request is counted;\n  - AC6: factory_offer and answer_factory_offer go through tools within the caller's roles;\n  - every call is audited with the caller.\n- test_a2a_agents_against_the_service.py (AC7): the agent card at /.well-known/agent-card.json lists the tools as skills; message/send runs request_status with the caller's rights; another company's request FAILS; a role without the skill is REJECTED; vote answers INPUT_REQUIRED and is counted only after the same caller confirms.\nTest rules (AGENT.md): one Test<Subject> class per file, sentence names, no mocks, real services, no __init__.py; shared functions in helpers.py, fixtures in conftest.py. Prove the files load (TKT-4).\n\nInterface (the tests and the code meet on it): erp_devops.api.app_factory.AppFactory (existing) gets two new ClassVars: TOOLS_FILE = 'assistant_tools.yaml', beside error_codes.yaml in conf/catalogs/, and ASSISTANT_MCP_PATH = '/assistant/mcp'. build() also:\n  - loads ToolCatalog.load(<catalogue folder>/TOOLS_FILE), the folder found through _locate like the sanitiser catalogue's;\n  - builds AssistantToolService(catalog, self.config.store, logger=self.logger), RouteDispatcher(self.logger), AssistantMcpServer(tools, dispatcher, self.logger), A2aTaskService(logger=self.logger) and A2aRouter(tools, tasks, dispatcher, self.logger);\n  - passes both MCP servers to AppLifespan(self.logger, mcp_server, assistant_server);\n  - stores application.state.assistant_tool_service, application.state.assistant_mcp_server and application.state.a2a_task_service;\n  - includes A2aRouter.router (GET /.well-known/agent-card.json and POST /a2a, both out of the OpenAPI document), and mounts the assistant server at ASSISTANT_MCP_PATH before the copy server's '/mcp';\n  - last: schemas = ToolSchemaBuilder(application.openapi(), self.logger); tools.check_routes(schemas.routes()), whose SEAssistantToolRouteMissingError stops the build; assistant_server.use_schemas(schemas); dispatcher.attach(application).\nerp_devops.api.app_lifespan.AppLifespan.__init__(self, logger: Optional[Logger] = None, mcp_server: Optional[McpServer] = None, assistant_server: Optional[McpServer] = None): enters the lifespan() of every server given, for the life of the application.\nbackend/devops/conf/catalogs/assistant_tools.yaml is the ToolCatalog of every route under /v1/ of the application:\n  - tools: one per F25 action;\n  - hidden: only 'GET /v1/health'.\n  The UC-F25-20 tools are, each with roles ['owner', 'administrator']:\n    - report_request: POST /v1/intake/requests;\n    - my_requests, request_status, public_requests, vote, withdraw_vote, factory_offer and answer_factory_offer: the routes T1.26 serves for the caller's requests, a request's status, the public declined requests, the vote and its withdrawal, the feature-factory offer and its answer.\n  The agent routes keep the roles their RoleGuard allows.\nThe acceptance tests call tools by these names only, never by path.\nUses:\n- ToolCatalog (K16), AssistantToolService and SEAssistantToolRouteMissingError (K19);\n- RouteDispatcher and ToolSchemaBuilder (K22);\n- McpServer and AssistantMcpServer (K23), A2aRouter (K24), A2aTaskService (K21);\n- erp_devops.models.config.devops_config.DevopsConfig.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the five files, and `uv run --all-packages pytest --collect-only -q backend/devops/tests/api/assistant` fails only on imports of the pinned modules not written yet.",
    "interface": "erp_devops.api.app_factory.AppFactory (existing) gets two new ClassVars: TOOLS_FILE = 'assistant_tools.yaml', beside error_codes.yaml in conf/catalogs/, and ASSISTANT_MCP_PATH = '/assistant/mcp'. build() also:\n  - loads ToolCatalog.load(<catalogue folder>/TOOLS_FILE), the folder found through _locate like the sanitiser catalogue's;\n  - builds AssistantToolService(catalog, self.config.store, logger=self.logger), RouteDispatcher(self.logger), AssistantMcpServer(tools, dispatcher, self.logger), A2aTaskService(logger=self.logger) and A2aRouter(tools, tasks, dispatcher, self.logger);\n  - passes both MCP servers to AppLifespan(self.logger, mcp_server, assistant_server);\n  - stores application.state.assistant_tool_service, application.state.assistant_mcp_server and application.state.a2a_task_service;\n  - includes A2aRouter.router (GET /.well-known/agent-card.json and POST /a2a, both out of the OpenAPI document), and mounts the assistant server at ASSISTANT_MCP_PATH before the copy server's '/mcp';\n  - last: schemas = ToolSchemaBuilder(application.openapi(), self.logger); tools.check_routes(schemas.routes()), whose SEAssistantToolRouteMissingError stops the build; assistant_server.use_schemas(schemas); dispatcher.attach(application).\nerp_devops.api.app_lifespan.AppLifespan.__init__(self, logger: Optional[Logger] = None, mcp_server: Optional[McpServer] = None, assistant_server: Optional[McpServer] = None): enters the lifespan() of every server given, for the life of the application.\nbackend/devops/conf/catalogs/assistant_tools.yaml is the ToolCatalog of every route under /v1/ of the application:\n  - tools: one per F25 action;\n  - hidden: only 'GET /v1/health'.\n  The UC-F25-20 tools are, each with roles ['owner', 'administrator']:\n    - report_request: POST /v1/intake/requests;\n    - my_requests, request_status, public_requests, vote, withdraw_vote, factory_offer and answer_factory_offer: the routes T1.26 serves for the caller's requests, a request's status, the public declined requests, the vote and its withdrawal, the feature-factory offer and its answer.\n  The agent routes keep the roles their RoleGuard allows.\nThe acceptance tests call tools by these names only, never by path.\nUses:\n- ToolCatalog (K16), AssistantToolService and SEAssistantToolRouteMissingError (K19);\n- RouteDispatcher and ToolSchemaBuilder (K22);\n- McpServer and AssistantMcpServer (K23), A2aRouter (K24), A2aTaskService (K21);\n- erp_devops.models.config.devops_config.DevopsConfig.",
    "wave": 1
  },
  {
    "id": "K14",
    "title": "Models: the tool-call audit kind and the caller of an audit entry",
    "agent": "implementer",
    "depends_on": [
      "K01"
    ],
    "files": [
      "backend/devops/src/erp_devops/models/audit/enums.py",
      "backend/devops/src/erp_devops/models/audit/audit_entry.py",
      "backend/devops/src/erp_devops/models/audit/exceptions/audit_entry_exceptions.py",
      "backend/devops/src/erp_devops/models/audit/exceptions/__init__.py"
    ],
    "brief": "Add the tool-call audit kind and the caller field to the audit trail, as K01's tests say. The MCP design page (docs/technical/interfaces/mcp.md) requires every call to be audited with its caller. BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md) and UC-F25-20 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md, 'Audit events') also apply. Keep every existing rule. List the new ClassVars and field under 'Attributes:'. The new exception is sorted in its grouped file and in __all__. Rules: AGENT.md 'Pydantic models' (Field description, a validator raising its own exception, bool refused), 'Exceptions' and 'Messages' (the exception-and-log-messages skill); models never log. The layering of D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) applies. Do not change the tests (TKT-19).\n\nInterface (the tests and the code meet on it): erp_devops.models.audit.enums.AuditKind (StrEnum, @unique): the existing members are unchanged (RUN_RECORDED 'run_recorded', READ 'read', WRITE 'write', RIGHT_CHANGED 'right_changed', RIGHT_REFUSED 'right_refused'), plus TOOL_CALLED = 'tool_called' (an MCP tool or an A2A skill was called, BR-F3-34).\nerp_devops.models.audit.audit_entry.AuditEntry (BaseModel, extra='forbid', frozen=True): the existing fields and rules are unchanged, plus:\n  CALLER_MAX: ClassVar[int] = 256\n  CALLER_KINDS: ClassVar[Tuple[AuditKind, ...]] = (AuditKind.TOOL_CALLED,)\n  SUBJECT_KINDS also holds AuditKind.TOOL_CALLED (a tool-call entry names the tool as its subject). TOOL_CALLED is in neither RUN_KINDS nor RIGHT_KINDS.\n  caller: Optional[str] = Field(default=None, description='Who called the tool, as role:company:user.')\n  @field_validator('caller', mode='before') validate_caller: None stays None. A str is stripped and must fullmatch TOKEN_PATTERN (no white space) and be at most CALLER_MAX long. Anything else (bool, int, empty, white space, too long) raises SEAuditEntryInvalidCaller.\n  The existing model validator validate_kind_fields also refuses a kind of CALLER_KINDS whose caller is None with SEAuditEntryInvalidCaller, and a TOOL_CALLED entry without a subject with SEAuditEntryInvalidSubject.\nerp_devops.models.audit.exceptions.SEAuditEntryInvalidCaller: a subclass of SEInvalidAuditEntryException in exceptions/audit_entry_exceptions.py, sorted among the others and re-exported by exceptions/__init__.py in its sorted __all__.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/models/audit -n 2`, `uv run ruff check backend/devops/src/erp_devops/models/audit` and `uv run mypy backend/devops/src` pass.",
    "interface": "erp_devops.models.audit.enums.AuditKind (StrEnum, @unique): the existing members are unchanged (RUN_RECORDED 'run_recorded', READ 'read', WRITE 'write', RIGHT_CHANGED 'right_changed', RIGHT_REFUSED 'right_refused'), plus TOOL_CALLED = 'tool_called' (an MCP tool or an A2A skill was called, BR-F3-34).\nerp_devops.models.audit.audit_entry.AuditEntry (BaseModel, extra='forbid', frozen=True): the existing fields and rules are unchanged, plus:\n  CALLER_MAX: ClassVar[int] = 256\n  CALLER_KINDS: ClassVar[Tuple[AuditKind, ...]] = (AuditKind.TOOL_CALLED,)\n  SUBJECT_KINDS also holds AuditKind.TOOL_CALLED (a tool-call entry names the tool as its subject). TOOL_CALLED is in neither RUN_KINDS nor RIGHT_KINDS.\n  caller: Optional[str] = Field(default=None, description='Who called the tool, as role:company:user.')\n  @field_validator('caller', mode='before') validate_caller: None stays None. A str is stripped and must fullmatch TOKEN_PATTERN (no white space) and be at most CALLER_MAX long. Anything else (bool, int, empty, white space, too long) raises SEAuditEntryInvalidCaller.\n  The existing model validator validate_kind_fields also refuses a kind of CALLER_KINDS whose caller is None with SEAuditEntryInvalidCaller, and a TOOL_CALLED entry without a subject with SEAuditEntryInvalidSubject.\nerp_devops.models.audit.exceptions.SEAuditEntryInvalidCaller: a subclass of SEInvalidAuditEntryException in exceptions/audit_entry_exceptions.py, sorted among the others and re-exported by exceptions/__init__.py in its sorted __all__.",
    "wave": 2
  },
  {
    "id": "K16",
    "title": "Models: assistant tool rule, catalogue, caller and method",
    "agent": "implementer",
    "depends_on": [
      "K03"
    ],
    "files": [
      "backend/devops/src/erp_devops/models/assistant/__init__.py",
      "backend/devops/src/erp_devops/models/assistant/enums.py",
      "backend/devops/src/erp_devops/models/assistant/tool_rule.py",
      "backend/devops/src/erp_devops/models/assistant/tool_catalog.py",
      "backend/devops/src/erp_devops/models/assistant/tool_caller.py",
      "backend/devops/src/erp_devops/models/assistant/exceptions/__init__.py",
      "backend/devops/src/erp_devops/models/assistant/exceptions/tool_rule_exceptions.py",
      "backend/devops/src/erp_devops/models/assistant/exceptions/tool_catalog_exceptions.py",
      "backend/devops/src/erp_devops/models/assistant/exceptions/tool_caller_exceptions.py"
    ],
    "brief": "Implement the models of K03's tests in the new package `erp_devops.models.assistant`. The closed devops service keeps its own models (AGENT.md 'Layout', D388), and the YamlCatalog base is devops's own `erp_devops.models.sanitising.yaml_catalog.YamlCatalog`. Specs: BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md), the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md), D411 (docs/specs/06-decisions/technical/d411-mcp-server-and-client.md), the MCP design page (docs/technical/interfaces/mcp.md), UC-F25-20 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md). Shape each exception file like erp_devops/models/audit/exceptions/audit_entry_exceptions.py: base first, then sorted by name. Each exceptions/__init__.py re-exports them in a sorted __all__. Rules:\n- AGENT.md 'Pydantic models': Field descriptions, a validator per field raising its own exception, strip strings, refuse bool, extra forbid, frozen;\n- 'Data and enums': StrEnum with @unique, members under 'Attributes:';\n- 'File shape': one class per file, ClassVars in UPPER_CASE;\n- 'Messages': the exception-and-log-messages skill;\n- models never log;\n- the layering of D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\nDo not change the tests (TKT-19).\n\nInterface (the tests and the code meet on it): Package erp_devops.models.assistant (devops keeps its own models, D388). Each exception base is built like SEInvalidAuditEntryException of erp_devops.models.audit.exceptions, so that it is raised as is through pydantic.\n- erp_devops.models.assistant.enums.ToolMethod (StrEnum, @unique): DELETE='DELETE', GET='GET', PATCH='PATCH', POST='POST', PUT='PUT'.\n- erp_devops.models.assistant.tool_rule.ToolRule(BaseModel; extra='forbid', frozen=True): one MCP tool and A2A skill, mapped to one route of the service.\n  ClassVars: NAME_PATTERN = re.compile(r'[a-z][a-z0-9_]*'), NAME_MAX = 64, PATH_PREFIX = '/v1/'.\n  Fields:\n    name: str (fullmatch NAME_PATTERN, at most NAME_MAX)\n    method: ToolMethod (text in any case accepted, e.g. 'get')\n    path: str (stripped, starts with PATH_PREFIX, no white space)\n    roles: List[str] (non-empty list of stripped non-empty role names, no duplicates)\n    description: str (stripped, non-empty)\n  Property route -> str: f'{method.value} {path}', e.g. 'GET /v1/requests/{number}'.\n  Validators validate_name, validate_method, validate_path, validate_roles and validate_description (mode='before') refuse a bool wherever text is expected.\n  Exceptions (erp_devops.models.assistant.exceptions, file exceptions/tool_rule_exceptions.py): SEInvalidToolRuleException first, then SEToolRuleInvalidDescription, SEToolRuleInvalidMethod, SEToolRuleInvalidName, SEToolRuleInvalidPath, SEToolRuleInvalidRoles.\n- erp_devops.models.assistant.tool_catalog.ToolCatalog(erp_devops.models.sanitising.yaml_catalog.YamlCatalog), with UNREADABLE = SEToolCatalogUnreadable.\n  Fields:\n    tools: List[ToolRule] (non-empty; two rules with the same name or the same route raise SEToolCatalogInvalidTools)\n    hidden: List[str] = [] (the routes deliberately not exposed, each 'METHOD /path' with METHOD a ToolMethod value; a malformed entry, or one that is also a tool's route, raises SEToolCatalogInvalidHidden)\n  load(path: Path) -> ToolCatalog (inherited classmethod): a missing or broken file raises SEToolCatalogUnreadable.\n  Exceptions (exceptions/tool_catalog_exceptions.py): SEInvalidToolCatalogException first, then SEToolCatalogInvalidHidden, SEToolCatalogInvalidTools, SEToolCatalogUnreadable.\n- erp_devops.models.assistant.tool_caller.ToolCaller(BaseModel; extra='forbid', frozen=True): who calls a tool.\n  ClassVars: ROLE_HEADER = 'X-SimpleERP-Role' (the same as erp_devops.api.role_guard.RoleGuard.HEADER), COMPANY_HEADER = 'X-Company-Id', USER_HEADER = 'X-User-Id', TOKEN_PATTERN = re.compile(r'\\S+'), ANONYMOUS = '-'.\n  Fields:\n    role: str (stripped token, required)\n    company_id: Optional[str] = None (stripped token; None stays None; empty refused)\n    user_id: Optional[str] = None (stripped token; None stays None; empty refused)\n  classmethod from_headers(headers: Mapping[str, str]) -> ToolCaller: reads the three headers, case-insensitively when the mapping is Starlette's Headers. A missing or blank role raises SEToolCallerInvalidRole, and a missing company or user stays None.\n  forwarded_headers() -> Dict[str, str]: {ROLE_HEADER: role}, plus COMPANY_HEADER and USER_HEADER when they are set.\n  Property audit_label -> str: f'{role}:{company_id or ANONYMOUS}:{user_id or ANONYMOUS}'.\n  Exceptions (exceptions/tool_caller_exceptions.py): SEInvalidToolCallerException first, then SEToolCallerInvalidCompanyId, SEToolCallerInvalidRole, SEToolCallerInvalidUserId.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/models/assistant -n 2`, `uv run ruff check backend/devops/src/erp_devops/models/assistant` and `uv run mypy backend/devops/src` pass.",
    "interface": "Package erp_devops.models.assistant (devops keeps its own models, D388). Each exception base is built like SEInvalidAuditEntryException of erp_devops.models.audit.exceptions, so that it is raised as is through pydantic.\n- erp_devops.models.assistant.enums.ToolMethod (StrEnum, @unique): DELETE='DELETE', GET='GET', PATCH='PATCH', POST='POST', PUT='PUT'.\n- erp_devops.models.assistant.tool_rule.ToolRule(BaseModel; extra='forbid', frozen=True): one MCP tool and A2A skill, mapped to one route of the service.\n  ClassVars: NAME_PATTERN = re.compile(r'[a-z][a-z0-9_]*'), NAME_MAX = 64, PATH_PREFIX = '/v1/'.\n  Fields:\n    name: str (fullmatch NAME_PATTERN, at most NAME_MAX)\n    method: ToolMethod (text in any case accepted, e.g. 'get')\n    path: str (stripped, starts with PATH_PREFIX, no white space)\n    roles: List[str] (non-empty list of stripped non-empty role names, no duplicates)\n    description: str (stripped, non-empty)\n  Property route -> str: f'{method.value} {path}', e.g. 'GET /v1/requests/{number}'.\n  Validators validate_name, validate_method, validate_path, validate_roles and validate_description (mode='before') refuse a bool wherever text is expected.\n  Exceptions (erp_devops.models.assistant.exceptions, file exceptions/tool_rule_exceptions.py): SEInvalidToolRuleException first, then SEToolRuleInvalidDescription, SEToolRuleInvalidMethod, SEToolRuleInvalidName, SEToolRuleInvalidPath, SEToolRuleInvalidRoles.\n- erp_devops.models.assistant.tool_catalog.ToolCatalog(erp_devops.models.sanitising.yaml_catalog.YamlCatalog), with UNREADABLE = SEToolCatalogUnreadable.\n  Fields:\n    tools: List[ToolRule] (non-empty; two rules with the same name or the same route raise SEToolCatalogInvalidTools)\n    hidden: List[str] = [] (the routes deliberately not exposed, each 'METHOD /path' with METHOD a ToolMethod value; a malformed entry, or one that is also a tool's route, raises SEToolCatalogInvalidHidden)\n  load(path: Path) -> ToolCatalog (inherited classmethod): a missing or broken file raises SEToolCatalogUnreadable.\n  Exceptions (exceptions/tool_catalog_exceptions.py): SEInvalidToolCatalogException first, then SEToolCatalogInvalidHidden, SEToolCatalogInvalidTools, SEToolCatalogUnreadable.\n- erp_devops.models.assistant.tool_caller.ToolCaller(BaseModel; extra='forbid', frozen=True): who calls a tool.\n  ClassVars: ROLE_HEADER = 'X-SimpleERP-Role' (the same as erp_devops.api.role_guard.RoleGuard.HEADER), COMPANY_HEADER = 'X-Company-Id', USER_HEADER = 'X-User-Id', TOKEN_PATTERN = re.compile(r'\\S+'), ANONYMOUS = '-'.\n  Fields:\n    role: str (stripped token, required)\n    company_id: Optional[str] = None (stripped token; None stays None; empty refused)\n    user_id: Optional[str] = None (stripped token; None stays None; empty refused)\n  classmethod from_headers(headers: Mapping[str, str]) -> ToolCaller: reads the three headers, case-insensitively when the mapping is Starlette's Headers. A missing or blank role raises SEToolCallerInvalidRole, and a missing company or user stays None.\n  forwarded_headers() -> Dict[str, str]: {ROLE_HEADER: role}, plus COMPANY_HEADER and USER_HEADER when they are set.\n  Property audit_label -> str: f'{role}:{company_id or ANONYMOUS}:{user_id or ANONYMOUS}'.\n  Exceptions (exceptions/tool_caller_exceptions.py): SEInvalidToolCallerException first, then SEToolCallerInvalidCompanyId, SEToolCallerInvalidRole, SEToolCallerInvalidUserId.",
    "wave": 2
  },
  {
    "id": "K17",
    "title": "Models: A2A agent card and skill",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      "backend/devops/src/erp_devops/models/a2a/__init__.py",
      "backend/devops/src/erp_devops/models/a2a/cards/__init__.py",
      "backend/devops/src/erp_devops/models/a2a/cards/agent_skill.py",
      "backend/devops/src/erp_devops/models/a2a/cards/agent_card.py",
      "backend/devops/src/erp_devops/models/a2a/cards/exceptions/__init__.py",
      "backend/devops/src/erp_devops/models/a2a/cards/exceptions/agent_skill_exceptions.py",
      "backend/devops/src/erp_devops/models/a2a/cards/exceptions/agent_card_exceptions.py"
    ],
    "brief": "Implement AgentSkill and AgentCard of K04's tests in the new package `erp_devops.models.a2a.cards`. Specs: D412 (docs/specs/06-decisions/technical/d412-a2a-agents.md: agent cards with skills from the use cases), the A2A design page (docs/technical/interfaces/a2a.md), the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md, 'A2A skills'). Use default_factory for the list and dict defaults. Use pydantic's to_camel alias generator with populate_by_name, so that the card dumps in A2A's camelCase. Shape the exception files like erp_devops/models/audit/exceptions/audit_entry_exceptions.py. Rules: AGENT.md 'Pydantic models', 'File shape', 'Exceptions' and 'Messages'; models never log; the layering of D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). Do not change the tests (TKT-19).\n\nInterface (the tests and the code meet on it): Package erp_devops.models.a2a.cards. Each exception base is built like SEInvalidAuditEntryException of erp_devops.models.audit.exceptions.\n- erp_devops.models.a2a.cards.agent_skill.AgentSkill(BaseModel; extra='forbid', frozen=True): one A2A skill of the agent card.\n  Fields:\n    id: str (fullmatch r'[a-z][a-z0-9_]*', the tool name)\n    name: str (stripped, non-empty)\n    description: str (stripped, non-empty)\n    tags: List[str] = [] (default_factory; stripped non-empty items; None becomes [])\n  Exceptions (erp_devops.models.a2a.cards.exceptions, file exceptions/agent_skill_exceptions.py): SEInvalidAgentSkillException first, then SEAgentSkillInvalidDescription, SEAgentSkillInvalidId, SEAgentSkillInvalidName, SEAgentSkillInvalidTags.\n- erp_devops.models.a2a.cards.agent_card.AgentCard(BaseModel; extra='forbid', frozen=True, alias_generator=pydantic.alias_generators.to_camel, populate_by_name=True): the A2A agent card.\n  ClassVars: PROTOCOL_VERSION = '0.3.0', MODE = 'application/json'.\n  Fields:\n    name: str (stripped, non-empty)\n    description: str (stripped, non-empty)\n    url: str (absolute http or https URL)\n    version: str (stripped, non-empty)\n    protocol_version: str = PROTOCOL_VERSION\n    capabilities: Dict[str, bool] = {'streaming': False, 'pushNotifications': False}\n    default_input_modes: List[str] = ['application/json']\n    default_output_modes: List[str] = ['application/json']\n    skills: List[AgentSkill] (may be empty; duplicate ids refused)\n  model_dump(by_alias=True, mode='json') writes the keys in camelCase: protocolVersion, defaultInputModes, defaultOutputModes.\n  Exceptions (exceptions/agent_card_exceptions.py): SEInvalidAgentCardException first, then SEAgentCardInvalidCapabilities, SEAgentCardInvalidDescription, SEAgentCardInvalidModes, SEAgentCardInvalidName, SEAgentCardInvalidProtocolVersion, SEAgentCardInvalidSkills, SEAgentCardInvalidUrl, SEAgentCardInvalidVersion.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/models/a2a/cards -n 2`, `uv run ruff check backend/devops/src/erp_devops/models/a2a/cards` and `uv run mypy backend/devops/src` pass.",
    "interface": "Package erp_devops.models.a2a.cards. Each exception base is built like SEInvalidAuditEntryException of erp_devops.models.audit.exceptions.\n- erp_devops.models.a2a.cards.agent_skill.AgentSkill(BaseModel; extra='forbid', frozen=True): one A2A skill of the agent card.\n  Fields:\n    id: str (fullmatch r'[a-z][a-z0-9_]*', the tool name)\n    name: str (stripped, non-empty)\n    description: str (stripped, non-empty)\n    tags: List[str] = [] (default_factory; stripped non-empty items; None becomes [])\n  Exceptions (erp_devops.models.a2a.cards.exceptions, file exceptions/agent_skill_exceptions.py): SEInvalidAgentSkillException first, then SEAgentSkillInvalidDescription, SEAgentSkillInvalidId, SEAgentSkillInvalidName, SEAgentSkillInvalidTags.\n- erp_devops.models.a2a.cards.agent_card.AgentCard(BaseModel; extra='forbid', frozen=True, alias_generator=pydantic.alias_generators.to_camel, populate_by_name=True): the A2A agent card.\n  ClassVars: PROTOCOL_VERSION = '0.3.0', MODE = 'application/json'.\n  Fields:\n    name: str (stripped, non-empty)\n    description: str (stripped, non-empty)\n    url: str (absolute http or https URL)\n    version: str (stripped, non-empty)\n    protocol_version: str = PROTOCOL_VERSION\n    capabilities: Dict[str, bool] = {'streaming': False, 'pushNotifications': False}\n    default_input_modes: List[str] = ['application/json']\n    default_output_modes: List[str] = ['application/json']\n    skills: List[AgentSkill] (may be empty; duplicate ids refused)\n  model_dump(by_alias=True, mode='json') writes the keys in camelCase: protocolVersion, defaultInputModes, defaultOutputModes.\n  Exceptions (exceptions/agent_card_exceptions.py): SEInvalidAgentCardException first, then SEAgentCardInvalidCapabilities, SEAgentCardInvalidDescription, SEAgentCardInvalidModes, SEAgentCardInvalidName, SEAgentCardInvalidProtocolVersion, SEAgentCardInvalidSkills, SEAgentCardInvalidUrl, SEAgentCardInvalidVersion.",
    "wave": 2
  },
  {
    "id": "K15",
    "title": "Service: the auditing service records the caller",
    "agent": "implementer",
    "depends_on": [
      "K02",
      "K14"
    ],
    "files": [
      "backend/devops/src/erp_devops/entities/services/auditing.py"
    ],
    "brief": "Add the keyword `caller` to `AuditingService._record`, last, as K02's tests say, and write it to AuditEntry.caller. The MCP design page (docs/technical/interfaces/mcp.md) requires every call to be audited with its caller, and BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md) applies. Update the docstring (Args). The debug log names the kind and the decision, never the caller (AGENT.md 'Logging': no typed value). Every existing subclass keeps working unchanged. Rules: AGENT.md, and the layering of D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). Do not change the tests (TKT-19).\n\nInterface (the tests and the code meet on it): erp_devops.service.audit.auditing_service.AuditingService[ResourceT, KeyT, CreateT, ChangeT, QueryT](BaseService[...]): its constructor is unchanged, (audit: AuditRepository, logger: Optional[Logger] = None).\n  async _record(self, kind: AuditKind, decision: AuditDecision, run_id: Optional[str] = None, request: Optional[int] = None, repository: Optional[str] = None, subject: Optional[str] = None, actor: Optional[ActorRole] = None, caller: Optional[str] = None) -> AuditEntry. The new last keyword `caller` is written to AuditEntry.caller. Everything else is unchanged: entry_id is uuid4().hex, at is datetime.now(UTC), and the entry is appended with audit.create.\nerp_devops.service.audit.audit_service.AuditService.record keeps its signature.\nModels used: erp_devops.models.audit.enums.AuditKind.TOOL_CALLED and AuditEntry.caller (K14).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/audit -n 2`, `uv run ruff check backend/devops/src/erp_devops/service/audit` and `uv run mypy backend/devops/src` pass.",
    "interface": "erp_devops.service.audit.auditing_service.AuditingService[ResourceT, KeyT, CreateT, ChangeT, QueryT](BaseService[...]): its constructor is unchanged, (audit: AuditRepository, logger: Optional[Logger] = None).\n  async _record(self, kind: AuditKind, decision: AuditDecision, run_id: Optional[str] = None, request: Optional[int] = None, repository: Optional[str] = None, subject: Optional[str] = None, actor: Optional[ActorRole] = None, caller: Optional[str] = None) -> AuditEntry. The new last keyword `caller` is written to AuditEntry.caller. Everything else is unchanged: entry_id is uuid4().hex, at is datetime.now(UTC), and the entry is appended with audit.create.\nerp_devops.service.audit.audit_service.AuditService.record keeps its signature.\nModels used: erp_devops.models.audit.enums.AuditKind.TOOL_CALLED and AuditEntry.caller (K14).",
    "wave": 3
  },
  {
    "id": "K18",
    "title": "Models: A2A task state, skill call, task and held call",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K16"
    ],
    "files": [
      "backend/devops/src/erp_devops/models/a2a/tasks/__init__.py",
      "backend/devops/src/erp_devops/models/a2a/tasks/enums.py",
      "backend/devops/src/erp_devops/models/a2a/tasks/skill_call.py",
      "backend/devops/src/erp_devops/models/a2a/tasks/a2a_task.py",
      "backend/devops/src/erp_devops/models/a2a/tasks/pending_skill_call.py",
      "backend/devops/src/erp_devops/models/a2a/tasks/exceptions/__init__.py",
      "backend/devops/src/erp_devops/models/a2a/tasks/exceptions/skill_call_exceptions.py",
      "backend/devops/src/erp_devops/models/a2a/tasks/exceptions/a2a_task_exceptions.py",
      "backend/devops/src/erp_devops/models/a2a/tasks/exceptions/pending_skill_call_exceptions.py"
    ],
    "brief": "Implement the A2A task models of K05's tests in the new package `erp_devops.models.a2a.tasks`. The package `erp_devops.models.a2a` itself is created by K17. Specs: D412 (docs/specs/06-decisions/technical/d412-a2a-agents.md), the A2A design page (docs/technical/interfaces/a2a.md: tasks run with the caller's rights), the MCP design page (docs/technical/interfaces/mcp.md: write tools ask confirmation), BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md). PendingSkillCall holds a ToolCaller of K16. Shape the exception files like erp_devops/models/audit/exceptions/audit_entry_exceptions.py. Rules: AGENT.md 'Pydantic models' (a model_validator for the shape of a SkillCall), 'Data and enums', 'File shape', 'Exceptions' and 'Messages'; models never log; the layering of D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). Do not change the tests (TKT-19).\n\nInterface (the tests and the code meet on it): Package erp_devops.models.a2a.tasks. Each exception base is built like SEInvalidAuditEntryException of erp_devops.models.audit.exceptions.\n- erp_devops.models.a2a.tasks.enums.A2aTaskState (StrEnum, @unique): CANCELED='canceled', COMPLETED='completed', FAILED='failed', INPUT_REQUIRED='input-required', REJECTED='rejected'.\n- erp_devops.models.a2a.tasks.skill_call.SkillCall(BaseModel; extra='forbid', frozen=True): what one A2A message asks.\n  Fields:\n    skill: Optional[str] = None (fullmatch r'[a-z][a-z0-9_]*')\n    arguments: Dict[str, JsonValue] = {} (default_factory; None becomes {}; a non-mapping raises SESkillCallInvalidArguments)\n    task_id: Optional[str] = None (stripped token)\n    confirm: Optional[bool] = None (bool only)\n  model_validator(mode='after'): a call has exactly one of two shapes. A new call has skill set and task_id and confirm None. An answer to a held task has task_id and confirm set and skill None. Anything else raises SESkillCallInvalidShape.\n  Property is_answer -> bool: task_id is not None.\n  Exceptions (erp_devops.models.a2a.tasks.exceptions, file exceptions/skill_call_exceptions.py): SEInvalidSkillCallException first, then SESkillCallInvalidArguments, SESkillCallInvalidConfirm, SESkillCallInvalidShape, SESkillCallInvalidSkill, SESkillCallInvalidTaskId.\n- erp_devops.models.a2a.tasks.a2a_task.A2aTask(BaseModel; extra='forbid', frozen=True): the agent's answer to one message.\n  Fields:\n    id: str (stripped token)\n    state: A2aTaskState\n    message: Optional[str] = None (stripped, non-empty when given)\n    result: Optional[JsonValue] = None\n  Exceptions (exceptions/a2a_task_exceptions.py): SEInvalidA2aTaskException first, then SEA2aTaskInvalidId, SEA2aTaskInvalidMessage, SEA2aTaskInvalidResult, SEA2aTaskInvalidState.\n- erp_devops.models.a2a.tasks.pending_skill_call.PendingSkillCall(BaseModel; extra='forbid', frozen=True): a write skill held until its caller confirms it.\n  ClassVar TASK_ID_PATTERN = re.compile(r'[0-9a-f]{32}').\n  Fields:\n    task_id: str (32 lowercase hexadecimal characters)\n    caller: erp_devops.models.assistant.tool_caller.ToolCaller\n    call: SkillCall (must be a new call, never an answer)\n  Exceptions (exceptions/pending_skill_call_exceptions.py): SEInvalidPendingSkillCallException first, then SEPendingSkillCallInvalidCall, SEPendingSkillCallInvalidCaller, SEPendingSkillCallInvalidTaskId.\nToolCaller (K16): erp_devops.models.assistant.tool_caller.ToolCaller(role: str, company_id: Optional[str] = None, user_id: Optional[str] = None), frozen.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/models/a2a/tasks -n 2`, `uv run ruff check backend/devops/src/erp_devops/models/a2a/tasks` and `uv run mypy backend/devops/src` pass.",
    "interface": "Package erp_devops.models.a2a.tasks. Each exception base is built like SEInvalidAuditEntryException of erp_devops.models.audit.exceptions.\n- erp_devops.models.a2a.tasks.enums.A2aTaskState (StrEnum, @unique): CANCELED='canceled', COMPLETED='completed', FAILED='failed', INPUT_REQUIRED='input-required', REJECTED='rejected'.\n- erp_devops.models.a2a.tasks.skill_call.SkillCall(BaseModel; extra='forbid', frozen=True): what one A2A message asks.\n  Fields:\n    skill: Optional[str] = None (fullmatch r'[a-z][a-z0-9_]*')\n    arguments: Dict[str, JsonValue] = {} (default_factory; None becomes {}; a non-mapping raises SESkillCallInvalidArguments)\n    task_id: Optional[str] = None (stripped token)\n    confirm: Optional[bool] = None (bool only)\n  model_validator(mode='after'): a call has exactly one of two shapes. A new call has skill set and task_id and confirm None. An answer to a held task has task_id and confirm set and skill None. Anything else raises SESkillCallInvalidShape.\n  Property is_answer -> bool: task_id is not None.\n  Exceptions (erp_devops.models.a2a.tasks.exceptions, file exceptions/skill_call_exceptions.py): SEInvalidSkillCallException first, then SESkillCallInvalidArguments, SESkillCallInvalidConfirm, SESkillCallInvalidShape, SESkillCallInvalidSkill, SESkillCallInvalidTaskId.\n- erp_devops.models.a2a.tasks.a2a_task.A2aTask(BaseModel; extra='forbid', frozen=True): the agent's answer to one message.\n  Fields:\n    id: str (stripped token)\n    state: A2aTaskState\n    message: Optional[str] = None (stripped, non-empty when given)\n    result: Optional[JsonValue] = None\n  Exceptions (exceptions/a2a_task_exceptions.py): SEInvalidA2aTaskException first, then SEA2aTaskInvalidId, SEA2aTaskInvalidMessage, SEA2aTaskInvalidResult, SEA2aTaskInvalidState.\n- erp_devops.models.a2a.tasks.pending_skill_call.PendingSkillCall(BaseModel; extra='forbid', frozen=True): a write skill held until its caller confirms it.\n  ClassVar TASK_ID_PATTERN = re.compile(r'[0-9a-f]{32}').\n  Fields:\n    task_id: str (32 lowercase hexadecimal characters)\n    caller: erp_devops.models.assistant.tool_caller.ToolCaller\n    call: SkillCall (must be a new call, never an answer)\n  Exceptions (exceptions/pending_skill_call_exceptions.py): SEInvalidPendingSkillCallException first, then SEPendingSkillCallInvalidCall, SEPendingSkillCallInvalidCaller, SEPendingSkillCallInvalidTaskId.\nToolCaller (K16): erp_devops.models.assistant.tool_caller.ToolCaller(role: str, company_id: Optional[str] = None, user_id: Optional[str] = None), frozen.",
    "wave": 3
  },
  {
    "id": "K19",
    "title": "Service: assistant tool rights, confirmation and audit",
    "agent": "implementer",
    "depends_on": [
      "K06",
      "K14",
      "K15",
      "K16"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/assistant_tool/__init__.py",
      "backend/devops/src/erp_devops/service/assistant_tool/assistant_tool_service.py",
      "backend/devops/src/erp_devops/service/assistant_tool/exceptions/__init__.py",
      "backend/devops/src/erp_devops/service/assistant_tool/exceptions/assistant_tool_errors.py"
    ],
    "brief": "Implement `AssistantToolService` of K06's tests, in the D576 entity shape (service/<entity>/<entity>_service.py, see docs/technical/architecture/service-and-repository-layers.md), on devops's own AuditingService, as AuditService and AgentRightsService do. It holds the rules every tool and skill follows. BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md) requires every capability within the user's rights. The MCP design page (docs/technical/interfaces/mcp.md) has read tools run directly, write tools confirmed, and every call audited with its caller. D411 (docs/specs/06-decisions/technical/d411-mcp-server-and-client.md), D412 (docs/specs/06-decisions/technical/d412-a2a-agents.md: the same tools and rules for every agent) and UC-F25-20 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md) also apply. Use match/case on ToolMethod. Logging:\n- DEBUG for decisions, INFO for each call audited, WARNING for each refusal, ERROR before raising SEAssistantToolRouteMissingError;\n- never log the company, the user or the arguments (AGENT.md 'Logging').\nThe family exceptions share exceptions/assistant_tool_errors.py, re-exported by exceptions/__init__.py. Rules: AGENT.md (sync methods before async in each banner section, logger last, Google docstrings, no `|` unions) and the layering of D438 (docs/specs/06-decisions/technical/d438-repository-layout.md): service imports storage and models only. Do not change the tests (TKT-19).\n\nInterface (the tests and the code meet on it): erp_devops.service.assistant_tool.assistant_tool_service.AssistantToolService(erp_devops.service.audit.auditing_service.AuditingService[ToolRule, str, NoPayload, NoPayload, ToolCaller]): the rights, confirmations and audit of the MCP tools and A2A skills (BR-F3-34).\n  __init__(self, catalog: ToolCatalog, store: StoreConfig, repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None). The repository defaults to AuditRepository(Path(store.audit_path), logger), as AuditService does. Attributes: catalog, store, audit, logger.\n  Sync public methods:\n    rules() -> List[ToolRule]: every rule of the catalogue, in its order.\n    visible(caller: ToolCaller) -> List[ToolRule]: the rules whose roles hold caller.role, in catalogue order.\n    needs_confirmation(rule: ToolRule) -> bool: False for ToolMethod.GET, True for POST, PUT, PATCH and DELETE (match/case).\n    check_routes(routes: Set[Tuple[ToolMethod, str]]) -> None: raises SEAssistantToolRouteMissingError when a rule's (method, path) is not in routes.\n    uncovered(routes: Set[Tuple[ToolMethod, str]]) -> List[str]: the sorted 'METHOD /path' of the routes whose path starts with '/v1/' and that are neither a rule's route nor in catalog.hidden.\n  Async public methods:\n    get(key: str) -> Optional[ToolRule]: the rule of that name, or None.\n    create(payload: NoPayload), update(key: str, change: NoPayload), delete(key: str), list(query: ToolCaller): each raises self._unsupported('<operation>'), an erp_devops SEOperationNotSupportedError.\n    authorise(caller: ToolCaller, name: str) -> ToolRule: for an unknown name, audits TOOL_CALLED REFUSED then raises SEAssistantToolUnknownError. When caller.role is not in rule.roles, audits TOOL_CALLED REFUSED then raises SEAssistantToolForbiddenError. Otherwise returns the rule and audits nothing.\n    audit_call(caller: ToolCaller, name: str, decision: AuditDecision) -> AuditEntry: records AuditKind.TOOL_CALLED through self._record(..., subject=<subject>, caller=caller.audit_label). The subject is the name when it fullmatches ToolRule.NAME_PATTERN and is at most ToolRule.NAME_MAX long, else 'unknown'.\n  Exceptions (erp_devops.service.assistant_tool.exceptions, file exceptions/assistant_tool_errors.py): SEAssistantToolError(Exception) is the base, then SEAssistantToolForbiddenError, SEAssistantToolRouteMissingError and SEAssistantToolUnknownError, each a subclass of SEAssistantToolError. The messages never quote the caller's company or user.\nUses:\n- ToolCatalog, ToolRule, ToolCaller and ToolMethod of erp_devops.models.assistant (K16);\n- AuditKind.TOOL_CALLED and AuditEntry.caller (K14), and AuditingService._record(..., caller=...) (K15);\n- erp_devops.models.store.store_config.StoreConfig(audit_path: str);\n- erp_devops.models.audit.enums.AuditDecision, erp_devops.models.base.no_payload.NoPayload, erp_devops.storage.audit.audit_repository.AuditRepository and erp_devops.models.audit.audit_query.AuditQuery.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/assistant_tool -n 2`, `uv run ruff check backend/devops/src/erp_devops/service/assistant_tool` and `uv run mypy backend/devops/src` pass.",
    "interface": "erp_devops.service.assistant_tool.assistant_tool_service.AssistantToolService(erp_devops.service.audit.auditing_service.AuditingService[ToolRule, str, NoPayload, NoPayload, ToolCaller]): the rights, confirmations and audit of the MCP tools and A2A skills (BR-F3-34).\n  __init__(self, catalog: ToolCatalog, store: StoreConfig, repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None). The repository defaults to AuditRepository(Path(store.audit_path), logger), as AuditService does. Attributes: catalog, store, audit, logger.\n  Sync public methods:\n    rules() -> List[ToolRule]: every rule of the catalogue, in its order.\n    visible(caller: ToolCaller) -> List[ToolRule]: the rules whose roles hold caller.role, in catalogue order.\n    needs_confirmation(rule: ToolRule) -> bool: False for ToolMethod.GET, True for POST, PUT, PATCH and DELETE (match/case).\n    check_routes(routes: Set[Tuple[ToolMethod, str]]) -> None: raises SEAssistantToolRouteMissingError when a rule's (method, path) is not in routes.\n    uncovered(routes: Set[Tuple[ToolMethod, str]]) -> List[str]: the sorted 'METHOD /path' of the routes whose path starts with '/v1/' and that are neither a rule's route nor in catalog.hidden.\n  Async public methods:\n    get(key: str) -> Optional[ToolRule]: the rule of that name, or None.\n    create(payload: NoPayload), update(key: str, change: NoPayload), delete(key: str), list(query: ToolCaller): each raises self._unsupported('<operation>'), an erp_devops SEOperationNotSupportedError.\n    authorise(caller: ToolCaller, name: str) -> ToolRule: for an unknown name, audits TOOL_CALLED REFUSED then raises SEAssistantToolUnknownError. When caller.role is not in rule.roles, audits TOOL_CALLED REFUSED then raises SEAssistantToolForbiddenError. Otherwise returns the rule and audits nothing.\n    audit_call(caller: ToolCaller, name: str, decision: AuditDecision) -> AuditEntry: records AuditKind.TOOL_CALLED through self._record(..., subject=<subject>, caller=caller.audit_label). The subject is the name when it fullmatches ToolRule.NAME_PATTERN and is at most ToolRule.NAME_MAX long, else 'unknown'.\n  Exceptions (erp_devops.service.assistant_tool.exceptions, file exceptions/assistant_tool_errors.py): SEAssistantToolError(Exception) is the base, then SEAssistantToolForbiddenError, SEAssistantToolRouteMissingError and SEAssistantToolUnknownError, each a subclass of SEAssistantToolError. The messages never quote the caller's company or user.\nUses:\n- ToolCatalog, ToolRule, ToolCaller and ToolMethod of erp_devops.models.assistant (K16);\n- AuditKind.TOOL_CALLED and AuditEntry.caller (K14), and AuditingService._record(..., caller=...) (K15);\n- erp_devops.models.store.store_config.StoreConfig(audit_path: str);\n- erp_devops.models.audit.enums.AuditDecision, erp_devops.models.base.no_payload.NoPayload, erp_devops.storage.audit.audit_repository.AuditRepository and erp_devops.models.audit.audit_query.AuditQuery.",
    "wave": 4
  },
  {
    "id": "K20",
    "title": "Storage: A2A task repository (in memory)",
    "agent": "implementer",
    "depends_on": [
      "K07",
      "K18"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/a2a_task/__init__.py",
      "backend/devops/src/erp_devops/storage/a2a_task/a2a_task_repository.py",
      "backend/devops/src/erp_devops/storage/a2a_task/exceptions/__init__.py",
      "backend/devops/src/erp_devops/storage/a2a_task/exceptions/a2a_task_storage_errors.py"
    ],
    "brief": "Implement `A2aTaskRepository` of K07's tests, in the D576 entity shape (storage/<entity>/<entity>_repository.py, see docs/technical/architecture/service-and-repository-layers.md), on devops's own BaseRepository (erp_devops.entities.repositories.base). It is an in-memory dict of the write skills held until their caller confirms them. Specs: D412 (docs/specs/06-decisions/technical/d412-a2a-agents.md), the A2A design page (docs/technical/interfaces/a2a.md), the MCP design page (docs/technical/interfaces/mcp.md: write tools ask confirmation). Its only public methods are the five of the base: update and list raise self._unsupported(...). Logging: log the task id, never the caller or the arguments, and log ERROR before raising SEA2aTaskStorageDuplicateError. Rules: AGENT.md (storage reads and writes only, logger last, sync before async, no attribute with a leading underscore) and the layering of D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). Do not change the tests (TKT-19).\n\nInterface (the tests and the code meet on it): erp_devops.storage.a2a_task.a2a_task_repository.A2aTaskRepository(erp_devops.entities.base_repository.BaseRepository[PendingSkillCall, str, PendingSkillCall, NoPayload, NoPayload]): keeps the held write skills in memory, by task id.\n  __init__(self, logger: Optional[Logger] = None). Attributes: records (Dict[str, PendingSkillCall]) and logger.\n  async create(payload: PendingSkillCall) -> PendingSkillCall: stores it under payload.task_id. A task id already held raises SEA2aTaskStorageDuplicateError.\n  async read(key: str) -> Optional[PendingSkillCall].\n  async delete(key: str) -> None: removes the record. An unknown key does nothing.\n  async update(key: str, change: NoPayload) and async list(query: NoPayload): raise self._unsupported('update') and self._unsupported('list') (SEOperationNotSupportedError).\n  Exceptions (erp_devops.storage.a2a_task.exceptions, file exceptions/a2a_task_storage_errors.py): SEA2aTaskStorageError(Exception) base, then SEA2aTaskStorageDuplicateError.\nModels: erp_devops.models.a2a.tasks.pending_skill_call.PendingSkillCall(task_id: str of 32 lowercase hex, caller: ToolCaller, call: SkillCall) (K18). erp_devops.models.assistant.tool_caller.ToolCaller(role, company_id=None, user_id=None) (K16). erp_devops.models.a2a.tasks.skill_call.SkillCall(skill=..., arguments={...}) (K18). erp_devops.models.base.no_payload.NoPayload.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/a2a_task -n 2`, `uv run ruff check backend/devops/src/erp_devops/storage/a2a_task` and `uv run mypy backend/devops/src` pass.",
    "interface": "erp_devops.storage.a2a_task.a2a_task_repository.A2aTaskRepository(erp_devops.entities.base_repository.BaseRepository[PendingSkillCall, str, PendingSkillCall, NoPayload, NoPayload]): keeps the held write skills in memory, by task id.\n  __init__(self, logger: Optional[Logger] = None). Attributes: records (Dict[str, PendingSkillCall]) and logger.\n  async create(payload: PendingSkillCall) -> PendingSkillCall: stores it under payload.task_id. A task id already held raises SEA2aTaskStorageDuplicateError.\n  async read(key: str) -> Optional[PendingSkillCall].\n  async delete(key: str) -> None: removes the record. An unknown key does nothing.\n  async update(key: str, change: NoPayload) and async list(query: NoPayload): raise self._unsupported('update') and self._unsupported('list') (SEOperationNotSupportedError).\n  Exceptions (erp_devops.storage.a2a_task.exceptions, file exceptions/a2a_task_storage_errors.py): SEA2aTaskStorageError(Exception) base, then SEA2aTaskStorageDuplicateError.\nModels: erp_devops.models.a2a.tasks.pending_skill_call.PendingSkillCall(task_id: str of 32 lowercase hex, caller: ToolCaller, call: SkillCall) (K18). erp_devops.models.assistant.tool_caller.ToolCaller(role, company_id=None, user_id=None) (K16). erp_devops.models.a2a.tasks.skill_call.SkillCall(skill=..., arguments={...}) (K18). erp_devops.models.base.no_payload.NoPayload.",
    "wave": 4
  },
  {
    "id": "K21",
    "title": "Service: A2A task service (hold a write skill until its caller confirms)",
    "agent": "implementer",
    "depends_on": [
      "K08",
      "K20"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/a2a_task/__init__.py",
      "backend/devops/src/erp_devops/service/a2a_task/a2a_task_service.py",
      "backend/devops/src/erp_devops/service/a2a_task/exceptions/__init__.py",
      "backend/devops/src/erp_devops/service/a2a_task/exceptions/a2a_task_errors.py"
    ],
    "brief": "Implement `A2aTaskService` of K08's tests, in the D576 entity shape (service/<entity>/<entity>_service.py), on devops's own BaseService (erp_devops.entities.services.base). It holds a write skill until the same caller confirms it, and refuses another caller exactly as an unknown task, so that no agent acts across companies or users. Specs: D412 (docs/specs/06-decisions/technical/d412-a2a-agents.md), the A2A design page (docs/technical/interfaces/a2a.md), the MCP design page (docs/technical/interfaces/mcp.md: write tools ask confirmation), BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md). Logging: INFO for each task held and taken (task id and skill name only), WARNING then raise for a refused take, never the caller's company, user or arguments. Rules: AGENT.md (sync before async, logger last, Google docstrings, grouped exceptions) and the layering of D438 (docs/specs/06-decisions/technical/d438-repository-layout.md): the service builds its own repository by default, so that api never imports storage. Do not change the tests (TKT-19).\n\nInterface (the tests and the code meet on it): erp_devops.service.a2a_task.a2a_task_service.A2aTaskService(erp_devops.entities.base_service.BaseService[A2aTask, str, PendingSkillCall, NoPayload, NoPayload]): holds a write skill until the same caller confirms it (D412, BR-F3-34).\n  __init__(self, repository: Optional[A2aTaskRepository] = None, logger: Optional[Logger] = None). The repository defaults to A2aTaskRepository(logger).\n  Async public methods:\n    get(key: str) -> Optional[A2aTask]: the INPUT_REQUIRED A2aTask of a held task, else None.\n    create(payload: PendingSkillCall) -> A2aTask: stores it and returns its INPUT_REQUIRED task.\n    update(key: str, change: NoPayload) and list(query: NoPayload): raise self._unsupported(...) (SEOperationNotSupportedError).\n    delete(key: str) -> None: forgets a held task.\n    hold(caller: ToolCaller, call: SkillCall) -> A2aTask: stores PendingSkillCall(task_id=uuid4().hex, caller=caller, call=call) and returns A2aTask(id=task_id, state=A2aTaskState.INPUT_REQUIRED, message=<one sentence asking to confirm the skill, naming it>).\n    take(caller: ToolCaller, task_id: str) -> SkillCall: returns the held call and forgets it. An unknown task, or one held for another caller (role, company_id or user_id differ), raises SEA2aTaskNotFoundError with the same message, and another caller's task stays held.\n  Exceptions (erp_devops.service.a2a_task.exceptions, file exceptions/a2a_task_errors.py): SEA2aTaskError(Exception) base, then SEA2aTaskNotFoundError.\nUses: A2aTaskRepository (K20), A2aTask, A2aTaskState, SkillCall and PendingSkillCall of erp_devops.models.a2a.tasks (K18), and ToolCaller (K16).",
    "wave": 5,
    "interface": "erp_devops.service.a2a_task.a2a_task_service.A2aTaskService(erp_devops.entities.base_service.BaseService[A2aTask, str, PendingSkillCall, NoPayload, NoPayload]): holds a write skill until the same caller confirms it (D412, BR-F3-34).\n  __init__(self, repository: Optional[A2aTaskRepository] = None, logger: Optional[Logger] = None). The repository defaults to A2aTaskRepository(logger).\n  Async public methods:\n    get(key: str) -> Optional[A2aTask]: the INPUT_REQUIRED A2aTask of a held task, else None.\n    create(payload: PendingSkillCall) -> A2aTask: stores it and returns its INPUT_REQUIRED task.\n    update(key: str, change: NoPayload) and list(query: NoPayload): raise self._unsupported(...) (SEOperationNotSupportedError).\n    delete(key: str) -> None: forgets a held task.\n    hold(caller: ToolCaller, call: SkillCall) -> A2aTask: stores PendingSkillCall(task_id=uuid4().hex, caller=caller, call=call) and returns A2aTask(id=task_id, state=A2aTaskState.INPUT_REQUIRED, message=<one sentence asking to confirm the skill, naming it>).\n    take(caller: ToolCaller, task_id: str) -> SkillCall: returns the held call and forgets it. An unknown task, or one held for another caller (role, company_id or user_id differ), raises SEA2aTaskNotFoundError with the same message, and another caller's task stays held.\n  Exceptions (erp_devops.service.a2a_task.exceptions, file exceptions/a2a_task_errors.py): SEA2aTaskError(Exception) base, then SEA2aTaskNotFoundError.\nUses: A2aTaskRepository (K20), A2aTask, A2aTaskState, SkillCall and PendingSkillCall of erp_devops.models.a2a.tasks (K18), and ToolCaller (K16).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/a2a_task -n 2`, `uv run ruff check backend/devops/src/erp_devops/service/a2a_task` and `uv run mypy backend/devops/src` pass."
  },
  {
    "id": "K22",
    "title": "API: route dispatcher and tool schema builder",
    "agent": "implementer",
    "depends_on": [
      "K09",
      "K16",
      "K19"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/tools/__init__.py",
      "backend/devops/src/erp_devops/api/tools/route_dispatcher.py",
      "backend/devops/src/erp_devops/api/tools/tool_schema_builder.py"
    ],
    "brief": "Implement `ToolSchemaBuilder` and `RouteDispatcher` of K09's tests in the new package `erp_devops.api.tools`. The tools are built from the service's own OpenAPI document. Each call runs the route in-process with the caller's headers, so that the route's RoleGuard and company checks apply, as the MCP design page (docs/technical/interfaces/mcp.md) says: tools generated from each service's OpenAPI and filtered by rights. D411 (docs/specs/06-decisions/technical/d411-mcp-server-and-client.md), BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md) and the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md) also apply. httpx is already a dependency of the service. The two classes share no public method name. Logging:\n- DEBUG for the route called and its status, ERROR before raising and for dispatch before attach;\n- never log the arguments, the body or the headers.\nRules: AGENT.md (one class per file, no module-level code, logger last, sync before async, Google docstrings, no `|` unions) and the layering of D438 (docs/specs/06-decisions/technical/d438-repository-layout.md): api imports service and models, never storage. Do not change the tests (TKT-19).\n\nInterface (the tests and the code meet on it): erp_devops.api.tools.tool_schema_builder.ToolSchemaBuilder: the input schemas of the tools, from the application's OpenAPI document.\n  __init__(self, openapi: Dict[str, JsonValue], logger: Optional[Logger] = None).\n  routes() -> Set[Tuple[ToolMethod, str]]: every (method, path) of openapi['paths'] whose method is a ToolMethod (the document's lower-case keys, upper-cased).\n  input_schema(rule: ToolRule) -> Dict[str, JsonValue]: returns {'type': 'object', 'properties': {...}, 'required': [...], 'additionalProperties': False}. The properties are:\n    - one per path parameter (required), with its schema;\n    - one per query parameter (required as the document says), with its schema;\n    - when the operation has an application/json requestBody, a 'body' property with that schema (required when the body is).\n  Every '#/components/schemas/X' $ref is rewritten to '#/$defs/X', and the components it references are copied under '$defs', transitively. A rule whose route is not in the document raises erp_devops.service.assistant_tool.exceptions.SEAssistantToolRouteMissingError.\nerp_devops.api.tools.route_dispatcher.RouteDispatcher: calls a tool's route in-process with the caller's headers, so that the route applies its own rights and company checks.\n  BASE_URL: ClassVar[str] = 'http://devops.internal'.\n  __init__(self, logger: Optional[Logger] = None). Attribute: application (Optional[ASGIApp]) = None.\n  attach(application: ASGIApp) -> None.\n  async dispatch(rule: ToolRule, caller: ToolCaller, arguments: Dict[str, JsonValue]) -> Tuple[int, JsonValue]:\n    - fills the {name} placeholders of rule.path from arguments, URL-quoted;\n    - sends the other arguments except 'body' as the query string, repeating lists;\n    - for POST, PUT and PATCH, sends arguments['body'] as JSON;\n    - sends caller.forwarded_headers() as the headers;\n    - uses httpx.AsyncClient(transport=httpx.ASGITransport(app=application), base_url=BASE_URL), and runs no lifespan.\n  It returns the HTTP status and the parsed JSON body: None for an empty body, the text for a body that is not JSON. A missing path argument answers (422, {'detail': \"Missing argument: '<name>'.\"}) without calling the route. Before attach, it answers (503, {'detail': 'The application is not attached yet.'}) and logs an ERROR.\nTest support, written by K09 and imported by K10, K11 and K13:\n  tests.support.tool_app.stand_in_tool_app.StandInToolApp: __init__(self) builds its attributes:\n    application: a FastAPI whose endpoints are methods of the class (no nested functions), each route tagged 'Things':\n      - GET /v1/things: the things of the X-Company-Id company;\n      - GET /v1/things/{number}: one thing, 404 for another company's or an unknown number;\n      - POST /v1/things: body {'title': str}, answers 201 and appends the body to `created`;\n      - DELETE /v1/things/{number}: answers 204 and appends the number to `deleted`;\n      - GET /v1/health: to be hidden.\n    created: List[Dict[str, JsonValue]] and deleted: List[int].\n    Things 1 (company 'C-acme') and 2 (company 'C-other') are seeded.\n  catalog() -> ToolCatalog, with hidden ['GET /v1/health'] and these rules:\n    - list_things: GET /v1/things, roles owner and administrator;\n    - thing_status: GET /v1/things/{number}, roles owner and administrator;\n    - create_thing: POST /v1/things, role owner;\n    - delete_thing: DELETE /v1/things/{number}, role maintainer.\n  tests.support.live.live_app_server.LiveAppServer: __init__(self, application: ASGIApp). A context manager: __enter__ returns self once uvicorn serves the application on 127.0.0.1 and a free port, in a background thread with the lifespan on; __exit__ makes it exit and joins the thread. Attribute url: str, e.g. 'http://127.0.0.1:54321'. It has no start, stop or run method (AGENT.md lifecycle rule).\nModels: ToolRule, ToolCatalog, ToolCaller and ToolMethod of erp_devops.models.assistant (K16).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/api/tools/test_route_dispatcher.py backend/devops/tests/api/tools/test_tool_schema_builder.py -n 2`, `uv run ruff check backend/devops/src/erp_devops/api/tools` and `uv run mypy backend/devops/src` pass.",
    "interface": "erp_devops.api.tools.tool_schema_builder.ToolSchemaBuilder: the input schemas of the tools, from the application's OpenAPI document.\n  __init__(self, openapi: Dict[str, JsonValue], logger: Optional[Logger] = None).\n  routes() -> Set[Tuple[ToolMethod, str]]: every (method, path) of openapi['paths'] whose method is a ToolMethod (the document's lower-case keys, upper-cased).\n  input_schema(rule: ToolRule) -> Dict[str, JsonValue]: returns {'type': 'object', 'properties': {...}, 'required': [...], 'additionalProperties': False}. The properties are:\n    - one per path parameter (required), with its schema;\n    - one per query parameter (required as the document says), with its schema;\n    - when the operation has an application/json requestBody, a 'body' property with that schema (required when the body is).\n  Every '#/components/schemas/X' $ref is rewritten to '#/$defs/X', and the components it references are copied under '$defs', transitively. A rule whose route is not in the document raises erp_devops.service.assistant_tool.exceptions.SEAssistantToolRouteMissingError.\nerp_devops.api.tools.route_dispatcher.RouteDispatcher: calls a tool's route in-process with the caller's headers, so that the route applies its own rights and company checks.\n  BASE_URL: ClassVar[str] = 'http://devops.internal'.\n  __init__(self, logger: Optional[Logger] = None). Attribute: application (Optional[ASGIApp]) = None.\n  attach(application: ASGIApp) -> None.\n  async dispatch(rule: ToolRule, caller: ToolCaller, arguments: Dict[str, JsonValue]) -> Tuple[int, JsonValue]:\n    - fills the {name} placeholders of rule.path from arguments, URL-quoted;\n    - sends the other arguments except 'body' as the query string, repeating lists;\n    - for POST, PUT and PATCH, sends arguments['body'] as JSON;\n    - sends caller.forwarded_headers() as the headers;\n    - uses httpx.AsyncClient(transport=httpx.ASGITransport(app=application), base_url=BASE_URL), and runs no lifespan.\n  It returns the HTTP status and the parsed JSON body: None for an empty body, the text for a body that is not JSON. A missing path argument answers (422, {'detail': \"Missing argument: '<name>'.\"}) without calling the route. Before attach, it answers (503, {'detail': 'The application is not attached yet.'}) and logs an ERROR.\nTest support, written by K09 and imported by K10, K11 and K13:\n  tests.support.tool_app.stand_in_tool_app.StandInToolApp: __init__(self) builds its attributes:\n    application: a FastAPI whose endpoints are methods of the class (no nested functions), each route tagged 'Things':\n      - GET /v1/things: the things of the X-Company-Id company;\n      - GET /v1/things/{number}: one thing, 404 for another company's or an unknown number;\n      - POST /v1/things: body {'title': str}, answers 201 and appends the body to `created`;\n      - DELETE /v1/things/{number}: answers 204 and appends the number to `deleted`;\n      - GET /v1/health: to be hidden.\n    created: List[Dict[str, JsonValue]] and deleted: List[int].\n    Things 1 (company 'C-acme') and 2 (company 'C-other') are seeded.\n  catalog() -> ToolCatalog, with hidden ['GET /v1/health'] and these rules:\n    - list_things: GET /v1/things, roles owner and administrator;\n    - thing_status: GET /v1/things/{number}, roles owner and administrator;\n    - create_thing: POST /v1/things, role owner;\n    - delete_thing: DELETE /v1/things/{number}, role maintainer.\n  tests.support.live.live_app_server.LiveAppServer: __init__(self, application: ASGIApp). A context manager: __enter__ returns self once uvicorn serves the application on 127.0.0.1 and a free port, in a background thread with the lifespan on; __exit__ makes it exit and joins the thread. Attribute url: str, e.g. 'http://127.0.0.1:54321'. It has no start, stop or run method (AGENT.md lifecycle rule).\nModels: ToolRule, ToolCatalog, ToolCaller and ToolMethod of erp_devops.models.assistant (K16).",
    "wave": 5
  },
  {
    "id": "K23",
    "title": "API: MCP server base and the assistant MCP server",
    "agent": "implementer",
    "depends_on": [
      "K10",
      "K19",
      "K22"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/mcp/mcp_server.py",
      "backend/devops/src/erp_devops/api/copy_mcp_servers/copy_mcp_server.py",
      "backend/devops/src/erp_devops/api/mcp/assistant_mcp_server.py"
    ],
    "brief": "Implement K10's tests in three steps:\n- Add the abstract base `McpServer` (api/mcp/mcp_server.py). The two MCP servers share asgi_app, lifespan and call_tool, so they share a base (AGENT.md 'File shape').\n- Make the existing `CopyMcpServer` subclass it, with no change of behaviour: tests/api/mcp/test_copy_mcp_server.py must still pass.\n- Implement `AssistantMcpServer` on the SDK's low-level server (mcp.server.lowlevel.Server) and a stateful StreamableHTTPSessionManager, so that MCP elicitation reaches the client.\nThe pinned mcp package is 1.30 (mcp>=1.9,<2 in backend/devops/pyproject.toml); use its elicitation API through the request context's session, and its client-capability check. Read the caller from the HTTP request of the request context (server.request_context.request). Specs:\n- BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md);\n- UC-F25-20 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md);\n- D411 (docs/specs/06-decisions/technical/d411-mcp-server-and-client.md);\n- the MCP design page (docs/technical/interfaces/mcp.md: read tools run directly, write tools ask confirmation through MCP elicitation, every call audited with its caller);\n- the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md, 'MCP tools').\nThe server holds no business rule: rights, confirmation need and audit come from AssistantToolService (AGENT.md 'Layout'). Logging:\n- INFO for each tool answered, WARNING for each refusal or unconfirmed call;\n- log only the tool name and the kind of failure, never the arguments, the company, the user or the answer.\nRules: AGENT.md (one class per file, no nested functions, no attribute with a leading underscore except where the SDK owns the name, sync before async, logger last, Google docstrings) and the layering of D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). Do not change the tests (TKT-19).\n\nInterface (the tests and the code meet on it): erp_devops.api.mcp.mcp_server.McpServer(ABC): the base of the service's MCP servers, which share asgi_app, lifespan and call_tool.\n  abstract asgi_app() -> ASGIApp\n  abstract lifespan() -> AbstractAsyncContextManager[None]\n  abstract async call_tool(name: str, arguments: Dict[str, JsonValue]) -> Sequence[mcp.types.ContentBlock]\nerp_devops.api.mcp.copy_mcp_server.CopyMcpServer(McpServer): its behaviour is unchanged; it is now a subclass.\nerp_devops.api.mcp.assistant_mcp_server.AssistantMcpServer(McpServer): every F25 action as an MCP tool, within the caller's roles (BR-F3-34, D411).\n  NAME: ClassVar[str] = 'simpleerp-devops'.\n  CONFIRM_SCHEMA: ClassVar[Dict[str, JsonValue]] = {'type': 'object', 'properties': {'confirm': {'type': 'boolean', 'title': 'Confirm'}}, 'required': ['confirm']}.\n  __init__(self, tools: AssistantToolService, dispatcher: RouteDispatcher, logger: Optional[Logger] = None). Attributes:\n    tools, dispatcher and logger;\n    schemas (Optional[ToolSchemaBuilder]) = None;\n    server: an mcp.server.lowlevel.Server;\n    session_manager: an mcp.server.streamable_http_manager.StreamableHTTPSessionManager(app=server, stateless=False), stateful so that elicitation reaches the client.\n  use_schemas(schemas: ToolSchemaBuilder) -> None.\n  asgi_app() -> ASGIApp: the streamable HTTP endpoint (self.handle), mounted by the application at '/assistant/mcp'. Clients post to '/assistant/mcp/'.\n  lifespan() -> AbstractAsyncContextManager[None]: session_manager.run().\n  async list_tools() -> List[mcp.types.Tool]: the caller is ToolCaller.from_headers(<headers of the HTTP request of the MCP call>). With no role, or a blank one, it lists nothing. Otherwise it lists one Tool per tools.visible(caller): name=rule.name, description=rule.description, inputSchema=schemas.input_schema(rule), annotations=ToolAnnotations(readOnlyHint=(method is GET), destructiveHint=(method is DELETE)). Before use_schemas it lists nothing and logs a WARNING.\n  async call_tool(name: str, arguments: Dict[str, JsonValue]) -> Sequence[ContentBlock]:\n    1. It reads the caller from the headers. SEInvalidToolCallerException becomes ToolError('Refused: ...').\n    2. rule = await tools.authorise(caller, name). SEAssistantToolError becomes ToolError('Refused: ...').\n    3. When tools.needs_confirmation(rule), it asks the user through MCP elicitation, with CONFIRM_SCHEMA and a message naming the tool and its arguments. Only action 'accept' with confirm true goes on. A decline, a cancel, confirm false, or a client without the elicitation capability audits TOOL_CALLED REFUSED (tools.audit_call) and raises ToolError('Not confirmed: ...'), and the route is never called.\n    4. status, body = await dispatcher.dispatch(rule, caller, arguments). A status of 400 or more audits REFUSED and raises ToolError('Refused: the service answered <status>.' plus the problem's detail when there is one). Otherwise it audits ALLOWED and returns [TextContent(type='text', text=json.dumps(body))].\n    Every refusal is a tool error result (isError true), never an HTTP error.\n  async handle(scope: Scope, receive: Receive, send: Send) -> None: hands the request to session_manager.handle_request.\nCallers identify themselves with the ToolCaller headers X-SimpleERP-Role, X-Company-Id and X-User-Id, and the dispatcher forwards them to the route.\nUses:\n- AssistantToolService and its exceptions (K19);\n- RouteDispatcher and ToolSchemaBuilder (K22);\n- the test support of K09: tests.support.tool_app.stand_in_tool_app.StandInToolApp (attributes application, created, deleted; catalog() with list_things, thing_status, create_thing, delete_thing, hidden 'GET /v1/health'; things 1 of 'C-acme' and 2 of 'C-other') and tests.support.live.live_app_server.LiveAppServer(application), a context manager with url.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/api/mcp -n 2`, `uv run ruff check backend/devops/src/erp_devops/api/mcp` and `uv run mypy backend/devops/src` pass.",
    "interface": "erp_devops.api.mcp.mcp_server.McpServer(ABC): the base of the service's MCP servers, which share asgi_app, lifespan and call_tool.\n  abstract asgi_app() -> ASGIApp\n  abstract lifespan() -> AbstractAsyncContextManager[None]\n  abstract async call_tool(name: str, arguments: Dict[str, JsonValue]) -> Sequence[mcp.types.ContentBlock]\nerp_devops.api.mcp.copy_mcp_server.CopyMcpServer(McpServer): its behaviour is unchanged; it is now a subclass.\nerp_devops.api.mcp.assistant_mcp_server.AssistantMcpServer(McpServer): every F25 action as an MCP tool, within the caller's roles (BR-F3-34, D411).\n  NAME: ClassVar[str] = 'simpleerp-devops'.\n  CONFIRM_SCHEMA: ClassVar[Dict[str, JsonValue]] = {'type': 'object', 'properties': {'confirm': {'type': 'boolean', 'title': 'Confirm'}}, 'required': ['confirm']}.\n  __init__(self, tools: AssistantToolService, dispatcher: RouteDispatcher, logger: Optional[Logger] = None). Attributes:\n    tools, dispatcher and logger;\n    schemas (Optional[ToolSchemaBuilder]) = None;\n    server: an mcp.server.lowlevel.Server;\n    session_manager: an mcp.server.streamable_http_manager.StreamableHTTPSessionManager(app=server, stateless=False), stateful so that elicitation reaches the client.\n  use_schemas(schemas: ToolSchemaBuilder) -> None.\n  asgi_app() -> ASGIApp: the streamable HTTP endpoint (self.handle), mounted by the application at '/assistant/mcp'. Clients post to '/assistant/mcp/'.\n  lifespan() -> AbstractAsyncContextManager[None]: session_manager.run().\n  async list_tools() -> List[mcp.types.Tool]: the caller is ToolCaller.from_headers(<headers of the HTTP request of the MCP call>). With no role, or a blank one, it lists nothing. Otherwise it lists one Tool per tools.visible(caller): name=rule.name, description=rule.description, inputSchema=schemas.input_schema(rule), annotations=ToolAnnotations(readOnlyHint=(method is GET), destructiveHint=(method is DELETE)). Before use_schemas it lists nothing and logs a WARNING.\n  async call_tool(name: str, arguments: Dict[str, JsonValue]) -> Sequence[ContentBlock]:\n    1. It reads the caller from the headers. SEInvalidToolCallerException becomes ToolError('Refused: ...').\n    2. rule = await tools.authorise(caller, name). SEAssistantToolError becomes ToolError('Refused: ...').\n    3. When tools.needs_confirmation(rule), it asks the user through MCP elicitation, with CONFIRM_SCHEMA and a message naming the tool and its arguments. Only action 'accept' with confirm true goes on. A decline, a cancel, confirm false, or a client without the elicitation capability audits TOOL_CALLED REFUSED (tools.audit_call) and raises ToolError('Not confirmed: ...'), and the route is never called.\n    4. status, body = await dispatcher.dispatch(rule, caller, arguments). A status of 400 or more audits REFUSED and raises ToolError('Refused: the service answered <status>.' plus the problem's detail when there is one). Otherwise it audits ALLOWED and returns [TextContent(type='text', text=json.dumps(body))].\n    Every refusal is a tool error result (isError true), never an HTTP error.\n  async handle(scope: Scope, receive: Receive, send: Send) -> None: hands the request to session_manager.handle_request.\nCallers identify themselves with the ToolCaller headers X-SimpleERP-Role, X-Company-Id and X-User-Id, and the dispatcher forwards them to the route.\nUses:\n- AssistantToolService and its exceptions (K19);\n- RouteDispatcher and ToolSchemaBuilder (K22);\n- the test support of K09: tests.support.tool_app.stand_in_tool_app.StandInToolApp (attributes application, created, deleted; catalog() with list_things, thing_status, create_thing, delete_thing, hidden 'GET /v1/health'; things 1 of 'C-acme' and 2 of 'C-other') and tests.support.live.live_app_server.LiveAppServer(application), a context manager with url.",
    "wave": 6
  },
  {
    "id": "K24",
    "title": "API: A2A router (agent card and message/send)",
    "agent": "implementer",
    "depends_on": [
      "K11",
      "K17",
      "K18",
      "K19",
      "K21",
      "K22"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/a2a/__init__.py",
      "backend/devops/src/erp_devops/api/a2a/a2a_router.py"
    ],
    "brief": "Implement `A2aRouter` of K11's tests in the new package `erp_devops.api.a2a`, as a class with a `router` APIRouter, in the shape of the class routers of backend/devops/src/erp_devops/api/v1/ (e.g. costs/costs_router.py). It serves:\n- the agent card at /.well-known/agent-card.json;\n- JSON-RPC 2.0 'message/send' at /a2a, both with include_in_schema=False.\nIt uses the same AssistantToolService rules and the same RouteDispatcher as MCP: D412 asks for the same tools and rules for every agent. Specs:\n- D412 (docs/specs/06-decisions/technical/d412-a2a-agents.md);\n- the A2A design page (docs/technical/interfaces/a2a.md: tasks run with the caller's rights, no agent acts across companies);\n- the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md, 'A2A skills');\n- BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md);\n- the MCP design page (docs/technical/interfaces/mcp.md: write tools ask confirmation, every call audited).\nThe router holds no business rule (AGENT.md 'Layout'). Build the task's JSON from A2aTask in a helper method. Use match/case on A2aTaskState where it branches. Logging: INFO for each task answered with its state, WARNING for each refusal or JSON-RPC error, never the arguments, the company or the user. Rules: AGENT.md (no module-level code in this class-router shape, logger last, sync before async, Google docstrings) and the layering of D438 (docs/specs/06-decisions/technical/d438-repository-layout.md): api imports service and models, never storage. Do not change the tests (TKT-19).\n\nInterface (the tests and the code meet on it): erp_devops.api.a2a.a2a_router.A2aRouter: the DevOps agents as A2A agents of the hosted edition (D412), on the same tools and rules as MCP.\n  ClassVars: AGENT_NAME = 'SimpleERP DevOps agents', AGENT_DESCRIPTION (str), AGENT_VERSION = '0.1.0', CARD_PATH = '/.well-known/agent-card.json', RPC_PATH = '/a2a'.\n  __init__(self, tools: AssistantToolService, tasks: A2aTaskService, dispatcher: RouteDispatcher, logger: Optional[Logger] = None). Attribute router: an APIRouter whose two routes have include_in_schema=False and tags ['A2A'].\n  GET /.well-known/agent-card.json: answers 200 with AgentCard.model_dump(by_alias=True, mode='json'). Its url is str(request.base_url) without the trailing slash, followed by RPC_PATH. It has one AgentSkill per tools.rules(): id=rule.name, name=rule.name, description=rule.description, tags=[rule.method.value.lower()].\n  POST /a2a: JSON-RPC 2.0, always HTTP 200.\n    Errors: a body that is not a JSON-RPC 2.0 request gets error -32600. A method other than 'message/send' gets -32601. params.message.parts without a part {'kind': 'data', 'data': {...}}, or data that makes no valid SkillCall, gets -32602.\n    The call is SkillCall(skill=data.get('skill'), arguments=data.get('arguments', {}), confirm=data.get('confirm'), task_id=params.message.get('taskId')).\n    The caller is ToolCaller.from_headers(request.headers). SEInvalidToolCallerException gives a REJECTED task.\n    The result is {'kind': 'task', 'id': <task id>, 'contextId': <task id>, 'status': {'state': <A2aTaskState value>, 'message': {'kind': 'message', 'role': 'agent', 'messageId': <uuid4 hex>, 'parts': [{'kind': 'text', 'text': <task message>}]}}, 'artifacts': [{'artifactId': <uuid4 hex>, 'parts': [{'kind': 'data', 'data': <result>}]}]}. 'artifacts' is present only when the result is not None, and status.message only when there is a message.\n  Flow of a new call:\n    - rule = await tools.authorise(caller, skill); SEAssistantToolError gives REJECTED;\n    - a write (tools.needs_confirmation(rule)) calls await tasks.hold(caller, call) and answers its INPUT_REQUIRED task, without calling the route;\n    - a read calls the dispatcher. A status of 400 or more gives FAILED, with the detail as message, and audits REFUSED. Otherwise it gives COMPLETED with result = body, and audits ALLOWED (tools.audit_call).\n    - The id of a task that is not held is uuid4().hex.\n  Flow of an answer (task_id set):\n    - call = await tasks.take(caller, task_id); SEA2aTaskNotFoundError gives REJECTED;\n    - confirm false gives CANCELED, audits REFUSED, and calls no route;\n    - confirm true authorises again, dispatches, and answers COMPLETED or FAILED as above, with the same task id.\nUses:\n- AgentCard and AgentSkill of erp_devops.models.a2a.cards (K17);\n- A2aTask, A2aTaskState and SkillCall of erp_devops.models.a2a.tasks (K18);\n- ToolCaller (K16), AssistantToolService (K19), A2aTaskService and SEA2aTaskNotFoundError (K21), RouteDispatcher (K22);\n- the test support of K09: tests.support.tool_app.stand_in_tool_app.StandInToolApp (application, created, deleted, catalog() with list_things, thing_status, create_thing, delete_thing; things 1 of 'C-acme' and 2 of 'C-other').",
    "done_when": "`uv run --package devops pytest backend/devops/tests/api/a2a -n 2`, `uv run ruff check backend/devops/src/erp_devops/api/a2a` and `uv run mypy backend/devops/src` pass.",
    "interface": "erp_devops.api.a2a.a2a_router.A2aRouter: the DevOps agents as A2A agents of the hosted edition (D412), on the same tools and rules as MCP.\n  ClassVars: AGENT_NAME = 'SimpleERP DevOps agents', AGENT_DESCRIPTION (str), AGENT_VERSION = '0.1.0', CARD_PATH = '/.well-known/agent-card.json', RPC_PATH = '/a2a'.\n  __init__(self, tools: AssistantToolService, tasks: A2aTaskService, dispatcher: RouteDispatcher, logger: Optional[Logger] = None). Attribute router: an APIRouter whose two routes have include_in_schema=False and tags ['A2A'].\n  GET /.well-known/agent-card.json: answers 200 with AgentCard.model_dump(by_alias=True, mode='json'). Its url is str(request.base_url) without the trailing slash, followed by RPC_PATH. It has one AgentSkill per tools.rules(): id=rule.name, name=rule.name, description=rule.description, tags=[rule.method.value.lower()].\n  POST /a2a: JSON-RPC 2.0, always HTTP 200.\n    Errors: a body that is not a JSON-RPC 2.0 request gets error -32600. A method other than 'message/send' gets -32601. params.message.parts without a part {'kind': 'data', 'data': {...}}, or data that makes no valid SkillCall, gets -32602.\n    The call is SkillCall(skill=data.get('skill'), arguments=data.get('arguments', {}), confirm=data.get('confirm'), task_id=params.message.get('taskId')).\n    The caller is ToolCaller.from_headers(request.headers). SEInvalidToolCallerException gives a REJECTED task.\n    The result is {'kind': 'task', 'id': <task id>, 'contextId': <task id>, 'status': {'state': <A2aTaskState value>, 'message': {'kind': 'message', 'role': 'agent', 'messageId': <uuid4 hex>, 'parts': [{'kind': 'text', 'text': <task message>}]}}, 'artifacts': [{'artifactId': <uuid4 hex>, 'parts': [{'kind': 'data', 'data': <result>}]}]}. 'artifacts' is present only when the result is not None, and status.message only when there is a message.\n  Flow of a new call:\n    - rule = await tools.authorise(caller, skill); SEAssistantToolError gives REJECTED;\n    - a write (tools.needs_confirmation(rule)) calls await tasks.hold(caller, call) and answers its INPUT_REQUIRED task, without calling the route;\n    - a read calls the dispatcher. A status of 400 or more gives FAILED, with the detail as message, and audits REFUSED. Otherwise it gives COMPLETED with result = body, and audits ALLOWED (tools.audit_call).\n    - The id of a task that is not held is uuid4().hex.\n  Flow of an answer (task_id set):\n    - call = await tasks.take(caller, task_id); SEA2aTaskNotFoundError gives REJECTED;\n    - confirm false gives CANCELED, audits REFUSED, and calls no route;\n    - confirm true authorises again, dispatches, and answers COMPLETED or FAILED as above, with the same task id.\nUses:\n- AgentCard and AgentSkill of erp_devops.models.a2a.cards (K17);\n- A2aTask, A2aTaskState and SkillCall of erp_devops.models.a2a.tasks (K18);\n- ToolCaller (K16), AssistantToolService (K19), A2aTaskService and SEA2aTaskNotFoundError (K21), RouteDispatcher (K22);\n- the test support of K09: tests.support.tool_app.stand_in_tool_app.StandInToolApp (application, created, deleted, catalog() with list_things, thing_status, create_thing, delete_thing; things 1 of 'C-acme' and 2 of 'C-other').",
    "wave": 6
  },
  {
    "id": "K25",
    "title": "Catalogue: every F25 action as a tool (conf/catalogs/assistant_tools.yaml)",
    "agent": "implementer",
    "depends_on": [
      "K13",
      "K16",
      "K19",
      "K22"
    ],
    "files": [
      "backend/devops/conf/catalogs/assistant_tools.yaml"
    ],
    "brief": "Write the data file `backend/devops/conf/catalogs/assistant_tools.yaml`: the ToolCatalog of every route under /v1/ of the devops application. Data is never hard-coded in Python (AGENT.md 'Data and enums'). Steps:\n- List the routes from `AppFactory(DevopsConfig(...)).build().openapi()['paths']`, as K13's coverage test does.\n- Give each route one tool: a snake_case name saying the action, the method, the path, a one-sentence description in plain British English for the AI assistant, and its roles.\n- An agent route keeps exactly the roles its RoleGuard allows (read each router of backend/devops/src/erp_devops/api/v1/).\n- The customer tools of UC-F25-20 have the roles ['owner', 'administrator'] (the personas of UC-F25-20): report_request (POST /v1/intake/requests), and my_requests, request_status, public_requests, vote, withdraw_vote, factory_offer and answer_factory_offer. Map these seven to the routes T1.26 merged for the caller's requests, one request's status, the public declined requests, the vote and its withdrawal, the feature-factory offer and the answer to it. Read T1.26's routers under backend/devops/src/erp_devops/api/v1/.\n- A route served by no role guard and not a customer action, if any, gets the narrowest roles its use case states, recorded in a YAML comment.\n- hidden holds only 'GET /v1/health'.\nSpecs:\n- BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md: every capability reachable within rights);\n- the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md, 'MCP tools');\n- UC-F25-20 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md);\n- UC-F25-14 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md);\n- UC-F25-16 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md);\n- UC-F25-24 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md);\n- BR-F25-10 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md);\n- BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md);\n- E-F25-01 (docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md);\n- the MCP design page (docs/technical/interfaces/mcp.md: each tool's description is generated and tested).\nInvent no role or route (TKT-8). Report any route whose roles the specifications do not settle. Do not change the tests (TKT-19).\n\nInterface (the tests and the code meet on it): erp_devops.api.app_factory.AppFactory (existing) gets two new ClassVars: TOOLS_FILE = 'assistant_tools.yaml', beside error_codes.yaml in conf/catalogs/, and ASSISTANT_MCP_PATH = '/assistant/mcp'. build() also:\n  - loads ToolCatalog.load(<catalogue folder>/TOOLS_FILE), the folder found through _locate like the sanitiser catalogue's;\n  - builds AssistantToolService(catalog, self.config.store, logger=self.logger), RouteDispatcher(self.logger), AssistantMcpServer(tools, dispatcher, self.logger), A2aTaskService(logger=self.logger) and A2aRouter(tools, tasks, dispatcher, self.logger);\n  - passes both MCP servers to AppLifespan(self.logger, mcp_server, assistant_server);\n  - stores application.state.assistant_tool_service, application.state.assistant_mcp_server and application.state.a2a_task_service;\n  - includes A2aRouter.router (GET /.well-known/agent-card.json and POST /a2a, both out of the OpenAPI document), and mounts the assistant server at ASSISTANT_MCP_PATH before the copy server's '/mcp';\n  - last: schemas = ToolSchemaBuilder(application.openapi(), self.logger); tools.check_routes(schemas.routes()), whose SEAssistantToolRouteMissingError stops the build; assistant_server.use_schemas(schemas); dispatcher.attach(application).\nerp_devops.api.app_lifespan.AppLifespan.__init__(self, logger: Optional[Logger] = None, mcp_server: Optional[McpServer] = None, assistant_server: Optional[McpServer] = None): enters the lifespan() of every server given, for the life of the application.\nbackend/devops/conf/catalogs/assistant_tools.yaml is the ToolCatalog of every route under /v1/ of the application:\n  - tools: one per F25 action;\n  - hidden: only 'GET /v1/health'.\n  The UC-F25-20 tools are, each with roles ['owner', 'administrator']:\n    - report_request: POST /v1/intake/requests;\n    - my_requests, request_status, public_requests, vote, withdraw_vote, factory_offer and answer_factory_offer: the routes T1.26 serves for the caller's requests, a request's status, the public declined requests, the vote and its withdrawal, the feature-factory offer and its answer.\n  The agent routes keep the roles their RoleGuard allows.\nThe acceptance tests call tools by these names only, never by path.\nUses:\n- ToolCatalog (K16), AssistantToolService and SEAssistantToolRouteMissingError (K19);\n- RouteDispatcher and ToolSchemaBuilder (K22);\n- McpServer and AssistantMcpServer (K23), A2aRouter (K24), A2aTaskService (K21);\n- erp_devops.models.config.devops_config.DevopsConfig.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/api/assistant/test_tool_catalog_coverage.py -n 2` passes: the catalogue loads, check_routes passes and uncovered() is empty.",
    "interface": "erp_devops.api.app_factory.AppFactory (existing) gets two new ClassVars: TOOLS_FILE = 'assistant_tools.yaml', beside error_codes.yaml in conf/catalogs/, and ASSISTANT_MCP_PATH = '/assistant/mcp'. build() also:\n  - loads ToolCatalog.load(<catalogue folder>/TOOLS_FILE), the folder found through _locate like the sanitiser catalogue's;\n  - builds AssistantToolService(catalog, self.config.store, logger=self.logger), RouteDispatcher(self.logger), AssistantMcpServer(tools, dispatcher, self.logger), A2aTaskService(logger=self.logger) and A2aRouter(tools, tasks, dispatcher, self.logger);\n  - passes both MCP servers to AppLifespan(self.logger, mcp_server, assistant_server);\n  - stores application.state.assistant_tool_service, application.state.assistant_mcp_server and application.state.a2a_task_service;\n  - includes A2aRouter.router (GET /.well-known/agent-card.json and POST /a2a, both out of the OpenAPI document), and mounts the assistant server at ASSISTANT_MCP_PATH before the copy server's '/mcp';\n  - last: schemas = ToolSchemaBuilder(application.openapi(), self.logger); tools.check_routes(schemas.routes()), whose SEAssistantToolRouteMissingError stops the build; assistant_server.use_schemas(schemas); dispatcher.attach(application).\nerp_devops.api.app_lifespan.AppLifespan.__init__(self, logger: Optional[Logger] = None, mcp_server: Optional[McpServer] = None, assistant_server: Optional[McpServer] = None): enters the lifespan() of every server given, for the life of the application.\nbackend/devops/conf/catalogs/assistant_tools.yaml is the ToolCatalog of every route under /v1/ of the application:\n  - tools: one per F25 action;\n  - hidden: only 'GET /v1/health'.\n  The UC-F25-20 tools are, each with roles ['owner', 'administrator']:\n    - report_request: POST /v1/intake/requests;\n    - my_requests, request_status, public_requests, vote, withdraw_vote, factory_offer and answer_factory_offer: the routes T1.26 serves for the caller's requests, a request's status, the public declined requests, the vote and its withdrawal, the feature-factory offer and its answer.\n  The agent routes keep the roles their RoleGuard allows.\nThe acceptance tests call tools by these names only, never by path.\nUses:\n- ToolCatalog (K16), AssistantToolService and SEAssistantToolRouteMissingError (K19);\n- RouteDispatcher and ToolSchemaBuilder (K22);\n- McpServer and AssistantMcpServer (K23), A2aRouter (K24), A2aTaskService (K21);\n- erp_devops.models.config.devops_config.DevopsConfig.",
    "wave": 6
  },
  {
    "id": "K26",
    "title": "API: wire the assistant MCP server and the A2A agents into the devops application",
    "agent": "implementer",
    "depends_on": [
      "K12",
      "K13",
      "K14",
      "K23",
      "K24",
      "K25"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/app_factory.py",
      "backend/devops/src/erp_devops/api/app_lifespan.py",
      "backend/devops/tests/api/openapi_before.json"
    ],
    "brief": "Wire this ticket into the application, as K12's and K13's tests say:\n- AppFactory.build() loads the assistant catalogue, builds the services, the dispatcher, the assistant MCP server and the A2A router, mounts the server at '/assistant/mcp' before '/mcp', and includes the A2A routes outside the OpenAPI document. Last, it builds the ToolSchemaBuilder from application.openapi(), checks the routes, hands the schemas to the server and attaches the dispatcher.\n- AppLifespan runs both MCP session managers.\nUpdate the TAGS of AppFactory if the A2A tag needs one, and the docstrings ('Notes': the catalogue sits beside the other catalogues and is found through _locate). Regenerate `backend/devops/tests/api/openapi_before.json`, the snapshot that tests/api/test_openapi.py compares with the OpenAPI document. It changes through AuditEntry.caller and AuditKind.tool_called. Write it from `AppFactory(DevopsConfig()).build().openapi()` with sorted keys and a two-space indent, in the way the file was written before (read test_openapi.py).\nSpecs: BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md), D411 (docs/specs/06-decisions/technical/d411-mcp-server-and-client.md), D412 (docs/specs/06-decisions/technical/d412-a2a-agents.md), the MCP design page (docs/technical/interfaces/mcp.md), the A2A design page (docs/technical/interfaces/a2a.md), UC-F25-20 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md) and FL-F25-05 (docs/specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md).\nRules: AGENT.md 'Layout' (no CLI, uvicorn serves the factory, api never imports storage), 'Logging' (INFO for what was built), and the layering of D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). If the acceptance tests of K13 fail on an assumption about T1.26's routes, report it in blocked_by rather than working around it (TKT-19). Do not change the tests (TKT-19).\n\nInterface (the tests and the code meet on it): erp_devops.api.app_factory.AppFactory (existing) gets two new ClassVars: TOOLS_FILE = 'assistant_tools.yaml', beside error_codes.yaml in conf/catalogs/, and ASSISTANT_MCP_PATH = '/assistant/mcp'. build() also:\n  - loads ToolCatalog.load(<catalogue folder>/TOOLS_FILE), the folder found through _locate like the sanitiser catalogue's;\n  - builds AssistantToolService(catalog, self.config.store, logger=self.logger), RouteDispatcher(self.logger), AssistantMcpServer(tools, dispatcher, self.logger), A2aTaskService(logger=self.logger) and A2aRouter(tools, tasks, dispatcher, self.logger);\n  - passes both MCP servers to AppLifespan(self.logger, mcp_server, assistant_server);\n  - stores application.state.assistant_tool_service, application.state.assistant_mcp_server and application.state.a2a_task_service;\n  - includes A2aRouter.router (GET /.well-known/agent-card.json and POST /a2a, both out of the OpenAPI document), and mounts the assistant server at ASSISTANT_MCP_PATH before the copy server's '/mcp';\n  - last: schemas = ToolSchemaBuilder(application.openapi(), self.logger); tools.check_routes(schemas.routes()), whose SEAssistantToolRouteMissingError stops the build; assistant_server.use_schemas(schemas); dispatcher.attach(application).\nerp_devops.api.app_lifespan.AppLifespan.__init__(self, logger: Optional[Logger] = None, mcp_server: Optional[McpServer] = None, assistant_server: Optional[McpServer] = None): enters the lifespan() of every server given, for the life of the application.\nbackend/devops/conf/catalogs/assistant_tools.yaml is the ToolCatalog of every route under /v1/ of the application:\n  - tools: one per F25 action;\n  - hidden: only 'GET /v1/health'.\n  The UC-F25-20 tools are, each with roles ['owner', 'administrator']:\n    - report_request: POST /v1/intake/requests;\n    - my_requests, request_status, public_requests, vote, withdraw_vote, factory_offer and answer_factory_offer: the routes T1.26 serves for the caller's requests, a request's status, the public declined requests, the vote and its withdrawal, the feature-factory offer and its answer.\n  The agent routes keep the roles their RoleGuard allows.\nThe acceptance tests call tools by these names only, never by path.\nUses:\n- ToolCatalog (K16), AssistantToolService and SEAssistantToolRouteMissingError (K19);\n- RouteDispatcher and ToolSchemaBuilder (K22);\n- McpServer and AssistantMcpServer (K23), A2aRouter (K24), A2aTaskService (K21);\n- erp_devops.models.config.devops_config.DevopsConfig.",
    "done_when": "`uv run --package devops pytest backend/devops/tests -n 2`, `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` pass, including backend/devops/tests/api/assistant, tests/api/test_app_factory.py, tests/api/test_app_lifespan.py and tests/api/test_openapi.py.",
    "interface": "erp_devops.api.app_factory.AppFactory (existing) gets two new ClassVars: TOOLS_FILE = 'assistant_tools.yaml', beside error_codes.yaml in conf/catalogs/, and ASSISTANT_MCP_PATH = '/assistant/mcp'. build() also:\n  - loads ToolCatalog.load(<catalogue folder>/TOOLS_FILE), the folder found through _locate like the sanitiser catalogue's;\n  - builds AssistantToolService(catalog, self.config.store, logger=self.logger), RouteDispatcher(self.logger), AssistantMcpServer(tools, dispatcher, self.logger), A2aTaskService(logger=self.logger) and A2aRouter(tools, tasks, dispatcher, self.logger);\n  - passes both MCP servers to AppLifespan(self.logger, mcp_server, assistant_server);\n  - stores application.state.assistant_tool_service, application.state.assistant_mcp_server and application.state.a2a_task_service;\n  - includes A2aRouter.router (GET /.well-known/agent-card.json and POST /a2a, both out of the OpenAPI document), and mounts the assistant server at ASSISTANT_MCP_PATH before the copy server's '/mcp';\n  - last: schemas = ToolSchemaBuilder(application.openapi(), self.logger); tools.check_routes(schemas.routes()), whose SEAssistantToolRouteMissingError stops the build; assistant_server.use_schemas(schemas); dispatcher.attach(application).\nerp_devops.api.app_lifespan.AppLifespan.__init__(self, logger: Optional[Logger] = None, mcp_server: Optional[McpServer] = None, assistant_server: Optional[McpServer] = None): enters the lifespan() of every server given, for the life of the application.\nbackend/devops/conf/catalogs/assistant_tools.yaml is the ToolCatalog of every route under /v1/ of the application:\n  - tools: one per F25 action;\n  - hidden: only 'GET /v1/health'.\n  The UC-F25-20 tools are, each with roles ['owner', 'administrator']:\n    - report_request: POST /v1/intake/requests;\n    - my_requests, request_status, public_requests, vote, withdraw_vote, factory_offer and answer_factory_offer: the routes T1.26 serves for the caller's requests, a request's status, the public declined requests, the vote and its withdrawal, the feature-factory offer and its answer.\n  The agent routes keep the roles their RoleGuard allows.\nThe acceptance tests call tools by these names only, never by path.\nUses:\n- ToolCatalog (K16), AssistantToolService and SEAssistantToolRouteMissingError (K19);\n- RouteDispatcher and ToolSchemaBuilder (K22);\n- McpServer and AssistantMcpServer (K23), A2aRouter (K24), A2aTaskService (K21);\n- erp_devops.models.config.devops_config.DevopsConfig.",
    "wave": 7
  },
  {
    "id": "K27",
    "title": "README of the devops service: the tools and the A2A agents",
    "agent": "doc-writer",
    "depends_on": [
      "K26"
    ],
    "files": [
      "backend/devops/README.md",
      "backend/devops/.graphify/graph.svg",
      "backend/devops/.graphify/GRAPH_REPORT.md"
    ],
    "brief": "Update `backend/devops/README.md` with the `readme` skill (.claude/skills/readme/) and TKT-29, keeping its shape and its existing sections.\n- Business logic: every F25 action is reachable as an MCP tool within the caller's roles (BR-F3-34, docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md, and the integrations page, docs/specs/02-functional/f25-devops-agents/integrations.md). Write tools are confirmed by the user, and every call is audited with its caller (docs/technical/interfaces/mcp.md, D411 docs/specs/06-decisions/technical/d411-mcp-server-and-client.md). The AI assistant can report a request, explain its status, offer the feature factory and take a vote (UC-F25-20, docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md, UC-F25-16, docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md, and UC-F25-24, docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md). The agents are A2A agents with the caller's rights (D412, docs/specs/06-decisions/technical/d412-a2a-agents.md).\n- How it works: a Mermaid diagram of an MCP or A2A call: the caller headers, then AssistantToolService (rights and audit), elicitation or input-required, RouteDispatcher, and the route's own checks. Link each step to its file under backend/devops/src/erp_devops/ (api/mcp/assistant_mcp_server.py, api/a2a/a2a_router.py, api/tools/, service/assistant_tool/, service/a2a_task/, storage/a2a_task/, models/assistant/, models/a2a/).\n- Usage: the endpoints /assistant/mcp/, /.well-known/agent-card.json and /a2a, with the headers X-SimpleERP-Role, X-Company-Id and X-User-Id.\n- Configuration: the catalogue conf/catalogs/assistant_tools.yaml.\n- The tree, with one comment per new entry, and Testing (tests/api/assistant, tests/api/mcp, tests/api/a2a).\n- What comes later: the in-app assistant of F3 (P3), OAuth sign-in, signed cards, mutual TLS and the KEDA pods, as docs/tickets/T1.27/TICKET.md and its assumptions say.\nRedraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops`. Do not touch backend/README.md, a container README that `ticket_tree.py integrate` redraws. Invent nothing (TKT-8). Write in British English, with no em dash.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/devops` prints nothing.",
    "interface": "",
    "wave": 8
  },
  {
    "id": "K28",
    "title": "Design pages: what is built of MCP and A2A",
    "agent": "doc-writer",
    "depends_on": [
      "K26"
    ],
    "files": [
      "docs/technical/interfaces/mcp.md",
      "docs/technical/interfaces/a2a.md"
    ],
    "brief": "Update the 'Today' section of the two design pages, which now say 'Nothing built yet'. Leave each 'Target design' section unchanged, and update the 'Last reviewed' line with T1.27.\n- docs/technical/interfaces/mcp.md, Today: the devops service serves its F25 actions as MCP tools at /assistant/mcp/, built from its own OpenAPI document and listed in backend/devops/conf/catalogs/assistant_tools.yaml. Tools are filtered by the caller's role and run with the caller's headers, so that each route applies its own rights and company checks. Write tools are confirmed through MCP elicitation, and every call is audited with its caller (kind tool_called). Link the code files.\n- docs/technical/interfaces/a2a.md, Today: the devops agents serve an agent card at /.well-known/agent-card.json and JSON-RPC message/send at /a2a, on the same tools and rules. A write skill is held as input-required until the same caller confirms it.\n- In both pages, say what is not built yet: OAuth 2.1 sign-in, signed cards, mutual TLS, KEDA pods, the tool-search tool, the MCP client side, and per-session pre-approval.\nSpecs: D411 (docs/specs/06-decisions/technical/d411-mcp-server-and-client.md), D412 (docs/specs/06-decisions/technical/d412-a2a-agents.md), BR-F3-34 (docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md), UC-F25-20 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md). The specifications under docs/specs/ are read-only. Invent nothing (TKT-8). Write in British English, with no em dash.",
    "done_when": "Both pages' 'Today' sections describe what T1.27 built, with working links to the code files, and `python3 .claude/scripts/tickets/ticket_refs.py check` prints nothing for T1.27.",
    "interface": "",
    "wave": 8
  }
]
```

</details>
