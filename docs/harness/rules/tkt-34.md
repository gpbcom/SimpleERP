# <a id="tkt-34"></a>TKT-34: Everything runs locally with Docker Compose

A rule of the SimpleERP ticket harness: [all the rules](README.md), and the index every session loads,
[`.claude/rules/tickets.md`](../../../.claude/rules/tickets.md#tkt-34).

**Rule:**

- What a ticket delivers also runs on one machine with Docker Compose, in the same ticket
  ([D595](../../specs/06-decisions/technical/d595-everything-runs-locally-from-one-compose-file.md)).
- There is one Compose file, `infra/compose/compose.yaml`, and its profiles switch the configuration. No ticket adds
  another Compose file or an overlay. `compose.e2e.yaml` is the one left, until it becomes the profile `e2e`.
- A plan whose tasks change an image (a `Dockerfile` of `backend/` or `frontend/`) or a chart (`infra/helm/charts/`,
  its documents aside) has a task that owns `infra/compose/compose.yaml`. When Compose needs no change, the plan says
  why in its assumptions: `No Compose change: <why>`.
- The reviewer checks that the ticket's work starts with Compose, with the variables, users and secrets of its chart. A
  service that only a cluster can run, or a weak `No Compose change`, is a blocking finding.
- Before the person's code review (TKT-18), the main session starts the profile the ticket changes and uses it.

**Why:** T1.06 gave the `devops` service its image on 2026-11-28 and T1.20 its chart on 2026-12-02, and no Compose file
ran it. Started on a machine in the code review of T1.52, on 2026-12-10, the image answered 500 to every write, because
its user could not create the data folder. The tests had all passed, since none started the image, and a cluster would
have failed the same way (L-87). The owner asked that all future work run locally, from one file.

**Check:** `check_plan.py` refuses a plan that changes an image or a chart, owns no `infra/compose/compose.yaml` and
gives no reason, and a plan that adds another Compose file; `tests/harness/check_plan/test_check_plan_compose.py` passes.
