# T1.27: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- A caller without the tool's role is refused, and a tool that changes something waits for the user's confirmation (criteria 1 and 2 of [TICKET.md](TICKET.md), [BR-F3-34](../../specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md)).
- Another company's request must be refused (criterion 4, [BR-F25-09](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md)).
- The A2A agents run with the caller's rights, with the same tools and rules as MCP ([D412](../../specs/06-decisions/technical/d412-a2a-agents.md), criterion 7).
- The MCP server is stateless, like the copy server and the D411 pods behind a Service ([D411](../../specs/06-decisions/technical/d411-mcp-server-and-client.md), [PLAN.md](PLAN.md)).
- Classes of one layer that share a public method name share a base class, and one class per file ([`AGENT.md`](../../../AGENT.md), "File shape").
- `DevOpsConfig` and `conf/app.yaml` belong to T1.28, and the ticket adds no dependency ([PLAN.md](PLAN.md)).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | How a write is confirmed | Two calls, the second with `confirmed` true | MCP elicitation | The flag can be sent on the first call |
| [D2](#d2) | Where the tools come from | OpenAPI document plus a YAML catalogue | A hand-written tool per action | A test must keep the catalogue in step |
| [D3](#d3) | How a tool reaches the endpoint | In process, through `ASGITransport` | Not named in the reports (open) | The endpoint's own roles are used |
| [D4](#d4) | Who the caller is | Role and company headers | OAuth 2.1 sign-in in this service | Trusts the upstream |
| [D5](#d5) | How a refusal looks | 401, 403 and 404 give one refusal | Distinct answers | The caller cannot tell why |
| [D6](#d6) | How calls are audited | An INFO log line | The T3 audit trail | Logged, not audited |
| [D7](#d7) | The A2A shape | One card, `message/send` only | One agent per tool, streaming | No streaming |
| [D8](#d8) | Shared base classes | `MountedApp` and `McpServer` | Copy the methods | `CopyMcpServer` is touched |
| [D9](#d9) | Mount paths and catalogue path | `/assistant/mcp`, `/a2a`, a ClassVar | New config key, `/mcp` | Fixed data |
| [D10](#d10) | Roles of unguarded routes | Maintainer, except request-report | Open to every role | Some routes are closed |
| [D11](#d11) | README names (K16) | Fix the README | Rename the code folder | None |
| [D12](#d12) | README tree (K15) | Put the five entries back as `api/` children | Move the other entries or redraw | None |

## <a id="d1"></a>D1: How a write is confirmed

**Chosen:** two calls · **Where:** [`tool_runner.py:370-378`](../../../backend/devops/src/erp_devops/api/tool_runner/tool_runner.py#L370-L378) · **Source:** [PLAN.md](PLAN.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ Confirmation-needed, then `confirmed` true | Works on a stateless JSON server, and the A2A side maps it to input-required ([`STATES`](../../../backend/devops/src/erp_devops/api/a2a_agent/a2a_agent.py#L55)) | The review found that a first call can already carry `confirmed: true` (follow-up 1) |
| MCP elicitation | The protocol's own way | Needs a stateful streamed session, which the service's servers do not have ([PLAN.md](PLAN.md)) |

**Trade-off:** the design stands in for elicitation, and it does not yet prove the user agreed.

**Revisit when:** the in-app assistant uses the tools (F3, P3). Then add a signed single-use token, as the first follow-up says.

## <a id="d2"></a>D2: Where the tools come from

**Chosen:** the application's OpenAPI document plus [`assistant-tools.yaml`](../../../backend/devops/conf/catalogs/assistant-tools.yaml) · **Where:** [`tool_runner.py:301-318`](../../../backend/devops/src/erp_devops/api/tool_runner/tool_runner.py#L301-L318) · **Source:** [PLAN.md](PLAN.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ Generated, with a catalogue for names, roles and effect | Descriptions and schemas follow the endpoints. [`AGENT.md`](../../../AGENT.md) asks for data in `conf/catalogs/`, not in Python | The catalogue must match the document, so a test checks it |
| One hand-written tool per action | Not named by a worker (open point) | Hard-coded data, which [`AGENT.md`](../../../AGENT.md) forbids |

**Trade-off:** the schema is rebuilt on each call, and caching it is a follow-up.

**Revisit when:** a listing is measured to be slow, or an action needs a tool unlike its endpoint.

## <a id="d3"></a>D3: How a tool reaches the endpoint

**Chosen:** an in-process request through `httpx.ASGITransport` · **Where:** [`tool_runner.py:382`](../../../backend/devops/src/erp_devops/api/tool_runner/tool_runner.py#L382) · **Source:** [PLAN.md](PLAN.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ In process | The same routers, guards and handlers answer, so the rights are the endpoint's own | The tool and the endpoint share one process |
| Another way | Not named in the plan or the reports | Open point: the reason for choosing against a network call is not recorded |

**Trade-off:** a tool cannot differ from its endpoint in rights. That is the goal.

**Revisit when:** a tool must call another service ([`AGENT.md`](../../../AGENT.md): services call each other through HTTP).

## <a id="d4"></a>D4: Who the caller is

**Chosen:** the `X-SimpleERP-Role` and `X-SimpleERP-Company` headers · **Where:** [`tool_runner.py:44-45`](../../../backend/devops/src/erp_devops/api/tool_runner/tool_runner.py#L44-L45) · **Source:** [PLAN.md](PLAN.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ The headers | The convention the devops service already uses, set upstream after sign-in | The service trusts what is upstream |
| OAuth 2.1, signed cards, mutual TLS | What the design pages describe for the target | Outside this service, so not built here |

**Trade-off:** the tool does not authenticate a person.

**Revisit when:** the service is reached without the upstream.

## <a id="d5"></a>D5: How a refusal looks

**Chosen:** 401, 403 and 404 are one refusal · **Where:** [`tool_runner.py:49`](../../../backend/devops/src/erp_devops/api/tool_runner/tool_runner.py#L49) · **Source:** [PLAN.md](PLAN.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ One refusal | Another company's request looks like an unknown one (UC-F25-20, error flow 2e) | The caller cannot tell the cause |
| Separate answers | More precise for the caller | Would leak that the other company's request exists |

**Trade-off:** less help for a mistyped reference, more privacy.

**Revisit when:** a screen needs the cause.

## <a id="d6"></a>D6: How calls are audited

**Chosen:** an INFO log line with tool, role and outcome, never company or values · **Where:** [`assistant_mcp_server.py:130`](../../../backend/devops/src/erp_devops/api/assistant_mcp_server/assistant_mcp_server.py#L130) · **Source:** [PLAN.md](PLAN.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ Log line | Needs nothing the service lacks, and holds no secret | Not an audit trail, and it does not name the caller (follow-up 2) |
| The T3 audit trail | What the design pages promise | Not built. `AuditService` records only the agents' runs (BR-F25-11) |

**Trade-off:** the design pages said "audited" and the code only logs.

**Revisit when:** T3 gives an audit trail.

## <a id="d7"></a>D7: The A2A shape

**Chosen:** one card for the devops domain, one skill per tool, `message/send` only, protocol 0.3.0 · **Where:** [`a2a_agent.py:173`](../../../backend/devops/src/erp_devops/api/a2a_agent/a2a_agent.py#L173) · **Source:** [PLAN.md](PLAN.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ One card | D412: "agent cards per domain" and the same tools for every agent. No dependency | The card lists maintainer skills to anyone (follow-up 3) |
| Streaming and push | Part of the protocol | Not needed by a stateless service. Open point: no worker weighed it |

**Trade-off:** no long-running task.

**Revisit when:** a tool runs longer than one request.

## <a id="d8"></a>D8: Shared base classes

**Chosen:** `MountedApp` and `McpServer`, with `CopyMcpServer` moved onto them · **Where:** [`mounted_app.py:11`](../../../backend/devops/src/erp_devops/api/mounted_app/mounted_app.py#L11), [`mcp_server.py:15`](../../../backend/devops/src/erp_devops/api/mcp_server/mcp_server.py#L15) · **Source:** [PLAN.md](PLAN.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ Bases | The three classes share `asgi_app`, `lifespan` and `call_tool`, so `tests/conventions/shared_names` requires one | `CopyMcpServer` changes and its new `call_tool` has no test (follow-up 4) |
| Rename one method | [`AGENT.md`](../../../AGENT.md) allows it when the names only coincide | They mean the same thing here |

**Trade-off:** a wider diff for a rule-conforming layout.

**Revisit when:** a third kind of mounted application appears.

## <a id="d9"></a>D9: Mount paths and catalogue path

**Chosen:** `/assistant/mcp` and `/a2a`, and the catalogue file a `ClassVar` ([`app.py:50-52`](../../../backend/devops/src/erp_devops/api/app.py#L50-L52)) · **Source:** [PLAN.md](PLAN.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ New paths, ClassVar | Does not shadow the copy server's `/mcp`. `DevOpsConfig` stays with T1.28 | The path is not configurable |
| A new configuration key | Configurable | Touches T1.28's files |

**Trade-off:** fixed data is fixed.

**Revisit when:** a deployment needs another path.

## <a id="d10"></a>D10: Roles of unguarded routes

**Chosen:** maintainer for every route with no `RoleGuard`, and owner plus administrator for `request-report` · **Where:** [`assistant-tools.yaml:4-8`](../../../backend/devops/conf/catalogs/assistant-tools.yaml#L4-L8) · **Source:** [PLAN.md](PLAN.md), TKT-8

| Option | For | Against |
| --- | --- | --- |
| ✅ Most conservative | TKT-8 asks for it when the specifications are silent | Some customer reads may be closed |
| Open to every role | More reach for the assistant | Would invent a right |

**Trade-off:** safe first, widened by a later ticket.

**Revisit when:** a specification gives a route its roles.

## <a id="d11"></a>D11: README names in `backend/models`

**Chosen:** correct the README ([`README.md:78-79`](../../../backend/models/README.md#L78-L79), [`:340`](../../../backend/models/README.md#L340)) · **Source:** K16

| Option | For | Against |
| --- | --- | --- |
| ✅ Fix the README | The code is the source of truth, and it costs no code change outside the task | None named |
| Rename the folder to `tool_outcome/` | Matches the old README | A code change outside the task's files |
| Leave it and add a note | Smallest | Leaves a wrong name |

**Trade-off:** none.

**Revisit when:** a rename of `outputs/` folders is decided.

## <a id="d12"></a>D12: README tree in `backend/devops`

**Chosen:** put the five entries back as `api/` children ([`README.md:797-802`](../../../backend/devops/README.md#L797-L802)) · **Source:** K15

| Option | For | Against |
| --- | --- | --- |
| ✅ Restore them in place | Smallest diff, and the tree stays valid | None named |
| Move `exception_handlers/` and `v1/` above | `tool_runner/` closes the list | A larger diff |
| Redraw the `api/` subtree | Fresh from source | A larger diff |

**Trade-off:** none.

**Revisit when:** the tree is regenerated.

## 📝 Assumptions behind the choices

None accepted by the reviewer. The plan's own assumptions behind D1, D4, D6, D7 and D10 are in [PLAN.md](PLAN.md).
