<p align="center">
  <h1 align="center">🏗️ infra</h1>
</p>

<p align="center">
  <img alt="Docker Compose" src="https://img.shields.io/badge/one%20server-Docker%20Compose-2496ED?logo=docker&logoColor=white">
  <img alt="Helm" src="https://img.shields.io/badge/cluster-Helm-0F1689?logo=helm&logoColor=white">
  <img alt="Kubernetes" src="https://img.shields.io/badge/runs%20on-Kubernetes-326CE5?logo=kubernetes&logoColor=white">
  <img alt="Terraform" src="https://img.shields.io/badge/clouds-Terraform-844FBA?logo=terraform&logoColor=white">
  <img alt="Licence AGPL-3.0" src="https://img.shields.io/badge/licence-AGPL--3.0-663399">
</p>

<p align="center">
  <b>infra</b> holds how <b>SimpleERP is installed</b>: a <b>Compose</b> stack for a laptop or one server, a <b>Helm</b>
  chart for any <b>Kubernetes</b>, and <b>Terraform</b> for two European clouds. All three install the <b>same images</b>,
  so a company can start small and move up without changing what it runs.
</p>

> [!NOTE]
> **Status:** the Compose profiles, the laptop check and the Helm umbrella chart exist and install the `platform`
> service and the back office (`T0.21`, `T0.25`, `T0.19`). The umbrella also lists the closed DevOps service, off by
> default and never installed with a customer's SimpleERP. Its chart brings its own PostgreSQL server, for the DevOps
> service only (`T1.52`). The Terraform modules are interfaces with no resource yet
> (`T0.08`). The runners' cluster has its Terraform roots and its Helm chart (`T1.01`), with no cluster resource yet.
> The full stack, backups, upgrades and the working Terraform deployment come in phase P2, epic
> [E2.9](../docs/specs/00-vision/roadmap/phases/README.md).

## 📑 Table of contents

