🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 📣 Marketing

# 📣 Marketing

**Status:** ✅ specified

Contacts, campaigns and events. Schema `marketing`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F5-01 Post](../../../02-functional/f05-social-media/data/e-f05-01-post.md) | `post` | document | company | - | `social_account`, `trigger_event` | Networks are accounts, a join table. Frozen once published |
| [E-F5-02 Social account](../../../02-functional/f05-social-media/data/e-f05-02-social-account.md) | `social_account` | record | company | - | - | Credential is a vault handle |
| [E-F5-03 Automatic post rule](../../../02-functional/f05-social-media/data/e-f05-03-automatic-post-rule.md) | `auto_post_rule` | setting | company | - | `trigger_event`, `social_account` | - |
| [E-F5-04 Social message](../../../02-functional/f05-social-media/data/e-f05-04-social-message.md) | `social_message` | record | company | - | `sales.customer` | WhatsApp conversations are also stored here |
| [E-F5-05 Email or SMS campaign](../../../02-functional/f05-social-media/data/e-f05-05-email-or-sms-campaign.md) | `campaign` | document | company | - | `contact_segment` | Email or SMS. Frozen once sent. [E-F5-13](../../../02-functional/f05-social-media/data/e-f05-13-landing-page-and-form.md) and [E-F5-17](../../../02-functional/f05-social-media/data/e-f05-17-campaign-budget.md) call it Campaign |
| [E-F5-06 Journey](../../../02-functional/f05-social-media/data/e-f05-06-journey.md) | `journey` | record | company | - | `trigger_event`, `contact_segment` | Trigger is an event or a segment. Steps are child rows |
| [E-F5-07 Registration event](../../../02-functional/f05-social-media/data/e-f05-07-registration-event.md) | `registration_event` | record | company | - | - | Attendees are contacts, child rows |
| [E-F5-08 Survey](../../../02-functional/f05-social-media/data/e-f05-08-survey.md) | `survey` | record | company | - | - | Questions are child rows |
| [E-F5-09 Contact segment](../../../02-functional/f05-social-media/data/e-f05-09-contact-segment.md) | `contact_segment` | record | company | - | - | Filter is stored; counts are derived |
| [E-F5-10 Consent and suppression record](../../../02-functional/f05-social-media/data/e-f05-10-consent-and-suppression-record.md) | `consent_record` | record | company | - | `contact` | One per contact and channel, per device for push. Withdrawal keeps the proof |
| [E-F5-11 Ticket type and seat map](../../../02-functional/f05-social-media/data/e-f05-11-ticket-type-and-seat-map.md) | `ticket_type` | line | company | `registration_event` | - | Sessions, types, quotas and seats are child rows |
| [E-F5-12 Event ticket](../../../02-functional/f05-social-media/data/e-f05-12-event-ticket.md) | `event_ticket` | document | company | - | `ticket_type`, `contact`, `sales.sales_order` | Sold through an order (F6) or a till order (F10): order id may also be a point of sale order |
| [E-F5-13 Landing page and form](../../../02-functional/f05-social-media/data/e-f05-13-landing-page-and-form.md) | `landing_page` | record | company | - | `campaign` | Creates leads ([E-F6-20](../../../02-functional/f06-customers-and-sales/data/e-f06-20-lead.md)) and consent records, by reference from them |
| [E-F5-14 WhatsApp template](../../../02-functional/f05-social-media/data/e-f05-14-whatsapp-template.md) | `whatsapp_template` | record | company | - | - | - |
| [E-F5-15 Brand asset](../../../02-functional/f05-social-media/data/e-f05-15-brand-asset.md) | `brand_asset` | record | company | - | - | File is in object storage |
| [E-F5-16 A/B test](../../../02-functional/f05-social-media/data/e-f05-16-a-b-test.md) | `ab_test` | record | company | - | `campaign`, `post` | Belongs to a campaign or a post, one of the two |
| [E-F5-17 Campaign budget](../../../02-functional/f05-social-media/data/e-f05-17-campaign-budget.md) | `campaign_budget` | record | company | - | `campaign`, `purchasing.supplier_invoice` | Spend may link supplier invoices. Postal campaigns also point to it |
| [E-F5-18 Contact](../../../02-functional/f05-social-media/data/e-f05-18-contact.md) | `contact` | record | company | - | `sales.customer` | A person known to marketing, before or beside a customer or a lead |
| [E-F5-19 Trigger event](../../../02-functional/f05-social-media/data/e-f05-19-trigger-event.md) | `trigger_event` | setting | company | - | - | Internal events are shipped, external ones configured |
| [E-F5-20 Waiting list](../../../02-functional/f05-social-media/data/e-f05-20-waiting-list.md) | `waiting_list` | record | company | - | `registration_event`, `ticket_type`, `contact` | People waiting are child rows |
| [E-F5-21 Marketing card](../../../02-functional/f05-social-media/data/e-f05-21-marketing-card.md) | `marketing_card` | document | company | - | `brand_asset`, `contact_segment` | Cards generated are counted, not stored here |
| [E-F5-22 Referral](../../../02-functional/f05-social-media/data/e-f05-22-referral.md) | `referral` | record | company | - | `sales.customer`, `sales.sales_order`, `sales.customer_payment` | Referrer and friend are both customers |
| [E-F5-23 Push campaign](../../../02-functional/f05-social-media/data/e-f05-23-push-campaign.md) | `push_campaign` | document | company | - | `contact_segment` | - |
| [E-F5-24 Brand mention](../../../02-functional/f05-social-media/data/e-f05-24-brand-mention.md) | `brand_mention` | record | company | - | `social_message`, `sales.lead` | - |
| [E-F5-25 Postal campaign](../../../02-functional/f05-social-media/data/e-f05-25-postal-campaign.md) | `postal_campaign` | document | company | - | `brand_asset`, `contact_segment`, `campaign_budget` | Contacts left out are child rows |

---

⬅️ [Maps](maps.md) · ⬆️ [Up](README.md) · ➡️ [Meetings](meetings.md)
