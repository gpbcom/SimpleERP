# T1.01: Review note

**Verdict:** ✅ Approved (round 2, confirming the fixes) · **Branch:** `feature/tickets`

## What changed

- The runners' cluster is declared in Terraform: two roots, `runners/ovhcloud` and `runners/scaleway`, for European regions only. The cluster itself is still a skeleton, as the hosting roots are.
- The runner group is a real `github_actions_runner_group`. It admits one repository and only the selected workflows from `refs/heads/develop`, so a pull request from a fork never reaches the runners.
- The chart `infra/helm/runners` denies all traffic by default. Runners may reach only DNS and an Envoy CONNECT proxy, which allows the GitHub hosts and the AI gateway on port 443, never private address ranges. Two Helm test pods prove this from inside the cluster.
- The runners are ephemeral, scaling from 0 to 1. They run as a numeric non-root user (the round 1 fix) and the scale set names its credentials only through a Secret.
- The Terraform README now says it plainly: applying a cloud root creates nothing yet, and applying a runners' root creates or changes the organisation's runner group.

## Acceptance criteria

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. A job of this repository is taken by a runner pod, which is deleted after it | `tests-evidences/pytest.txt` (`TestRunnersScaleSetValues`, with the numeric `runAsUser` check), `tests-evidences/ruff-check.txt` | ✅ Pass (rendered values; a real job runs once T9 deploys the cluster) |
| 2. A runner pod's request to any host other than GitHub and the AI gateway is refused, tested from a pod | `tests-evidences/pytest.txt` (`TestRunnersNetworkPolicies`, `TestRunnersEgressProxy`, `TestRunnersHelmTests`) | ✅ Pass (rendered; the Helm test runs on a cluster whose CNI enforces NetworkPolicy) |
| 3. A pull request from a fork never reaches these runners | `tests-evidences/terraform-test-infra-terraform-modules-github-runner-group.txt` | ✅ Pass |
| 4. `terraform validate` and `helm lint` pass | `tests-evidences/terraform-validate-*.txt`, `tests-evidences/helm-lint-infra-helm-runners.txt`, `tests-evidences/helm-lint-infra-helm.txt` | ✅ Pass |

## Look at first

- **Fork isolation**, which matters most for safety: `infra/terraform/modules/github-runner-group/main.tf` and `variables.tf`. Check the `selected` visibility, the single repository id, `restricted_to_workflows`, the `@refs/heads/develop` pin, and the `ref` that refuses `refs/pull/...`. This needs `gpbcom` to be an organisation whose plan supports workflow-restricted runner groups.
- **Runner pod security context**: `infra/helm/runners/values/runner-scale-set.yaml` sets `runAsNonRoot` with a numeric `runAsUser`. The test that checks it is `tests/infra/helm/runners/test_runners_scale_set_values.py`.
- **Egress path**: `infra/helm/runners/templates/networkpolicy-*.yaml` and `templates/egress-proxy-configmap.yaml`.
- **What apply does**: the Usage paragraph and status callout of `infra/terraform/README.md`, and `docs/technical/infrastructure/infrastructure.md`. Both say that only the runners' roots create something, the GitHub runner group.
- **No secret**: only the Secret `arc-github-app` is named. The GitHub provider takes its owner and token from the environment.

## Assumptions accepted

- D442, D437, D375, D421, D420 and REQ-T09-07 settle the ticket: accepted, because the roadmap names no use case.
- OVHcloud and Scaleway, European regions only: accepted (D375, REQ-T09-08).
- The pins (ARC 0.15.1, Envoy v1.40.2, curl 8.23.0, runner 2.338.2): accepted as pins. Confirm them against the registries when T9 deploys.
- The NetworkPolicy limits ports and addresses, and Envoy limits hosts: accepted, because a NetworkPolicy cannot match host names.
- The test pods run as numeric user 100 and group 101: accepted.
- The relayed user messages were not acted on: correct (TKT-19).

## Follow-ups

- The Envoy catch-all matches on `prefix: /`, which never matches a CONNECT, so a refused host gets a 404 instead of the 403 the README promises. Add a `connect_matcher` route.
- Runners may need `*.blob.core.windows.net` for logs, artifacts and caches. Confirm on a real job, and have the person decide under D442.
- T1.04 should refuse `pull_request_target` and `workflow_run` in the selected workflows.
- DNS through kube-dns is still a way to send data out. Limit CoreDNS to the cluster zone in T9.
- `arc-systems` has no network policy, so the listener's egress is not limited.
- In the runners README's Business logic, credit the runner group, not the `runs-on` label, with keeping forks out.
- In `infrastructure.md`, link `infra/helm/runners/README.md`.
- `infra/terraform/README.md` line 184 is longer than 120 characters, and its status callout calls T9 a ticket.
