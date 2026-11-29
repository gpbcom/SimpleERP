# T1.19: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- The checks reuse the existing resolver, not a second one: acceptance criterion 7 of [TICKET.md](TICKET.md) and the T1.19 roadmap row.
- `erp_ci` never imports `erp_harness` (`tests/conventions/`, AGENT.md "Harness code"), so the resolver cannot be loaded as a module (plan change of 2026-11-29, in [PLAN.md](PLAN.md)).
- One class per file and at most five Python files per folder (AGENT.md "File shape").
- No agent invents a fact: an AI finding must not become a listed finding without a check (D482, TKT-8).
- A fork never runs the checks, and the workflow holds `contents: read` only (D437 as revised by D442, per the plan).
- UC-F25-23 says an AI checker finds statements and the tool checks are deterministic, so criteria 2 and 5 must be testable without a model.

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | How erp_ci reuses the resolver | Child process through `SpecIdsClient` | Load `spec_ids.py` as a module | An extra `--root`, `--json`, `--scan` surface on the harness CLI |
| [D2](#d2) | Where unsourced values and contradictions come from | Values deterministic, contradictions by the AI checker, guarded | AI for everything | A digit-based value detector misses sourceless claims with no number |
| [D3](#d3) | Which AI findings the report keeps | Only against new statements and `✅ decided` decisions | Show every AI finding | Imprecise AI findings are silently ignored |
| [D4](#d4) | Result without AI findings | Never passed | Pass on the tool checks alone | A broken AI job blocks the pull request |
| [D5](#d5) | How the maintainer is asked and the agent is sent back | `gh pr ready` and `--undo` | A label or a comment only | Depends on T1.18 opening a draft |
| [D6](#d6) | Splitting the tool checks | Four classes and a command | One large `ToolChecks` | More files |
| [D7](#d7) | Link and anchor reading | erp_ci's own regexes | Import the harness helpers | Small duplication |
| [D8](#d8) | Template kind | The `spec_id` of the scan | A local file-name regex | Depends on the scan reporting the ID |
| [D9](#d9) | The K01 reuse test | Rewritten to the child-process design | Keep the module-loading assertion | None beyond the approved change |
| [D10](#d10) | The report | One updated comment and an artifact | A new comment per run | Comment history lives in GitHub's edit log |
| [D11](#d11) | The revise loop | Same branch, no cap | An invented round limit | Cost is bounded only by `agent.yml` |

## <a id="d1"></a>D1: How erp_ci reuses the resolver

**Chosen:** `SpecIdsClient` runs `spec_ids.py --root <repo> --json/--scan` as a child process · **Where:** [`spec_ids_client.py:18`](../../../.github/scripts/erp_ci/spec_checks/spec_ids/spec_ids_client.py#L18) · **Source:** plan change of 2026-11-29, approved by the person

| Option | For | Against |
| --- | --- | --- |
| ✅ Child process | Obeys the rule that erp_ci never imports erp_harness. Follows the pattern of `erp_ci/contracts/contract_harness.py`. Criterion 7 holds: one resolver | `spec_ids.py` had to gain `--root`, `--json` and `--scan` ([`spec_ids_command.py:50-52`](../../../.claude/scripts/erp_harness/specs/commands/spec_ids_command.py#L50-L52)) |
| Load the script as a module | No new CLI options | Forbidden by `tests/conventions/` and by the reuse tests |
| Compile the ID pattern in erp_ci | Simple | A second resolver, which criterion 7 forbids |

**Trade-off:** a child process per call batch, and a wider harness CLI, for one resolver.

**Revisit when:** the CI image installs the harness as a package that erp_ci may import.

## <a id="d2"></a>D2: Where unsourced values and contradictions come from

**Chosen:** unsourced values are found by a digit detector, contradictions by the AI checker · **Where:** [`unsourced_values.py:109`](../../../.github/scripts/erp_ci/spec_checks/new_statements/unsourced_values.py#L109) · **Source:** PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ Digit detector plus AI contradictions | UC-F25-23 makes the tool checks deterministic. Criteria 2 and 5 are tested without a model | A claim with no number and no source is not caught by the tools |
| AI for every finding | Wider reach | Criteria 2 and 5 would need a model, and results vary |

**Trade-off:** reach for repeatability. The AI prompt still asks for unsourced claims, and the guard keeps them only if they are new, unmarked statements.

**Revisit when:** the specifications define a statement and its sources more precisely.

## <a id="d3"></a>D3: Which AI findings the report keeps

**Chosen:** a contradiction is kept only when it points at a new statement and its decision resolves to a `✅ decided` page · **Where:** [`ai_findings.py:125-156`](../../../.github/scripts/erp_ci/spec_checks/report/ai_findings.py#L125-L156) · **Source:** PLAN.md, D482

| Option | For | Against |
| --- | --- | --- |
| ✅ Guard | D482: agents may invent facts, so a finding needs a real decided page | A finding one line off is ignored, and ignored ones appear only in the artifact (see the follow-up) |
| List every AI finding | Nothing hidden | An invented decision would send the pull request back |

**Trade-off:** precision over recall.

**Revisit when:** the prompt pins the page and line format, or `statements.json` is handed to the checker.

## <a id="d4"></a>D4: Result without AI findings

**Chosen:** never `passed` · **Where:** [`report.py:93`](../../../.github/scripts/erp_ci/spec_checks/report/report.py#L93) · **Source:** PLAN.md, D482

| Option | For | Against |
| --- | --- | --- |
| ✅ Fail closed | D482 requires it. E-F25-13 has only two results | A failed AI job blocks a clean pull request |
| Pass on tool checks alone | Never blocked | An unchecked pull request would reach the maintainer as clean |

**Trade-off:** availability for safety.

**Revisit when:** the specifications add a third result such as "not checked".

## <a id="d5"></a>D5: How the maintainer is asked, and the agent sent back

**Chosen:** `gh pr ready`, and `gh pr ready --undo` plus the revise job · **Where:** [`.github/workflows/spec-checks.yml:141-157`](../../../.github/workflows/spec-checks.yml#L141-L157) · **Source:** PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ Ready and draft | Uses a GitHub state that notifies reviewers. Conservative reading | The specifications do not say how maintainers are asked. T1.18 opens the pull request as non-draft |
| A label or a comment only | No state change | The specifications name neither |

**Trade-off:** relies on a reading, not on a stated rule.

**Revisit when:** a specification says how maintainers are asked, or T1.18 opens drafts.

## <a id="d6"></a>D6: Splitting the tool checks

**Chosen:** `ToolChecks`, `IdChecker`, `LinkChecker`, `TemplateChecker` and `ToolChecksCommand` · **Where:** [`tool_checks.py:17`](../../../.github/scripts/erp_ci/spec_checks/tool_checks/tool_checks.py#L17) · **Source:** K05

| Option | For | Against |
| --- | --- | --- |
| ✅ One class per file | AGENT.md's rule. Each check is testable alone | Four files in the folder, under the limit of five |
| One large `ToolChecks` | Fewer files | Breaks the one-class-per-file rule |

**Trade-off:** more files for rule compliance.

**Revisit when:** the folder would go past five files.

## <a id="d7"></a>D7: Link and anchor reading

**Chosen:** `LinkChecker` has its own regexes · **Where:** [`link_checker.py:30-35`](../../../.github/scripts/erp_ci/spec_checks/tool_checks/link_checker.py#L30-L35) · **Source:** K05

| Option | For | Against |
| --- | --- | --- |
| ✅ Own copy | erp_ci never imports erp_harness. An anchor pattern is not an ID pattern, so the single resolver still holds | Duplicates the harness's `TicketLinks` and `MarkdownAnchors` logic |
| Import harness classes | No duplication | Forbidden |
| A shared erp_ci helper | One place | K05 chose not to add one; no reason beyond that is recorded (open point) |

**Trade-off:** small duplication.

**Revisit when:** a third caller needs the same anchor logic.

## <a id="d8"></a>D8: Template kind

**Chosen:** the `spec_id` that the scan returns · **Where:** [`template_checker.py:55-64`](../../../.github/scripts/erp_ci/spec_checks/tool_checks/template_checker.py#L55-L64) · **Source:** K05

| Option | For | Against |
| --- | --- | --- |
| ✅ Scan's `spec_id` | No second resolver. One child process serves IDs and templates | Relies on `--scan` reporting the file's ID |
| A file-name regex | Local | A second resolver, forbidden |

**Trade-off:** coupling to the scan's output.

**Revisit when:** the scan's output shape changes.

## <a id="d9"></a>D9: The K01 resolver-reuse test

**Chosen:** rewritten to the child-process design · **Where:** [`test_tool_checks_resolver_reuse.py:16`](../../../tests/ci/spec_checks/tool_checks/test_tool_checks_resolver_reuse.py#L16) · **Source:** K05

| Option | For | Against |
| --- | --- | --- |
| ✅ Rewrite | The plan change of 2026-11-29 approved it and gave K05 the file | None recorded |
| Keep the old test | No change | It asserts the module-loading design and fails against the thin command file |

**Trade-off:** none beyond the approved change.

**Revisit when:** the reuse design changes again.

## <a id="d10"></a>D10: The report

**Chosen:** one `<!-- spec-check-report -->` comment, updated each run, and the `spec-check-report` artifact · **Where:** [`.github/workflows/spec-checks.yml:129-140`](../../../.github/workflows/spec-checks.yml#L129-L140) · **Source:** PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ One updated comment | E-F25-13 retention "as the pull request". GitHub keeps the edit history | A reader sees only the latest run |
| A comment per run | Full history in the thread | Noise on a loop with several rounds (reason inferred, open point) |

**Trade-off:** latest-only view.

**Revisit when:** the audit needs each run visible in the thread.

## <a id="d11"></a>D11: The revise loop

**Chosen:** the agent revises on the same branch, with no round limit · **Where:** [`.github/workflows/spec-checks.yml:158-183`](../../../.github/workflows/spec-checks.yml#L158-L183) · **Source:** PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ No cap | The specifications set none, and TKT-8 forbids inventing one | Up to 15 USD per round (5 and 10), bounded only by `agent.yml`'s turns, timeout and concurrency |
| A round limit | Bounds the cost | The number would be invented |

**Trade-off:** open cost for no invented fact. A question for `docs/specs/07-questions/` is a follow-up.

**Revisit when:** a maintainer answers the question about a cap.

## 📝 Assumptions behind the choices

- A git failure becomes `SECiError` and exit 2: supports [D6](#d6).
- A page missing from the scan gets no ID or template check, which cannot be reached: supports [D1](#d1) and [D8](#d8).
- The AI checker finds contradictions and values are found deterministically: supports [D2](#d2).
- Ready and `--undo` as the conservative reading: supports [D5](#d5).
- Without AI findings the result is never passed: supports [D4](#d4).
- No README and no Playwright task: no decision depends on them.
