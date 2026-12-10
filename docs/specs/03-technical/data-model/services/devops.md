🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › ⚙️ DevOps

# ⚙️ DevOps

**Status:** ✅ specified

Customer requests, agent runs and vulnerability cases. Schema `devops`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F25-01 Bug or feature request](../../../02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md) | `request` | record | devops | - | `user_ticket` | One row per submission; several may share one USER ticket |
| [E-F25-02 USER feature](../../../02-functional/f25-devops-agents/data/e-f25-02-user-feature.md) | - | external | - | - | - | GitHub issue; only its number is kept, on the request |
| [E-F25-03 USER ticket](../../../02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md) | `user_ticket` | record | devops | - | - | GitHub holds the issue; this row anchors its status, votes and comments |
| [E-F25-04 Study note](../../../02-functional/f25-devops-agents/data/e-f25-04-study-note.md) | - | external | - | - | - | Written on the GitHub ticket |
| [E-F25-05 Agent pull request](../../../02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md) | - | external | - | - | - | GitHub pull request |
| [E-F25-06 Agent ticket](../../../02-functional/f25-devops-agents/data/e-f25-06-agent-ticket.md) | - | external | - | - | - | GitHub issue |
| [E-F25-07 Reproduction](../../../02-functional/f25-devops-agents/data/e-f25-07-reproduction.md) | - | external | - | - | - | Written on the GitHub ticket |
| [E-F25-08 Approval](../../../02-functional/f25-devops-agents/data/e-f25-08-approval.md) | - | external | - | - | - | GitHub label and its event |
| [E-F25-09 Request status](../../../02-functional/f25-devops-agents/data/e-f25-09-request-status.md) | `devops.user_ticket` | same | devops | - | - | The current status is on the ticket, the past ones in its history table |
| [E-F25-10 Agent run](../../../02-functional/f25-devops-agents/data/e-f25-10-agent-run.md) | `agent_run` | entry | devops | - | - | Kept when the request is deleted, so it names its number without a foreign key |
| [E-F25-11 Triage](../../../02-functional/f25-devops-agents/data/e-f25-11-triage.md) | `triage` | record | devops | - | `user_ticket` | Its stage and whether it is late are two columns |
| [E-F25-12 Vulnerability case](../../../02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md) | `vulnerability_case` | record | devops | - | - | Its key is the private advisory |
| [E-F25-13 Spec check report](../../../02-functional/f25-devops-agents/data/e-f25-13-spec-check-report.md) | - | external | - | - | - | Check run of the GitHub pull request |
| [E-F25-14 Vote](../../../02-functional/f25-devops-agents/data/e-f25-14-vote.md) | `request_vote` | record | devops | - | `user_ticket` | One row per company and request; cast by a signed-in account whose id is checked, not stored (D599) |
| [E-F25-15 SPECS feature](../../../02-functional/f25-devops-agents/data/e-f25-15-specs-feature.md) | - | external | - | - | - | GitHub issue |
| [E-F25-16 Roadmap item](../../../02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md) | `roadmap_item` | record | devops | - | `user_ticket` | - |
| [E-F25-17 Beta enrolment](../../../02-functional/f25-devops-agents/data/e-f25-17-beta-enrolment.md) | `beta_enrolment` | record | devops | - | - | - |
| [E-F25-18 Report credit](../../../02-functional/f25-devops-agents/data/e-f25-18-report-credit.md) | `report_credit` | record | devops | - | `user_ticket`, `vulnerability_case` | - |
| [E-F25-19 Work contract](../../../02-functional/f25-devops-agents/data/e-f25-19-work-contract.md) | - | external | - | - | - | Kept with the run on GitHub, as the harness does today |
| [E-F25-20 Agent role](../../../02-functional/f25-devops-agents/data/e-f25-20-agent-role.md) | - | external | - | - | - | .claude/roles.json of the repository |
| [E-F25-21 Worker handoff](../../../02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md) | - | external | - | - | - | Kept with the run on GitHub, as the harness does today |
| [E-F25-22 Verification](../../../02-functional/f25-devops-agents/data/e-f25-22-verification.md) | - | external | - | - | - | Kept with the run on GitHub, as the harness does today |
| [E-F25-23 Run checkpoint](../../../02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md) | - | external | - | - | - | Written by the workflows of the CI, beside the run |

Every column, key and index is in [The DevOps database](../devops-database.md).

---

⬅️ [Connectors](connectors.md) · ⬆️ [Up](README.md) · ➡️ [Factory](factory.md)
