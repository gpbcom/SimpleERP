<p align="center">
  <h1 align="center">🏃 infra/helm/runners</h1>
</p>

<p align="center">
  <img alt="Helm" src="https://img.shields.io/badge/charts-Helm%203-0F1689?logo=helm&logoColor=white">
  <img alt="Kubernetes" src="https://img.shields.io/badge/runs%20on-Kubernetes-326CE5?logo=kubernetes&logoColor=white">
  <img alt="Envoy" src="https://img.shields.io/badge/egress-Envoy-AC6199?logo=envoyproxy&logoColor=white">
  <img alt="Actions Runner Controller" src="https://img.shields.io/badge/runners-Actions%20Runner%20Controller-2088FF?logo=githubactions&logoColor=white">
  <img alt="Licence AGPL-3.0" src="https://img.shields.io/badge/licence-AGPL--3.0-663399">
</p>

<p align="center">
  <b>runners</b> is the <b>Helm chart</b> of the <b>isolated cluster</b> where the DevOps agents run their
  <b>GitHub Actions</b> jobs. Each runner is an ephemeral pod with <b>no outbound access</b> except the
  <b>egress proxy</b>, which reaches <b>GitHub</b> and the <b>AI gateway</b> only, so agent-written code never touches
  production.
</p>

> [!NOTE]
> **Status:** the chart exists (`T1.01`): the network policies, the egress proxy, the helm tests and the values of the
> ARC controller and of the runner scale set. The cluster's own resources come with `T9` in P2, the agents' workflow
> with `T1.04`, and the GitHub Apps that authenticate the runners with `T1.02`.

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

The chart `runners` ([`Chart.yaml`](Chart.yaml)) is installed in the namespace `arc-runners` of its own cluster, apart
from the SimpleERP umbrella chart of [`infra/helm`](../README.md). It holds what surrounds the runners: the default
deny of the namespace, the policy that limits each runner's egress, the egress proxy that is the only way out, and
the helm tests that prove the limits hold. The Actions Runner Controller (ARC) itself is installed from its upstream
charts, with the values of [`values/controller.yaml`](values/controller.yaml) and
[`values/runner-scale-set.yaml`](values/runner-scale-set.yaml). The layout of the repository is in
[D438](../../../docs/specs/06-decisions/technical/d438-repository-layout.md).

| Delivers | Specification |
| --- | --- |
| Runners in a separate, isolated European cluster | [D442](../../../docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md) |
| GitHub Actions run the agents on self-hosted runners (ARC) | [D437](../../../docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md) |
| Read-only access to a masked copy, from the isolated cluster | [REQ-T09-07](../../../docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md) |

## 💼 Business logic

- **Agent-written code stays away from production.** The agents of the DevOps phase write and run code. The runners
  that run them sit in their own cluster, with no route to the production one
  ([D442](../../../docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md)).
- **No outbound access except GitHub and the AI gateway.** The egress proxy allows the hosts of
  `egressProxy.allowedHosts` and the `aiGateway.host` when it is set. It refuses every other host, and never connects
  to the private address ranges of `egressProxy.deniedCidrs`
  ([D442](../../../docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md)).
- **Jobs from forks or outside pull requests never run here.** Only the workflows of the repository use the runner
  scale set's `runs-on` label
  ([D442](../../../docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md),
  [D437](../../../docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md)).
- **European cluster.** The cluster is in the EU, as all managed hosting is
  ([D375](../../../docs/specs/06-decisions/vision/d375-managed-hosting-eu-only.md)).
- **Portable CNCF components only.** ARC, Envoy, Helm and the Kubernetes network policies run on any conformant
  cluster ([D421](../../../docs/specs/06-decisions/technical/d421-infrastructure-cncf.md)).
- **Practice in Git.** The cluster contents are Helm charts in a Git repository, reviewed like code
  ([D420](../../../docs/specs/06-decisions/technical/d420-devops-practice.md)).
- **No secret in the values.** The GitHub App credentials are read from a Secret created from the secret store, and
  the values name it only.

## ⚙️ How it works

