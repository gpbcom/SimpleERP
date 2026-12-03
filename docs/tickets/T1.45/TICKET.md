# T1.45: Logs everywhere but in the Pydantic models

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.45](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-45) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S07](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07), 15 to 26 March 2027: Maintainers govern the agents, customers are told, and the factory builds a P2 ticket
- **Epic:** [E1.10 Layout after mega-trends](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the services under `backend/`, every model of the open product in `erp_models` by kind, one service and one repository per entity on the bases of `erp-entities`, the logs everywhere but in the Pydantic models, and only the layers and `utils/` in a service package

## What it delivers

- Every endpoint of `api/` logs at `INFO` what it did, at least once, so that each request can be traced, as [D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) sets ("Logs everywhere but in the Pydantic models").
- Every other function and method of `backend/`, `plugins/`, `sdk/` and the harness (`.claude/`, `.github/scripts/`) logs at `DEBUG` its decisions, at `INFO` what it did, at `WARNING` a degraded result it recovers from and at `ERROR` just before each `raise`, through the logger its class takes, with lazy arguments and no secret, as [Logging in AGENT.md](../../../AGENT.md#logging) says.
- The Pydantic models never log, and one-line getters and predicates, data holders and per-event code stay silent, their outcome logged one level up (D576).
- The harness keeps its stdout, its logs going to stderr at the level of `ERP_HARNESS_LOG_LEVEL`, so that the harness tests that parse stdout pass unchanged ([Harness code in AGENT.md](../../../AGENT.md#harness-code)).
- Three tests of `tests/conventions/`: an endpoint without an `INFO` log, a `raise` without an `ERROR` log before it, and a function of more than one statement that logs nothing, the Pydantic models, tests and the exempt kinds left out, as listed in [Rules a test enforces](../../technical/architecture/conventions.md).
- `AGENT.md`'s Logging updated, and the design pages that describe the logs kept consistent with it ([The service and repository layers](../../technical/architecture/service-and-repository-layers.md), [Operations](../../technical/operations/operations.md#logs)).

## Features, use cases and business rules

- [📜 D576 Repository layout after mega-trends](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md): the decision that sets the logging rule ("Logs everywhere but in the Pydantic models"), "Tests of `tests/conventions/` enforce the endpoint's `INFO` and the `ERROR` before a `raise`, and refuse a function of more than one statement that logs nothing (T1.45)".

## Technical pages it builds on

- [🏗️ Rules a test enforces](../../technical/architecture/conventions.md): the list of conventions that the three new tests join.
- [🏗️ The service and repository layers](../../technical/architecture/service-and-repository-layers.md): the services and repositories take their logger as the last constructor argument and log the unsupported operation at `ERROR`, which the new tests check with the others.
- [🏗️ Operations](../../technical/operations/operations.md#logs): where the logs go, the coloured console and `logs/`, and the harness tools' logs.

## Screens touched

- ➖ No screen: the ticket changes back-end, plugin, SDK and harness code and the tests of `tests/conventions/`, and changes nothing in `frontend/`.

## Budgets touched

- The ticket touches no budget.

## Acceptance criteria

1. **Given** a fixture with an endpoint of an `api/` layer that logs nothing at `INFO`, **when** the endpoint-log test of `tests/conventions/` runs on it, **then** it fails, and on the repository it passes, every endpoint of `backend/` logging at `INFO` what it did at least once. ([📜 D576 Repository layout after mega-trends](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
2. **Given** a fixture with a `raise` that has no `ERROR` log before it, **when** the raise-log test runs on it, **then** it fails, and on the repository, the Pydantic models and tests left out, it passes. ([📜 D576 Repository layout after mega-trends](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
3. **Given** a fixture with a function of more than one statement that logs nothing, **when** the silent-function test runs on it, **then** it fails, and on the repository it passes, the Pydantic models, tests, one-line getters and predicates, data holders and per-event code left out. ([📜 D576 Repository layout after mega-trends](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
4. **Given** the functions and methods of `backend/devops`, `backend/platform`, `backend/shared`, `plugins/`, `sdk/` and the harness, **when** they run, **then** each logs at `DEBUG` its decisions, at `INFO` what it did, at `WARNING` a degraded result it recovers from and at `ERROR` just before each `raise`, through the logger its class takes, with lazy arguments, and no log line holds a secret or a typed value. ([📜 D576 Repository layout after mega-trends](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
5. **Given** the Pydantic models of `erp_models`, **when** they validate or raise, **then** they log nothing. ([📜 D576 Repository layout after mega-trends](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
6. **Given** the harness commands, **when** they run with the default `ERP_HARNESS_LOG_LEVEL`, **then** their logs go to stderr and their stdout is unchanged, so that the harness tests that parse stdout pass unchanged. ([📜 D576 Repository layout after mega-trends](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
7. **Given** `AGENT.md`'s Logging section is updated, **when** it is read, **then** it states the endpoint rule, the level of each kind of log and the exempt kinds, and Rules a test enforces lists the three new tests. ([📜 D576 Repository layout after mega-trends](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
8. **Given** the change is complete, **when** every CI job runs, **then** each passes. ([📜 D576 Repository layout after mega-trends](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))

## Out of scope

- The end of the transition, the endpoint and docstring rules, and the shape of the services and repositories, see [T1.44](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-44).
- Only the layers and `utils/` in a service package, see [T1.46](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-46).
- The factory acceptance run that follows, see [T1.36](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-36).

## Assumptions

- The roadmap names no use case, business rule, entity, flow or requirement for this ticket: the acceptance criteria cite D576, which settles it, and not a feature page.
- The roadmap row names no screen and no budget, and its area has no `frontend/`, so the ticket touches neither.
- The specifications do not number the three new tests of `tests/conventions/`, name their folders or list the "exempt kinds": the ticket takes as exempt the kinds that D576 and `AGENT.md`'s Logging name (one-line getters and predicates, data holders, code that runs for every event), plus the Pydantic models and tests, and lists no other.
- Criteria 1 to 8 split the deliverables of the roadmap row, as no page numbers them.
- "A function of more than one statement" is read as a function whose body, its docstring left out, holds more than one statement.
- The specifications do not say how a command file's thin `__main__` block or an `__init__` is treated by the silent-function test: they are taken as exempt, having one statement at most.
