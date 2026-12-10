🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 🔭 Competition

# 🔭 Competition

**Status:** ✅ specified

What is known of the competitors. Schema `competition`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F17-01 Competitor](../../../02-functional/f17-competitive-analysis/data/e-f17-01-competitor.md) | `competitor` | record | company | - | - | - |
| [E-F17-02 Company fact](../../../02-functional/f17-competitive-analysis/data/e-f17-02-company-fact.md) | `company_fact` | entry | company | - | `competitor` | - |
| [E-F17-03 Price point](../../../02-functional/f17-competitive-analysis/data/e-f17-03-price-point.md) | `price_point` | entry | company | - | `competitor` | Competitor's product has no page |
| [E-F17-04 Job signal](../../../02-functional/f17-competitive-analysis/data/e-f17-04-job-signal.md) | `job_signal` | entry | company | - | `competitor` | - |
| [E-F17-05 Tender award](../../../02-functional/f17-competitive-analysis/data/e-f17-05-tender-award.md) | `tender_award` | entry | company | - | `competitor` | - |
| [E-F17-06 IP filing](../../../02-functional/f17-competitive-analysis/data/e-f17-06-ip-filing.md) | `ip_filing` | entry | company | - | `competitor` | - |
| [E-F17-07 Review digest](../../../02-functional/f17-competitive-analysis/data/e-f17-07-review-digest.md) | `review_digest` | entry | company | - | `competitor` | Reviews are not stored on a page, so not computed |
| [E-F17-08 Mention](../../../02-functional/f17-competitive-analysis/data/e-f17-08-mention.md) | `mention` | entry | company | - | `competitor` | - |
| [E-F17-09 Data provider](../../../02-functional/f17-competitive-analysis/data/e-f17-09-data-provider.md) | `data_provider` | record | company | - | - | Key is a vault key name, not stored |
| [E-F17-10 Analysis](../../../02-functional/f17-competitive-analysis/data/e-f17-10-analysis.md) | `analysis` | record | company | - | `competitor` | Competitors are rows of a join table |
| [E-F17-11 Battle card](../../../02-functional/f17-competitive-analysis/data/e-f17-11-battle-card.md) | `battle_card` | record | company | - | `competitor` | - |
| [E-F17-12 Win-loss record](../../../02-functional/f17-competitive-analysis/data/e-f17-12-win-loss-record.md) | `win_loss` | record | company | - | `sales.opportunity`, `competitor` | Deal read as the opportunity |
| [E-F17-13 Alert](../../../02-functional/f17-competitive-analysis/data/e-f17-13-alert.md) | `alert` | record | company | - | `competitor` | - |
| [E-F17-14 Market estimate](../../../02-functional/f17-competitive-analysis/data/e-f17-14-market-estimate.md) | `market_estimate` | record | company | - | - | - |
| [E-F17-15 Collection rule](../../../02-functional/f17-competitive-analysis/data/e-f17-15-collection-rule.md) | `collection_rule` | setting | company | - | - | - |
| [E-F17-16 Tender opportunity](../../../02-functional/f17-competitive-analysis/data/e-f17-16-tender-opportunity.md) | `tender_opportunity` | record | company | - | - | - |
| [E-F17-17 Price index](../../../02-functional/f17-competitive-analysis/data/e-f17-17-price-index.md) | `price_index` | computed | company | - | - | Family is a text: no product family page |
| [E-F17-18 Price suggestion](../../../02-functional/f17-competitive-analysis/data/e-f17-18-price-suggestion.md) | `price_suggestion` | record | company | - | `stock.item`, `sales.price_list`, `price_point` | Applied to a price list once approved |
| [E-F17-19 Data cost line](../../../02-functional/f17-competitive-analysis/data/e-f17-19-data-cost-line.md) | `data_cost_line` | record | company | - | `data_provider`, `billing.cost_budget` | State warned or stopped is stored |
| [E-F17-20 Call topic signal](../../../02-functional/f17-competitive-analysis/data/e-f17-20-call-topic-signal.md) | `call_topic_signal` | record | company | - | `competitor`, `meetings.call_topic` | Counted from F4; a person dismisses it |
| [E-F17-21 Ad record](../../../02-functional/f17-competitive-analysis/data/e-f17-21-ad-record.md) | `ad_record` | record | company | - | `competitor`, `collection_rule` | Last seen moves |
| [E-F17-22 Watched page](../../../02-functional/f17-competitive-analysis/data/e-f17-22-watched-page.md) | `watched_page` | record | company | - | `competitor`, `collection_rule` | Snapshots are child rows |
| [E-F17-23 Keyword](../../../02-functional/f17-competitive-analysis/data/e-f17-23-keyword.md) | `keyword` | record | company | - | `data_provider`, `competitor` | Positions are rows per followed site |
| [E-F17-24 Technology record](../../../02-functional/f17-competitive-analysis/data/e-f17-24-technology-record.md) | `technology_record` | record | company | - | `competitor`, `sales.customer` | Competitor or prospect |

---

⬅️ [Billing](billing.md) · ⬆️ [Up](README.md) · ➡️ [Configuration](config.md)