```mermaid
flowchart LR
    subgraph arc-systems
        listener[ARC listener]
        controller[ARC controller]
    end
    subgraph arc-runners
        runner[Runner pod<br/>simpleerp.io/role: runner]
        proxy[Egress proxy<br/>Envoy, port 3128]
        dns[Cluster DNS<br/>kube-system]
    end
    github[GitHub]
    gateway[AI gateway]

    listener --> github
    controller --> arc-runners
    runner -->|DNS only| dns
    runner -->|HTTP CONNECT| proxy
    proxy -->|allowed hosts, 443| github
    proxy -->|allowed host, 443| gateway
```

1. **The default deny.** [`networkpolicy-default-deny.yaml`](templates/networkpolicy-default-deny.yaml) selects every
   pod of the namespace and denies its ingress and egress. Every other policy only adds what is needed.
2. **The runner's egress.** [`networkpolicy-runner-egress.yaml`](templates/networkpolicy-runner-egress.yaml) lets the
   pods labelled `simpleerp.io/role: runner` reach the cluster DNS and the egress proxy, and nothing else. The label
   key comes from [`_helpers.tpl`](templates/_helpers.tpl).
3. **The proxy's ingress and egress.** [`networkpolicy-egress-proxy.yaml`](templates/networkpolicy-egress-proxy.yaml)
   accepts the proxy port from the runners and from the ARC namespace, and lets the proxy reach the DNS, and port 443 on
   every address outside `egressProxy.deniedCidrs`.
4. **The proxy's configuration.** [`egress-proxy-configmap.yaml`](templates/egress-proxy-configmap.yaml) renders the
   Envoy configuration: a CONNECT listener, one virtual host per allowed host, a dynamic forward proxy, and a catch-all
   that answers `403`. The hosts come from [`_helpers.tpl`](templates/_helpers.tpl), which appends the AI gateway host
   when it is set.
5. **The proxy's pod and address.** [`egress-proxy-deployment.yaml`](templates/egress-proxy-deployment.yaml) runs
   Envoy as a non-root user, with a read-only root file system, no capability and the configuration mounted from the
   ConfigMap. Its checksum annotation restarts the pods when the configuration changes.
   [`egress-proxy-service.yaml`](templates/egress-proxy-service.yaml) gives it the ClusterIP address the runners use.
6. **The runners' settings.** [`values/runner-scale-set.yaml`](values/runner-scale-set.yaml) sets the proxy in
   `HTTP_PROXY` and `HTTPS_PROXY`, the runner image, the `simpleerp.io/role: runner` label, and one job at a time with no
   runner while idle. The runners are ephemeral: ARC deletes each pod when its job ends.
7. **The controller.** [`values/controller.yaml`](values/controller.yaml) installs the ARC controller in `arc-systems`,
   watching only the `arc-runners` namespace. The proxy policy lets it reach the runners' proxy.
8. **The helm tests.** [`test-github-reachable.yaml`](templates/tests/test-github-reachable.yaml) checks that GitHub is
   reachable through the proxy. [`test-egress-refused.yaml`](templates/tests/test-egress-refused.yaml) checks that a
   refused host is refused both through the proxy and without it.

## 🕸️ Code graph

