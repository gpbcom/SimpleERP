# How the SimpleERP harness compares with other spec-driven development tools

**What this page is:** a comparison of the SimpleERP harness (`.claude/`, `docs/specs/`, `docs/harness/rules/`, the CI
of `.github/`) with the main spec-driven development (SDD) tools. It focuses on two questions: **how each tool deals
with ambiguous specifications**, and **how each controls its wording when the software is very large and the business
rules are complex**. It then covers the rest of the delivery cycle and ends with a scoring matrix.

**Written on:** 2026-12-05, from the repository at `114d36b9c` (develop) and from the public documentation of the other
tools. The figures on SimpleERP were counted in the repository. The descriptions of the other tools come from their
documentation and community write-ups (see [Sources](#sources)). They move fast, so check a score before you rely on it.

## 📑 Contents

- [The tools compared](#the-tools-compared)
- [The SimpleERP harness in figures](#the-simpleerp-harness-in-figures)
- [Part A: ambiguity in the specifications](#part-a-ambiguity-in-the-specifications)
- [Part B: wording in a very large, complex domain](#part-b-wording-in-a-very-large-complex-domain)
- [Part C: scale and business complexity](#part-c-scale-and-business-complexity)
- [Part D: planning and execution](#part-d-planning-and-execution)
- [Part E: quality gates](#part-e-quality-gates)
- [Part F: governance and the person in the loop](#part-f-governance-and-the-person-in-the-loop)
- [Part G: observability, cost and self-improvement](#part-g-observability-cost-and-self-improvement)
- [Part H: adoption and portability](#part-h-adoption-and-portability)
- [Summary matrix](#summary-matrix)
- [Findings and recommendations for the harness](#findings-and-recommendations-for-the-harness)
- [Sources](#sources)

## The tools compared

| Short name | Tool | Kind | Core artefacts |
| --- | --- | --- | --- |
| **SE** | SimpleERP harness | Project-specific harness on Claude Code: agents, workflows, hooks, 33 TKT rules, CI agents | `docs/specs/` (one page per item), roadmap, `TICKET.md`, `PLAN.md` task graph, `PROGRESS.md`, `REVIEW.md`, `EXPLAIN.md` |
| **SK** | GitHub Spec Kit | Open-source CLI and slash-command templates for many agents | `constitution.md`, `spec.md`, `plan.md`, `tasks.md`; `/specify`, `/clarify`, `/plan`, `/tasks`, `/analyze`, `/implement` |
| **KI** | AWS Kiro | Agentic IDE with a built-in spec mode | `requirements.md` (user stories, EARS criteria), `design.md`, `tasks.md`, `.kiro/steering/`, hooks |
| **BM** | BMAD Method | Open-source method with persona agents | Analyst brief, PRD, architecture, sharded epics and story files; Analyst, PM, Architect, Scrum Master, Dev and QA agents |
| **OS** | OpenSpec | Open-source, change-centred CLI | `openspec/specs/` (source of truth), `changes/<id>/` with proposal, design, tasks and spec deltas (ADDED, MODIFIED, REMOVED), archive |
| **TS** | Tessl | Spec-as-source platform and spec registry | Specs kept as the long-lived source and agent memory, registry of library specs |
| **TM** | Task Master | Task manager for coding agents | A PRD parsed into `tasks.json`, complexity analysis, task expansion |
| **RE** | Classic requirements engineering (DOORS, Jama, Polarion, with BDD and Gherkin) | Baseline, not an agent tool | Requirements database with IDs, links, baselines, review workflows; `.feature` files |

RE is there as a reference point: it is what large regulated programmes (avionics, rail, banking) use today, and it
shows what "very large and very complex" usually demands.

## The SimpleERP harness in figures

Counted in the repository on 2026-12-05.

| Measure | Value |
| --- | --- |
| Specification pages (`docs/specs/**/*.md`) | 13,457 |
| Use cases / business rules / entities / screens / flows | 1,230 / 1,074 / 1,075 / 2,311 / 371 |
| Country rules (France pack) / technical requirements | 291 / 104 |
| Decisions (`06-decisions/`) / questions (`07-questions/`) | 584 / 20 |
| HTML mock-ups of screen states | 25,510 |
| Page templates (`_templates/`) | 13 kinds |
| Pages marked "lawyer review before launch" (D574) | 196 |
| Pages still carrying a "(Proposed)" marker | 2 |
| Glossary (`00-vision/reference/glossary.md`) | 82 lines |
| TKT rules / lessons (`LESSONS.md`) | 33 / 107 |
| Harness and convention Python (`.claude/`, `.github/scripts/`, `tests/harness/`, `tests/conventions/`) | about 96,000 lines |
| Test files in `tests/` | 419 |
| Phase P0 | 25/25 tickets merged, 483.25M workflow tokens, 39 of 97 verify rounds failed (`HARNESS-EFFICIENCY-P0.md`) |

No other tool in this comparison is shipped with a specification of this size, so the comparison of "scale" below is
about what each tool's mechanisms would allow, not what was observed.

## Part A: ambiguity in the specifications

Ambiguity comes in several kinds, and each tool attacks different ones. The criteria below separate them.

| # | Criterion | What good looks like |
| --- | --- | --- |
| A1 | **Gap detection when writing the spec** | Missing answers are found before planning, not by the coder |
| A2 | **Resolution protocol** | A gap goes to the person who can decide, and the answer is recorded once, with its date and author |
| A3 | **Agent-time assumptions** | When a gap is met during the build, the agent does not guess silently, and its guess is reviewed |
| A4 | **Contradictions between pages** | A fixed rule says which page wins, and losing pages are corrected |
| A5 | **Unsourced claims** | A value or claim with no source is flagged by a tool |
| A6 | **Status of each statement** | Confirmed, proposed and pending-expert items are told apart |
| A7 | **Open-question lifecycle** | Questions have IDs, owners and links from the pages they block |
| A8 | **Expert-domain uncertainty** | Law, tax and safety items no one in the team can settle are marked for an expert |
| A9 | **Stop rule** | A ticket cannot be planned on a missing specification |
| A10 | **Ambiguity found late flows back** | A gap met in code reaches the specification, not only the code |

### How each tool does it

**SE (SimpleERP harness).**

- A1: the specifications were written by **interview** of the owner, in rounds, each answer becoming a decision `D<n>`
  or a question `Q<n>`. Every template ends with **Open questions** and asks for "None" or a link, never a blank.
- A2: one file per decision with **Context, Options, Choice, Decided by, Consequences** (584 of them). Bulk
  confirmation of proposals exists (D572), which is quick but lowers the scrutiny per item.
- A3: **TKT-8**: an agent meets a gap, takes the **most conservative option**, records it as an assumption; the scribe
  lists it in `PROGRESS.md`; the reviewer accepts or rejects each one against the specifications.
- A4: **D573** fixes a precedence: law beats a business rule, a business rule or use case beats a screen, a technical
  capability beats a feature page. Two pages of the **same kind** that disagree become a question for the owner.
- A5: **`unsourced_values.py`** in the spec CI flags any new statement holding a number with no citation and no
  "(Proposed)" marker; an **AI checker** (`spec-checks.yml`) flags new statements that contradict a decided decision.
- A6: "(Proposed)" until the owner confirms; ✅, 🔄, ⚖️ statuses on every page.
- A7: questions are pages with IDs, linked from the pages they block.
- A8: **D574**: 234 legal items on 193 pages marked "(⚖️ lawyer review before launch, D574)", with a checklist in
  `09-waiting/`.
- A9: **TKT-2**: when no specification section settles what a ticket builds, "the ticket is not planned: the
  specification is written first". `check_ticket.py` and `ticket_refs.py check` refuse unresolved IDs.
- A10: the specifications are **read-only** during a ticket; a gap becomes an assumption and, if rejected, a spec
  pull request (`spec-pull-request.yml`). The path exists but depends on the reviewer noticing.

Weak points: contradictions are checked for **new** statements against **decisions**, not page against page across the
corpus; same-kind conflicts have no automatic detection; "most conservative option" is itself a judgement call.

**SK (Spec Kit).** `/specify` inserts `[NEEDS CLARIFICATION: ...]` markers instead of guessing (capped at a few per
run). `/clarify` asks up to about five targeted questions and writes the answers back into a Clarifications section.
`/analyze` reports inconsistencies across spec, plan, tasks and constitution before `/implement`. Strong at A1 and A3
at feature scale; there is no precedence rule, no decision log beyond the spec, no sourcing check, no notion of expert
review. Each feature spec lives on its own branch, so cross-feature contradictions are out of its view.

**KI (Kiro).** Requirements are user stories with **EARS** acceptance criteria ("WHEN ... THE SYSTEM SHALL ..."),
which removes much **syntactic** ambiguity (who, when, what). The person iterates on `requirements.md` before design.
No question register, no precedence, no sourcing; steering files carry standing context.

**BM (BMAD).** The Analyst and PM agents run elicitation dialogues and produce a brief and a PRD; the Architect then
the Scrum Master shard them into self-contained story files, so the dev agent sees no ambiguity it cannot resolve
from its story. Strong at A1 when requirements start vague; resolution lives in the conversation and the PRD, not in
a decision register. Checklists exist per persona.

**OS (OpenSpec).** Every change is a proposal with **spec deltas** against the current source of truth, each
requirement with scenarios; the person reviews the delta before apply. Ambiguity is reduced by keeping changes small
and explicit; there is no clarification step of its own, no question register, no sourcing check.

**TS (Tessl).** Specs are the source and the code is regenerated from them, so ambiguity surfaces as divergent
generated code; the registry gives precise specs of third-party libraries, which removes a class of API ambiguity.
Little public detail on question handling.

**TM (Task Master).** Parses a PRD into tasks and scores their complexity; it inherits the ambiguity of the PRD.
Research mode can fill gaps from the web, which is the opposite of "no invented facts".

**RE (classic).** Formal review workflows, ambiguity checklists (ISO/IEC/IEEE 29148 qualities: unambiguous,
verifiable, singular), sometimes NLP "requirements smell" checkers (weak words, passive voice, vague quantifiers),
baselines and change requests. Strong process, no agent integration.

### Part A scores (0 to 5)

| # | Criterion | SE | SK | KI | BM | OS | TS | TM | RE |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | Gap detection when writing | 4 | 4 | 3 | 4 | 2 | 2 | 1 | 4 |
| A2 | Resolution protocol and record | 5 | 3 | 2 | 3 | 3 | 2 | 1 | 4 |
| A3 | Agent-time assumptions reviewed | 4 | 3 | 2 | 3 | 2 | 2 | 1 | 0 |
| A4 | Contradictions between pages | 4 | 2 | 1 | 2 | 2 | 1 | 0 | 3 |
| A5 | Unsourced claims flagged by a tool | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| A6 | Status per statement | 5 | 2 | 1 | 2 | 2 | 1 | 1 | 4 |
| A7 | Open-question lifecycle | 4 | 2 | 0 | 1 | 1 | 0 | 0 | 4 |
| A8 | Expert-domain uncertainty | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| A9 | Stop rule on missing spec | 5 | 3 | 2 | 3 | 3 | 3 | 1 | 3 |
| A10 | Late gaps flow back to the spec | 3 | 2 | 3 | 2 | 4 | 4 | 1 | 4 |
| | **Average** | **4.3** | **2.1** | **1.4** | **2.0** | **1.9** | **1.5** | **0.6** | **3.1** |

## Part B: wording in a very large, complex domain

In an ERP the hard ambiguity is lexical: "order", "customer", "approval" mean different things in sales, purchasing,
accounting and payroll. The criteria measure how firmly each tool fixes the words.

| # | Criterion | What good looks like |
| --- | --- | --- |
| B1 | **Ubiquitous language** | One glossary, every term defined once, linked from where it is used |
| B2 | **Naming discipline** | Rules that stop the same word naming two things, or two words naming one |
| B3 | **Requirement grammar** | A fixed sentence shape for requirements and acceptance criteria |
| B4 | **Tool-enforced vocabulary** | A check fails on a banned, retired or vague term |
| B5 | **Templates per item kind** | Each kind of item has its sections, and a tool checks them |
| B6 | **Stable identifiers** | IDs never change or get reused, and links resolve |
| B7 | **Style rules** | One language variant, sentence rules, a ban on hedges |
| B8 | **Code and spec share names** | Entities and classes keep the spec's names, enforced |

### How each tool does it

**SE.**

- B1: an 82-line glossary of about 70 terms, small for 13,457 pages; terms are not linked systematically.
- B2: **D516**, five naming rules and **seven classes of names** (persona, role on a record, entity, screen or report,
  outside party, AI or system actor, not a name). Generic words ("order", "request", "report", "rule"...) are never
  left unqualified; a person acting is the persona and the record is the entity ("Customer" vs "Customer record").
  **D496** applied 1,703 reviewed terms (493 variants, 592 vague words) across the charts and prose. This is the most
  rigorous naming policy of any tool here.
- B3: Given/when/then criteria in use cases and business rules, and examples tables with values in every business
  rule. No EARS-style grammar for requirements.
- B4: **gap.** D496 says "a check fails on any old or vague term", but no script or test in the repository does this
  (no match for a vocabulary check in `.claude/`, `.github/scripts/` or `tests/`). The naming rules are applied by
  agents and reviewers only. In code, `tests/conventions/` enforce names (entity folders, `SE` exceptions, units in
  names, shared method names), and `test_agent_definitions.py` fails on retired folder names in prompts.
- B5: 13 templates; `template_checker.py` checks the section order of a new spec page, `check_ticket.py` that of a
  ticket.
- B6: IDs never change or get reused (`UC-F6-01`, `BR-F6-01`, `D573`...); `id_checker.py`, `link_checker.py` and
  `spec_ids.py` resolve them.
- B7: plain British English, full sentences, no semicolons, no em dashes, one sentence per line in messages; mostly
  applied by agents, partly by conventions tests.
- B8: entity folders named in the singular after their entity (D580, `tests/conventions/entity_folders/`), but no test
  ties an `E-F6-01` name to its class name.

**SK.** The constitution can fix terminology, but nothing enforces it; templates give sections; no IDs beyond
requirement numbers in a feature (`FR-001`); no glossary convention.

**KI.** **EARS** gives the strongest requirement grammar of the agent tools; steering files can hold a glossary; no
check on vocabulary; requirement numbers per spec.

**BM.** PRD and architecture templates, story templates; a glossary is possible in the PRD; no enforcement; story IDs
per epic.

**OS.** Requirements with "SHALL/MUST" and scenarios in a fixed delta format, validated by `openspec validate` for
structure; no vocabulary check; requirement names are the keys of the deltas.

**TS.** Specs are structured and tied to code generation, which keeps names aligned between spec and code (B8); no
documented glossary enforcement.

**TM.** No wording controls.

**RE.** Glossaries as managed artefacts, controlled natural language in some programmes, requirement-quality
analysers that flag weak words, attributes per requirement, IDs and baselines.

### Part B scores (0 to 5)

| # | Criterion | SE | SK | KI | BM | OS | TS | TM | RE |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B1 | Ubiquitous language | 3 | 1 | 2 | 2 | 1 | 2 | 0 | 4 |
| B2 | Naming discipline | 5 | 1 | 1 | 1 | 1 | 2 | 0 | 3 |
| B3 | Requirement grammar | 3 | 2 | 5 | 2 | 4 | 3 | 0 | 4 |
| B4 | Tool-enforced vocabulary | 2 | 0 | 0 | 0 | 0 | 1 | 0 | 3 |
| B5 | Templates per item kind, checked | 5 | 3 | 3 | 3 | 4 | 3 | 1 | 4 |
| B6 | Stable identifiers, resolved | 5 | 2 | 2 | 2 | 3 | 2 | 2 | 5 |
| B7 | Style rules | 4 | 1 | 1 | 1 | 1 | 1 | 0 | 3 |
| B8 | Code and spec share names | 3 | 2 | 2 | 2 | 2 | 4 | 1 | 2 |
| | **Average** | **3.8** | **1.5** | **2.0** | **1.6** | **2.0** | **2.3** | **0.5** | **3.5** |

## Part C: scale and business complexity

| # | Criterion | SE | SK | KI | BM | OS | TS | TM | RE |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C1 | Corpus size handled in practice (13k pages) | 5 | 1 | 1 | 2 | 3 | 3 | 1 | 5 |
| C2 | One item per page, linkable | 5 | 1 | 1 | 2 | 3 | 3 | 1 | 5 |
| C3 | Traceability spec → ticket → plan → code → test | 4 | 3 | 3 | 3 | 3 | 3 | 2 | 4 |
| C4 | Cross-cutting rules (law per country, sectors, budgets) | 5 | 1 | 1 | 1 | 1 | 1 | 0 | 3 |
| C5 | Decision log (ADRs) | 5 | 2 | 1 | 2 | 3 | 1 | 0 | 3 |
| C6 | Brownfield change as deltas | 2 | 2 | 2 | 2 | 5 | 3 | 1 | 4 |
| C7 | Context economy (agent sees only what it needs) | 4 | 2 | 3 | 4 | 3 | 3 | 2 | n/a |
| C8 | Roadmap and dependency graph across features | 5 | 1 | 1 | 3 | 1 | 1 | 4 | 3 |
| | **Average** | **4.4** | **1.6** | **1.6** | **2.4** | **2.8** | **2.3** | **1.4** | **3.9** |

Notes:

- C3: SE links `TICKET.md` to spec IDs, copies them into `PLAN.md` and every brief (TKT-2), and `EXPLAIN.md` links
  every line changed; what it lacks is a link from a test to the business rule it proves, checked by a tool.
- C6: SE's specifications are a snapshot with decisions on top; a change to a confirmed rule is a new decision and an
  edited page, with no delta format. OpenSpec is built for this.
- C7: SE loads an index of rules (`tickets.md`) and writes a facts file for the planner (LV-P0-06); BMAD's sharded
  stories are the other strong answer.
- C8: SE's 12-phase roadmap with `ticket-graph.json` and the start rule (TKT-16) is unique among the agent tools; Task
  Master tracks task dependencies, not features.

## Part D: planning and execution

| # | Criterion | SE | SK | KI | BM | OS | TS | TM | RE |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D1 | Plan as a machine-checked task graph | 5 | 2 | 2 | 2 | 2 | 1 | 4 | n/a |
| D2 | Parallel agents with file ownership | 5 | 1 | 1 | 1 | 1 | 1 | 1 | n/a |
| D3 | Interface pinned before tests and code | 5 | 2 | 2 | 2 | 1 | 3 | 1 | n/a |
| D4 | Isolation (worktrees, hand-offs, one commit) | 5 | 1 | 1 | 1 | 1 | 1 | 1 | n/a |
| D5 | Resume after a stop (idempotent runs) | 5 | 2 | 3 | 2 | 3 | 2 | 3 | n/a |
| D6 | Several features at once, conflict rule | 5 | 1 | 1 | 1 | 2 | 1 | 1 | n/a |
| D7 | Model tier per role | 5 | 1 | 2 | 2 | 1 | 1 | 2 | n/a |
| | **Average** | **5.0** | **1.4** | **1.7** | **1.6** | **1.6** | **1.4** | **1.9** | n/a |

## Part E: quality gates

| # | Criterion | SE | SK | KI | BM | OS | TS | TM | RE |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | Tests first, enforced | 5 | 3 | 2 | 3 | 1 | 3 | 1 | 2 |
| E2 | Architecture and style rules as tests | 5 | 1 | 1 | 1 | 1 | 1 | 0 | 1 |
| E3 | Independent review agent with converging rounds | 5 | 1 | 1 | 3 | 1 | 1 | 0 | 3 |
| E4 | Test weakening detected | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| E5 | Hooks format and check before hand-back | 5 | 0 | 4 | 0 | 0 | 1 | 0 | 0 |
| E6 | End-to-end tests for screens | 4 | 1 | 1 | 2 | 1 | 1 | 0 | 2 |
| E7 | CI gate on the spec itself | 4 | 0 | 0 | 0 | 2 | 1 | 0 | 3 |
| | **Average** | **4.6** | **0.9** | **1.3** | **1.3** | **0.9** | **1.1** | **0.1** | **1.6** |

## Part F: governance and the person in the loop

| # | Criterion | SE | SK | KI | BM | OS | TS | TM | RE |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F1 | Explicit approval gates (plan, code, push) | 5 | 3 | 4 | 3 | 4 | 2 | 1 | 5 |
| F2 | Branching and merge policy enforced by hooks | 5 | 1 | 1 | 1 | 1 | 1 | 0 | 3 |
| F3 | Roles and tool limits per agent in CI | 5 | 0 | 1 | 1 | 0 | 1 | 0 | n/a |
| F4 | Prompt-injection hygiene (issue text is data) | 4 | 1 | 1 | 1 | 1 | 1 | 0 | n/a |
| F5 | Customer requests kept out of the roadmap until approved | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| F6 | Person's load (approvals needed per feature) | 2 | 4 | 4 | 3 | 4 | 4 | 5 | 2 |
| | **Average** | **4.3** | **1.5** | **1.8** | **1.5** | **1.7** | **1.5** | **1.0** | **3.3** |

F6 is scored the other way round: a high score means a light load. SE asks for three human steps per ticket (plan,
code review, push) and a long rule set to know.

## Part G: observability, cost and self-improvement

| # | Criterion | SE | SK | KI | BM | OS | TS | TM | RE |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| G1 | Live progress of agents | 5 | 1 | 3 | 1 | 1 | 2 | 2 | n/a |
| G2 | Time and tokens recorded per run | 5 | 0 | 2 | 0 | 0 | 1 | 1 | n/a |
| G3 | Phase efficiency report with levers | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| G4 | Every rule names its enforcer | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| G5 | Gap → fix + failing test + rule (TKT-22) | 5 | 0 | 0 | 1 | 0 | 0 | 0 | 2 |
| G6 | Cost per feature (lower cost, higher score) | 1 | 4 | 3 | 2 | 5 | 3 | 4 | 2 |
| | **Average** | **4.3** | **0.8** | **1.3** | **0.7** | **1.0** | **1.0** | **1.2** | **2.0** |

G6: P0 used 483.25M workflow tokens plus 754.30M in the coordinator session for 25 tickets, with 39 of 97 verify rounds
failing. That buys rigour, but it is the most expensive option here by an order of magnitude.

## Part H: adoption and portability

| # | Criterion | SE | SK | KI | BM | OS | TS | TM | RE |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | Reusable on another project as is | 1 | 5 | 4 | 4 | 5 | 3 | 5 | 4 |
| H2 | Agent and IDE neutrality | 1 | 5 | 1 | 4 | 5 | 3 | 4 | 5 |
| H3 | Learning curve (gentler, higher) | 1 | 4 | 4 | 2 | 5 | 3 | 4 | 1 |
| H4 | Set-up cost (lower, higher) | 1 | 5 | 5 | 3 | 5 | 3 | 5 | 1 |
| H5 | Maintenance burden of the harness itself (lower, higher) | 1 | 4 | 5 | 3 | 4 | 4 | 4 | 2 |
| H6 | Community, documentation outside the project | 1 | 5 | 4 | 4 | 4 | 3 | 4 | 5 |
| | **Average** | **1.0** | **4.7** | **3.8** | **3.3** | **4.7** | **3.2** | **4.3** | **3.0** |

SE is welded to SimpleERP: its paths, `AGENT.md`, the spec IDs, GitHub `gpbcom/SimpleERP` and Claude Code. About
96,000 lines of harness and convention code must be kept up; the P0 report counts 12 harness changes while the phase
ran.

## Summary matrix

Averages per part, 0 to 5. "Weighted" uses the weights of this comparison's question: ambiguity 25 %, wording 20 %,
scale 15 %, then 8 % each for planning, quality and governance, 6 % for observability and 10 % for adoption. Parts
scored n/a for RE are left out of its weighted score, with the weights rescaled.

| Part | Weight | SE | SK | KI | BM | OS | TS | TM | RE |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A. Ambiguity | 25 % | **4.3** | 2.1 | 1.4 | 2.0 | 1.9 | 1.5 | 0.6 | 3.1 |
| B. Wording | 20 % | **3.8** | 1.5 | 2.0 | 1.6 | 2.0 | 2.3 | 0.5 | 3.5 |
| C. Scale and complexity | 15 % | **4.4** | 1.6 | 1.6 | 2.4 | 2.8 | 2.3 | 1.4 | 3.9 |
| D. Planning and execution | 8 % | **5.0** | 1.4 | 1.7 | 1.6 | 1.6 | 1.4 | 1.9 | n/a |
| E. Quality gates | 8 % | **4.6** | 0.9 | 1.3 | 1.3 | 0.9 | 1.1 | 0.1 | 1.6 |
| F. Governance | 8 % | **4.3** | 1.5 | 1.8 | 1.5 | 1.7 | 1.5 | 1.0 | 3.3 |
| G. Observability and cost | 6 % | **4.3** | 0.8 | 1.3 | 0.7 | 1.0 | 1.0 | 1.2 | 2.0 |
| H. Adoption | 10 % | 1.0 | **4.7** | 3.8 | 3.3 | **4.7** | 3.2 | 4.3 | 3.0 |
| **Weighted** | 100 % | **4.0** | 1.9 | 1.8 | 1.9 | 2.2 | 1.9 | 1.2 | 3.1 |

### Reading the matrix

- **SE leads on everything but adoption and cost.** Its edge on ambiguity comes from things the other tools do not
  have at all: a decision register, a precedence rule (D573), unsourced-value detection, expert-review markers (D574)
  and a stop rule (TKT-2). Its edge on wording is D516 and D496, applied by people and agents rather than tools.
- **Spec Kit is the closest on ambiguity at feature scale**: `[NEEDS CLARIFICATION]`, `/clarify` and `/analyze` are a
  lighter version of SE's A1 and A3, without a register, precedence or sourcing.
- **Kiro has the best requirement grammar (EARS).** SE has nothing equivalent; its Given/when/then criteria and
  examples tables cover acceptance, not every requirement sentence.
- **OpenSpec has the best change model.** SE treats the specifications as a confirmed snapshot; OpenSpec's deltas would
  suit the years after V1, when confirmed rules change.
- **BMAD is strongest when the requirements start vague**, through its Analyst and PM elicitation, which is close to
  SE's interview rounds, but its outcome stays in documents, not in IDs and checks.
- **Classic RE is the only peer on scale, wording and traceability**, but has no agents and a heavy process.
- **Choose by context:** SE's approach pays off for a long-lived product with law-driven rules and a large domain; for
  a small product, a single team or a brownfield service, Spec Kit or OpenSpec give most of the benefit at a fraction
  of the cost.

## Findings and recommendations for the harness

Each finding is a gap under TKT-22: fixing it means the fix, a test that fails without it, and the rule with its
enforcers.

| # | Finding | Evidence | Recommendation | Borrowed from |
| --- | --- | --- | --- | --- |
| 1 | **The vocabulary check D496 promises does not exist** | D496: "a check fails on any old or vague term"; no such script or test in `.claude/`, `.github/scripts/` or `tests/` | A `terms.yaml` catalogue (approved names with their class, retired variants, generic words that must be qualified) and a spec check that fails on a retired or unqualified term in a new statement; run it on `TICKET.md` and briefs too | RE requirement-quality analysers |
| 2 | **The glossary is far smaller than the vocabulary** | 82 lines for 1,703 reviewed terms and 13,457 pages | Generate the glossary from the terms catalogue of finding 1, with each term's class (D516) and the ID of its page; link first uses | DDD ubiquitous language |
| 3 | **No grammar for requirement sentences** | Business rules have a one-sentence Statement with no fixed shape | Adopt an EARS-like shape for `Statement` of business rules and `REQ-T*` ("When ..., the system shall ..."), checked by `template_checker.py` | Kiro (EARS) |
| 4 | **Contradictions are checked against decisions only, and only for new lines** | `spec-checks.yml` AI checker reads added lines against decided decisions | A scheduled corpus pass, per capability, comparing each business rule with its use cases, entities and country rules; same-kind conflicts opened as questions automatically | Spec Kit `/analyze`, D573 |
| 5 | **Agent assumptions are checked by an agent only** | TKT-8 enforcers are the scribe and the reviewer | A machine check that every assumption in `PROGRESS.md` has a verdict in `REVIEW.md`, and that an assumption touching a business rule opens a spec question or pull request | Spec Kit clarifications section |
| 6 | **"Most conservative option" is undefined** | TKT-8 text | Define it per kind: refuse rather than allow, keep data rather than delete, ask the person rather than act, stricter legal reading; list it in the rule page | |
| 7 | **No delta format for changing confirmed rules** | Decisions and page edits only | Spec pull requests carry an ADDED, MODIFIED, REMOVED summary per ID, generated from the diff, so a reviewer sees what a rule was and becomes | OpenSpec |
| 8 | **Tests do not name the rule they prove** | No test-to-ID link is checked | Require each test class or test of a ticket to cite the `BR-`, `UC-` or `CR-` it proves (a marker or a docstring), and report the rules of a ticket with no test | RE traceability matrices |
| 9 | **Bulk confirmation lowers scrutiny** | D572 confirmed the proposals in bulk | Sample a share of bulk-confirmed items for an explicit second review, prioritising money, tax and personal data | RE review baselines |
| 10 | **Cost and rework are high** | 483.25M tokens, 39 of 97 verify rounds failed in P0 | Keep acting on the P0 levers; measure P1 against P0 per ticket; consider a cheaper path for documentation-only tickets | OpenSpec's light loop |
| 11 | **The harness cannot be reused elsewhere** | Paths and IDs hard-wired | If reuse matters, extract the project-neutral parts (task graph, worktrees, hand-offs, rules-to-enforcers, efficiency report) behind a configuration file | Spec Kit's agent-neutral templates |

## Sources

- SimpleERP: `docs/specs/README.md`, `docs/specs/_templates/`, D496, D516, D572, D573, D574, `docs/harness/rules/`
  (TKT-2, TKT-8, TKT-22), `.claude/agents/planner.md`, `.github/workflows/spec-checks.yml`,
  `.github/scripts/erp_ci/spec_checks/`, `docs/tickets/HARNESS-EFFICIENCY-P0.md`, `docs/tickets/LESSONS.md`.
- Spec Kit: [clarify command template](https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/clarify.md),
  [pull request adding `/analyze`](https://github.com/github/spec-kit/pull/491/files),
  [Analyze and Clarify](https://specifyplus.panaversity.org/docs/spec-driven-development/analyze),
  [command reference (Japanese)](https://rising3.github.io/speckit-guide/reference/command-reference-constitution-specify-clarify).
- Kiro: [Introducing Kiro](https://kiro.dev/blog/introducing-kiro/),
  [Kiro: the complete guide for teams](https://builder.aws.com/content/39juiKF2uwxhek0RuYHhjf24JjL/kiro-the-complete-guide-for-teams),
  [Spec-driven development with Kiro](https://builder.aws.com/content/3Lza1kaz2WAzNe0FAOgi6hfpsFC/spec-driven-development-with-kiro-planning-a-small-feature-from-a-spec).
- OpenSpec, BMAD, Tessl: [Spec Kit vs BMAD vs OpenSpec (2026)](https://dev.to/willtorber/spec-kit-vs-bmad-vs-openspec-choosing-an-sdd-framework-in-2026-d3j),
  [Best spec-driven development tools (2026)](https://codemyspec.com/blog/best-spec-driven-development-tools),
  [7 spec-driven development tools](https://ssojet.com/blog/best-spec-driven-development-tools.md),
  [SDD frameworks comparison](https://davidedaniel.github.io/research/papers/sdd-frameworks/frameworks-comparison.html),
  [Spec-driven development procedure](https://agentic-software-engineering.readthedocs.io/en/latest/procedure/spec-driven-development.html).
- Classic requirements engineering: ISO/IEC/IEEE 29148 (qualities of a requirement), EARS (Mavin et al., 2009).
