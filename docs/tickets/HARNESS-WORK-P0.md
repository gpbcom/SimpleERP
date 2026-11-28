# 🧭 P0: The coordinator's work

Measured from the transcripts by `python3 .claude/scripts/reports/progress.py coordinator --phase P0 --write` (TKT-10, TKT-30): the main session and the agents it started outside the ticket workflows (the Agent tool), by the branch they worked on. `efficiency.py collect` reads it; never edit it by hand.

<!-- coordinator -->
| Measure | Value |
| --- | --- |
| 🕒 From | 2026-11-27 18:07:04 |
| 🕒 To | 2026-11-28 19:14:01 |
| 💬 Main sessions | 3 |
| 🤖 Helper agents (outside the workflows) | 15 |
| ⏱️ Active time (rows at most 5 minutes apart) | 14h25m19s |
| 🪙 Tokens (input, output, cache write, cache read) | 797.90M |

| Work | Active time | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- |
| 🧰 Harness and fix branches (feature/harness-*, bugfix/*, hotfix/*) | 1h34m29s | 0k | 242k | 769k | 105.39M | 106.41M |
| 🎫 Tickets' branch (feature/tickets) | 8h41m38s | 2k | 484k | 1.22M | 473.37M | 475.08M |
| ⚪ Other branches (develop, specifications, none) | 4h09m11s | 1k | 746k | 3.94M | 211.72M | 216.41M |

| Branch | Kind | Active time | Tokens |
| --- | --- | --- | --- |
| `feature/tickets` | tickets | 8h41m38s | 475.08M |
| `develop` | other | 3h48m50s | 188.64M |
| `feature/harness-guard-follows-cd` | harness | 7m28s | 20.49M |
| `feature/harness-mypy-path` | harness | 11m26s | 18.74M |
| `feature/harness-close-done` | harness | 32m03s | 17.41M |
| `feature/harness-gaps` | harness | 8m35s | 17.01M |
| `feature/harness-milestone-efficiency` | harness | 19m01s | 14.41M |
| `feature/harness-prune-lfs` | harness | 10m25s | 7.96M |
| `worktree-wf_1bce942e-627-9` | other | 2m44s | 6.34M |
| `worktree-wf_c735482e-7f8-29` | other | 2m41s | 5.33M |
| `feature/harness-no-cli` | harness | 2m09s | 3.69M |
| `feature/harness-typing-imports-readmes` | harness | 1m49s | 3.55M |
| `worktree-wf_0dee7d77-dcc-22` | other | 2m51s | 3.17M |
| `feature/harness-checks-without-lfs` | harness | 1m28s | 3.13M |
| `worktree-wf_7cae6e8a-d13-15` | other | 2m13s | 2.10M |
| `worktree-wf_f640094e-c74-6` | other | 2m18s | 1.88M |
| `worktree-wf_4c831c04-b16-24` | other | 1m59s | 1.81M |
| `worktree-wf_b8f4cad9-a29-5` | other | 0m54s | 1.65M |
| `worktree-wf_f640094e-c74-15` | other | 0m09s | 953k |
| `worktree-wf_f640094e-c74-16` | other | 0m33s | 950k |
| `worktree-wf_c735482e-7f8-14` | other | 0m16s | 874k |
| `worktree-wf_4002b660-8d0-17` | other | 0m11s | 594k |
| `worktree-wf_23a716f1-109-10` | other | 0m07s | 587k |
| `worktree-wf_e5d55ca6-262-5` | other | 0m10s | 585k |
| `worktree-wf_1bce942e-627-15` | other | 0m20s | 555k |
| `worktree-wf_327c7212-0d7-11` | other | 1m49s | 385k |
| `(none)` | other | 0m00s | 0k |
| `worktree-wf_4002b660-8d0-8` | other | 0m04s | 0k |
| `worktree-wf_50e2578f-d93-16` | other | 0m00s | 0k |
| `worktree-wf_5faa779f-568-46` | other | 0m01s | 0k |
| `worktree-wf_4ef868ce-385-15` | other | 0m13s | 0k |
| `worktree-wf_4ef868ce-385-17` | other | 0m36s | 0k |
<!-- /coordinator -->