![graphify graph of infra/helm/runners](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the files of this folder, its tests left
out: each node is a key of a YAML file, each colour a community of keys that work together, and a dashed edge a link
graphify inferred rather than read. Its most connected nodes are `egressProxy`, `containers`, `dns`, `image` and
`tests`. The [graph report](.graphify/GRAPH_REPORT.md) lists its communities.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder infra/helm/runners
```

## 📁 Structure

```text
infra/helm/runners/
├── Chart.yaml                          # The chart: name, version, the ARC chart version it is written against
├── values.yaml                         # Cluster DNS, the egress proxy, the AI gateway and the test images
├── .helmignore                         # Files left out of the packaged chart, values/ and README.md among them
├── templates/
│   ├── _helpers.tpl                    # Labels, the role key, the proxy name and URL, the allowed hosts
│   ├── networkpolicy-default-deny.yaml # Denies all ingress and egress of the namespace
│   ├── networkpolicy-runner-egress.yaml # Lets the runners reach the DNS and the proxy only
│   ├── networkpolicy-egress-proxy.yaml # Lets the proxy be reached, and reach GitHub and the AI gateway
│   ├── egress-proxy-configmap.yaml     # The Envoy configuration of the proxy
│   ├── egress-proxy-deployment.yaml    # The proxy pods, hardened
│   ├── egress-proxy-service.yaml       # The ClusterIP Service of the proxy
│   └── tests/
│       ├── test-github-reachable.yaml  # Helm test: GitHub is reachable through the proxy
│       └── test-egress-refused.yaml    # Helm test: a refused host is refused
├── values/
│   ├── controller.yaml                 # Values of the ARC controller, release arc in arc-systems
│   └── runner-scale-set.yaml           # Values of the runner scale set, in arc-runners
└── .graphify/                          # The code graph and its report, drawn by readmes.py
```

## 🚀 Usage

Install in this order, each release in its namespace:

```bash
# 1. The ARC controller, in arc-systems
helm install arc oci://ghcr.io/actions/actions-runner-controller-charts/gha-runner-scale-set-controller \
  --version 0.15.1 --namespace arc-systems --create-namespace -f infra/helm/runners/values/controller.yaml

# 2. This chart, as release runners, in arc-runners
helm install runners infra/helm/runners --namespace arc-runners --create-namespace

# 3. The runner scale set, in arc-runners
helm install simpleerp-devops-agents oci://ghcr.io/actions/actions-runner-controller-charts/gha-runner-scale-set \
  --version 0.15.1 --namespace arc-runners -f infra/helm/runners/values/runner-scale-set.yaml

# 4. The helm tests of this chart
helm test runners -n arc-runners
```

The release name `runners` matters: the names of the proxy and of its policies come from it, and the values of
`values/runner-scale-set.yaml` name the proxy `runners-egress-proxy`.

## 🔧 Configuration

The values of [`values.yaml`](values.yaml). Every value has a comment in the file.

| Value | Default | Does |
| --- | --- | --- |
| `clusterDomain` | `cluster.local` | The DNS domain that ends the proxy's fully qualified name |
| `controllerNamespace` | `arc-systems` | The namespace of the ARC controller, which the proxy lets reach it |
| `dns.namespace` | `kube-system` | The namespace of the cluster DNS |
| `dns.podLabels` | `k8s-app: kube-dns` | The labels of the cluster DNS pods |
| `dns.port` | `53` | The port of the cluster DNS, over UDP and TCP |
| `egressProxy.image.repository` | `envoyproxy/envoy` | The image of the proxy |
| `egressProxy.image.tag` | `v1.40.2` | The pinned Envoy release, never `latest` |
| `egressProxy.image.pullPolicy` | `IfNotPresent` | When Kubernetes pulls the proxy image |
| `egressProxy.port` | `3128` | The port the proxy listens on |
| `egressProxy.replicas` | `1` | The number of proxy pods |
| `egressProxy.resources` | `{}` | The resource requests and limits of the proxy pods |
| `egressProxy.allowedHosts` | GitHub and `ghcr.io` | The hosts the runners may reach through the proxy |
| `egressProxy.deniedCidrs` | private and link-local ranges | The address ranges the proxy never connects to |
| `aiGateway.host` | `""` | The host of the AI gateway, added to the allowed hosts. Empty allows none |
| `aiGateway.port` | `443` | The port of the AI gateway |
| `tests.image.repository` | `curlimages/curl` | The image of the helm test pods |
| `tests.image.tag` | `8.23.0` | The pinned test image tag, never `latest` |
| `tests.image.pullPolicy` | `IfNotPresent` | When Kubernetes pulls the test image |
| `tests.refusedHost` | `example.com` | The host the proxy must refuse |
| `tests.allowedUrl` | `https://api.github.com` | The URL the proxy must allow |

## ✅ Testing

```bash
helm lint --strict infra/helm/runners
uv run pytest tests/infra/helm/runners -n 2
```

The pytest suite of [`tests/infra/helm/runners`](../../../tests/infra/helm/runners) renders the chart and checks its
network policies, its egress proxy, its helm tests and the values of the runner scale set.

## 📖 Related documentation

- [`infra/helm`](../README.md), the umbrella chart of SimpleERP.
- [`infra`](../../README.md), the infrastructure of the repository.
- [D442, the isolated runners' cluster](../../../docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md).
- [D437, the DevOps agents in the CI](../../../docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md).
- [Ticket T1.01, the isolated runners' cluster](../../../docs/tickets/T1.01/TICKET.md).

<p align="center">
  <sub>Part of <a href="../../../README.md">SimpleERP</a>, licensed under AGPL-3.0.</sub>
</p>
