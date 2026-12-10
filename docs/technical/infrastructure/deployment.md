# Deployment

Targets OVHcloud, Scaleway and self-hosted; Terraform by default; Compose and Helm (D18). Compose and Helm are built;
Terraform and the cloud targets are not yet.

## Today

**Compose.** One file, [`compose.yaml`](../../../infra/compose/compose.yaml) of
[`infra/compose/`](../../../infra/compose/README.md), holds every profile: `server` (PostgreSQL, the platform service and
the back office), `laptop`, the same with the ports bound to the loopback address, and `devops`, described below. They
run the images tagged with a commit SHA, and the end-to-end stack of
[`compose.e2e.yaml`](../../../compose.e2e.yaml) runs the same images for the tests. The password of PostgreSQL is read
from a file the operator creates, which git ignores.

The Helm deployment of T0.19 is in `infra/helm/` ([README](../../../infra/helm/README.md)). It is the first step of the
[Helm delivery](../../specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-02-compose-and-helm.md)
(REQ-T09-02), and it installs the images that Compose runs ([D421](../../specs/06-decisions/technical/d421-infrastructure-cncf.md)).

| Part | Where | What it does |
| --- | --- | --- |
| Umbrella chart `simpleerp` | [`Chart.yaml`](../../../infra/helm/Chart.yaml), [`values.yaml`](../../../infra/helm/values.yaml) | Depends on the three charts below, each enabled by a condition. It has no template of its own |
| Chart `platform` | [`charts/platform/values.yaml`](../../../infra/helm/charts/platform/values.yaml) | Installs the platform service, on port 8000 with the probe `/v1/health` |
| Chart `backoffice` | [`charts/backoffice/values.yaml`](../../../infra/helm/charts/backoffice/values.yaml) | Installs the back-office front end, on port 8080 with the probe `/` |
| Chart `devops` | [`charts/devops/values.yaml`](../../../infra/helm/charts/devops/values.yaml) | Installs the closed DevOps service, off by default, with its own PostgreSQL server on a lasting volume, or the address of another one |

**Database of the DevOps service.** The chart `devops` runs its own PostgreSQL server, from the same pinned image as
[`compose.yaml`](../../../infra/compose/compose.yaml), on a volume that outlives the pod. It creates three users: the
owner, which applies the migrations, the service, which the service works with, and the loader, which loads the hosted
companies' source data. The passwords are read from a Kubernetes Secret that the operator creates before the install,
and that the chart never renders; they are mounted as files, and the loader's is never given to the service. Network
policies admit the service's pods alone to the database, and the runners' namespace alone to the service. When
`database.host` names another server, its `database.peers` must be given, since the policy lets the service reach no
other address. The service starts to use this database with T1.53
([D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md),
[REQ-T09-02](../../specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-02-compose-and-helm.md)), and
the operators of T2.08 may replace it. On one machine, the
profile `devops` of [`compose.yaml`](../../../infra/compose/compose.yaml) starts the service, its console and the same
database, with the same users, variables and first-start script as the chart.

There is one chart per image. The images are `ghcr.io/gpbcom/simpleerp-<name>`, the same images as Compose, built by
[`images.yml`](../../../.github/workflows/images.yml) under the prefix `global.image.prefix`. `global.image.tag` is set
to the commit SHA the images were published under. An empty tag falls back to the chart's `appVersion`.

**Values.** Every default is written out in the values files, and none of them is a secret. The devops chart holds
only the name of its Secret, never a password. The services are private:
their Services are `ClusterIP`, and no chart renders an ingress yet, so nothing is exposed outside the cluster. The
`env` maps are empty by default, and the resources, the security contexts, the scheduling and the replica count are
set in the values, ready to be overridden.

**Install.** The command of [`infra/helm/README.md`](../../../infra/helm/README.md) is:

```bash
helm install simpleerp infra/helm --namespace simpleerp --create-namespace --set global.image.tag=<commit SHA>
```

**Check.** The CI job [`helm.yml`](../../../.github/workflows/helm.yml) runs when `infra/helm/` changes. It calls
[`check_helm.sh`](../../../.github/scripts/check_helm.sh), which runs `helm lint --strict` on the umbrella chart and on
each chart, then `helm template` of the whole release, then `kubeconform` in strict mode against the Kubernetes 1.33.0
schemas. The JUnit report is `helm.xml`, kept as the `test-report-helm` artifact, failed runs included, for the release
test report ([D438](../../specs/06-decisions/technical/d438-repository-layout.md) for the layout of `infra/`, and the
[repository layout](../architecture/repository-layout.md)).

## Target design (specified in GH-2, not built yet)

**Targets (D419, D421).** SimpleERP is fully CNCF compatible: it runs on a self-managed Kubernetes and on the managed
Kubernetes of European clouds (for example Scaleway and OVHcloud, D375), with only portable components. Docker Compose
and Helm are both supported everywhere: Compose for one server and the laptop profile, Helm for every Kubernetes, with
the same images. Terraform describes the infrastructure; the details are in
[Infrastructure deployment](infrastructure.md).

Decided in [D419](../../specs/06-decisions/technical/d419-ci-cd-and-registry.md).

Last reviewed: 2026-12-10 (T1.52)
