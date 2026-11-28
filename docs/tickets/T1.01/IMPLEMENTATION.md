# T1.01: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- The runners sit in a separate European cluster, never outside the EU (D375, D442), checked in [`infra/terraform/modules/runners-cluster/variables.tf:18-27`](../../../infra/terraform/modules/runners-cluster/variables.tf#L18-L27).
- A runner reaches only GitHub and the AI gateway, tested from a pod, and a fork's pull request never reaches the runners (acceptance criteria 2 and 3 of [TICKET.md](TICKET.md)).
- Infrastructure is in Terraform and the cluster's contents are in Helm, in Git (D420, D421).
- The cloud modules hold no resource yet: their real resources come with T9 in phase P2 ([PLAN.md](PLAN.md), assumptions).
- Python rules of [`AGENT.md`](../../../AGENT.md) do not apply to HCL and YAML, but the tests of `tests/infra/` still follow them. Every README is redrawn with its graph (TKT-29).
- Charts under `infra/helm/charts/` must be umbrella dependencies with an image, as [`tests/infra/helm/test_charts.py`](../../../tests/infra/helm/test_charts.py) requires.

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | How fork isolation is enforced | A GitHub runner group restricted to workflows at `refs/heads/develop` | A check inside each workflow | Needs an organisation plan that supports it |
| [D2](#d2) | How outbound access by host is limited | NetworkPolicies plus an Envoy CONNECT proxy | CNI-specific FQDN policies | Two layers to keep in step |
| [D3](#d3) | Where the runners' Helm content lives | A separate chart `infra/helm/runners` | A dependency of the umbrella chart | A chart outside the umbrella's checks |
| [D4](#d4) | What Terraform installs in the cluster | The cluster and the runner group only | `helm_release` of ARC and the proxy | GitOps not built yet |
| [D5](#d5) | How "European" is enforced | A list of EU regions per cloud | Trusting the caller's region | List to maintain |
| [D6](#d6) | Runner scaling | 0 to 1 ephemeral runners | A warm pool | First job waits for a pod |
| [D7](#d7) | Runner user | A numeric `runAsUser` | `runAsNonRoot` alone | The uid is not checked against the image |
| [D8](#d8) | The proxy's own egress | Port 443 to any address except private ranges | Host-only trust of Envoy | Ranges are written by hand |
| [D9](#d9) | Terraform README wording | A Usage paragraph that tells what an apply creates | Keeping "nothing to apply" | A longer section |
| [D10](#d10) | Runners' init examples | Two plain commands | A loop over roots | Longer block |

## <a id="d1"></a>D1: How fork isolation is enforced

**Chosen:** the runner group admits one repository and selected workflows pinned to a branch ref · **Where:** [`infra/terraform/modules/github-runner-group/main.tf:5-12`](../../../infra/terraform/modules/github-runner-group/main.tf#L5-L12) · **Source:** PLAN.md, D442

| Option | For | Against |
| --- | --- | --- |
| ✅ Restricted runner group | A fork never reaches the runners, whatever a workflow says; tested with `terraform test` | Assumes `gpbcom` is an organisation whose plan supports it (see the plan assumptions) |
| A check inside the workflow | Needs no organisation feature | Belongs to T1.04, and the workflow of a fork could change it |

**Trade-off:** fork safety depends on GitHub's setting, not on code a fork can edit.

**Revisit when:** T1.04 lands: it should also refuse `pull_request_target` and `workflow_run` ([EXPLAIN.md](EXPLAIN.md) follow-ups).

## <a id="d2"></a>D2: How outbound access by host is limited

**Chosen:** standard NetworkPolicies and an Envoy proxy · **Where:** [`infra/helm/runners/templates/networkpolicy-runner-egress.yaml:14-33`](../../../infra/helm/runners/templates/networkpolicy-runner-egress.yaml#L14-L33), [`infra/helm/runners/templates/egress-proxy-configmap.yaml:31-53`](../../../infra/helm/runners/templates/egress-proxy-configmap.yaml#L31-L53) · **Source:** PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ NetworkPolicy plus Envoy | Works on any CNI (D421); Envoy is a CNCF project | A NetworkPolicy cannot match host names, so the host list lives in Envoy; the catch-all gives 404, not 403 (follow-up) |
| CNI FQDN policies (such as Cilium's) | One layer | Ties the cluster to one CNI; not chosen in the plan |

**Trade-off:** two layers, ports and addresses in the NetworkPolicy, hosts in Envoy.

**Revisit when:** the CNI of the cluster is fixed in phase P2.

## <a id="d3"></a>D3: Where the runners' Helm content lives

**Chosen:** a separate chart, excluded from the umbrella · **Where:** [`infra/helm/.helmignore:19`](../../../infra/helm/.helmignore#L19), [`infra/helm/runners/Chart.yaml`](../../../infra/helm/runners/Chart.yaml) · **Source:** PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ Separate chart | The runners' cluster is another cluster, so it has its own release | CI's `check_helm.sh` lints only the umbrella (follow-up for a `.github` ticket) |
| Under `infra/helm/charts/` | One place | [`tests/infra/helm/test_charts.py`](../../../tests/infra/helm/test_charts.py) requires every folder there to be an umbrella dependency with an image |

**Trade-off:** a chart that CI does not lint yet; the harness and the pytest do.

**Revisit when:** a `.github` ticket adds the chart to the lint script.

## <a id="d4"></a>D4: What Terraform installs in the cluster

**Chosen:** only the cluster and the runner group · **Where:** [`infra/terraform/runners/ovhcloud/main.tf:1-21`](../../../infra/terraform/runners/ovhcloud/main.tf#L1-L21) · **Source:** PLAN.md, D420

| Option | For | Against |
| --- | --- | --- |
| ✅ Terraform for infrastructure, Helm in Git | Follows D420 | The Argo CD applications are not built; GitOps comes with REQ-T09-06 |
| `helm_release` from Terraform | Install in one apply | Breaks D420 and mixes the two layers |

**Trade-off:** the chart is not applied by anything yet.

**Revisit when:** REQ-T09-06 delivers GitOps.

## <a id="d5"></a>D5: How "European" is enforced

**Chosen:** a regex and list per cloud in a validation · **Where:** [`infra/terraform/modules/runners-cluster/variables.tf:18-27`](../../../infra/terraform/modules/runners-cluster/variables.tf#L18-L27) · **Source:** PLAN.md, D375

| Option | For | Against |
| --- | --- | --- |
| ✅ List of EU regions | UK1, BHS and the US regions are refused at plan time | Must be updated when a cloud adds a region |
| No check | Nothing to maintain | An operator could place the cluster outside the EU, against D375 |

**Trade-off:** a hard-coded list in HCL, which the plan marks to be revisited.

**Revisit when:** OVHcloud or Scaleway add EU regions.

## <a id="d6"></a>D6: Runner scaling

**Chosen:** `minRunners` 0, `maxRunners` 1, ephemeral · **Where:** [`infra/helm/runners/values/runner-scale-set.yaml:16-20`](../../../infra/helm/runners/values/runner-scale-set.yaml#L16-L20) · **Source:** PLAN.md (BR-F25-30)

| Option | For | Against |
| --- | --- | --- |
| ✅ 0 to 1 | No idle pod; one run per repository, as BR-F25-30 cited by E1.1 | A job waits for a pod to start |
| A warm pool | Faster start | Idle pods, and more than one run is not wanted |

**Trade-off:** latency for the safest bound.

**Revisit when:** measured job start time is too slow, or BR-F25-30 changes.

## <a id="d7"></a>D7: The runner user

**Chosen:** `runAsNonRoot` with a numeric `runAsUser` · **Where:** [`infra/helm/runners/values/runner-scale-set.yaml:55-60`](../../../infra/helm/runners/values/runner-scale-set.yaml#L55-L60), tested at [`tests/infra/helm/runners/test_runners_scale_set_values.py:144-150`](../../../tests/infra/helm/runners/test_runners_scale_set_values.py#L144-L150) · **Source:** review round 1, blocking finding 1

| Option | For | Against |
| --- | --- | --- |
| ✅ Numeric user | The kubelet can verify non-root when the image names a user | The uid 1001 is not checked against the image yet |
| `runAsNonRoot` alone | Shorter | Kubernetes refuses to start a container whose image runs as a named user |

**Trade-off:** one more value to confirm against the image.

**Revisit when:** T9 deploys the cluster (the `runAsGroup` is a follow-up).

## <a id="d8"></a>D8: The proxy's own egress

**Chosen:** port 443 to any address except private ranges · **Where:** [`infra/helm/runners/templates/networkpolicy-egress-proxy.yaml:39-50`](../../../infra/helm/runners/templates/networkpolicy-egress-proxy.yaml#L39-L50), [`infra/helm/runners/values.yaml:37-42`](../../../infra/helm/runners/values.yaml#L37-L42) · **Source:** read from the diff

| Option | For | Against |
| --- | --- | --- |
| ✅ Deny private ranges | A host that resolves to a private address is still refused; GitHub's addresses change | Ranges are written by hand, IPv4 only (plan assumption) |
| List GitHub's addresses | Tighter | Not stated anywhere in the specifications; open point |

**Trade-off:** hosts are limited by Envoy, addresses only by exclusion.

**Revisit when:** the cluster needs IPv6 or a private range that the runners must reach.

## <a id="d9"></a>D9: Terraform README wording

**Chosen:** the Usage paragraph says applying a cloud root creates nothing and applying a runners' root creates or changes the GitHub runner group · **Where:** [`infra/terraform/README.md:184-188`](../../../infra/terraform/README.md#L184-L188) · **Source:** K18, review round 1 blocking finding 2

| Option | For | Against |
| --- | --- | --- |
| ✅ Rewrite the paragraph | Matches what the roots do | Slightly longer section; line 184 is over 120 characters (follow-up) |
| Keep "nothing to apply" and add a runners' example | Smaller edit | Still false for the runners' roots |
| Remove the Usage section | Nothing to keep true | Loses the init instructions |

**Trade-off:** a longer paragraph for a true one.

**Revisit when:** the cloud modules get resources in P2.

## <a id="d10"></a>D10: Runners' init examples

**Chosen:** a second `init` command beside the ovhcloud one · **Where:** [`infra/terraform/README.md:190-193`](../../../infra/terraform/README.md#L190-L193) · **Source:** K18

| Option | For | Against |
| --- | --- | --- |
| ✅ Two plain commands | Clear for an operator; covers the runners' root | Longer block |
| Only the ovhcloud init | Shorter | Does not cover the root the review flagged |
| A loop over both roots | Compact | Harder to read |

**Trade-off:** readability over brevity.

**Revisit when:** more roots are added.

## 📝 Assumptions behind the choices

- D442, D437, D375, D421, D420 and REQ-T09-07 settle the ticket: supports [D1](#d1) to [D4](#d4).
- OVHcloud and Scaleway only, European regions: supports [D5](#d5).
- The NetworkPolicy limits ports and addresses and Envoy limits hosts: supports [D2](#d2) and [D8](#d8).
- The test pods run as numeric user 100 and group 101: supports [D7](#d7).
