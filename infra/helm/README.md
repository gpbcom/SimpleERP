<p align="center">
  <h1 align="center">⛵ infra/helm</h1>
</p>

<p align="center">
  <img alt="Helm" src="https://img.shields.io/badge/charts-Helm%203-0F1689?logo=helm&logoColor=white">
  <img alt="Kubernetes" src="https://img.shields.io/badge/runs%20on-Kubernetes-326CE5?logo=kubernetes&logoColor=white">
  <img alt="Licence AGPL-3.0" src="https://img.shields.io/badge/licence-AGPL--3.0-663399">
</p>

<p align="center">
  <b>infra/helm</b> is the <b>Helm umbrella chart</b> of SimpleERP: <b>one chart per image</b> and one command to install
  them on <b>any Kubernetes</b>. It uses the same images as Compose, so a cluster runs what a laptop runs.
</p>

> [!NOTE]
> **Status:** the umbrella chart and the charts of the `platform` service and the back office exist (`T0.19`). Each
> new service adds its own chart in its own ticket, and the full stack, the gateway and the operators come in phase P2.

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

The chart `simpleerp` ([`Chart.yaml`](Chart.yaml)) has no template of its own. It depends on the sub-charts of
[`charts/`](charts), which sit unpacked there, so `helm lint` and `helm template` work without
`helm dependency build`. It is the Helm side of [`infra/`](../README.md).

| Delivers | Specification |
| --- | --- |
| Compose and Helm from the same images | [REQ-T09-02](../../docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-02-compose-and-helm.md) |
| Fully CNCF, on any Kubernetes | [REQ-T09-01](../../docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-01-fully-cncf.md) |

## 💼 Business logic

- **Any Kubernetes.** An IT provider or a company with a cluster, self-managed or European managed, installs
  SimpleERP the standard way ([D421](../../docs/specs/06-decisions/technical/d421-infrastructure-cncf.md)).
- **No secret in values.** The values hold none, so they can be committed and reviewed.
- **The same images as everywhere.** A version is a commit SHA, and the chart installs exactly that one.
- **Services private to the cluster.** Each Service is a `ClusterIP`, to be exposed through the gateway of the
  design ([D421](../../docs/specs/06-decisions/technical/d421-infrastructure-cncf.md)).

## ⚙️ How it works

```mermaid
flowchart TB
    umbrella[simpleerp umbrella chart] --> platform[charts/platform]
    umbrella --> backoffice[charts/backoffice]
    values[global.image prefix, tag, pullPolicy] --> platform
    values --> backoffice
    platform --> dep1[Deployment + Service ClusterIP :8000]
    backoffice --> dep2[Deployment + Service ClusterIP :8080]
    dep2 -->|ERP_PLATFORM_URL| dep1
```

1. **The umbrella.** [`Chart.yaml`](Chart.yaml) lists `platform` and `backoffice`, each behind a `condition`
   (`platform.enabled`, `backoffice.enabled`) set in [`values.yaml`](values.yaml).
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

The images are built and published by [`images.yml`](../../.github/workflows/images.yml) under `global.image.prefix`
and tagged with the commit SHA.

**Not built yet:** PostgreSQL, Milvus and the other services, the gateway, operators and Ingress, backups, GitOps and
upgrades (REQ-T09-04 to REQ-T09-06, phase P2).

## 🕸️ Code graph

![graphify graph of infra/helm](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the files of this folder: each node is a
key of a YAML file, each colour a community of keys that work together, and a dashed edge a link graphify inferred
rather than read. Its most connected nodes are `dependencies` of the umbrella and the `image` keys of the values
files, then `service`. Its communities are the two `values.yaml` of the sub-charts, the `Chart.yaml` files and the
shared `global.image` block. The [graph report](.graphify/GRAPH_REPORT.md) lists them all.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder infra/helm
```

## 📁 Structure

```text
infra/helm/
├── Chart.yaml              # The umbrella chart and its two dependencies
├── values.yaml             # Global image settings and the enabled switches
├── .helmignore
├── templates/              # Empty: the umbrella renders nothing itself
└── charts/
    ├── platform/           # Chart.yaml, values.yaml, Deployment, Service, helpers
    └── backoffice/         # Chart.yaml, values.yaml, Deployment, Service, helpers
```

## 🚀 Usage

```bash
helm install simpleerp infra/helm --namespace simpleerp --create-namespace --set global.image.tag=<commit SHA>
```

## 🔧 Configuration

| Value | Default | Meaning |
| --- | --- | --- |
| `global.image.prefix` | `ghcr.io/gpbcom/simpleerp` | Registry path, followed by `-<image name>` |
| `global.image.tag` | empty | Commit SHA of the images, else the chart's `appVersion` |
| `global.image.pullPolicy` | `IfNotPresent` | Kubernetes image pull policy |
| `platform.enabled`, `backoffice.enabled` | `true` | Install each chart |
| `backoffice.platformUrl` | empty | Where the back office finds the platform, else the Service of the same release |

## ✅ Testing

```bash
bash .github/scripts/check_helm.sh infra/helm <tag> reports
```

## 📖 Related documentation

- [T9 Install, backups and updates](../../docs/specs/03-technical/t09-install-backups-and-updates/README.md)
- [D438, the repository layout](../../docs/specs/06-decisions/technical/d438-repository-layout.md) and its
  [design page](../../docs/technical/architecture/repository-layout.md)
- [Ticket T0.19](../../docs/tickets/T0.19/TICKET.md)
- [Compose](../compose/README.md) and [Terraform](../terraform/README.md), the other ways to install

<p align="center"><sub>Part of <a href="../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
