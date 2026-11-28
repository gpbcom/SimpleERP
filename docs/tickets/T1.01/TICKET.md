# T1.01: Isolated runners' cluster

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.01](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-01) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S05](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s05), 15 to 26 Feb 2027: The agents run in the isolated cluster, nothing passes without a maintainer, and a request becomes a USER feature
- **Epic:** [E1.1 Runners, access and approval gates](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the isolated runners, the agents' access and the approval gates (tickets T1.01 to T1.04)

## What it delivers

- The separate European cluster of the runners, declared in Terraform, as [Infrastructure deployment](../../technical/infrastructure/infrastructure.md#target-design-specified-in-gh-2-not-built-yet) (Terraform modules per cloud) and [DevOps](../../technical/operations/devops.md) (infrastructure in Terraform, cluster contents in Helm in a Git repository).
- Actions Runner Controller with ephemeral, autoscaled runner pods, using portable CNCF components only ([D421](../../specs/06-decisions/technical/d421-infrastructure-cncf.md)).
- Network policies with no outbound access except GitHub and the AI gateway.
- No job from a fork or an outside pull request reaches these runners.
- Work in `infra/terraform` and `infra/helm` (the private GitOps repository, [D420](../../specs/06-decisions/technical/d420-devops-practice.md)).

## Features, use cases and business rules

- [📜 D442 The DevOps agents' runners in an isolated cluster](../../specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md): "The runners live in a separate, isolated European cluster, with no outbound access except GitHub and the AI gateway ... jobs from forks or outside pull requests never run on these runners."
- [📜 D437 DevOps agents live in the CI](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md): GitHub Actions workflows run the agents on self-hosted runners (Actions Runner Controller), revised by D442.
- [📜 D375 Managed hosting in the EU only](../../specs/06-decisions/vision/d375-managed-hosting-eu-only.md): the cluster is European.
- [📜 D421 Infrastructure: fully CNCF compatible](../../specs/06-decisions/technical/d421-infrastructure-cncf.md)
- [📜 D420 DevOps practice](../../specs/06-decisions/technical/d420-devops-practice.md)
- [📌 REQ-T09-07 Read-only namespace access](../../specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md): F25 reads only a masked copy, from its isolated cluster (D442).

## Technical pages it builds on

- [🏗️ Infrastructure deployment](../../technical/infrastructure/infrastructure.md): the Terraform skeleton of `infra/terraform` (modules `network`, `kubernetes-cluster`, `helm-release`) that the cluster module builds on.
- [🏗️ DevOps](../../technical/operations/devops.md): Terraform for infrastructure, Helm contents declared in a Git repository (D420).

## Screens touched

- ➖ No screen: the ticket builds infrastructure code and no front end.

## Budgets touched

- The ticket touches no budget.

## Acceptance criteria

1. **Given** a job of this repository, **when** it is queued, **then** a runner pod takes it and is deleted after it. ([📜 D442](../../specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), [📜 D437](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md))
2. **Given** a runner pod, **when** it requests any host other than GitHub and the AI gateway, **then** the request is refused, tested from a pod. ([📜 D442](../../specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), [📌 REQ-T09-07](../../specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md))
3. **Given** a pull request from a fork, **when** it triggers a workflow, **then** it never reaches these runners. ([📜 D442](../../specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md))
4. **Given** the Terraform and Helm work of the ticket, **when** `terraform validate` and `helm lint` run, **then** both pass. ([📜 D421](../../specs/06-decisions/technical/d421-infrastructure-cncf.md))

## Out of scope

- The agents' GitHub Apps and branch protection, see [T1.02](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-02).
- The approval label guard, see [T1.03](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-03).
- The agent workflow on these runners, see [T1.04](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s05).
- The masked copy and its MCP server, see [T1.20](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s06).

## Assumptions

- The roadmap row names no use case or business rule for this ticket: only the decisions and the requirement it cites are linked.
- The private GitOps repository named by the roadmap is outside this repository: the part of the work done here is what lives in `infra/terraform` and `infra/helm`.
- The cloud provider of the isolated cluster is not stated beyond "European"; the existing OVHcloud and Scaleway Terraform modules are taken as the only candidates.
