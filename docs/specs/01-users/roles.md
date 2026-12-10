🏠 [Specs](../README.md) › 👤 [Users](README.md) › 🔑 Roles

# 🔑 Roles

**Status:** ✅ specified

## Ready-made roles

- Ready-made roles, such as manager, sales, purchasing, accounting, HR and employee, which an administrator copies and
  edits.
- **Configurator:** configures fields, statuses, forms, record types, templates and workflows (F2), limited to the
  capabilities the user's other roles can see. See
  [D96](../06-decisions/f02-no-code-configuration/d96-configurator-role.md).
- **Cashier, Waiter, Kitchen:** the point-of-sale roles (F10): selling, refunds within limits and the till session;
  tables, orders and bills; preparation screens. Refunds, discounts and price changes beyond a limit need a
  manager's PIN (BR-F10-05, D297).
- **Production operator, Production planner:** the manufacturing roles (F12): operations, quantities, scrap and checks
  at the work centre; bills of materials, routings, plans, orders, quality, maintenance and costs.
- **Site manager:** the construction role (SC01): sites, crews, equipment, subcontractors, site purchases, progress
  bills to prepare, acceptance and reservations.
- **Store manager:** the retail role (SC02): the store's stock, transfers, counts, labels, sales periods, staff
  schedules, targets and customers.
- **Engagement manager:** the services role (SC03): engagements, statements of work, staffing, time and expense
  approval, billing proposals, budgets and client portal.
- **Care coordinator:** the home-care planning role (SC04): recipients, care plans, rounds, replacements, incidents,
  quality and funders' reports.
- **Carer:** the home-care visiting role (SC04): own rounds, check-in and check-out, the care log and incidents of the
  recipients visited.
- **Quality manager:** the quality-system role (SC05): controlled documents, audits, corrective and preventive actions,
  supplier quality, complaints, calibration and the management review.
- **Hotel receptionist:** the hotel front-desk role (SC06): bookings, check-in and check-out, folios, the tourist tax
  and housekeeping requests.
- **Dispatcher:** the transport planning role (SC07): orders, trips, vehicles, drivers, chartering, incidents and fleet
  costs.
- **Driver:** the driving role (SC07): own trips, stops, scans, consignment notes, proofs of delivery, incidents, fuel
  and tolls.
- **Treasurer:** the association finance role (SC08): dues, donations, tax receipts, grants, expenses and accounts.
- **Volunteer:** the volunteer role (SC08): own missions, hours, expenses and events.
- **Medical secretary:** the practice reception role (SC09): agenda, patient registration, billing and rejections, mail
  and documents; clinical content only as the practitioner allows.
- **Property manager:** the property and co-ownership management role (SC10): leases, rents, deposits, charges, landlord
  statements, assemblies, budgets and works.
- **Real-estate agent:** the agency role (SC10): mandates, listings, viewings, offers and fees.
- **Professional:** the professional-firm role (SC11): matters, documents, deadlines, time, fees and the firm's
  compliance duties.
- **Professional's assistant:** the firm assistant role (SC11): client files and identity checks, the deadline diary,
  documents and bills, within the access walls. Not to be confused with the AI assistant (D516).
- **Training coordinator:** the training organisation role (SC12): catalogue, sessions, enrolments, funding, attendance,
  certificates, quality file and yearly report.
- **Trainer:** the teaching role (SC12): own sessions and classes, attendance, assessments and grades.
- **Farmer:** the farm role (SC13): plots, crops, herds, registers, harvests, machinery, seasonal workers, aid and
  sales.
- **Customer success manager:** the customer success role (SC14): accounts, health, renewals, expansion and feature
  requests.
- **Sales representative:** the field sales role (SC15): own customers and route, orders, prices and promotions, stock
  and credit checks, visit reports.
- **Event producer:** the event role (SC16): events, budgets, venues, artists, ticketing set-up, staff, sponsors,
  safety, declarations and reports.
- **Box-office agent:** the box-office role (SC16): ticket sales, exchanges, refunds, access scanning and
  accreditations.
- **Beautician:** the salon role (SC17): own bookings, clients, products used and commissions.
- **Coach:** the sports and fitness role (SC18): own classes, members and sessions.
- **Public finance officer:** the public bodies finance role (SC20): commits and pays within the credits of the service.
- **Elected official:** the public bodies reading role (SC20): reads the budget and the decisions of the body and votes.
- **Statutory auditor, Shareholder, Reseller partner, Citizen:** read-only or own-record portal roles (U49, U50, U51 and
  U56): the auditor reads for a dated engagement, the others see only their own holdings, leads or requests.
- **Payroll officer:** the payroll role (F13): pay inputs, pay runs, payslips, declarations, payments, corrections and
  end-of-contract documents.
