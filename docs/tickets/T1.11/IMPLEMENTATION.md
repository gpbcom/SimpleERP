# T1.11: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- Targets come from configuration with the BR-F25-14 defaults, and the time left is the target minus the clock on every run (acceptance criteria 1 and 5 of [TICKET.md](TICKET.md)).
- Nothing is invented where the specifications are silent: the most conservative option is taken and recorded (TKT-8).
- The lifecycle is that of E-F25-11, and a passed target is flagged to the maintainers (UC-F25-21, error flow 5e).
- The closed devops service links no AGPL code (D388), and [`DevopsConfig`](../../../backend/services/devops/src/erp_devops/models/config/devops_config.py) is already a plain Pydantic model.
- AGENT.md: one class per file, at most five files per folder, no mocks in tests, no module-level code.
- No API, no storage and no screen: T1.16 and T1.24 build on these models.

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | Base class of the target models | Plain Pydantic | `erp_config.ConfigSection` | No shared config behaviour, no AGPL link |
| [D2](#d2) | Default of `resolve_at_next_release` | Derived from `resolve_within_h` | Static default `True` | A before-validator, a rule to explain |
| [D3](#d3) | Priority from reach | Lexicographic rank | Weighted score | Companies always outrank users and votes |
| [D4](#d4) | Where the severity comes from | Maintainer-confirmed input | Derived from the effect | Severity rules wait for T1.16 |
| [D5](#d5) | Lifecycle representation | Stage plus state | One enum of four values | Two fields to keep consistent |
| [D6](#d6) | Source of the current time | Injected `Clock` | Reading the system time in the service | One more class and constructor argument |
| [D7](#d7) | Steps on a triage | Return a new triage | Change it in place | A copy and a validation per step |
| [D8](#d8) | "Next release" and "no target" | A flag, and no acknowledgement for low | A computed release date | Never late by the clock |
| [D9](#d9) | Meaning of "flagged to the maintainers" | State Late, returned and logged | A notification | No message leaves the service |

## <a id="d1"></a>D1: Base class of the target models

**Chosen:** plain `BaseModel` · **Where:** [`triage_target.py:19`](../../../backend/services/devops/src/erp_devops/models/config/triage_targets/triage_target.py#L19) · **Source:** read from the diff, and the docstring of the class

| Option | For | Against |
| --- | --- | --- |
| ✅ Plain Pydantic | The closed service links no AGPL code (D388); the boundary test passes; `DevopsConfig` does the same | Does not share the `ConfigSection` behaviour of the platform service |
| `ConfigSection` (what the plan first wrote) | Mirrors [`platform_config.py`](../../../backend/services/platform/src/erp_platform/models/config/platform_config.py) | Would link AGPL code into the closed service |

**Trade-off:** the targets hold no `_key` field, so nothing of `ConfigSection` is lost.

**Revisit when:** D388 changes or the service needs a behaviour only `ConfigSection` gives.

## <a id="d2"></a>D2: Default of `resolve_at_next_release`

**Chosen:** derived: `False` when `resolve_within_h` is given, `True` otherwise · **Where:** [`triage_target.py:53-70`](../../../backend/services/devops/src/erp_devops/models/config/triage_targets/triage_target.py#L53-L70) · **Source:** plan change approved by the person (TKT-11), recorded in PROGRESS.md

| Option | For | Against |
| --- | --- | --- |
| ✅ Derived default | `{"resolve_within_h": 24}` is a 24-hour target; only a mapping that names both is ambiguous | A before-validator, and a rule the field default alone does not show |
| Static default `True` | The simplest field | `{"resolve_within_h": 24}` would be refused as ambiguous, so every hour target must also say `false` |

**Trade-off:** one more validator for a shorter, safer configuration file. [`app.yaml`](../../../backend/services/devops/conf/app.yaml#L20-L36) still writes every value out (AGENT.md Layout).

**Revisit when:** a further resolution kind is added, since the rule "exactly one" would then need rewriting.

## <a id="d3"></a>D3: Priority from reach

**Chosen:** a rank 1..n, by companies, then users, then votes (each descending), ticket number breaking ties · **Where:** [`triage_prioritiser.py:45-49`](../../../backend/services/devops/src/erp_devops/service/priority/triage_prioritiser.py#L45-L49) · **Source:** plan assumption

| Option | For | Against |
| --- | --- | --- |
| ✅ Lexicographic rank | No weight is invented (TKT-8); same input gives the same output; E-F25-11 shows priority 1 as the first; 40 companies come before 3 companies with many votes | Votes never outweigh a single extra company |
| Weighted score | Could balance the three counts | The specifications give no weights, so any would be invented |

**Trade-off:** simplicity and determinism over nuance.

**Revisit when:** the specifications give weights, or the maintainers find the board's order wrong (T1.24).

## <a id="d4"></a>D4: Where the severity comes from

**Chosen:** an input of [`TriageService.triage`](../../../backend/services/devops/src/erp_devops/service/triage/triage_service.py#L102-L131), confirmed by a maintainer · **Source:** plan assumption, UC-F25-21 steps 1 and 2, BR-F25-07

| Option | For | Against |
| --- | --- | --- |
| ✅ Confirmed input | Agents only propose and a maintainer confirms; targets run from the confirmation | This ticket cannot say what severity a request deserves |
| Derived from the effect | Would automate the example "40 companies, critical" | The specifications give no rule for it, and T1.16 writes the proposal |

**Revisit when:** T1.16 defines how a proposal is made.

## <a id="d5"></a>D5: Lifecycle representation

**Chosen:** stage (triaged, acknowledged, resolved) and state (on time, late) · **Where:** [`Severity`, `TriageStage`, `TriageState`](../../../backend/services/devops/src/erp_devops/models/triage/enums/triage_stage.py#L8) · **Source:** plan assumption

| Option | For | Against |
| --- | --- | --- |
| ✅ Two fields | E-F25-11 lists a state on time/late beside a lifecycle; late stays late whatever the stage; only the diagram's edges are allowed | Both must stay consistent, which [`acknowledge`](../../../backend/services/devops/src/erp_devops/service/triage/triage_service.py#L196-L217) and [`resolve`](../../../backend/services/devops/src/erp_devops/service/triage/triage_service.py#L219-L242) enforce |
| One enum with Late as a stage | Matches the diagram's boxes | A late triage would lose its stage, and "Acknowledged to Late" would need its own value |

**Trade-off:** the README diagram draws Late as a stage, which is a follow-up.

**Revisit when:** the board (T1.24) needs a single status column.

## <a id="d6"></a>D6: Source of the current time

**Chosen:** an injected [`Clock`](../../../backend/services/devops/src/erp_devops/service/clock/clock.py#L20-L26) · **Source:** plan, acceptance criterion 5

| Option | For | Against |
| --- | --- | --- |
| ✅ Injected clock | A fixed clock gives the same time left on every run; no mocks (AGENT.md Tests) | One more class and a constructor argument |
| Reading the system time inside the service | No extra class | Tests could not fix the time without mocks |

**Revisit when:** never needed to undo: a second implementation is the point.

## <a id="d7"></a>D7: Steps on a triage

**Chosen:** each step returns a new, validated triage · **Where:** [`triage_service.py:49-63`](../../../backend/services/devops/src/erp_devops/service/triage/triage_service.py#L49-L63) · **Source:** read from the diff

| Option | For | Against |
| --- | --- | --- |
| ✅ New triage | `Triage` is frozen; each result is validated again by the model | A copy per step |
| In-place change | No copy | Would need a mutable model, against the frozen models of the service |

**Revisit when:** a storage layer wants to update rows, which does not need a mutable model.

## <a id="d8"></a>D8: "Next release" and a low severity with no acknowledgement

**Chosen:** the next release is a flag; low has no acknowledgement target · **Where:** [`triage_service.py:117-120`](../../../backend/services/devops/src/erp_devops/service/triage/triage_service.py#L117-L120), [`app.yaml:33-36`](../../../backend/services/devops/conf/app.yaml#L33-L36) · **Source:** TICKET.md assumption, plan assumption

| Option | For | Against |
| --- | --- | --- |
| ✅ Flag, and none for low | The specifications give no duration for a release and no low acknowledgement; the conservative reading | A release-bound triage is never late by the clock |
| Computed release date | Could make it late | Needs a release calendar the specifications do not give |

**Revisit when:** a release calendar exists, or a low acknowledgement target is specified. Both are configuration or a new field.

## <a id="d9"></a>D9: "Flagged to the maintainers"

**Chosen:** state Late, returned by [`flag_late`](../../../backend/services/devops/src/erp_devops/service/triage/triage_service.py#L174-L194) and logged as a WARNING · **Source:** plan assumption

| Option | For | Against |
| --- | --- | --- |
| ✅ State, return value and log | Meets "flagged" without a channel; the notifications of UC-F25-21 are out of scope per TICKET.md | No message reaches a maintainer yet |
| Send a notification | Matches the use case fully | Out of scope, and the board is T1.24 |

**Revisit when:** the notification ticket arrives, which can call `flag_late`.

## 📝 Assumptions behind the choices

- Severity is the maintainer-confirmed input: supports [D4](#d4).
- The priority is a lexicographic rank with no invented weights: supports [D3](#d3).
- Targets are whole hours, normal 120 h then the next release, low without acknowledgement: supports [D8](#d8).
- The next release is a flag that never makes a triage late: supports [D8](#d8).
- Stage and state are split, with only the E-F25-11 edges: supports [D5](#d5).
- Flagged means Late, with no notification channel: supports [D9](#d9).
- The target models are plain Pydantic (D388): supports [D1](#d1).
- The derived default was the person's decision: supports [D2](#d2).
