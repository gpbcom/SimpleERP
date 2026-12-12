<p align="center">
  <h1 align="center">🐳 infra/compose</h1>
</p>

<p align="center">
  <img alt="Docker Compose" src="https://img.shields.io/badge/stack-Docker%20Compose-2496ED?logo=docker&logoColor=white">
  <img alt="PostgreSQL 18" src="https://img.shields.io/badge/database-PostgreSQL%2018-4169E1?logo=postgresql&logoColor=white">
  <img alt="Shell" src="https://img.shields.io/badge/scripts-bash-4EAA25?logo=gnubash&logoColor=white">
  <img alt="Licence AGPL-3.0" src="https://img.shields.io/badge/licence-AGPL--3.0-663399">
</p>

<p align="center">
  <b>infra/compose</b> holds <b>one Docker Compose file</b> whose <b>profiles</b> run SimpleERP on <b>one server</b>, on a
  <b>laptop</b>, or run its <b>DevOps service</b>. They use the <b>same images</b> as the Helm charts and as the
  end-to-end tests, and an installer checks the laptop first.
</p>

> [!NOTE]
> **Status:** the profiles `server` (`T0.21`) and `laptop`, the installer and the memory measure (`T0.25`) are built.
> They start PostgreSQL, the `platform` service and the back office. The closed DevOps service has its own profile,
> `devops` (`T1.52`). The rest of the product and Milvus come in phase P2, and the 8 GB budget is proved only then.

## 📑 Table of contents

