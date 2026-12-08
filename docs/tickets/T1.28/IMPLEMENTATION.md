# T1.28: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

No worker reported a decision, so each choice below is recorded in [PLAN.md](PLAN.md) or read from the diff. Where the reason is not written anywhere, it is marked as an open point.

## 🎯 Constraints

- Disclosure before the fix is refused, and a report stays private ([TICKET.md](TICKET.md), acceptance criteria 1 and 4).
- Deadlines are 24 h, 72 h and 14 days, with a configurable disclosure delay (BR-F25-15, [TICKET.md](TICKET.md) criteria 2, 3 and 6).
- No specification gives the EU platform's interface, so nothing may be invented about it (TKT-8).
- The retention of 10 years is provisional (D574), so nothing is deleted.
- Every service operation on one entity is in one class and one file, and a job beside the application is an `AsyncRunnable` started by the lifespan ([`AGENT.md`](../../../AGENT.md)).
- Cases are seen by maintainers and hosting engineers only ([TICKET.md](TICKET.md), Security budget).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | How cases are stored | Append-only versions in a JSON Lines file | Overwrite one record per case | Whole-file parsing and no lock |
| [D2](#d2) | Order of the GitHub call and the case change | GitHub first, case unchanged on failure | Change the case, then call GitHub | A 502 leaves the case behind |
| [D3](#d3) | The EU platform | Record and date each report, do not call it | Build a client from a guessed interface | A person sends the report |
| [D4](#d4) | Disclosure at 90 days | Alert only, the fix is still required | Allow disclosure at 90 days | Reading of BR-F25-15 that needs confirming |
| [D5](#d5) | Deadline alerts | A job in the lifespan recording notices | Compute alerts when a screen asks | Nothing is delivered, and a crash is silent |
| [D6](#d6) | Author of a change | The role header, never the body | A `changed_by` field in the body | No user identity in the audit |
| [D7](#d7) | The old case model | Reworked in place | A second model beside it | Its date fields are replaced |
| [D8](#d8) | Rights on the routes | Maintainers write, maintainers and hosting engineers read | Open the list to all personas of S-F25-L12 | Owners and administrators get 403 |

## <a id="d1"></a>D1: How cases are stored

**Chosen:** append-only versions · **Where:** [`case.py:169`](../../../backend/devops/src/erp_devops/storage/github/vulnerability/case.py#L169) · **Source:** PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ One new version per change, never deleted | Keeps the author and time of each change for the audit, and `delete` is refused ([`case.py:189`](../../../backend/devops/src/erp_devops/storage/github/vulnerability/case.py#L189)). Fits the provisional 10-year retention (D574) | Each read parses the whole file ([`case.py:102`](../../../backend/devops/src/erp_devops/storage/github/vulnerability/case.py#L102)), and two transitions are not serialised (review follow-up) |
| One record per case, overwritten | Cheaper to read | The history is lost, against the retention assumption |

**Trade-off:** reads cost more as cases grow, which is accepted because the audit matters more.

**Revisit when:** the case count makes a read slow, or concurrent writers appear. The follow-up adds a lock and an index.

## <a id="d2"></a>D2: Order of the GitHub call and the case change

**Chosen:** GitHub first · **Where:** [`vulnerability_case.py:285`](../../../backend/devops/src/erp_devops/service/github/vulnerability_case.py#L285) · **Source:** PLAN.md and the review note

| Option | For | Against |
| --- | --- | --- |
| ✅ Call GitHub, retried once, then append the version | The case never says Closed or Disclosed while the advisory is not. A failure answers 502 and changes nothing | The person must repeat the action |
| Append the version, then call GitHub | The case is always up to date | A published advisory could disagree with a case that failed to disclose, and the case is append-only, so it cannot be undone |

**Trade-off:** one retry ([`ATTEMPTS`](../../../backend/devops/src/erp_devops/service/github/vulnerability_case.py#L88)) and no queue. Why one retry and not more is an open point: no specification gives a number.

**Revisit when:** GitHub outages become frequent enough that a retry queue is worth building.

## <a id="d3"></a>D3: The EU single reporting platform

**Chosen:** record and date, never call · **Where:** [`send_report`](../../../backend/devops/src/erp_devops/service/github/vulnerability_case.py#L592) · **Source:** PLAN.md assumption

| Option | For | Against |
| --- | --- | --- |
| ✅ Record the report as sent | No specification gives the interface, so nothing is invented (TKT-8) | A person must send the report on the platform |
| Build a client | The report is sent by the product | It would rest on an invented interface |

**Trade-off:** the deadlines are tracked and the sending is manual.

**Revisit when:** a specification of the platform's interface exists.

## <a id="d4"></a>D4: Disclosure after 90 days

**Chosen:** the 90 days only set an alerted deadline · **Where:** [`disclose`](../../../backend/devops/src/erp_devops/service/github/vulnerability_case.py#L665) · **Source:** PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ A fix is always required | Matches the lifecycle Fixed to Disclosed and acceptance criterion 4 | BR-F25-15 reads "once fixed or after 90 days", so the second case is not served |
| Allow disclosure at 90 days without a fix | Follows the words of BR-F25-15 | Contradicts criterion 4 |

**Trade-off:** the conservative reading. The review asks that it be recorded as an assumption in TICKET.md (follow-up).

**Revisit when:** the person confirms what BR-F25-15 means.

## <a id="d5"></a>D5: Deadline alerts

**Chosen:** a job beside the application · **Where:** [`vulnerability_deadline_alert_job.py:69`](../../../backend/devops/src/erp_devops/service/jobs/vulnerability_deadline_alert_job.py#L69) · **Source:** PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ An `AsyncRunnable` started by [`AppLifespan`](../../../backend/devops/src/erp_devops/api/lifespan.py#L69), every `alert_interval_s` | The way [`AGENT.md`](../../../AGENT.md) runs a job beside a service. Alerts happen without anyone opening a screen. One notice per deadline | Notices are only recorded: nothing delivers them and no route reads them. A job that crashes is not logged until shutdown (follow-up) |
| Compute alerts when the screen is read | No background task | Nobody is alerted if no one opens the case |

**Trade-off:** the window (12 h) and interval (300 s) are the plan's own values, taken from configuration.

**Revisit when:** a delivery channel exists, and when the crash logging follow-up is done.

## <a id="d6"></a>D6: Author of a change

**Chosen:** the role header · **Where:** [`_signed`](../../../backend/devops/src/erp_devops/api/v1/vulnerability_case/vulnerability_case.py#L76) · **Source:** PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ The role of the caller, a body field refused | A caller cannot sign as someone else | The audit holds a role, not a person, since the devops service holds no user identity |
| Accept `changed_by` in the body | Names a person | Anyone could write any name |

**Trade-off:** a weaker audit for a trustworthy one.

**Revisit when:** the service receives a user identity.

## <a id="d7"></a>D7: The old case model

**Chosen:** rework it in place · **Where:** [`vulnerability_case.py:40`](../../../backend/models/src/erp_models/records/github/vulnerability_case/vulnerability_case.py#L40) · **Source:** PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ Rework the T1.06 model | `importers.yaml` showed no importer, so nothing breaks, and there is one definition ([`AGENT.md`](../../../AGENT.md), models are defined once) | Its date fields and their exceptions are replaced |
| A second model | Leaves T1.06 untouched | Two definitions of E-F25-12 |

**Trade-off:** an incompatible change, safe because nobody imports it.

**Revisit when:** none foreseen.

## <a id="d8"></a>D8: Rights on the routes

**Chosen:** [`HANDLERS`](../../../backend/devops/src/erp_devops/api/v1/vulnerability_case/vulnerability_case.py#L47) maintainers, [`READERS`](../../../backend/devops/src/erp_devops/api/v1/vulnerability_case/vulnerability_case.py#L48) maintainers and hosting engineers · **Source:** PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ Maintainers write, two roles read | Follows the Security budget and UC-F25-22 | S-F25-L12 also lists U07 and U13, who get 403 |
| Open reads to the listed personas | Follows the list screen | Breaks the Security budget |

**Trade-off:** the budget wins over the screen page.

**Revisit when:** the specifications reconcile the two.

## 📝 Assumptions behind the choices

- The EU platform has no specified interface: supports [D3](#d3).
- The 90-day delay and the 12 h window come from configuration: supports [D4](#d4) and [D5](#d5).
- The 10-year retention is provisional (D574), so cases are append-only and deletion is refused: supports [D1](#d1).
- The code lives in the closed devops service (D388): supports [D7](#d7).
