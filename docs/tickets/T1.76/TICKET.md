# T1.76: Only five operations in a repository

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.76](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-76) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S07](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07), 15 to 26 March 2027: Maintainers govern the agents, customers are told, and the factory builds a P2 ticket
- **Epic:** [E1.10 Layout after mega-trends](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the move of the services under `backend/`, the models by kind and one service and one repository per entity built like `devops`'s, with only five operations in a repository ([D602](../../specs/06-decisions/technical/d602-repositories-have-five-operations-only.md))

## What it delivers

Starts after T1.57 is merged. T1.75, T1.55, T1.29 and T1.31 wait for T1.76.

- The options of the bases of the repositories, in `backend/devops` and in `backend/shared/entities`: each operation of `BaseRepository` ends with `**kwargs: Unpack[RepositoryOptions]`, an empty `TypedDict`, as [D602](../../specs/06-decisions/technical/d602-repositories-have-five-operations-only.md).
- Every other public method of the repositories of `devops` (agents, copies, vulnerability cases, audit, requests, statuses, votes and budgets) turned into a typed option of `create`, `read` or `list`, one task per repository, with its `TypedDict`s and its enum in the `internals/` folder that D602 gives, and an `@overload` per kind of result, as [D602](../../specs/06-decisions/technical/d602-repositories-have-five-operations-only.md).
- The services that call the repositories following, their own methods unchanged ([D578](../../specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md)).
- The repositories of the metering and of the country packs on the base of `erp_entities`, with the five names: `check_budget` becomes `read`, `reserve` `create`, `settle` `update`, `release` `delete`, and `CountryPackRepository.get` becomes `read`, now `async`.
- The repositories of `platform` following their base, and the tests of the repositories calling the new form.
- The conventions tests of D602: a public method of a repository other than the five, an option that no `TypedDict` types, a `TypedDict` of options outside `internals/`, and an import of `internals/` (but for `enums.py`) from outside its folder fail.
- `AGENT.md`, [the service and repository layers](../../technical/architecture/service-and-repository-layers.md), [the conventions](../../technical/architecture/conventions.md) and the READMEs with their graphs updated (TKT-29).

## Features, use cases and business rules

- [📜 D602: A repository has only `create`, `read`, `update`, `delete` and `list`](../../specs/06-decisions/technical/d602-repositories-have-five-operations-only.md): the rule this ticket applies.
- [📜 D578: Every service and repository built like devops's](../../specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md): the five operations that the bases gain their options.
- [📜 D581: A service package holds only its layers and `utils/`](../../specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md): revised by D602 for the repositories.

## Technical pages it builds on

- [🏗️ The service and repository layers](../../technical/architecture/service-and-repository-layers.md): its paragraph on the other records of an entity as named methods is replaced by the options of the five operations.
- [🏗️ Rules a test enforces](../../technical/architecture/conventions.md): updated with the conventions tests of D602.
- [🏗️ Repository layout](../../technical/architecture/repository-layout.md): names the five operations of the bases and D602.

## Screens touched

- ➖ No screen: the ticket changes the repositories of the back end only.

## Budgets touched

- The ticket touches no budget.

## Acceptance criteria

1. **Given** the repositories of `backend/`, **when** the conventions tests run, **then** no repository has a public method other than `create`, `read`, `update`, `delete` and `list`. ([📜 D602](../../specs/06-decisions/technical/d602-repositories-have-five-operations-only.md))
2. **Given** a call with a missing, a wrong or an unknown option, **when** mypy runs, **then** it refuses each, and a test shows each. ([📜 D602](../../specs/06-decisions/technical/d602-repositories-have-five-operations-only.md))
3. **Given** a fixture for each conventions test of D602, **when** the test runs, **then** it fails on its fixture and passes on the repository. ([📜 D602](../../specs/06-decisions/technical/d602-repositories-have-five-operations-only.md))
4. **Given** the new signatures, **when** they are read, **then** no `Any` and no plain dictionary is added to a signature. ([📜 D602](../../specs/06-decisions/technical/d602-repositories-have-five-operations-only.md))
5. **Given** each operation, **when** it runs, **then** the number of SQL statements is unchanged. ([📜 D602](../../specs/06-decisions/technical/d602-repositories-have-five-operations-only.md))
6. **Given** `devops` and `platform`, **when** their OpenAPI documents are generated, **then** they are unchanged. ([📜 D602](../../specs/06-decisions/technical/d602-repositories-have-five-operations-only.md))
7. **Given** the tests of the services, **when** they run, **then** they pass, changed only where they call a repository. ([📜 D578](../../specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md))
8. **Given** the pull request, **when** CI runs, **then** every CI job passes. ([📜 D602](../../specs/06-decisions/technical/d602-repositories-have-five-operations-only.md))

## Out of scope

- The layout of the `api` layer, see [T1.75](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-75).
- The missing operations of `devops` and the deletion of customer data, see [T1.55](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-55).
- The tables, adapters and database settings, done by [T1.57](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-57).
- The services' named commands, which stay as they are (D602).

## Assumptions

- `OutboxStore` and `RequestContextStore` are not repositories and keep their methods, as D602 assumes.
- The roadmap row names no use case, business rule, entity or flow, so the criteria cite D602 and D578 only.
- The roadmap's folder `backend/shared/country-rules` is taken as the home of `CountryPackRepository`.