- [🔭 Overview](#-overview)
- [💼 Business logic](#-business-logic)
- [⚙️ How it works](#️-how-it-works)
- [🕸️ Code graph](#️-code-graph)
- [📁 Structure](#-structure)
- [🚀 Usage](#-usage)
- [📖 Related documentation](#-related-documentation)

## 🔭 Overview

`infra/` is a container. It has no code of its own, and each of its three folders is a way to install the same
product. It sits beside `backend/` and `frontend/` in the layout of
[D438](../docs/specs/06-decisions/technical/d438-repository-layout.md) and imports nothing from them: it only runs the
images they build.

| Folder | Installs with | For | README |
| --- | --- | --- | --- |
| `compose/` | Docker Compose | A laptop, or one company on one server | [infra/compose](compose/README.md) |
| `helm/` | Helm | Any Kubernetes, self-managed or managed | [infra/helm](helm/README.md) |
| `terraform/` | Terraform | An empty OVHcloud or Scaleway account | [infra/terraform](terraform/README.md) |

The runners' cluster is the one exception to "install SimpleERP": it runs the DevOps agents' GitHub Actions jobs, apart
from the production cluster. Its Terraform roots are in [`terraform/runners/`](terraform/README.md) and its Helm chart in
[`helm/runners/`](helm/runners/README.md), so it is installed beside the three ways above and never with the umbrella.

| Delivers | Specification |
| --- | --- |
| Runners in a separate, isolated European cluster | [D442](../docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md) |
| Read-only access, never the live namespace | [REQ-T09-07](../docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md) |
| Compose and Helm from the same images | [REQ-T09-02](../docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-02-compose-and-helm.md) |
| The laptop profile within 8 GB | [REQ-T09-03](../docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-03-laptop-profile.md) |
| A Terraform project for OVHcloud and Scaleway | [REQ-T09-08](../docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-08-terraform-ovhcloud-scaleway.md) |
| Fully CNCF, on self-managed and European managed Kubernetes | [REQ-T09-01](../docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-01-fully-cncf.md) |

## 💼 Business logic

- **Self-hosting for everyone.** A company with no IT staff installs on a laptop or one server with one command. An
  IT provider or a larger company installs on a cluster ([D1](../docs/specs/06-decisions/foundations/d01-runs-for-a-company-or-a-provider.md)).
- **No lock-in.** The stack is fully CNCF and works on self-managed Kubernetes as well as on managed European clouds
  ([D421](../docs/specs/06-decisions/technical/d421-infrastructure-cncf.md), [REQ-T09-01](../docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-01-fully-cncf.md)).
- **Sovereignty.** The Terraform project targets OVHcloud and Scaleway, two European clouds, so data can stay under
  European law ([REQ-T09-08](../docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-08-terraform-ovhcloud-scaleway.md),
  [D375](../docs/specs/06-decisions/vision/d375-managed-hosting-eu-only.md)). The runners' cluster is European too.
- **Agent code runs apart.** The DevOps agents' jobs run on a cluster with no route to production, so code the agents
  write never touches the production data ([D442](../docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md)).
- **One product, three doors.** What runs on a laptop is what runs on a cluster, so a test on one proves the other.
- **A modest machine.** The laptop profile must fit in 8 GB of memory, with the AI optional
  ([D408](../docs/specs/06-decisions/technical/d408-performance-and-profiles.md),
  [D22](../docs/specs/06-decisions/foundations/d22-no-graphics-card-needed.md)).

## ⚙️ How it works

```mermaid
flowchart LR
    ci[CI: images workflow] --> img[(Images by commit SHA)]
    img --> compose[compose/: one server, laptop]
    img --> helm[helm/: umbrella chart]
    helm -.->|devops.enabled, false by default| devops[closed DevOps service, isolated cluster only]
    tf[terraform/: network, cluster, registry, DNS] --> helm
    compose --> run[SimpleERP running]
    helm --> run
    tfr[terraform/runners: runners cluster roots] --> runners[helm/runners: runners chart]
    runners --> agents[DevOps agents' runners, isolated cluster]
```

1. **CI publishes the images.** [`images.yml`](../.github/workflows/images.yml) builds one image per service and front
   end and tags it with the commit SHA.
2. **Compose installs on one machine.** [`compose.yaml`](compose/compose.yaml) is the one Compose file, and a profile
   picks what runs. `server` starts PostgreSQL, the platform service and the back office. `laptop` starts the same on the
   loopback address. `devops` starts the closed DevOps service, with its console and its database.
3. **Helm installs on a cluster.** The [umbrella chart](helm/Chart.yaml) pulls one chart per image, with the same prefix
   and tag as Compose. Its [`devops`](helm/charts/devops) chart is off by default: it is the closed DevOps service, which
   has no Kubernetes API right, and its NetworkPolicy lets it reach only DNS and its own PostgreSQL server, while only the
   runners' namespace reaches it. Its chart brings that PostgreSQL server, on a lasting volume, unless it is pointed at
   another server.
4. **Terraform prepares the cloud.** The [roots](terraform/README.md) call six modules for network, cluster, storage,
   registry, DNS and the Helm release. The last one is meant to install the chart, once phase P2 fills the modules.
5. **The same images are tested.** [`compose.e2e.yaml`](../compose.e2e.yaml) starts them for Playwright, so what is
   tested is what ships.
6. **The runners' cluster is set up apart.** The [Terraform roots](terraform/runners) of the runners cluster are separate
   from the production roots. Their [Helm chart](helm/runners/README.md) installs the Actions Runner Controller values,
   the default deny, and the egress proxy that is the only way out of a runner.

**Not built yet:** Milvus and the other services in the stacks (phase P2), backups, safe upgrades and GitOps
(REQ-T09-04 to REQ-T09-06), and the resources of the Terraform modules (T9, phase P2).

## 🕸️ Code graph

![graphify graph of infra](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the files of this folder: each node is a
key of a YAML file or a script, each colour a community of files that work together, and a dashed edge a link graphify
inferred rather than read. Its most connected nodes are `devops` of the Compose file, `database` of its Helm chart,
then the keys that every healthcheck of the Compose file has.
Its communities are the Helm `values.yaml` files, the Compose services, the charts, the runners' egress proxy and the
two scripts. The [graph report](.graphify/GRAPH_REPORT.md) lists them all.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder infra
```

## 📁 Structure

```text
infra/
├── compose/       # Docker Compose profiles, the laptop installer and its checks
├── helm/          # The umbrella chart, one chart per image, and the runners' chart
│   ├── charts/    # The sub-charts: platform, backoffice and the closed devops service
│   └── runners/   # The runners' cluster chart: network policies, egress proxy, tests
└── terraform/     # Cloud-neutral modules, provider modules, the two cloud roots
    └── runners/   # The runners' cluster roots, for OVHcloud and Scaleway
```

## 🚀 Usage

Pick the folder that fits where SimpleERP runs, and follow its README: [Compose](compose/README.md) for a machine,
[Helm](helm/README.md) for a cluster, [Terraform](terraform/README.md) for a cloud account.

## 📖 Related documentation

- [D438, the repository layout](../docs/specs/06-decisions/technical/d438-repository-layout.md) and its
  [design page](../docs/technical/architecture/repository-layout.md)
- [T9 Install, backups and updates](../docs/specs/03-technical/t09-install-backups-and-updates/README.md)
- [Infrastructure deployment](../docs/technical/infrastructure/infrastructure.md) and
  [deployment](../docs/technical/infrastructure/deployment.md)

<p align="center"><sub>Part of <a href="../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
