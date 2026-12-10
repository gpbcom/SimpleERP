# T1.52: PostgreSQL in the DevOps service's chart

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.52](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-52) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S07](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07), 15 to 26 March 2027: Maintainers govern the agents, customers are told, and the factory builds a P2 ticket
- **Epic:** [E1.10 Layout after mega-trends](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the services under `backend/`, every model of the open product in `erp_models` by kind, one service and one repository per entity, every file named after its entity, the folders grouped by domain, the data in PostgreSQL and never in files, with the database's chart beside the logs and then one task per repository

## What it delivers

- In `infra/helm/charts/devops`, one PostgreSQL server on a lasting volume, with the pinned image of the Compose stack (`postgres:18-alpine@sha256:0115267ab5a509022df9319c77be365cef335adb71556c75f60f5360ee247e71` in `infra/compose/compose.yaml`), or the address of another server given in the values, as [D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md).
- Three database users: the owner that applies the migrations, the restricted one the service works with, and the one that loads the hosted companies' source data and writes nothing else; their passwords are read from a Kubernetes Secret and never written in the values, as [D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md).
- The service given the address, the name, the users and the passwords' secret, as [D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md).
- Network policies that let the service reach the database and let nothing else reach it, as [D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md).
- The chart stays off by default, as [the Helm deployment](../../technical/infrastructure/deployment.md#today).
- Tests in `tests/infra/helm` of the rendered chart, and the README of `infra/helm` with its graph updated (TKT-29).
- The same service, console and database on one machine with Docker Compose, as [📌 REQ-T09-02](../../specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-02-compose-and-helm.md): the profile `devops` of `infra/compose/compose.yaml`, with the users, the variables and the first-start script of the chart.
- In `backend/`, only the DevOps `Dockerfile` changes: the image can write its data folder. No task of T1.50 holds that file, so the ticket runs beside it.

## Features, use cases and business rules

- [📜 D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md): data is stored in PostgreSQL, never in files; the chart runs its own PostgreSQL on a lasting volume unless given the address of another one, and the three users are the owner, the restricted user and the source loader.
- [📜 D409](../../specs/06-decisions/technical/d409-storage-choices.md): PostgreSQL is the database choice, which D593 completes for the closed service.
- [📜 D408](../../specs/06-decisions/technical/d408-performance-and-profiles.md): the performance targets that D593 keeps for the service's queries.
- [📌 REQ-T09-02](../../specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-02-compose-and-helm.md): Compose and Helm everywhere, from the same images.

## Technical pages it builds on

- [🏗️ Deployment](../../technical/infrastructure/deployment.md#today): the Helm charts of `infra/helm/`, one chart per image, with their values, their check (`helm lint --strict`, `helm template`, `kubeconform`) and the PostgreSQL of the Compose profile.
- [🏗️ Storage](../../technical/data/storage.md#target-design-specified-in-gh-2-not-built-yet): PostgreSQL as the database, encrypted disks and backups.

## Screens touched

- ➖ No screen: the ticket changes a Helm chart and its tests, and no front end.

## Budgets touched

- The ticket touches no budget: neither the roadmap row nor the specifications give it a measure, and the query targets of D408 are kept by T1.53, listed under the specifications above and out of scope below.

## Acceptance criteria

1. **Given** the chart rendered with its defaults for the database, **when** the manifests are read, **then** they hold the PostgreSQL server with its lasting volume claim, with the pinned image of the Compose stack. ([📜 D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md))
2. **Given** the values name the address of another server, **when** the chart is rendered, **then** it holds no PostgreSQL server and no volume claim for it, and the service is given that address. ([📜 D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md))
3. **Given** the chart rendered with the three database users, **when** every manifest is searched, **then** no password is in one, other than by the name of its Kubernetes Secret, and the values hold none. ([📜 D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md))
4. **Given** the chart rendered, **when** the service's deployment is read, **then** it is given the database's address, name, users and the passwords' secret. ([📜 D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md))
5. **Given** the chart rendered, **when** the network policies are read, **then** they admit the service's pods alone on the database's port. ([📜 D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md))
6. **Given** the chart as delivered, **when** it is installed with the default values, **then** it stays off by default, and `helm lint` and the tests of `tests/infra/helm` pass. ([📌 REQ-T09-02](../../specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-02-compose-and-helm.md))
7. **Given** the ticket is done, **when** the README of `infra/helm` is checked, **then** it describes the database and its graph is redrawn, and `readmes.py check` prints nothing. ([📜 D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md))
8. **Given** one machine with Docker and the three password files, **when** the profile `devops` of `infra/compose/compose.yaml` is started, **then** the service, its console and its database are healthy, and a record written through the API is still there once the containers are replaced. ([📌 REQ-T09-02](../../specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-02-compose-and-helm.md))
9. **Given** the Dockerfiles of `backend/` and `frontend/`, **when** the Compose files are read, **then** each image is built by one of them and has a healthcheck. ([📌 REQ-T09-02](../../specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-02-compose-and-helm.md))
10. **Given** `infra/`, **when** its files are read, **then** it holds one Compose file, every service of it has a profile, `server`, `laptop` and `devops` each start their own services, and the closed service is in `devops` alone. ([📌 REQ-T09-02](../../specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-02-compose-and-helm.md))

## Out of scope

- The database section, the engine, the migrations and the converted repositories of `backend/devops`, see [T1.53](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53).
- The outbox and the metering in PostgreSQL, see [T1.54](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-54).
- Removing the volumes of the sources and the copies from the chart, see [T1.53](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53).
- The operators that may replace the chart's PostgreSQL, see [T2.08](../../specs/00-vision/roadmap/phases/03-p2-platform-core.md#t2-08).

## Assumptions

- The relayed user request ("Go for T1.55 and the gap 5 for T1.53") was addressed to the coordinator and asks nothing of this ticket; nothing was changed for it (TKT-19).
- The roadmap row names no business rule or use case, so the acceptance criteria cite D593 and REQ-T09-02, the pages that settle the ticket.
- The pinned image is the one of `infra/compose/compose.yaml` today, read from the repository, not from a specification page.
- The hosting side loads the source data with the third user, as D593's assumptions state; the chart gives that user a password in the Secret and no route from the service to write it.
- Criteria 8 and 9 come from the owner's code review of 2026-12-10: the work must also run locally with Docker Compose, now and for every later ticket. The owner named T1.51, whose code is the service this stack starts.
- Criterion 10 comes from the same code review: "For the Docker Compose, I want only one file. Use profile to switch configuration." `compose.e2e.yaml` joins that file in a change of its own once T1.50 is merged, because the harness's checks of the running T1.50 read it.
- "Off by default" is read as the chart's existing `enabled` switch of the `devops` chart staying as it is for the database.