- [🔭 Overview](#-overview)
- [💼 Business logic](#-business-logic)
- [⚙️ How it works](#️-how-it-works)
- [🕸️ Code graph](#️-code-graph)
- [📁 Structure](#-structure)
- [🚀 Usage](#-usage)
- [🔧 Configuration](#-configuration)
- [📖 Related documentation](#-related-documentation)

## 🔭 Overview

This folder is the Compose side of [`infra/`](../README.md). [`compose.yaml`](compose.yaml) is its only Compose file,
and a profile picks what runs:

| Profile | Runs | Published on | Images |
| --- | --- | --- | --- |
| `server` | PostgreSQL, the platform, the back office | Every address of the server | Published by CI |
| `laptop` | The same | `127.0.0.1` | Published by CI |
| `devops` | The DevOps service, its console and its own PostgreSQL | `127.0.0.1` | Published by CI, or built from the checkout |

The images are the ones of [`compose.e2e.yaml`](../../compose.e2e.yaml) and of the [Helm charts](../helm/README.md).

| Delivers | Specification |
| --- | --- |
| Compose and Helm from the same images | [REQ-T09-02](../../docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-02-compose-and-helm.md) |
| The laptop profile, with an installer that checks the machine | [REQ-T09-03](../../docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-03-laptop-profile.md) |
| The database of the DevOps service, on one machine as in the cluster | [D593](../../docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md) |
| Milvus off unless the AI is on | [REQ-T08-01](../../docs/specs/03-technical/t08-rag-platform/requirements/req-t08-01-milvus-collections.md) |

## 💼 Business logic

- **One command for a small company.** One server or one laptop runs a whole company, with no Kubernetes to learn
  ([D421](../../docs/specs/06-decisions/technical/d421-infrastructure-cncf.md)).
- **A laptop that serves its own user.** The laptop profile binds ports to `127.0.0.1`, so nobody else on the network
  reaches it.
- **Fits an 8 GB machine.** The installer refuses a machine below the minimums of
  [D408](../../docs/specs/06-decisions/technical/d408-performance-and-profiles.md) before it starts anything
  ([REQ-T09-03](../../docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-03-laptop-profile.md)).
- **The AI is optional.** Off by default, so Milvus is not installed
  ([D22](../../docs/specs/06-decisions/foundations/d22-no-graphics-card-needed.md)).
- **The closed service stays apart.** The DevOps service belongs to the hosted edition
  ([D388](../../docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)), so no profile of the product runs it.
  Its own profile, `devops`, runs it on a developer's machine.
- **No secret in git.** The PostgreSQL passwords are Docker secrets read from ignored files.

## ⚙️ How it works

```mermaid
flowchart LR
    install[install.sh] --> check[check-machine.sh]
    check -->|fits| up[docker compose --profile laptop up]
    check -->|too small| stop[exit 1]
    up --> pg[(postgres)]
    pg -->|healthy| platform[platform :8000]
    platform -->|healthy| back[backoffice :8080]
    env[laptop-profile.env] -.-> check
    devopsup[docker compose --profile devops up] --> devopsdb[(devops-database)]
    devopsdb -->|healthy| devops[devops :8002]
    devops -->|healthy| console[devops-console :8081]
```

1. **Check the machine.** [`install.sh`](install.sh) runs [`check-machine.sh`](check-machine.sh), which reads memory,
   cores and the Docker data folder from `docker info`, and free disk from `df`. It compares them with the minimums of
   [`laptop-profile.env`](laptop-profile.env).
2. **Start the stack.** `install.sh` runs `docker compose` with [`compose.yaml`](compose.yaml) and the profile `laptop`.
   With `--ai on` it adds the profile `ai`.
3. **PostgreSQL first.** It reads its password from the Docker secret `postgres_password` and keeps its data in the
   `postgres-data` volume. Its healthcheck is `pg_isready`.
4. **Then the platform.** It starts once PostgreSQL is healthy. Its healthcheck calls `/v1/health`.
5. **Then the back office.** It starts once the platform is healthy, and proxies `/v1/` to it.
6. **Server or laptop.** A profile chooses services, not settings. So the platform and the back office are each written
   once, in a shared block (`x-platform`, `x-backoffice`), and declared once per profile with that profile's ports.
   `platform-laptop` answers to the name `platform`, which the back office calls. Both profiles use the same database.
7. **Measure.** [`measure-memory.sh`](measure-memory.sh) starts the laptop profile with the AI off, waits, reads
   `docker stats`, prints the total and stops the stack.
8. **The DevOps profile.** It shares no service and no volume with the other profiles, and can run beside them. Its
   PostgreSQL runs the first-start script of the chart,
   [`create-users.sh`](../helm/charts/devops/files/create-users.sh), which creates the service's and the loader's users.
   Its database is created with the locale `C.UTF-8` (`POSTGRES_INITDB_ARGS`), as in the chart. The service keeps every
   record in that database, and no file: it has no data volume of its own. The service gets only the host and the name of the
   database as variables: its port and its three users come from the `devops` entry of the common storage library's
   [`databases.yaml`](../../backend/shared/common-storage-lib/conf/databases.yaml), as in the chart. It never gets the
   loader's password. The console proxies `/v1/` to the service. Every published port is bound to
   `127.0.0.1`.

**Not built yet:** No service carries the `ai` profile, so `--ai on` starts the same stack as `--ai off` until Milvus
is added in phase P2. The memory budget of D408 is not proved by the script alone, since the whole stack is complete
only in phase P2.

## 🕸️ Code graph

![graphify graph of infra/compose](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the files of this folder: each node is a
key of a YAML file or a function of a script, each colour a community of keys that work together, and a dashed edge a
link graphify inferred rather than read. Its most connected nodes are `devops` (12 edges), the
keys that every healthcheck has (10 each), `environment` and `devops-console` (9 each) and `postgres` (8). Its
communities are the services of the three profiles, their secrets and healthchecks, and the scripts, with one link
between `install.sh` and `check-machine.sh`. The [graph report](.graphify/GRAPH_REPORT.md) lists them all.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder infra/compose
```

## 📁 Structure

```text
infra/compose/
├── compose.yaml            # The one Compose file: profiles server, laptop and devops
├── install.sh              # Checks the machine, then starts the laptop profile
├── check-machine.sh        # Memory, cores and disk against the minimums
├── measure-memory.sh       # Memory of every container at rest
├── laptop-profile.env      # Minimums and settings of the laptop profile
└── .gitignore              # Keeps secrets/ out of git
```

## 🚀 Usage

### One server

```bash
mkdir -p infra/compose/secrets && openssl rand -base64 24 > infra/compose/secrets/postgres_password
ERP_IMAGE_TAG=<commit sha> docker compose -f infra/compose/compose.yaml --profile server up -d --wait
```

Compose refuses to start without `ERP_IMAGE_TAG`, and starts nothing without a profile. Give the same tag and profile
to `down`, `ps` and `logs`.

### Laptop

```bash
infra/compose/install.sh [--ai on|off]
```

Or by hand, with the password file of [One server](#one-server):

```bash
ERP_IMAGE_TAG=<commit sha> docker compose -f infra/compose/compose.yaml --profile laptop up -d --wait
```

`server` and `laptop` publish the same ports and share the database: stop one before starting the other.

### The DevOps service on your machine

Create its three passwords once, then build and start the stack from your checkout:

```bash
mkdir -p infra/compose/secrets/devops
for user in owner service loader; do openssl rand -base64 32 > infra/compose/secrets/devops/$user-password; done
export ERP_IMAGE_TAG=local
docker compose -f infra/compose/compose.yaml --profile devops up -d --build --wait
```

The console is at <http://127.0.0.1:8081> and the API at <http://127.0.0.1:8002/docs>. The containers read the password
files as other users than yours, so leave the files readable. To run the images CI published, set `ERP_IMAGE_TAG` to
their commit SHA and leave out `--build`.

```bash
docker compose -f infra/compose/compose.yaml --profile devops down            # stop, keep the data
docker compose -f infra/compose/compose.yaml --profile devops down --volumes  # stop, delete the data
```

Only the DevOps containers and volumes go: the data of `server` and `laptop` stays. The DevOps profile's only volume is its
database, `devops-database`: the service writes its records there, and no other volume.

The users are created when the database's volume is empty. After changing a password file, delete the volumes, or change
the password in the database too.

The locale is set once, when the database's volume is created. A database created before the switch to `C.UTF-8` must be
created again: run the `down --volumes` command above, then `up` again. Its records are not carried over.

### Exit codes of the installer

| Code | Meaning |
| --- | --- |
| 0 | The machine fits and the profile is installed |
| 1 | The machine is too small (one line per shortfall on stderr), or the profile did not start |
| 2 | Docker is not installed or not running, so the machine cannot be checked |
| 64 | Bad argument, reported before any Docker call |

`check-machine.sh` exits 0 when the machine fits, 1 when it is too small and 2 when Docker is not running. Any other
code comes from `docker compose`.

### Measure the memory at rest

```bash
infra/compose/measure-memory.sh [--rest-s N]
```

It prints a dated header, one line per container in MiB and the total. Exit codes: 0 when measured, 64 for a bad
argument, and the code of `docker compose up` when the stack did not start.

## 🔧 Configuration

| Variable | Default | Meaning |
| --- | --- | --- |
| `ERP_IMAGE_TAG` | none, required | Commit SHA the images were published under, or any name for images built here |
| `ERP_IMAGE_PREFIX` | `ghcr.io/gpbcom/simpleerp` | Each image is `<prefix>-<name>:<tag>` |
| `ERP_PLATFORM_PORT` | `8000` | Published port of the platform service |
| `ERP_BACKOFFICE_PORT` | `8080` | Published port of the back office |
| `ERP_DEVOPS_API_PORT` | `8002` | Published port of the DevOps service |
| `ERP_DEVOPS_PORT` | `8081` | Published port of the DevOps console |
| `ERP_DEVOPS_SECRETS_DIR` | `./secrets/devops` | Folder of the three password files of the DevOps database |

Minimums of the laptop profile, in [`laptop-profile.env`](laptop-profile.env):

| Setting | Value | Source |
| --- | --- | --- |
| `MEMORY_MIN_MIB` | 8192 | The 8 GB budget of [D408](../../docs/specs/06-decisions/technical/d408-performance-and-profiles.md) |
| `CPUS_MIN` | 4 | The [performance and capacity page](../../docs/technical/infrastructure/performance-and-capacity.md) |
| `DISK_FREE_MIN_GIB` | 20 | An assumption of T0.25, because the specifications give no disk size |
| `REST_S` | 60 | Seconds of rest before the memory is measured, an assumption of T0.25 |

## 📖 Related documentation

- [T9 Install, backups and updates](../../docs/specs/03-technical/t09-install-backups-and-updates/README.md)
- [D421](../../docs/specs/06-decisions/technical/d421-infrastructure-cncf.md),
  [D408](../../docs/specs/06-decisions/technical/d408-performance-and-profiles.md),
  [D438](../../docs/specs/06-decisions/technical/d438-repository-layout.md)
- [Tickets T0.21](../../docs/tickets/T0.21/TICKET.md) and [T0.25](../../docs/tickets/T0.25/TICKET.md)
- [Helm](../helm/README.md) and [Terraform](../terraform/README.md), the other ways to install

<p align="center"><sub>Part of <a href="../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
