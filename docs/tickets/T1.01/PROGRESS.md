# T1.01: Progress

**Status:** 🟡 Planned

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

## 📝 Events

| Time | Event | By | Result |
| --- | --- | --- | --- |
| 2026-11-28 19:06 | Plan written: 20 tasks, 5 waves | planner | ⏳ Awaiting approval |
| 2026-11-28 19:15 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |
| 2026-11-28 19:37 | Wave 1: 8 of 8 tasks done | workers | ✅ |
| 2026-11-28 19:37 | Integrate (Waves) | integrator | ✅ 8 integrated, 0 blocked, not committed |
| 2026-11-28 19:37 | Wave 2: 3 of 3 tasks done | workers | ✅ |
| 2026-11-28 19:37 | Integrate (Waves) | integrator | ✅ 3 integrated, 0 blocked, not committed |
| 2026-11-28 19:37 | Wave 3: 2 blocking file(s) sent to their owners: infra/terraform/runners/ovhcloud/tests/ovhcloud.tftest.hcl, infra/terraform/runners/scaleway/tests/scaleway.tftest.hcl | workers | 🔁 |
| 2026-11-28 19:37 | Integrate (Waves) | integrator | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-28 19:37 | Wave 3: 5 of 5 tasks done | workers | ✅ |
| 2026-11-28 19:37 | Integrate (Waves) | integrator | ✅ 5 integrated, 0 blocked, not committed |
| 2026-11-28 19:37 | Wave 4: 3 of 3 tasks done | workers | ✅ |
| 2026-11-28 19:37 | Integrate (Waves) | integrator | ✅ 3 integrated, 0 blocked, not committed |
| 2026-11-28 19:37 | Wave 5: 1 of 1 tasks done | workers | ✅ |
| 2026-11-28 19:37 | Integrate (Waves) | integrator | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-28 19:37 | Verify 1 (2 not applicable) | verifier | ✅ passed |
| 2026-11-28 19:37 | Review 1 (full) | reviewer | ⚠️ 2 blocking, 7 follow-ups |
| 2026-11-28 19:37 | Integrate (Review) | integrator | ✅ 2 integrated, 0 blocked, not committed |
| 2026-11-28 19:37 | Stopped: checks failing | verifier | ❌ ruff check: tests/infra/helm/runners/test_runners_scale_set_values.py:148:9 reports 1 error ("Found 1 error. 1 unsafe fix available with `--fix --unsafe-fixes`."). Not an environment problem: the file belongs to the ticket's own changes. |
| 2026-11-28 19:37 | Work left uncommitted in /home/guillaume/Documents/Projects/Others/simple-erp on feature/tickets; /ticket-run T1.01 continues it | workflow | ⚠️ |
| 2026-11-28 19:48 | Verify 1 | verifier | ❌ 1 failures |
| 2026-11-28 19:48 | Integrate (Verify) | integrator | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-28 19:48 | Verify 2 (2 not applicable) | verifier | ✅ passed |
| 2026-11-28 19:48 | Review 1 (full) | reviewer | ⚠️ 1 blocking, 8 follow-ups |
| 2026-11-28 19:48 | Integrate (Review) | integrator | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-28 19:48 | Review 2 (confirm fixes) | reviewer | ✅ 0 blocking, 2 follow-ups |
| 2026-11-28 19:48 | Waiting for the person's code review: nothing is committed or pushed until PLAN.md says **Push:** 🟢 Approved (TKT-18) | workflow | 👀 |
| 2026-11-28 19:52 | Push approved after the code review | 👤 person | 🟢 |
| 2026-11-28 19:52 | Verify 1 (2 not applicable) | verifier | ✅ passed |

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| infra/helm/runners/templates/egress-proxy-configmap.yaml infra/helm/runners/README.md | K14: add a connect_matcher route that returns the 403 direct_response in the refused virtual host. K17: keep the README's 403 claim only once that route is in. |
| infra/helm/runners/values.yaml | Run a real job on the cluster (T9). Then decide whether to allow the specific GitHub results storage hosts, and record the decision. |
| infra/terraform/modules/github-runner-group/main.tf | T1.04: add a check that refuses pull_request_target and workflow_run, triggered by a fork, in any workflow listed in agent_workflows. |
| infra/helm/runners/templates/networkpolicy-runner-egress.yaml | Limit CoreDNS of the runners' cluster to the cluster zone, or point the runners at the proxy's ClusterIP, when the cluster is built (T9). |
| infra/helm/runners/templates/networkpolicy-default-deny.yaml | Add a default deny for arc-systems that allows the API server, DNS and the egress proxy, or document why the controller namespace is trusted. |
| infra/helm/runners/README.md | K17: name the runner group, with a link to infra/terraform/modules/github-runner-group, as what keeps forks out. |
| docs/technical/infrastructure/infrastructure.md | K19: link infra/helm/runners/README.md in the runners paragraph. |
| infra/README.md | Lines 20-22 of the status callout: "The Terraform modules are interfaces with no resource yet" no longer holds for `github-runner-group`, which has a real resource. Say the cloud modules have no resource yet and the runner group is created by the runners' roots. |
| infra/helm/runners/values/runner-scale-set.yaml | `runAsGroup: 1001` is not checked against the image. The ARC examples use group 123 (docker) and `fsGroup: 123`. Confirm the group of the `runner` user of `ghcr.io/actions/actions-runner:2.338.2` when the cluster is built. Also consider `capabilities.drop: [ALL]` and `seccompProfile: RuntimeDefault`, as the proxy and the test pods have. |
| infra/terraform/README.md | The first line of the new Usage paragraph (line 184, 'Applying a cloud root (`ovhcloud/` or `scaleway/`) creates nothing yet, because its modules hold no resource until phase P2.') is longer than 120 characters. Wrap it like the lines around it. Owner: K18 (doc-writer). |
| infra/terraform/README.md | The status callout (lines 22-27) says the runners' cluster resources come 'with ticket T9'. T9 is a technical capability, not a ticket ID. Name the roadmap ticket of phase P2, or write 'in phase P2, under REQ-T09-08' as 'Not built yet' does. Owner: K18 (doc-writer). |