- **Plugin publisher:** the publisher role (F14): own plugins, releases, prices, payouts and reviews, in the publisher
  portal.
- **SimpleERP maintainer:** the repository role (D452): review and approve pull requests, the DevOps agents' included,
  remove the approval label, merge and release; hosting is the Hosting engineer's role.
- **Hosting engineer:** the hosted edition's operations (F18 to F22, F25): fixes approved on customers' namespaces,
  incidents, domains, feature reviews, platform costs and the DevOps agents' runners; never a company's business data
  beyond what a fix needs.

## Planner roles and the map right

- **Planner roles** plan other people's work: they see the work requests, the proposals and the scheduling board, and
  the positions of the people their record rules cover
  ([BR-F9-32](../02-functional/f09-hr-and-projects/business-rules/br-f09-32-who-sees-a-position.md)). The ready-made
  planner roles (D517): Dispatcher (U29), Care coordinator (U25), Site manager (U22), Engagement manager (U24),
  Production planner (U21), Store manager (U23), Training coordinator (U38), Property manager (U34), Event producer
  (U43), Hotel receptionist (U28).
- **The map right** shows records on a map
  [BR-F1-32](../02-functional/f01-administration/business-rules/br-f01-32-map-right-for-planners-and-managers.md).
  Planner roles and manager roles hold it (D502); the managers are the Manager role (U02) and the owner
  (U13) (D517). Everyone else sees the same records as lists and addresses.
- Field workers have no map: an address on their phone shows a "Directions" button that opens their own
  navigation app (D517).

## Role × capability × action matrix

One row per ready-made role (the personas of [Personas](personas/README.md)), one column per capability F1 to F25. The
value is the highest the role holds in the capability:

| Value | Meaning |
|---|---|
| - | None: the role has no screen and no data of the capability |
| read | Read: the role sees records and reports and changes nothing |
| work | Work: the role creates and changes the records of its own work, within its record rules |
| manage | Manage: the role also configures, approves or administers the capability for others |

How it is built: each role's "Capabilities used" page gives at least work; each feature's `permissions.md` table gives
read, work or manage per action, and the highest value of a capability wins; a read-only role (auditor, elected
official) is read. The sector capabilities (SC01 to SC20) add no column: their roles are rows and use the F capabilities
shown. A value is a ceiling: the record rules
([BR-F1-12](../02-functional/f01-administration/business-rules/br-f01-12-record-rule-kinds.md)) and the person's own
role copy narrow it, and the assistant, the API, MCP and A2A obey it
([D12](../06-decisions/foundations/d12-permissions-model.md)). The matrix is built by a script from those pages and read
again at each change of a `permissions.md`.

