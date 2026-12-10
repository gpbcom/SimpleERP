🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › ⚖️ Legal

# ⚖️ Legal

**Status:** ✅ specified

Law, contracts, duties and corporate life. Schema `legal`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F15-01 Law pack](../../../02-functional/f15-legal-assistant/data/e-f15-01-law-pack.md) | `law_pack` | reference | installation | - | `country_pack` | Shipped by SimpleERP or a partner. Corpora are the T11 ones |
| [E-F15-02 Legal warning](../../../02-functional/f15-legal-assistant/data/e-f15-02-legal-warning.md) | `legal_warning` | record | company | - | `warning_trigger`, `legal.country_rule` | Dismissal written once. Record is a mixed link |
| [E-F15-03 Document check](../../../02-functional/f15-legal-assistant/data/e-f15-03-document-check.md) | `document_check` | entry | company | - | `legal.law_pack` | Document is a template, contract or file, a mixed link |
| [E-F15-04 Standard register entry](../../../02-functional/f15-legal-assistant/data/e-f15-04-standard-register-entry.md) | `standard_register_entry` | reference | installation | - | - | Never holds the standard text |
| [E-F15-05 Compliance duty](../../../02-functional/f15-legal-assistant/data/e-f15-05-compliance-duty.md) | `compliance_duty` | record | company | - | `legal.law_pack`, `contract_record`, `corporate_decision`, `ip_right` | Duty holds the contract, decision or IP right that creates or meets it |
| [E-F15-06 Contract record](../../../02-functional/f15-legal-assistant/data/e-f15-06-contract-record.md) | `contract_record` | record | company | - | `sales.partner` | Party is a Partner per the page. Overlaps [E-F7-15](../../../02-functional/f07-purchasing-and-stock/data/e-f07-15-supplier-contract.md) Supplier contract, which stays apart |
| [E-F15-07 Corporate decision](../../../02-functional/f15-legal-assistant/data/e-f15-07-corporate-decision.md) | `corporate_decision` | document | company | - | `general_meeting` | Frozen once registered. Filings point to it |
| [E-F15-08 Data-subject request](../../../02-functional/f15-legal-assistant/data/e-f15-08-data-subject-request.md) | `data_subject_request` | record | company | - | `config.record_type` | Covers several record types, a join table |
| [E-F15-09 AI use](../../../02-functional/f15-legal-assistant/data/e-f15-09-ai-use.md) | `ai_use` | record | company | - | `ai.ai_feature_setting` | Feature is the AI feature setting ([E-F1-09](../../../02-functional/f01-administration/data/e-f01-09-ai-feature-setting.md), same as [E-T07-02](../../t07-ai-providers-and-models/data/e-t07-02-ai-feature-setting.md)) |
| [E-F15-10 Lawyer hand-off](../../../02-functional/f15-legal-assistant/data/e-f15-10-lawyer-hand-off.md) | `lawyer_handoff` | document | company | - | `ai.conversation` | - |
| [E-F15-11 Warning trigger](../../../02-functional/f15-legal-assistant/data/e-f15-11-warning-trigger.md) | `warning_trigger` | setting | company | - | `legal.country_rule` | Rule is a country-pack rule |
| [E-F15-12 Legal source](../../../02-functional/f15-legal-assistant/data/e-f15-12-legal-source.md) | `legal_source` | record | installation | - | `legal.law_pack`, `legal.country_rule` | Flagged rules are a join table. Versions of articles are in T11 |
| [E-F15-13 Data protection impact assessment](../../../02-functional/f15-legal-assistant/data/e-f15-13-data-protection-impact-assessment.md) | `impact_assessment` | document | company | - | `ai_use` | - |
| [E-F15-14 Corporate filing](../../../02-functional/f15-legal-assistant/data/e-f15-14-corporate-filing.md) | `corporate_filing` | record | company | - | `compliance_duty`, `corporate_decision` | - |
| [E-F15-15 Shareholding](../../../02-functional/f15-legal-assistant/data/e-f15-15-shareholding.md) | `shareholding` | record | company | - | `sales.customer`, `corporate_decision`, `funding_round` | Holder and counterparty are customer records. Funding round may become rows |
| [E-F15-16 Equity grant](../../../02-functional/f15-legal-assistant/data/e-f15-16-equity-grant.md) | `equity_grant` | record | company | - | `hr.employee`, `corporate_decision` | Plan is a corporate decision |
| [E-F15-17 Funding round](../../../02-functional/f15-legal-assistant/data/e-f15-17-funding-round.md) | `funding_round` | record | company | - | `platform.company` | Investors are child rows |
| [E-F15-18 Clause](../../../02-functional/f15-legal-assistant/data/e-f15-18-clause.md) | `clause` | record | company | - | `clause`, `legal.legal_source`, `contract_record` | Self-reference is variant of. Contracts using it are a join table |
| [E-F15-19 General meeting](../../../02-functional/f15-legal-assistant/data/e-f15-19-general-meeting.md) | `general_meeting` | record | company | - | - | Resolutions and votes are child rows |
| [E-F15-20 IP right](../../../02-functional/f15-legal-assistant/data/e-f15-20-ip-right.md) | `ip_right` | record | company | - | `platform.company` | Not [E-F17-06](../../../02-functional/f17-competitive-analysis/data/e-f17-06-ip-filing.md), which is a competitor's filing |
| [E-F15-21 Dispute](../../../02-functional/f15-legal-assistant/data/e-f15-21-dispute.md) | `dispute` | record | company | - | `accounting.journal_entry` | Documents are linked from the document side |
| [E-T11-01 Country pack](../../t11-legal-corpora/data/e-t11-01-country-pack.md) | `country_pack` | reference | installation | - | - | - |
| [E-T11-02 Country rule](../../t11-legal-corpora/data/e-t11-02-country-rule.md) | `country_rule` | reference | installation | - | `country_pack` | - |
| [E-T11-03 Article version](../../t11-legal-corpora/data/e-t11-03-article-version.md) | `article_version` | reference | installation | - | `legal.legal_source` | - |
| [E-T11-04 Rule flag](../../t11-legal-corpora/data/e-t11-04-rule-flag.md) | `rule_flag` | record | company | - | `legal.country_rule`, `legal.article_version` | - |

---

⬅️ [Integrations](integrations.md) · ⬆️ [Up](README.md) · ➡️ [Manufacturing](manufacturing.md)
