# T0.25: Progress

**Status:** 🟡 Planned

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [REQ-T09-03](../../specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-03-laptop-profile.md)
- [Performance and capacity](../../technical/infrastructure/performance-and-capacity.md)
- [REQ-T08-01](../../specs/03-technical/t08-rag-platform/requirements/req-t08-01-milvus-collections.md)
- [D22](../../specs/06-decisions/foundations/d22-no-graphics-card-needed.md)
- [📜 D408: Performance targets and resource profiles](../../specs/06-decisions/technical/d408-performance-and-profiles.md)
- [📌 REQ-T09-02: Compose and Helm everywhere](../../specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-02-compose-and-helm.md)
- [📦 Installation](../../specs/05-non-functional/installation.md)
<!-- /ticket:specs -->

## 📝 Events

| Time | Event | By | Result |
| --- | --- | --- | --- |
| 2026-11-27 18:14 | Plan written: 10 tasks, 4 waves | scribe | ⏳ Awaiting approval |
| 2026-11-27 18:29 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |
| 2026-11-28 01:04 | Wave 1: 5 of 5 tasks done | workers | ✅ |
| 2026-11-28 01:04 | Integrate (Waves) | integrator | ✅ 5 integrated, 0 blocked, not committed |
| 2026-11-28 01:04 | Wave 2: 1 of 1 tasks done | workers | ✅ |
| 2026-11-28 01:04 | Integrate (Waves) | integrator | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-28 01:04 | Wave 3: 1 blocking file(s) sent to their owners: infra/compose/compose.laptop.yaml | workers | 🔁 |
| 2026-11-28 01:04 | Integrate (Waves) | integrator | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-28 01:04 | Wave 3: 2 of 2 tasks done | workers | ✅ |
| 2026-11-28 01:04 | Integrate (Waves) | integrator | ✅ 2 integrated, 0 blocked, not committed |
| 2026-11-28 01:04 | Wave 4: 1 of 2 tasks done | workers | ❌ |
| 2026-11-28 01:04 | Integrate (Waves) | integrator | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-28 01:04 | Stopped in wave 4: K10 not done | workflow | ❌ |
| 2026-11-28 01:08 | Plan change: new tasks K11 (tests), K12 (settings), K13 (measure) and K14 (installer) start the laptop profile as compose.yaml plus the compose.laptop.yaml overlay, not the overlay alone, which Compose refused; K10 now depends on K13 and may build the two images locally for the measure, removing them afterwards (TKT-27) | 👤 person (P0 standing order) | 🟢 Approved |
| 2026-11-28 01:15 | Wave 2: 1 of 1 tasks done | workers | ✅ |
| 2026-11-28 01:15 | Integrate (Waves) | integrator | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-28 01:15 | Wave 3: 1 of 1 tasks done | workers | ✅ |
| 2026-11-28 01:15 | Integrate (Waves) | integrator | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-28 01:15 | Wave 4: 2 of 2 tasks done | workers | ✅ |
| 2026-11-28 01:15 | Integrate (Waves) | integrator | ✅ 2 integrated, 0 blocked, not committed |
| 2026-11-28 01:15 | Wave 5: 1 of 1 tasks done | workers | ✅ |
| 2026-11-28 01:15 | Integrate (Waves) | integrator | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-28 01:15 | Verify 1 (3 not applicable) | verifier | ✅ passed |
| 2026-11-28 01:15 | Review 1 (full) | reviewer | ✅ 0 blocking, 4 follow-ups |
| 2026-11-28 01:15 | Waiting for the person's code review: nothing is committed or pushed until PLAN.md says **Push:** 🟢 Approved (TKT-18) | scribe | 👀 |
| 2026-11-28 01:17 | Push approved after the code review | 👤 person | 🟢 |
| 2026-11-28 01:17 | Verify 1 (3 not applicable) | verifier | ✅ passed |

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| `infra/compose/README.md` | Under 'Installing the laptop profile', say that install.sh still needs ERP_IMAGE_TAG (and optionally ERP_IMAGE_PREFIX) and the secrets/postgres_password file of the one-server section. Without them, compose.yaml refuses to start and install.sh only reports 'The laptop profile did not start.' Also update the stale line in the 'Laptop' section, 'The memory budget of D408 is measured later, by ticket T0.25', to point at the measure now in performance-and-capacity.md. Owner: K-task of the README (doc-writer). |
| `infra/compose/measure-memory.sh`, `infra/compose/README.md` | The script runs under the same Compose project name (simpleerp) as an installed laptop profile, and its EXIT trap runs 'docker compose down'. Run on a machine where the profile is installed, it stops that install. Either refuse when the project is already running or use a separate project name (-p simpleerp-measure), and document it. Also guard against an empty ids array: 'docker stats' with no id would measure every container on the host. Owner: K13 (measure-memory.sh), with a test in tests/infra/compose/measure_memory/test_measure_memory.py. |
| `tests/infra/compose/measure_memory/test_measure_memory.py` | Move VERBS and THREE into TestMeasureMemory as ClassVar constants, or into tests/infra/compose/helpers.py, which may hold shared constants. tests/conventions does not flag them today. Owner: K04 (test-writer of measure_memory). |
| `infra/compose/check-machine.sh`, `tests/infra/compose/check_machine/test_check_machine.py` | 'read -r memory_bytes cpus docker_root' splits on spaces, so a DockerRootDir containing a space is cut short. It then falls back to the script folder for the disk check. Read the docker root as the rest of the line (it already is, since it is the last read variable), or add a test with a spaced path to prove it. When the fallback is taken, as on Docker Desktop where the root is inside the VM, log on stderr that the disk was checked on the script folder instead. Owner: K06. |


