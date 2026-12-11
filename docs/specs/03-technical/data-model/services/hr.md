🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 👥 HR

# 👥 HR

**Status:** ✅ specified

Employees, contracts, time and leave. Schema `hr`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F3-23 Team](../../../02-functional/f03-assistant/data/e-f03-23-team.md) | `hr.department` | same | company | - | - | Merged into Department by the page |
| [E-F9-01 Employee record](../../../02-functional/f09-hr-and-projects/data/e-f09-01-employee-record.md) | `employee` | record | company | - | `department` | - |
| [E-F9-02 Contract](../../../02-functional/f09-hr-and-projects/data/e-f09-02-contract.md) | `employment_contract` | record | company | - | `employee` | - |
| [E-F9-03 Department](../../../02-functional/f09-hr-and-projects/data/e-f09-03-department.md) | `department` | record | company | - | - | Absorbs [E-F3-23](../../../02-functional/f03-assistant/data/e-f03-23-team.md) Team (merged here); a team is a department |
| [E-F9-04 Activity plan](../../../02-functional/f09-hr-and-projects/data/e-f09-04-activity-plan.md) | `activity_plan` | record | company | - | `department` | - |
| [E-F9-05 HR duty](../../../02-functional/f09-hr-and-projects/data/e-f09-05-hr-duty.md) | `hr_duty` | record | company | - | `employee` | - |
| [E-F9-06 Job position](../../../02-functional/f09-hr-and-projects/data/e-f09-06-job-position.md) | `job_position` | record | company | - | - | - |
| [E-F9-07 Applicant](../../../02-functional/f09-hr-and-projects/data/e-f09-07-applicant.md) | `applicant` | record | company | - | `job_position`, `recruitment_stage` | - |
| [E-F9-08 Time-off allocation](../../../02-functional/f09-hr-and-projects/data/e-f09-08-time-off-allocation.md) | `time_off_allocation` | record | company | - | `employee`, `time_off_type` | - |
| [E-F9-09 Time-off request](../../../02-functional/f09-hr-and-projects/data/e-f09-09-time-off-request.md) | `time_off_request` | record | company | - | `employee`, `time_off_type` | - |
| [E-F9-10 Attendance](../../../02-functional/f09-hr-and-projects/data/e-f09-10-attendance.md) | `attendance` | record | company | - | `employee` | Check-out and overtime approval are written later, so a record rather than an entry |
| [E-F9-11 Appraisal](../../../02-functional/f09-hr-and-projects/data/e-f09-11-appraisal.md) | `appraisal` | record | company | - | `employee`, `appraisal_template` | - |
| [E-F9-12 Qualification](../../../02-functional/f09-hr-and-projects/data/e-f09-12-certification.md) | `qualification` | record | company | - | `employee`, `qualification_type`, `attribute_reading` | - |
| [E-F9-13 Company vehicle](../../../02-functional/f09-hr-and-projects/data/e-f09-13-company-vehicle.md) | `company_vehicle` | record | company | - | `employee` | - |
| [E-F9-14 Approval request](../../../02-functional/f09-hr-and-projects/data/e-f09-14-approval-request.md) | `approval_request` | record | company | - | `employee`, `approval_type` | - |
| [E-F9-15 Visitor](../../../02-functional/f09-hr-and-projects/data/e-f09-15-visitor.md) | `visitor` | record | company | - | `employee` | Only the check-out time is written later |
| [E-F9-16 Shift](../../../02-functional/f09-hr-and-projects/data/e-f09-16-shift.md) | `shift` | record | company | - | `employee` | Resource may also be equipment ([E-F12-09](../../../02-functional/f12-manufacturing/data/e-f12-09-equipment.md)), a plugin: left out of refs |
| [E-F9-19 Contract template](../../../02-functional/f09-hr-and-projects/data/e-f09-19-contract-template.md) | `contract_template` | record | company | - | `legal.clause` | - |
| [E-F9-20 Equality index](../../../02-functional/f09-hr-and-projects/data/e-f09-20-equality-index.md) | `equality_index` | document | company | - | - | Computed from payroll (F13) and employees; published date and measures are kept with it |
| [E-F9-21 Whistleblowing report](../../../02-functional/f09-hr-and-projects/data/e-f09-21-whistleblowing-report.md) | `whistleblowing_report` | record | company | - | - | Reporter identity restricted to handlers |
| [E-F9-22 Training session](../../../02-functional/f09-hr-and-projects/data/e-f09-22-training-session.md) | `training_session` | record | company | - | `purchasing.supplier` | - |
| [E-F9-23 Work accident](../../../02-functional/f09-hr-and-projects/data/e-f09-23-work-accident.md) | `work_accident` | record | company | - | `employee`, `risk_assessment_line` | - |
| [E-F9-24 Risk assessment line](../../../02-functional/f09-hr-and-projects/data/e-f09-24-risk-assessment-line.md) | `risk_assessment_line` | line | company | `risk_assessment` | - | Line of the single company risk assessment, which [E-F12-26](../../../02-functional/f12-manufacturing/data/e-f12-26-risk-assessment.md) describes: its table is in hr |
| [E-F9-26 Round](../../../02-functional/f09-hr-and-projects/data/e-f09-26-round.md) | `round` | record | company | - | `employee` | Absorbs [E-SC04-05](../../../08-sectors/sc04-home-care/data/e-sc04-05-round.md) Round |
| [E-F9-28 Assignment proposal](../../../02-functional/f09-hr-and-projects/data/e-f09-28-assignment-proposal.md) | `assignment_proposal` | record | company | - | `support.work_request`, `employee`, `maps.route` | Route is a stored reference to maps |
| [E-F9-29 Degree](../../../02-functional/f09-hr-and-projects/data/e-f09-29-degree.md) | `degree` | record | company | - | `employee`, `attribute_reading` | - |
| [E-F9-30 Qualification type](../../../02-functional/f09-hr-and-projects/data/e-f09-30-qualification-type.md) | `qualification_type` | record | company | - | - | Shipped by country and sector packs but a company may add its own: not read-only, so not a reference |
| [E-F9-31 Attribute reading](../../../02-functional/f09-hr-and-projects/data/e-f09-31-attribute-reading.md) | `attribute_reading` | record | company | - | `employee`, `config.stored_document` | Status changes with HR review |
| [E-F9-32 Live position](../../../02-functional/f09-hr-and-projects/data/e-f09-32-live-position.md) | `live_position` | record | company | - | `employee`, `department`, `support.work_request` | Where an employee is now, and whether they share it. The past positions are in its history table, erased after 2 months at most |
| [E-F9-33 Automatic scheduling setting](../../../02-functional/f09-hr-and-projects/data/e-f09-33-automatic-scheduling-setting.md) | `scheduling_automation` | setting | company | - | `department`, `config.request_type` | - |
| [E-F9-34 Attendance kiosk](../../../02-functional/f09-hr-and-projects/data/e-f09-34-attendance-kiosk.md) | `attendance_kiosk` | record | company | - | `platform.company_site` | - |
| [E-F9-35 Employee badge](../../../02-functional/f09-hr-and-projects/data/e-f09-35-employee-badge.md) | `employee_badge` | record | company | - | `employee` | - |
| [E-F9-36 Employee referral](../../../02-functional/f09-hr-and-projects/data/e-f09-36-employee-referral.md) | `employee_referral` | record | company | - | `employee`, `job_position`, `applicant` | - |
| [E-F9-38 Job offer](../../../02-functional/f09-hr-and-projects/data/e-f09-38-job-offer.md) | `job_offer` | document | company | - | `applicant`, `job_position`, `config.signature_request`, `employee` | - |
| [E-F9-39 Lunch order](../../../02-functional/f09-hr-and-projects/data/e-f09-39-lunch-order.md) | `lunch_order` | record | company | - | `employee`, `purchasing.supplier`, `department` | - |
| [E-F9-40 Personnel register](../../../02-functional/f09-hr-and-projects/data/e-f09-40-personnel-register.md) | `personnel_register` | record | company | - | `platform.company_site` | Entries are child rows, never deleted |
| [E-F9-41 Pre-hiring declaration (DPAE)](../../../02-functional/f09-hr-and-projects/data/e-f09-41-pre-hiring-declaration-dpae.md) | `pre_hiring_declaration` | document | company | - | `employee`, `job_offer` | - |
| [E-F9-42 Reception kiosk](../../../02-functional/f09-hr-and-projects/data/e-f09-42-reception-kiosk.md) | `reception_kiosk` | record | company | - | `platform.company_site` | - |
| [E-F9-43 Visitor badge](../../../02-functional/f09-hr-and-projects/data/e-f09-43-visitor-badge.md) | `visitor_badge` | record | company | - | `visitor`, `reception_kiosk` | - |
| [E-F9-44 Sourcing search](../../../02-functional/f09-hr-and-projects/data/e-f09-44-sourcing-search.md) | `sourcing_search` | record | company | - | `job_position`, `integrations.tool_connection` | - |
| [E-F9-45 Prospect](../../../02-functional/f09-hr-and-projects/data/e-f09-45-prospect.md) | `prospect` | record | company | - | `sourcing_search`, `applicant` | - |
| [E-F9-46 Outreach sequence](../../../02-functional/f09-hr-and-projects/data/e-f09-46-outreach-sequence.md) | `outreach_sequence` | record | company | - | `sourcing_search`, `integrations.tool_connection` | - |
| [E-F9-47 Outreach message](../../../02-functional/f09-hr-and-projects/data/e-f09-47-outreach-message.md) | `outreach_message` | record | company | - | `outreach_sequence`, `prospect`, `projects.project_task` | Status moves from planned to sent: not an entry; task is the prepared-mode task of E-F9-58 |
| [E-F9-48 Work location day](../../../02-functional/f09-hr-and-projects/data/e-f09-48-work-location-day.md) | `work_location_day` | record | company | - | `employee` | - |
| [E-F9-49 Position](../../../02-functional/f09-hr-and-projects/data/e-f09-49-position.md) | `budgeted_position` | record | company | - | `department`, `job_offer`, `employee`, `accounting.budget_plan` | Named position in the page; renamed to avoid the SQL function name |
| [E-F9-50 Succession plan](../../../02-functional/f09-hr-and-projects/data/e-f09-50-succession-plan.md) | `succession_plan` | record | company | - | `budgeted_position`, `employee` | - |
| [E-F9-52 Online course](../../../02-functional/f09-hr-and-projects/data/e-f09-52-online-course.md) | `online_course` | record | company | - | - | Learners and results are child rows |
| [E-F9-53 Time-off type](../../../02-functional/f09-hr-and-projects/data/e-f09-53-time-off-type.md) | `time_off_type` | setting | company | - | - | HR list starting with the country pack's values; hidden, never deleted once used (D599, BR-F9-47) |
| [E-F9-54 Approval type](../../../02-functional/f09-hr-and-projects/data/e-f09-54-approval-type.md) | `approval_type` | setting | company | - | - | HR list; approvers and fields are child rows; hidden once used (D599) |
| [E-F9-55 Appraisal template](../../../02-functional/f09-hr-and-projects/data/e-f09-55-appraisal-template.md) | `appraisal_template` | setting | company | - | - | HR list; questions are child rows; hidden once used (D599) |
| [E-F9-56 Recruitment stage](../../../02-functional/f09-hr-and-projects/data/e-f09-56-recruitment-stage.md) | `recruitment_stage` | setting | company | - | - | HR list; hidden once used; one stage that ends the process stays visible (D599) |
| [E-F12-26 Risk assessment](../../../02-functional/f12-manufacturing/data/e-f12-26-risk-assessment.md) | `risk_assessment` | record | company | - | `platform.company_site` | One company document shared with F9 ([E-F9-24](../../../02-functional/f09-hr-and-projects/data/e-f09-24-risk-assessment-line.md) lines): placed in hr, which both plugins can use |
| [E-F18-06 Application](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-06-application.md) | `hr.applicant` | same | company | - | - | Application is the candidate with opening and channels; sits with the applicant |

---

⬅️ [Gateway](gateway.md) · ⬆️ [Up](README.md) · ➡️ [Identity](identity.md)
