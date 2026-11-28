<p align="center">
  <h1 align="center">🌍 infra/terraform</h1>
</p>

<p align="center">
  <img alt="Terraform 1.17.2" src="https://img.shields.io/badge/terraform-1.17.2-844FBA?logo=terraform&logoColor=white">
  <img alt="OVHcloud" src="https://img.shields.io/badge/cloud-OVHcloud-123F6D">
  <img alt="Scaleway" src="https://img.shields.io/badge/cloud-Scaleway-4F0599?logo=scaleway&logoColor=white">
  <img alt="Tests: terraform test" src="https://img.shields.io/badge/tests-terraform%20test-844FBA">
  <img alt="Licence AGPL-3.0" src="https://img.shields.io/badge/licence-AGPL--3.0-663399">
</p>

<p align="center">
  <b>infra/terraform</b> is the <b>Terraform project</b> that will take SimpleERP from an <b>empty cloud account</b> to a
  running company on <b>OVHcloud</b> or <b>Scaleway</b>, two <b>European</b> clouds. Today it holds the <b>interfaces</b>
  of that project: six interface modules, two cloud modules, two roots and their tests.
</p>

> [!NOTE]
> **Status:** a skeleton (`T0.08`). The modules hold no resource yet, so `apply` creates nothing. The working
> deployment ([REQ-T09-08](../../docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-08-terraform-ovhcloud-scaleway.md))
> comes in phase P2, with ticket T9.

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

This is the cloud side of [`infra/`](../README.md). Where [Compose](../compose/README.md) and [Helm](../helm/README.md)
install SimpleERP on a machine or a cluster that exists, Terraform makes that cluster. Its layout is set by
[D438](../../docs/specs/06-decisions/technical/d438-repository-layout.md).

| Delivers | Specification |
| --- | --- |
| A Terraform project for OVHcloud and Scaleway | [REQ-T09-08](../../docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-08-terraform-ovhcloud-scaleway.md) |
| Fully CNCF, on managed European Kubernetes | [REQ-T09-01](../../docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-01-fully-cncf.md) |
| The infrastructure decision | [D421](../../docs/specs/06-decisions/technical/d421-infrastructure-cncf.md) |

## 💼 Business logic

- **Sovereign hosting.** An IT provider or a company can host on a European cloud, under European law, from an empty
  account to a running company ([REQ-T09-08](../../docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-08-terraform-ovhcloud-scaleway.md)).
- **Two clouds, one shape.** Both roots call the same six modules, so choosing a cloud does not change what is built
  ([D421](../../docs/specs/06-decisions/technical/d421-infrastructure-cncf.md)).
- **No credential in the code.** Each provider reads its own environment variables at apply time, so nothing secret
  reaches git.
- **The operator owns the state.** No backend is declared, and local state and variable files are ignored by git.

## ⚙️ How it works

```mermaid
flowchart TB
    subgraph roots[Roots]
        OVH[ovhcloud/]
        SCW[scaleway/]
    end
    OVH --> CO[modules/clouds/ovhcloud]
    SCW --> CS[modules/clouds/scaleway]
    CO -->|cloud: name, region| NET[modules/network]
    CS -->|cloud: name, region| NET
    NET -->|network| K8S[modules/kubernetes-cluster]
    K8S -->|cluster| HELM[modules/helm-release]
    CO --> STO[modules/storage]
    CO --> REG[modules/registry]
    CO --> DNS[modules/dns]
```

The scaleway root wires the same modules through its own cloud module.

1. **A root picks the cloud.** [`ovhcloud/main.tf`](ovhcloud/main.tf) and [`scaleway/main.tf`](scaleway/main.tf)
   differ only in the source of `module "cloud"` and in their provider, in `versions.tf`
   ([`ovh/ovh` 2.26.0](ovhcloud/versions.tf) and `scaleway/scaleway` 2.93.0). Both pin Terraform `1.17.2` and commit
   their `.terraform.lock.hcl`.
2. **The cloud module names the cloud.** [`modules/clouds/ovhcloud/main.tf`](modules/clouds/ovhcloud/main.tf) outputs
   `cloud`, an object of `name` and `region`. It has no provider block and no credential.
