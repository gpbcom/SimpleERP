<p align="center">
  <h1 align="center">⛵ infra/helm</h1>
</p>

<p align="center">
  <img alt="Helm" src="https://img.shields.io/badge/charts-Helm%203-0F1689?logo=helm&logoColor=white">
  <img alt="Kubernetes" src="https://img.shields.io/badge/runs%20on-Kubernetes-326CE5?logo=kubernetes&logoColor=white">
  <img alt="PostgreSQL" src="https://img.shields.io/badge/database-PostgreSQL-4169E1?logo=postgresql&logoColor=white">
  <img alt="Licence AGPL-3.0" src="https://img.shields.io/badge/licence-AGPL--3.0-663399">
</p>

<p align="center">
  <b>infra/helm</b> is the <b>Helm umbrella chart</b> of SimpleERP: <b>one chart per image</b> and one command to install
  them on <b>any Kubernetes</b>. It uses the same images as Compose, so a cluster runs what a laptop runs. It also
  holds the chart of the closed <b>DevOps service</b>, off by default, with its own <b>PostgreSQL</b> server, and the
  chart of the <b>isolated cluster</b> where the DevOps agents run their jobs, apart from the umbrella.
</p>

> [!NOTE]
> **Status:** the umbrella chart and the charts of the `platform` service and the back office exist (`T0.19`). The
> chart of the closed DevOps service, [`charts/devops/`](charts/devops), is in the umbrella, disabled by default. It
> renders its own PostgreSQL server on a lasting volume, or uses another server (`T1.52`,
> [D593](../../docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md)). With `T1.53`, the service
> keeps every record in that database, created with the locale `C.UTF-8`, and no file. Each new service adds its own chart in its own ticket, and the
> full stack, the gateway and the operators come in phase P2. The runners' chart [`runners/`](runners/README.md) exists
> (`T1.01`), and it is not part of the umbrella. Its cluster's own resources come with `T9` in P2.

## 📑 Table of contents

