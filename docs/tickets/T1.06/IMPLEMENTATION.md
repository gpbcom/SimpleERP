# T1.06: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

The workers reported no decision. The choices below come from [PLAN.md](PLAN.md) and from the diff. Where the reason is not recorded, it is written as an open point.

## 🎯 Constraints

- Closed code never links or copies AGPL code, and its licence is not AGPL ([D388](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md), [D415](../../specs/06-decisions/technical/d415-supply-chain-controls.md)).
- Every service is a regular FastAPI application served by uvicorn on an application factory, with no command line ([`AGENT.md`](../../../AGENT.md)).
- Every model field has a validator that raises its own exception, and a model never logs ([`AGENT.md`](../../../AGENT.md)).
- A check is a test that CI runs with the others ([`AGENT.md`](../../../AGENT.md)).
- A ticket states nothing the specifications do not state, and an unknown answer is an assumption (TKT-8, [`.claude/rules/tickets.md`](../../../.claude/rules/tickets.md)).
- Entity pages: [E-F25-01](../../specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md), [E-F25-02](../../specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md), [E-F25-03](../../specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md), [E-F25-09](../../specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md), [E-F25-12](../../specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | Where the closed code is built | Staged in `backend/services/devops` of the AGPL repository | A private repository now | Closed code reaches the public repository until it is moved |
| [D2](#d2) | How it shares code with the open core | Own configuration and logging, third-party dependencies only | Reuse `erp_config`, `erp_logging`, `erp_models` | Some duplicated behaviour |
| [D3](#d3) | How "no AGPL source is copied" is checked | A pytest scanner of normalised lines, imports and dependencies | A licence header or review check | Conservative, may flag short common code |
| [D4](#d4) | Configuration of the skeleton | An empty `DevopsConfig` and `{}` | Invent settings | Later tickets add the fields |
| [D5](#d5) | Lifecycle | The application's lifespan, no `AsyncRunnable` | A runnable | None until a job exists |
| [D6](#d6) | Optional `release` of a request status | Required only when shipped | Always required, as the page says | A deviation from the page's wording |
| [D7](#d7) | Vulnerability case rules | Deadlines only if exploited, disclosure only after a fix | No cross-field rule | Dates stay optional |
| [D8](#d8) | Health model name | `ServiceHealth` | `HealthStatus` | A slightly different name from the platform |

## <a id="d1"></a>D1: Where the closed code is built

**Chosen:** a uv package in `backend/services/devops` of this checkout · **Where:** [`backend/services/devops/pyproject.toml:2-5`](../../../backend/services/devops/pyproject.toml#L2-L5) · **Source:** [PLAN.md](PLAN.md) assumptions

| Option | For | Against |
| --- | --- | --- |
| ✅ Stage it here | The agents can only write to this checkout. The ticket graph names this folder. T1.01 does the same for the private GitOps repository | The closed code is pushed to `gpbcom/SimpleERP` and `develop`, and the workspace lock lists it |
| Build it in a private repository | D415 chose separate repositories over folders | No agent can write there in this run |

**Trade-off:** the ticket is built where it can be, and the person approved the plan that said so. The follow-ups name what has to move.

**Revisit when:** the private repository exists, and before the repository or a release goes public.

## <a id="d2"></a>D2: Own configuration and logging, third-party dependencies only

**Chosen:** [`ConfigFileRepository`](../../../backend/services/devops/src/erp_devops/storage/config/config_file_repository.py#L16), [`ConfigService`](../../../backend/services/devops/src/erp_devops/service/config/config_service.py#L18) and [`LoggingService`](../../../backend/services/devops/src/erp_devops/service/logs/logging_service.py#L18) · **Where:** dependencies at [`pyproject.toml:8-14`](../../../backend/services/devops/pyproject.toml#L8-L14) · **Source:** [PLAN.md](PLAN.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ Write its own on fastapi, uvicorn, pydantic, pyyaml, colorlog | D388 forbids linking; the boundary check can then stay strict | Code that does what `erp_config` and `erp_logging` do, and a Dockerfile that lists the AGPL members to satisfy the shared lock |
| Depend on `erp_config`, `erp_logging`, `erp_models` | No duplication, as the other services do | Links AGPL code into closed code, which D388 forbids |

**Trade-off:** duplicated behaviour for a clean licence boundary.

**Revisit when:** the lawyer confirms the boundary (D388) or the service has its own lock in the private repository.

## <a id="d3"></a>D3: How "CI checks that no AGPL source is copied" is done

**Chosen:** [`AgplBoundaryScanner.offenders`](../../../backend/services/devops/tests/boundary/agpl_boundary_scanner.py#L165) in `tests/boundary/`, failing on a whole-file copy, a window of consecutive lines, an import of an AGPL package or a dependency on an AGPL project · **Source:** [PLAN.md](PLAN.md), assumption of the reviewer

| Option | For | Against |
| --- | --- | --- |
| ✅ A pytest in the service's tests | AGENT.md says a check is a test; CI runs it with the service's tests; it fails without a copy test, so the check is itself tested ([`test_agpl_boundary_scanner.py`](../../../backend/services/devops/tests/boundary/test_agpl_boundary_scanner.py)) | Lines are matched after stripping and dropping blanks, so a renamed copy passes. The size thresholds (5 and 20 lines) are the planner's choice, no measurement backs them |
| A script of `.github/scripts/` | Could scan before the tests | Not in the service's own CI, which D388 and the plan keep apart from the harness |
| Review by reading | No code | Not enforceable, so not a check |

**Trade-off:** the test fails rather than skips when the AGPL tree is not found ([`test_agpl_boundary.py:10-14`](../../../backend/services/devops/tests/boundary/test_agpl_boundary.py#L10-L14)), so a CI checkout of the closed service alone must set `ERP_AGPL_SOURCES`.

**Revisit when:** the service lives in its own repository (it would need the AGPL tree fetched), or the thresholds flag honest code. The reason the script option was not chosen is an open point: the plan gives only the first option.

## <a id="d4"></a>D4: An empty configuration

**Chosen:** `DevopsConfig` without a field and `conf/app.yaml` as `{}` · **Where:** [`devops_config.py`](../../../backend/services/devops/src/erp_devops/models/config/devops_config.py) · **Source:** [PLAN.md](PLAN.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ No field | The specifications name no setting for the skeleton (TKT-8); an unknown key stops the service | The configuration is empty for now |
| Placeholder settings | A visible example | Invents facts nobody specified |

**Trade-off:** the validation path is built and tested with nothing to validate.

**Revisit when:** T1.08 and T1.11 add their settings (for example the triage targets of BR-F25-14).

## <a id="d5"></a>D5: The lifecycle is the application's

**Chosen:** the lifespan logs the start and the stop ([`app_lifespan.py:35-48`](../../../backend/services/devops/src/erp_devops/api/http/app_lifespan.py#L35-L48)) · **Source:** [PLAN.md](PLAN.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ Lifespan only | AGENT.md reserves `AsyncRunnable` for a job beside the service, and none exists | Nothing is initialised yet |
| An `AsyncRunnable` | Ready for later jobs | An empty runnable, and it would use the open core's lifecycle library, which D2 forbids |

**Trade-off:** none today.

**Revisit when:** the first job (the intake relay or a triage consumer) arrives. Whether a closed lifecycle base class is needed is an open point.

## <a id="d6"></a>D6: `release` is optional until shipped

**Chosen:** `release` is `Optional` and [`validate_shipped_has_release`](../../../backend/services/devops/src/erp_devops/models/requests/request_status.py#L113) refuses a shipped status without it · **Source:** [PLAN.md](PLAN.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ Required only when shipped | A received, studied or planned request has no release yet | The page marks the field required, so the model is looser than its wording |
| Always required | Follows the page | A planned request could not be stored |

**Trade-off:** the reviewer accepted the reading of BR-F25-09. The decline reason is left to T1.26.

**Revisit when:** the entity page is corrected or T1.26 builds the status flow.

## <a id="d7"></a>D7: The vulnerability case rules

**Chosen:** [`validate_rules`](../../../backend/services/devops/src/erp_devops/models/vulnerabilities/vulnerability_case.py#L189) refuses deadlines unless exploited and a disclosure without a fix, and all dates stay optional · **Source:** [PLAN.md](PLAN.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ Two cross-field rules, optional dates | Read from "if exploited" and "after the fix" on E-F25-12; T1.28 computes the dates | A deadline cannot be stored before a case is marked exploited |
| No cross-field rule | Simpler model | The rules would live only in a later ticket |

**Trade-off:** the rules are in the model, so no layer can store an invalid case.

**Revisit when:** T1.28 computes the dates and needs to store them earlier.

## <a id="d8"></a>D8: The health model is named `ServiceHealth`

**Chosen:** [`ServiceHealth`](../../../backend/services/devops/src/erp_devops/models/health/service_health.py) · **Source:** [PLAN.md](PLAN.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ `ServiceHealth` | No file matches the platform's file word for word, so the boundary scan stays clean | A different name for the same idea |
| `HealthStatus` | The platform's name | Would be a copy the scanner may flag (D3) |

**Trade-off:** a different name for a clean boundary.

**Revisit when:** the boundary check no longer flags small shared files.

## 📝 Assumptions behind the choices

- Staging in this checkout: the plan flagged it and the person approved it: supports [D1](#d1).
- Third-party-only dependencies and a proprietary licence (D388): supports [D2](#d2).
- The boundary method is the most conservative reading: supports [D3](#d3).
- An empty `DevopsConfig`: supports [D4](#d4).
- The application's lifecycle, no `AsyncRunnable`: supports [D5](#d5).
- `release` optional until shipped: supports [D6](#d6).
- The E-F25-12 deadlines and disclosure rules from "if exploited" and "after the fix": supports [D7](#d7).
- The health model name: supports [D8](#d8).
