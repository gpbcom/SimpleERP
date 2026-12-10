# T1.52: PostgreSQL in the DevOps service's chart

**Status:** 🟡 Planned

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md)
- [the Helm deployment](../../technical/infrastructure/deployment.md#today)
- [📌 REQ-T09-02](../../specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-02-compose-and-helm.md)
- [📜 D409](../../specs/06-decisions/technical/d409-storage-choices.md)
- [📜 D408](../../specs/06-decisions/technical/d408-performance-and-profiles.md)
- [🏗️ Storage](../../technical/data/storage.md#target-design-specified-in-gh-2-not-built-yet)
<!-- /ticket:specs -->

## 📝 Events

| Time | Event | By | Result |
| --- | --- | --- | --- |
| 2026-12-10 10:31 | Plan written: 9 tasks, 4 waves | ticket-plan | ⏳ Awaiting approval |
| 2026-12-10 10:40 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |
| 2026-12-10 11:02 | Integrate (Waves) | runner | ✅ 3 integrated, 0 blocked, not committed |
| 2026-12-10 11:02 | Wave 1: 3 of 3 tasks done | workers | ✅ |
| 2026-12-10 11:02 | Integrate (Waves) | runner | ✅ 1 integrated, 0 blocked, not committed |
| 2026-12-10 11:02 | Wave 2: 1 of 1 tasks done | workers | ✅ |
| 2026-12-10 11:02 | Wave 3: 3 of 3 tasks done | workers | ✅ |
| 2026-12-10 11:02 | Integrate (Waves) | runner | ✅ 2 integrated, 0 blocked, not committed |
| 2026-12-10 11:02 | Wave 4: 2 of 2 tasks done | workers | ✅ |
| 2026-12-10 11:02 | Verify 1 (4 not applicable) | verifier | ❌ 1 failures |
| 2026-12-10 11:02 | Integrate (Verify) | runner | ✅ 1 integrated, 0 blocked, not committed |
| 2026-12-10 11:02 | Verify 2 | verifier | ✅ passed |
| 2026-12-10 11:02 | Review 1 (full) | reviewer | ✅ 0 blocking, 10 follow-ups |
| 2026-12-10 11:02 | Waiting for the person's code review: nothing is committed or pushed until PLAN.md says **Push:** 🟢 Approved (TKT-18) | workflow | 👀 |
| 2026-12-10 11:14 | The DevOps service, its console and its database also run locally with Docker Compose (compose.devops.yaml), and its image can write its data folder. README, deployment.md and fixture follow-ups corrected | code review (owner) | ✅ stack started, used and stopped; tests/infra pass |
| 2026-12-10 11:27 | One Compose file: compose.yaml with the profiles server, laptop and devops; compose.laptop.yaml and compose.devops.yaml removed | code review (owner) | ✅ the three profiles started for real; tests/infra pass |
| 2026-12-10 12:24 | Push approved after the code review | 👤 person | 🟢 |
| 2026-12-10 12:24 | Verify 1 | verifier | ✅ passed |

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| infra/helm/README.md | The new command `helm install simpleerp infra/helm ... --set devops.enabled=true` also installs the platform and the back office, because both are enabled by default in infra/helm/values.yaml. The same README and that values file say the DevOps service is never installed with a customer's SimpleERP. Add `--set platform.enabled=false --set backoffice.enabled=false`, or install `infra/helm/charts/devops` on its own. |
| docs/technical/infrastructure/deployment.md | "and the service's pods alone to its own port" is wrong or repeats the clause before it. The service's port admits the runners' namespace, as templates/networkpolicy.yaml shows. Write that the database admits the service's pods alone on its port, and that the service admits only the runners' namespace and reaches only DNS and the database. |
| infra/helm/README.md | The text sends the operator of another server to "the rights of the table in Business logic", but that section has a bullet and no table. State the rights there: the owner owns the database and may create schemas, the service and loader users have LOGIN and CONNECT only, and PUBLIC has no right on the database. |
| infra/helm/README.md | The section says test_devops_chart.py checks the database network policies. It only counts them and checks the service's egress ports. Name the folder tests/infra/helm/devops/database/ (server, connection, network policies, users), and say that test_database_users.py runs the pinned image and is skipped without docker or helm. |
| infra/helm/README.md | "Each user has only the rights of its job" does not hold for the owner, which is the superuser of the chart's own server, as step 9 says. Its password is also mounted in the service's pod for the migrations. Say both in that bullet, so the operator knows that a compromised service pod holds the owner's password. |
| infra/helm/README.md | The three password files are created in the current folder with the default umask, so other users of the machine may read them, and they may sit inside the checkout. Run `umask 077` and work in a `mktemp -d` folder that is removed afterwards. |
| infra/helm/README.md infra/helm/charts/devops/templates/database-configmap.yaml | If create-users.sh fails or the pod is killed during the first start, the volume is no longer empty. The image then skips the script at the restart, and the server becomes ready without the service and loader users. Document the recovery (delete the claim, or create the users by hand), or make the readiness probe depend on the users. |
| tests/infra/helm/devops/database/test_database_users.py | The class-scoped fixture `database` is an instance method, which raises PytestRemovedIn10Warning in tests-evidences/pytest.txt. Put `@classmethod` below `@pytest.fixture(scope="class")` and use `cls`, or move the fixture to a conftest.py. |
| .github/scripts/check_helm.sh | kubeconform validates only the umbrella with its defaults, where devops is off, so the StatefulSet and the other database manifests are never checked against the Kubernetes schemas. In a later ticket, also render the umbrella with devops.enabled=true. |
| infra/helm/charts/devops/values.yaml infra/helm/charts/devops/templates/_helpers.tpl | The storage design asks for TLS between every service, and the chart gives no TLS mode for the database connection. This matters most when database.host names a server outside the cluster. Settle it in T1.53, with the database section of the configuration. |

<!-- timings -->
## ⏱️ Timings

Measured from the agents' transcripts by `python3 .claude/scripts/reports/progress.py timings --ticket T1.52` (TKT-10).

| Measure | Value |
| --- | --- |
| 🕒 Ticket started | 2026-12-10 10:22:57 |
| 🕒 Last activity | 2026-12-10 12:24:16 |
| ⏱️ **Overall ticket time** (first start to last activity) | **2h01m19s** |
| 🤖 Time with agents working (sum of runs) | 41m30s |
| ⏸️ Time between runs (approvals, fixes) | 1h19m48s |
| 🔁 Workflow runs | 3 |
| 🪙 **Tokens consumed** (input, output, cache write, cache read) | **8.34M** |
| 📦 Context of a step's first call (smallest · median · largest) | 27k · 29k · 38k |

#### 🪙 Tokens by model

| Model | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- |
| 🟢 haiku | 0k | 61k | 1.01M | 2.19M | **3.26M** |
| 🔵 sonnet | 0k | 80k | 560k | 2.70M | **3.34M** |
| 🟣 opus | 0k | 64k | 288k | 1.39M | **1.74M** |
| **All models** | 0k | 206k | 1.86M | 6.28M | **8.34M** |

### 1. ticket-plan · 2026-12-10 10:22:57 to 10:31:42 · ⏱️ 8m44s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 10:22:57 | 10:24:08 | 1m10s | 2 |
| Check | 10:24:08 | 10:24:35 | 0m26s | 3 |
| Plan | 10:24:36 | 10:31:20 | 6m44s | 1 |
| Write | 10:31:21 | 10:31:42 | 0m21s | 2 |

Tokens of this run: 0k · 63k · 368k · 1.44M · **1.87M** (input · output · cache write · cache read · total)

| Step | Model | Effort | Turns | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T1.52 | 🟢 haiku | low | 2 | 10:22:57 | 10:23:03 | 0m05s | 0k | 0k | 28k | 30k | **59k** |
| ✅ ticket-writer T1.52 | 🔵 sonnet | medium | 9 | 10:23:03 | 10:24:08 | 1m04s | 0k | 7k | 61k | 386k | **456k** |
| ✅ check TICKET.md T1.52 | 🟢 haiku | low | 2 | 10:24:08 | 10:24:16 | 0m07s | 0k | 0k | 28k | 30k | **60k** |
| ✅ ticket-writer fix T1.52 | 🔵 sonnet | medium | 3 | 10:24:16 | 10:24:28 | 0m11s | 0k | 1k | 31k | 71k | **104k** |
| ✅ check TICKET.md T1.52 | 🟢 haiku | low | 2 | 10:24:28 | 10:24:35 | 0m06s | 0k | 0k | 3k | 55k | **59k** |
| ✅ planner T1.52 | 🟣 opus | high | 10 | 10:24:36 | 10:31:20 | 6m44s | 0k | 50k | 153k | 806k | **1.01M** |
| ✅ write PLAN.md T1.52 | 🟢 haiku | low | 2 | 10:31:21 | 10:31:25 | 0m04s | 0k | 0k | 31k | 27k | **59k** |
| ✅ check PLAN.md T1.52 | 🟢 haiku | low | 2 | 10:31:26 | 10:31:42 | 0m16s | 0k | 1k | 29k | 31k | **62k** |

### 2. ticket-run · 2026-12-10 10:40:35 to 11:04:24 · ⏱️ 23m49s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 10:40:35 | 10:40:59 | 0m23s | 4 |
| Waves | 10:41:01 | 10:48:55 | 7m53s | 13 |
| Verify | 10:48:55 | 11:00:14 | 11m18s | 4 |
| Review | 11:00:14 | 11:02:24 | 2m09s | 1 |
| Finish | 11:02:24 | 11:04:24 | 2m00s | 5 |

Tokens of this run: 0k · 136k · 1.20M · 4.61M · **5.95M** (input · output · cache write · cache read · total)

| Step | Model | Effort | Turns | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.52 | 🟢 haiku | low | 2 | 10:40:35 | 10:40:53 | 0m18s | 0k | 1k | 30k | 31k | **64k** |
| ✅ outline 1/3 T1.52 | 🟢 haiku | low | 2 | 10:40:53 | 10:40:58 | 0m04s | 0k | 0k | 28k | 30k | **60k** |
| ✅ outline 2/3 T1.52 | 🟢 haiku | low | 2 | 10:40:53 | 10:40:59 | 0m05s | 0k | 0k | 28k | 30k | **60k** |
| ✅ outline 3/3 T1.52 | 🟢 haiku | low | 2 | 10:40:54 | 10:40:59 | 0m05s | 0k | 0k | 28k | 30k | **60k** |
| ✅ K01 test-writer | 🔵 sonnet | medium | 7 | 10:41:01 | 10:43:01 | 2m00s | 0k | 22k | 65k | 298k | **386k** |
| ✅ K02 test-writer | 🔵 sonnet | medium | 4 | 10:41:02 | 10:41:38 | 0m35s | 0k | 3k | 41k | 118k | **163k** |
| ✅ K03 test-writer | 🔵 sonnet | medium | 7 | 10:41:04 | 10:42:21 | 1m17s | 0k | 10k | 43k | 253k | **307k** |
| ✅ integrate Waves | 🟢 haiku | low | 2 | 10:43:04 | 10:43:16 | 0m12s | 0k | 0k | 28k | 30k | **59k** |
| ✅ K04 implementer | 🔵 sonnet | medium | 9 | 10:43:18 | 10:44:12 | 0m53s | 0k | 6k | 42k | 327k | **376k** |
| ✅ integrate Waves | 🟢 haiku | low | 2 | 10:44:14 | 10:44:30 | 0m16s | 0k | 0k | 28k | 30k | **60k** |
| ✅ K05 implementer | 🔵 sonnet | medium | 8 | 10:44:33 | 10:45:52 | 1m19s | 0k | 8k | 52k | 330k | **391k** |
| ✅ K06 implementer | 🔵 sonnet | medium | 6 | 10:44:35 | 10:45:25 | 0m49s | 0k | 2k | 37k | 194k | **234k** |
| ✅ K07 implementer | 🔵 sonnet | medium | 7 | 10:44:38 | 10:45:23 | 0m45s | 0k | 2k | 38k | 242k | **283k** |
| ✅ integrate Waves | 🟢 haiku | low | 2 | 10:45:54 | 10:46:11 | 0m16s | 0k | 0k | 28k | 30k | **60k** |
| ✅ K08 doc-writer | 🟢 haiku | low | 13 | 10:46:12 | 10:48:22 | 2m09s | 0k | 28k | 87k | 766k | **882k** |
| ✅ K09 doc-writer | 🟢 haiku | low | 11 | 10:46:14 | 10:48:44 | 2m30s | 0k | 5k | 49k | 419k | **474k** |
| ✅ integrate Waves | 🟢 haiku | low | 2 | 10:48:45 | 10:48:55 | 0m09s | 0k | 0k | 28k | 31k | **60k** |
| 🔁 verifier round 1 | 🟢 haiku | low | 2 | 10:48:55 | 10:54:01 | 5m06s | 0k | 0k | 34k | 30k | **65k** |
| ✅ K03 test-writer (fix) | 🔵 sonnet | medium | 3 | 10:54:03 | 10:54:26 | 0m23s | 0k | 1k | 35k | 75k | **111k** |
| ✅ integrate Verify | 🟢 haiku | low | 2 | 10:54:28 | 10:54:38 | 0m09s | 0k | 0k | 28k | 31k | **60k** |
| ✅ verifier round 2 | 🟢 haiku | low | 3 | 10:54:38 | 11:00:14 | 5m35s | 0k | 0k | 62k | 35k | **98k** |
| ✅ reviewer round 1 | 🟣 opus | high | 8 | 11:00:14 | 11:02:24 | 2m09s | 0k | 14k | 134k | 583k | **732k** |
| ✅ events T1.52 | 🟢 haiku | low | 2 | 11:02:24 | 11:02:30 | 0m06s | 0k | 1k | 30k | 31k | **63k** |
| ✅ scribe T1.52 | 🟢 haiku | low | 5 | 11:02:31 | 11:02:58 | 0m27s | 0k | 6k | 48k | 161k | **216k** |
| ✅ explainer T1.52 | 🔵 sonnet | medium | 8 | 11:02:31 | 11:04:14 | 1m43s | 0k | 14k | 78k | 401k | **494k** |
| ✅ docs check T1.52 1 | 🟢 haiku | low | 2 | 11:04:14 | 11:04:19 | 0m04s | 0k | 0k | 28k | 31k | **60k** |
| ✅ timings T1.52 | 🟢 haiku | low | 2 | 11:04:19 | 11:04:24 | 0m04s | 0k | 0k | 28k | 31k | **60k** |

### 3. ticket-run · 2026-12-10 12:15:20 to 12:24:16 · ⏱️ 8m56s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 12:15:20 | 12:15:47 | 0m26s | 4 |
| Waves | | | not run | 0 |
| Verify | 12:15:47 | 12:24:04 | 8m16s | 1 |
| Review | | | not run | 0 |
| Finish | 12:24:04 | 12:24:16 | 0m12s | 3 |

Tokens of this run: 0k · 6k · 289k · 223k · **520k** (input · output · cache write · cache read · total)

| Step | Model | Effort | Turns | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.52 | 🟢 haiku | low | 2 | 12:15:20 | 12:15:40 | 0m20s | 0k | 2k | 32k | 33k | **67k** |
| ✅ outline 1/3 T1.52 | 🟢 haiku | low | 2 | 12:15:41 | 12:15:47 | 0m06s | 0k | 0k | 30k | 32k | **63k** |
| ✅ outline 2/3 T1.52 | 🟢 haiku | low | 2 | 12:15:41 | 12:15:46 | 0m05s | 0k | 0k | 30k | 32k | **63k** |
| ✅ outline 3/3 T1.52 | 🟢 haiku | low | 2 | 12:15:41 | 12:15:46 | 0m05s | 0k | 0k | 30k | 32k | **63k** |
| ✅ verifier round 1 | 🟢 haiku | low | 3 | 12:15:47 | 12:24:04 | 8m16s | 0k | 0k | 70k | 31k | **102k** |
| ✅ events T1.52 | 🟢 haiku | low | 2 | 12:24:04 | 12:24:09 | 0m05s | 0k | 0k | 33k | 29k | **63k** |
| ✅ docs check T1.52 1 | 🟢 haiku | low | 2 | 12:24:09 | 12:24:14 | 0m04s | 0k | 0k | 30k | 32k | **62k** |
| 🔄 integrator finish T1.52 | 🔵 sonnet | medium | 1 | 12:24:14 | 12:24:16 | 0m02s | 0k | 0k | 32k | 0k | **32k** |
<!-- /timings -->
