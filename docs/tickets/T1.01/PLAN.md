# T1.01: Plan

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [Infrastructure deployment](../../technical/infrastructure/infrastructure.md#target-design-specified-in-gh-2-not-built-yet)
- [DevOps](../../technical/operations/devops.md)
- [D421](../../specs/06-decisions/technical/d421-infrastructure-cncf.md)
- [D420](../../specs/06-decisions/technical/d420-devops-practice.md)
- [📜 D442 The DevOps agents' runners in an isolated cluster](../../specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md)
- [📜 D437 DevOps agents live in the CI](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md)
- [📜 D375 Managed hosting in the EU only](../../specs/06-decisions/vision/d375-managed-hosting-eu-only.md)
- [📌 REQ-T09-07 Read-only namespace access](../../specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md)
- [🏗️ Infrastructure deployment](../../technical/infrastructure/infrastructure.md)
<!-- /ticket:specs -->

## Summary

T1.01 builds the separate, isolated European cluster for the DevOps agents' runners. Terraform declares it: a new `runners-cluster` module built on the existing `network` and `kubernetes-cluster` interfaces, with EU regions only (D375). A new `github-runner-group` module limits the runners to this repository and to selected workflows on `refs/heads/develop`, so a pull request from a fork never reaches them (D442). Two runner roots, `infra/terraform/runners/{ovhcloud,scaleway}`, wire the two modules together. Helm declares what runs in the cluster (D420): a separate chart, `infra/helm/runners/`, kept out of the umbrella chart. It holds a default-deny NetworkPolicy. Runner pods may reach only DNS and an Envoy egress proxy (Envoy is a CNCF project, D421). That proxy forwards only to GitHub and the AI gateway. The chart also has Helm test pods that check from a pod that a request to any other host is refused, and values files for Actions Runner Controller (ARC) with ephemeral runners that scale from 0 to 1. The plan has 20 tasks in 5 waves. Wave 1 holds 8 test-writer tasks: three Terraform test files and five pytest files under `tests/infra/`. Wave 2 builds the two modules and the chart base. Wave 3 builds the roots, the network policies, the proxy, the Helm test pods and the ARC values. Waves 4 and 5 are doc-writer tasks: the new runners chart README, the `infra/terraform` README, the infrastructure design page, then the `infra/helm` and `infra` READMEs with their graphs (TKT-29). No task touches `.github` (another ticket's area) or `docs/specs`. The relayed `/issue-plan P1` request is the coordinator's command and asks nothing more of this planner.

## Assumptions

- The roadmap row names no use case or business rule for this ticket: only the decisions and the requirement it cites are linked.
- The private GitOps repository named by the roadmap is outside this repository: the part of the work done here is what lives in infra/terraform and infra/helm.
- The cloud provider of the isolated cluster is not stated beyond European; the existing OVHcloud and Scaleway Terraform modules are taken as the only candidates.
- The roadmap page has no epic anchor for E1.1, so the epic link points to the #epics section; Out of scope links to T1.04 and T1.20 use the sprint anchors (#s05, #s06) as their ticket anchors were not verified.
- tests-evidences/ holds a .gitkeep so the empty folder exists.
- The relayed user request was /issue-plan P1, addressed to the coordinator; nothing was done for it beyond the T1.01 step.
- The runners' cluster is declared through the existing interface modules `network` and `kubernetes-cluster`. Those still hold no resource: their real resources come with T9 in P2 (REQ-T09-08). T1.01 does not fill them. So the live checks of acceptance criteria 1 to 3 can only run once the cluster exists: the ephemeral ARC runners for 1, `helm test runners -n arc-runners` for 2, and the runner group for 3. CI checks the declared configuration (terraform validate and test with mock providers, helm lint, rendering, kubeconform).
- Following D420 (infrastructure in Terraform, cluster contents in Helm in Git), Terraform declares only the cluster and the GitHub runner group. ARC, the network policies and the egress proxy are Helm. Terraform installs no `helm_release` of them, and the Argo CD Applications that would apply them are not built: GitOps comes with REQ-T09-06.
- The runners chart lives in `infra/helm/runners/`, a separate chart excluded from the umbrella by `infra/helm/.helmignore`. It cannot sit in `infra/helm/charts/`, because `tests/infra/helm/test_charts.py` requires every folder there to be an umbrella dependency with an image.
- Restricting outbound access by host name uses standard Kubernetes NetworkPolicies, which work on any CNI (D421), plus an Envoy HTTP CONNECT egress proxy, a CNCF graduated project, with a host allow list. CNI-specific FQDN policies such as Cilium's were not used.
- "GitHub" is read as github.com, *.github.com, *.githubusercontent.com and ghcr.io. The Azure blob storage hosts that GitHub Actions uses for artifacts and caches are not allowed, so agent jobs on these runners cannot use actions/cache or upload artifacts until a specification lets those hosts in.
- The AI gateway is reached by its host name through the proxy, at `aiGateway.host:aiGateway.port` on a public address. The host is empty by default, which allows no AI gateway until an operator sets it. The specifications do not give its address.
- The ARC scale set registers at organisation level (`https://github.com/gpbcom`), in a runner group open only to the repository and to selected workflows on `refs/heads/develop`, with `allows_public_repositories = false`. This assumes gpbcom is a GitHub organisation whose plan offers runner groups restricted to workflows. A public repository would need that flag turned on, which is a decision for the person. The fork check inside the workflow itself belongs to T1.04.
- "European" (D375, EU only) is enforced as a list of EU regions. OVHcloud: GRA, SBG, RBX, DE and WAW followed by digits, plus EU-WEST-PAR and EU-SOUTH-MIL. Scaleway: fr-par, nl-ams and pl-waw. UK1, BHS and the US regions are refused. The list is to be revisited when the clouds add regions.
- Autoscaling bounds: `minRunners` 0 (no idle pod) and `maxRunners` 1, the most conservative bound, in line with BR-F25-30 (one active run per repository), which epic E1.1 cites. Both can be changed in the values.
- Names fixed by the plan: release `runners` in namespace `arc-runners`, the ARC controller as release `arc` in `arc-systems`, the runner group and scale set both named `simpleerp-devops-agents` (the `runs-on` label for T1.04), and the Secret `arc-github-app`. The Secret holds the GitHub App credential and is created by the operator from the secret store. The GitHub Apps themselves come with T1.02.
- The ARC controller's namespace gets no NetworkPolicy in this ticket. Only runner pods run job code, and D442's isolation is applied to them. The listeners reach GitHub through the same proxy.
- Network policies cover IPv4 only.
- Versions are pinned to the latest release each implementer can confirm, and reported as decisions: the ARC charts, the runner image, Envoy, curl and the integrations/github provider. If K12 cannot confirm an ARC version, it records the one it used.
- No task changes `.github/`: that is the area of T1.02 to T1.04, so it would be locked. CI's `check_helm.sh` lints only the umbrella. The runners chart is linted by the harness `checks.py` (helm lint of every chart under infra/helm) and by the pytest of `tests/infra/helm/runners/` when helm is on the PATH. Adding it to `.github/scripts/check_helm.sh` is a follow-up for a `.github` ticket.
- The private GitOps repository named by the roadmap is outside this repository (as TICKET.md says). Only what lives in infra/terraform and infra/helm is built here.

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07), [K08](#k08) | 8 of 8 |
| 2 | [K09](#k09), [K10](#k10), [K12](#k12) | 3 of 3 |
| 3 | [K11](#k11), [K13](#k13), [K14](#k14), [K15](#k15), [K16](#k16) | 5 of 5 |
| 4 | [K17](#k17), [K18](#k18), [K19](#k19) | 3 of 3 |
| 5 | [K20](#k20) | 1 of 1 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Terraform tests of the runners-cluster module | 🧪 test-writer | none | [K09](#k09) |
| 1 | [K02](#k02) Terraform tests of the github-runner-group module | 🧪 test-writer | none | [K10](#k10) |
| 1 | [K03](#k03) Tests of the two runner roots | 🧪 test-writer | none | [K11](#k11) |
| 1 | [K04](#k04) Tests of the runners chart and its isolation from the umbrella | 🧪 test-writer | none | [K12](#k12) |
| 1 | [K05](#k05) Tests of the runners' network policies | 🧪 test-writer | none | [K13](#k13) |
| 1 | [K06](#k06) Tests of the runners' egress proxy | 🧪 test-writer | none | [K14](#k14) |
| 1 | [K07](#k07) Tests of the Helm test pods that probe egress from a pod | 🧪 test-writer | none | [K15](#k15) |
| 1 | [K08](#k08) Tests of the Actions Runner Controller values | 🧪 test-writer | none | [K16](#k16) |
| 2 | [K09](#k09) The runners-cluster Terraform module | 🐍 implementer | [K01](#k01) | [K11](#k11), [K18](#k18) |
| 2 | [K10](#k10) The github-runner-group Terraform module | 🐍 implementer | [K02](#k02) | [K11](#k11), [K18](#k18) |
| 2 | [K12](#k12) The runners chart base: Chart.yaml, values, helpers, helmignore | 🐍 implementer | [K04](#k04) | [K13](#k13), [K14](#k14), [K15](#k15), [K16](#k16), [K17](#k17) |
| 3 | [K11](#k11) The two runner roots, ovhcloud and scaleway | 🐍 implementer | [K03](#k03), [K09](#k09), [K10](#k10) | [K18](#k18), [K19](#k19) |
| 3 | [K13](#k13) The runners' network policies | 🐍 implementer | [K05](#k05), [K12](#k12) | [K17](#k17), [K19](#k19) |
| 3 | [K14](#k14) The Envoy egress proxy of the runners | 🐍 implementer | [K06](#k06), [K12](#k12) | [K17](#k17), [K19](#k19) |
| 3 | [K15](#k15) The Helm test pods that probe egress from a pod | 🐍 implementer | [K07](#k07), [K12](#k12) | [K17](#k17), [K19](#k19) |
| 3 | [K16](#k16) The Actions Runner Controller values: ephemeral, autoscaled, proxied runners | 🐍 implementer | [K08](#k08), [K12](#k12) | [K17](#k17), [K19](#k19) |
| 4 | [K17](#k17) README of the runners chart | 📝 doc-writer | [K12](#k12), [K13](#k13), [K14](#k14), [K15](#k15), [K16](#k16) | [K20](#k20) |
| 4 | [K18](#k18) README of infra/terraform | 📝 doc-writer | [K09](#k09), [K10](#k10), [K11](#k11) | [K20](#k20) |
| 4 | [K19](#k19) Infrastructure design page: the runners' cluster today | 📝 doc-writer | [K11](#k11), [K13](#k13), [K14](#k14), [K15](#k15), [K16](#k16) | none |
| 5 | [K20](#k20) READMEs of infra/helm and infra, and their graphs | 📝 doc-writer | [K17](#k17), [K18](#k18) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Terraform tests of the runners-cluster module"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Terraform tests of the github-runner-group module"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests of the two runner roots"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Tests of the runners chart and its isolation from the umbrella"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Tests of the runners' network policies"]:::test_writer
    K06["K06 · 🧪 test-writer<br/>Tests of the runners' egress proxy"]:::test_writer
    K07["K07 · 🧪 test-writer<br/>Tests of the Helm test pods that probe egress from a pod"]:::test_writer
    K08["K08 · 🧪 test-writer<br/>Tests of the Actions Runner Controller values"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K09["K09 · 🐍 implementer<br/>The runners-cluster Terraform module"]:::implementer
    K10["K10 · 🐍 implementer<br/>The github-runner-group Terraform module"]:::implementer
    K12["K12 · 🐍 implementer<br/>The runners chart base: Chart.yaml, values, helpers, helmignore"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K11["K11 · 🐍 implementer<br/>The two runner roots, ovhcloud and scaleway"]:::implementer
    K13["K13 · 🐍 implementer<br/>The runners' network policies"]:::implementer
    K14["K14 · 🐍 implementer<br/>The Envoy egress proxy of the runners"]:::implementer
    K15["K15 · 🐍 implementer<br/>The Helm test pods that probe egress from a pod"]:::implementer
    K16["K16 · 🐍 implementer<br/>The Actions Runner Controller values: ephemeral, autoscaled, proxied runners"]:::implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K17["K17 · 📝 doc-writer<br/>README of the runners chart"]:::doc_writer
    K18["K18 · 📝 doc-writer<br/>README of infra/terraform"]:::doc_writer
    K19["K19 · 📝 doc-writer<br/>Infrastructure design page: the runners' cluster today"]:::doc_writer
  end
  subgraph W5["Wave 5"]
    direction TB
    K20["K20 · 📝 doc-writer<br/>READMEs of infra/helm and infra, and their graphs"]:::doc_writer
  end
  K01 --> K09
  K02 --> K10
  K04 --> K12
  K03 --> K11
  K09 --> K11
  K10 --> K11
  K05 --> K13
  K12 --> K13
  K06 --> K14
  K12 --> K14
  K07 --> K15
  K12 --> K15
  K08 --> K16
  K12 --> K16
  K12 --> K17
  K13 --> K17
  K14 --> K17
  K15 --> K17
  K16 --> K17
  K09 --> K18
  K10 --> K18
  K11 --> K18
  K11 --> K19
  K13 --> K19
  K14 --> K19
  K15 --> K19
  K16 --> K19
  K17 --> K20
  K18 --> K20
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Terraform tests of the runners-cluster module

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K09](#k09) |

**Files** (only this task may change them in its wave):

- `infra/terraform/modules/runners-cluster/tests/runners-cluster.tftest.hcl`

**Done when:** `terraform fmt -check infra/terraform/modules/runners-cluster/tests/runners-cluster.tftest.hcl` passes, and the file holds the runs listed in the brief.

**Brief:**

Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Write the `terraform test` file of a new interface module `infra/terraform/modules/runners-cluster/` (built by K09): the separate cluster of the DevOps agents' runners, declared in Terraform and European only.

Specifications: D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md (a separate, isolated European cluster), D375 docs/specs/06-decisions/vision/d375-managed-hosting-eu-only.md (EU only), D421 docs/specs/06-decisions/technical/d421-infrastructure-cncf.md, design page docs/technical/infrastructure/infrastructure.md (Terraform modules per cloud behind one interface), layout D438 docs/specs/06-decisions/technical/d438-repository-layout.md.

Module interface (K09 implements exactly this):
- variables: `cloud` (object {name, region}), `name` (string), `network_cidr` (string);
- it calls `../network` and `../kubernetes-cluster`. Both are named `<name>-runners`;
- outputs: `network` (the network module's output: cloud, region, name, cidr) and `cluster` (the kubernetes-cluster module's output: cloud, region, name, network);
- `cloud.name` must be ovhcloud or scaleway. `cloud.region` must be an EU region: for ovhcloud, a code matching GRA, SBG, RBX, DE or WAW followed by digits, or EU-WEST-PAR or EU-SOUTH-MIL; for scaleway, fr-par, nl-ams or pl-waw. Any other region is refused by a validation on `var.cloud`;
- `name` follows the naming pattern of the other modules (lower case letters, digits and hyphens, starting with a letter, not ending with a hyphen), with at most 55 characters so that `<name>-runners` stays within 63.

Mirror the style of infra/terraform/modules/kubernetes-cluster/tests/kubernetes-cluster.tftest.hcl: a top-level `variables` block (cloud {ovhcloud, GRA11}, name simple-erp, network_cidr 10.1.0.0/16), `command = plan` runs and one assert per fact, each with a full-sentence `error_message`. The module has no provider, so declare no mock provider. Runs:
- the cluster and the network are both named simple-erp-runners;
- the cluster sits on the network (`output.cluster.network == output.network.name`);
- the network uses `network_cidr`;
- both carry the cloud and region given;
- scaleway fr-par is accepted;
- these are refused with `expect_failures = [var.cloud]`: ovhcloud BHS5, ovhcloud UK1, ovhcloud US-EAST-VA-1, scaleway us-east-1 and an unknown cloud (aws);
- these are refused with `expect_failures = [var.name]`: a name with capitals, and a 56-character name.

Write only this file. The tests are meant to fail until K09 exists.

### <a id="k02"></a>K02: Terraform tests of the github-runner-group module

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K10](#k10) |

**Files** (only this task may change them in its wave):

- `infra/terraform/modules/github-runner-group/tests/github-runner-group.tftest.hcl`

**Done when:** `terraform fmt -check infra/terraform/modules/github-runner-group/tests/github-runner-group.tftest.hcl` passes, and the file holds the runs listed in the brief.

**Brief:**

Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Write the `terraform test` file of a new module `infra/terraform/modules/github-runner-group/` (built by K10). It declares the GitHub Actions runner group the ARC scale set registers in. Only this repository may use the group, and only through selected workflows taken from a branch, so a job from a fork or an outside pull request never reaches these runners.

Specifications: D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md ("jobs from forks or outside pull requests never run on these runners"), D437 docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md (GitHub Actions on self-hosted runners, Actions Runner Controller), design page docs/technical/operations/devops.md.

Module interface (K10 implements exactly this):
- provider `integrations/github`, no provider block;
- variables: `name` (the group's name), `repository` (the repository's name, such as SimpleERP), `workflows` (list of workflow paths `.github/workflows/<file>.yml` or `.yaml`, at least one) and `ref` (default `refs/heads/develop`, must start with `refs/heads/`);
- `data "github_repository" "this"` with `name = var.repository`;
- `resource "github_actions_runner_group" "this"` with visibility `selected`, `selected_repository_ids = [data.github_repository.this.repo_id]`, `restricted_to_workflows = true`, `selected_workflows = ["<full_name>/<workflow>@<ref>", ...]` and `allows_public_repositories = false`;
- output `runner_group`: object {name, repository (the full_name), visibility, restricted_to_workflows, allows_public_repositories, selected_workflows}.

Use `mock_provider "github"` with `mock_data "github_repository" { defaults = { repo_id = 123, full_name = "gpbcom/SimpleERP" } }`. Use top-level variables: name simpleerp-devops-agents, repository SimpleERP, workflows [".github/workflows/agent.yml"]. Use `command = plan` runs, one assert per fact, each with a full-sentence `error_message`. Runs:
- visibility is selected and the only selected repository id is 123;
- `restricted_to_workflows` is true and `allows_public_repositories` is false;
- `selected_workflows` is exactly ["gpbcom/SimpleERP/.github/workflows/agent.yml@refs/heads/develop"] when `ref` is left at its default;
- the output carries the same values;
- these are refused with `expect_failures`: an empty workflow list, a workflow outside `.github/workflows/`, and ref `refs/pull/1/merge` (the ref a pull request's jobs run on).

Style: infra/terraform/modules/kubernetes-cluster/tests/kubernetes-cluster.tftest.hcl and infra/terraform/ovhcloud/tests/ovhcloud.tftest.hcl (mock_provider). Write only this file.

### <a id="k03"></a>K03: Tests of the two runner roots

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K11](#k11) |

**Files** (only this task may change them in its wave):

- `infra/terraform/runners/ovhcloud/tests/ovhcloud.tftest.hcl`
- `infra/terraform/runners/scaleway/tests/scaleway.tftest.hcl`
- `tests/infra/terraform/runners/test_runners_roots.py`

**Done when:** `terraform fmt -check` passes on both `.tftest.hcl` files; `uv run ruff check tests/infra/terraform/runners` and `uv run ruff format --check tests/infra/terraform/runners/test_runners_roots.py` pass; `uv run pytest tests/infra/terraform/runners --collect-only -q` collects the class.

**Brief:**

Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Write the tests of two new Terraform roots, `infra/terraform/runners/ovhcloud/` and `infra/terraform/runners/scaleway/` (built by K11). Each declares the runners' isolated European cluster on one cloud, together with the runner group that keeps fork jobs out.

Specifications: D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md, D375 docs/specs/06-decisions/vision/d375-managed-hosting-eu-only.md, D421 docs/specs/06-decisions/technical/d421-infrastructure-cncf.md, D420 docs/specs/06-decisions/technical/d420-devops-practice.md (infrastructure in Terraform, cluster contents in Helm, so the roots install no Helm release), design page docs/technical/infrastructure/infrastructure.md.

Root interface (K11 implements exactly this):
- files `versions.tf`, `variables.tf`, `main.tf`, `outputs.tf`, `.terraform.lock.hcl`, `tests/<cloud>.tftest.hcl`;
- variables (no defaults): `name`, `region`, `network_cidr`, `runner_group_name`, `repository`, `agent_workflows` (list of strings);
- `main.tf` holds exactly three modules: `module "cloud"` (source `../../modules/clouds/<cloud>`, region), `module "runners_cluster"` (source `../../modules/runners-cluster`: cloud, name, network_cidr) and `module "runner_group"` (source `../../modules/github-runner-group`: name = runner_group_name, repository, workflows = agent_workflows);
- outputs: `cloud`, `network`, `cluster` and `runner_group`, each passing through its module's output. The runner group's output is {name, repository, visibility, restricted_to_workflows, allows_public_repositories, selected_workflows};
- `versions.tf` sets required_version "1.17.2". It pins the cloud provider as the hosting root does (ovh/ovh 2.26.0 or scaleway/scaleway 2.93.0, see infra/terraform/ovhcloud/versions.tf) and pins integrations/github to one exact X.Y.Z version. It has no backend and no provider block.

1. Write the two `.tftest.hcl` files, in the style of infra/terraform/ovhcloud/tests/ovhcloud.tftest.hcl. Declare `mock_provider "ovh" {}` (or "scaleway") and `mock_provider "github"` with `mock_data "github_repository" { defaults = { repo_id = 123, full_name = "gpbcom/SimpleERP" } }`. Set variables: name simple-erp, region GRA11 (ovhcloud) or fr-par (scaleway), network_cidr 10.1.0.0/16, runner_group_name simpleerp-devops-agents, repository SimpleERP, agent_workflows [".github/workflows/agent.yml"]. Write one `command = plan` run named `wiring` that asserts:
   - the cloud is the root's own;
   - the cluster and the network carry that cloud and `var.region`;
   - the cluster is named simple-erp-runners and sits on the network;
   - the network uses `var.network_cidr`;
   - the runner group carries `var.runner_group_name`, visibility selected, restricted_to_workflows true and allows_public_repositories false;
   - selected_workflows is ["gpbcom/SimpleERP/.github/workflows/agent.yml@refs/heads/develop"].
2. Write `tests/infra/terraform/runners/test_runners_roots.py`, one class `TestRunnersRoots`. Follow AGENT.md, Tests: constants as ClassVar, nothing at module level, `from __future__ import annotations`, `List`/`Optional` from typing and never `|`. Use infra/terraform tests as a model (tests/infra/terraform/test_terraform_roots.py) but import nothing from them. Test that:
   - each root holds the four `.tf` files and its committed `.terraform.lock.hcl`;
   - both roots hold the same file names;
   - the roots are line-for-line identical once the `clouds/<cloud>` source and the cloud provider entry (its name, source and version) are normalised;
   - each root's module sources are exactly the three listed above, so no `helm-release`, no `storage`, `registry` or `dns`;
   - no `.tf` file of these roots holds a `provider "` block or a `backend` block;
   - each `versions.tf` pins `integrations/github` to an exact `^\d+\.\d+\.\d+$` version and requires Terraform "1.17.2";
   - each lock file names registry.terraform.io/integrations/github.

The folder tests/infra/terraform/runners/ holds only this file: no `__init__.py`, no helpers.

### <a id="k04"></a>K04: Tests of the runners chart and its isolation from the umbrella

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K12](#k12) |

**Files** (only this task may change them in its wave):

- `tests/infra/helm/runners/test_runners_chart.py`

**Done when:** `uv run ruff check tests/infra/helm/runners/test_runners_chart.py` and `uv run ruff format --check tests/infra/helm/runners/test_runners_chart.py` pass, and `uv run pytest tests/infra/helm/runners/test_runners_chart.py --collect-only -q` collects the class.

**Brief:**

Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Write `tests/infra/helm/runners/test_runners_chart.py`, one class `TestRunnersChart`. It tests a new Helm chart `infra/helm/runners/` (base built by K12). The chart holds what runs in the runners' isolated cluster, apart from the SimpleERP umbrella chart `infra/helm`.

Specifications: D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md (a separate cluster), D420 docs/specs/06-decisions/technical/d420-devops-practice.md (cluster contents in Helm), D421 docs/specs/06-decisions/technical/d421-infrastructure-cncf.md, acceptance criterion 4 of the ticket (`helm lint` passes), design page docs/technical/operations/devops.md.

Contract:
- `infra/helm/runners/Chart.yaml`: apiVersion v2, name runners, type application, version 0.1.0, appVersion 0.1.0, no `dependencies`, and an annotation `simpleerp.io/arc-chart-version` (an X.Y.Z version);
- `infra/helm/.helmignore` lists `runners/`, so the umbrella never packages it;
- the chart is installed as release `runners` in namespace `arc-runners`.

Tests:
- the Chart.yaml fields above;
- the umbrella's .helmignore ignores `runners/`;
- `infra/helm/runners/values.yaml` holds no key named like a credential (password, token, secret, key, at any depth);
- run only when `helm` is on the PATH (`pytest.mark.skipif`, as tests/infra/helm/test_rendering.py does):
  - `helm lint --strict infra/helm/runners` exits 0;
  - `helm template runners infra/helm/runners --namespace arc-runners` exits 0;
  - every rendered document that has a `metadata.namespace` has arc-runners;
  - no Secret and no Ingress is rendered, and no Service is of type LoadBalancer or NodePort;
  - `helm template simpleerp infra/helm` renders no NetworkPolicy and nothing whose name contains `egress-proxy`, so the runners never leak into the SimpleERP release;
- run only when `kubeconform` is also on the PATH: the runners render validates with `kubeconform -strict -kubernetes-version 1.33.0`, the version .github/scripts/check_helm.sh uses.

Follow AGENT.md, Tests: one class, ClassVar constants, no module-level constant, no helpers file, `typing` generics, never `|`, sentence names (`test_the_umbrella_never_packages_the_runners_chart`). Locate the repository root from `Path(__file__).resolve().parents[4]`. Write only this file. The folder holds no `__init__.py`.

### <a id="k05"></a>K05: Tests of the runners' network policies

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K13](#k13) |

**Files** (only this task may change them in its wave):

- `tests/infra/helm/runners/test_runners_network_policies.py`

**Done when:** `uv run ruff check tests/infra/helm/runners/test_runners_network_policies.py` and `uv run ruff format --check tests/infra/helm/runners/test_runners_network_policies.py` pass, and `uv run pytest tests/infra/helm/runners/test_runners_network_policies.py --collect-only -q` collects the class.

**Brief:**

Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Write `tests/infra/helm/runners/test_runners_network_policies.py`, one class `TestRunnersNetworkPolicies`, skipped when `helm` is not on the PATH. It renders `helm template runners infra/helm/runners --namespace arc-runners` (with extra `--set` options where stated) and parses the NetworkPolicies, which K13 builds.

Specifications: D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md ("no outbound access except GitHub and the AI gateway"), REQ-T09-07 docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md, D421 docs/specs/06-decisions/technical/d421-infrastructure-cncf.md (portable: standard Kubernetes NetworkPolicy, no CNI-specific resource), design page docs/technical/infrastructure/infrastructure.md (network policies, controlled egress proxies). This is acceptance criterion 2 of the ticket.

Values contract (K12 writes it in infra/helm/runners/values.yaml):
- `clusterDomain: cluster.local` and `controllerNamespace: arc-systems`;
- `dns.namespace: kube-system`, `dns.podLabels: {k8s-app: kube-dns}`, `dns.port: 53`;
- `egressProxy.port: 3128`;
- `egressProxy.allowedHosts: [github.com, "*.github.com", "*.githubusercontent.com", ghcr.io]`;
- `egressProxy.deniedCidrs: [10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16, 169.254.0.0/16, 100.64.0.0/10]`;
- `aiGateway.host: ""` and `aiGateway.port: 443`.

The role label key is `simpleerp.io/role`, with value `runner` or `egress-proxy`.

Tests:
- exactly three NetworkPolicies are rendered: runners-default-deny, runners-runner-egress and runners-egress-proxy, all in namespace arc-runners. No other kind of policy (no CiliumNetworkPolicy) is rendered;
- runners-default-deny: `podSelector` is `{}`, `policyTypes` holds Ingress and Egress, and it has no ingress or egress rule;
- runners-runner-egress: selects `simpleerp.io/role: runner` and has policyTypes [Egress]. It has exactly two egress rules:
  - DNS: to `namespaceSelector` `kubernetes.io/metadata.name: kube-system` and `podSelector` `k8s-app: kube-dns`, on UDP 53 and TCP 53;
  - the proxy: to `podSelector` `simpleerp.io/role: egress-proxy`, on TCP 3128.
  It has no `ipBlock` anywhere, so a runner reaches nothing directly;
- runners-egress-proxy: selects `simpleerp.io/role: egress-proxy` and has policyTypes Ingress and Egress.
  - Ingress comes only from runner pods and from the namespace arc-systems (`kubernetes.io/metadata.name`), on TCP 3128.
  - Egress goes to DNS, and to `ipBlock` 0.0.0.0/0 whose `except` holds every denied CIDR. With the default values that egress is on TCP 443 only;
- with `--set aiGateway.host=gateway.example.org --set aiGateway.port=8443` the proxy's egress also allows TCP 8443;
- with `--set egressProxy.port=3129` both policies use 3129.

Follow AGENT.md, Tests: one class, ClassVar constants, no module-level constant, a small `render` method of its own (as tests/infra/helm/test_rendering.py does; no shared helpers file), `typing` generics, never `|`. Root: `Path(__file__).resolve().parents[4]`. Write only this file.

### <a id="k06"></a>K06: Tests of the runners' egress proxy

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K14](#k14) |

**Files** (only this task may change them in its wave):

- `tests/infra/helm/runners/test_runners_egress_proxy.py`

**Done when:** `uv run ruff check tests/infra/helm/runners/test_runners_egress_proxy.py` and `uv run ruff format --check tests/infra/helm/runners/test_runners_egress_proxy.py` pass, and `uv run pytest tests/infra/helm/runners/test_runners_egress_proxy.py --collect-only -q` collects the class.

**Brief:**

Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Write `tests/infra/helm/runners/test_runners_egress_proxy.py`, one class `TestRunnersEgressProxy`, skipped when `helm` is not on the PATH. It renders `helm template runners infra/helm/runners --namespace arc-runners` and checks the Envoy egress proxy (built by K14). The proxy is the only way out of the runners' namespace, and it forwards only to GitHub and the AI gateway.

Specifications: D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md ("no outbound access except GitHub and the AI gateway"), D421 docs/specs/06-decisions/technical/d421-infrastructure-cncf.md (portable CNCF components: Envoy), design page docs/technical/infrastructure/infrastructure.md ("outbound calls ... through controlled egress proxies"). This is acceptance criterion 2 of the ticket.

Values contract (infra/helm/runners/values.yaml, K12):
- `egressProxy.image.repository: envoyproxy/envoy` and `egressProxy.image.tag`, a pinned release tag that is never empty and never latest;
- `egressProxy.port: 3128` and `egressProxy.replicas: 1`;
- `egressProxy.allowedHosts: [github.com, "*.github.com", "*.githubusercontent.com", ghcr.io]`;
- `aiGateway.host: ""` and `aiGateway.port: 443`.

Rendered names: Deployment, Service and ConfigMap are all `runners-egress-proxy`. The ConfigMap holds the Envoy configuration under the key `envoy.yaml`.

Tests:
- one Deployment, one Service and one ConfigMap of that name;
- the Service is ClusterIP, on port 3128, selecting `simpleerp.io/role: egress-proxy`;
- the Deployment's pod carries `simpleerp.io/role: egress-proxy`, and its image is `envoyproxy/envoy:<tag>` with a tag that is neither empty nor `latest`;
- the container's securityContext has runAsNonRoot true, allowPrivilegeEscalation false, readOnlyRootFilesystem true and capabilities.drop [ALL];
- the pod mounts the ConfigMap;
- parse `envoy.yaml` with yaml.safe_load and walk its listeners. One listener listens on port 3128. A forwarding virtual host is one whose routes all have `match.connect_matcher` and a `route` entry, so it forwards CONNECT tunnels only. A refusing virtual host has domains ["*"] and only `direct_response` routes with status 403. There is exactly one refusing virtual host;
- with the default values, the domains of the forwarding virtual hosts, once a trailing `:<port>` is stripped, are exactly the four allowed hosts;
- with `--set aiGateway.host=gateway.example.org`, gateway.example.org is added and nothing else;
- with `--set egressProxy.allowedHosts={example.org}`, the forwarding domains are exactly example.org (the list is the values');
- the chart renders no Secret.

Follow AGENT.md, Tests: one class, ClassVar constants, no module-level constant, its own small `render` method, `typing` generics, never `|`. Root: `Path(__file__).resolve().parents[4]`. Write only this file.

### <a id="k07"></a>K07: Tests of the Helm test pods that probe egress from a pod

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K15](#k15) |

**Files** (only this task may change them in its wave):

- `tests/infra/helm/runners/test_runners_helm_tests.py`

**Done when:** `uv run ruff check tests/infra/helm/runners/test_runners_helm_tests.py` and `uv run ruff format --check tests/infra/helm/runners/test_runners_helm_tests.py` pass, and `uv run pytest tests/infra/helm/runners/test_runners_helm_tests.py --collect-only -q` collects the class.

**Brief:**

Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Write `tests/infra/helm/runners/test_runners_helm_tests.py`, one class `TestRunnersHelmTests`, skipped when `helm` is not on the PATH. Acceptance criterion 2 says "a request to any other host is refused, tested from a pod". The chart therefore ships two Helm test pods (`helm.sh/hook: test`, built by K15), which `helm test runners -n arc-runners` runs on the real cluster. These pytest tests check what they render.

Specifications: D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md, REQ-T09-07 docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md, D421 docs/specs/06-decisions/technical/d421-infrastructure-cncf.md.

Values contract (infra/helm/runners/values.yaml, K12):
- `tests.image.repository: curlimages/curl` and `tests.image.tag`, pinned, never empty or latest;
- `tests.refusedHost: example.com` and `tests.allowedUrl: https://api.github.com`;
- `egressProxy.port: 3128`.

Proxy URL: `http://runners-egress-proxy.arc-runners.svc.cluster.local:3128` (release runners, namespace arc-runners, clusterDomain cluster.local).

Render with `helm template runners infra/helm/runners --namespace arc-runners`; test hooks are rendered by default. Tests:
- exactly two Pods carry the annotation `helm.sh/hook: test`: runners-test-egress-refused and runners-test-github-reachable;
- both carry `simpleerp.io/role: runner`, so they run under the runners' egress policy;
- both have restartPolicy Never and a `helm.sh/hook-delete-policy` holding before-hook-creation;
- both use `curlimages/curl:<tag>` with a tag that is neither empty nor `latest`, and run as non-root;
- the refused pod's command names `tests.refusedHost` twice: once through the proxy URL, once with no proxy (`--noproxy '*'` or an equivalent). With `--set tests.refusedHost=blocked.example.net` that host replaces it;
- the reachable pod's command requests `tests.allowedUrl` through the proxy URL.

Follow AGENT.md, Tests: one class, ClassVar constants, no module-level constant, its own small `render` method, `typing` generics, never `|`. Root: `Path(__file__).resolve().parents[4]`. Write only this file.

### <a id="k08"></a>K08: Tests of the Actions Runner Controller values

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K16](#k16) |

**Files** (only this task may change them in its wave):

- `tests/infra/helm/runners/test_runners_scale_set_values.py`

**Done when:** `uv run ruff check tests/infra/helm/runners/test_runners_scale_set_values.py` and `uv run ruff format --check tests/infra/helm/runners/test_runners_scale_set_values.py` pass, and `uv run pytest tests/infra/helm/runners/test_runners_scale_set_values.py --collect-only -q` collects the class.

**Brief:**

Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Write `tests/infra/helm/runners/test_runners_scale_set_values.py`, one class `TestRunnersScaleSetValues`, pure YAML with no helm needed. It checks the values files that install the upstream Actions Runner Controller charts, `gha-runner-scale-set-controller` and `gha-runner-scale-set` (written by K16): ephemeral runner pods, autoscaled, behind the egress proxy, registered in the restricted runner group.

Specifications: D437 docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md (self-hosted runners, Actions Runner Controller), D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md (isolated, no fork jobs), D421 docs/specs/06-decisions/technical/d421-infrastructure-cncf.md. These are acceptance criteria 1 and 3 of the ticket.

Contract:
- `infra/helm/runners/values/runner-scale-set.yaml`:
  - `githubConfigUrl` is `https://github.com/<owner>`, the organisation of the `repo` of .claude/harness.json (read it in the test, do not hard-code). It is at organisation level so that the runner group applies;
  - `githubConfigSecret` is a non-empty string, the name of a Secret, never a mapping holding a credential;
  - `runnerGroup` and `runnerScaleSetName` are non-empty strings;
  - `minRunners` is 0 and `maxRunners` is 1;
  - `proxy.http.url` and `proxy.https.url` both equal `http://runners-egress-proxy.arc-runners.svc.cluster.local:<port>`, where the port is `egressProxy.port` of infra/helm/runners/values.yaml;
  - `template.metadata.labels` holds `simpleerp.io/role: runner`;
  - `template.spec.containers` has a container named runner. Its image is `ghcr.io/actions/actions-runner:<tag>` with a tag that is neither empty nor latest. Its env sets HTTPS_PROXY and HTTP_PROXY to the same proxy URL;
  - there is no `containerMode`, or it is not dind;
  - no `privileged: true` appears anywhere;
  - `controllerServiceAccount.namespace` is arc-systems.
- `infra/helm/runners/values/controller.yaml`: `flags.watchSingleNamespace` is arc-runners.
- `infra/helm/runners/Chart.yaml`: the annotation `simpleerp.io/arc-chart-version` is an X.Y.Z version, the one version both upstream charts are installed at.
- Neither values file holds a key named like a credential (password, token, privateKey, at any depth).

Follow AGENT.md, Tests: one class, ClassVar constants, no module-level constant, `typing` generics, never `|`, sentence names. Root: `Path(__file__).resolve().parents[4]`. Write only this file.

### <a id="k09"></a>K09: The runners-cluster Terraform module

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01) | [K11](#k11), [K18](#k18) |

**Files** (only this task may change them in its wave):

- `infra/terraform/modules/runners-cluster/versions.tf`
- `infra/terraform/modules/runners-cluster/variables.tf`
- `infra/terraform/modules/runners-cluster/main.tf`
- `infra/terraform/modules/runners-cluster/outputs.tf`

**Done when:** `terraform -chdir=infra/terraform/modules/runners-cluster init -backend=false -input=false`, `terraform -chdir=infra/terraform/modules/runners-cluster validate` and `terraform -chdir=infra/terraform/modules/runners-cluster test` pass, and `terraform fmt -check -recursive infra/terraform/modules/runners-cluster` passes.

**Brief:**

Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Build the interface module `infra/terraform/modules/runners-cluster/`: the separate, European cluster of the DevOps agents' runners, declared through the existing `network` and `kubernetes-cluster` interface modules. Make the tests of K01, infra/terraform/modules/runners-cluster/tests/runners-cluster.tftest.hcl, pass.

Specifications: D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md, D375 docs/specs/06-decisions/vision/d375-managed-hosting-eu-only.md, D421 docs/specs/06-decisions/technical/d421-infrastructure-cncf.md, design page docs/technical/infrastructure/infrastructure.md, layout D438 docs/specs/06-decisions/technical/d438-repository-layout.md.

What to build:
- `versions.tf`: `required_version = ">= 1.11"`, as the other interface modules have, and no provider;
- `variables.tf`, each variable with a description and validations whose error messages read like those of infra/terraform/modules/network/variables.tf:
  - `cloud` (object {name, region}): name in [ovhcloud, scaleway]; region not blank and European. For ovhcloud the region matches `^(GRA|SBG|RBX|DE|WAW)[0-9]+$` or is EU-WEST-PAR or EU-SOUTH-MIL. For scaleway it is fr-par, nl-ams or pl-waw. Write the condition per cloud inside the validation; no hard-coded list may leak elsewhere;
  - `name`: `^[a-z]([a-z0-9-]{0,53}[a-z0-9])?$`, at most 55 characters;
  - `network_cidr`;
- `main.tf`: `module "network"` (source `../network`, cloud, name `"${var.name}-runners"`, cidr) and `module "kubernetes_cluster"` (source `../kubernetes-cluster`, cloud, the same name, `network = module.network.network`). No helm-release: the cluster's contents are Helm, applied from Git (D420, docs/specs/06-decisions/technical/d420-devops-practice.md);
- `outputs.tf`: `network` and `cluster`, passing the modules' outputs through, with descriptions.

The interface modules hold no resource yet (their resources come with T9 in P2), so this module creates nothing on apply either. Write no credential, backend or provider block. Change no other file.

### <a id="k10"></a>K10: The github-runner-group Terraform module

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K02](#k02) | [K11](#k11), [K18](#k18) |

**Files** (only this task may change them in its wave):

- `infra/terraform/modules/github-runner-group/versions.tf`
- `infra/terraform/modules/github-runner-group/variables.tf`
- `infra/terraform/modules/github-runner-group/main.tf`
- `infra/terraform/modules/github-runner-group/outputs.tf`

**Done when:** `terraform -chdir=infra/terraform/modules/github-runner-group init -backend=false -input=false`, `terraform -chdir=infra/terraform/modules/github-runner-group validate` and `terraform -chdir=infra/terraform/modules/github-runner-group test` pass; `terraform fmt -check -recursive infra/terraform/modules/github-runner-group` passes; `uv run pytest tests/infra/terraform/test_terraform_state_and_credentials.py -n 2` passes.

**Brief:**

Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Build the module `infra/terraform/modules/github-runner-group/`. It declares the GitHub Actions runner group the runners register in, open only to this repository and only to selected workflows taken from a branch, so a job from a fork or an outside pull request never reaches them (acceptance criterion 3). Make the tests of K02, infra/terraform/modules/github-runner-group/tests/github-runner-group.tftest.hcl, pass.

Specifications: D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md, D437 docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md, design page docs/technical/operations/devops.md.

What to build:
- `versions.tf`: `required_version = ">= 1.11"` and required provider `github` (`integrations/github`, constraint `>= 6.0, < 7.0`). No provider block: the provider reads GITHUB_OWNER and its credentials from its environment at apply time;
- `variables.tf`, each with a description and a validation:
  - `name`: lower case letters, digits and hyphens;
  - `repository`: not blank;
  - `workflows`: list(string), at least one item, each matching `^\.github/workflows/[A-Za-z0-9._-]+\.ya?ml$`;
  - `ref`: default `refs/heads/develop`, must match `^refs/heads/[A-Za-z0-9._/-]+$`, so a pull request ref is refused;
- `main.tf`:
  - `data "github_repository" "this" { name = var.repository }`;
  - `resource "github_actions_runner_group" "this"` with name, visibility "selected", `selected_repository_ids = [data.github_repository.this.repo_id]`, `restricted_to_workflows = true`, `selected_workflows = [for workflow in var.workflows : "${data.github_repository.this.full_name}/${workflow}@${var.ref}"]` and `allows_public_repositories = false`;
- `outputs.tf`: `runner_group` = {name, repository = full_name, visibility, restricted_to_workflows, allows_public_repositories, selected_workflows}, with a description.

The module's `.terraform.lock.hcl` is ignored by infra/terraform/.gitignore: do not force it in. Write no credential or literal token, since tests/infra/terraform/test_terraform_state_and_credentials.py scans every `.tf`. Report as a decision the github provider version `terraform init` resolved. Change no other file.

### <a id="k12"></a>K12: The runners chart base: Chart.yaml, values, helpers, helmignore

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K04](#k04) | [K13](#k13), [K14](#k14), [K15](#k15), [K16](#k16), [K17](#k17) |

**Files** (only this task may change them in its wave):

- `infra/helm/runners/Chart.yaml`
- `infra/helm/runners/values.yaml`
- `infra/helm/runners/.helmignore`
- `infra/helm/runners/templates/_helpers.tpl`
- `infra/helm/.helmignore`

**Done when:** `helm lint --strict infra/helm/runners` passes; `uv run pytest tests/infra/helm/runners/test_runners_chart.py tests/infra/helm -n 2 --ignore=tests/infra/helm/runners/test_runners_network_policies.py --ignore=tests/infra/helm/runners/test_runners_egress_proxy.py --ignore=tests/infra/helm/runners/test_runners_helm_tests.py --ignore=tests/infra/helm/runners/test_runners_scale_set_values.py` passes; `bash .github/scripts/check_helm.sh infra/helm abc1234 <scratch dir>` still passes when helm and kubeconform are installed.

**Brief:**

Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Create the base of a new Helm chart `infra/helm/runners/`. It holds what runs in the runners' isolated cluster, apart from the SimpleERP umbrella chart. Make tests/infra/helm/runners/test_runners_chart.py (K04) pass, and keep tests/infra/helm/ passing.

Specifications: D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md, D420 docs/specs/06-decisions/technical/d420-devops-practice.md (cluster contents in Helm, in Git), D421 docs/specs/06-decisions/technical/d421-infrastructure-cncf.md, D437 docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md, design page docs/technical/operations/devops.md.

What to build:
- `Chart.yaml`: apiVersion v2, name runners, a description, type application, version 0.1.0, appVersion 0.1.0, no dependencies. Add annotation `simpleerp.io/arc-chart-version: "X.Y.Z"`: the latest release of the actions-runner-controller charts (gha-runner-scale-set-controller and gha-runner-scale-set, oci://ghcr.io/actions/actions-runner-controller-charts) you can confirm, and report it as a decision.
- `values.yaml`, every key with a comment, in the style of infra/helm/charts/backoffice/values.yaml, and exactly these keys:
  - `clusterDomain: cluster.local` and `controllerNamespace: arc-systems`;
  - `dns.namespace: kube-system`, `dns.podLabels: {k8s-app: kube-dns}`, `dns.port: 53`;
  - `egressProxy.image.repository: envoyproxy/envoy`, `egressProxy.image.tag` (a pinned Envoy release tag `vX.Y.Z` you can confirm, never latest), `egressProxy.image.pullPolicy: IfNotPresent`;
  - `egressProxy.port: 3128`, `egressProxy.replicas: 1`, `egressProxy.resources: {}`;
  - `egressProxy.allowedHosts: [github.com, "*.github.com", "*.githubusercontent.com", ghcr.io]`;
  - `egressProxy.deniedCidrs: [10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16, 169.254.0.0/16, 100.64.0.0/10]`;
  - `aiGateway.host: ""` (empty: no AI gateway allowed until set) and `aiGateway.port: 443`;
  - `tests.image.repository: curlimages/curl`, `tests.image.tag` (pinned, never latest), `tests.image.pullPolicy: IfNotPresent`;
  - `tests.refusedHost: example.com` and `tests.allowedUrl: https://api.github.com`.
  No secret.
- `templates/_helpers.tpl`, with these named templates, which K13, K14 and K15 use:
  - `runners.labels`: app.kubernetes.io/name runners, app.kubernetes.io/instance, app.kubernetes.io/managed-by, helm.sh/chart;
  - `runners.roleKey`: `simpleerp.io/role`;
  - `runners.proxyName`: `<release>-egress-proxy`;
  - `runners.proxyUrl`: `http://<proxyName>.<Release.Namespace>.svc.<clusterDomain>:<egressProxy.port>`;
  - `runners.allowedHosts`: the allowed hosts plus `aiGateway.host` when it is set, one per line, for `splitList` or `fromYaml` use; document its shape in a comment.
- `.helmignore` of the chart: the standard patterns of infra/helm/.helmignore plus `values/` and `README.md`.
- `infra/helm/.helmignore`: add `runners/`, so the umbrella never packages this chart.

The chart is installed as release `runners` in namespace `arc-runners`, and ARC's controller in `arc-systems`. Do not put it under infra/helm/charts/: tests/infra/helm/test_charts.py requires every folder there to be an umbrella dependency with an image. Change no other file.

### <a id="k11"></a>K11: The two runner roots, ovhcloud and scaleway

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K03](#k03), [K09](#k09), [K10](#k10) | [K18](#k18), [K19](#k19) |

**Files** (only this task may change them in its wave):

- `infra/terraform/runners/ovhcloud/versions.tf`
- `infra/terraform/runners/ovhcloud/variables.tf`
- `infra/terraform/runners/ovhcloud/main.tf`
- `infra/terraform/runners/ovhcloud/outputs.tf`
- `infra/terraform/runners/ovhcloud/.terraform.lock.hcl`
- `infra/terraform/runners/scaleway/versions.tf`
- `infra/terraform/runners/scaleway/variables.tf`
- `infra/terraform/runners/scaleway/main.tf`
- `infra/terraform/runners/scaleway/outputs.tf`
- `infra/terraform/runners/scaleway/.terraform.lock.hcl`

**Done when:** For both clouds, `terraform -chdir=infra/terraform/runners/<cloud> init -backend=false -input=false`, `terraform -chdir=infra/terraform/runners/<cloud> validate` and `terraform -chdir=infra/terraform/runners/<cloud> test` pass; `terraform fmt -check -recursive infra/terraform` passes; `uv run pytest tests/infra/terraform -n 2` passes.

**Brief:**

Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Build the two Terraform roots of the runners' isolated European cluster: `infra/terraform/runners/ovhcloud/` and `infra/terraform/runners/scaleway/`. Make these pass: K03's infra/terraform/runners/&lt;cloud>/tests/&lt;cloud>.tftest.hcl and tests/infra/terraform/runners/test_runners_roots.py, and the existing tests/infra/terraform/ suite.

Specifications: D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md, D375 docs/specs/06-decisions/vision/d375-managed-hosting-eu-only.md, D421 docs/specs/06-decisions/technical/d421-infrastructure-cncf.md, D420 docs/specs/06-decisions/technical/d420-devops-practice.md (infrastructure in Terraform, cluster contents in Helm from Git, so no Helm release here), design page docs/technical/infrastructure/infrastructure.md.

What to build in each root, both line-for-line identical except the `clouds/<cloud>` source and the cloud provider entry (as infra/terraform/ovhcloud and infra/terraform/scaleway are):
- `versions.tf`:
  - `required_version = "1.17.2"`, the comment that no backend is declared, and no provider block;
  - required providers: the cloud's (ovh `ovh/ovh` 2.26.0, or scaleway `scaleway/scaleway` 2.93.0, the same as infra/terraform/&lt;cloud>/versions.tf) and `github` (`integrations/github`), pinned to one exact X.Y.Z version within K10's constraint. Use the same version in both roots;
- `variables.tf`: `name`, `region`, `network_cidr`, `runner_group_name`, `repository` and `agent_workflows` (list(string)), each with a description, no default and none sensitive;
- `main.tf`, exactly three modules:
  - `module "cloud"`: source `../../modules/clouds/<cloud>`, region;
  - `module "runners_cluster"`: source `../../modules/runners-cluster`, `cloud = module.cloud.cloud`, name, network_cidr;
  - `module "runner_group"`: source `../../modules/github-runner-group`, `name = var.runner_group_name`, repository, `workflows = var.agent_workflows`;
- `outputs.tf`: `cloud`, `network`, `cluster` and `runner_group`, passing the modules' outputs through, with descriptions;
- `.terraform.lock.hcl`, written by `terraform -chdir=infra/terraform/runners/<cloud> init -backend=false -input=false` and committed. It is not ignored, since only `modules/**` lock files are.

Write no credential, no `.tfvars` and no backend. Change neither the hosting roots infra/terraform/ovhcloud and infra/terraform/scaleway nor the modules. Report the github provider version as a decision.

### <a id="k13"></a>K13: The runners' network policies

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K05](#k05), [K12](#k12) | [K17](#k17), [K19](#k19) |

**Files** (only this task may change them in its wave):

- `infra/helm/runners/templates/networkpolicy-default-deny.yaml`
- `infra/helm/runners/templates/networkpolicy-runner-egress.yaml`
- `infra/helm/runners/templates/networkpolicy-egress-proxy.yaml`

**Done when:** `helm lint --strict infra/helm/runners` passes and `uv run pytest tests/infra/helm/runners/test_runners_network_policies.py tests/infra/helm/runners/test_runners_chart.py -n 2` passes.

**Brief:**

Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Write the three standard Kubernetes NetworkPolicies of the runners chart `infra/helm/runners/`, using the values and helpers of K12 (infra/helm/runners/values.yaml, templates/_helpers.tpl). Runner pods get no outbound access except through the egress proxy, and the proxy only reaches public addresses on the allowed ports. Make tests/infra/helm/runners/test_runners_network_policies.py (K05) pass.

Specifications: D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md ("no outbound access except GitHub and the AI gateway"), REQ-T09-07 docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md, D421 docs/specs/06-decisions/technical/d421-infrastructure-cncf.md (portable: `networking.k8s.io/v1` only, no CNI-specific resource), design page docs/technical/infrastructure/infrastructure.md. This is acceptance criterion 2.

Each policy has `metadata.namespace: {{ .Release.Namespace }}` and the `runners.labels`.
- `networkpolicy-default-deny.yaml`: `<release>-default-deny`, podSelector {}, policyTypes [Ingress, Egress], no rules.
- `networkpolicy-runner-egress.yaml`: `<release>-runner-egress`, selects `simpleerp.io/role: runner`, policyTypes [Egress]. Egress has two rules:
  - DNS: namespaceSelector `kubernetes.io/metadata.name: <dns.namespace>` and podSelector `dns.podLabels`, on UDP and TCP `dns.port`;
  - the proxy: podSelector `simpleerp.io/role: egress-proxy`, on TCP `egressProxy.port`.
  No ipBlock.
- `networkpolicy-egress-proxy.yaml`: `<release>-egress-proxy`, selects `simpleerp.io/role: egress-proxy`, policyTypes [Ingress, Egress].
  - Ingress comes from runner pods and from namespaceSelector `kubernetes.io/metadata.name: <controllerNamespace>`, on TCP `egressProxy.port`. ARC's listeners use the proxy too.
  - Egress goes to the DNS rule above, and to ipBlock 0.0.0.0/0 except `egressProxy.deniedCidrs`, on TCP 443, plus TCP `aiGateway.port` when `aiGateway.host` is set and the port is not 443.

Change no other file. Report a decision for any choice where a reasonable alternative existed.

### <a id="k14"></a>K14: The Envoy egress proxy of the runners

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K06](#k06), [K12](#k12) | [K17](#k17), [K19](#k19) |

**Files** (only this task may change them in its wave):

- `infra/helm/runners/templates/egress-proxy-configmap.yaml`
- `infra/helm/runners/templates/egress-proxy-deployment.yaml`
- `infra/helm/runners/templates/egress-proxy-service.yaml`

**Done when:** `helm lint --strict infra/helm/runners` passes and `uv run pytest tests/infra/helm/runners/test_runners_egress_proxy.py tests/infra/helm/runners/test_runners_chart.py -n 2` passes.

**Brief:**

Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Write the Envoy egress proxy of the runners chart `infra/helm/runners/`, using the values and helpers of K12 (infra/helm/runners/values.yaml, templates/_helpers.tpl). It is an HTTP CONNECT forward proxy that tunnels only to the allowed hosts (GitHub, plus the AI gateway once `aiGateway.host` is set) and answers 403 to everything else. Make tests/infra/helm/runners/test_runners_egress_proxy.py (K06) pass.

Specifications: D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md, D421 docs/specs/06-decisions/technical/d421-infrastructure-cncf.md (Envoy is a CNCF graduated project and runs on any Kubernetes), design page docs/technical/infrastructure/infrastructure.md ("outbound calls ... through controlled egress proxies"). This is acceptance criterion 2.

All three resources are named `runners.proxyName`, carry `runners.labels`, and set `metadata.namespace: {{ .Release.Namespace }}`.
- `egress-proxy-configmap.yaml`: the key `envoy.yaml`. Its listener listens on `egressProxy.port`, with an http_connection_manager. The route_config has:
  - one forwarding virtual host per allowed host (from `runners.allowedHosts`), whose routes match `connect_matcher: {}` and route to a dynamic forward proxy cluster with `upgrade_configs` CONNECT;
  - one catch-all virtual host, domains ["*"], with a `direct_response` of status 403.
  The http_filters are dynamic_forward_proxy then router, and the cluster is a dynamic_forward_proxy with a DNS cache. Strip the port in matching as you see fit: the test compares domains without their `:<port>`. Port restriction is the NetworkPolicy's job (K13).
- `egress-proxy-deployment.yaml`:
  - `egressProxy.replicas`, pod label `simpleerp.io/role: egress-proxy`, image `<repository>:<tag>` and pullPolicy, args `-c /etc/envoy/envoy.yaml`, the ConfigMap mounted read-only, and a checksum annotation of the config;
  - a TCP readiness probe on the port, and resources from values;
  - pod and container security: runAsNonRoot (the image's envoy user, uid 101), allowPrivilegeEscalation false, readOnlyRootFilesystem true (an emptyDir for any writable path Envoy needs), capabilities drop [ALL], seccompProfile RuntimeDefault.
- `egress-proxy-service.yaml`: ClusterIP, port `egressProxy.port`, selecting `simpleerp.io/role: egress-proxy`.

No Secret. Change no other file. Report the Envoy configuration choices (the port matching, the DNS cache) as decisions.

### <a id="k15"></a>K15: The Helm test pods that probe egress from a pod

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K07](#k07), [K12](#k12) | [K17](#k17), [K19](#k19) |

**Files** (only this task may change them in its wave):

- `infra/helm/runners/templates/tests/test-egress-refused.yaml`
- `infra/helm/runners/templates/tests/test-github-reachable.yaml`

**Done when:** `helm lint --strict infra/helm/runners` passes and `uv run pytest tests/infra/helm/runners/test_runners_helm_tests.py tests/infra/helm/runners/test_runners_chart.py -n 2` passes.

**Brief:**

Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Write the two Helm test pods of the runners chart `infra/helm/runners/`. On the real cluster, `helm test runners -n arc-runners` runs them under the runner pods' egress policy. They prove from a pod that any host other than GitHub and the AI gateway is refused, and that GitHub is reached through the proxy. Make tests/infra/helm/runners/test_runners_helm_tests.py (K07) pass.

Specifications: D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md, REQ-T09-07 docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md, D421 docs/specs/06-decisions/technical/d421-infrastructure-cncf.md. This is acceptance criterion 2: "a request to any other host is refused, tested from a pod".

Both pods:
- are named `<release>-test-egress-refused` and `<release>-test-github-reachable`, in `{{ .Release.Namespace }}`, with `runners.labels` plus `simpleerp.io/role: runner`;
- have the annotations `helm.sh/hook: test` and `helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded`;
- have restartPolicy Never and image `tests.image.repository:tag` with its pullPolicy;
- run non-root with allowPrivilegeEscalation false and capabilities drop [ALL];
- run `sh -c` with curl and `--max-time 10`.

`test-egress-refused` fails (exit 1) if `curl --proxy <runners.proxyUrl> https://<tests.refusedHost>` succeeds, or if `curl --noproxy '*' https://<tests.refusedHost>` succeeds, and exits 0 when both are refused. `test-github-reachable` exits 0 only if `curl --fail --proxy <runners.proxyUrl> <tests.allowedUrl>` succeeds.

Change no other file.

### <a id="k16"></a>K16: The Actions Runner Controller values: ephemeral, autoscaled, proxied runners

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K08](#k08), [K12](#k12) | [K17](#k17), [K19](#k19) |

**Files** (only this task may change them in its wave):

- `infra/helm/runners/values/runner-scale-set.yaml`
- `infra/helm/runners/values/controller.yaml`

**Done when:** `uv run pytest tests/infra/helm/runners/test_runners_scale_set_values.py -n 2` passes, and `helm lint --strict infra/helm/runners` still passes.

**Brief:**

Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Write the values files for the upstream Actions Runner Controller charts, installed at the version of the `simpleerp.io/arc-chart-version` annotation of infra/helm/runners/Chart.yaml (K12):
- `helm install arc oci://ghcr.io/actions/actions-runner-controller-charts/gha-runner-scale-set-controller -n arc-systems -f infra/helm/runners/values/controller.yaml`;
- `helm install <runnerScaleSetName> oci://ghcr.io/actions/actions-runner-controller-charts/gha-runner-scale-set -n arc-runners -f infra/helm/runners/values/runner-scale-set.yaml`.

Make tests/infra/helm/runners/test_runners_scale_set_values.py (K08) pass.

Specifications: D437 docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md (self-hosted runners, Actions Runner Controller), D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md (isolated, no fork jobs, no outbound except GitHub and the AI gateway), D421 docs/specs/06-decisions/technical/d421-infrastructure-cncf.md. These are acceptance criteria 1 (a runner pod takes a job and is deleted after it: ARC scale-set runners are ephemeral) and 3.

`values/runner-scale-set.yaml`, every key with a comment:
- `githubConfigUrl: https://github.com/gpbcom`, the organisation of `repo` in .claude/harness.json. It is at organisation level so that the runner group of infra/terraform/modules/github-runner-group applies;
- `githubConfigSecret`: the name of a Secret, `arc-github-app`, that the operator creates from the secret store. No credential here;
- `runnerGroup: simpleerp-devops-agents`, the same as the roots' `runner_group_name`, and `runnerScaleSetName: simpleerp-devops-agents`, the `runs-on` label of the agents' workflows (T1.04);
- `minRunners: 0` and `maxRunners: 1`;
- `proxy.http.url` and `proxy.https.url`: `http://runners-egress-proxy.arc-runners.svc.cluster.local:3128`;
- `controllerServiceAccount` in namespace arc-systems, with the controller chart's service account name for release `arc`;
- `template.metadata.labels`: `simpleerp.io/role: runner`;
- `template.spec`: one container `runner`, image `ghcr.io/actions/actions-runner:<pinned tag you can confirm>`, command ["/home/runner/run.sh"], env HTTPS_PROXY and HTTP_PROXY set to the proxy URL, and a securityContext with allowPrivilegeEscalation false and runAsNonRoot true;
- no containerMode, so no Docker in Docker and nothing privileged.

`values/controller.yaml`: `replicaCount: 1`, `flags.watchSingleNamespace: arc-runners`, `flags.logLevel: info`.

Change no other file. Report the runner image tag and the service account name as decisions.

### <a id="k17"></a>K17: README of the runners chart

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 4 | [K12](#k12), [K13](#k13), [K14](#k14), [K15](#k15), [K16](#k16) | [K20](#k20) |

**Files** (only this task may change them in its wave):

- `infra/helm/runners/README.md`
- `infra/helm/runners/.graphify/graph.svg`
- `infra/helm/runners/.graphify/GRAPH_REPORT.md`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder infra/helm/runners` prints nothing.

**Brief:**

Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Write `infra/helm/runners/README.md` for the new runners chart (TKT-29), using the `readme` skill (.claude/skills/readme/) and its template, with infra/helm/README.md as the model.
- **Header:** a centred title, badges for Helm, Kubernetes, Envoy and Actions Runner Controller, a pitch, and a status callout. The cluster's resources come with T9 in P2, the agents' workflow with T1.04, the GitHub Apps with T1.02.
- **Sections, in order:** 📑 Table of contents, 🔭 Overview, 💼 Business logic, ⚙️ How it works, 🕸️ Code graph, 📁 Structure, Usage, Configuration, Testing, Related documentation.
- **🔭 Overview:** link D438 docs/specs/06-decisions/technical/d438-repository-layout.md.
- **💼 Business logic:** why a company needs agent-written code isolated from production, citing:
  - D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md;
  - D437 docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md;
  - D375 docs/specs/06-decisions/vision/d375-managed-hosting-eu-only.md;
  - D421 docs/specs/06-decisions/technical/d421-infrastructure-cncf.md;
  - D420 docs/specs/06-decisions/technical/d420-devops-practice.md;
  - REQ-T09-07 docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md.
- **⚙️ How it works:** a Mermaid diagram (runner pod → DNS and the egress proxy only → GitHub and the AI gateway; ARC listener and controller in arc-systems). Then the step-by-step mechanism, each step linked to its file: values.yaml, templates/_helpers.tpl, the three networkpolicy-*.yaml, the three egress-proxy-*.yaml, templates/tests/*.yaml, values/runner-scale-set.yaml, values/controller.yaml.
- **Usage:** the install order: the ARC controller with values/controller.yaml in arc-systems, this chart as release `runners` in arc-runners, then the scale set with values/runner-scale-set.yaml, then `helm test runners -n arc-runners`.
- **Configuration:** a table of the values.
- **Testing:** `helm lint --strict infra/helm/runners` and `uv run pytest tests/infra/helm/runners -n 2`.
- **🕸️ Code graph:** draw it with `python3 .claude/scripts/docs/readmes.py graph --folder infra/helm/runners`.

State nothing the code or the specifications do not say (TKT-8). Write in plain British English, with no em dashes.

### <a id="k18"></a>K18: README of infra/terraform

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 4 | [K09](#k09), [K10](#k10), [K11](#k11) | [K20](#k20) |

**Files** (only this task may change them in its wave):

- `infra/terraform/README.md`
- `infra/terraform/.graphify/graph.svg`
- `infra/terraform/.graphify/GRAPH_REPORT.md`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder infra/terraform` prints nothing.

**Brief:**

Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Update `infra/terraform/README.md` for the work of T1.01 (TKT-29), using the `readme` skill (.claude/skills/readme/), keeping its shape and sections. Add:
- the runners' roots `runners/ovhcloud/` and `runners/scaleway/`;
- the modules `modules/runners-cluster/` (the separate cluster, European regions only) and `modules/github-runner-group/` (only this repository and selected workflows on refs/heads/develop, so no job from a fork reaches the runners).

Where:
- the pitch and status: the runners' cluster is declared, and its resources still come with T9;
- 🔭 Overview table;
- 💼 Business logic, citing:
  - D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md;
  - D437 docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md;
  - D375 docs/specs/06-decisions/vision/d375-managed-hosting-eu-only.md;
  - D420 docs/specs/06-decisions/technical/d420-devops-practice.md (cluster contents in Helm: infra/helm/runners);
- the Mermaid diagram and the numbered steps of ⚙️ How it works, each linked to its file;
- the module table;
- 📁 Structure;
- 🔧 Configuration: the github provider reads GITHUB_OWNER and its credentials from the environment;
- ✅ Testing;
- 📖 Related documentation: link Ticket T1.01.

Keep the D438 link (docs/specs/06-decisions/technical/d438-repository-layout.md). Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder infra/terraform`. If it is still empty, keep the `> No code graph:` line. State nothing the code does not do (TKT-8). Write in plain British English, with no em dashes.

### <a id="k19"></a>K19: Infrastructure design page: the runners' cluster today

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 4 | [K11](#k11), [K13](#k13), [K14](#k14), [K15](#k15), [K16](#k16) | none |

**Files** (only this task may change them in its wave):

- `docs/technical/infrastructure/infrastructure.md`

**Done when:** `grep -n 'T1.01' docs/technical/infrastructure/infrastructure.md` finds the paragraph and the Last reviewed line, and every relative link added resolves to an existing file.

**Brief:**

Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Update the "Today" section of the design page docs/technical/infrastructure/infrastructure.md with one short paragraph on the DevOps agents' runners' cluster:
- Terraform: its roots infra/terraform/runners/&lt;cloud> and the modules runners-cluster (EU regions only) and github-runner-group (this repository and selected workflows only);
- Helm: the chart infra/helm/runners, with default-deny network policies, the Envoy egress proxy towards GitHub and the AI gateway only, Helm test pods, and the ARC values for ephemeral runners scaling from 0 to 1.

Link the relevant pages with relative links:
- D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md;
- D437 docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md;
- D421 docs/specs/06-decisions/technical/d421-infrastructure-cncf.md;
- infra/helm/runners/README.md;
- infra/terraform/README.md.

Say that the cluster's resources still come with T9 (REQ-T09-08). Update the "Last reviewed" line to 2026-11-28 (T1.01). Change nothing else, and never a page of docs/specs/. Write in plain British English, with no em dashes.

### <a id="k20"></a>K20: READMEs of infra/helm and infra, and their graphs

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 5 | [K17](#k17), [K18](#k18) | none |

**Files** (only this task may change them in its wave):

- `infra/helm/README.md`
- `infra/helm/.graphify/graph.svg`
- `infra/helm/.graphify/GRAPH_REPORT.md`
- `infra/README.md`
- `infra/.graphify/graph.svg`
- `infra/.graphify/GRAPH_REPORT.md`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder infra/helm` and `python3 .claude/scripts/docs/readmes.py check --folder infra` print nothing, and `uv run pytest tests/layout/test_folder_readmes.py -n 2` passes.

**Brief:**

Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Update the READMEs above the changed folders (TKT-29), using the `readme` skill (.claude/skills/readme/), keeping their shape and the D438 link (docs/specs/06-decisions/technical/d438-repository-layout.md).
- `infra/helm/README.md`:
  - add the runners chart `runners/` (a separate chart for the runners' isolated cluster, ignored by the umbrella through .helmignore), linking infra/helm/runners/README.md;
  - cover the status, 🔭 Overview, 💼 Business logic (D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md, D420 docs/specs/06-decisions/technical/d420-devops-practice.md), the Mermaid diagram, ⚙️ How it works, 📁 Structure and ✅ Testing;
  - redraw with `python3 .claude/scripts/docs/readmes.py graph --folder infra/helm` and update the Code graph prose from the new GRAPH_REPORT.md.
- `infra/README.md`:
  - mention the runners' cluster (Terraform roots infra/terraform/runners, chart infra/helm/runners) in the status, Business logic (D442, D375 docs/specs/06-decisions/vision/d375-managed-hosting-eu-only.md), How it works, its diagram and Structure;
  - redraw with `python3 .claude/scripts/docs/readmes.py graph --folder infra` and update the Code graph prose.

State nothing the code does not do (TKT-8). Write in plain British English, with no em dashes.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Terraform tests of the runners-cluster module",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "infra/terraform/modules/runners-cluster/tests/runners-cluster.tftest.hcl"
    ],
    "brief": "Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Write the `terraform test` file of a new interface module `infra/terraform/modules/runners-cluster/` (built by K09): the separate cluster of the DevOps agents' runners, declared in Terraform and European only.\n\nSpecifications: D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md (a separate, isolated European cluster), D375 docs/specs/06-decisions/vision/d375-managed-hosting-eu-only.md (EU only), D421 docs/specs/06-decisions/technical/d421-infrastructure-cncf.md, design page docs/technical/infrastructure/infrastructure.md (Terraform modules per cloud behind one interface), layout D438 docs/specs/06-decisions/technical/d438-repository-layout.md.\n\nModule interface (K09 implements exactly this):\n- variables: `cloud` (object {name, region}), `name` (string), `network_cidr` (string);\n- it calls `../network` and `../kubernetes-cluster`. Both are named `<name>-runners`;\n- outputs: `network` (the network module's output: cloud, region, name, cidr) and `cluster` (the kubernetes-cluster module's output: cloud, region, name, network);\n- `cloud.name` must be ovhcloud or scaleway. `cloud.region` must be an EU region: for ovhcloud, a code matching GRA, SBG, RBX, DE or WAW followed by digits, or EU-WEST-PAR or EU-SOUTH-MIL; for scaleway, fr-par, nl-ams or pl-waw. Any other region is refused by a validation on `var.cloud`;\n- `name` follows the naming pattern of the other modules (lower case letters, digits and hyphens, starting with a letter, not ending with a hyphen), with at most 55 characters so that `<name>-runners` stays within 63.\n\nMirror the style of infra/terraform/modules/kubernetes-cluster/tests/kubernetes-cluster.tftest.hcl: a top-level `variables` block (cloud {ovhcloud, GRA11}, name simple-erp, network_cidr 10.1.0.0/16), `command = plan` runs and one assert per fact, each with a full-sentence `error_message`. The module has no provider, so declare no mock provider. Runs:\n- the cluster and the network are both named simple-erp-runners;\n- the cluster sits on the network (`output.cluster.network == output.network.name`);\n- the network uses `network_cidr`;\n- both carry the cloud and region given;\n- scaleway fr-par is accepted;\n- these are refused with `expect_failures = [var.cloud]`: ovhcloud BHS5, ovhcloud UK1, ovhcloud US-EAST-VA-1, scaleway us-east-1 and an unknown cloud (aws);\n- these are refused with `expect_failures = [var.name]`: a name with capitals, and a 56-character name.\n\nWrite only this file. The tests are meant to fail until K09 exists.",
    "done_when": "`terraform fmt -check infra/terraform/modules/runners-cluster/tests/runners-cluster.tftest.hcl` passes, and the file holds the runs listed in the brief.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Terraform tests of the github-runner-group module",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "infra/terraform/modules/github-runner-group/tests/github-runner-group.tftest.hcl"
    ],
    "brief": "Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Write the `terraform test` file of a new module `infra/terraform/modules/github-runner-group/` (built by K10). It declares the GitHub Actions runner group the ARC scale set registers in. Only this repository may use the group, and only through selected workflows taken from a branch, so a job from a fork or an outside pull request never reaches these runners.\n\nSpecifications: D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md (\"jobs from forks or outside pull requests never run on these runners\"), D437 docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md (GitHub Actions on self-hosted runners, Actions Runner Controller), design page docs/technical/operations/devops.md.\n\nModule interface (K10 implements exactly this):\n- provider `integrations/github`, no provider block;\n- variables: `name` (the group's name), `repository` (the repository's name, such as SimpleERP), `workflows` (list of workflow paths `.github/workflows/<file>.yml` or `.yaml`, at least one) and `ref` (default `refs/heads/develop`, must start with `refs/heads/`);\n- `data \"github_repository\" \"this\"` with `name = var.repository`;\n- `resource \"github_actions_runner_group\" \"this\"` with visibility `selected`, `selected_repository_ids = [data.github_repository.this.repo_id]`, `restricted_to_workflows = true`, `selected_workflows = [\"<full_name>/<workflow>@<ref>\", ...]` and `allows_public_repositories = false`;\n- output `runner_group`: object {name, repository (the full_name), visibility, restricted_to_workflows, allows_public_repositories, selected_workflows}.\n\nUse `mock_provider \"github\"` with `mock_data \"github_repository\" { defaults = { repo_id = 123, full_name = \"gpbcom/SimpleERP\" } }`. Use top-level variables: name simpleerp-devops-agents, repository SimpleERP, workflows [\".github/workflows/agent.yml\"]. Use `command = plan` runs, one assert per fact, each with a full-sentence `error_message`. Runs:\n- visibility is selected and the only selected repository id is 123;\n- `restricted_to_workflows` is true and `allows_public_repositories` is false;\n- `selected_workflows` is exactly [\"gpbcom/SimpleERP/.github/workflows/agent.yml@refs/heads/develop\"] when `ref` is left at its default;\n- the output carries the same values;\n- these are refused with `expect_failures`: an empty workflow list, a workflow outside `.github/workflows/`, and ref `refs/pull/1/merge` (the ref a pull request's jobs run on).\n\nStyle: infra/terraform/modules/kubernetes-cluster/tests/kubernetes-cluster.tftest.hcl and infra/terraform/ovhcloud/tests/ovhcloud.tftest.hcl (mock_provider). Write only this file.",
    "done_when": "`terraform fmt -check infra/terraform/modules/github-runner-group/tests/github-runner-group.tftest.hcl` passes, and the file holds the runs listed in the brief.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests of the two runner roots",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "infra/terraform/runners/ovhcloud/tests/ovhcloud.tftest.hcl",
      "infra/terraform/runners/scaleway/tests/scaleway.tftest.hcl",
      "tests/infra/terraform/runners/test_runners_roots.py"
    ],
    "brief": "Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Write the tests of two new Terraform roots, `infra/terraform/runners/ovhcloud/` and `infra/terraform/runners/scaleway/` (built by K11). Each declares the runners' isolated European cluster on one cloud, together with the runner group that keeps fork jobs out.\n\nSpecifications: D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md, D375 docs/specs/06-decisions/vision/d375-managed-hosting-eu-only.md, D421 docs/specs/06-decisions/technical/d421-infrastructure-cncf.md, D420 docs/specs/06-decisions/technical/d420-devops-practice.md (infrastructure in Terraform, cluster contents in Helm, so the roots install no Helm release), design page docs/technical/infrastructure/infrastructure.md.\n\nRoot interface (K11 implements exactly this):\n- files `versions.tf`, `variables.tf`, `main.tf`, `outputs.tf`, `.terraform.lock.hcl`, `tests/<cloud>.tftest.hcl`;\n- variables (no defaults): `name`, `region`, `network_cidr`, `runner_group_name`, `repository`, `agent_workflows` (list of strings);\n- `main.tf` holds exactly three modules: `module \"cloud\"` (source `../../modules/clouds/<cloud>`, region), `module \"runners_cluster\"` (source `../../modules/runners-cluster`: cloud, name, network_cidr) and `module \"runner_group\"` (source `../../modules/github-runner-group`: name = runner_group_name, repository, workflows = agent_workflows);\n- outputs: `cloud`, `network`, `cluster` and `runner_group`, each passing through its module's output. The runner group's output is {name, repository, visibility, restricted_to_workflows, allows_public_repositories, selected_workflows};\n- `versions.tf` sets required_version \"1.17.2\". It pins the cloud provider as the hosting root does (ovh/ovh 2.26.0 or scaleway/scaleway 2.93.0, see infra/terraform/ovhcloud/versions.tf) and pins integrations/github to one exact X.Y.Z version. It has no backend and no provider block.\n\n1. Write the two `.tftest.hcl` files, in the style of infra/terraform/ovhcloud/tests/ovhcloud.tftest.hcl. Declare `mock_provider \"ovh\" {}` (or \"scaleway\") and `mock_provider \"github\"` with `mock_data \"github_repository\" { defaults = { repo_id = 123, full_name = \"gpbcom/SimpleERP\" } }`. Set variables: name simple-erp, region GRA11 (ovhcloud) or fr-par (scaleway), network_cidr 10.1.0.0/16, runner_group_name simpleerp-devops-agents, repository SimpleERP, agent_workflows [\".github/workflows/agent.yml\"]. Write one `command = plan` run named `wiring` that asserts:\n   - the cloud is the root's own;\n   - the cluster and the network carry that cloud and `var.region`;\n   - the cluster is named simple-erp-runners and sits on the network;\n   - the network uses `var.network_cidr`;\n   - the runner group carries `var.runner_group_name`, visibility selected, restricted_to_workflows true and allows_public_repositories false;\n   - selected_workflows is [\"gpbcom/SimpleERP/.github/workflows/agent.yml@refs/heads/develop\"].\n2. Write `tests/infra/terraform/runners/test_runners_roots.py`, one class `TestRunnersRoots`. Follow AGENT.md, Tests: constants as ClassVar, nothing at module level, `from __future__ import annotations`, `List`/`Optional` from typing and never `|`. Use infra/terraform tests as a model (tests/infra/terraform/test_terraform_roots.py) but import nothing from them. Test that:\n   - each root holds the four `.tf` files and its committed `.terraform.lock.hcl`;\n   - both roots hold the same file names;\n   - the roots are line-for-line identical once the `clouds/<cloud>` source and the cloud provider entry (its name, source and version) are normalised;\n   - each root's module sources are exactly the three listed above, so no `helm-release`, no `storage`, `registry` or `dns`;\n   - no `.tf` file of these roots holds a `provider \"` block or a `backend` block;\n   - each `versions.tf` pins `integrations/github` to an exact `^\\d+\\.\\d+\\.\\d+$` version and requires Terraform \"1.17.2\";\n   - each lock file names registry.terraform.io/integrations/github.\n\nThe folder tests/infra/terraform/runners/ holds only this file: no `__init__.py`, no helpers.",
    "done_when": "`terraform fmt -check` passes on both `.tftest.hcl` files; `uv run ruff check tests/infra/terraform/runners` and `uv run ruff format --check tests/infra/terraform/runners/test_runners_roots.py` pass; `uv run pytest tests/infra/terraform/runners --collect-only -q` collects the class.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Tests of the runners chart and its isolation from the umbrella",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/infra/helm/runners/test_runners_chart.py"
    ],
    "brief": "Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Write `tests/infra/helm/runners/test_runners_chart.py`, one class `TestRunnersChart`. It tests a new Helm chart `infra/helm/runners/` (base built by K12). The chart holds what runs in the runners' isolated cluster, apart from the SimpleERP umbrella chart `infra/helm`.\n\nSpecifications: D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md (a separate cluster), D420 docs/specs/06-decisions/technical/d420-devops-practice.md (cluster contents in Helm), D421 docs/specs/06-decisions/technical/d421-infrastructure-cncf.md, acceptance criterion 4 of the ticket (`helm lint` passes), design page docs/technical/operations/devops.md.\n\nContract:\n- `infra/helm/runners/Chart.yaml`: apiVersion v2, name runners, type application, version 0.1.0, appVersion 0.1.0, no `dependencies`, and an annotation `simpleerp.io/arc-chart-version` (an X.Y.Z version);\n- `infra/helm/.helmignore` lists `runners/`, so the umbrella never packages it;\n- the chart is installed as release `runners` in namespace `arc-runners`.\n\nTests:\n- the Chart.yaml fields above;\n- the umbrella's .helmignore ignores `runners/`;\n- `infra/helm/runners/values.yaml` holds no key named like a credential (password, token, secret, key, at any depth);\n- run only when `helm` is on the PATH (`pytest.mark.skipif`, as tests/infra/helm/test_rendering.py does):\n  - `helm lint --strict infra/helm/runners` exits 0;\n  - `helm template runners infra/helm/runners --namespace arc-runners` exits 0;\n  - every rendered document that has a `metadata.namespace` has arc-runners;\n  - no Secret and no Ingress is rendered, and no Service is of type LoadBalancer or NodePort;\n  - `helm template simpleerp infra/helm` renders no NetworkPolicy and nothing whose name contains `egress-proxy`, so the runners never leak into the SimpleERP release;\n- run only when `kubeconform` is also on the PATH: the runners render validates with `kubeconform -strict -kubernetes-version 1.33.0`, the version .github/scripts/check_helm.sh uses.\n\nFollow AGENT.md, Tests: one class, ClassVar constants, no module-level constant, no helpers file, `typing` generics, never `|`, sentence names (`test_the_umbrella_never_packages_the_runners_chart`). Locate the repository root from `Path(__file__).resolve().parents[4]`. Write only this file. The folder holds no `__init__.py`.",
    "done_when": "`uv run ruff check tests/infra/helm/runners/test_runners_chart.py` and `uv run ruff format --check tests/infra/helm/runners/test_runners_chart.py` pass, and `uv run pytest tests/infra/helm/runners/test_runners_chart.py --collect-only -q` collects the class.",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Tests of the runners' network policies",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/infra/helm/runners/test_runners_network_policies.py"
    ],
    "brief": "Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Write `tests/infra/helm/runners/test_runners_network_policies.py`, one class `TestRunnersNetworkPolicies`, skipped when `helm` is not on the PATH. It renders `helm template runners infra/helm/runners --namespace arc-runners` (with extra `--set` options where stated) and parses the NetworkPolicies, which K13 builds.\n\nSpecifications: D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md (\"no outbound access except GitHub and the AI gateway\"), REQ-T09-07 docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md, D421 docs/specs/06-decisions/technical/d421-infrastructure-cncf.md (portable: standard Kubernetes NetworkPolicy, no CNI-specific resource), design page docs/technical/infrastructure/infrastructure.md (network policies, controlled egress proxies). This is acceptance criterion 2 of the ticket.\n\nValues contract (K12 writes it in infra/helm/runners/values.yaml):\n- `clusterDomain: cluster.local` and `controllerNamespace: arc-systems`;\n- `dns.namespace: kube-system`, `dns.podLabels: {k8s-app: kube-dns}`, `dns.port: 53`;\n- `egressProxy.port: 3128`;\n- `egressProxy.allowedHosts: [github.com, \"*.github.com\", \"*.githubusercontent.com\", ghcr.io]`;\n- `egressProxy.deniedCidrs: [10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16, 169.254.0.0/16, 100.64.0.0/10]`;\n- `aiGateway.host: \"\"` and `aiGateway.port: 443`.\n\nThe role label key is `simpleerp.io/role`, with value `runner` or `egress-proxy`.\n\nTests:\n- exactly three NetworkPolicies are rendered: runners-default-deny, runners-runner-egress and runners-egress-proxy, all in namespace arc-runners. No other kind of policy (no CiliumNetworkPolicy) is rendered;\n- runners-default-deny: `podSelector` is `{}`, `policyTypes` holds Ingress and Egress, and it has no ingress or egress rule;\n- runners-runner-egress: selects `simpleerp.io/role: runner` and has policyTypes [Egress]. It has exactly two egress rules:\n  - DNS: to `namespaceSelector` `kubernetes.io/metadata.name: kube-system` and `podSelector` `k8s-app: kube-dns`, on UDP 53 and TCP 53;\n  - the proxy: to `podSelector` `simpleerp.io/role: egress-proxy`, on TCP 3128.\n  It has no `ipBlock` anywhere, so a runner reaches nothing directly;\n- runners-egress-proxy: selects `simpleerp.io/role: egress-proxy` and has policyTypes Ingress and Egress.\n  - Ingress comes only from runner pods and from the namespace arc-systems (`kubernetes.io/metadata.name`), on TCP 3128.\n  - Egress goes to DNS, and to `ipBlock` 0.0.0.0/0 whose `except` holds every denied CIDR. With the default values that egress is on TCP 443 only;\n- with `--set aiGateway.host=gateway.example.org --set aiGateway.port=8443` the proxy's egress also allows TCP 8443;\n- with `--set egressProxy.port=3129` both policies use 3129.\n\nFollow AGENT.md, Tests: one class, ClassVar constants, no module-level constant, a small `render` method of its own (as tests/infra/helm/test_rendering.py does; no shared helpers file), `typing` generics, never `|`. Root: `Path(__file__).resolve().parents[4]`. Write only this file.",
    "done_when": "`uv run ruff check tests/infra/helm/runners/test_runners_network_policies.py` and `uv run ruff format --check tests/infra/helm/runners/test_runners_network_policies.py` pass, and `uv run pytest tests/infra/helm/runners/test_runners_network_policies.py --collect-only -q` collects the class.",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "Tests of the runners' egress proxy",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/infra/helm/runners/test_runners_egress_proxy.py"
    ],
    "brief": "Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Write `tests/infra/helm/runners/test_runners_egress_proxy.py`, one class `TestRunnersEgressProxy`, skipped when `helm` is not on the PATH. It renders `helm template runners infra/helm/runners --namespace arc-runners` and checks the Envoy egress proxy (built by K14). The proxy is the only way out of the runners' namespace, and it forwards only to GitHub and the AI gateway.\n\nSpecifications: D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md (\"no outbound access except GitHub and the AI gateway\"), D421 docs/specs/06-decisions/technical/d421-infrastructure-cncf.md (portable CNCF components: Envoy), design page docs/technical/infrastructure/infrastructure.md (\"outbound calls ... through controlled egress proxies\"). This is acceptance criterion 2 of the ticket.\n\nValues contract (infra/helm/runners/values.yaml, K12):\n- `egressProxy.image.repository: envoyproxy/envoy` and `egressProxy.image.tag`, a pinned release tag that is never empty and never latest;\n- `egressProxy.port: 3128` and `egressProxy.replicas: 1`;\n- `egressProxy.allowedHosts: [github.com, \"*.github.com\", \"*.githubusercontent.com\", ghcr.io]`;\n- `aiGateway.host: \"\"` and `aiGateway.port: 443`.\n\nRendered names: Deployment, Service and ConfigMap are all `runners-egress-proxy`. The ConfigMap holds the Envoy configuration under the key `envoy.yaml`.\n\nTests:\n- one Deployment, one Service and one ConfigMap of that name;\n- the Service is ClusterIP, on port 3128, selecting `simpleerp.io/role: egress-proxy`;\n- the Deployment's pod carries `simpleerp.io/role: egress-proxy`, and its image is `envoyproxy/envoy:<tag>` with a tag that is neither empty nor `latest`;\n- the container's securityContext has runAsNonRoot true, allowPrivilegeEscalation false, readOnlyRootFilesystem true and capabilities.drop [ALL];\n- the pod mounts the ConfigMap;\n- parse `envoy.yaml` with yaml.safe_load and walk its listeners. One listener listens on port 3128. A forwarding virtual host is one whose routes all have `match.connect_matcher` and a `route` entry, so it forwards CONNECT tunnels only. A refusing virtual host has domains [\"*\"] and only `direct_response` routes with status 403. There is exactly one refusing virtual host;\n- with the default values, the domains of the forwarding virtual hosts, once a trailing `:<port>` is stripped, are exactly the four allowed hosts;\n- with `--set aiGateway.host=gateway.example.org`, gateway.example.org is added and nothing else;\n- with `--set egressProxy.allowedHosts={example.org}`, the forwarding domains are exactly example.org (the list is the values');\n- the chart renders no Secret.\n\nFollow AGENT.md, Tests: one class, ClassVar constants, no module-level constant, its own small `render` method, `typing` generics, never `|`. Root: `Path(__file__).resolve().parents[4]`. Write only this file.",
    "done_when": "`uv run ruff check tests/infra/helm/runners/test_runners_egress_proxy.py` and `uv run ruff format --check tests/infra/helm/runners/test_runners_egress_proxy.py` pass, and `uv run pytest tests/infra/helm/runners/test_runners_egress_proxy.py --collect-only -q` collects the class.",
    "wave": 1
  },
  {
    "id": "K07",
    "title": "Tests of the Helm test pods that probe egress from a pod",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/infra/helm/runners/test_runners_helm_tests.py"
    ],
    "brief": "Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Write `tests/infra/helm/runners/test_runners_helm_tests.py`, one class `TestRunnersHelmTests`, skipped when `helm` is not on the PATH. Acceptance criterion 2 says \"a request to any other host is refused, tested from a pod\". The chart therefore ships two Helm test pods (`helm.sh/hook: test`, built by K15), which `helm test runners -n arc-runners` runs on the real cluster. These pytest tests check what they render.\n\nSpecifications: D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md, REQ-T09-07 docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md, D421 docs/specs/06-decisions/technical/d421-infrastructure-cncf.md.\n\nValues contract (infra/helm/runners/values.yaml, K12):\n- `tests.image.repository: curlimages/curl` and `tests.image.tag`, pinned, never empty or latest;\n- `tests.refusedHost: example.com` and `tests.allowedUrl: https://api.github.com`;\n- `egressProxy.port: 3128`.\n\nProxy URL: `http://runners-egress-proxy.arc-runners.svc.cluster.local:3128` (release runners, namespace arc-runners, clusterDomain cluster.local).\n\nRender with `helm template runners infra/helm/runners --namespace arc-runners`; test hooks are rendered by default. Tests:\n- exactly two Pods carry the annotation `helm.sh/hook: test`: runners-test-egress-refused and runners-test-github-reachable;\n- both carry `simpleerp.io/role: runner`, so they run under the runners' egress policy;\n- both have restartPolicy Never and a `helm.sh/hook-delete-policy` holding before-hook-creation;\n- both use `curlimages/curl:<tag>` with a tag that is neither empty nor `latest`, and run as non-root;\n- the refused pod's command names `tests.refusedHost` twice: once through the proxy URL, once with no proxy (`--noproxy '*'` or an equivalent). With `--set tests.refusedHost=blocked.example.net` that host replaces it;\n- the reachable pod's command requests `tests.allowedUrl` through the proxy URL.\n\nFollow AGENT.md, Tests: one class, ClassVar constants, no module-level constant, its own small `render` method, `typing` generics, never `|`. Root: `Path(__file__).resolve().parents[4]`. Write only this file.",
    "done_when": "`uv run ruff check tests/infra/helm/runners/test_runners_helm_tests.py` and `uv run ruff format --check tests/infra/helm/runners/test_runners_helm_tests.py` pass, and `uv run pytest tests/infra/helm/runners/test_runners_helm_tests.py --collect-only -q` collects the class.",
    "wave": 1
  },
  {
    "id": "K08",
    "title": "Tests of the Actions Runner Controller values",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/infra/helm/runners/test_runners_scale_set_values.py"
    ],
    "brief": "Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Write `tests/infra/helm/runners/test_runners_scale_set_values.py`, one class `TestRunnersScaleSetValues`, pure YAML with no helm needed. It checks the values files that install the upstream Actions Runner Controller charts, `gha-runner-scale-set-controller` and `gha-runner-scale-set` (written by K16): ephemeral runner pods, autoscaled, behind the egress proxy, registered in the restricted runner group.\n\nSpecifications: D437 docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md (self-hosted runners, Actions Runner Controller), D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md (isolated, no fork jobs), D421 docs/specs/06-decisions/technical/d421-infrastructure-cncf.md. These are acceptance criteria 1 and 3 of the ticket.\n\nContract:\n- `infra/helm/runners/values/runner-scale-set.yaml`:\n  - `githubConfigUrl` is `https://github.com/<owner>`, the organisation of the `repo` of .claude/harness.json (read it in the test, do not hard-code). It is at organisation level so that the runner group applies;\n  - `githubConfigSecret` is a non-empty string, the name of a Secret, never a mapping holding a credential;\n  - `runnerGroup` and `runnerScaleSetName` are non-empty strings;\n  - `minRunners` is 0 and `maxRunners` is 1;\n  - `proxy.http.url` and `proxy.https.url` both equal `http://runners-egress-proxy.arc-runners.svc.cluster.local:<port>`, where the port is `egressProxy.port` of infra/helm/runners/values.yaml;\n  - `template.metadata.labels` holds `simpleerp.io/role: runner`;\n  - `template.spec.containers` has a container named runner. Its image is `ghcr.io/actions/actions-runner:<tag>` with a tag that is neither empty nor latest. Its env sets HTTPS_PROXY and HTTP_PROXY to the same proxy URL;\n  - there is no `containerMode`, or it is not dind;\n  - no `privileged: true` appears anywhere;\n  - `controllerServiceAccount.namespace` is arc-systems.\n- `infra/helm/runners/values/controller.yaml`: `flags.watchSingleNamespace` is arc-runners.\n- `infra/helm/runners/Chart.yaml`: the annotation `simpleerp.io/arc-chart-version` is an X.Y.Z version, the one version both upstream charts are installed at.\n- Neither values file holds a key named like a credential (password, token, privateKey, at any depth).\n\nFollow AGENT.md, Tests: one class, ClassVar constants, no module-level constant, `typing` generics, never `|`, sentence names. Root: `Path(__file__).resolve().parents[4]`. Write only this file.",
    "done_when": "`uv run ruff check tests/infra/helm/runners/test_runners_scale_set_values.py` and `uv run ruff format --check tests/infra/helm/runners/test_runners_scale_set_values.py` pass, and `uv run pytest tests/infra/helm/runners/test_runners_scale_set_values.py --collect-only -q` collects the class.",
    "wave": 1
  },
  {
    "id": "K09",
    "title": "The runners-cluster Terraform module",
    "agent": "implementer",
    "depends_on": [
      "K01"
    ],
    "files": [
      "infra/terraform/modules/runners-cluster/versions.tf",
      "infra/terraform/modules/runners-cluster/variables.tf",
      "infra/terraform/modules/runners-cluster/main.tf",
      "infra/terraform/modules/runners-cluster/outputs.tf"
    ],
    "brief": "Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Build the interface module `infra/terraform/modules/runners-cluster/`: the separate, European cluster of the DevOps agents' runners, declared through the existing `network` and `kubernetes-cluster` interface modules. Make the tests of K01, infra/terraform/modules/runners-cluster/tests/runners-cluster.tftest.hcl, pass.\n\nSpecifications: D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md, D375 docs/specs/06-decisions/vision/d375-managed-hosting-eu-only.md, D421 docs/specs/06-decisions/technical/d421-infrastructure-cncf.md, design page docs/technical/infrastructure/infrastructure.md, layout D438 docs/specs/06-decisions/technical/d438-repository-layout.md.\n\nWhat to build:\n- `versions.tf`: `required_version = \">= 1.11\"`, as the other interface modules have, and no provider;\n- `variables.tf`, each variable with a description and validations whose error messages read like those of infra/terraform/modules/network/variables.tf:\n  - `cloud` (object {name, region}): name in [ovhcloud, scaleway]; region not blank and European. For ovhcloud the region matches `^(GRA|SBG|RBX|DE|WAW)[0-9]+$` or is EU-WEST-PAR or EU-SOUTH-MIL. For scaleway it is fr-par, nl-ams or pl-waw. Write the condition per cloud inside the validation; no hard-coded list may leak elsewhere;\n  - `name`: `^[a-z]([a-z0-9-]{0,53}[a-z0-9])?$`, at most 55 characters;\n  - `network_cidr`;\n- `main.tf`: `module \"network\"` (source `../network`, cloud, name `\"${var.name}-runners\"`, cidr) and `module \"kubernetes_cluster\"` (source `../kubernetes-cluster`, cloud, the same name, `network = module.network.network`). No helm-release: the cluster's contents are Helm, applied from Git (D420, docs/specs/06-decisions/technical/d420-devops-practice.md);\n- `outputs.tf`: `network` and `cluster`, passing the modules' outputs through, with descriptions.\n\nThe interface modules hold no resource yet (their resources come with T9 in P2), so this module creates nothing on apply either. Write no credential, backend or provider block. Change no other file.",
    "done_when": "`terraform -chdir=infra/terraform/modules/runners-cluster init -backend=false -input=false`, `terraform -chdir=infra/terraform/modules/runners-cluster validate` and `terraform -chdir=infra/terraform/modules/runners-cluster test` pass, and `terraform fmt -check -recursive infra/terraform/modules/runners-cluster` passes.",
    "wave": 2
  },
  {
    "id": "K10",
    "title": "The github-runner-group Terraform module",
    "agent": "implementer",
    "depends_on": [
      "K02"
    ],
    "files": [
      "infra/terraform/modules/github-runner-group/versions.tf",
      "infra/terraform/modules/github-runner-group/variables.tf",
      "infra/terraform/modules/github-runner-group/main.tf",
      "infra/terraform/modules/github-runner-group/outputs.tf"
    ],
    "brief": "Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Build the module `infra/terraform/modules/github-runner-group/`. It declares the GitHub Actions runner group the runners register in, open only to this repository and only to selected workflows taken from a branch, so a job from a fork or an outside pull request never reaches them (acceptance criterion 3). Make the tests of K02, infra/terraform/modules/github-runner-group/tests/github-runner-group.tftest.hcl, pass.\n\nSpecifications: D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md, D437 docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md, design page docs/technical/operations/devops.md.\n\nWhat to build:\n- `versions.tf`: `required_version = \">= 1.11\"` and required provider `github` (`integrations/github`, constraint `>= 6.0, < 7.0`). No provider block: the provider reads GITHUB_OWNER and its credentials from its environment at apply time;\n- `variables.tf`, each with a description and a validation:\n  - `name`: lower case letters, digits and hyphens;\n  - `repository`: not blank;\n  - `workflows`: list(string), at least one item, each matching `^\\.github/workflows/[A-Za-z0-9._-]+\\.ya?ml$`;\n  - `ref`: default `refs/heads/develop`, must match `^refs/heads/[A-Za-z0-9._/-]+$`, so a pull request ref is refused;\n- `main.tf`:\n  - `data \"github_repository\" \"this\" { name = var.repository }`;\n  - `resource \"github_actions_runner_group\" \"this\"` with name, visibility \"selected\", `selected_repository_ids = [data.github_repository.this.repo_id]`, `restricted_to_workflows = true`, `selected_workflows = [for workflow in var.workflows : \"${data.github_repository.this.full_name}/${workflow}@${var.ref}\"]` and `allows_public_repositories = false`;\n- `outputs.tf`: `runner_group` = {name, repository = full_name, visibility, restricted_to_workflows, allows_public_repositories, selected_workflows}, with a description.\n\nThe module's `.terraform.lock.hcl` is ignored by infra/terraform/.gitignore: do not force it in. Write no credential or literal token, since tests/infra/terraform/test_terraform_state_and_credentials.py scans every `.tf`. Report as a decision the github provider version `terraform init` resolved. Change no other file.",
    "done_when": "`terraform -chdir=infra/terraform/modules/github-runner-group init -backend=false -input=false`, `terraform -chdir=infra/terraform/modules/github-runner-group validate` and `terraform -chdir=infra/terraform/modules/github-runner-group test` pass; `terraform fmt -check -recursive infra/terraform/modules/github-runner-group` passes; `uv run pytest tests/infra/terraform/test_terraform_state_and_credentials.py -n 2` passes.",
    "wave": 2
  },
  {
    "id": "K12",
    "title": "The runners chart base: Chart.yaml, values, helpers, helmignore",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      "infra/helm/runners/Chart.yaml",
      "infra/helm/runners/values.yaml",
      "infra/helm/runners/.helmignore",
      "infra/helm/runners/templates/_helpers.tpl",
      "infra/helm/.helmignore"
    ],
    "brief": "Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Create the base of a new Helm chart `infra/helm/runners/`. It holds what runs in the runners' isolated cluster, apart from the SimpleERP umbrella chart. Make tests/infra/helm/runners/test_runners_chart.py (K04) pass, and keep tests/infra/helm/ passing.\n\nSpecifications: D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md, D420 docs/specs/06-decisions/technical/d420-devops-practice.md (cluster contents in Helm, in Git), D421 docs/specs/06-decisions/technical/d421-infrastructure-cncf.md, D437 docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md, design page docs/technical/operations/devops.md.\n\nWhat to build:\n- `Chart.yaml`: apiVersion v2, name runners, a description, type application, version 0.1.0, appVersion 0.1.0, no dependencies. Add annotation `simpleerp.io/arc-chart-version: \"X.Y.Z\"`: the latest release of the actions-runner-controller charts (gha-runner-scale-set-controller and gha-runner-scale-set, oci://ghcr.io/actions/actions-runner-controller-charts) you can confirm, and report it as a decision.\n- `values.yaml`, every key with a comment, in the style of infra/helm/charts/backoffice/values.yaml, and exactly these keys:\n  - `clusterDomain: cluster.local` and `controllerNamespace: arc-systems`;\n  - `dns.namespace: kube-system`, `dns.podLabels: {k8s-app: kube-dns}`, `dns.port: 53`;\n  - `egressProxy.image.repository: envoyproxy/envoy`, `egressProxy.image.tag` (a pinned Envoy release tag `vX.Y.Z` you can confirm, never latest), `egressProxy.image.pullPolicy: IfNotPresent`;\n  - `egressProxy.port: 3128`, `egressProxy.replicas: 1`, `egressProxy.resources: {}`;\n  - `egressProxy.allowedHosts: [github.com, \"*.github.com\", \"*.githubusercontent.com\", ghcr.io]`;\n  - `egressProxy.deniedCidrs: [10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16, 169.254.0.0/16, 100.64.0.0/10]`;\n  - `aiGateway.host: \"\"` (empty: no AI gateway allowed until set) and `aiGateway.port: 443`;\n  - `tests.image.repository: curlimages/curl`, `tests.image.tag` (pinned, never latest), `tests.image.pullPolicy: IfNotPresent`;\n  - `tests.refusedHost: example.com` and `tests.allowedUrl: https://api.github.com`.\n  No secret.\n- `templates/_helpers.tpl`, with these named templates, which K13, K14 and K15 use:\n  - `runners.labels`: app.kubernetes.io/name runners, app.kubernetes.io/instance, app.kubernetes.io/managed-by, helm.sh/chart;\n  - `runners.roleKey`: `simpleerp.io/role`;\n  - `runners.proxyName`: `<release>-egress-proxy`;\n  - `runners.proxyUrl`: `http://<proxyName>.<Release.Namespace>.svc.<clusterDomain>:<egressProxy.port>`;\n  - `runners.allowedHosts`: the allowed hosts plus `aiGateway.host` when it is set, one per line, for `splitList` or `fromYaml` use; document its shape in a comment.\n- `.helmignore` of the chart: the standard patterns of infra/helm/.helmignore plus `values/` and `README.md`.\n- `infra/helm/.helmignore`: add `runners/`, so the umbrella never packages this chart.\n\nThe chart is installed as release `runners` in namespace `arc-runners`, and ARC's controller in `arc-systems`. Do not put it under infra/helm/charts/: tests/infra/helm/test_charts.py requires every folder there to be an umbrella dependency with an image. Change no other file.",
    "done_when": "`helm lint --strict infra/helm/runners` passes; `uv run pytest tests/infra/helm/runners/test_runners_chart.py tests/infra/helm -n 2 --ignore=tests/infra/helm/runners/test_runners_network_policies.py --ignore=tests/infra/helm/runners/test_runners_egress_proxy.py --ignore=tests/infra/helm/runners/test_runners_helm_tests.py --ignore=tests/infra/helm/runners/test_runners_scale_set_values.py` passes; `bash .github/scripts/check_helm.sh infra/helm abc1234 <scratch dir>` still passes when helm and kubeconform are installed.",
    "wave": 2
  },
  {
    "id": "K11",
    "title": "The two runner roots, ovhcloud and scaleway",
    "agent": "implementer",
    "depends_on": [
      "K03",
      "K09",
      "K10"
    ],
    "files": [
      "infra/terraform/runners/ovhcloud/versions.tf",
      "infra/terraform/runners/ovhcloud/variables.tf",
      "infra/terraform/runners/ovhcloud/main.tf",
      "infra/terraform/runners/ovhcloud/outputs.tf",
      "infra/terraform/runners/ovhcloud/.terraform.lock.hcl",
      "infra/terraform/runners/scaleway/versions.tf",
      "infra/terraform/runners/scaleway/variables.tf",
      "infra/terraform/runners/scaleway/main.tf",
      "infra/terraform/runners/scaleway/outputs.tf",
      "infra/terraform/runners/scaleway/.terraform.lock.hcl"
    ],
    "brief": "Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Build the two Terraform roots of the runners' isolated European cluster: `infra/terraform/runners/ovhcloud/` and `infra/terraform/runners/scaleway/`. Make these pass: K03's infra/terraform/runners/<cloud>/tests/<cloud>.tftest.hcl and tests/infra/terraform/runners/test_runners_roots.py, and the existing tests/infra/terraform/ suite.\n\nSpecifications: D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md, D375 docs/specs/06-decisions/vision/d375-managed-hosting-eu-only.md, D421 docs/specs/06-decisions/technical/d421-infrastructure-cncf.md, D420 docs/specs/06-decisions/technical/d420-devops-practice.md (infrastructure in Terraform, cluster contents in Helm from Git, so no Helm release here), design page docs/technical/infrastructure/infrastructure.md.\n\nWhat to build in each root, both line-for-line identical except the `clouds/<cloud>` source and the cloud provider entry (as infra/terraform/ovhcloud and infra/terraform/scaleway are):\n- `versions.tf`:\n  - `required_version = \"1.17.2\"`, the comment that no backend is declared, and no provider block;\n  - required providers: the cloud's (ovh `ovh/ovh` 2.26.0, or scaleway `scaleway/scaleway` 2.93.0, the same as infra/terraform/<cloud>/versions.tf) and `github` (`integrations/github`), pinned to one exact X.Y.Z version within K10's constraint. Use the same version in both roots;\n- `variables.tf`: `name`, `region`, `network_cidr`, `runner_group_name`, `repository` and `agent_workflows` (list(string)), each with a description, no default and none sensitive;\n- `main.tf`, exactly three modules:\n  - `module \"cloud\"`: source `../../modules/clouds/<cloud>`, region;\n  - `module \"runners_cluster\"`: source `../../modules/runners-cluster`, `cloud = module.cloud.cloud`, name, network_cidr;\n  - `module \"runner_group\"`: source `../../modules/github-runner-group`, `name = var.runner_group_name`, repository, `workflows = var.agent_workflows`;\n- `outputs.tf`: `cloud`, `network`, `cluster` and `runner_group`, passing the modules' outputs through, with descriptions;\n- `.terraform.lock.hcl`, written by `terraform -chdir=infra/terraform/runners/<cloud> init -backend=false -input=false` and committed. It is not ignored, since only `modules/**` lock files are.\n\nWrite no credential, no `.tfvars` and no backend. Change neither the hosting roots infra/terraform/ovhcloud and infra/terraform/scaleway nor the modules. Report the github provider version as a decision.",
    "done_when": "For both clouds, `terraform -chdir=infra/terraform/runners/<cloud> init -backend=false -input=false`, `terraform -chdir=infra/terraform/runners/<cloud> validate` and `terraform -chdir=infra/terraform/runners/<cloud> test` pass; `terraform fmt -check -recursive infra/terraform` passes; `uv run pytest tests/infra/terraform -n 2` passes.",
    "wave": 3
  },
  {
    "id": "K13",
    "title": "The runners' network policies",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K12"
    ],
    "files": [
      "infra/helm/runners/templates/networkpolicy-default-deny.yaml",
      "infra/helm/runners/templates/networkpolicy-runner-egress.yaml",
      "infra/helm/runners/templates/networkpolicy-egress-proxy.yaml"
    ],
    "brief": "Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Write the three standard Kubernetes NetworkPolicies of the runners chart `infra/helm/runners/`, using the values and helpers of K12 (infra/helm/runners/values.yaml, templates/_helpers.tpl). Runner pods get no outbound access except through the egress proxy, and the proxy only reaches public addresses on the allowed ports. Make tests/infra/helm/runners/test_runners_network_policies.py (K05) pass.\n\nSpecifications: D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md (\"no outbound access except GitHub and the AI gateway\"), REQ-T09-07 docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md, D421 docs/specs/06-decisions/technical/d421-infrastructure-cncf.md (portable: `networking.k8s.io/v1` only, no CNI-specific resource), design page docs/technical/infrastructure/infrastructure.md. This is acceptance criterion 2.\n\nEach policy has `metadata.namespace: {{ .Release.Namespace }}` and the `runners.labels`.\n- `networkpolicy-default-deny.yaml`: `<release>-default-deny`, podSelector {}, policyTypes [Ingress, Egress], no rules.\n- `networkpolicy-runner-egress.yaml`: `<release>-runner-egress`, selects `simpleerp.io/role: runner`, policyTypes [Egress]. Egress has two rules:\n  - DNS: namespaceSelector `kubernetes.io/metadata.name: <dns.namespace>` and podSelector `dns.podLabels`, on UDP and TCP `dns.port`;\n  - the proxy: podSelector `simpleerp.io/role: egress-proxy`, on TCP `egressProxy.port`.\n  No ipBlock.\n- `networkpolicy-egress-proxy.yaml`: `<release>-egress-proxy`, selects `simpleerp.io/role: egress-proxy`, policyTypes [Ingress, Egress].\n  - Ingress comes from runner pods and from namespaceSelector `kubernetes.io/metadata.name: <controllerNamespace>`, on TCP `egressProxy.port`. ARC's listeners use the proxy too.\n  - Egress goes to the DNS rule above, and to ipBlock 0.0.0.0/0 except `egressProxy.deniedCidrs`, on TCP 443, plus TCP `aiGateway.port` when `aiGateway.host` is set and the port is not 443.\n\nChange no other file. Report a decision for any choice where a reasonable alternative existed.",
    "done_when": "`helm lint --strict infra/helm/runners` passes and `uv run pytest tests/infra/helm/runners/test_runners_network_policies.py tests/infra/helm/runners/test_runners_chart.py -n 2` passes.",
    "wave": 3
  },
  {
    "id": "K14",
    "title": "The Envoy egress proxy of the runners",
    "agent": "implementer",
    "depends_on": [
      "K06",
      "K12"
    ],
    "files": [
      "infra/helm/runners/templates/egress-proxy-configmap.yaml",
      "infra/helm/runners/templates/egress-proxy-deployment.yaml",
      "infra/helm/runners/templates/egress-proxy-service.yaml"
    ],
    "brief": "Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Write the Envoy egress proxy of the runners chart `infra/helm/runners/`, using the values and helpers of K12 (infra/helm/runners/values.yaml, templates/_helpers.tpl). It is an HTTP CONNECT forward proxy that tunnels only to the allowed hosts (GitHub, plus the AI gateway once `aiGateway.host` is set) and answers 403 to everything else. Make tests/infra/helm/runners/test_runners_egress_proxy.py (K06) pass.\n\nSpecifications: D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md, D421 docs/specs/06-decisions/technical/d421-infrastructure-cncf.md (Envoy is a CNCF graduated project and runs on any Kubernetes), design page docs/technical/infrastructure/infrastructure.md (\"outbound calls ... through controlled egress proxies\"). This is acceptance criterion 2.\n\nAll three resources are named `runners.proxyName`, carry `runners.labels`, and set `metadata.namespace: {{ .Release.Namespace }}`.\n- `egress-proxy-configmap.yaml`: the key `envoy.yaml`. Its listener listens on `egressProxy.port`, with an http_connection_manager. The route_config has:\n  - one forwarding virtual host per allowed host (from `runners.allowedHosts`), whose routes match `connect_matcher: {}` and route to a dynamic forward proxy cluster with `upgrade_configs` CONNECT;\n  - one catch-all virtual host, domains [\"*\"], with a `direct_response` of status 403.\n  The http_filters are dynamic_forward_proxy then router, and the cluster is a dynamic_forward_proxy with a DNS cache. Strip the port in matching as you see fit: the test compares domains without their `:<port>`. Port restriction is the NetworkPolicy's job (K13).\n- `egress-proxy-deployment.yaml`:\n  - `egressProxy.replicas`, pod label `simpleerp.io/role: egress-proxy`, image `<repository>:<tag>` and pullPolicy, args `-c /etc/envoy/envoy.yaml`, the ConfigMap mounted read-only, and a checksum annotation of the config;\n  - a TCP readiness probe on the port, and resources from values;\n  - pod and container security: runAsNonRoot (the image's envoy user, uid 101), allowPrivilegeEscalation false, readOnlyRootFilesystem true (an emptyDir for any writable path Envoy needs), capabilities drop [ALL], seccompProfile RuntimeDefault.\n- `egress-proxy-service.yaml`: ClusterIP, port `egressProxy.port`, selecting `simpleerp.io/role: egress-proxy`.\n\nNo Secret. Change no other file. Report the Envoy configuration choices (the port matching, the DNS cache) as decisions.",
    "done_when": "`helm lint --strict infra/helm/runners` passes and `uv run pytest tests/infra/helm/runners/test_runners_egress_proxy.py tests/infra/helm/runners/test_runners_chart.py -n 2` passes.",
    "wave": 3
  },
  {
    "id": "K15",
    "title": "The Helm test pods that probe egress from a pod",
    "agent": "implementer",
    "depends_on": [
      "K07",
      "K12"
    ],
    "files": [
      "infra/helm/runners/templates/tests/test-egress-refused.yaml",
      "infra/helm/runners/templates/tests/test-github-reachable.yaml"
    ],
    "brief": "Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Write the two Helm test pods of the runners chart `infra/helm/runners/`. On the real cluster, `helm test runners -n arc-runners` runs them under the runner pods' egress policy. They prove from a pod that any host other than GitHub and the AI gateway is refused, and that GitHub is reached through the proxy. Make tests/infra/helm/runners/test_runners_helm_tests.py (K07) pass.\n\nSpecifications: D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md, REQ-T09-07 docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md, D421 docs/specs/06-decisions/technical/d421-infrastructure-cncf.md. This is acceptance criterion 2: \"a request to any other host is refused, tested from a pod\".\n\nBoth pods:\n- are named `<release>-test-egress-refused` and `<release>-test-github-reachable`, in `{{ .Release.Namespace }}`, with `runners.labels` plus `simpleerp.io/role: runner`;\n- have the annotations `helm.sh/hook: test` and `helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded`;\n- have restartPolicy Never and image `tests.image.repository:tag` with its pullPolicy;\n- run non-root with allowPrivilegeEscalation false and capabilities drop [ALL];\n- run `sh -c` with curl and `--max-time 10`.\n\n`test-egress-refused` fails (exit 1) if `curl --proxy <runners.proxyUrl> https://<tests.refusedHost>` succeeds, or if `curl --noproxy '*' https://<tests.refusedHost>` succeeds, and exits 0 when both are refused. `test-github-reachable` exits 0 only if `curl --fail --proxy <runners.proxyUrl> <tests.allowedUrl>` succeeds.\n\nChange no other file.",
    "done_when": "`helm lint --strict infra/helm/runners` passes and `uv run pytest tests/infra/helm/runners/test_runners_helm_tests.py tests/infra/helm/runners/test_runners_chart.py -n 2` passes.",
    "wave": 3
  },
  {
    "id": "K16",
    "title": "The Actions Runner Controller values: ephemeral, autoscaled, proxied runners",
    "agent": "implementer",
    "depends_on": [
      "K08",
      "K12"
    ],
    "files": [
      "infra/helm/runners/values/runner-scale-set.yaml",
      "infra/helm/runners/values/controller.yaml"
    ],
    "brief": "Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Write the values files for the upstream Actions Runner Controller charts, installed at the version of the `simpleerp.io/arc-chart-version` annotation of infra/helm/runners/Chart.yaml (K12):\n- `helm install arc oci://ghcr.io/actions/actions-runner-controller-charts/gha-runner-scale-set-controller -n arc-systems -f infra/helm/runners/values/controller.yaml`;\n- `helm install <runnerScaleSetName> oci://ghcr.io/actions/actions-runner-controller-charts/gha-runner-scale-set -n arc-runners -f infra/helm/runners/values/runner-scale-set.yaml`.\n\nMake tests/infra/helm/runners/test_runners_scale_set_values.py (K08) pass.\n\nSpecifications: D437 docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md (self-hosted runners, Actions Runner Controller), D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md (isolated, no fork jobs, no outbound except GitHub and the AI gateway), D421 docs/specs/06-decisions/technical/d421-infrastructure-cncf.md. These are acceptance criteria 1 (a runner pod takes a job and is deleted after it: ARC scale-set runners are ephemeral) and 3.\n\n`values/runner-scale-set.yaml`, every key with a comment:\n- `githubConfigUrl: https://github.com/gpbcom`, the organisation of `repo` in .claude/harness.json. It is at organisation level so that the runner group of infra/terraform/modules/github-runner-group applies;\n- `githubConfigSecret`: the name of a Secret, `arc-github-app`, that the operator creates from the secret store. No credential here;\n- `runnerGroup: simpleerp-devops-agents`, the same as the roots' `runner_group_name`, and `runnerScaleSetName: simpleerp-devops-agents`, the `runs-on` label of the agents' workflows (T1.04);\n- `minRunners: 0` and `maxRunners: 1`;\n- `proxy.http.url` and `proxy.https.url`: `http://runners-egress-proxy.arc-runners.svc.cluster.local:3128`;\n- `controllerServiceAccount` in namespace arc-systems, with the controller chart's service account name for release `arc`;\n- `template.metadata.labels`: `simpleerp.io/role: runner`;\n- `template.spec`: one container `runner`, image `ghcr.io/actions/actions-runner:<pinned tag you can confirm>`, command [\"/home/runner/run.sh\"], env HTTPS_PROXY and HTTP_PROXY set to the proxy URL, and a securityContext with allowPrivilegeEscalation false and runAsNonRoot true;\n- no containerMode, so no Docker in Docker and nothing privileged.\n\n`values/controller.yaml`: `replicaCount: 1`, `flags.watchSingleNamespace: arc-runners`, `flags.logLevel: info`.\n\nChange no other file. Report the runner image tag and the service account name as decisions.",
    "done_when": "`uv run pytest tests/infra/helm/runners/test_runners_scale_set_values.py -n 2` passes, and `helm lint --strict infra/helm/runners` still passes.",
    "wave": 3
  },
  {
    "id": "K17",
    "title": "README of the runners chart",
    "agent": "doc-writer",
    "depends_on": [
      "K12",
      "K13",
      "K14",
      "K15",
      "K16"
    ],
    "files": [
      "infra/helm/runners/README.md",
      "infra/helm/runners/.graphify/graph.svg",
      "infra/helm/runners/.graphify/GRAPH_REPORT.md"
    ],
    "brief": "Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Write `infra/helm/runners/README.md` for the new runners chart (TKT-29), using the `readme` skill (.claude/skills/readme/) and its template, with infra/helm/README.md as the model.\n- **Header:** a centred title, badges for Helm, Kubernetes, Envoy and Actions Runner Controller, a pitch, and a status callout. The cluster's resources come with T9 in P2, the agents' workflow with T1.04, the GitHub Apps with T1.02.\n- **Sections, in order:** 📑 Table of contents, 🔭 Overview, 💼 Business logic, ⚙️ How it works, 🕸️ Code graph, 📁 Structure, Usage, Configuration, Testing, Related documentation.\n- **🔭 Overview:** link D438 docs/specs/06-decisions/technical/d438-repository-layout.md.\n- **💼 Business logic:** why a company needs agent-written code isolated from production, citing:\n  - D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md;\n  - D437 docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md;\n  - D375 docs/specs/06-decisions/vision/d375-managed-hosting-eu-only.md;\n  - D421 docs/specs/06-decisions/technical/d421-infrastructure-cncf.md;\n  - D420 docs/specs/06-decisions/technical/d420-devops-practice.md;\n  - REQ-T09-07 docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md.\n- **⚙️ How it works:** a Mermaid diagram (runner pod → DNS and the egress proxy only → GitHub and the AI gateway; ARC listener and controller in arc-systems). Then the step-by-step mechanism, each step linked to its file: values.yaml, templates/_helpers.tpl, the three networkpolicy-*.yaml, the three egress-proxy-*.yaml, templates/tests/*.yaml, values/runner-scale-set.yaml, values/controller.yaml.\n- **Usage:** the install order: the ARC controller with values/controller.yaml in arc-systems, this chart as release `runners` in arc-runners, then the scale set with values/runner-scale-set.yaml, then `helm test runners -n arc-runners`.\n- **Configuration:** a table of the values.\n- **Testing:** `helm lint --strict infra/helm/runners` and `uv run pytest tests/infra/helm/runners -n 2`.\n- **🕸️ Code graph:** draw it with `python3 .claude/scripts/docs/readmes.py graph --folder infra/helm/runners`.\n\nState nothing the code or the specifications do not say (TKT-8). Write in plain British English, with no em dashes.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder infra/helm/runners` prints nothing.",
    "wave": 4
  },
  {
    "id": "K18",
    "title": "README of infra/terraform",
    "agent": "doc-writer",
    "depends_on": [
      "K09",
      "K10",
      "K11"
    ],
    "files": [
      "infra/terraform/README.md",
      "infra/terraform/.graphify/graph.svg",
      "infra/terraform/.graphify/GRAPH_REPORT.md"
    ],
    "brief": "Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Update `infra/terraform/README.md` for the work of T1.01 (TKT-29), using the `readme` skill (.claude/skills/readme/), keeping its shape and sections. Add:\n- the runners' roots `runners/ovhcloud/` and `runners/scaleway/`;\n- the modules `modules/runners-cluster/` (the separate cluster, European regions only) and `modules/github-runner-group/` (only this repository and selected workflows on refs/heads/develop, so no job from a fork reaches the runners).\n\nWhere:\n- the pitch and status: the runners' cluster is declared, and its resources still come with T9;\n- 🔭 Overview table;\n- 💼 Business logic, citing:\n  - D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md;\n  - D437 docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md;\n  - D375 docs/specs/06-decisions/vision/d375-managed-hosting-eu-only.md;\n  - D420 docs/specs/06-decisions/technical/d420-devops-practice.md (cluster contents in Helm: infra/helm/runners);\n- the Mermaid diagram and the numbered steps of ⚙️ How it works, each linked to its file;\n- the module table;\n- 📁 Structure;\n- 🔧 Configuration: the github provider reads GITHUB_OWNER and its credentials from the environment;\n- ✅ Testing;\n- 📖 Related documentation: link Ticket T1.01.\n\nKeep the D438 link (docs/specs/06-decisions/technical/d438-repository-layout.md). Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder infra/terraform`. If it is still empty, keep the `> No code graph:` line. State nothing the code does not do (TKT-8). Write in plain British English, with no em dashes.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder infra/terraform` prints nothing.",
    "wave": 4
  },
  {
    "id": "K19",
    "title": "Infrastructure design page: the runners' cluster today",
    "agent": "doc-writer",
    "depends_on": [
      "K11",
      "K13",
      "K14",
      "K15",
      "K16"
    ],
    "files": [
      "docs/technical/infrastructure/infrastructure.md"
    ],
    "brief": "Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Update the \"Today\" section of the design page docs/technical/infrastructure/infrastructure.md with one short paragraph on the DevOps agents' runners' cluster:\n- Terraform: its roots infra/terraform/runners/<cloud> and the modules runners-cluster (EU regions only) and github-runner-group (this repository and selected workflows only);\n- Helm: the chart infra/helm/runners, with default-deny network policies, the Envoy egress proxy towards GitHub and the AI gateway only, Helm test pods, and the ARC values for ephemeral runners scaling from 0 to 1.\n\nLink the relevant pages with relative links:\n- D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md;\n- D437 docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md;\n- D421 docs/specs/06-decisions/technical/d421-infrastructure-cncf.md;\n- infra/helm/runners/README.md;\n- infra/terraform/README.md.\n\nSay that the cluster's resources still come with T9 (REQ-T09-08). Update the \"Last reviewed\" line to 2026-11-28 (T1.01). Change nothing else, and never a page of docs/specs/. Write in plain British English, with no em dashes.",
    "done_when": "`grep -n 'T1.01' docs/technical/infrastructure/infrastructure.md` finds the paragraph and the Last reviewed line, and every relative link added resolves to an existing file.",
    "wave": 4
  },
  {
    "id": "K20",
    "title": "READMEs of infra/helm and infra, and their graphs",
    "agent": "doc-writer",
    "depends_on": [
      "K17",
      "K18"
    ],
    "files": [
      "infra/helm/README.md",
      "infra/helm/.graphify/graph.svg",
      "infra/helm/.graphify/GRAPH_REPORT.md",
      "infra/README.md",
      "infra/.graphify/graph.svg",
      "infra/.graphify/GRAPH_REPORT.md"
    ],
    "brief": "Ticket T1.01 (docs/tickets/T1.01/TICKET.md). Update the READMEs above the changed folders (TKT-29), using the `readme` skill (.claude/skills/readme/), keeping their shape and the D438 link (docs/specs/06-decisions/technical/d438-repository-layout.md).\n- `infra/helm/README.md`:\n  - add the runners chart `runners/` (a separate chart for the runners' isolated cluster, ignored by the umbrella through .helmignore), linking infra/helm/runners/README.md;\n  - cover the status, 🔭 Overview, 💼 Business logic (D442 docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md, D420 docs/specs/06-decisions/technical/d420-devops-practice.md), the Mermaid diagram, ⚙️ How it works, 📁 Structure and ✅ Testing;\n  - redraw with `python3 .claude/scripts/docs/readmes.py graph --folder infra/helm` and update the Code graph prose from the new GRAPH_REPORT.md.\n- `infra/README.md`:\n  - mention the runners' cluster (Terraform roots infra/terraform/runners, chart infra/helm/runners) in the status, Business logic (D442, D375 docs/specs/06-decisions/vision/d375-managed-hosting-eu-only.md), How it works, its diagram and Structure;\n  - redraw with `python3 .claude/scripts/docs/readmes.py graph --folder infra` and update the Code graph prose.\n\nState nothing the code does not do (TKT-8). Write in plain British English, with no em dashes.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder infra/helm` and `python3 .claude/scripts/docs/readmes.py check --folder infra` print nothing, and `uv run pytest tests/layout/test_folder_readmes.py -n 2` passes.",
    "wave": 5
  }
]
```

</details>
