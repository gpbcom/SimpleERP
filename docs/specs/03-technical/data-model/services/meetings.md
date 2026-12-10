🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 🎙️ Meetings

# 🎙️ Meetings

**Status:** ✅ specified

Meetings, recordings and their follow-up. Schema `meetings`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F4-01 Meeting](../../../02-functional/f04-meetings/data/e-f04-01-meeting.md) | `meeting` | record | company | - | `identity.user_account` | Participants are child rows, colleagues or outside people. Linked records are mixed links |
| [E-F4-02 Transcript](../../../02-functional/f04-meetings/data/e-f04-02-transcript.md) | `transcript` | line | company | `meeting` | - | Segments are child rows. Audio is in object storage |
| [E-F4-03 Summary template](../../../02-functional/f04-meetings/data/e-f04-03-summary-template.md) | `summary_template` | setting | company | - | - | - |
| [E-F4-04 Action item](../../../02-functional/f04-meetings/data/e-f04-04-action-item.md) | `action_item` | record | company | - | `meeting`, `identity.user_account` | Who is a colleague or an outside person. Becomes a task ([E-F9-18](../../../02-functional/f09-hr-and-projects/data/e-f09-18-project-and-task.md)) or a follow-up line |
| [E-F4-05 Calendar sync](../../../02-functional/f04-meetings/data/e-f04-05-calendar-sync.md) | `calendar_sync` | record | company | - | `identity.user_account`, `ai.personal_connection` | Overlaps [E-F24-05](../../../02-functional/f24-integrations-hub/data/e-f24-05-calendar-link.md) Calendar link (connectors). Kept here as the user's sync of meetings |
| [E-F4-06 Scorecard](../../../02-functional/f04-meetings/data/e-f04-06-scorecard.md) | `scorecard` | line | company | `meeting` | - | Scores and criteria are child rows |
| [E-F4-07 Evaluation grid](../../../02-functional/f04-meetings/data/e-f04-07-evaluation-grid.md) | `evaluation_grid` | line | company | `meeting` | `hr.job_position` | Interview grid for a job position |
| [E-F4-08 Key moment](../../../02-functional/f04-meetings/data/e-f04-08-key-moment.md) | `key_moment` | line | company | `meeting` | - | Clip file is in object storage |
| [E-F4-09 Scheduled digest](../../../02-functional/f04-meetings/data/e-f04-09-scheduled-digest.md) | `scheduled_digest` | record | company | - | `identity.user_account` | Request is run by the AI assistant (E-F3) |
| [E-F4-10 Chat channel](../../../02-functional/f04-meetings/data/e-f04-10-chat-channel.md) | `chat_channel` | record | company | - | `identity.user_account` | Members, users and guests, are child rows |
| [E-F4-11 Appointment type](../../../02-functional/f04-meetings/data/e-f04-11-appointment-type.md) | `appointment_type` | setting | company | - | `config.bookable_resource_setting` | With is people or bookable resources |
| [E-F4-12 Call route](../../../02-functional/f04-meetings/data/e-f04-12-call-route.md) | `call_route` | setting | company | - | - | - |
| [E-F4-13 Call topic](../../../02-functional/f04-meetings/data/e-f04-13-call-topic.md) | `call_topic` | computed | company | - | `meeting` | Counts per period and passages come from checked meetings |
| [E-F4-14 Speaker request](../../../02-functional/f04-meetings/data/e-f04-14-speaker-request.md) | `speaker_request` | record | company | - | `meeting` | Meetings are a list, so a join table |
| [E-F4-15 Accuracy measure](../../../02-functional/f04-meetings/data/e-f04-15-accuracy-measure.md) | `accuracy_measure` | computed | company | - | `ai.ai_model` | Computed from transcripts and their corrections |
| [E-F4-16 Client video meeting](../../../02-functional/f04-meetings/data/e-f04-16-client-video-meeting.md) | `client_video_meeting` | line | company | `meeting` | - | One per meeting held by video with a client |
| [E-F4-17 Meeting summary](../../../02-functional/f04-meetings/data/e-f04-17-meeting-summary.md) | `meeting_summary` | document | company | - | `meeting`, `summary_template`, `note_template` | Absorbs [E-F4-23](../../../02-functional/f04-meetings/data/e-f04-23-meeting-notes.md) Meeting notes. Frozen once published |
| [E-F4-18 Recording notice](../../../02-functional/f04-meetings/data/e-f04-18-recording-notice.md) | `recording_notice` | setting | company | - | - | - |
| [E-F4-19 Follow-up email](../../../02-functional/f04-meetings/data/e-f04-19-follow-up-email.md) | `follow_up_email` | document | company | - | `meeting`, `meeting_summary` | Actions listed are action items ([E-F4-04](../../../02-functional/f04-meetings/data/e-f04-04-action-item.md)), as child rows |
| [E-F4-20 Human review request](../../../02-functional/f04-meetings/data/e-f04-20-human-review-request.md) | `human_review_request` | record | company | - | `scorecard`, `evaluation_grid` | About a scorecard or an evaluation grid, one of the two |
| [E-F4-21 Interview debrief](../../../02-functional/f04-meetings/data/e-f04-21-interview-debrief.md) | `interview_debrief` | document | company | - | `meeting`, `hr.applicant`, `hr.job_position`, `evaluation_grid`, `identity.user_account` | User is the hiring manager |
| [E-F4-22 Meeting agenda](../../../02-functional/f04-meetings/data/e-f04-22-meeting-agenda.md) | `meeting_agenda` | line | company | `meeting` | - | Every meeting has one (BR-F4-31) |
| [E-F4-23 Meeting notes](../../../02-functional/f04-meetings/data/e-f04-23-meeting-notes.md) | `meetings.meeting_summary` | same | company | - | - | Merged into Meeting summary by the page |
| [E-F4-24 Meeting prep brief](../../../02-functional/f04-meetings/data/e-f04-24-meeting-prep-brief.md) | `prep_brief` | computed | company | - | `meeting`, `meeting_agenda` | Rebuilt for each reader from linked records and past meetings |
| [E-F4-25 Meeting recording setting](../../../02-functional/f04-meetings/data/e-f04-25-meeting-recording-setting.md) | `recording_setting` | setting | company | - | - | Applies to the company, a team or a user, as a code and an id |
| [E-F4-26 Employee calendar](../../../02-functional/f04-meetings/data/e-f04-26-employee-calendar.md) | `employee_calendar` | record | company | - | `hr.employee`, `calendar_sync` | One per employee record |
| [E-F4-27 Video message](../../../02-functional/f04-meetings/data/e-f04-27-video-message.md) | `video_message` | record | company | - | `recording_setting` | Video file is in object storage. Linked record is a mixed link |
| [E-F4-28 Webinar](../../../02-functional/f04-meetings/data/e-f04-28-webinar.md) | `webinar` | record | company | - | `client_video_meeting`, `sales.lead` | Registrations, attendance and questions are child rows. Registration may become a lead |
| [E-F4-29 Note template](../../../02-functional/f04-meetings/data/e-f04-29-note-template.md) | `note_template` | setting | company | - | `summary_template` | Extends a summary template. Fields are child rows |
| [E-F24-05 Calendar link](../../../02-functional/f24-integrations-hub/data/e-f24-05-calendar-link.md) | `meetings.calendar_sync` | same | company | - | - | Also carries an address book and the direction |

---

⬅️ [Marketing](marketing.md) · ⬆️ [Up](README.md) · ➡️ [Notifications](notifications.md)