<!-- timings -->
## ⏱️ Timings

Measured from the agents' transcripts by `python3 .claude/scripts/reports/progress.py timings --ticket T1.01` (TKT-10).

| Measure | Value |
| --- | --- |
| 🕒 Ticket started | 2026-11-28 18:52:29 |
| 🕒 Last activity | 2026-11-28 19:52:42 |
| ⏱️ **Overall ticket time** (first start to last activity) | **1h00m12s** |
| 🤖 Time with agents working (sum of runs) | 45m09s |
| ⏸️ Time between runs (approvals, fixes) | 15m03s |
| 🔁 Workflow runs | 4 |
| 🪙 **Tokens consumed** (input, output, cache write, cache read) | **45.07M** |

#### 🪙 Tokens by model

| Model | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- |
| 🟢 haiku | 0k | 277k | 2.24M | 10.20M | **12.72M** |
| 🔵 sonnet | 0k | 298k | 2.29M | 17.01M | **19.60M** |
| 🟣 opus | 0k | 268k | 858k | 11.62M | **12.75M** |
| **All models** | 1k | 844k | 5.39M | 38.83M | **45.07M** |

### 1. ticket-plan · 2026-11-28 18:52:29 to 19:06:42 · ⏱️ 14m13s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 18:52:29 | 18:53:37 | 1m07s | 2 |
| Check | 18:53:37 | 18:53:42 | 0m04s | 1 |
| Plan | 18:53:44 | 19:04:57 | 11m12s | 1 |
| Write | 19:04:58 | 19:06:42 | 1m44s | 2 |

Tokens of this run: 0k · 309k · 955k · 9.18M · **10.45M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T1.01 | 🟢 haiku | 18:52:29 | 18:52:49 | 0m20s | 0k | 0k | 45k | 89k | **134k** |
| ✅ ticket-writer T1.01 | 🔵 sonnet | 18:52:50 | 18:53:37 | 0m46s | 0k | 24k | 209k | 1.74M | **1.97M** |
| ✅ check TICKET.md T1.01 | 🟢 haiku | 18:53:37 | 18:53:42 | 0m04s | 0k | 0k | 43k | 91k | **135k** |
| ✅ planner T1.01 | 🟣 opus | 18:53:44 | 19:04:57 | 11m12s | 0k | 193k | 372k | 6.55M | **7.11M** |
| ✅ scribe T1.01 | 🟢 haiku | 19:04:58 | 19:06:39 | 1m41s | 0k | 90k | 241k | 675k | **1.01M** |
| ✅ check PLAN.md T1.01 | 🟢 haiku | 19:06:39 | 19:06:42 | 0m03s | 0k | 0k | 43k | 46k | **90k** |