<!-- timings -->
## ⏱️ Timings

Measured from the agents' transcripts by `python3 .claude/scripts/reports/progress.py timings --ticket T0.25` (TKT-10).

| Measure | Value |
| --- | --- |
| 🕒 Ticket started | 2026-11-27 18:07:05 |
| 🕒 Last activity | 2026-11-28 01:18:15 |
| ⏱️ **Overall ticket time** (first start to last activity) | **7h11m09s** |
| 🤖 Time with agents working (sum of runs) | 29m13s |
| ⏸️ Time between runs (approvals, fixes) | 6h41m55s |
| 🔁 Workflow runs | 4 |
| 🪙 **Tokens consumed** (input, output, cache write, cache read) | **13.28M** |
| 📦 Context of a step's first call (smallest · median · largest) | 35k · 39k · 51k |

#### 🪙 Tokens by model

| Model | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- |
| 🟢 haiku | 0k | 56k | 1.03M | 3.23M | **4.32M** |
| 🔵 sonnet | 0k | 66k | 1.24M | 5.40M | **6.70M** |
| 🟣 opus | 0k | 46k | 169k | 2.05M | **2.27M** |
| **All models** | 0k | 170k | 2.44M | 10.67M | **13.28M** |

### 1. ticket-plan · 2026-11-27 18:07:05 to 18:15:07 · ⏱️ 8m01s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 18:07:05 | 18:07:47 | 0m42s | 2 |
| Check | 18:07:48 | 18:07:51 | 0m03s | 1 |
| Plan | 18:07:52 | 18:14:08 | 6m16s | 1 |
| Write | 18:14:08 | 18:15:07 | 0m59s | 2 |

Tokens of this run: 0k · 60k · 315k · 2.24M · **2.62M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T0.25 | 🟢 haiku | 18:07:05 | 18:07:11 | 0m05s | 0k | 0k | 35k | 38k | **73k** |
| ✅ ticket-writer T0.25 | 🔵 sonnet | 18:07:12 | 18:07:47 | 0m35s | 0k | 5k | 50k | 386k | **443k** |
| ✅ check TICKET.md T0.25 | 🟢 haiku | 18:07:48 | 18:07:51 | 0m03s | 0k | 0k | 35k | 38k | **73k** |
| ✅ planner T0.25 | 🟣 opus | 18:07:52 | 18:14:08 | 6m16s | 0k | 38k | 93k | 1.56M | **1.69M** |
| ✅ scribe T0.25 | 🟢 haiku | 18:14:08 | 18:15:04 | 0m55s | 0k | 15k | 65k | 180k | **260k** |
| ✅ check PLAN.md T0.25 | 🟢 haiku | 18:15:04 | 18:15:07 | 0m03s | 0k | 0k | 35k | 38k | **73k** |

### 2. ticket-run · 2026-11-28 00:55:46 to 01:04:26 · ⏱️ 8m40s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 00:55:46 | 00:56:25 | 0m39s | 4 |
| Waves | 00:56:27 | 01:04:26 | 7m59s | 19 |
| Verify | | | not run | 0 |
| Review | | | not run | 0 |
| Finish | | | not run | 0 |

