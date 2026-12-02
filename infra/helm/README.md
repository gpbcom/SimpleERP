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
  them on <b>any Kubernetes</b>. It uses the same images as Compose, so a cluster runs what a laptop runs. It also
  holds the chart of the closed <b>DevOps service</b>, off by default, and the chart of the <b>isolated cluster</b> where
  the DevOps agents run their jobs, apart from the umbrella.
</p>

> [!NOTE]
> **Status:** the umbrella chart and the charts of the `platform` service and the back office exist (`T0.19`). The
> chart of the closed DevOps service, [`charts/devops/`](charts/devops), is in the umbrella, disabled by default. Each
> new service adds its own chart in its own ticket, and the full stack, the gateway and the operators come in phase P2.
> The runners' chart [`runners/`](runners/README.md) exists (`T1.01`), and it is not part of the umbrella. Its cluster's
> own resources come with `T9` in P2.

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
RBAC object for it. It mounts the masked export of the source read-only, and its NetworkPolicy admits traffic only from
the runners' namespace and lets it reach only DNS, so it never touches the live namespace.

The chart [`runners/`](runners/README.md) is a second, separate chart. It is installed in the namespace `arc-runners` of
the isolated cluster, never with the umbrella: [`.helmignore`](.helmignore) lists `runners/`, so the umbrella package
leaves it out. It holds the default deny of its namespace, the egress proxy that is the only way out of a runner, and
the helm tests that prove those limits hold.

| Delivers | Specification |
| --- | --- |
| Compose and Helm from the same images | [REQ-T09-02](../../docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-02-compose-and-helm.md) |
| Fully CNCF, on any Kubernetes | [REQ-T09-01](../../docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-01-fully-cncf.md) |
| Runners in a separate, isolated cluster | [D442](../../docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md) |
| Read-only access, never the live namespace | [REQ-T09-07](../../docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md), [BR-F25-04](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md) |

## 💼 Business logic

- **Any Kubernetes.** An IT provider or a company with a cluster, self-managed or European managed, installs
  SimpleERP the standard way ([D421](../../docs/specs/06-decisions/technical/d421-infrastructure-cncf.md)).
- **No secret in values.** The values hold none, so they can be committed and reviewed.
- **The same images as everywhere.** A version is a commit SHA, and the chart installs exactly that one.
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
    devops --> dep3[Deployment + Service ClusterIP :8000, read-only source, no API token]
    runners[runners namespace] -->|NetworkPolicy: only port 8000| dep3
    dep3 -->|NetworkPolicy: DNS only| dns[kube-dns]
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
   right. [`deployment.yaml`](charts/devops/templates/deployment.yaml) mounts the source PVC named by `source.claimName`
   read-only at `/var/lib/simpleerp/source`, and an emptyDir for its copies. The
   [`networkpolicy.yaml`](charts/devops/templates/networkpolicy.yaml) admits ingress on the container port only from
   the namespace `networkPolicy.runnersNamespace`, and allows egress on port 53 only, for DNS.
8. **The runners have their own chart.** [`runners/`](runners/README.md) is installed in its own cluster. Its
   [default deny](runners/templates/networkpolicy-default-deny.yaml) blocks all traffic, its
   [runner egress policy](runners/templates/networkpolicy-runner-egress.yaml) lets the runners reach only the egress
   proxy, and the [egress proxy](runners/templates/egress-proxy-deployment.yaml) forwards only the allowed hosts. The
   Actions Runner Controller values are in [`controller.yaml`](runners/values/controller.yaml) and
   [`runner-scale-set.yaml`](runners/values/runner-scale-set.yaml).

The images are built and published by [`images.yml`](../../.github/workflows/images.yml) under `global.image.prefix`
and tagged with the commit SHA.

**Not built yet:** PostgreSQL, Milvus and the other services, the gateway, operators and Ingress, backups, GitOps and
upgrades (REQ-T09-04 to REQ-T09-06, phase P2). The cluster resources of the runners come with `T9` in P2.

## 🕸️ Code graph

![graphify graph of infra/helm](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the files of this folder: each node is a
key of a YAML file, each colour a community of keys that work together, and a dashed edge a link graphify inferred
rather than read. Its most connected nodes are `egressProxy` of the runners, `containers`, `securityContext`, `dependencies` of the
umbrella, and the `image` keys of the values files. Its communities are the three `values.yaml` of the umbrella
sub-charts, the egress proxy of the runners, the ARC scale set, the `Chart.yaml` files and the `dns` block. The
[graph report](.graphify/GRAPH_REPORT.md) lists them all.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder infra/helm
```

## 📁 Structure

```text
infra/helm/
├── Chart.yaml              # The umbrella chart and its two dependencies
├── values.yaml             # Global image settings and the enabled switches
├── .helmignore             # Keeps runners/ out of the umbrella package
├── templates/              # Empty: the umbrella renders nothing itself
├── charts/
│   ├── platform/           # Chart.yaml, values.yaml, Deployment, Service, helpers
│   ├── backoffice/         # Chart.yaml, values.yaml, Deployment, Service, helpers
│   └── devops/             # The closed DevOps service: Deployment, Service, NetworkPolicy, ServiceAccount
└── runners/                # The isolated cluster's chart, apart from the umbrella
    ├── README.md           # Its own README
    ├── Chart.yaml          # The runners chart
    ├── values.yaml         # Its defaults
    ├── values/             # The ARC controller and runner scale set values
    └── templates/          # Network policies, egress proxy, helm tests
```

## 🚀 Usage

```bash
helm install simpleerp infra/helm --namespace simpleerp --create-namespace --set global.image.tag=<commit SHA>
```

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
| `devops.source.claimName` | empty | Name of the PVC holding the masked export, mounted read-only. Empty mounts an emptyDir |
| `devops.networkPolicy.runnersNamespace` | `runners` | The only namespace allowed to reach the DevOps service |

## ✅ Testing

```bash
bash .github/scripts/check_helm.sh infra/helm <tag> reports
```

The runners' chart carries its own helm tests in [`runners/templates/tests/`](runners/templates/tests), which check
that a runner is refused any host but GitHub and the AI gateway, and that GitHub is reachable through the proxy.

## 📖 Related documentation

- [T9 Install, backups and updates](../../docs/specs/03-technical/t09-install-backups-and-updates/README.md)
- [D438, the repository layout](../../docs/specs/06-decisions/technical/d438-repository-layout.md) and its
  [design page](../../docs/technical/architecture/repository-layout.md)
- [D442, the runners in an isolated cluster](../../docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md)
- [Ticket T0.19](../../docs/tickets/T0.19/TICKET.md) and [Ticket T1.01](../../docs/tickets/T1.01/TICKET.md)
- [Compose](../compose/README.md) and [Terraform](../terraform/README.md), the other ways to install

<p align="center"><sub>Part of <a href="../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
