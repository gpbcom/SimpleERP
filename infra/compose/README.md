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
  <b>infra/compose</b> holds the <b>Docker Compose profiles</b> of SimpleERP: one for <b>one server</b> and one for a
  <b>laptop</b>, with an installer that first checks the machine. They run the <b>same images</b> as the Helm charts and
  as the end-to-end tests.
</p>

> [!NOTE]
> **Status:** the one-server profile (`T0.21`), the laptop overlay, the installer and the memory measure (`T0.25`) are
> built. They start PostgreSQL, the `platform` service and the back office. The rest of the stack and Milvus come in
> phase P2, and the 8 GB budget is proved only then.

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

This folder is the Compose side of [`infra/`](../README.md). It builds nothing: it pulls the images CI publishes, the
same ones as [`compose.e2e.yaml`](../../compose.e2e.yaml) and the [Helm charts](../helm/README.md).

| Delivers | Specification |
| --- | --- |
| Compose and Helm from the same images | [REQ-T09-02](../../docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-02-compose-and-helm.md) |
| The laptop profile, with an installer that checks the machine | [REQ-T09-03](../../docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-03-laptop-profile.md) |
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
- **No secret in git.** The PostgreSQL password is a Docker secret read from an ignored file.

## ⚙️ How it works

```mermaid
flowchart LR
    install[install.sh] --> check[check-machine.sh]
    check -->|fits| up[docker compose up -d --wait]
    check -->|too small| stop[exit 1]
    up --> pg[(postgres)]
    pg -->|healthy| platform[platform :8000]
    platform -->|healthy| back[backoffice :8080]
    env[laptop-profile.env] -.-> check
    overlay[compose.laptop.yaml] -.-> up
```

1. **Check the machine.** [`install.sh`](install.sh) runs [`check-machine.sh`](check-machine.sh), which reads memory,
   cores and the Docker data folder from `docker info`, and free disk from `df`. It compares them with the minimums of
   [`laptop-profile.env`](laptop-profile.env).
2. **Start the stack.** `install.sh` runs `docker compose` with [`compose.yaml`](compose.yaml) and
   [`compose.laptop.yaml`](compose.laptop.yaml). With `--ai on` it adds the profile `ai`.
3. **PostgreSQL first.** It reads its password from the Docker secret `postgres_password` and keeps its data in the
   `postgres-data` volume. Its healthcheck is `pg_isready`.
4. **Then the platform.** It starts once PostgreSQL is healthy. Its healthcheck calls `/v1/health`.
5. **Then the back office.** It starts once the platform is healthy, and proxies `/v1/` to it.
6. **The laptop overlay.** It replaces the published ports with loopback-only ones (`!override`). It sets no image, no
   build and no limit.
7. **Measure.** [`measure-memory.sh`](measure-memory.sh) starts the laptop profile with the AI off, waits, reads
   `docker stats`, prints the total and stops the stack.

**Not built yet:** no service carries the `ai` profile, so `--ai on` starts the same stack as `--ai off` until Milvus
is added in phase P2. The memory budget of D408 is not proved by the script alone, since the whole stack is complete
only in phase P2.

## 🕸️ Code graph

![graphify graph of infra/compose](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the files of this folder: each node is a
key of a YAML file or a function of a script, each colour a community of keys that work together, and a dashed edge a
link graphify inferred rather than read. Its most connected nodes are `postgres` (7 edges), `platform`, `backoffice`
and their `healthcheck` keys (6 each). Its communities are the three services, the secrets and volumes of
`compose.yaml`, and the two scripts, with one link between `install.sh` and `check-machine.sh`. The
[graph report](.graphify/GRAPH_REPORT.md) lists them all.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder infra/compose
```

## 📁 Structure

```text
infra/compose/
├── compose.yaml            # One-server profile: PostgreSQL 18, platform, back office
├── compose.laptop.yaml     # Overlay: ports bound to 127.0.0.1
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
ERP_IMAGE_TAG=<commit sha> docker compose -f infra/compose/compose.yaml up -d --wait
```

Compose refuses to start without `ERP_IMAGE_TAG`.

### Laptop

```bash
infra/compose/install.sh [--ai on|off]
```

Or by hand, with the overlay:

```bash
ERP_IMAGE_TAG=<commit sha> docker compose -f infra/compose/compose.yaml -f infra/compose/compose.laptop.yaml up -d --wait
```

Exit codes of `install.sh`:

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
| `ERP_IMAGE_TAG` | none, required | Commit SHA the images were published under |
| `ERP_IMAGE_PREFIX` | `ghcr.io/gpbcom/simpleerp` | Each image is `<prefix>-<name>:<tag>` |
| `ERP_PLATFORM_PORT` | `8000` | Published port of the platform service |
| `ERP_BACKOFFICE_PORT` | `8080` | Published port of the back office |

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