Tokens of this run: 0k · 57k · 974k · 4.42M · **5.45M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T0.25 | 🟢 haiku | 00:55:46 | 00:55:55 | 0m09s | 0k | 1k | 38k | 87k | **127k** |
| ✅ plan check T0.25 | 🟢 haiku | 00:55:55 | 00:55:58 | 0m02s | 0k | 0k | 36k | 39k | **76k** |
| ✅ start rule T0.25 | 🟢 haiku | 00:55:58 | 00:56:10 | 0m11s | 0k | 0k | 36k | 39k | **76k** |
| ✅ integrator prepare T0.25 | 🔵 sonnet | 00:56:10 | 00:56:25 | 0m15s | 0k | 0k | 37k | 84k | **122k** |
| ✅ K01 test-writer | 🔵 sonnet | 00:56:27 | 00:57:06 | 0m39s | 0k | 5k | 49k | 228k | **282k** |
| ✅ K02 test-writer | 🔵 sonnet | 00:56:28 | 00:57:55 | 1m27s | 0k | 5k | 44k | 319k | **369k** |
| ✅ K03 test-writer | 🔵 sonnet | 00:56:29 | 00:57:56 | 1m26s | 0k | 4k | 51k | 351k | **407k** |
| ✅ K04 test-writer | 🔵 sonnet | 00:56:32 | 00:57:00 | 0m28s | 0k | 2k | 40k | 177k | **220k** |
| ✅ K05 test-writer | 🔵 sonnet | 00:56:35 | 00:57:25 | 0m50s | 0k | 5k | 48k | 282k | **335k** |
| ✅ integrator Waves | 🔵 sonnet | 00:58:08 | 00:58:22 | 0m13s | 0k | 0k | 37k | 85k | **123k** |
| ✅ K06 implementer | 🔵 sonnet | 00:58:24 | 00:59:06 | 0m42s | 0k | 2k | 46k | 181k | **230k** |
| ✅ integrator Waves | 🔵 sonnet | 00:59:14 | 00:59:24 | 0m10s | 0k | 0k | 38k | 127k | **166k** |
| ✅ K07 implementer | 🔵 sonnet | 00:59:26 | 01:00:32 | 1m05s | 0k | 4k | 49k | 394k | **448k** |
| ❌ K08 implementer | 🔵 sonnet | 00:59:28 | 01:00:04 | 0m36s | 0k | 3k | 43k | 325k | **372k** |
| ✅ K04 test-writer (fix) | 🔵 sonnet | 01:00:42 | 01:01:04 | 0m22s | 0k | 2k | 41k | 181k | **225k** |
| ✅ integrator Waves | 🔵 sonnet | 01:01:05 | 01:01:15 | 0m09s | 0k | 0k | 37k | 85k | **123k** |
| ✅ K08 implementer | 🔵 sonnet | 01:01:18 | 01:02:14 | 0m56s | 0k | 3k | 45k | 332k | **381k** |
| ✅ integrator Waves | 🔵 sonnet | 01:02:15 | 01:02:27 | 0m12s | 0k | 0k | 38k | 127k | **166k** |
| ✅ K09 doc-writer | 🟢 haiku | 01:02:29 | 01:03:00 | 0m31s | 0k | 5k | 51k | 348k | **405k** |
| ❌ K10 doc-writer | 🟢 haiku | 01:02:30 | 01:03:11 | 0m41s | 0k | 2k | 41k | 222k | **266k** |
| ❌ K10 doc-writer | 🟢 haiku | 01:03:20 | 01:03:58 | 0m38s | 0k | 2k | 40k | 178k | **221k** |
| ✅ integrator Waves | 🔵 sonnet | 01:04:06 | 01:04:16 | 0m10s | 0k | 0k | 38k | 128k | **167k** |
| ✅ scribe T0.25 | 🟢 haiku | 01:04:17 | 01:04:26 | 0m09s | 0k | 1k | 40k | 89k | **131k** |

### 3. ticket-run · 2026-11-28 01:05:31 to 01:15:46 · ⏱️ 10m14s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 01:05:31 | 01:06:11 | 0m40s | 4 |
| Waves | 01:06:13 | 01:12:22 | 6m08s | 9 |
| Verify | 01:12:24 | 01:13:20 | 0m55s | 1 |
| Review | 01:13:20 | 01:14:48 | 1m28s | 1 |
| Finish | 01:14:49 | 01:15:46 | 0m57s | 4 |

