🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🩺 [SC09 Health practices](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC09-02 Patient

# 🗃️ E-SC09-02 Patient

**Status:** ✅ specified

## Purpose

A patient's administrative file.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| identity, birth date | text, date | yes | - | - | J. Martin, 1980 | yes | no |
| insurance, complementary | records | no | BR-SC09-06 | - | general scheme | yes | no |
| consents, objections | list | no | - | - | SMS, national record | yes | no |

## Relations

Its table is [`sc09.patient`](../../../03-technical/data-model/tables/sc09.md#sc09patient).

- **Refers to:**
  [E-F6-01 Customer record](../../../02-functional/f06-customers-and-sales/data/e-f06-01-customer-record.md) (optional)
- **Lists it holds:** consent, objection
- **Referred to by:** [E-SC09-05 Care sheet](e-sc09-05-care-sheet.md),
  [E-SC09-03 Clinical record entry](e-sc09-03-clinical-record-entry.md),
  [E-SC09-17 Dental quote](e-sc09-17-dental-quote.md), [E-SC09-14 Dispensation](e-sc09-14-dispensation.md),
  [E-SC09-15 Eyewear order](e-sc09-15-eyewear-order.md), [E-SC09-08 Health exchange](e-sc09-08-health-exchange.md),
  [E-SC09-04 Prescription](e-sc09-04-prescription.md), [E-SC09-11 Sterilisation cycle](e-sc09-11-sterilisation-cycle.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-SC09-03
```

## Indexes and search

By number, date, partner.

## Retention

No legal period for private practice; 20 years after the last visit advised:
[CR-FR-131 Patients' access to their medical record](../../../10-country-packs/france/health-practice/cr-fr-131-medical-record-access.md);
on certified hosting:
[CR-FR-055 Health data hosting](../../../10-country-packs/france/data-protection/cr-fr-055-health-data-hosting.md).

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-SC09-03](../use-cases/02-patient-file-and-care/uc-sc09-03-register-patients-and-their-insurance.md)
- [UC-SC09-17](../use-cases/06-compliance-and-certification/uc-sc09-17-honour-patients-rights.md)

## Open questions

None.

---

⬅️ [E-SC09-01 Appointment](e-sc09-01-appointment.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC09-03 Clinical record entry](e-sc09-03-clinical-record-entry.md)