### 2. ticket-run · 2026-11-28 19:20:02 to 19:37:24 · ⏱️ 17m22s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 19:20:02 | 19:20:52 | 0m50s | 4 |
| Waves | 19:20:55 | 19:29:40 | 8m44s | 28 |
| Verify | 19:29:41 | 19:31:05 | 1m23s | 1 |
| Review | 19:31:05 | 19:36:57 | 5m51s | 5 |
| Finish | 19:36:57 | 19:37:24 | 0m26s | 1 |

Tokens of this run: 0k · 431k · 2.81M · 22.72M · **25.97M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.01 | 🟢 haiku | 19:20:02 | 19:20:15 | 0m13s | 0k | 7k | 152k | 94k | **254k** |
| ✅ plan check T1.01 | 🟢 haiku | 19:20:15 | 19:20:19 | 0m03s | 0k | 0k | 46k | 91k | **139k** |
| ✅ start rule T1.01 | 🟢 haiku | 19:20:19 | 19:20:38 | 0m19s | 0k | 0k | 46k | 91k | **139k** |
| ✅ integrator prepare T1.01 | 🔵 sonnet | 19:20:39 | 19:20:52 | 0m13s | 0k | 0k | 44k | 100k | **145k** |
| ✅ K01 test-writer | 🔵 sonnet | 19:20:55 | 19:21:40 | 0m44s | 0k | 2k | 48k | 155k | **206k** |
| ✅ K02 test-writer | 🔵 sonnet | 19:20:58 | 19:21:58 | 0m59s | 0k | 7k | 54k | 423k | **486k** |
| ✅ K03 test-writer | 🔵 sonnet | 19:21:01 | 19:22:19 | 1m18s | 0k | 23k | 74k | 611k | **709k** |
| ✅ K04 test-writer | 🔵 sonnet | 19:21:04 | 19:22:12 | 1m07s | 0k | 12k | 63k | 542k | **618k** |
| ✅ K05 test-writer | 🔵 sonnet | 19:21:08 | 19:22:10 | 1m02s | 0k | 19k | 70k | 487k | **578k** |
| ✅ K06 test-writer | 🔵 sonnet | 19:21:12 | 19:22:20 | 1m08s | 0k | 17k | 63k | 541k | **622k** |
| ✅ K07 test-writer | 🔵 sonnet | 19:21:16 | 19:22:03 | 0m47s | 0k | 13k | 60k | 535k | **608k** |
| ✅ K08 test-writer | 🔵 sonnet | 19:21:20 | 19:22:11 | 0m51s | 0k | 21k | 58k | 700k | **780k** |
| ✅ integrator Waves | 🔵 sonnet | 19:22:21 | 19:22:39 | 0m18s | 0k | 1k | 50k | 247k | **299k** |
| ✅ K09 implementer | 🔵 sonnet | 19:22:41 | 19:23:36 | 0m55s | 0k | 15k | 71k | 1.13M | **1.22M** |
| ✅ K10 implementer | 🔵 sonnet | 19:22:43 | 19:23:31 | 0m47s | 0k | 9k | 57k | 766k | **833k** |
| ✅ K12 implementer | 🔵 sonnet | 19:22:44 | 19:23:40 | 0m55s | 0k | 20k | 71k | 844k | **936k** |
| ✅ integrator Waves | 🔵 sonnet | 19:23:41 | 19:23:54 | 0m13s | 0k | 1k | 91k | 153k | **246k** |
| ❌ K11 implementer | 🔵 sonnet | 19:23:56 | 19:24:57 | 1m00s | 0k | 11k | 67k | 1.03M | **1.11M** |
| ✅ K13 implementer | 🔵 sonnet | 19:23:57 | 19:24:44 | 0m46s | 0k | 11k | 66k | 794k | **873k** |
| ✅ K14 implementer | 🔵 sonnet | 19:23:59 | 19:24:57 | 0m58s | 0k | 15k | 68k | 812k | **897k** |
| ✅ K15 implementer | 🔵 sonnet | 19:24:01 | 19:24:47 | 0m46s | 0k | 9k | 63k | 663k | **735k** |
| ✅ K16 implementer | 🔵 sonnet | 19:24:02 | 19:24:48 | 0m45s | 0k | 8k | 61k | 774k | **844k** |
| ✅ K03 test-writer (fix) | 🔵 sonnet | 19:25:00 | 19:25:23 | 0m22s | 0k | 2k | 49k | 311k | **363k** |
| ✅ integrator Waves | 🔵 sonnet | 19:25:24 | 19:25:41 | 0m16s | 0k | 2k | 54k | 410k | **467k** |
| ✅ K11 implementer | 🔵 sonnet | 19:25:44 | 19:26:37 | 0m52s | 0k | 8k | 62k | 721k | **791k** |
| ✅ integrator Waves | 🔵 sonnet | 19:26:39 | 19:26:55 | 0m15s | 0k | 0k | 56k | 251k | **309k** |
| ✅ K17 doc-writer | 🟢 haiku | 19:26:56 | 19:27:58 | 1m02s | 0k | 20k | 96k | 1.04M | **1.16M** |
| ✅ K18 doc-writer | 🟢 haiku | 19:26:58 | 19:28:17 | 1m19s | 0k | 33k | 106k | 1.65M | **1.79M** |
| ✅ K19 doc-writer | 🟢 haiku | 19:26:59 | 19:27:37 | 0m37s | 0k | 15k | 69k | 1.08M | **1.16M** |
| ✅ integrator Waves | 🔵 sonnet | 19:28:18 | 19:28:30 | 0m12s | 0k | 1k | 57k | 252k | **310k** |
| ✅ K20 doc-writer | 🟢 haiku | 19:28:32 | 19:29:31 | 0m58s | 0k | 39k | 122k | 1.27M | **1.44M** |
| ✅ integrator Waves | 🔵 sonnet | 19:29:31 | 19:29:40 | 0m08s | 0k | 0k | 50k | 198k | **249k** |
| ✅ verifier round 1 | 🟢 haiku | 19:29:41 | 19:31:05 | 1m23s | 0k | 0k | 48k | 98k | **146k** |
| ✅ reviewer round 1 | 🟣 opus | 19:31:05 | 19:34:42 | 3m36s | 0k | 41k | 212k | 2.19M | **2.44M** |
| ✅ FIX-K16+K08+K17+K20+K15 implementer (fix) | 🔵 sonnet | 19:34:43 | 19:35:14 | 0m30s | 0k | 2k | 51k | 266k | **320k** |
| ✅ FIX-K18+K19 doc-writer (fix) | 🟢 haiku | 19:34:45 | 19:35:14 | 0m29s | 0k | 7k | 103k | 654k | **765k** |
| ✅ integrator Review | 🔵 sonnet | 19:35:15 | 19:35:29 | 0m14s | 0k | 1k | 52k | 251k | **304k** |
| ✅ verifier after review 1 | 🟢 haiku | 19:35:29 | 19:36:57 | 1m27s | 0k | 1k | 47k | 149k | **198k** |
| ✅ scribe T1.01 | 🟢 haiku | 19:36:57 | 19:37:24 | 0m26s | 0k | 18k | 119k | 337k | **474k** |

