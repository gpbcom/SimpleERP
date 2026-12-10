🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🛍️ [SC02 Retail](../README.md) › 🗃️ [Data](README.md) ›
🗃️ E-SC02-01 Store

# 🗃️ E-SC02-01 Store

**Status:** ✅ specified

## Purpose

A shop of the company.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| name, address | text | yes | unique name | - | Lyon 2, rue de la République | no | yes |
| surface | m2 | yes | > 0 | - | 420 | no | no |
| hours, exemptions | schedule, list | no | BR-SC02-11 | - | mayor's Sundays | no | no |
| state | planned, open, closed | yes | - | planned | open | no | no |

## Relations

Its table is [`platform.company_site`](../../../03-technical/data-model/tables/platform.md#platformcompany_site).

- **Refers to:** [E-F2-01 Custom field](../../../02-functional/f02-no-code-configuration/data/e-f02-01-custom-field.md)
  (optional), [E-F1-03 User](../../../02-functional/f01-administration/data/e-f01-03-user.md) (optional)
- **Lists it holds:** opening hour
- **Referred to by:**
  [E-F9-34 Attendance kiosk](../../../02-functional/f09-hr-and-projects/data/e-f09-34-attendance-kiosk.md),
  [E-F9-40 Personnel register](../../../02-functional/f09-hr-and-projects/data/e-f09-40-personnel-register.md),
  [E-F9-42 Reception kiosk](../../../02-functional/f09-hr-and-projects/data/e-f09-42-reception-kiosk.md),
  [E-F12-26 Risk assessment](../../../02-functional/f12-manufacturing/data/e-f12-26-risk-assessment.md),
  [E-F1-04 Invitation](../../../02-functional/f01-administration/data/e-f01-04-invitation.md),
  [E-F1-14 Provisioning setting](../../../02-functional/f01-administration/data/e-f01-14-provisioning-setting.md),
  [E-F1-10 Single sign-on setting](../../../02-functional/f01-administration/data/e-f01-10-single-sign-on-setting.md),
  [E-F1-03 User](../../../02-functional/f01-administration/data/e-f01-03-user.md),
  [E-F12-27 Safety register](../../../02-functional/f12-manufacturing/data/e-f12-27-safety-register.md),
  [E-F12-15 Waste register line](../../../02-functional/f12-manufacturing/data/e-f12-15-waste-register-line.md),
  [E-F12-02 Work centre](../../../02-functional/f12-manufacturing/data/e-f12-02-work-centre.md),
  [E-F13-01 Payroll establishment](../../../02-functional/f13-payroll/data/e-f13-01-payroll-establishment.md) and 9
  others, shown on the [interactive page](../../../03-technical/data-model/data-model.html)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Planned : UC-SC02-01
  Planned --> Open : UC-SC02-01
  Open --> Closed : UC-SC02-07
```

## Indexes and search

By number, date, partner.

## Retention

Kept for the period of its kind of record in the country pack (D293), or else its kind's default in the
[retention schedule](../../../05-non-functional/data-retention.md).

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-SC02-01](../use-cases/01-set-up-the-stores/uc-sc02-01-set-up-stores-and-their-assortments.md)
- [UC-SC02-07](../use-cases/02-keep-stock-right/uc-sc02-07-count-stock-in-store.md)
- [UC-SC02-08](../use-cases/03-sell-and-return-across-channels/uc-sc02-08-sell-across-channels.md)
- [UC-SC02-09](../use-cases/03-sell-and-return-across-channels/uc-sc02-09-return-across-channels.md)
- [UC-SC02-12](../use-cases/04-customers-and-staff/uc-sc02-12-plan-staff-schedules-and-sunday-openings.md)
- [UC-SC02-14](../use-cases/05-unsold-goods-and-performance/uc-sc02-14-follow-store-performance.md)
- [UC-SC02-15](../use-cases/05-unsold-goods-and-performance/uc-sc02-15-ask-the-assistant-about-a-store.md)

## Open questions

None.

---

⬆️ [Up](README.md) · ➡️ [E-SC02-02 Assortment](e-sc02-02-assortment.md)
