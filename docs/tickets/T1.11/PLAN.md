# T1.11: Triage targets, plan

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [E-F25-11 Triage](../../specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md)
- [BR-F25-14](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md)
- [📝 UC-F25-21 Triage requests by severity and priority](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md)
- [📏 BR-F25-07 Approval before Ready](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md)
- [🗃️ E-F25-03 USER ticket](../../specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md)
- [📜 D438 Repository layout](../../specs/06-decisions/technical/d438-repository-layout.md)
- [📜 D408 Performance targets and resource profiles](../../specs/06-decisions/technical/d408-performance-and-profiles.md)
- [🏗️ Repository layout](../../technical/architecture/repository-layout.md)
- [S-F25-21](../../specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-21-triage-board.md)
<!-- /ticket:specs -->

## Summary

T1.11 builds the triage of a USER ticket (E-F25-11, BR-F25-14, UC-F25-21) in the `backend/services/devops` service that T1.06 and T1.08 set up (package `erp_devops`), with no API and no storage. The plan has 17 tasks in 5 waves.

- **Wave 1:** eight test-writer tasks, one per behaviour: the enums, the triage-target configuration models, the Triage and TriageTimeLeft models, the Reach model, the config wiring in `conf/app.yaml`, the Clock, the TriageService and the TriagePrioritiser.
- **Waves 2 to 4:** the implementations, one concern each, each depending on its tests. Models: enums, targets config, Reach, then Triage. Service: Clock, then the prioritiser and the triage service. Config: the DevopsConfig field and `conf/app.yaml`.
- **Wave 5:** a doc-writer task updates the READMEs and graphify graphs of `backend/services/devops`, `backend/services` and `backend` (TKT-29).

The defaults are critical 4 h / 48 h, high 24 h / 240 h, normal 120 h / next release, and low next release only. The time left comes from an injected Clock, so tests with a fixed clock give the same result on every run. A FixedClock at 2026-11-12 09:00 UTC reproduces the E-F25-11 example (acknowledge by 13:00, resolve by 2026-11-14 09:00). There are no screens; the triage board is T1.24.

T1.06 and T1.08 have no plan yet, so the service's names (package `erp_devops`, root config `DevopsConfig`, uv package `devops`) are assumed from the platform service. The assumptions list records this and every other point the specifications leave open.

## Assumptions

