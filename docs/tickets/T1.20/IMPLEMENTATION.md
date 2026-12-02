# T1.20: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- The job reads production only through a masked copy, never the live namespace (acceptance criteria 1 and 4 of [TICKET.md](TICKET.md); BR-F25-04, D442).
- Personal data and secrets are masked, following the company's country pack (criteria 2 and 6; BR-F25-04, BR-F25-01).
- A write is refused and every read is audited (criterion 3; REQ-T09-07).
- A company holding health data gets no copy and goes to a person (criterion 5; BR-F25-13).
- Tests run on a seeded laptop company (criterion 7), and one `CopyRepository` in `storage/copy/` replaces the three of `storage/copies/` (criterion 8; D578).
- The closed devops service neither imports nor links AGPL code (D388), which [`backend/devops/tests/boundary/test_agpl_boundary.py`](../../../backend/devops/tests/boundary/test_agpl_boundary.py) checks.
- [`AGENT.md`](../../../AGENT.md): one class per file, no module-level code, no data hard-coded in Python, async methods after sync ones, no command line, services started by uvicorn on an application factory.
- The roadmap and the specifications give no non-functional measure for this ticket ([PLAN.md](PLAN.md), assumptions).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | Where the copy comes from | Snapshot read from a source export folder | Read a live namespace or a running copy stack | The export path in hosting is not specified |
| [D2](#d2) | One storage class | One `CopyRepository` in `storage/copy/` | Three repositories in `storage/copies/` | One larger class mixing three concerns |
| [D3](#d3) | Binding a run to a company | The first copy record binds the run, a move gives 409 | Let a refresh replace the copy of any company | A failed first refresh also binds |
| [D4](#d4) | Who is held for a person | Unknown sectors or a health sector, unless HDS | Hold only a known health sector | Some safe companies are held |
| [D5](#d5) | How masking works | Field names, values in free text, text patterns, from a YAML catalogue | Field names only | Over-masking and no per-country rules yet |
| [D6](#d6) | The MCP server | Official `mcp` SDK, stateless streamable HTTP, run in a header | A server of our own over JSON-RPC | A new dependency, and a private SDK member used |
| [D7](#d7) | Browser on the copy | A read-only `copy_browse` tool | A headless browser on a running copy | No rendered screens |
| [D8](#d8) | Read audit | The service's own JSON-lines record | The agent run record of T1.12 | A second audit file |
| [D9](#d9) | Lifecycle bases | Devops' own `lifecycle/` package | Import `erp_lifecycle` | A copy to keep aligned |
| [D10](#d10) | The `409` and the OpenAPI snapshot | Regenerate the snapshot, keep "404, 409, 422 or 502" | Restore the docstring to "404, 422 or 502" | None for the code |
| [D11](#d11) | `httpx2` dev dependency | A `dev` group with `httpx2>=2.17` | Leave the warning, or filter it | One more locked dev package |
| [D12](#d12) | The Helm sub-chart | In the umbrella, off by default, no token, DNS-only egress | Leave it out of the umbrella | An extra chart that a customer never installs |

## <a id="d1"></a>D1: Where the copy comes from

**Chosen:** the refresh job reads one JSON export per company from `copies.source_dir`, and masks it · **Where:** [`backend/devops/src/erp_devops/storage/copy/copy_repository.py:70`](../../../backend/devops/src/erp_devops/storage/copy/copy_repository.py#L70) · **Source:** [PLAN.md](PLAN.md) assumptions

| Option | For | Against |
| --- | --- | --- |
| ✅ Export folder | The specifications do not say how data reaches the isolated cluster; a folder is testable on the seeded laptop company (criterion 7); the sub-chart mounts it read-only | The hosting export path is not built |
| Read the live namespace | None found in the specifications | D442 and BR-F25-04 forbid it |

**Trade-off:** the plan records that the specifications leave the export path open, so the folder is the most conservative reading.

**Revisit when:** a hosted company exists and the way its export reaches the isolated cluster is specified.

## <a id="d2"></a>D2: One storage class

**Chosen:** `CopyRepository` holds the live-source reads, the masked copies and the read audit · **Where:** [`backend/devops/src/erp_devops/storage/copy/copy_repository.py:29`](../../../backend/devops/src/erp_devops/storage/copy/copy_repository.py#L29) · **Source:** K21, asked by the person (criterion 8)

| Option | For | Against |
| --- | --- | --- |
| ✅ One repository | D578: one repository per entity on the devops `BaseRepository`; a single class for the callers | Three concerns in one class; `update`, `delete` and `list` are refused ([`:288-311`](../../../backend/devops/src/erp_devops/storage/copy/copy_repository.py#L288-L311)) |
| Three repositories (first build) | Each class has one job | Contradicts criterion 8 and D578 |

**Trade-off:** a wider class and three unsupported base operations, for the layout the person asked for.

**Revisit when:** the audit or the live source needs its own store, such as a shared database.

## <a id="d3"></a>D3: Binding a run to a company

**Chosen:** a run is tied to the company of its first copy record. Another company gives `SECopyRunBoundToAnotherCompanyError` and `409`, and the old copy is kept · **Where:** [`backend/devops/src/erp_devops/service/copies/copy_refresh_job.py:114-126`](../../../backend/devops/src/erp_devops/service/copies/copy_refresh_job.py#L114-L126) · **Source:** reviewer's round 1 blocking finding

| Option | For | Against |
| --- | --- | --- |
| ✅ Bind on the first record | Most conservative reading of BR-F25-04 and D442 (the reporting customer's company only); the read service already refuses another company | A first refresh that fails or is held also binds, so a mistyped id locks the run |
| Replace the copy whatever the company | Simple | A run could be moved onto another customer's data |
| Bind only on a `ready` copy | A typo no longer locks | Not chosen in this ticket; it is a follow-up |

**Trade-off:** the check and the save are two steps, so two concurrent refreshes could both pass (follow-up in [EXPLAIN.md](EXPLAIN.md)).

**Revisit when:** the store becomes shared, or a run id is lost to a typo in practice.

## <a id="d4"></a>D4: Who is held for a person

**Chosen:** a company with unknown sectors, or a sector in `health_data_sectors` (default SC09) without an HDS path, gets a `held_for_person` record and no content · **Where:** [`backend/devops/src/erp_devops/service/eligibility/health_data_guard.py:40`](../../../backend/devops/src/erp_devops/service/eligibility/health_data_guard.py#L40) · **Source:** [PLAN.md](PLAN.md) assumptions

| Option | For | Against |
| --- | --- | --- |
| ✅ Hold unknown sectors too | The specifications do not say how health data is detected; BR-F25-13 | A company with unknown but harmless sectors goes to a person |
| Hold only known health sectors | More copies | Could copy health data by mistake |

**Trade-off:** more requests go to a person, for no copy of health data.

**Revisit when:** the sectors of every company are always known, or the notification of a person is specified.

## <a id="d5"></a>D5: How masking works

**Chosen:** three steps, in [`backend/devops/src/erp_devops/service/masking/masker.py:162`](../../../backend/devops/src/erp_devops/service/masking/masker.py#L162): the value of every listed field, each such value wherever it appears in free text, and every text pattern. The rules are in [`backend/devops/conf/catalogs/masking.yaml`](../../../backend/devops/conf/catalogs/masking.yaml), one entry per country with a `default`, and the read masks again ([`backend/devops/src/erp_devops/service/masking/masker.py:198`](../../../backend/devops/src/erp_devops/service/masking/masker.py#L198)) · **Source:** [PLAN.md](PLAN.md) assumptions

| Option | For | Against |
| --- | --- | --- |
| ✅ Fields, values and patterns | Most conservative: a name in a log line is masked, not only a `name` field; AGENT.md keeps data out of Python | Over-masking; `countries` is empty until the country packs (T11, P2) |
| Field names only | Simple | A personal value in free text would reach the agent |

**Trade-off:** every country uses `default` for now (BR-F25-01 is met by the lookup, not by country rules).

**Revisit when:** the country packs give their rules.

## <a id="d6"></a>D6: The MCP server

**Chosen:** the official `mcp` SDK (`FastMCP`), stateless streamable HTTP with JSON responses, mounted at `/mcp`, tied to a run by the `X-SimpleERP-Run` header · **Where:** [`backend/devops/src/erp_devops/api/mcp/copy_mcp_server.py:44`](../../../backend/devops/src/erp_devops/api/mcp/copy_mcp_server.py#L44) · **Source:** [PLAN.md](PLAN.md) assumptions

| Option | For | Against |
| --- | --- | --- |
| ✅ Official SDK | `--mcp-config` of the build study expects an MCP server; tools are marked read-only; the server is a mounted ASGI app, so uvicorn serves it with no command line (AGENT.md) | A new dependency (`mcp>=1.9,<2`), a change to [`uv.lock`](../../../uv.lock), and the code sets a call handler through the SDK's `_mcp_server` ([`:70`](../../../backend/devops/src/erp_devops/api/mcp/copy_mcp_server.py#L70)) so that an unknown tool is refused and audited |
| Own JSON-RPC handler | No dependency | Reimplements the protocol; no alternative was worked in this ticket |

**Trade-off:** one dependency, and a hook on an SDK internal.

**Revisit when:** the SDK offers a public way to catch an unknown tool, or a major version of `mcp` ships.

## <a id="d7"></a>D7: Browser on the copy

**Chosen:** `copy_browse` lists the record kinds, then a kind's masked records · **Where:** [`backend/devops/src/erp_devops/service/copies/copy_read_service.py:134-167`](../../../backend/devops/src/erp_devops/service/copies/copy_read_service.py#L134-L167) · **Source:** [PLAN.md](PLAN.md) assumptions

| Option | For | Against |
| --- | --- | --- |
| ✅ Read-only browse tool | Same masking and audit as the other tools | Shows no rendered screen |
| Headless browser on a running copy | Closer to "a browser on that copy" | The specifications do not size a running copy stack |

**Trade-off:** records, not screens.

**Revisit when:** a running copy stack is specified (T1.21 reproduces bugs).

## <a id="d8"></a>D8: Read audit

**Chosen:** an append-only JSON-lines record held by `CopyRepository` ([`backend/devops/src/erp_devops/storage/copy/copy_repository.py:217`](../../../backend/devops/src/erp_devops/storage/copy/copy_repository.py#L217)) · **Source:** [PLAN.md](PLAN.md) assumptions

| Option | For | Against |
| --- | --- | --- |
| ✅ Own record | T1.12 is not a prerequisite of T1.20 in the ticket graph; the specifications give no audit format | A second audit file beside the agent run record |
| T1.12's agent run record | One place for audits | Not a prerequisite, so not assumed |

**Trade-off:** two audit stores for now.

**Revisit when:** an audit format is specified, so that both can merge.

## <a id="d9"></a>D9: Lifecycle bases

**Chosen:** `Runnable`, `AsyncRunnable` and `RunnableFactory` in [`backend/devops/src/erp_devops/lifecycle/`](../../../backend/devops/src/erp_devops/lifecycle/) · **Source:** K22, approved by the person

| Option | For | Against |
| --- | --- | --- |
| ✅ Own copy | `erp_lifecycle` is AGPL, and D388 forbids the closed service to import it; D578 already keeps an own copy of the entity bases | A copy to keep aligned in shape |
| Import `erp_lifecycle` | No duplication | Fails the AGPL boundary test |

**Trade-off:** duplication that D578 accepts for the closed edition.

**Revisit when:** D388 or D578 changes.

## <a id="d10"></a>D10: The `409` and the OpenAPI snapshot

**Chosen:** regenerate [`backend/devops/tests/api/openapi_before.json`](../../../backend/devops/tests/api/openapi_before.json) (only the `/v1/copies` description differed) and keep the router docstring "404, 409, 422 or 502" · **Where:** [`backend/devops/src/erp_devops/api/v1/copies/copies_router.py:131`](../../../backend/devops/src/erp_devops/api/v1/copies/copies_router.py#L131) · **Source:** FIX-K21+K18+K17

| Option | For | Against |
| --- | --- | --- |
| ✅ Regenerate | The refresh really answers 409, so the snapshot was stale | None found |
| Restore the docstring to "404, 422 or 502" | Matches the old snapshot | The documentation would be wrong |

**Trade-off:** none for the code.

**Revisit when:** the statuses of the refresh change.

## <a id="d11"></a>D11: The `httpx2` dev dependency

**Chosen:** a `[dependency-groups] dev` group with `httpx2>=2.17` · **Where:** [`backend/devops/pyproject.toml:20-22`](../../../backend/devops/pyproject.toml#L20-L22) · **Source:** FIX-K21+K18+K17

| Option | For | Against |
| --- | --- | --- |
| ✅ Add `httpx2` | The installed `starlette.testclient` prefers `httpx2` and deprecates `httpx`; this removes the warning without hiding it | Adds httpx2, httpcore2, truststore and httpx2-jsfetch to [`uv.lock`](../../../uv.lock), dev only |
| Leave the warning | No new package | The warning stays |
| Filter it in the pytest configuration | No new package | It hides the warning |

**Trade-off:** nothing in the ticket's code imports `httpx2`. It exists only for the test client, which is why the person should not read it as an unexplained package.

**Revisit when:** Starlette's test client no longer prefers `httpx2`.

## <a id="d12"></a>D12: The Helm sub-chart

**Chosen:** `devops` in the umbrella with `enabled: false`, no service account token, a read-only source mount, ingress only from `networkPolicy.runnersNamespace` (default `runners`) and egress only to DNS · **Where:** [`infra/helm/charts/devops/templates/networkpolicy.yaml:15-28`](../../../infra/helm/charts/devops/templates/networkpolicy.yaml#L15-L28) · **Source:** [PLAN.md](PLAN.md) assumptions

| Option | For | Against |
| --- | --- | --- |
| ✅ In the umbrella, off | The existing tests require every chart folder to be in the umbrella; the service belongs to the isolated cluster, not to a customer | The default namespace name is a guess until T1.01 names it |
| Leave it out | A smaller umbrella | Fails the existing tests |

**Trade-off:** the chart is installed only by choice.

**Revisit when:** T1.01 fixes the runners' namespace name.

## 📝 Assumptions behind the choices

- A run is bound to the company of its first copy record, and a refresh naming another company is refused with 409 on `company_id` while the old copy is kept (BR-F25-04, D442): supports [D3](#d3).