### 3. ticket-run · 2026-11-28 19:38:49 to 19:49:34 · ⏱️ 10m45s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 19:38:49 | 19:39:37 | 0m48s | 4 |
| Waves | | | not run | 0 |
| Verify | 19:39:37 | 19:42:44 | 3m06s | 4 |
| Review | 19:42:44 | 19:48:01 | 5m16s | 5 |
| Finish | 19:48:01 | 19:49:34 | 1m33s | 4 |

Tokens of this run: 0k · 91k · 1.22M · 6.00M · **7.30M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.01 | 🟢 haiku | 19:38:49 | 19:39:04 | 0m15s | 0k | 4k | 57k | 255k | **318k** |
| ✅ plan check T1.01 | 🟢 haiku | 19:39:04 | 19:39:08 | 0m03s | 0k | 0k | 47k | 93k | **141k** |
| ✅ start rule T1.01 | 🟢 haiku | 19:39:08 | 19:39:23 | 0m15s | 0k | 0k | 47k | 93k | **141k** |
| ✅ integrator prepare T1.01 | 🔵 sonnet | 19:39:23 | 19:39:37 | 0m13s | 0k | 0k | 46k | 103k | **150k** |
| ✅ verifier round 1 | 🟢 haiku | 19:39:37 | 19:40:57 | 1m19s | 0k | 0k | 49k | 98k | **148k** |
| ✅ K08 test-writer (fix) | 🔵 sonnet | 19:40:59 | 19:41:11 | 0m12s | 0k | 0k | 46k | 153k | **200k** |
| ✅ integrator Verify | 🔵 sonnet | 19:41:13 | 19:41:22 | 0m09s | 0k | 0k | 48k | 149k | **197k** |
| ✅ verifier round 2 | 🟢 haiku | 19:41:22 | 19:42:44 | 1m21s | 0k | 0k | 5k | 140k | **146k** |
| ✅ reviewer round 1 | 🟣 opus | 19:42:44 | 19:45:15 | 2m30s | 0k | 25k | 199k | 2.55M | **2.77M** |
| ✅ K18 doc-writer (fix) | 🟢 haiku | 19:45:17 | 19:45:37 | 0m20s | 0k | 4k | 109k | 418k | **532k** |
| ✅ integrator Review | 🔵 sonnet | 19:45:38 | 19:45:47 | 0m08s | 0k | 0k | 49k | 148k | **198k** |
| ✅ verifier after review 1 | 🟢 haiku | 19:45:47 | 19:47:20 | 1m32s | 0k | 0k | 48k | 97k | **146k** |
| ✅ reviewer round 2 | 🟣 opus | 19:47:21 | 19:48:01 | 0m40s | 0k | 8k | 74k | 338k | **420k** |
| ✅ scribe T1.01 | 🟢 haiku | 19:48:01 | 19:48:32 | 0m30s | 0k | 16k | 131k | 526k | **674k** |
| ✅ explainer T1.01 | 🔵 sonnet | 19:48:01 | 19:49:25 | 1m23s | 0k | 25k | 160k | 637k | **823k** |
| ✅ docs check T1.01 1 | 🟢 haiku | 19:49:25 | 19:49:29 | 0m04s | 0k | 0k | 47k | 93k | **140k** |
| ✅ scribe T1.01 (timings) | 🟢 haiku | 19:49:30 | 19:49:34 | 0m04s | 0k | 0k | 48k | 99k | **148k** |

