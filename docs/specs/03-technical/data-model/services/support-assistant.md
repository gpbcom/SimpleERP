🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 💬 Support assistant

# 💬 Support assistant

**Status:** ✅ specified

The support assistant. Schema `support_assistant`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F20-01 Support request](../../../02-functional/f20-hosted-support-assistant/data/e-f20-01-support-request.md) | `support_request` | record | closed service | - | `platform.company` | Hosting support to the company, apart from F16 customer requests |
| [E-F20-02 Message](../../../02-functional/f20-hosted-support-assistant/data/e-f20-02-message.md) | `message` | line | closed service | `support_request` | - | - |
| [E-F20-03 Screenshot](../../../02-functional/f20-hosted-support-assistant/data/e-f20-03-screenshot.md) | `screenshot` | line | closed service | `support_request` | - | Image file in object storage, row holds the metadata |
| [E-F20-04 Diagnosis](../../../02-functional/f20-hosted-support-assistant/data/e-f20-04-diagnosis.md) | `diagnosis` | entry | closed service | - | `support_request` | - |
| [E-F20-05 Cluster reading](../../../02-functional/f20-hosted-support-assistant/data/e-f20-05-cluster-reading.md) | `cluster_reading` | entry | closed service | - | `support_request` | - |
| [E-F20-06 Fix proposal](../../../02-functional/f20-hosted-support-assistant/data/e-f20-06-fix-proposal.md) | `fix_proposal` | record | closed service | - | `support_request` | - |
| [E-F20-07 Service incident](../../../02-functional/f20-hosted-support-assistant/data/e-f20-07-service-incident.md) | `service_incident` | record | closed service | - | - | - |
| [E-F20-08 Restore](../../../02-functional/f20-hosted-support-assistant/data/e-f20-08-restore.md) | `restore` | record | closed service | - | `platform.restore_point`, `platform.company` | - |
| [E-F20-09 Breach record](../../../02-functional/f20-hosted-support-assistant/data/e-f20-09-breach-record.md) | `breach_record` | record | closed service | - | `service_incident` | - |
| [E-F20-10 Rating](../../../02-functional/f20-hosted-support-assistant/data/e-f20-10-rating.md) | `rating` | entry | closed service | - | `support_request` | Same shape as F16-08 but another service and subject |
| [E-F20-11 Assistant policy](../../../02-functional/f20-hosted-support-assistant/data/e-f20-11-assistant-policy.md) | `assistant_policy` | setting | closed service | - | - | - |
| [E-F20-12 Hosted offer](../../../02-functional/f20-hosted-support-assistant/data/e-f20-12-support-plan.md) | `hosted_offer` | record | closed service | - | - | One row per version of the single hosted offer, kept for ever and never changed once in force (D599) |
| [E-F20-13 Maintenance notice](../../../02-functional/f20-hosted-support-assistant/data/e-f20-13-maintenance-notice.md) | `maintenance_notice` | record | closed service | - | - | - |
| [E-F20-14 Upgrade release note](../../../02-functional/f20-hosted-support-assistant/data/e-f20-14-upgrade-release-note.md) | `release_note` | document | closed service | - | - | - |
| [E-F20-15 Incident report](../../../02-functional/f20-hosted-support-assistant/data/e-f20-15-incident-report.md) | `incident_report` | document | closed service | - | `service_incident` | - |
| [E-F20-16 Service credit](../../../02-functional/f20-hosted-support-assistant/data/e-f20-16-service-credit.md) | `service_credit` | document | closed service | - | `billing.usage_invoice`, `platform.company` | Credit note is a hosted invoice |
| [E-F20-17 NIS2 fact sheet](../../../02-functional/f20-hosted-support-assistant/data/e-f20-17-nis2-fact-sheet.md) | `nis2_fact_sheet` | document | closed service | - | `service_incident`, `platform.company` | - |
| [E-F20-18 Support conversation export](../../../02-functional/f20-hosted-support-assistant/data/e-f20-18-support-conversation-export.md) | `conversation_export` | document | closed service | - | `support_request` | Exported file in object storage |
| [E-F20-19 Engineer call](../../../02-functional/f20-hosted-support-assistant/data/e-f20-19-engineer-call.md) | `engineer_call` | record | closed service | - | `support_request`, `hosted_offer` | - |
| [E-F20-20 Access grant](../../../02-functional/f20-hosted-support-assistant/data/e-f20-20-access-grant.md) | `access_grant` | record | closed service | - | `support_request`, `engineer_call`, `identity.role`, `platform.company` | - |
| [E-F20-21 Health report](../../../02-functional/f20-hosted-support-assistant/data/e-f20-21-health-report.md) | `health_report` | document | closed service | - | `platform.company` | Sent to administrators then frozen; page states no direct refs |

---

⬅️ [Support](support.md) · ⬆️ [Up](README.md) · ➡️ [Websites](websites.md)
