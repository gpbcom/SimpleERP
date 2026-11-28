# T1.14: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- An approval belongs to one commit, and any change to the code voids it (BR-F25-27, acceptance criteria 1 to 4 of [TICKET.md](TICKET.md)).
- At most two repair cycles, then the maintainer decides (BR-F25-28, criteria 6 to 9).
- The work lives in `.claude`, on the harness the agent team already uses. No second set of agents is added ([PLAN.md](PLAN.md)).
- The Code Reviewer is read only, and `guard_role.py` refuses any other Bash command or a redirect ([`.claude/roles.json:114-121`](../../../.claude/roles.json#L114-L121), TKT-31).
- The prerequisites T1.07, T1.10 and T1.13 have no plan, so the contract format is fixed by this ticket ([PLAN.md](PLAN.md)).
- AGENT.md applies to `backend/`, `plugins/` and `sdk/`, not to the harness scripts, which keep command lines ([`pyproject.toml:65`](../../../pyproject.toml#L65)).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | Where the repair cycle is counted | In `repairs.json`, for the whole ticket | The cycle carried by the verification record | One more file read by `verification.py` |
| [D2](#d2) | How the Code Reviewer records CHANGES_REQUESTED | `--findings-json` inline, two commands allowed in `roles.json` | A findings file written by the reviewer | Free text inside a shell command |
| [D3](#d3) | What counts as a weakened test | Removed or changed assertion, added skip, from the diff | Only removed assertions and skips | False refusals go to the maintainer |
| [D4](#d4) | Where verification and repair state is kept | Outside tracked files, under the git common directory | A tracked file, or GitHub checkpoints | Not visible to a reviewer until T1.15 |
| [D5](#d5) | When a cannot-run check blocks | Exit 126 or 127, OSError, timeout | Any non-zero exit | Other causes need `blocked` by hand |
| [D6](#d6) | Which records a new commit supersedes | Any state but Superseded | Only Passed and Changes requested | More records voided than the diagram shows |
| [D7](#d7) | Scripts as standalone harness commands | Plain scripts under `.claude/scripts/` | Packages under `backend/` | Per-file ruff relaxations |

## <a id="d1"></a>D1: Where the repair cycle is counted

**Chosen:** the cycle is read from the repair state. · **Where:** [`repair.py:296`](../../../.claude/scripts/repair/repair.py#L296), [`verification.py:262-270`](../../../.claude/scripts/verification/verification.py#L262-L270) · **Source:** review fix, read from the diff

| Option | For | Against |
| --- | --- | --- |
| ✅ `repairs.json` count, and a record takes the higher cycle | A missing `--cycle` (default 0) cannot reset the count, which the review found as a bypass of AC7 | `verification.py` reads a file that `repair.py` owns |
| Cycle carried by the verification record only | One source, as E-F25-22 numbers the cycle | A record opened through `sync` with no `--cycle` started again at cycle 0 and allowed a third cycle |

**Trade-off:** two scripts share one file, so a malformed `repairs.json` surfaces in `verification.py`.

**Revisit when:** the verification and repair state are moved to run checkpoints (T1.15).

## <a id="d2"></a>D2: How the Code Reviewer records CHANGES_REQUESTED

**Chosen:** `verdict --findings-json`, with the two commands allowed. · **Where:** [`.claude/roles.json:118-120`](../../../.claude/roles.json#L118-L120), [`verification.py:473`](../../../.claude/scripts/verification/verification.py#L473) · **Source:** review fix

| Option | For | Against |
| --- | --- | --- |
| ✅ Inline findings | The read-only role writes no file, and a redirect stays refused | Free text with `>`, `\|` or `;` may be refused by `guard_role.py` (follow-up) |
| A findings file | Simple for long findings | The reviewer does not write (E-F25-22, TKT-31), so AC1 and AC5 could not be met |

**Trade-off:** the findings go through the shell. **Revisit when:** the follow-up test on special characters shows a refusal.

## <a id="d3"></a>D3: What counts as a weakened test

**Chosen:** a removed assertion, an added skip or xfail, and any changed assertion line. · **Where:** [`weakening.py:128`](../../../.claude/scripts/verification/weakening.py#L128) · **Source:** [PLAN.md](PLAN.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ Include changed assertions | The conservative reading: a looser expected value is a weakening (UC-F25-35 error flow 3e) | A repair that really must change an expected value is refused |
| Removed assertions and skips only | Fewer false refusals | A looser expected value would pass unseen |

**Trade-off:** a refused repair goes to the maintainer. **Revisit when:** false refusals are met in a real run (open point: none measured yet).

## <a id="d4"></a>D4: Where verification and repair state is kept

**Chosen:** `<git common dir>/erp/<ticket>/`. · **Where:** [`verification.py:117`](../../../.claude/scripts/verification/verification.py#L117), [`repair.py:69`](../../../.claude/scripts/repair/repair.py#L69) · **Source:** [PLAN.md](PLAN.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ Git common directory | Same place as the existing `.git/erp/<ID>/` state, no tracked file changes | Not reviewable on GitHub |
| GitHub checkpoints | Visible to the maintainer | That is T1.15, out of scope |

**Trade-off:** the maintainer reads the JSON output for now. **Revisit when:** T1.15 lands.

## <a id="d5"></a>D5: When a check is blocked rather than failed

**Chosen:** exit 126 or 127, a start error or a timeout is blocked. · **Where:** [`check_runs.py:38-59`](../../../.claude/scripts/verification/check_runs.py#L38-L59) · **Source:** [PLAN.md](PLAN.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ Narrow set of codes | A real test failure is a finding, not a block (AC3 needs Blocked only for what cannot run) | A stack that is down exits with an ordinary code and needs `verification.py blocked` |
| Any non-zero exit blocks | Never a false Passed | A failing test would go to the maintainer, never to repair |

**Trade-off:** the test engineer must record other causes. **Revisit when:** a common cannot-run cause shows another exit code.

## <a id="d6"></a>D6: Which records a new commit supersedes

**Chosen:** any state but Superseded, by the override of `move`. · **Where:** [`verification.py:161-172`](../../../.claude/scripts/verification/verification.py#L161-L172) · **Source:** [PLAN.md](PLAN.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ Any state | BR-F25-27 says any change to the code voids a verification | More arrows than the E-F25-22 diagram |
| Only Passed and Changes requested | Matches the diagram | A Running or Checked record of an old commit could survive |

**Trade-off:** extends the diagram. **Revisit when:** E-F25-22 is updated.

## <a id="d7"></a>D7: Standalone scripts under `.claude/scripts/`

**Chosen:** plain Python scripts with an argparse command line. · **Where:** [`pyproject.toml:79-82`](../../../pyproject.toml#L79-L82) · **Source:** read from the diff

| Option | For | Against |
| --- | --- | --- |
| ✅ Harness scripts | AGENT.md allows command lines only in `.claude/`; the other harness scripts do the same | Ruff rules `D`, `N`, `PT` and others are relaxed for the five files |
| A package in `backend/` | Full AGENT.md style | AGENT.md forbids a command line there |

**Trade-off:** the five scripts do not follow the class-per-file shape. **Revisit when:** the harness scripts are brought under AGENT.md as a whole.

## 📝 Assumptions behind the choices

- The repair cycle counts for the whole ticket: supports [D1](#d1).