- [🔭 Overview](#-overview)
- [💼 Business logic](#-business-logic)
- [⚙️ How it works](#️-how-it-works)
- [🕸️ Code graph](#️-code-graph)
- [📁 Structure](#-structure)
- [🚀 Usage](#-usage)
- [🔧 Configuration](#-configuration)
- [✅ Testing](#-testing)
- [📖 Related documentation](#-related-documentation)

## 🔭 Overview

The chart `simpleerp` ([`Chart.yaml`](Chart.yaml)) has no template of its own. It depends on the sub-charts of
[`charts/`](charts), which sit unpacked there, so `helm lint` and `helm template` work without
`helm dependency build`. It is the Helm side of [`infra/`](../README.md).

The sub-chart [`devops`](charts/devops) installs the closed DevOps service. It is off by default
(`devops.enabled: false`) and is never installed with a customer's SimpleERP: it belongs to the isolated cluster of the
DevOps agents. Its pod has no Kubernetes API right: its ServiceAccount does not mount a token, and the chart creates no
RBAC object for it. Its NetworkPolicy admits traffic only from the runners' namespace and lets it reach only DNS and its
PostgreSQL server, so it never touches the live namespace. The service mounts no volume: its data are in the database.

The same sub-chart renders that PostgreSQL server, a StatefulSet on a lasting volume, unless `devops.database.host` names
another server. The database is the only place where the service keeps data
([D593](../../docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md)). It is created with the
built-in locale `C.UTF-8` through `POSTGRES_INITDB_ARGS`.

The chart [`runners/`](runners/README.md) is a second, separate chart. It is installed in the namespace `arc-runners` of
the isolated cluster, never with the umbrella: [`.helmignore`](.helmignore) lists `runners/`, so the umbrella package
leaves it out. It holds the default deny of its namespace, the egress proxy that is the only way out of a runner, and
the helm tests that prove those limits hold.

| Delivers | Specification |
| --- | --- |
| Compose and Helm from the same images | [REQ-T09-02](../../docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-02-compose-and-helm.md) |
| Fully CNCF, on any Kubernetes | [REQ-T09-01](../../docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-01-fully-cncf.md) |
| Data in PostgreSQL, never in files | [D593](../../docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md), on [D409](../../docs/specs/06-decisions/technical/d409-storage-choices.md) |
| Runners in a separate, isolated cluster | [D442](../../docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md) |
| Read-only access, never the live namespace | [REQ-T09-07](../../docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md), [BR-F25-04](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md) |

## 💼 Business logic

- **Any Kubernetes.** An IT provider or a company with a cluster, self-managed or European managed, installs
  SimpleERP the standard way ([D421](../../docs/specs/06-decisions/technical/d421-infrastructure-cncf.md)).
- **No secret in values.** The values hold none, so they can be committed and reviewed. The passwords live in a
  Kubernetes Secret that the operator creates, and the chart only names it.
- **Three database users, for three jobs.** The owner applies the migrations, so it alone changes the schema. The
  restricted service user does the service's work, with no superuser, role or database creation right and no bypass of
  row security. The loader user loads the hosted companies' source data, which the service only reads. The two
  limited users can only connect until `T1.53` creates the tables and their rights. On the chart's own server the owner
  is the superuser, so its password is the one to protect most
  ([D593](../../docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md)).
- **Only the database keeps data.** The database's volume outlives the pod and the release, so a reinstall or an
  upgrade does not lose the records, and the chart mounts no other volume for the service
  ([D593](../../docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md)).
- **The same images as everywhere.** A version is a commit SHA, and the chart installs exactly that one. The database
  image is the one of Compose, pinned by digest ([D409](../../docs/specs/06-decisions/technical/d409-storage-choices.md)).
- **Services private to the cluster.** Each Service is a `ClusterIP`, to be exposed through the gateway of the
  design ([D421](../../docs/specs/06-decisions/technical/d421-infrastructure-cncf.md)).
- **Agent-written code stays away from production.** The runners of the DevOps agents live in their own cluster, with
  no route to the production one ([D442](../../docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md)).
  The chart keeps them apart by its own namespace, its own default deny and its own egress proxy.
- **Operated as code.** The DevOps practice keeps every cluster change in reviewed files, applied by the pipeline
  ([D420](../../docs/specs/06-decisions/technical/d420-devops-practice.md)).

## ⚙️ How it works

```mermaid
flowchart TB
    umbrella[simpleerp umbrella chart] --> platform[charts/platform]
    umbrella --> backoffice[charts/backoffice]
    umbrella -.->|devops.enabled, false by default| devops[charts/devops]
    values[global.image prefix, tag, pullPolicy] --> platform
    values --> backoffice
    values --> devops
    platform --> dep1[Deployment + Service ClusterIP :8000]
    backoffice --> dep2[Deployment + Service ClusterIP :8080]
    dep2 -->|ERP_PLATFORM_URL| dep1
    devops --> dep3[Deployment + Service ClusterIP :8000, no API token]
    runners[runners namespace] -->|NetworkPolicy: only port 8000| dep3
    dep3 -->|NetworkPolicy: DNS and database port only| dns[kube-dns]
    dep3 -->|NetworkPolicy: database port| db[(PostgreSQL StatefulSet :5432, lasting volume)]
    dbpol[database NetworkPolicy: ingress from devops pods only, no egress] -.-> db
    secret[Secret devops-database, made by the operator] -.->|owner and service passwords| dep3
    secret -.->|owner, service and loader passwords| db
    runners2[runners chart, own cluster] -.->|not in the umbrella| umbrella
```

1. **The umbrella.** [`Chart.yaml`](Chart.yaml) lists `platform`, `backoffice` and `devops`, each behind a `condition`
   (`platform.enabled`, `backoffice.enabled`, `devops.enabled`) set in [`values.yaml`](values.yaml). `devops` is
   disabled there.
2. **One shared image setting.** `global.image` (prefix, tag, pull policy) reaches every sub-chart. An empty tag falls
   back to the chart's `appVersion`.
3. **One Deployment per image.** [`platform/templates/deployment.yaml`](charts/platform/templates/deployment.yaml)
   renders the pod with liveness and readiness probes on `/v1/health`, and its optional env, resources, security
   contexts and scheduling rules from [`platform/values.yaml`](charts/platform/values.yaml).
4. **One Service per image.** [`service.yaml`](charts/platform/templates/service.yaml) exposes it inside the cluster.
5. **Shared names and labels.** [`_helpers.tpl`](charts/platform/templates/_helpers.tpl) builds the full name, the
   labels and the image reference. The back-office chart has its own
   [Deployment](charts/backoffice/templates/deployment.yaml), [Service](charts/backoffice/templates/service.yaml) and
   [helpers](charts/backoffice/templates/_helpers.tpl).
6. **The back office finds the platform.** Its image proxies `/v1/` to `ERP_PLATFORM_URL`. The chart sets it to
   `http://<release>-platform.<namespace>.svc.<clusterDomain>:<platformPort>`, fully qualified because nginx resolves
   it without the pod's search domains. `backoffice.platformUrl` overrides it, and an `ERP_PLATFORM_URL` in `env` wins
   over both.
7. **The DevOps service is isolated in the pod.** [`serviceaccount.yaml`](charts/devops/templates/serviceaccount.yaml)
   sets `automountServiceAccountToken: false`, and no Role or RoleBinding is rendered, so the pod has no Kubernetes API
   right. [`deployment.yaml`](charts/devops/templates/deployment.yaml) mounts no volume, since the records are in the
   database. The [`networkpolicy.yaml`](charts/devops/templates/networkpolicy.yaml) admits ingress on the container port only from
   the namespace `networkPolicy.runnersNamespace`. Its egress goes to DNS on port 53, and to the database on its port
   only: the chart's own server, or the `database.peers` when `database.host` is set.
8. **The database is a StatefulSet.** [`database-statefulset.yaml`](charts/devops/templates/database-statefulset.yaml)
   runs one PostgreSQL pod, from the image of Compose pinned by digest, with a `data` claim mounted at
   `/var/lib/postgresql`. Its `persistentVolumeClaimRetentionPolicy` is `Retain`, so deleting the release or scaling to
   zero keeps the volume. The pod has no API token, and its probes run `pg_isready` on the port.
9. **The first start creates the users.** [`database-configmap.yaml`](charts/devops/templates/database-configmap.yaml)
   carries [`create-users.sh`](charts/devops/files/create-users.sh), the script the
   [`devops` profile of Compose](../compose/README.md) runs too, mounted in `/docker-entrypoint-initdb.d`. The image runs it only when the data volume is
   empty. It creates the service and loader roles with no superuser, role or database creation right, and grants them
   `CONNECT` on the database. The owner is the image's own superuser, set by `POSTGRES_USER`.
10. **The service gets its names and two passwords.** [`_helpers.tpl`](charts/devops/templates/_helpers.tpl) defines
    `devops.databaseEnv`, and the [Deployment](charts/devops/templates/deployment.yaml) sets only the `ERP__DATABASE__HOST`
    and `ERP__DATABASE__NAME` variables from it. The port and the three user names are not in the chart's environment: they
    come from the `devops` entry of [`databases.yaml`](../../backend/shared/common-storage-lib/conf/databases.yaml) of the
    common storage library, which the image copies. The variables hold no password. The [Deployment](charts/devops/templates/deployment.yaml) mounts the Secret's
    `owner-password` and `service-password` under `/run/secrets/database`. The loader's password is never mounted in
    the service's pod.
11. **The database's Service and its network policy.** [`database-service.yaml`](charts/devops/templates/database-service.yaml)
    is a `ClusterIP` on the database port, selecting the database pods only. The
    [`database-networkpolicy.yaml`](charts/devops/templates/database-networkpolicy.yaml) admits ingress on that port
    from the DevOps service pods only, and denies all egress from the database pods.
12. **The runners have their own chart.** [`runners/`](runners/README.md) is installed in its own cluster. Its
    [default deny](runners/templates/networkpolicy-default-deny.yaml) blocks all traffic, its
    [runner egress policy](runners/templates/networkpolicy-runner-egress.yaml) lets the runners reach only the egress
    proxy, and the [egress proxy](runners/templates/egress-proxy-deployment.yaml) forwards only the allowed hosts. The
    Actions Runner Controller values are in [`controller.yaml`](runners/values/controller.yaml) and
    [`runner-scale-set.yaml`](runners/values/runner-scale-set.yaml).

The images are built and published by [`images.yml`](../../.github/workflows/images.yml) under `global.image.prefix`
and tagged with the commit SHA.

**Not built yet:** the platform's PostgreSQL, the operators (`T2.08`), backups, Milvus and the other services, the
gateway, Ingress, GitOps and upgrades (REQ-T09-04 to REQ-T09-06, phase P2). The database is there for the DevOps service
only, and the service keeps all its data in it (`T1.53`). The cluster resources of the runners come with `T9` in P2.

## 🕸️ Code graph

![graphify graph of infra/helm](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the files of this folder: each node is a
key of a YAML file, each colour a community of keys that work together, and a dashed edge a link graphify inferred
rather than read. Its most connected node is `database`, the key group of the DevOps database with 12 edges, then
`egressProxy` of the runners, `podSecurityContext`, `containers` and `securityContext`. Its 16 communities, 15 of them shown, are the
`values.yaml` files of the sub-charts, the database keys, the egress proxy of the runners, the containers and security
contexts, the ARC scale set, the `Chart.yaml` files and the flags. The [graph report](.graphify/GRAPH_REPORT.md) lists them all.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder infra/helm
```

## 📁 Structure

```text
infra/helm/
├── Chart.yaml              # The umbrella chart and its three dependencies
├── values.yaml             # Global image settings and the enabled switches
├── .helmignore             # Keeps runners/ out of the umbrella package
├── templates/              # Empty: the umbrella renders nothing itself
├── charts/
│   ├── platform/           # Chart.yaml, values.yaml, Deployment, Service, helpers
│   ├── backoffice/         # Chart.yaml, values.yaml, Deployment, Service, helpers
│   └── devops/             # The closed DevOps service and its PostgreSQL server
│       ├── values.yaml     # Every value the templates read, with its default
│       ├── files/          # create-users.sh, shared with the devops profile of Compose
│       └── templates/
│           ├── deployment.yaml              # The service
│           ├── service.yaml                 # The service's ClusterIP Service
│           ├── serviceaccount.yaml          # No API token
│           ├── networkpolicy.yaml           # Ingress from the runners, egress to DNS and the database
│           ├── database-statefulset.yaml    # The PostgreSQL server on a lasting volume
│           ├── database-service.yaml        # Its ClusterIP Service
│           ├── database-configmap.yaml      # create-users.sh, run on the first start
│           ├── database-networkpolicy.yaml  # Ingress from the service only, no egress
│           └── _helpers.tpl                 # Names, labels, image and the database variables
└── runners/                # The isolated cluster's chart, apart from the umbrella
    ├── README.md           # Its own README
    ├── Chart.yaml          # The runners chart
    ├── values.yaml         # Its defaults
    ├── values/             # The ARC controller and runner scale set values
    └── templates/          # Network policies, egress proxy, helm tests
```

## 🚀 Usage

Install the umbrella on a cluster as before:

```bash
helm install simpleerp infra/helm --namespace simpleerp --create-namespace --set global.image.tag=<commit SHA>
```

To run the DevOps service with its database, create the Secret before the install. The chart never renders it, so the
passwords are never in a values file. Generate the three passwords in a private folder outside the checkout, load them,
then delete the files. The platform and the back office are switched off, since the closed service is installed apart:

```bash
umask 077 && cd "$(mktemp -d)"
openssl rand -base64 32 > owner-password
openssl rand -base64 32 > service-password
openssl rand -base64 32 > loader-password
kubectl create secret generic devops-database --namespace <devops namespace> \
  --from-file=owner-password=owner-password \
  --from-file=service-password=service-password \
  --from-file=loader-password=loader-password
rm owner-password service-password loader-password
cd <checkout>
helm install simpleerp infra/helm --namespace <devops namespace> --set global.image.tag=<commit SHA> \
  --set devops.enabled=true --set platform.enabled=false --set backoffice.enabled=false
```

To use another PostgreSQL server instead, set `devops.database.host` and list where it is in `devops.database.peers`,
as `NetworkPolicyPeer` items. The chart then renders no database of its own, and the install fails if the peers are
empty, since the network policy would then allow no address. Its operator creates the database and the three users
there, with the rights that [`create-users.sh`](charts/devops/files/create-users.sh) gives, and the Secret keeps the
same entries.

Two limits follow from the design:

- **The users are created on the first start only.** The script runs when the volume is empty. Changing the Secret
  later does not change the passwords in the database: change them there, then in the Secret.
- **Deleting the release keeps the volume claim.** The `data` claim is retained, so a new install on the same claim
  finds the data, and it must be deleted by hand when the data is no longer wanted.
- **The locale is set once.** The database takes its locale `C.UTF-8` when its volume is created, so a database created
  before this change must be created again: its volume is deleted, and its records are not carried over.

The runners' chart is installed on its own cluster, with its own release and namespace, as its
[README](runners/README.md) describes.

## 🔧 Configuration

| Value | Default | Meaning |
| --- | --- | --- |
| `global.image.prefix` | `ghcr.io/gpbcom/simpleerp` | Registry path, followed by `-<image name>` |
| `global.image.tag` | empty | Commit SHA of the images, else the chart's `appVersion` |
| `global.image.pullPolicy` | `IfNotPresent` | Kubernetes image pull policy |
| `platform.enabled`, `backoffice.enabled` | `true` | Install each chart |
| `devops.enabled` | `false` | Install the closed DevOps service. Never set it on a customer's SimpleERP |
| `backoffice.platformUrl` | empty | Where the back office finds the platform, else the Service of the same release |
| `devops.networkPolicy.runnersNamespace` | `runners` | The only namespace allowed to reach the DevOps service |
| `devops.database.host` | empty | Address of another PostgreSQL server. Empty makes the chart run its own |
| `devops.database.peers` | `[]` | `NetworkPolicyPeer` items of that other server. Required when `host` is set |
| `devops.database.port` | `5432` | Port of the PostgreSQL server |
| `devops.database.name` | `devops` | Name of the database |
| `devops.database.users.owner` | `devops-owner` | User that applies the migrations |
| `devops.database.users.service` | `devops-service` | Restricted user the service works with |
| `devops.database.users.loader` | `devops-loader` | User that loads the hosted companies' source data |
| `devops.database.secretName` | `devops-database` | Existing Secret with the entries `owner-password`, `service-password` and `loader-password`. Never rendered |
| `devops.database.image` | `postgres:18-alpine@sha256:0115267a...ee247e71` | Image of the chart's own server, the one of Compose, pinned by digest |
| `devops.database.storage.size` | `10Gi` | Size of the volume holding the data |
| `devops.database.storage.className` | empty | Storage class of the volume. Empty uses the cluster's default class |
| `devops.database.resources` | `{}` | CPU and memory requests and limits of the database pod |
| `devops.database.podSecurityContext` | non-root, UID and GID `70`, `RuntimeDefault` seccomp | Pod security context of the database pod |
| `devops.database.securityContext` | no privilege escalation, all capabilities dropped | Container security context of the database |

## ✅ Testing

```bash
bash .github/scripts/check_helm.sh infra/helm <tag> reports
```

The DevOps chart is tested by [`tests/infra/helm/devops/`](../../tests/infra/helm/devops): `test_devops_chart.py`
renders it and checks its resources, its service account, its volumes and the service's network policy, and
`test_devops_values.py` checks that `values.yaml` writes out every value the templates read, with no secret in it. Its
folder `database/` checks the database: the server and its volume, what the service is given, the network policies, and
the users, which it creates in the real PostgreSQL image. Run them with:

```bash
uv run pytest tests/infra/helm/devops -n 2
```

The runners' chart carries its own helm tests in [`runners/templates/tests/`](runners/templates/tests), which check
that a runner is refused any host but GitHub and the AI gateway, and that GitHub is reachable through the proxy.

## 📖 Related documentation

- [T9 Install, backups and updates](../../docs/specs/03-technical/t09-install-backups-and-updates/README.md)
- [D593, data in PostgreSQL](../../docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md) and
  [D409, storage choices](../../docs/specs/06-decisions/technical/d409-storage-choices.md)
- [D438, the repository layout](../../docs/specs/06-decisions/technical/d438-repository-layout.md) and its
  [design page](../../docs/technical/architecture/repository-layout.md)
- [D442, the runners in an isolated cluster](../../docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md)
- [Ticket T0.19](../../docs/tickets/T0.19/TICKET.md), [Ticket T1.01](../../docs/tickets/T1.01/TICKET.md) and [Ticket T1.52](../../docs/tickets/T1.52/TICKET.md)
- [Compose](../compose/README.md) and [Terraform](../terraform/README.md), the other ways to install

<p align="center"><sub>Part of <a href="../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
