# T1.12: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- One service and one repository per entity, in `<entity>/<entity>_service.py` and `<entity>/<entity>_repository.py`, and a service never calls another service (D576, [`AGENT.md`](../../../AGENT.md)).
- A run record holds no customer data, a merge right is always refused, and the audit shows every read (acceptance criteria 3, 5 and 6 of [TICKET.md](TICKET.md)).
- The closed service follows D438 and [`AGENT.md`](../../../AGENT.md): no module-level code, one class per file, at most five files per folder, async methods after sync ones.
- The specifications name no database for the closed service, and the data retention schedule has no row for agent runs ([data retention](../../specs/05-non-functional/data-retention.md#measures)).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | Where runs, rights and audit are stored | Append-only JSON-lines files named by a `store` section | A database | No query engine: every read scans the file |
| [D2](#d2) | How a partial tree is restored in K29 | `git apply` of the saved patch, minus files already edited | File-by-file checkout of the stored tree, or recreating by hand | The patch must apply cleanly to the current state |
| [D3](#d3) | How the repositories reach the files | An abstract generic `JsonLinesRepository` base with the one `_append` and `_read_lines` | A `JsonLinesFile` helper object the repositories hold, or a mixin | One more base class in the hierarchy |
| [D4](#d4) | Who writes the audit | An abstract `AuditingService` base with the one `_record`, subclassed by the run, rights and audit services | Calling `AuditService.record`, or a copy of `_record` per service | The base takes the audit repository in its constructor |
| [D5](#d5) | Name of the rights service folder | `service/agent_rights/` (plural) | `service/agent_right/` | The folder name differs from its storage folder `agent_right` |
| [D6](#d6) | How the services get their repositories | `StoreConfig` first, optional repositories built from its paths | A `from_store` factory | The service constructor knows the repository classes |
| [D7](#d7) | How a request body is validated | Inside the endpoint, on a raw dictionary | A Pydantic body parameter | Validation is written by hand in each endpoint |
| [D8](#d8) | How "no customer data" is enforced | Extra keys forbidden and references of one word | Free text scrubbed after the fact | A reference is trusted to be an identifier |
| [D9](#d9) | Rights the agents may never hold | Refused in code, whatever the stored rights | A configurable list | A new forbidden right needs a code change |
| [D10](#d10) | Who builds the default audit repository | The subclasses build it and call `super().__init__(audit, logger)` | A base that also takes the store | Each subclass repeats one line |
| [D11](#d11) | How the two bases are tested | Minimal concrete subclasses in their own files, with no mock | Test the private helpers through the real repositories only, or `unittest.mock` | Two small helper classes |
| [D12](#d12) | The README tree after K30 | One `storage/exceptions/` entry and a new `json_lines/` entry | Keep the duplicated `exceptions/` line | None, the tree matches the folder |
| [D13](#d13) | How `AuditService.record` builds an entry | `AuditService` subclasses `AuditingService`, and `record` calls `_record` | Keep a copy of the entry builder in `record` | The base's DEBUG line is logged too, beside `record`'s INFO line |
| [D14](#d14) | How `AuditService` holds its repository | Once, as `audit`, passed to the base constructor | Keep a `repository` alias attribute | A caller that read `service.repository` would break (none found) |

## <a id="d1"></a>D1: Where runs, rights and audit are stored

**Chosen:** append-only JSON-lines files, paths in `store` · **Where:** [`backend/devops/src/erp_devops/models/store/store_config.py:17`](../../../backend/devops/src/erp_devops/models/store/store_config.py#L17), [`backend/devops/src/erp_devops/storage/audit/audit_repository.py:52`](../../../backend/devops/src/erp_devops/storage/audit/audit_repository.py#L52) · **Source:** PLAN.md assumptions

| Option | For | Against |
| --- | --- | --- |
| ✅ JSON-lines files | No database is specified for the closed service. An append-only file cannot update or delete a record, which fits an audit. | Every read scans the file |
| A database | Indexed queries | Not specified anywhere, so choosing one would invent a fact (TKT-8) |

**Trade-off:** simplicity and immutability for scan cost. No measurement of the audit's size was made.

**Revisit when:** a specification names a database for the closed service, or the audit page is too slow (open point: no budget was given to this ticket).

## <a id="d2"></a>D2: Restoring the renames in K29

**Chosen:** `git apply` of the saved patch `037-FIX-K27_K25_K26_K28_K09_K19.patch`, excluding the files that already carried its edits, the README and the graph files, then the graphs redrawn · **Where:** `backend/devops` (renames) · **Source:** task K29

| Option | For | Against |
| --- | --- | --- |
| ✅ Partial `git apply` | The stored tree 697cd25 is older than the ticket's state (the devops models have moved since), so only what was missing changes | Needs the patch to apply to the current files |
| Check out tree 697cd25 file by file | Simple | Would undo later work |
| Recreate the files by hand | No dependency on the patch | Slow and open to mistakes |

**Trade-off:** a one-off repair, accepted because it kept later work.

**Revisit when:** never in the code: it is a repair step.

## <a id="d3"></a>D3: One base class for the JSON-lines repositories

**Chosen:** an abstract generic `JsonLinesRepository` (PEP 695, five type parameters) that holds the path, the logger and the single `_append` and `_read_lines`; the three repositories lose their `__init__` and inherit it · **Where:** [`backend/devops/src/erp_devops/storage/json_lines/json_lines_repository.py:14`](../../../backend/devops/src/erp_devops/storage/json_lines/json_lines_repository.py#L14), [`backend/devops/src/erp_devops/storage/json_lines/json_lines_repository.py:45`](../../../backend/devops/src/erp_devops/storage/json_lines/json_lines_repository.py#L45), [`backend/devops/src/erp_devops/storage/json_lines/json_lines_repository.py:70`](../../../backend/devops/src/erp_devops/storage/json_lines/json_lines_repository.py#L70) · **Source:** K30 and the review round 1 follow-up

| Option | For | Against |
| --- | --- | --- |
| ✅ An abstract generic base | One copy of the file work, tested once. The call sites and the messages of the repositories stay unchanged. It is the shape the brief asked for. | One more base class in the hierarchy, on top of `BaseRepository` |
| A mixin without a generic base | No extra level of the hierarchy | Named by K30 as an alternative, with no reason recorded for rejecting it beyond the brief (open point) |
| Composition with a `JsonLinesFile` helper the repositories hold | A repository owns a collaborator | The review round 1 removed that class because a repository did not own it, and the three repositories then each kept private helpers (the copies K30 removed) |
| Private helpers copied in each repository | Same shape as the older [`backend/devops/src/erp_devops/storage/request/request_repository.py:193`](../../../backend/devops/src/erp_devops/storage/request/request_repository.py#L193) | The same two helpers three times, which the owner wants gone (no redundancy before the push) |

**Trade-off:** one extra base class for a single copy of the file work. `_append` refuses a line break and logs only the error type name, never a line's content ([`backend/devops/src/erp_devops/storage/json_lines/json_lines_repository.py:54`](../../../backend/devops/src/erp_devops/storage/json_lines/json_lines_repository.py#L54)).

**Revisit when:** a second kind of file store appears (not JSON lines), or a mixin is wanted for the audit as well.

## <a id="d4"></a>D4: One base class for the services that audit

**Chosen:** an abstract generic `AuditingService` holding the audit repository and the one `_record` that gives an entry its identifier and time; `AgentRunService`, `AgentRightsService` and, since K31, `AuditService` subclass it · **Where:** [`backend/devops/src/erp_devops/service/audit/auditing_service.py:17`](../../../backend/devops/src/erp_devops/service/audit/auditing_service.py#L17), [`backend/devops/src/erp_devops/service/audit/auditing_service.py:45`](../../../backend/devops/src/erp_devops/service/audit/auditing_service.py#L45), [`backend/devops/src/erp_devops/service/agent_run/agent_run_service.py:25`](../../../backend/devops/src/erp_devops/service/agent_run/agent_run_service.py#L25), [`backend/devops/src/erp_devops/service/agent_rights/agent_rights_service.py:22`](../../../backend/devops/src/erp_devops/service/agent_rights/agent_rights_service.py#L22) · **Source:** review round 1 and K30

| Option | For | Against |
| --- | --- | --- |
| ✅ A base class with `_record` | D576 forbids a service depending on another, and a base class is no dependency. One copy of the entry building. | The audit entry is built in a base the reader must find |
| Call `AuditService.record` from the other services | One copy | A service would depend on another service (D576) |
| A private `_record` repeated in each service | Independent services | The copy K30 removed |

**Trade-off:** one base for one copy. K31 moved `AuditService` onto it too, so `uuid4().hex` appears only in the base (see [D13](#d13)).

**Revisit when:** a service needs an entry the base cannot build.

## <a id="d5"></a>D5: `agent_rights` in the plural

**Chosen:** [`backend/devops/src/erp_devops/service/agent_rights/agent_rights_service.py:24`](../../../backend/devops/src/erp_devops/service/agent_rights/agent_rights_service.py#L24) · **Source:** review

| Option | For | Against |
| --- | --- | --- |
| ✅ `agent_rights` | The previous finding allowed it, and the service handles the set of rights of a repository | Differs from `storage/agent_right/` |
| `agent_right` | Same name in every layer | Not chosen by the review. The reason is not recorded (open point) |

**Trade-off:** one naming exception.

**Revisit when:** the rename of T1.44 touches these files.

## <a id="d6"></a>D6: Services built from the store, like `RequestService`

**Chosen:** [`backend/devops/src/erp_devops/service/agent_run/agent_run_service.py:49`](../../../backend/devops/src/erp_devops/service/agent_run/agent_run_service.py#L49) and [`backend/devops/src/erp_devops/api/app_factory.py:164-167`](../../../backend/devops/src/erp_devops/api/app_factory.py#L164-L167) · **Source:** review

| Option | For | Against |
| --- | --- | --- |
| ✅ `StoreConfig` first, optional repositories built by default | Matches `RequestService`, and tests can pass their own repositories | The service names the repository classes |
| A `from_store` constructor | A named entry point | Removed by the review, which asked for the `RequestService` shape |

**Trade-off:** a slightly longer constructor for one shape across services.

**Revisit when:** a service needs repositories of another kind.

## <a id="d7"></a>D7: Validating the body inside the endpoint

**Chosen:** [`backend/devops/src/erp_devops/api/v1/runs/agent_run_router.py:30`](../../../backend/devops/src/erp_devops/api/v1/runs/agent_run_router.py#L30) · **Source:** PLAN.md assumptions

| Option | For | Against |
| --- | --- | --- |
| ✅ Validate in the handler | A model exception becomes a 422 and never a 500, whatever problem handler exists | Code repeated per endpoint |
| A Pydantic body parameter | Less code | The problem handler of T1.06 was unknown, so the plan did not rely on it |

**Trade-off:** more code for a safe answer.

**Revisit when:** the problem handler maps model exceptions to 422 for every route.

## <a id="d8"></a>D8: Keeping customer data out of a run

**Chosen:** [`backend/devops/src/erp_devops/models/runs/agent_run.py:68`](../../../backend/devops/src/erp_devops/models/runs/agent_run.py#L68) and [`backend/devops/src/erp_devops/models/runs/agent_write.py:36`](../../../backend/devops/src/erp_devops/models/runs/agent_write.py#L36) · **Source:** PLAN.md assumptions

| Option | For | Against |
| --- | --- | --- |
| ✅ References only | Extra keys are refused and a reference is one word with no space, so free text cannot be stored (criterion 3) | The customer reference is trusted to be an opaque identifier |
| Scrubbing text | Accepts free text | Hard to prove nothing is kept |

**Trade-off:** a strict record for a safe store.

**Revisit when:** a specification lists fields beyond E-F25-10.

## <a id="d9"></a>D9: Forbidden rights live in code

**Chosen:** [`backend/devops/src/erp_devops/service/agent_rights/agent_rights_service.py:69`](../../../backend/devops/src/erp_devops/service/agent_rights/agent_rights_service.py#L69) · **Source:** PLAN.md assumptions

| Option | For | Against |
| --- | --- | --- |
| ✅ Code, always refused and audited as refused | BR-F25-05 says "Configurable: No" | A new forbidden right needs a release |
| A stored list | Editable | A person could edit the rule away |

**Trade-off:** rigidity for safety.

**Revisit when:** BR-F25-05 changes.

## <a id="d10"></a>D10: Who builds the default audit repository

**Chosen:** `AuditingService.__init__` takes the audit repository and the logger, and each subclass builds its default `AuditRepository` from `StoreConfig` and calls `super().__init__(audit, logger)` · **Where:** [`backend/devops/src/erp_devops/service/audit/auditing_service.py:31`](../../../backend/devops/src/erp_devops/service/audit/auditing_service.py#L31), [`backend/devops/src/erp_devops/service/agent_run/agent_run_service.py:70`](../../../backend/devops/src/erp_devops/service/agent_run/agent_run_service.py#L70), [`backend/devops/src/erp_devops/service/agent_rights/agent_rights_service.py:60`](../../../backend/devops/src/erp_devops/service/agent_rights/agent_rights_service.py#L60) · **Source:** K30

| Option | For | Against |
| --- | --- | --- |
| ✅ Repository in the base constructor, default built by the subclass | The base owns its attribute and logger, so `_record` has no hidden dependency, and the base does not depend on `StoreConfig` | Each subclass repeats one line |
| Subclasses set `self.audit` and the base declares only `_record` | Smaller base | `_record` would rely on an attribute the base does not own |
| A shared constructor that also takes the store | No repeated line | The base would depend on `StoreConfig` |

**Trade-off:** one repeated line for a base with no hidden dependency.

**Revisit when:** a third audited service needs a different default repository.

## <a id="d11"></a>D11: Testing the two bases

**Chosen:** `SampleJsonLinesRepository` and `SampleAuditingService`, minimal concrete subclasses in their own files, calling the private helpers through public wrapper methods · **Where:** [`backend/devops/tests/storage/json_lines/sample_json_lines_repository.py:1`](../../../backend/devops/tests/storage/json_lines/sample_json_lines_repository.py#L1), [`backend/devops/tests/service/audit/sample_auditing_service.py:1`](../../../backend/devops/tests/service/audit/sample_auditing_service.py#L1) · **Source:** K30

| Option | For | Against |
| --- | --- | --- |
| ✅ Sample subclasses | Each base is covered once, with no mock ([`AGENT.md`](../../../AGENT.md) "Tests" prefers real things), and the repositories keep their own tests | Two small helper classes, one class per file |
| Test the helpers only through the real repositories | No helper class | The base would be covered only indirectly, three times |
| `unittest.mock` | Quick | [`AGENT.md`](../../../AGENT.md) forbids it in tests |

**Trade-off:** two helper files for direct coverage of the bases.

**Revisit when:** the bases are exercised enough through the real classes that the samples add nothing.

## <a id="d12"></a>D12: The README tree after K30

**Chosen:** one `storage/exceptions/` entry, a new `json_lines/` entry, and the flow text naming the two bases · **Where:** [`backend/devops/README.md`](../../../backend/devops/README.md) · **Source:** K30

| Option | For | Against |
| --- | --- | --- |
| ✅ One entry per folder | The tree matches the folder, with no redundancy | None found |
| Keep the duplicated `exceptions/` line | No edit | A line that names the same folder twice |

**Trade-off:** none to name.

**Revisit when:** the folder layout changes again.

## <a id="d13"></a>D13: AuditService on the AuditingService base

**Chosen:** `AuditService` subclasses `AuditingService`, and `record` calls `self._record`, keeping its own INFO and WARNING lines · **Where:** [`backend/devops/src/erp_devops/service/audit/audit_service.py:19`](../../../backend/devops/src/erp_devops/service/audit/audit_service.py#L19), [`backend/devops/src/erp_devops/service/audit/audit_service.py:84`](../../../backend/devops/src/erp_devops/service/audit/audit_service.py#L84) · **Source:** K31

| Option | For | Against |
| --- | --- | --- |
| ✅ Subclass the base, `record` wraps `_record` | One entry builder: `uuid4().hex` appears only in [`backend/devops/src/erp_devops/service/audit/auditing_service.py`](../../../backend/devops/src/erp_devops/service/audit/auditing_service.py). The public `record` and its logs are kept | The base's DEBUG line is logged too, beside `record`'s INFO line (it logs no subject) |
| Keep a copy of the entry builder in `record` | No change to `AuditService` | A third copy of the builder, which the owner wants gone (no redundancy before the push, review follow-up of D4) |

**Trade-off:** one extra DEBUG line for a single builder.

**Revisit when:** the audit needs an entry the base cannot build.

## <a id="d14"></a>D14: One attribute for the audit repository

**Chosen:** the repository is held once, as `audit`, passed to the base constructor, and `self.repository` is dropped · **Where:** [`backend/devops/src/erp_devops/service/audit/audit_service.py:50`](../../../backend/devops/src/erp_devops/service/audit/audit_service.py#L50) · **Source:** K31

| Option | For | Against |
| --- | --- | --- |
| ✅ `audit` only | No duplicate attribute. A search of `backend/devops/tests` and the api layer finds no reader of `service.repository`, and the conftest still passes the repository as the second positional argument | Any outside reader of `repository` would break |
| A `repository` alias beside `audit` | Keeps the old name | Redundant, and no caller read it |

**Trade-off:** a renamed attribute for no redundancy.

**Revisit when:** a caller outside the service needs the old name.

## 📝 Assumptions behind the choices

- `AgentRightsService` stays in `service/agent_rights/` (plural): supports [D5](#d5).
- The base classes are tested through sample subclasses, one class per file, with no mock: supports [D11](#d11).
- The subclass docstrings keep `path` and `logger` under Attributes: supports [D3](#d3) and [D10](#d10).
- The old `_record` repetition (accepted in round 1) is replaced by the base: supports [D4](#d4).
- No test read the old `repository` attribute of `AuditService`, and the extra DEBUG line is harmless: supports [D13](#d13) and [D14](#d14).
- No database is specified for the closed service: supports [D1](#d1).