### 4. ticket-run · 2026-11-28 19:49:53 to 19:52:42 · ⏱️ 2m48s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 19:49:53 | 19:50:47 | 0m53s | 4 |
| Waves | | | not run | 0 |
| Verify | 19:50:47 | 19:52:23 | 1m36s | 1 |
| Review | | | not run | 0 |
| Finish | 19:52:24 | 19:52:42 | 0m18s | 3 |

Tokens of this run: 0k · 12k · 403k · 927k · **1.34M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.01 | 🟢 haiku | 19:49:53 | 19:50:08 | 0m14s | 0k | 7k | 59k | 243k | **310k** |
| ✅ plan check T1.01 | 🟢 haiku | 19:50:08 | 19:50:12 | 0m04s | 0k | 0k | 44k | 93k | **138k** |
| ✅ start rule T1.01 | 🟢 haiku | 19:50:14 | 19:50:30 | 0m16s | 0k | 0k | 44k | 93k | **138k** |
| ✅ integrator prepare T1.01 | 🔵 sonnet | 19:50:33 | 19:50:47 | 0m14s | 0k | 0k | 45k | 101k | **147k** |
| ✅ verifier round 1 | 🟢 haiku | 19:50:47 | 19:52:23 | 1m36s | 0k | 0k | 47k | 96k | **143k** |
| ✅ scribe T1.01 | 🟢 haiku | 19:52:24 | 19:52:32 | 0m08s | 0k | 2k | 76k | 202k | **281k** |
| ✅ docs check T1.01 1 | 🟢 haiku | 19:52:32 | 19:52:37 | 0m05s | 0k | 0k | 44k | 93k | **137k** |
| 🔄 integrator finish T1.01 | 🔵 sonnet | 19:52:40 | 19:52:42 | 0m02s | 0k | 0k | 41k | 4k | **46k** |
<!-- /timings -->
