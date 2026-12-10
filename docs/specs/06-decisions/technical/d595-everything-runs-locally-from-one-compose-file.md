🏠 [Specs](../../README.md) › 📜 [Decisions](../README.md) › ⚙️ [Decisions: Technical](README.md) ›
📜 D595 Everything runs locally with Docker Compose, from one file with profiles

# 📜 D595 Everything runs locally with Docker Compose, from one file with profiles

**Status:** ✅ decided

## Context

[D18](../foundations/d18-installation.md) and [D421](d421-infrastructure-cncf.md) support Docker Compose and Helm from the
same images. On 10 December 2026, in the code review of T1.52, two things were missing:

- **The `devops` service had no Compose stack.** Only its chart started it, so nobody had run its image on a machine. Once
  started, the image answered 500 to every write: its user could not create the data folder.
- **The configurations were spread over several files**: `infra/compose/compose.yaml` for one server, an overlay
  `compose.laptop.yaml` laid over it, and `compose.e2e.yaml` at the root for the tests. The `devops` service would have
  added a fourth.

## Options

- **One Compose file per configuration**, as before: each is short, but the same services are written several times, and a
  person must know which files go together.
- **One file, with variables** for what differs: no service is declared twice, but a person must set the right variables,
  and a forgotten one can open a laptop to its network.
- **One file, with profiles**: the profile alone says what runs.

## Choice

**Everything that is built runs on one machine with Docker Compose, from one file whose profiles switch the
configuration**:

- **Every ticket, from now on.** What a ticket delivers also runs locally with Docker Compose, in the same ticket. A
  service, a front end, a database or a setting that is added to a Helm chart is added to Compose too.
- **Every image of `backend/` and `frontend/` is run by a profile**, with a healthcheck.
- **One file**: `infra/compose/compose.yaml`. No other Compose file and no overlay exists in the repository.
- **A profile switches the configuration**:

  | Profile | Runs |
  | --- | --- |
  | `server` | One company on one server |
  | `laptop` | The same images, published on the loopback address only |
  | `devops` | The closed `devops` service, its console and its database |
  | `e2e` | The images of the commit, for Playwright and the stages |
  | `ai` | Added to `server` or `laptop`: what the AI needs (REQ-T08-01) |

## Decided by

The owner, on 10 December 2026, in the code review of T1.52: "Make sure that T1.51 works in local with docker compose as
well. This MUST be the case for all future work.", then "For the Docker Compose, I want only one file. Use profile to
switch configuration." The owner confirmed that it is a decision to keep and to apply to all future work.

## Consequences

- **Completes [D18](../foundations/d18-installation.md) and [D421](d421-infrastructure-cncf.md)**. In the layout
  of [D438](d438-repository-layout.md), `infra/compose/` holds the one file.
- **T1.52 writes the one file** with the profiles `server`, `laptop` and `devops`, and the tests that hold it: one file, a
  profile for every service, every image built and checked, and the `devops` stack really started.
- **`compose.e2e.yaml` becomes the profile `e2e`** in a harness change of its own, once T1.50 is merged: the harness's checks
  of the running tickets read that file. The same change makes CI start the profile of every image that changes.
- **The harness holds the rule** (TKT-34): a plan that changes an image or a chart also changes the Compose file, or says
  why it need not.
- **T1.53 and T1.54 include their Compose side**: the service reads its database locally as in the cluster, and the volume
  of its files goes.
- Rules out: a second Compose file, an overlay, and a service that only a cluster can run.
- **Assumptions**, the most conservative option where the owner did not say (TKT-8):
  - **A profile has to be named.** Without one, Compose starts nothing: no configuration is a silent default.
  - **The closed service stays out of the open product's profiles**
    ([D388](../vision/d388-hosted-edition-open-core.md)): it is in `devops` and, for its tests, in `e2e`.
  - **What only a cluster has stays in Helm**: network policies, the runners and the autoscaling.
  - **The QA fleet of `qa/` is not concerned**: it is a separate project that tests SimpleERP from outside.

## Related

- [D18 Installation](../foundations/d18-installation.md) and
  [D421 Infrastructure: fully CNCF compatible](d421-infrastructure-cncf.md): Compose and Helm from the same images.
- [REQ-T09-02](../../03-technical/t09-install-backups-and-updates/requirements/req-t09-02-compose-and-helm.md) and
  [REQ-T09-03](../../03-technical/t09-install-backups-and-updates/requirements/req-t09-03-laptop-profile.md): Compose
  and Helm everywhere, and the laptop profile.
- [D593 Data is stored in PostgreSQL, never in files](d593-data-in-postgresql-never-in-files.md): the database that the
  `devops` profile starts.
- [Deployment](../../../technical/infrastructure/deployment.md), the design page
- [P1 DevOps agents](../../00-vision/roadmap/phases/02-p1-devops-agents.md), epic E1.10

---

⬅️ [D594 Every operation an entity supports has its route, and customer data can be deleted](d594-every-supported-operation-has-its-route.md) · ⬆️ [Up](README.md) ·
➡️ [D596 One data model, written in the specifications and enforced by the repositories](d596-one-data-model-enforced-by-the-repositories.md)