Tokens of this run: 0k · 46k · 842k · 3.51M · **4.40M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T0.25 | 🟢 haiku | 01:05:31 | 01:05:41 | 0m09s | 0k | 2k | 44k | 82k | **128k** |
| ✅ plan check T0.25 | 🟢 haiku | 01:05:41 | 01:05:44 | 0m03s | 0k | 0k | 39k | 37k | **77k** |
| ✅ start rule T0.25 | 🟢 haiku | 01:05:45 | 01:05:56 | 0m11s | 0k | 0k | 36k | 39k | **77k** |
| ✅ integrator prepare T0.25 | 🔵 sonnet | 01:05:56 | 01:06:11 | 0m14s | 0k | 0k | 37k | 85k | **123k** |
| ✅ K11 implementer | 🔵 sonnet | 01:06:13 | 01:07:06 | 0m52s | 0k | 3k | 45k | 234k | **283k** |
| ✅ integrator Waves | 🔵 sonnet | 01:07:16 | 01:07:25 | 0m09s | 0k | 0k | 38k | 128k | **167k** |
| ✅ K12 implementer | 🔵 sonnet | 01:07:27 | 01:07:44 | 0m17s | 0k | 1k | 39k | 132k | **172k** |
| ✅ integrator Waves | 🔵 sonnet | 01:07:45 | 01:07:55 | 0m09s | 0k | 0k | 38k | 128k | **167k** |
| ✅ K13 implementer | 🔵 sonnet | 01:07:56 | 01:08:35 | 0m38s | 0k | 1k | 40k | 178k | **220k** |
| ✅ K14 implementer | 🔵 sonnet | 01:07:58 | 01:08:15 | 0m17s | 0k | 1k | 39k | 133k | **174k** |
| ✅ integrator Waves | 🔵 sonnet | 01:08:45 | 01:08:55 | 0m10s | 0k | 0k | 38k | 128k | **167k** |
| ✅ K10 doc-writer | 🟢 haiku | 01:08:56 | 01:12:13 | 3m16s | 0k | 10k | 57k | 999k | **1.07M** |
| ✅ integrator Waves | 🔵 sonnet | 01:12:13 | 01:12:22 | 0m09s | 0k | 0k | 38k | 85k | **124k** |
| ✅ verifier round 1 | 🟢 haiku | 01:12:24 | 01:13:20 | 0m55s | 0k | 0k | 37k | 42k | **79k** |
| ✅ reviewer round 1 | 🟣 opus | 01:13:20 | 01:14:48 | 1m28s | 0k | 8k | 76k | 489k | **573k** |
| ✅ scribe T0.25 | 🟢 haiku | 01:14:49 | 01:15:18 | 0m29s | 0k | 6k | 53k | 267k | **327k** |
| ✅ explainer T0.25 | 🔵 sonnet | 01:14:49 | 01:15:39 | 0m50s | 0k | 8k | 66k | 229k | **304k** |
| ✅ docs check T0.25 1 | 🟢 haiku | 01:15:39 | 01:15:42 | 0m03s | 0k | 0k | 36k | 39k | **76k** |
| ✅ scribe T0.25 (timings) | 🟢 haiku | 01:15:43 | 01:15:46 | 0m03s | 0k | 0k | 37k | 44k | **81k** |

### 4. ticket-run · 2026-11-28 01:15:58 to 01:18:15 · ⏱️ 2m16s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 01:15:58 | 01:16:40 | 0m41s | 4 |
| Waves | | | not run | 0 |
| Verify | 01:16:40 | 01:17:38 | 0m58s | 1 |
| Review | | | not run | 0 |
| Finish | 01:17:39 | 01:18:15 | 0m36s | 3 |

Tokens of this run: 0k · 5k · 303k · 507k · **817k** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T0.25 | 🟢 haiku | 01:15:58 | 01:16:09 | 0m10s | 0k | 2k | 39k | 86k | **128k** |
| ✅ plan check T0.25 | 🟢 haiku | 01:16:09 | 01:16:12 | 0m03s | 0k | 0k | 36k | 39k | **76k** |
| ✅ start rule T0.25 | 🟢 haiku | 01:16:12 | 01:16:26 | 0m13s | 0k | 0k | 36k | 39k | **76k** |
| ✅ integrator prepare T0.25 | 🔵 sonnet | 01:16:26 | 01:16:40 | 0m13s | 0k | 0k | 37k | 85k | **123k** |
| ✅ verifier round 1 | 🟢 haiku | 01:16:40 | 01:17:38 | 0m58s | 0k | 0k | 37k | 82k | **120k** |
| ✅ scribe T0.25 | 🟢 haiku | 01:17:39 | 01:17:47 | 0m08s | 0k | 1k | 41k | 89k | **131k** |
| ✅ docs check T0.25 1 | 🟢 haiku | 01:17:48 | 01:17:52 | 0m04s | 0k | 0k | 36k | 39k | **76k** |
| ✅ integrator finish T0.25 | 🔵 sonnet | 01:17:53 | 01:18:15 | 0m22s | 0k | 0k | 37k | 43k | **81k** |
<!-- /timings -->