| Role | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 | F11 | F12 | F13 | F14 | F15 | F16 | F17 | F18 | F19 | F20 | F21 | F22 | F23 | F24 | F25 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Employee (U01) | work | work | work | work | - | - | work | work | work | - | - | - | work | - | work | - | - | - | - | work | work | - | - | work | - |
| Manager (U02) | work | work | manage | work | manage | manage | manage | manage | manage | manage | - | manage | - | - | work | manage | work | - | - | - | - | work | work | work | - |
| Sales (U03) | - | work | work | work | work | work | - | - | work | - | manage | - | - | - | - | - | work | - | - | - | - | - | work | work | - |
| Purchasing and stock (U04) | - | work | work | work | - | - | work | - | - | - | - | work | - | - | - | - | - | - | - | - | - | - | work | - | - |
| Accounting (U05) | - | work | work | work | - | work | work | manage | - | work | - | work | work | work | work | - | - | - | work | - | - | work | work | - | - |
| Human resources (U06) | - | work | manage | work | work | - | - | - | manage | - | - | - | work | - | work | - | - | work | - | - | - | - | work | work | - |
| Administrator (U07) | manage | manage | work | work | manage | - | work | manage | manage | manage | manage | manage | manage | manage | work | manage | manage | work | manage | work | manage | manage | - | manage | work |
| External accountant (U08) | - | - | - | - | - | - | - | manage | - | - | - | - | - | - | work | - | - | - | - | - | - | - | work | - | - |
| Customer (U09) | - | - | - | work | work | work | work | - | work | work | work | - | - | - | - | work | - | work | - | - | - | - | - | - | - |
| Supplier (U10) | - | - | - | - | - | - | work | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| IT provider administrator (U11) | manage | work | - | - | - | - | - | - | - | - | - | - | - | manage | - | - | - | - | - | - | manage | manage | - | - | - |
| Marketing and communication (U12) | - | work | manage | work | work | - | - | - | - | - | work | - | - | - | - | - | work | work | - | - | - | - | - | - | - |
| Owner (U13) | work | work | manage | work | manage | work | manage | manage | work | work | work | work | manage | manage | work | manage | manage | manage | manage | work | manage | manage | work | manage | work |
| Field worker (U14) | - | work | work | work | - | - | - | - | work | work | - | - | - | - | work | - | - | - | - | - | - | - | - | - | - |
| Warehouse operator (U15) | - | work | work | work | - | work | work | - | work | - | work | work | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Office worker (U16) | - | work | manage | work | work | work | work | work | work | - | - | - | - | - | - | work | - | - | - | - | - | - | - | work | - |
| Cashier (U17) | - | work | work | work | - | - | - | - | work | work | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Waiter (U18) | - | work | work | work | - | - | - | - | work | work | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Kitchen staff (U19) | - | work | work | work | - | - | - | - | work | work | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Production operator (U20) | - | work | work | work | - | - | work | - | work | - | - | work | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Production planner (U21) | - | work | work | work | - | - | work | - | work | - | - | manage | - | - | - | - | - | - | - | - | - | - | work | - | - |
| Site manager (U22) | - | work | work | work | - | work | work | - | work | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Store manager (U23) | - | work | work | work | - | - | work | - | work | work | work | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Engagement manager (U24) | - | work | work | work | - | work | - | work | work | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Care coordinator (U25) | - | work | work | work | - | work | - | - | work | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Carer (U26) | - | work | work | work | - | work | - | - | work | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Quality manager (U27) | - | work | work | work | - | - | work | - | work | - | - | work | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Hotel receptionist (U28) | - | work | work | work | - | work | - | - | - | work | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Dispatcher (U29) | - | work | work | work | - | work | work | - | work | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Driver (U30) | - | work | work | work | - | work | work | - | work | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Treasurer (U31) | - | work | work | work | work | work | - | work | - | - | - | - | - | - | - | - | - | - | - | - | - | - | work | - | - |
| Volunteer (U32) | - | work | work | work | work | work | - | work | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Medical secretary (U33) | - | work | work | work | - | work | - | work | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Property manager (U34) | - | work | work | work | - | work | - | work | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Real-estate agent (U35) | - | work | work | work | - | work | - | work | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Professional (U36) | - | work | work | work | - | work | - | - | work | - | - | - | - | - | work | - | - | - | - | - | - | - | - | - | - |
| Professional's assistant (U37) | - | work | work | work | - | work | - | - | work | - | - | - | - | - | work | - | - | - | - | - | - | - | - | - | - |
| Training coordinator (U38) | - | work | work | work | - | work | - | - | work | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Trainer (U39) | - | work | work | work | - | work | - | - | work | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Farmer (U40) | - | work | work | work | - | - | work | - | work | - | - | work | work | - | - | - | - | - | - | - | - | - | - | - | - |
| Customer success manager (U41) | - | work | work | work | - | work | - | - | - | - | - | - | - | - | - | work | - | - | - | - | - | - | - | - | - |
| Sales representative (U42) | - | work | work | work | - | work | work | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Event producer (U43) | - | work | work | work | - | work | - | - | work | work | - | - | work | - | - | - | - | - | - | - | - | - | - | - | - |
| Box-office agent (U44) | - | work | work | work | - | work | - | - | work | work | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Payroll officer (U45) | - | work | work | work | - | - | - | work | work | - | - | - | manage | - | - | - | - | - | - | - | - | - | - | - | - |
| Plugin publisher (U46) | - | - | - | - | - | - | - | - | - | - | - | - | - | manage | - | - | - | - | - | - | - | - | - | - | - |
| SimpleERP maintainer (U47) | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | work | manage |
| Hosting engineer (U48) | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | work | manage | manage | work | work | - | - | work |
| Statutory auditor (U49) | read | - | - | - | - | - | - | read | - | - | - | - | - | - | read | - | - | - | - | - | - | - | - | - | - |
| Shareholder (U50) | - | - | - | - | - | - | - | read | - | - | - | - | - | - | work | - | - | - | - | - | - | - | - | - | - |
| Reseller partner (U51) | - | - | - | - | - | work | - | - | - | - | work | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Beautician (U52) | - | work | work | work | - | work | work | - | work | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Coach (U53) | - | work | work | work | - | work | - | - | work | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Public finance officer (U54) | - | work | work | work | - | - | work | work | work | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Elected official (U55) | - | - | - | - | - | - | - | read | - | - | - | - | - | - | read | - | - | - | - | - | - | - | - | - | - |
| Citizen (U56) | - | - | - | - | - | work | - | - | - | - | work | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

## Record rules

- Record rules on top, such as "a salesperson sees only their own customers".
- **The assistant, the API, MCP and A2A obey the same permissions as the screens.** None of them may show or change
  what the user could not. See [D12](../06-decisions/foundations/d12-permissions-model.md).

---

⬅️ [Personas](personas/README.md) · ⬆️ [Up](README.md) · ➡️ [Example companies](example-companies/README.md)