3. **The interface modules validate it.** Each module takes `cloud` and refuses a wrong cloud name before any
   resource exists.
4. **The network comes first.** [`network`](modules/network/main.tf) takes `cloud`, `name` and `cidr` and outputs
   `network`.
5. **The cluster follows.** [`kubernetes-cluster`](modules/kubernetes-cluster/main.tf) takes `network` and outputs
   `cluster`.
6. **The platform pieces.** [`storage`](modules/storage/main.tf), [`registry`](modules/registry/main.tf) and
   [`dns`](modules/dns/main.tf) take `cloud` and `name` (and `domain` for DNS).
7. **The release last.** [`helm-release`](modules/helm-release/main.tf) takes `cluster` and is meant to install the
   [umbrella chart](../helm/README.md).

| Module | Input | Output |
| --- | --- | --- |
| `network` | `cloud`, `name`, `cidr` | `network`: cloud, region, name and address range |
| `kubernetes-cluster` | `cloud`, `name`, `network` | `cluster` |
| `storage` | `cloud`, `name` | `storage` |
| `registry` | `cloud`, `name` | `registry` |
| `dns` | `cloud`, `name`, `domain` | `dns` |
| `helm-release` | `cloud`, `name`, `cluster` | `release` |

**Not built yet:** every resource (the network, the managed cluster, the buckets, the registry, the DNS zone and the
Helm release), under REQ-T09-08 in phase P2 (T9).

## 🕸️ Code graph

> No code graph: graphify reads the Terraform files of this folder but extracts no symbol from HCL, so its graph is empty. The modules and their links are drawn above, in Mermaid.

The [graph report](.graphify/GRAPH_REPORT.md) records the empty result. The command that draws it again is:

```bash
python3 .claude/scripts/docs/readmes.py graph --folder infra/terraform
```

## 📁 Structure

```text
infra/terraform/
├── .gitignore              # State, variable files and overrides stay out of git
├── ovhcloud/               # Root for OVHcloud: calls the cloud module, then the six modules
├── scaleway/               # Root for Scaleway, the same calls
└── modules/
    ├── clouds/
    │   ├── ovhcloud/       # Outputs the cloud (name, region)
    │   └── scaleway/
    ├── network/            # Interface modules, cloud-neutral
    ├── kubernetes-cluster/
    ├── storage/
    ├── registry/
    ├── dns/
    └── helm-release/
```

Each module folder has its `versions.tf`, `variables.tf`, `main.tf`, `outputs.tf` and a `tests/` folder of
`terraform test` files. The roots declare the same variables: `name`, `region`, `domain` and `network_cidr`.

## 🚀 Usage

Nothing is created yet, so there is nothing to apply. Once phase P2 fills the modules, a root is initialised and
applied with the operator's own backend and credentials:

```bash
terraform -chdir=infra/terraform/ovhcloud init
```

## 🔧 Configuration

- **Credentials.** The `OVH_*` environment variables for OVHcloud, the `SCW_*` ones for Scaleway. Set them in the shell
  or the secret store of the operator, never in a `.tf` or `.tfvars` file.
- **State.** No backend is declared. `.gitignore` keeps `*.tfstate`, `.terraform/`, `*.tfvars`, `*.tfvars.json` and
  overrides out of git, and the lock files of `modules/`, because only the roots pin providers.

## ✅ Testing

These are the commands of CI ([`terraform.yml`](../../.github/workflows/terraform.yml)), run from the repository root:

```bash
terraform fmt -check -recursive infra/terraform
terraform -chdir=infra/terraform/ovhcloud init -backend=false -input=false
terraform -chdir=infra/terraform/ovhcloud validate
terraform -chdir=infra/terraform/ovhcloud test
```

Replace `ovhcloud` with `scaleway`, or with a folder under `modules/`, for the others. `init` needs no credential
because it does not contact a cloud.

## 📖 Related documentation

- [T9 Install, backups and updates](../../docs/specs/03-technical/t09-install-backups-and-updates/README.md)
- [Infrastructure deployment](../../docs/technical/infrastructure/infrastructure.md) and the
  [repository layout](../../docs/technical/architecture/repository-layout.md)
- [Ticket T0.08](../../docs/tickets/T0.08/TICKET.md)

<p align="center"><sub>Part of <a href="../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