- The devops service lives in the private repository of the closed service (phase page, "Where the code lives"), created by T1.06; whether this checkout can hold the ticket's code is settled at planning.
- The roadmap names the devops service but no module path inside it; the planner chooses it under `AGENT.md`.
- The formula for priority from reach and votes is not given (E-F25-11 says "from reach and votes"); the most conservative option, a computed number kept in the model, is taken and recorded by the planner.
- Notifications to maintainers (critical ticket arrives, target near) are in UC-F25-21 but not in the roadmap row; left out of this ticket.
- The "next release" target has no duration; it is kept as a configured value, not a computed time.
- The ticket touches no screen (S-F25-21 is built by T1.24) and no budget (D408 targets apply to the screens of T1.24).
- `docs/tickets/T1.11/tests-evidences/` holds an empty `.gitkeep` so the folder exists.
- The relayed user request was `/issue-plan P1`, addressed to the coordinator; nothing was done for it beyond opening T1.11.
- Where the code goes: the ticket's code is built in this checkout's `backend/services/devops/`, the folder the ticket graph names for T1.11. It sits on the skeleton of the prerequisites T1.06 and T1.08. Moving it into the private repository of the closed service, if T1.06 creates one, is the person's call, not an agent's.
- T1.06 has no `PLAN.md` yet, so the skeleton's names are inferred from the platform service: the package is `erp_devops`, the uv package is `devops`, the root config is `DevopsConfig` in `erp_devops/models/config/devops_config.py` with its exceptions in `models/config/exceptions/`, and the service has `conf/app.yaml` and `tests/conf/`. If T1.06 chose other names, K05 and K14 use the real ones, and the plan change is approved and recorded (TKT-11).
- Severity comes from the agents' proposal (T1.16), which a maintainer confirms (BR-F25-07). This ticket does not derive severity from the effect. `TriageService.triage` takes the confirmed severity, and the targets run from the clock time of that confirmation.
- Priority is a rank, 1 being the first (the E-F25-11 example). It orders tickets by companies affected, then users, then votes, each descending, with ties going to the lowest ticket number. This avoids inventing weights between companies, users and votes.
- Targets are whole hours: critical 4 h and 48 h, high 24 h and 240 h. Normal is 120 h to acknowledge and the next release to resolve, which reads "normal 5 days and the next release" as acknowledgement, then resolution. Low has no acknowledgement target, because the specifications give none, and resolves at the next release. All of them can be changed in `conf/app.yaml`. Days are calendar days, not working days.
- The "next release" target is a flag (`resolve_at_next_release`), not a computed time, so it never makes a triage late by the clock (the TICKET.md assumption).
- The E-F25-11 lifecycle is split into a stage (triaged, acknowledged, resolved) and the state field (on time, late). Only the transitions in the diagram are allowed. A late triage that was never acknowledged cannot be acknowledged (there is no Late -> Acknowledged), and resolving needs the triage to be acknowledged or late.
- A target counts as passed only when the clock is strictly after it; at exactly the target, the triage is still on time. A late triage stays late until it is resolved.
- "Flagged to the maintainers" means the state is late, `TriageService.flag_late` returns the triage, and a WARNING is logged. No notification channel is built, since the notifications of UC-F25-21 are out of scope per TICKET.md.
- The ticket adds no storage and no API endpoint. T1.16 (writing the proposal) and T1.24 (the board) build on these models and services.
- A `TriageTarget` whose acknowledgement target is longer than its resolution target is refused, and so is a `Triage` whose `acknowledge_by` comes after its `resolve_by`.
- The ticket a triage belongs to is identified by its GitHub issue number, an integer of at least 1 (E-F25-03 example #313).
- There are no screens and no Playwright task: TICKET.md says "➖ No screen", and the triage board S-F25-21 belongs to T1.24.
- The relayed user request was "/issue-plan P1", which was addressed to the coordinator. This planner acted only on its brief, planning T1.11, and changed no file.

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07), [K08](#k08) | 8 of 8 |
| 2 | [K09](#k09), [K10](#k10), [K11](#k11), [K12](#k12) | 4 of 4 |
| 3 | [K13](#k13), [K14](#k14), [K15](#k15) | 3 of 3 |
| 4 | [K16](#k16) | 1 of 1 |
| 5 | [K17](#k17) | 1 of 1 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests: triage enums (Severity, TriageStage, TriageState) | 🧪 test-writer | none | [K09](#k09) |
| 1 | [K02](#k02) Tests: TriageTarget and TriageTargetsConfig configuration models | 🧪 test-writer | none | [K10](#k10) |
| 1 | [K03](#k03) Tests: Triage and TriageTimeLeft models | 🧪 test-writer | none | [K13](#k13) |
| 1 | [K04](#k04) Tests: Reach model | 🧪 test-writer | none | [K11](#k11) |
| 1 | [K05](#k05) Tests: triage targets read from the service configuration | 🧪 test-writer | none | [K14](#k14) |
| 1 | [K06](#k06) Tests: Clock and SystemClock | 🧪 test-writer | none | [K12](#k12) |
| 1 | [K07](#k07) Tests: TriageService (targets, time left, lateness, lifecycle) | 🧪 test-writer | none | [K16](#k16) |
| 1 | [K08](#k08) Tests: TriagePrioritiser (priority from reach) | 🧪 test-writer | none | [K15](#k15) |
| 2 | [K09](#k09) Models: triage enums | 🐍 implementer | [K01](#k01) | [K13](#k13), [K17](#k17) |
| 2 | [K10](#k10) Models: TriageTarget and TriageTargetsConfig with their exceptions | 🐍 implementer | [K02](#k02) | [K14](#k14), [K16](#k16), [K17](#k17) |
| 2 | [K11](#k11) Models: Reach with its exceptions | 🐍 implementer | [K04](#k04) | [K15](#k15), [K17](#k17) |
| 2 | [K12](#k12) Service: Clock and SystemClock | 🐍 implementer | [K06](#k06) | [K16](#k16), [K17](#k17) |
| 3 | [K13](#k13) Models: Triage and TriageTimeLeft with their exceptions | 🐍 implementer | [K03](#k03), [K09](#k09) | [K16](#k16), [K17](#k17) |
| 3 | [K14](#k14) Config: triage_targets section in DevopsConfig and conf/app.yaml | 🐍 implementer | [K05](#k05), [K10](#k10) | [K17](#k17) |
| 3 | [K15](#k15) Service: TriagePrioritiser | 🐍 implementer | [K08](#k08), [K11](#k11) | [K17](#k17) |
| 4 | [K16](#k16) Service: TriageService (targets, time left, lateness, lifecycle) | 🐍 implementer | [K07](#k07), [K10](#k10), [K12](#k12), [K13](#k13) | [K17](#k17) |
| 5 | [K17](#k17) Docs: devops service README and the READMEs above it | 📝 doc-writer | [K09](#k09), [K10](#k10), [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14), [K15](#k15), [K16](#k16) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests: triage enums (Severity, TriageStage, TriageState)"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests: TriageTarget and TriageTargetsConfig configuration models"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests: Triage and TriageTimeLeft models"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Tests: Reach model"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Tests: triage targets read from the service configuration"]:::test_writer
    K06["K06 · 🧪 test-writer<br/>Tests: Clock and SystemClock"]:::test_writer
    K07["K07 · 🧪 test-writer<br/>Tests: TriageService (targets, time left, lateness, lifecycle)"]:::test_writer
    K08["K08 · 🧪 test-writer<br/>Tests: TriagePrioritiser (priority from reach)"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K09["K09 · 🐍 implementer<br/>Models: triage enums"]:::implementer
    K10["K10 · 🐍 implementer<br/>Models: TriageTarget and TriageTargetsConfig with their exceptions"]:::implementer
    K11["K11 · 🐍 implementer<br/>Models: Reach with its exceptions"]:::implementer
    K12["K12 · 🐍 implementer<br/>Service: Clock and SystemClock"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K13["K13 · 🐍 implementer<br/>Models: Triage and TriageTimeLeft with their exceptions"]:::implementer
    K14["K14 · 🐍 implementer<br/>Config: triage_targets section in DevopsConfig and conf/app.yaml"]:::implementer
    K15["K15 · 🐍 implementer<br/>Service: TriagePrioritiser"]:::implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K16["K16 · 🐍 implementer<br/>Service: TriageService (targets, time left, lateness, lifecycle)"]:::implementer
  end
  subgraph W5["Wave 5"]
    direction TB
    K17["K17 · 📝 doc-writer<br/>Docs: devops service README and the READMEs above it"]:::doc_writer
  end
  K01 --> K09
  K02 --> K10
  K04 --> K11
  K06 --> K12
  K03 --> K13
  K09 --> K13
  K05 --> K14
  K10 --> K14
  K08 --> K15
  K11 --> K15
  K07 --> K16
  K10 --> K16
  K12 --> K16
  K13 --> K16
  K09 --> K17
  K10 --> K17
  K11 --> K17
  K12 --> K17
  K13 --> K17
  K14 --> K17
  K15 --> K17
  K16 --> K17
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests: triage enums (Severity, TriageStage, TriageState)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K09](#k09) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/tests/models/triage/enums/test_severity.py`
- `backend/services/devops/tests/models/triage/enums/test_triage_stage.py`
- `backend/services/devops/tests/models/triage/enums/test_triage_state.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the three files, and `uv run --package devops pytest backend/services/devops/tests/models/triage/enums -n 2` fails only because `erp_devops.models.triage.enums` does not exist yet.

**Brief:**

Write the tests of the three enums of the triage, before their code (TKT-4). Specs: E-F25-11 Triage (docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md: severity critical/high/normal/low, state on time/late, lifecycle Triaged/Acknowledged/Late/Resolved), BR-F25-14 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md), UC-F25-21 (docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md), D438 layout (docs/specs/06-decisions/technical/d438-repository-layout.md). The service skeleton backend/services/devops (package erp_devops, uv package devops) comes from the prerequisite tickets T1.06/T1.08.

The enums are imported from the package `erp_devops.models.triage.enums` (its __init__ re-exports them):
- `Severity` (StrEnum, @unique): CRITICAL="critical", HIGH="high", NORMAL="normal", LOW="low".
- `TriageStage` (StrEnum, @unique): TRIAGED="triaged", ACKNOWLEDGED="acknowledged", RESOLVED="resolved" (the lifecycle of E-F25-11; Late is carried by the state).
- `TriageState` (StrEnum, @unique): ON_TIME="on_time", LATE="late".
For each enum: one `Test<Enum>` class per file asserting exactly these members and values, that it is a StrEnum, that a value builds the member (`Severity("critical") is Severity.CRITICAL`), and that an unknown value raises ValueError. Follow AGENT.md "Tests": no __init__.py, sentence-like names, parametrize. Mirror the layout of backend/services/platform/tests/models/health/enums/test_health_state.py.

### <a id="k02"></a>K02: Tests: TriageTarget and TriageTargetsConfig configuration models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K10](#k10) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/tests/models/config/triage_targets/test_triage_target.py`
- `backend/services/devops/tests/models/config/triage_targets/test_triage_targets_config.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on both files, and `uv run --package devops pytest backend/services/devops/tests/models/config/triage_targets -n 2` fails only because `erp_devops.models.config.triage_targets` does not exist yet.

**Brief:**

Write the tests of the configuration models of the triage targets, before their code (TKT-4). Specs: BR-F25-14 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md: "Configurable: the targets per severity, critical 4 hours and 2 days, high 1 day and 10 days, normal 5 days and the next release"; example "wrong label: low, next release"), UC-F25-21 (docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md), E-F25-11 (docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

Models, both subclasses of `erp_config.models.config_section.ConfigSection` (frozen, extra forbid, validate_default):
1. `erp_devops.models.config.triage_targets.triage_target.TriageTarget`: `acknowledge_within_h: Optional[int]` (default None = no acknowledgement target), `resolve_within_h: Optional[int]` (default None), `resolve_at_next_release: bool` (default True). Ints are >= 1 (ClassVars ACKNOWLEDGE_WITHIN_H_MIN = RESOLVE_WITHIN_H_MIN = 1), bool refused where an int is expected, non-bool refused for the flag. Cross-field (model_validator after): exactly one of `resolve_within_h` and `resolve_at_next_release` (both or neither -> SETriageTargetAmbiguousResolution); `acknowledge_within_h` greater than `resolve_within_h` -> SETriageTargetAcknowledgeAfterResolve. Field exceptions SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveWithinH, SETriageTargetInvalidResolveAtNextRelease, all subclasses of SEInvalidTriageTargetException.
2. `erp_devops.models.config.triage_targets.triage_targets_config.TriageTargetsConfig`: fields `critical`, `high`, `normal`, `low` (TriageTarget), defaults critical (4, 48, False), high (24, 240, False), normal (120, None, True), low (None, None, True) as (acknowledge_within_h, resolve_within_h, resolve_at_next_release). A mapping or a TriageTarget is accepted, None becomes the default, any other type raises SETriageTargetsConfigInvalidCritical/High/Normal/Low (subclasses of SEInvalidTriageTargetsConfigException); a nested bad value raises the TriageTarget exception.
Every exception is imported from `erp_devops.models.config.triage_targets.exceptions`.
Each file has one Test&lt;Model> class with the six model tests of AGENT.md "Tests" (test_defaults, test_full_valid_construction, test_none_becomes_the_default, test_rejects_bad_values, test_rejects_unknown_keys, test_round_trip), plus the cross-field rules, that the field exceptions share the model base, and that the model is a ConfigSection. Model them on backend/services/platform/tests/models/config/test_platform_config.py.

Plan change (approved by the person, TKT-11): the default of `resolve_at_next_release` is derived. It is False when `resolve_within_h` is given and True otherwise, so `{"acknowledge_within_h": 2, "resolve_within_h": 24}` is a 24-hour target and `{"acknowledge_within_h": 120}` resolves at the next release. A target is ambiguous only when `resolve_within_h` is given and `resolve_at_next_release` is given as true, and has no resolution when `resolve_within_h` is absent and `resolve_at_next_release` is given as false. In `test_triage_targets_config.py`, `test_a_nested_ambiguous_resolution_is_refused` names both explicitly (`{"critical": {"resolve_within_h": 48, "resolve_at_next_release": true}}`), and `test_triage_target.py` covers the derived default (only `resolve_within_h` given: False; neither given: True).

### <a id="k03"></a>K03: Tests: Triage and TriageTimeLeft models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K13](#k13) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/tests/models/triage/test_triage.py`
- `backend/services/devops/tests/models/triage/test_triage_time_left.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on both files, and `uv run --package devops pytest backend/services/devops/tests/models/triage/test_triage.py backend/services/devops/tests/models/triage/test_triage_time_left.py -n 2` fails only because the models do not exist yet.

**Brief:**

Write the tests of the Triage entity model and of the time-left value, before their code (TKT-4). Specs: E-F25-11 Triage (docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md: ticket link, severity default normal, priority computed number, acknowledge by / resolve by date and time, state on time/late default on time, lifecycle), E-F25-03 USER ticket (docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md: the issue, e.g. #313), BR-F25-14 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md), UC-F25-21 (docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). Ticket acceptance criterion 6: the Triage model has the six model tests of AGENT.md.

1. `erp_devops.models.triage.triage.Triage` (BaseModel, extra forbid, frozen): `ticket: int` (required, the GitHub issue number, >= 1, TICKET_MIN), `severity: Severity` (default normal; accepts the member or its value), `priority: int` (required, >= 1, PRIORITY_MIN; 1 is first), `acknowledge_by: Optional[datetime]` (default None), `resolve_by: Optional[datetime]` (default None), `resolve_at_next_release: bool` (default True), `stage: TriageStage` (default triaged), `state: TriageState` (default on_time). Datetimes accept a datetime or an ISO 8601 text and must be timezone-aware (naive refused). Bool refused for ints. Cross-field: exactly one of resolve_by and resolve_at_next_release (else SETriageAmbiguousResolution); acknowledge_by after resolve_by -> SETriageAcknowledgeAfterResolve. Field exceptions SETriageInvalidTicket, SETriageInvalidSeverity, SETriageInvalidPriority, SETriageInvalidAcknowledgeBy, SETriageInvalidResolveBy, SETriageInvalidResolveAtNextRelease, SETriageInvalidStage, SETriageInvalidState, all subclasses of SEInvalidTriageException.
2. `erp_devops.models.triage.triage_time_left.TriageTimeLeft` (frozen, extra forbid): `acknowledge_left_s: Optional[int]`, `resolve_left_s: Optional[int]`, both default None, negative allowed (a passed target), bool and non-int refused: SETriageTimeLeftInvalidAcknowledgeLeftS, SETriageTimeLeftInvalidResolveLeftS, subclasses of SEInvalidTriageTimeLeftException.
Enums come from `erp_devops.models.triage.enums` (Severity, TriageStage, TriageState) and every exception from `erp_devops.models.triage.exceptions`. One Test&lt;Model> class per file with the six model tests of AGENT.md "Tests" plus the cross-field rules, the aware-datetime rule, frozen, and the shared base. Use the E-F25-11 example values (ticket 313, acknowledge by 2026-11-12 13:00 UTC, resolve by 2026-11-14 09:00 UTC).

### <a id="k04"></a>K04: Tests: Reach model

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K11](#k11) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/tests/models/reach/test_reach.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the file, and `uv run --package devops pytest backend/services/devops/tests/models/reach -n 2` fails only because `erp_devops.models.reach` does not exist yet.

**Brief:**

Write the tests of the reach of a USER ticket, from which its priority is computed, before its code (TKT-4). Specs: BR-F25-14 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md: "a priority from its reach (companies and users affected, votes)"), E-F25-11 (docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md: priority "from reach and votes"), UC-F25-21 (docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

`erp_devops.models.reach.reach.Reach` (BaseModel, extra forbid, frozen): `companies: int`, `users: int`, `votes: int`, each default 0, each >= 0 (ClassVars COMPANIES_MIN, USERS_MIN, VOTES_MIN = 0), bool and non-int refused, None becomes the default. Exceptions from `erp_devops.models.reach.exceptions`: SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, subclasses of SEInvalidReachException. One TestReach class with the six model tests of AGENT.md "Tests" (use the example of 40 companies from BR-F25-14), the shared base and frozen.

### <a id="k05"></a>K05: Tests: triage targets read from the service configuration

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K14](#k14) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/tests/conf/test_app_yaml_triage_targets.py`
- `backend/services/devops/tests/models/config/test_devops_config_triage_targets.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on both files, and `uv run --package devops pytest backend/services/devops/tests/conf/test_app_yaml_triage_targets.py backend/services/devops/tests/models/config/test_devops_config_triage_targets.py -n 2` fails only because the triage_targets field, its section and its exception do not exist yet.

**Brief:**

Write the tests showing that the triage targets come from the service's configuration (ticket acceptance criterion 1), before the code (TKT-4). Specs: BR-F25-14 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md, "Configurable": critical 4 hours and 2 days, high 1 day and 10 days, normal 5 days and the next release), UC-F25-21 (docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md), AGENT.md Layout (`conf/app.yaml`: the configuration, with every default written out).

The root configuration of the devops service is T1.06's `DevopsConfig` in `erp_devops.models.config.devops_config` (if T1.06 named it differently, use its real root config class and report the name). It gains a field `triage_targets: TriageTargetsConfig` (from `erp_devops.models.config.triage_targets.triage_targets_config`), default `TriageTargetsConfig()`; None becomes the default; a value that is neither a mapping nor a TriageTargetsConfig raises `SEDevopsConfigInvalidTriageTargets` (from `erp_devops.models.config.exceptions`, a subclass of the DevopsConfig model base exception).
1. tests/conf/test_app_yaml_triage_targets.py, class TestAppYamlTriageTargets: backend/services/devops/conf/app.yaml has a `triage_targets` section with the four severities and every field of each written out; loading it with `erp_config.loading.app_config_loader.AppConfigLoader(DevopsConfig, path, EnvironmentOverrides("erp", {}))` gives `config.triage_targets == TriageTargetsConfig()`, i.e. critical 4/48 h, high 24/240 h, normal 120 h and next release, low next release; a copy of app.yaml in tmp_path with `critical.acknowledge_within_h: 2` loads 2 (the value comes from the file). Model it on backend/services/platform/tests/conf/test_app_yaml.py.
2. tests/models/config/test_devops_config_triage_targets.py, class TestDevopsConfigTriageTargets: the default, a mapping accepted, None becomes the default, bad types refused with SEDevopsConfigInvalidTriageTargets, a nested bad value raises the TriageTarget exception, round trip.

### <a id="k06"></a>K06: Tests: Clock and SystemClock

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K12](#k12) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/tests/service/clock/test_clock.py`
- `backend/services/devops/tests/service/clock/test_system_clock.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on both files, and `uv run --package devops pytest backend/services/devops/tests/service/clock -n 2` fails only because `erp_devops.service.clock` does not exist yet.

**Brief:**

Write the tests of the clock the triage reads the time from, before its code (TKT-4). The time left is the target minus the clock, and tests use a fixed clock so that it is the same on every run (ticket acceptance criterion 5). Specs: BR-F25-14 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md), UC-F25-21 (docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

- `erp_devops.service.clock.clock.Clock`: an abstract base class (abc.ABC) with one abstract method `now(self) -> datetime`. TestClock: it cannot be instantiated, and a subclass defining `now` can.
- `erp_devops.service.clock.system_clock.SystemClock(Clock)`, constructor `SystemClock(logger: Optional[Logger] = None)`: `now()` returns a timezone-aware datetime in UTC (tzinfo utcoffset zero), between `datetime.now(timezone.utc)` read just before and just after the call. TestSystemClock covers these.
No mocks (AGENT.md Tests).

### <a id="k07"></a>K07: Tests: TriageService (targets, time left, lateness, lifecycle)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K16](#k16) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/tests/service/triage/triage_service/conftest.py`
- `backend/services/devops/tests/service/triage/triage_service/fixed_clock.py`
- `backend/services/devops/tests/service/triage/triage_service/test_targets.py`
- `backend/services/devops/tests/service/triage/triage_service/test_time_left.py`
- `backend/services/devops/tests/service/triage/triage_service/test_lateness.py`
- `backend/services/devops/tests/service/triage/triage_service/test_lifecycle.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the six files, and `uv run --package devops pytest backend/services/devops/tests/service/triage -n 2` fails only because `erp_devops.service.triage` and the models it uses do not exist yet.

**Brief:**

Write the tests of the triage service, before its code (TKT-4). They prove ticket acceptance criteria 1 to 5. Specs: BR-F25-14 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md: 40 companies -> critical, acknowledged within 4 hours, fixed within 2 days; wrong label -> low, next release; past its target -> flagged to the maintainers), UC-F25-21 (docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md: the maintainer confirms the proposal, then SimpleERP sets the targets; error flow 5e target passed: flagged), BR-F25-07 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md: a maintainer confirms), E-F25-11 (docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md: lifecycle Triaged -> Acknowledged -> Resolved, Triaged -> Late, Acknowledged -> Late, Late -> Resolved; example acknowledge by 2026-11-12 13:00, resolve by 2026-11-14 09:00), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

API under test: `erp_devops.service.triage.triage_service.TriageService(targets: TriageTargetsConfig, clock: Clock, logger: Optional[Logger] = None)` with the sync methods:
- `target_for(severity: Severity) -> TriageTarget`: the configured target of that severity.
- `triage(ticket: int, severity: Severity, priority: int) -> Triage`: the maintainer's confirmed triage. acknowledge_by = clock.now() + acknowledge_within_h hours (None when the target has none), resolve_by = now + resolve_within_h hours (None with resolve_at_next_release True when the target is the next release), stage triaged, state on_time.
- `time_left(triage: Triage) -> TriageTimeLeft`: acknowledge_left_s = int((acknowledge_by - now).total_seconds()) while the stage is triaged and acknowledge_by is set, else None; resolve_left_s the same for resolve_by while the stage is not resolved, else None; negative once passed.
- `check(triage: Triage) -> Triage`: state late when the clock is strictly after acknowledge_by (stage triaged) or after resolve_by (stage not resolved); exactly at the target is on time; a next-release target never makes it late; a late triage stays late; a resolved triage is returned unchanged.
- `flag_late(triages: List[Triage]) -> List[Triage]`: checks each and returns only the late ones, in input order, logging one WARNING per flagged ticket naming its number (use caplog).
- `acknowledge(triage) -> Triage`: checks first, then stage triaged + on_time -> acknowledged; any other case raises SETriageTransitionError (a late unacknowledged triage cannot be acknowledged: E-F25-11 has no Late -> Acknowledged).
- `resolve(triage) -> Triage`: checks first, then allowed from stage acknowledged or state late, stage -> resolved; from triaged + on_time or from resolved raises SETriageTransitionError.
Exceptions from `erp_devops.service.triage.exceptions` (SETriageTransitionError subclasses SETriageError).
Files: fixed_clock.py holds the helper class `FixedClock(Clock)` (constructor takes the datetime, `now()` returns it); conftest.py the fixtures (a FixedClock at 2026-11-12 09:00 UTC, the default TriageTargetsConfig(), the service). Import the helper by full path `from tests.service.triage.triage_service.fixed_clock import FixedClock`. test_targets.py (TestTriageServiceTargets: every severity's default target; a custom TriageTargetsConfig changes the result; critical gives 2026-11-12 13:00 and 2026-11-14 09:00 UTC; low gives no acknowledgement and next release; normal 2026-11-17 09:00 and next release), test_time_left.py (TestTriageServiceTimeLeft: target minus the fixed clock, identical on two calls, negative after, None after acknowledgement / resolution / for next release), test_lateness.py (TestTriageServiceLateness), test_lifecycle.py (TestTriageServiceLifecycle). Model types from `erp_devops.models.triage.*`, `erp_devops.models.config.triage_targets.*`, Clock from `erp_devops.service.clock.clock`. No mocks.

### <a id="k08"></a>K08: Tests: TriagePrioritiser (priority from reach)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K15](#k15) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/tests/service/priority/test_triage_prioritiser.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the file, and `uv run --package devops pytest backend/services/devops/tests/service/priority -n 2` fails only because `erp_devops.service.priority` does not exist yet.

**Brief:**

Write the tests of the priority computed from the reach of USER tickets, before its code (TKT-4). Specs: BR-F25-14 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md: "a priority from its reach (companies and users affected, votes)"), E-F25-11 (docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md: priority, number, "from reach and votes", computed, example 1), UC-F25-21 (docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md: the board sorts tickets by priority), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

`erp_devops.service.priority.triage_prioritiser.TriagePrioritiser(logger: Optional[Logger] = None)`, method `rank(reaches: Dict[int, Reach]) -> Dict[int, int]`: maps each ticket number to its priority, 1 being the first, distinct ranks 1..n, ordered by companies descending, then users descending, then votes descending, ties by the lowest ticket number. No weights: more companies always come first. An empty mapping gives an empty mapping. Reach comes from `erp_devops.models.reach.reach`. One TestTriagePrioritiser class: 40 companies before 3 companies with many votes; users break a companies tie; votes break a users tie; ticket number breaks a full tie; a single ticket is priority 1; same input same output.

### <a id="k09"></a>K09: Models: triage enums

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01) | [K13](#k13), [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/src/erp_devops/models/triage/__init__.py`
- `backend/services/devops/src/erp_devops/models/triage/enums/__init__.py`
- `backend/services/devops/src/erp_devops/models/triage/enums/severity.py`
- `backend/services/devops/src/erp_devops/models/triage/enums/triage_stage.py`
- `backend/services/devops/src/erp_devops/models/triage/enums/triage_state.py`

**Done when:** `uv run --package devops pytest backend/services/devops/tests/models/triage/enums -n 2` passes; `uv run ruff check backend/services/devops` and `uv run mypy backend/services/devops/src` pass.

**Brief:**

Implement the three enums the tests of backend/services/devops/tests/models/triage/enums/ expect, in the models layer of the devops service (from T1.06). Specs: E-F25-11 (docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md), BR-F25-14 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).
`Severity` (critical, high, normal, low), `TriageStage` (triaged, acknowledged, resolved), `TriageState` (on_time, late): each a `StrEnum` with `@unique` in its own file, members listed under `Attributes:` of a Google docstring, and a Notes line linking the spec ID. `models/triage/__init__.py` is empty (docstring only if the package pattern of T1.06 has one); `enums/__init__.py` re-exports the three through a sorted `__all__`. Follow AGENT.md: `from __future__ import annotations`, import group comments, no `|` unions, British English, no em dashes. Copy the shape of backend/services/platform/src/erp_platform/models/health/enums/health_state.py.

### <a id="k10"></a>K10: Models: TriageTarget and TriageTargetsConfig with their exceptions

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K02](#k02) | [K14](#k14), [K16](#k16), [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/src/erp_devops/models/config/triage_targets/__init__.py`
- `backend/services/devops/src/erp_devops/models/config/triage_targets/triage_target.py`
- `backend/services/devops/src/erp_devops/models/config/triage_targets/triage_targets_config.py`
- `backend/services/devops/src/erp_devops/models/config/triage_targets/exceptions/__init__.py`
- `backend/services/devops/src/erp_devops/models/config/triage_targets/exceptions/triage_target/__init__.py`
- `backend/services/devops/src/erp_devops/models/config/triage_targets/exceptions/triage_target/se_invalid_triage_target_exception.py`
- `backend/services/devops/src/erp_devops/models/config/triage_targets/exceptions/triage_target/se_triage_target_ambiguous_resolution.py`
- `backend/services/devops/src/erp_devops/models/config/triage_targets/exceptions/triage_target/se_triage_target_acknowledge_after_resolve.py`
- `backend/services/devops/src/erp_devops/models/config/triage_targets/exceptions/triage_target/fields/__init__.py`
- `backend/services/devops/src/erp_devops/models/config/triage_targets/exceptions/triage_target/fields/se_triage_target_invalid_acknowledge_within_h.py`
- `backend/services/devops/src/erp_devops/models/config/triage_targets/exceptions/triage_target/fields/se_triage_target_invalid_resolve_within_h.py`
- `backend/services/devops/src/erp_devops/models/config/triage_targets/exceptions/triage_target/fields/se_triage_target_invalid_resolve_at_next_release.py`
- `backend/services/devops/src/erp_devops/models/config/triage_targets/exceptions/triage_targets_config/__init__.py`
- `backend/services/devops/src/erp_devops/models/config/triage_targets/exceptions/triage_targets_config/se_invalid_triage_targets_config_exception.py`
- `backend/services/devops/src/erp_devops/models/config/triage_targets/exceptions/triage_targets_config/se_triage_targets_config_invalid_critical.py`
- `backend/services/devops/src/erp_devops/models/config/triage_targets/exceptions/triage_targets_config/se_triage_targets_config_invalid_high.py`
- `backend/services/devops/src/erp_devops/models/config/triage_targets/exceptions/triage_targets_config/se_triage_targets_config_invalid_normal.py`
- `backend/services/devops/src/erp_devops/models/config/triage_targets/exceptions/triage_targets_config/se_triage_targets_config_invalid_low.py`

**Done when:** `uv run --package devops pytest backend/services/devops/tests/models/config/triage_targets -n 2` passes; `uv run ruff check backend/services/devops`, `uv run mypy backend/services/devops/src` and `uv run pytest tests/conventions -n 2` pass.

**Brief:**

Implement the configuration models of the triage targets that the tests of backend/services/devops/tests/models/config/triage_targets/ define. Specs: BR-F25-14 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md, "Configurable": critical 4 hours and 2 days, high 1 day and 10 days, normal 5 days and the next release; low: next release), UC-F25-21 (docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).
- `TriageTarget(ConfigSection)`: acknowledge_within_h Optional[int] >= 1 (None = no target), resolve_within_h Optional[int] >= 1, resolve_at_next_release bool (default True); ClassVars ACKNOWLEDGE_WITHIN_H_MIN, RESOLVE_WITHIN_H_MIN; model_validator(mode="after") for exactly one resolution target and acknowledgement not after resolution.
- `TriageTargetsConfig(ConfigSection)`: critical (4, 48, False), high (24, 240, False), normal (120, None, True), low (None, None, True), each via default_factory; validators accept a mapping or a TriageTarget, None -> default.
AGENT.md "Pydantic models" (Field(description=...), validate_&lt;field> mode="before", reject bool, own exception per field), "Exceptions" (one class per file, base `SEInvalid<Model>Exception`, field `SE<Model>Invalid<Field>`, other `SE<Model><Problem>`, each package __init__ re-exports through a sorted __all__, the top exceptions/__init__.py re-exports everything), "Messages" (`Invalid <field>: {value!r}.` then `Must be ...`, two sentences on two lines with `# noqa: E501`), docstrings with Attributes and a Notes line citing BR-F25-14. Mirror backend/services/platform/src/erp_platform/models/config/ (platform_config.py and its exceptions). Keep at most five Python files per folder.

Plan change (approved by the person, TKT-11): the default of `resolve_at_next_release` is derived. It is False when `resolve_within_h` is given and True otherwise, so `{"acknowledge_within_h": 2, "resolve_within_h": 24}` is a 24-hour target and `{"acknowledge_within_h": 120}` resolves at the next release. A target is ambiguous only when `resolve_within_h` is given and `resolve_at_next_release` is given as true, and has no resolution when `resolve_within_h` is absent and `resolve_at_next_release` is given as false. Implement it in `triage_target.py` (a `mode="before"` model validator, or the field validator, as AGENT.md allows).

### <a id="k11"></a>K11: Models: Reach with its exceptions

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K04](#k04) | [K15](#k15), [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/src/erp_devops/models/reach/__init__.py`
- `backend/services/devops/src/erp_devops/models/reach/reach.py`
- `backend/services/devops/src/erp_devops/models/reach/exceptions/__init__.py`
- `backend/services/devops/src/erp_devops/models/reach/exceptions/se_invalid_reach_exception.py`
- `backend/services/devops/src/erp_devops/models/reach/exceptions/se_reach_invalid_companies.py`
- `backend/services/devops/src/erp_devops/models/reach/exceptions/se_reach_invalid_users.py`
- `backend/services/devops/src/erp_devops/models/reach/exceptions/se_reach_invalid_votes.py`

**Done when:** `uv run --package devops pytest backend/services/devops/tests/models/reach -n 2` passes; `uv run ruff check backend/services/devops` and `uv run mypy backend/services/devops/src` pass.

**Brief:**

Implement the `Reach` model the tests of backend/services/devops/tests/models/reach/test_reach.py define: the companies and users a USER ticket affects and its votes, from which the priority is computed. Specs: BR-F25-14 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md), E-F25-11 (docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md), UC-F25-21 (docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).
`Reach(BaseModel)`, ConfigDict(extra="forbid", frozen=True): companies, users, votes, ints >= 0 default 0 (ClassVars COMPANIES_MIN, USERS_MIN, VOTES_MIN), bool refused, None -> default; exceptions SEInvalidReachException (base), SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, re-exported from `erp_devops.models.reach.exceptions` with a sorted __all__. Follow AGENT.md "Pydantic models", "Exceptions", "Messages", "Docstrings" and "Typing"; mirror the model and exception shape of backend/services/platform/src/erp_platform/models/health/.

### <a id="k12"></a>K12: Service: Clock and SystemClock

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K06](#k06) | [K16](#k16), [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/src/erp_devops/service/clock/__init__.py`
- `backend/services/devops/src/erp_devops/service/clock/clock.py`
- `backend/services/devops/src/erp_devops/service/clock/system_clock.py`

**Done when:** `uv run --package devops pytest backend/services/devops/tests/service/clock -n 2` passes; `uv run ruff check backend/services/devops`, `uv run mypy backend/services/devops/src` and `uv run pytest tests/conventions -n 2` pass.

**Brief:**

Implement the clock the triage reads the time from, as the tests of backend/services/devops/tests/service/clock/ define, so that tests can use a fixed clock and the time left is the same on every run (ticket acceptance criterion 5). Specs: BR-F25-14 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md), UC-F25-21 (docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).
- `clock.py`: `Clock(ABC)` with `@abstractmethod def now(self) -> datetime`, docstring saying it returns a timezone-aware UTC time and why (Notes: tests substitute a fixed clock; classes sharing `now` share this base, AGENT.md File shape).
- `system_clock.py`: `SystemClock(Clock)`, `__init__(self, logger: Optional[Logger] = None)` storing `self.logger`, `now()` returns `datetime.now(timezone.utc)` (a one-line getter, silent per AGENT.md Logging).
- `__init__.py`: empty package file following T1.06's service packages.
AGENT.md: one class per file, banners, Google docstrings, import groups, no `|` unions; this is not a runnable, so no factory is needed.

### <a id="k13"></a>K13: Models: Triage and TriageTimeLeft with their exceptions

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K03](#k03), [K09](#k09) | [K16](#k16), [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/src/erp_devops/models/triage/triage.py`
- `backend/services/devops/src/erp_devops/models/triage/triage_time_left.py`
- `backend/services/devops/src/erp_devops/models/triage/exceptions/__init__.py`
- `backend/services/devops/src/erp_devops/models/triage/exceptions/triage/__init__.py`
- `backend/services/devops/src/erp_devops/models/triage/exceptions/triage/se_invalid_triage_exception.py`
- `backend/services/devops/src/erp_devops/models/triage/exceptions/triage/se_triage_ambiguous_resolution.py`
- `backend/services/devops/src/erp_devops/models/triage/exceptions/triage/se_triage_acknowledge_after_resolve.py`
- `backend/services/devops/src/erp_devops/models/triage/exceptions/triage/fields/__init__.py`
- `backend/services/devops/src/erp_devops/models/triage/exceptions/triage/fields/se_triage_invalid_ticket.py`
- `backend/services/devops/src/erp_devops/models/triage/exceptions/triage/fields/se_triage_invalid_severity.py`
- `backend/services/devops/src/erp_devops/models/triage/exceptions/triage/fields/se_triage_invalid_priority.py`
- `backend/services/devops/src/erp_devops/models/triage/exceptions/triage/fields/se_triage_invalid_stage.py`
- `backend/services/devops/src/erp_devops/models/triage/exceptions/triage/fields/se_triage_invalid_state.py`
- `backend/services/devops/src/erp_devops/models/triage/exceptions/triage/targets/__init__.py`
- `backend/services/devops/src/erp_devops/models/triage/exceptions/triage/targets/se_triage_invalid_acknowledge_by.py`
- `backend/services/devops/src/erp_devops/models/triage/exceptions/triage/targets/se_triage_invalid_resolve_by.py`
- `backend/services/devops/src/erp_devops/models/triage/exceptions/triage/targets/se_triage_invalid_resolve_at_next_release.py`
- `backend/services/devops/src/erp_devops/models/triage/exceptions/triage_time_left/__init__.py`
- `backend/services/devops/src/erp_devops/models/triage/exceptions/triage_time_left/se_invalid_triage_time_left_exception.py`
- `backend/services/devops/src/erp_devops/models/triage/exceptions/triage_time_left/se_triage_time_left_invalid_acknowledge_left_s.py`
- `backend/services/devops/src/erp_devops/models/triage/exceptions/triage_time_left/se_triage_time_left_invalid_resolve_left_s.py`

**Done when:** `uv run --package devops pytest backend/services/devops/tests/models/triage -n 2` passes; `uv run ruff check backend/services/devops`, `uv run mypy backend/services/devops/src` and `uv run pytest tests/conventions -n 2` pass.

**Brief:**

Implement the E-F25-11 Triage model and the TriageTimeLeft value that the tests backend/services/devops/tests/models/triage/test_triage.py and test_triage_time_left.py define (ticket acceptance criterion 6). Specs: E-F25-11 (docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md), E-F25-03 (docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md), BR-F25-14 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md), UC-F25-21 (docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).
- `Triage(BaseModel)`, extra forbid, frozen: ticket (int >= 1), severity (Severity, default normal), priority (int >= 1, required), acknowledge_by / resolve_by (Optional[datetime], timezone-aware, accepting an ISO 8601 text), resolve_at_next_release (bool, default True), stage (TriageStage, default triaged), state (TriageState, default on_time); model_validator(mode="after"): exactly one resolution target (SETriageAmbiguousResolution), acknowledge_by not after resolve_by (SETriageAcknowledgeAfterResolve). Bounds as ClassVars TICKET_MIN, PRIORITY_MIN.
- `TriageTimeLeft(BaseModel)`, extra forbid, frozen: acknowledge_left_s, resolve_left_s (Optional[int], negative allowed, bool refused).
Enums from `erp_devops.models.triage.enums` (K09). Exceptions as listed in the files, one per file, each `__init__.py` re-exporting with a sorted __all__, the top `models/triage/exceptions/__init__.py` re-exporting all. AGENT.md "Pydantic models", "Exceptions", "Messages", "Docstrings" (Notes citing E-F25-11 and BR-F25-14), at most five Python files per folder; `models/triage/__init__.py` and `enums/` belong to K09 and are not changed.

### <a id="k14"></a>K14: Config: triage_targets section in DevopsConfig and conf/app.yaml

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K05](#k05), [K10](#k10) | [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/src/erp_devops/models/config/devops_config.py`
- `backend/services/devops/src/erp_devops/models/config/exceptions/__init__.py`
- `backend/services/devops/src/erp_devops/models/config/exceptions/se_devops_config_invalid_triage_targets.py`
- `backend/services/devops/conf/app.yaml`
- `backend/services/devops/src/erp_devops/models/config/exceptions/se_invalid_devops_config_exception.py`
- `backend/services/devops/tests/models/config/test_devops_config.py`
- `backend/services/devops/tests/conf/test_app_yaml.py`

**Done when:** `uv run --package devops pytest backend/services/devops/tests/conf backend/services/devops/tests/models/config -n 2` passes; `uv run ruff check backend/services/devops`, `uv run mypy backend/services/devops/src` and `uv run pytest tests/conventions -n 2` pass.

**Brief:**

Wire the triage targets into the devops service's configuration so that each severity's targets are read from `conf/app.yaml` (ticket acceptance criterion 1), as the tests backend/services/devops/tests/conf/test_app_yaml_triage_targets.py and backend/services/devops/tests/models/config/test_devops_config_triage_targets.py define. Specs: BR-F25-14 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md, "Configurable"), UC-F25-21 (docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md), AGENT.md Layout (`conf/app.yaml` writes every default out).
- In T1.06's root config `DevopsConfig` (`erp_devops/models/config/devops_config.py`), add `triage_targets: TriageTargetsConfig` (from `erp_devops.models.config.triage_targets.triage_targets_config`, K10) with `Field(default_factory=TriageTargetsConfig, description=...)` and `validate_triage_targets` (mode="before"): None -> default, a mapping or a TriageTargetsConfig passes, anything else raises `SEDevopsConfigInvalidTriageTargets` (new file, subclass of DevopsConfig's model base exception, re-exported in the sorted __all__ of `models/config/exceptions/__init__.py`). Document the field under Attributes.
- In `conf/app.yaml`, add the `triage_targets` section with critical, high, normal and low and every field of each written out: critical 4 / 48 / false, high 24 / 240 / false, normal 120 / null / true, low null / null / true (acknowledge_within_h / resolve_within_h / resolve_at_next_release).
Keep T1.06's existing tests (tests/conf/test_app_yaml.py, tests/models/config/) passing. If T1.06 named the root config or its files differently, or its exceptions folder already holds five files, stop and report blocked with the real names rather than editing other files (TKT-19).

Plan change (approved by the person, TKT-11): T1.06 created no base exception for DevopsConfig. Create `models/config/exceptions/se_invalid_devops_config_exception.py` with `SEInvalidDevopsConfigException(Exception)`, docstring 'Exception raised when an invalid DevopsConfig is provided.', in the shape of `SEInvalidIntakeConfigException`, re-exported by the sorted `__all__` of `models/config/exceptions/__init__.py`, and make `SEDevopsConfigInvalidTriageTargets` subclass it. The existing tests `tests/models/config/test_devops_config.py` and `tests/conf/test_app_yaml.py` pin DevopsConfig's sections to exactly `{intake, github}`: update them to `{intake, github, triage_targets}` and change nothing else in them.

### <a id="k15"></a>K15: Service: TriagePrioritiser

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K08](#k08), [K11](#k11) | [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/src/erp_devops/service/priority/__init__.py`
- `backend/services/devops/src/erp_devops/service/priority/triage_prioritiser.py`

**Done when:** `uv run --package devops pytest backend/services/devops/tests/service/priority -n 2` passes; `uv run ruff check backend/services/devops`, `uv run mypy backend/services/devops/src` and `uv run pytest tests/conventions -n 2` pass.

**Brief:**

Implement the priority of USER tickets from their reach, as the tests of backend/services/devops/tests/service/priority/test_triage_prioritiser.py define. Specs: BR-F25-14 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md: priority from reach, companies and users affected, votes), E-F25-11 (docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md: priority, computed, example 1), UC-F25-21 (docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md: the board sorts by priority), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).
`TriagePrioritiser(logger: Optional[Logger] = None)` with `rank(self, reaches: Dict[int, Reach]) -> Dict[int, int]`: sort the tickets by (companies desc, users desc, votes desc, ticket asc) and give ranks 1..n; empty in, empty out. Log at DEBUG the number of tickets to rank and at INFO the number ranked (lazy arguments). Notes in the docstring: the order is lexicographic so that no weight between companies, users and votes is invented (TKT-8 assumption of the plan). `Reach` comes from `erp_devops.models.reach.reach` (K11). AGENT.md: one class per file, banners, Google docstrings, Logging, import groups, no `|` unions.

### <a id="k16"></a>K16: Service: TriageService (targets, time left, lateness, lifecycle)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K07](#k07), [K10](#k10), [K12](#k12), [K13](#k13) | [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/src/erp_devops/service/triage/__init__.py`
- `backend/services/devops/src/erp_devops/service/triage/triage_service.py`
- `backend/services/devops/src/erp_devops/service/triage/exceptions/__init__.py`
- `backend/services/devops/src/erp_devops/service/triage/exceptions/se_triage_error.py`
- `backend/services/devops/src/erp_devops/service/triage/exceptions/se_triage_transition_error.py`

**Done when:** `uv run --package devops pytest backend/services/devops/tests/service/triage -n 2` passes; `uv run ruff check backend/services/devops`, `uv run mypy backend/services/devops/src` and `uv run pytest tests/conventions -n 2` pass.

**Brief:**

Implement the business rules of the triage, as the tests of backend/services/devops/tests/service/triage/triage_service/ define (ticket acceptance criteria 1 to 5). Specs: BR-F25-14 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md), UC-F25-21 (docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md: main flow step 3 and error flow 5e), BR-F25-07 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md: `triage` is the maintainer's confirmed triage, the agents only propose), E-F25-11 (docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md: fields and lifecycle), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).
`TriageService(targets: TriageTargetsConfig, clock: Clock, logger: Optional[Logger] = None)`, sync public methods: `target_for(severity)` (match/case on Severity), `triage(ticket, severity, priority) -> Triage` (targets added in whole hours to `clock.now()`), `time_left(triage) -> TriageTimeLeft` (`int((target - now).total_seconds())`, None where no target applies), `check(triage) -> Triage` (late when the clock is strictly after a target that still applies; next release never late by time; late stays late; resolved unchanged), `flag_late(triages) -> List[Triage]` (the late ones, in order, one WARNING per flagged ticket: "Ticket %d is past its target." then "It is flagged to the maintainers." style), `acknowledge(triage)` (from triaged + on_time only) and `resolve(triage)` (from acknowledged or late), both after `check`, raising `SETriageTransitionError` (subclass of `SETriageError`, AGENT.md layer exception names and docstrings) with an ERROR log just before raising. Build new frozen Triage values with `model_validate` of the updated dump so the model's rules still run. Log INFO for each triage set, acknowledged and resolved, DEBUG for decisions, lazy arguments, never a typed value. Models from `erp_devops.models.triage.*` (K09, K13), `erp_devops.models.config.triage_targets.*` (K10), `Clock` from `erp_devops.service.clock.clock` (K12). AGENT.md: banners (helpers then public), Google docstrings with Notes citing BR-F25-14 and E-F25-11, Messages skill, no `|` unions.

### <a id="k17"></a>K17: Docs: devops service README and the READMEs above it

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 5 | [K09](#k09), [K10](#k10), [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14), [K15](#k15), [K16](#k16) | none |

**Files** (only this task may change them in its wave):

- `backend/services/devops/README.md`
- `backend/services/devops/.graphify/graph.svg`
- `backend/services/devops/.graphify/GRAPH_REPORT.md`
- `backend/services/README.md`
- `backend/services/.graphify/graph.svg`
- `backend/services/.graphify/GRAPH_REPORT.md`
- `backend/README.md`
- `backend/.graphify/graph.svg`
- `backend/.graphify/GRAPH_REPORT.md`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/services/devops`, `python3 .claude/scripts/docs/readmes.py check --folder backend/services` and `python3 .claude/scripts/docs/readmes.py check --folder backend` print nothing.

**Brief:**

Update the README of the devops service and the READMEs of the folders above it for the triage this ticket adds (TKT-29), with the `readme` skill (.claude/skills/readme/) and AGENT.md "READMEs". Specs to cite with their IDs: UC-F25-21 (docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md), BR-F25-14 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md), BR-F25-07 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md), E-F25-11 (docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md), E-F25-03 (docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md), the repository layout page (docs/technical/architecture/repository-layout.md).
In backend/services/devops/README.md: Business logic (severities, priority from reach in lexicographic order, the configurable targets per severity with their defaults, the time left, Late and flagged to the maintainers, why a company needs it); How it works, step by step with links to models/triage/, models/reach/, models/config/triage_targets/, service/clock/, service/priority/, service/triage/ and conf/app.yaml, plus a Mermaid diagram (stage and state lifecycle, or the triage flow); Configuration (the `triage_targets` section); Structure tree with one comment per new entry; say that the API, storage, proposal workflow (T1.16) and board (T1.24) come later. Redraw the graphs with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>` for backend/services/devops, backend/services and backend, and update the prose of backend/services/README.md and backend/README.md where they describe the devops service. Change no code.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests: triage enums (Severity, TriageStage, TriageState)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/services/devops/tests/models/triage/enums/test_severity.py",
      "backend/services/devops/tests/models/triage/enums/test_triage_stage.py",
      "backend/services/devops/tests/models/triage/enums/test_triage_state.py"
    ],
    "brief": "Write the tests of the three enums of the triage, before their code (TKT-4). Specs: E-F25-11 Triage (docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md: severity critical/high/normal/low, state on time/late, lifecycle Triaged/Acknowledged/Late/Resolved), BR-F25-14 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md), UC-F25-21 (docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md), D438 layout (docs/specs/06-decisions/technical/d438-repository-layout.md). The service skeleton backend/services/devops (package erp_devops, uv package devops) comes from the prerequisite tickets T1.06/T1.08.\n\nThe enums are imported from the package `erp_devops.models.triage.enums` (its __init__ re-exports them):\n- `Severity` (StrEnum, @unique): CRITICAL=\"critical\", HIGH=\"high\", NORMAL=\"normal\", LOW=\"low\".\n- `TriageStage` (StrEnum, @unique): TRIAGED=\"triaged\", ACKNOWLEDGED=\"acknowledged\", RESOLVED=\"resolved\" (the lifecycle of E-F25-11; Late is carried by the state).\n- `TriageState` (StrEnum, @unique): ON_TIME=\"on_time\", LATE=\"late\".\nFor each enum: one `Test<Enum>` class per file asserting exactly these members and values, that it is a StrEnum, that a value builds the member (`Severity(\"critical\") is Severity.CRITICAL`), and that an unknown value raises ValueError. Follow AGENT.md \"Tests\": no __init__.py, sentence-like names, parametrize. Mirror the layout of backend/services/platform/tests/models/health/enums/test_health_state.py.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the three files, and `uv run --package devops pytest backend/services/devops/tests/models/triage/enums -n 2` fails only because `erp_devops.models.triage.enums` does not exist yet.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests: TriageTarget and TriageTargetsConfig configuration models",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/services/devops/tests/models/config/triage_targets/test_triage_target.py",
      "backend/services/devops/tests/models/config/triage_targets/test_triage_targets_config.py"
    ],
    "brief": "Write the tests of the configuration models of the triage targets, before their code (TKT-4). Specs: BR-F25-14 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md: \"Configurable: the targets per severity, critical 4 hours and 2 days, high 1 day and 10 days, normal 5 days and the next release\"; example \"wrong label: low, next release\"), UC-F25-21 (docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md), E-F25-11 (docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nModels, both subclasses of `erp_config.models.config_section.ConfigSection` (frozen, extra forbid, validate_default):\n1. `erp_devops.models.config.triage_targets.triage_target.TriageTarget`: `acknowledge_within_h: Optional[int]` (default None = no acknowledgement target), `resolve_within_h: Optional[int]` (default None), `resolve_at_next_release: bool` (default True). Ints are >= 1 (ClassVars ACKNOWLEDGE_WITHIN_H_MIN = RESOLVE_WITHIN_H_MIN = 1), bool refused where an int is expected, non-bool refused for the flag. Cross-field (model_validator after): exactly one of `resolve_within_h` and `resolve_at_next_release` (both or neither -> SETriageTargetAmbiguousResolution); `acknowledge_within_h` greater than `resolve_within_h` -> SETriageTargetAcknowledgeAfterResolve. Field exceptions SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveWithinH, SETriageTargetInvalidResolveAtNextRelease, all subclasses of SEInvalidTriageTargetException.\n2. `erp_devops.models.config.triage_targets.triage_targets_config.TriageTargetsConfig`: fields `critical`, `high`, `normal`, `low` (TriageTarget), defaults critical (4, 48, False), high (24, 240, False), normal (120, None, True), low (None, None, True) as (acknowledge_within_h, resolve_within_h, resolve_at_next_release). A mapping or a TriageTarget is accepted, None becomes the default, any other type raises SETriageTargetsConfigInvalidCritical/High/Normal/Low (subclasses of SEInvalidTriageTargetsConfigException); a nested bad value raises the TriageTarget exception.\nEvery exception is imported from `erp_devops.models.config.triage_targets.exceptions`.\nEach file has one Test<Model> class with the six model tests of AGENT.md \"Tests\" (test_defaults, test_full_valid_construction, test_none_becomes_the_default, test_rejects_bad_values, test_rejects_unknown_keys, test_round_trip), plus the cross-field rules, that the field exceptions share the model base, and that the model is a ConfigSection. Model them on backend/services/platform/tests/models/config/test_platform_config.py.\n\nPlan change (approved by the person, TKT-11): the default of `resolve_at_next_release` is derived. It is False when `resolve_within_h` is given and True otherwise, so `{\"acknowledge_within_h\": 2, \"resolve_within_h\": 24}` is a 24-hour target and `{\"acknowledge_within_h\": 120}` resolves at the next release. A target is ambiguous only when `resolve_within_h` is given and `resolve_at_next_release` is given as true, and has no resolution when `resolve_within_h` is absent and `resolve_at_next_release` is given as false. In `test_triage_targets_config.py`, `test_a_nested_ambiguous_resolution_is_refused` names both explicitly (`{\"critical\": {\"resolve_within_h\": 48, \"resolve_at_next_release\": true}}`), and `test_triage_target.py` covers the derived default (only `resolve_within_h` given: False; neither given: True).",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on both files, and `uv run --package devops pytest backend/services/devops/tests/models/config/triage_targets -n 2` fails only because `erp_devops.models.config.triage_targets` does not exist yet.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests: Triage and TriageTimeLeft models",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/services/devops/tests/models/triage/test_triage.py",
      "backend/services/devops/tests/models/triage/test_triage_time_left.py"
    ],
    "brief": "Write the tests of the Triage entity model and of the time-left value, before their code (TKT-4). Specs: E-F25-11 Triage (docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md: ticket link, severity default normal, priority computed number, acknowledge by / resolve by date and time, state on time/late default on time, lifecycle), E-F25-03 USER ticket (docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md: the issue, e.g. #313), BR-F25-14 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md), UC-F25-21 (docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). Ticket acceptance criterion 6: the Triage model has the six model tests of AGENT.md.\n\n1. `erp_devops.models.triage.triage.Triage` (BaseModel, extra forbid, frozen): `ticket: int` (required, the GitHub issue number, >= 1, TICKET_MIN), `severity: Severity` (default normal; accepts the member or its value), `priority: int` (required, >= 1, PRIORITY_MIN; 1 is first), `acknowledge_by: Optional[datetime]` (default None), `resolve_by: Optional[datetime]` (default None), `resolve_at_next_release: bool` (default True), `stage: TriageStage` (default triaged), `state: TriageState` (default on_time). Datetimes accept a datetime or an ISO 8601 text and must be timezone-aware (naive refused). Bool refused for ints. Cross-field: exactly one of resolve_by and resolve_at_next_release (else SETriageAmbiguousResolution); acknowledge_by after resolve_by -> SETriageAcknowledgeAfterResolve. Field exceptions SETriageInvalidTicket, SETriageInvalidSeverity, SETriageInvalidPriority, SETriageInvalidAcknowledgeBy, SETriageInvalidResolveBy, SETriageInvalidResolveAtNextRelease, SETriageInvalidStage, SETriageInvalidState, all subclasses of SEInvalidTriageException.\n2. `erp_devops.models.triage.triage_time_left.TriageTimeLeft` (frozen, extra forbid): `acknowledge_left_s: Optional[int]`, `resolve_left_s: Optional[int]`, both default None, negative allowed (a passed target), bool and non-int refused: SETriageTimeLeftInvalidAcknowledgeLeftS, SETriageTimeLeftInvalidResolveLeftS, subclasses of SEInvalidTriageTimeLeftException.\nEnums come from `erp_devops.models.triage.enums` (Severity, TriageStage, TriageState) and every exception from `erp_devops.models.triage.exceptions`. One Test<Model> class per file with the six model tests of AGENT.md \"Tests\" plus the cross-field rules, the aware-datetime rule, frozen, and the shared base. Use the E-F25-11 example values (ticket 313, acknowledge by 2026-11-12 13:00 UTC, resolve by 2026-11-14 09:00 UTC).",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on both files, and `uv run --package devops pytest backend/services/devops/tests/models/triage/test_triage.py backend/services/devops/tests/models/triage/test_triage_time_left.py -n 2` fails only because the models do not exist yet.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Tests: Reach model",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/services/devops/tests/models/reach/test_reach.py"
    ],
    "brief": "Write the tests of the reach of a USER ticket, from which its priority is computed, before its code (TKT-4). Specs: BR-F25-14 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md: \"a priority from its reach (companies and users affected, votes)\"), E-F25-11 (docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md: priority \"from reach and votes\"), UC-F25-21 (docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n\n`erp_devops.models.reach.reach.Reach` (BaseModel, extra forbid, frozen): `companies: int`, `users: int`, `votes: int`, each default 0, each >= 0 (ClassVars COMPANIES_MIN, USERS_MIN, VOTES_MIN = 0), bool and non-int refused, None becomes the default. Exceptions from `erp_devops.models.reach.exceptions`: SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, subclasses of SEInvalidReachException. One TestReach class with the six model tests of AGENT.md \"Tests\" (use the example of 40 companies from BR-F25-14), the shared base and frozen.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the file, and `uv run --package devops pytest backend/services/devops/tests/models/reach -n 2` fails only because `erp_devops.models.reach` does not exist yet.",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Tests: triage targets read from the service configuration",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/services/devops/tests/conf/test_app_yaml_triage_targets.py",
      "backend/services/devops/tests/models/config/test_devops_config_triage_targets.py"
    ],
    "brief": "Write the tests showing that the triage targets come from the service's configuration (ticket acceptance criterion 1), before the code (TKT-4). Specs: BR-F25-14 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md, \"Configurable\": critical 4 hours and 2 days, high 1 day and 10 days, normal 5 days and the next release), UC-F25-21 (docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md), AGENT.md Layout (`conf/app.yaml`: the configuration, with every default written out).\n\nThe root configuration of the devops service is T1.06's `DevopsConfig` in `erp_devops.models.config.devops_config` (if T1.06 named it differently, use its real root config class and report the name). It gains a field `triage_targets: TriageTargetsConfig` (from `erp_devops.models.config.triage_targets.triage_targets_config`), default `TriageTargetsConfig()`; None becomes the default; a value that is neither a mapping nor a TriageTargetsConfig raises `SEDevopsConfigInvalidTriageTargets` (from `erp_devops.models.config.exceptions`, a subclass of the DevopsConfig model base exception).\n1. tests/conf/test_app_yaml_triage_targets.py, class TestAppYamlTriageTargets: backend/services/devops/conf/app.yaml has a `triage_targets` section with the four severities and every field of each written out; loading it with `erp_config.loading.app_config_loader.AppConfigLoader(DevopsConfig, path, EnvironmentOverrides(\"erp\", {}))` gives `config.triage_targets == TriageTargetsConfig()`, i.e. critical 4/48 h, high 24/240 h, normal 120 h and next release, low next release; a copy of app.yaml in tmp_path with `critical.acknowledge_within_h: 2` loads 2 (the value comes from the file). Model it on backend/services/platform/tests/conf/test_app_yaml.py.\n2. tests/models/config/test_devops_config_triage_targets.py, class TestDevopsConfigTriageTargets: the default, a mapping accepted, None becomes the default, bad types refused with SEDevopsConfigInvalidTriageTargets, a nested bad value raises the TriageTarget exception, round trip.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on both files, and `uv run --package devops pytest backend/services/devops/tests/conf/test_app_yaml_triage_targets.py backend/services/devops/tests/models/config/test_devops_config_triage_targets.py -n 2` fails only because the triage_targets field, its section and its exception do not exist yet.",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "Tests: Clock and SystemClock",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/services/devops/tests/service/clock/test_clock.py",
      "backend/services/devops/tests/service/clock/test_system_clock.py"
    ],
    "brief": "Write the tests of the clock the triage reads the time from, before its code (TKT-4). The time left is the target minus the clock, and tests use a fixed clock so that it is the same on every run (ticket acceptance criterion 5). Specs: BR-F25-14 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md), UC-F25-21 (docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n\n- `erp_devops.service.clock.clock.Clock`: an abstract base class (abc.ABC) with one abstract method `now(self) -> datetime`. TestClock: it cannot be instantiated, and a subclass defining `now` can.\n- `erp_devops.service.clock.system_clock.SystemClock(Clock)`, constructor `SystemClock(logger: Optional[Logger] = None)`: `now()` returns a timezone-aware datetime in UTC (tzinfo utcoffset zero), between `datetime.now(timezone.utc)` read just before and just after the call. TestSystemClock covers these.\nNo mocks (AGENT.md Tests).",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on both files, and `uv run --package devops pytest backend/services/devops/tests/service/clock -n 2` fails only because `erp_devops.service.clock` does not exist yet.",
    "wave": 1
  },
  {
    "id": "K07",
    "title": "Tests: TriageService (targets, time left, lateness, lifecycle)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/services/devops/tests/service/triage/triage_service/conftest.py",
      "backend/services/devops/tests/service/triage/triage_service/fixed_clock.py",
      "backend/services/devops/tests/service/triage/triage_service/test_targets.py",
      "backend/services/devops/tests/service/triage/triage_service/test_time_left.py",
      "backend/services/devops/tests/service/triage/triage_service/test_lateness.py",
      "backend/services/devops/tests/service/triage/triage_service/test_lifecycle.py"
    ],
    "brief": "Write the tests of the triage service, before its code (TKT-4). They prove ticket acceptance criteria 1 to 5. Specs: BR-F25-14 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md: 40 companies -> critical, acknowledged within 4 hours, fixed within 2 days; wrong label -> low, next release; past its target -> flagged to the maintainers), UC-F25-21 (docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md: the maintainer confirms the proposal, then SimpleERP sets the targets; error flow 5e target passed: flagged), BR-F25-07 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md: a maintainer confirms), E-F25-11 (docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md: lifecycle Triaged -> Acknowledged -> Resolved, Triaged -> Late, Acknowledged -> Late, Late -> Resolved; example acknowledge by 2026-11-12 13:00, resolve by 2026-11-14 09:00), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nAPI under test: `erp_devops.service.triage.triage_service.TriageService(targets: TriageTargetsConfig, clock: Clock, logger: Optional[Logger] = None)` with the sync methods:\n- `target_for(severity: Severity) -> TriageTarget`: the configured target of that severity.\n- `triage(ticket: int, severity: Severity, priority: int) -> Triage`: the maintainer's confirmed triage. acknowledge_by = clock.now() + acknowledge_within_h hours (None when the target has none), resolve_by = now + resolve_within_h hours (None with resolve_at_next_release True when the target is the next release), stage triaged, state on_time.\n- `time_left(triage: Triage) -> TriageTimeLeft`: acknowledge_left_s = int((acknowledge_by - now).total_seconds()) while the stage is triaged and acknowledge_by is set, else None; resolve_left_s the same for resolve_by while the stage is not resolved, else None; negative once passed.\n- `check(triage: Triage) -> Triage`: state late when the clock is strictly after acknowledge_by (stage triaged) or after resolve_by (stage not resolved); exactly at the target is on time; a next-release target never makes it late; a late triage stays late; a resolved triage is returned unchanged.\n- `flag_late(triages: List[Triage]) -> List[Triage]`: checks each and returns only the late ones, in input order, logging one WARNING per flagged ticket naming its number (use caplog).\n- `acknowledge(triage) -> Triage`: checks first, then stage triaged + on_time -> acknowledged; any other case raises SETriageTransitionError (a late unacknowledged triage cannot be acknowledged: E-F25-11 has no Late -> Acknowledged).\n- `resolve(triage) -> Triage`: checks first, then allowed from stage acknowledged or state late, stage -> resolved; from triaged + on_time or from resolved raises SETriageTransitionError.\nExceptions from `erp_devops.service.triage.exceptions` (SETriageTransitionError subclasses SETriageError).\nFiles: fixed_clock.py holds the helper class `FixedClock(Clock)` (constructor takes the datetime, `now()` returns it); conftest.py the fixtures (a FixedClock at 2026-11-12 09:00 UTC, the default TriageTargetsConfig(), the service). Import the helper by full path `from tests.service.triage.triage_service.fixed_clock import FixedClock`. test_targets.py (TestTriageServiceTargets: every severity's default target; a custom TriageTargetsConfig changes the result; critical gives 2026-11-12 13:00 and 2026-11-14 09:00 UTC; low gives no acknowledgement and next release; normal 2026-11-17 09:00 and next release), test_time_left.py (TestTriageServiceTimeLeft: target minus the fixed clock, identical on two calls, negative after, None after acknowledgement / resolution / for next release), test_lateness.py (TestTriageServiceLateness), test_lifecycle.py (TestTriageServiceLifecycle). Model types from `erp_devops.models.triage.*`, `erp_devops.models.config.triage_targets.*`, Clock from `erp_devops.service.clock.clock`. No mocks.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the six files, and `uv run --package devops pytest backend/services/devops/tests/service/triage -n 2` fails only because `erp_devops.service.triage` and the models it uses do not exist yet.",
    "wave": 1
  },
  {
    "id": "K08",
    "title": "Tests: TriagePrioritiser (priority from reach)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/services/devops/tests/service/priority/test_triage_prioritiser.py"
    ],
    "brief": "Write the tests of the priority computed from the reach of USER tickets, before its code (TKT-4). Specs: BR-F25-14 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md: \"a priority from its reach (companies and users affected, votes)\"), E-F25-11 (docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md: priority, number, \"from reach and votes\", computed, example 1), UC-F25-21 (docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md: the board sorts tickets by priority), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n\n`erp_devops.service.priority.triage_prioritiser.TriagePrioritiser(logger: Optional[Logger] = None)`, method `rank(reaches: Dict[int, Reach]) -> Dict[int, int]`: maps each ticket number to its priority, 1 being the first, distinct ranks 1..n, ordered by companies descending, then users descending, then votes descending, ties by the lowest ticket number. No weights: more companies always come first. An empty mapping gives an empty mapping. Reach comes from `erp_devops.models.reach.reach`. One TestTriagePrioritiser class: 40 companies before 3 companies with many votes; users break a companies tie; votes break a users tie; ticket number breaks a full tie; a single ticket is priority 1; same input same output.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the file, and `uv run --package devops pytest backend/services/devops/tests/service/priority -n 2` fails only because `erp_devops.service.priority` does not exist yet.",
    "wave": 1
  },
  {
    "id": "K09",
    "title": "Models: triage enums",
    "agent": "implementer",
    "depends_on": [
      "K01"
    ],
    "files": [
      "backend/services/devops/src/erp_devops/models/triage/__init__.py",
      "backend/services/devops/src/erp_devops/models/triage/enums/__init__.py",
      "backend/services/devops/src/erp_devops/models/triage/enums/severity.py",
      "backend/services/devops/src/erp_devops/models/triage/enums/triage_stage.py",
      "backend/services/devops/src/erp_devops/models/triage/enums/triage_state.py"
    ],
    "brief": "Implement the three enums the tests of backend/services/devops/tests/models/triage/enums/ expect, in the models layer of the devops service (from T1.06). Specs: E-F25-11 (docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md), BR-F25-14 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n`Severity` (critical, high, normal, low), `TriageStage` (triaged, acknowledged, resolved), `TriageState` (on_time, late): each a `StrEnum` with `@unique` in its own file, members listed under `Attributes:` of a Google docstring, and a Notes line linking the spec ID. `models/triage/__init__.py` is empty (docstring only if the package pattern of T1.06 has one); `enums/__init__.py` re-exports the three through a sorted `__all__`. Follow AGENT.md: `from __future__ import annotations`, import group comments, no `|` unions, British English, no em dashes. Copy the shape of backend/services/platform/src/erp_platform/models/health/enums/health_state.py.",
    "done_when": "`uv run --package devops pytest backend/services/devops/tests/models/triage/enums -n 2` passes; `uv run ruff check backend/services/devops` and `uv run mypy backend/services/devops/src` pass.",
    "wave": 2
  },
  {
    "id": "K10",
    "title": "Models: TriageTarget and TriageTargetsConfig with their exceptions",
    "agent": "implementer",
    "depends_on": [
      "K02"
    ],
    "files": [
      "backend/services/devops/src/erp_devops/models/config/triage_targets/__init__.py",
      "backend/services/devops/src/erp_devops/models/config/triage_targets/triage_target.py",
      "backend/services/devops/src/erp_devops/models/config/triage_targets/triage_targets_config.py",
      "backend/services/devops/src/erp_devops/models/config/triage_targets/exceptions/__init__.py",
      "backend/services/devops/src/erp_devops/models/config/triage_targets/exceptions/triage_target/__init__.py",
      "backend/services/devops/src/erp_devops/models/config/triage_targets/exceptions/triage_target/se_invalid_triage_target_exception.py",
      "backend/services/devops/src/erp_devops/models/config/triage_targets/exceptions/triage_target/se_triage_target_ambiguous_resolution.py",
      "backend/services/devops/src/erp_devops/models/config/triage_targets/exceptions/triage_target/se_triage_target_acknowledge_after_resolve.py",
      "backend/services/devops/src/erp_devops/models/config/triage_targets/exceptions/triage_target/fields/__init__.py",
      "backend/services/devops/src/erp_devops/models/config/triage_targets/exceptions/triage_target/fields/se_triage_target_invalid_acknowledge_within_h.py",
      "backend/services/devops/src/erp_devops/models/config/triage_targets/exceptions/triage_target/fields/se_triage_target_invalid_resolve_within_h.py",
      "backend/services/devops/src/erp_devops/models/config/triage_targets/exceptions/triage_target/fields/se_triage_target_invalid_resolve_at_next_release.py",
      "backend/services/devops/src/erp_devops/models/config/triage_targets/exceptions/triage_targets_config/__init__.py",
      "backend/services/devops/src/erp_devops/models/config/triage_targets/exceptions/triage_targets_config/se_invalid_triage_targets_config_exception.py",
      "backend/services/devops/src/erp_devops/models/config/triage_targets/exceptions/triage_targets_config/se_triage_targets_config_invalid_critical.py",
      "backend/services/devops/src/erp_devops/models/config/triage_targets/exceptions/triage_targets_config/se_triage_targets_config_invalid_high.py",
      "backend/services/devops/src/erp_devops/models/config/triage_targets/exceptions/triage_targets_config/se_triage_targets_config_invalid_normal.py",
      "backend/services/devops/src/erp_devops/models/config/triage_targets/exceptions/triage_targets_config/se_triage_targets_config_invalid_low.py"
    ],
    "brief": "Implement the configuration models of the triage targets that the tests of backend/services/devops/tests/models/config/triage_targets/ define. Specs: BR-F25-14 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md, \"Configurable\": critical 4 hours and 2 days, high 1 day and 10 days, normal 5 days and the next release; low: next release), UC-F25-21 (docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n- `TriageTarget(ConfigSection)`: acknowledge_within_h Optional[int] >= 1 (None = no target), resolve_within_h Optional[int] >= 1, resolve_at_next_release bool (default True); ClassVars ACKNOWLEDGE_WITHIN_H_MIN, RESOLVE_WITHIN_H_MIN; model_validator(mode=\"after\") for exactly one resolution target and acknowledgement not after resolution.\n- `TriageTargetsConfig(ConfigSection)`: critical (4, 48, False), high (24, 240, False), normal (120, None, True), low (None, None, True), each via default_factory; validators accept a mapping or a TriageTarget, None -> default.\nAGENT.md \"Pydantic models\" (Field(description=...), validate_<field> mode=\"before\", reject bool, own exception per field), \"Exceptions\" (one class per file, base `SEInvalid<Model>Exception`, field `SE<Model>Invalid<Field>`, other `SE<Model><Problem>`, each package __init__ re-exports through a sorted __all__, the top exceptions/__init__.py re-exports everything), \"Messages\" (`Invalid <field>: {value!r}.` then `Must be ...`, two sentences on two lines with `# noqa: E501`), docstrings with Attributes and a Notes line citing BR-F25-14. Mirror backend/services/platform/src/erp_platform/models/config/ (platform_config.py and its exceptions). Keep at most five Python files per folder.\n\nPlan change (approved by the person, TKT-11): the default of `resolve_at_next_release` is derived. It is False when `resolve_within_h` is given and True otherwise, so `{\"acknowledge_within_h\": 2, \"resolve_within_h\": 24}` is a 24-hour target and `{\"acknowledge_within_h\": 120}` resolves at the next release. A target is ambiguous only when `resolve_within_h` is given and `resolve_at_next_release` is given as true, and has no resolution when `resolve_within_h` is absent and `resolve_at_next_release` is given as false. Implement it in `triage_target.py` (a `mode=\"before\"` model validator, or the field validator, as AGENT.md allows).",
    "done_when": "`uv run --package devops pytest backend/services/devops/tests/models/config/triage_targets -n 2` passes; `uv run ruff check backend/services/devops`, `uv run mypy backend/services/devops/src` and `uv run pytest tests/conventions -n 2` pass.",
    "wave": 2
  },
  {
    "id": "K11",
    "title": "Models: Reach with its exceptions",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      "backend/services/devops/src/erp_devops/models/reach/__init__.py",
      "backend/services/devops/src/erp_devops/models/reach/reach.py",
      "backend/services/devops/src/erp_devops/models/reach/exceptions/__init__.py",
      "backend/services/devops/src/erp_devops/models/reach/exceptions/se_invalid_reach_exception.py",
      "backend/services/devops/src/erp_devops/models/reach/exceptions/se_reach_invalid_companies.py",
      "backend/services/devops/src/erp_devops/models/reach/exceptions/se_reach_invalid_users.py",
      "backend/services/devops/src/erp_devops/models/reach/exceptions/se_reach_invalid_votes.py"
    ],
    "brief": "Implement the `Reach` model the tests of backend/services/devops/tests/models/reach/test_reach.py define: the companies and users a USER ticket affects and its votes, from which the priority is computed. Specs: BR-F25-14 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md), E-F25-11 (docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md), UC-F25-21 (docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n`Reach(BaseModel)`, ConfigDict(extra=\"forbid\", frozen=True): companies, users, votes, ints >= 0 default 0 (ClassVars COMPANIES_MIN, USERS_MIN, VOTES_MIN), bool refused, None -> default; exceptions SEInvalidReachException (base), SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, re-exported from `erp_devops.models.reach.exceptions` with a sorted __all__. Follow AGENT.md \"Pydantic models\", \"Exceptions\", \"Messages\", \"Docstrings\" and \"Typing\"; mirror the model and exception shape of backend/services/platform/src/erp_platform/models/health/.",
    "done_when": "`uv run --package devops pytest backend/services/devops/tests/models/reach -n 2` passes; `uv run ruff check backend/services/devops` and `uv run mypy backend/services/devops/src` pass.",
    "wave": 2
  },
  {
    "id": "K12",
    "title": "Service: Clock and SystemClock",
    "agent": "implementer",
    "depends_on": [
      "K06"
    ],
    "files": [
      "backend/services/devops/src/erp_devops/service/clock/__init__.py",
      "backend/services/devops/src/erp_devops/service/clock/clock.py",
      "backend/services/devops/src/erp_devops/service/clock/system_clock.py"
    ],
    "brief": "Implement the clock the triage reads the time from, as the tests of backend/services/devops/tests/service/clock/ define, so that tests can use a fixed clock and the time left is the same on every run (ticket acceptance criterion 5). Specs: BR-F25-14 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md), UC-F25-21 (docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n- `clock.py`: `Clock(ABC)` with `@abstractmethod def now(self) -> datetime`, docstring saying it returns a timezone-aware UTC time and why (Notes: tests substitute a fixed clock; classes sharing `now` share this base, AGENT.md File shape).\n- `system_clock.py`: `SystemClock(Clock)`, `__init__(self, logger: Optional[Logger] = None)` storing `self.logger`, `now()` returns `datetime.now(timezone.utc)` (a one-line getter, silent per AGENT.md Logging).\n- `__init__.py`: empty package file following T1.06's service packages.\nAGENT.md: one class per file, banners, Google docstrings, import groups, no `|` unions; this is not a runnable, so no factory is needed.",
    "done_when": "`uv run --package devops pytest backend/services/devops/tests/service/clock -n 2` passes; `uv run ruff check backend/services/devops`, `uv run mypy backend/services/devops/src` and `uv run pytest tests/conventions -n 2` pass.",
    "wave": 2
  },
  {
    "id": "K13",
    "title": "Models: Triage and TriageTimeLeft with their exceptions",
    "agent": "implementer",
    "depends_on": [
      "K03",
      "K09"
    ],
    "files": [
      "backend/services/devops/src/erp_devops/models/triage/triage.py",
      "backend/services/devops/src/erp_devops/models/triage/triage_time_left.py",
      "backend/services/devops/src/erp_devops/models/triage/exceptions/__init__.py",
      "backend/services/devops/src/erp_devops/models/triage/exceptions/triage/__init__.py",
      "backend/services/devops/src/erp_devops/models/triage/exceptions/triage/se_invalid_triage_exception.py",
      "backend/services/devops/src/erp_devops/models/triage/exceptions/triage/se_triage_ambiguous_resolution.py",
      "backend/services/devops/src/erp_devops/models/triage/exceptions/triage/se_triage_acknowledge_after_resolve.py",
      "backend/services/devops/src/erp_devops/models/triage/exceptions/triage/fields/__init__.py",
      "backend/services/devops/src/erp_devops/models/triage/exceptions/triage/fields/se_triage_invalid_ticket.py",
      "backend/services/devops/src/erp_devops/models/triage/exceptions/triage/fields/se_triage_invalid_severity.py",
      "backend/services/devops/src/erp_devops/models/triage/exceptions/triage/fields/se_triage_invalid_priority.py",
      "backend/services/devops/src/erp_devops/models/triage/exceptions/triage/fields/se_triage_invalid_stage.py",
      "backend/services/devops/src/erp_devops/models/triage/exceptions/triage/fields/se_triage_invalid_state.py",
      "backend/services/devops/src/erp_devops/models/triage/exceptions/triage/targets/__init__.py",
      "backend/services/devops/src/erp_devops/models/triage/exceptions/triage/targets/se_triage_invalid_acknowledge_by.py",
      "backend/services/devops/src/erp_devops/models/triage/exceptions/triage/targets/se_triage_invalid_resolve_by.py",
      "backend/services/devops/src/erp_devops/models/triage/exceptions/triage/targets/se_triage_invalid_resolve_at_next_release.py",
      "backend/services/devops/src/erp_devops/models/triage/exceptions/triage_time_left/__init__.py",
      "backend/services/devops/src/erp_devops/models/triage/exceptions/triage_time_left/se_invalid_triage_time_left_exception.py",
      "backend/services/devops/src/erp_devops/models/triage/exceptions/triage_time_left/se_triage_time_left_invalid_acknowledge_left_s.py",
      "backend/services/devops/src/erp_devops/models/triage/exceptions/triage_time_left/se_triage_time_left_invalid_resolve_left_s.py"
    ],
    "brief": "Implement the E-F25-11 Triage model and the TriageTimeLeft value that the tests backend/services/devops/tests/models/triage/test_triage.py and test_triage_time_left.py define (ticket acceptance criterion 6). Specs: E-F25-11 (docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md), E-F25-03 (docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md), BR-F25-14 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md), UC-F25-21 (docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n- `Triage(BaseModel)`, extra forbid, frozen: ticket (int >= 1), severity (Severity, default normal), priority (int >= 1, required), acknowledge_by / resolve_by (Optional[datetime], timezone-aware, accepting an ISO 8601 text), resolve_at_next_release (bool, default True), stage (TriageStage, default triaged), state (TriageState, default on_time); model_validator(mode=\"after\"): exactly one resolution target (SETriageAmbiguousResolution), acknowledge_by not after resolve_by (SETriageAcknowledgeAfterResolve). Bounds as ClassVars TICKET_MIN, PRIORITY_MIN.\n- `TriageTimeLeft(BaseModel)`, extra forbid, frozen: acknowledge_left_s, resolve_left_s (Optional[int], negative allowed, bool refused).\nEnums from `erp_devops.models.triage.enums` (K09). Exceptions as listed in the files, one per file, each `__init__.py` re-exporting with a sorted __all__, the top `models/triage/exceptions/__init__.py` re-exporting all. AGENT.md \"Pydantic models\", \"Exceptions\", \"Messages\", \"Docstrings\" (Notes citing E-F25-11 and BR-F25-14), at most five Python files per folder; `models/triage/__init__.py` and `enums/` belong to K09 and are not changed.",
    "done_when": "`uv run --package devops pytest backend/services/devops/tests/models/triage -n 2` passes; `uv run ruff check backend/services/devops`, `uv run mypy backend/services/devops/src` and `uv run pytest tests/conventions -n 2` pass.",
    "wave": 3
  },
  {
    "id": "K14",
    "title": "Config: triage_targets section in DevopsConfig and conf/app.yaml",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K10"
    ],
    "files": [
      "backend/services/devops/src/erp_devops/models/config/devops_config.py",
      "backend/services/devops/src/erp_devops/models/config/exceptions/__init__.py",
      "backend/services/devops/src/erp_devops/models/config/exceptions/se_devops_config_invalid_triage_targets.py",
      "backend/services/devops/conf/app.yaml",
      "backend/services/devops/src/erp_devops/models/config/exceptions/se_invalid_devops_config_exception.py",
      "backend/services/devops/tests/models/config/test_devops_config.py",
      "backend/services/devops/tests/conf/test_app_yaml.py"
    ],
    "brief": "Wire the triage targets into the devops service's configuration so that each severity's targets are read from `conf/app.yaml` (ticket acceptance criterion 1), as the tests backend/services/devops/tests/conf/test_app_yaml_triage_targets.py and backend/services/devops/tests/models/config/test_devops_config_triage_targets.py define. Specs: BR-F25-14 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md, \"Configurable\"), UC-F25-21 (docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md), AGENT.md Layout (`conf/app.yaml` writes every default out).\n- In T1.06's root config `DevopsConfig` (`erp_devops/models/config/devops_config.py`), add `triage_targets: TriageTargetsConfig` (from `erp_devops.models.config.triage_targets.triage_targets_config`, K10) with `Field(default_factory=TriageTargetsConfig, description=...)` and `validate_triage_targets` (mode=\"before\"): None -> default, a mapping or a TriageTargetsConfig passes, anything else raises `SEDevopsConfigInvalidTriageTargets` (new file, subclass of DevopsConfig's model base exception, re-exported in the sorted __all__ of `models/config/exceptions/__init__.py`). Document the field under Attributes.\n- In `conf/app.yaml`, add the `triage_targets` section with critical, high, normal and low and every field of each written out: critical 4 / 48 / false, high 24 / 240 / false, normal 120 / null / true, low null / null / true (acknowledge_within_h / resolve_within_h / resolve_at_next_release).\nKeep T1.06's existing tests (tests/conf/test_app_yaml.py, tests/models/config/) passing. If T1.06 named the root config or its files differently, or its exceptions folder already holds five files, stop and report blocked with the real names rather than editing other files (TKT-19).\n\nPlan change (approved by the person, TKT-11): T1.06 created no base exception for DevopsConfig. Create `models/config/exceptions/se_invalid_devops_config_exception.py` with `SEInvalidDevopsConfigException(Exception)`, docstring 'Exception raised when an invalid DevopsConfig is provided.', in the shape of `SEInvalidIntakeConfigException`, re-exported by the sorted `__all__` of `models/config/exceptions/__init__.py`, and make `SEDevopsConfigInvalidTriageTargets` subclass it. The existing tests `tests/models/config/test_devops_config.py` and `tests/conf/test_app_yaml.py` pin DevopsConfig's sections to exactly `{intake, github}`: update them to `{intake, github, triage_targets}` and change nothing else in them.",
    "done_when": "`uv run --package devops pytest backend/services/devops/tests/conf backend/services/devops/tests/models/config -n 2` passes; `uv run ruff check backend/services/devops`, `uv run mypy backend/services/devops/src` and `uv run pytest tests/conventions -n 2` pass.",
    "wave": 3
  },
  {
    "id": "K15",
    "title": "Service: TriagePrioritiser",
    "agent": "implementer",
    "depends_on": [
      "K08",
      "K11"
    ],
    "files": [
      "backend/services/devops/src/erp_devops/service/priority/__init__.py",
      "backend/services/devops/src/erp_devops/service/priority/triage_prioritiser.py"
    ],
    "brief": "Implement the priority of USER tickets from their reach, as the tests of backend/services/devops/tests/service/priority/test_triage_prioritiser.py define. Specs: BR-F25-14 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md: priority from reach, companies and users affected, votes), E-F25-11 (docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md: priority, computed, example 1), UC-F25-21 (docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md: the board sorts by priority), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n`TriagePrioritiser(logger: Optional[Logger] = None)` with `rank(self, reaches: Dict[int, Reach]) -> Dict[int, int]`: sort the tickets by (companies desc, users desc, votes desc, ticket asc) and give ranks 1..n; empty in, empty out. Log at DEBUG the number of tickets to rank and at INFO the number ranked (lazy arguments). Notes in the docstring: the order is lexicographic so that no weight between companies, users and votes is invented (TKT-8 assumption of the plan). `Reach` comes from `erp_devops.models.reach.reach` (K11). AGENT.md: one class per file, banners, Google docstrings, Logging, import groups, no `|` unions.",
    "done_when": "`uv run --package devops pytest backend/services/devops/tests/service/priority -n 2` passes; `uv run ruff check backend/services/devops`, `uv run mypy backend/services/devops/src` and `uv run pytest tests/conventions -n 2` pass.",
    "wave": 3
  },
  {
    "id": "K16",
    "title": "Service: TriageService (targets, time left, lateness, lifecycle)",
    "agent": "implementer",
    "depends_on": [
      "K07",
      "K10",
      "K12",
      "K13"
    ],
    "files": [
      "backend/services/devops/src/erp_devops/service/triage/__init__.py",
      "backend/services/devops/src/erp_devops/service/triage/triage_service.py",
      "backend/services/devops/src/erp_devops/service/triage/exceptions/__init__.py",
      "backend/services/devops/src/erp_devops/service/triage/exceptions/se_triage_error.py",
      "backend/services/devops/src/erp_devops/service/triage/exceptions/se_triage_transition_error.py"
    ],
    "brief": "Implement the business rules of the triage, as the tests of backend/services/devops/tests/service/triage/triage_service/ define (ticket acceptance criteria 1 to 5). Specs: BR-F25-14 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md), UC-F25-21 (docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md: main flow step 3 and error flow 5e), BR-F25-07 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md: `triage` is the maintainer's confirmed triage, the agents only propose), E-F25-11 (docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md: fields and lifecycle), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n`TriageService(targets: TriageTargetsConfig, clock: Clock, logger: Optional[Logger] = None)`, sync public methods: `target_for(severity)` (match/case on Severity), `triage(ticket, severity, priority) -> Triage` (targets added in whole hours to `clock.now()`), `time_left(triage) -> TriageTimeLeft` (`int((target - now).total_seconds())`, None where no target applies), `check(triage) -> Triage` (late when the clock is strictly after a target that still applies; next release never late by time; late stays late; resolved unchanged), `flag_late(triages) -> List[Triage]` (the late ones, in order, one WARNING per flagged ticket: \"Ticket %d is past its target.\" then \"It is flagged to the maintainers.\" style), `acknowledge(triage)` (from triaged + on_time only) and `resolve(triage)` (from acknowledged or late), both after `check`, raising `SETriageTransitionError` (subclass of `SETriageError`, AGENT.md layer exception names and docstrings) with an ERROR log just before raising. Build new frozen Triage values with `model_validate` of the updated dump so the model's rules still run. Log INFO for each triage set, acknowledged and resolved, DEBUG for decisions, lazy arguments, never a typed value. Models from `erp_devops.models.triage.*` (K09, K13), `erp_devops.models.config.triage_targets.*` (K10), `Clock` from `erp_devops.service.clock.clock` (K12). AGENT.md: banners (helpers then public), Google docstrings with Notes citing BR-F25-14 and E-F25-11, Messages skill, no `|` unions.",
    "done_when": "`uv run --package devops pytest backend/services/devops/tests/service/triage -n 2` passes; `uv run ruff check backend/services/devops`, `uv run mypy backend/services/devops/src` and `uv run pytest tests/conventions -n 2` pass.",
    "wave": 4
  },
  {
    "id": "K17",
    "title": "Docs: devops service README and the READMEs above it",
    "agent": "doc-writer",
    "depends_on": [
      "K09",
      "K10",
      "K11",
      "K12",
      "K13",
      "K14",
      "K15",
      "K16"
    ],
    "files": [
      "backend/services/devops/README.md",
      "backend/services/devops/.graphify/graph.svg",
      "backend/services/devops/.graphify/GRAPH_REPORT.md",
      "backend/services/README.md",
      "backend/services/.graphify/graph.svg",
      "backend/services/.graphify/GRAPH_REPORT.md",
      "backend/README.md",
      "backend/.graphify/graph.svg",
      "backend/.graphify/GRAPH_REPORT.md"
    ],
    "brief": "Update the README of the devops service and the READMEs of the folders above it for the triage this ticket adds (TKT-29), with the `readme` skill (.claude/skills/readme/) and AGENT.md \"READMEs\". Specs to cite with their IDs: UC-F25-21 (docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md), BR-F25-14 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md), BR-F25-07 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md), E-F25-11 (docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md), E-F25-03 (docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md), the repository layout page (docs/technical/architecture/repository-layout.md).\nIn backend/services/devops/README.md: Business logic (severities, priority from reach in lexicographic order, the configurable targets per severity with their defaults, the time left, Late and flagged to the maintainers, why a company needs it); How it works, step by step with links to models/triage/, models/reach/, models/config/triage_targets/, service/clock/, service/priority/, service/triage/ and conf/app.yaml, plus a Mermaid diagram (stage and state lifecycle, or the triage flow); Configuration (the `triage_targets` section); Structure tree with one comment per new entry; say that the API, storage, proposal workflow (T1.16) and board (T1.24) come later. Redraw the graphs with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>` for backend/services/devops, backend/services and backend, and update the prose of backend/services/README.md and backend/README.md where they describe the devops service. Change no code.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/services/devops`, `python3 .claude/scripts/docs/readmes.py check --folder backend/services` and `python3 .claude/scripts/docs/readmes.py check --folder backend` print nothing.",
    "wave": 5
  }
]
```

</details>
