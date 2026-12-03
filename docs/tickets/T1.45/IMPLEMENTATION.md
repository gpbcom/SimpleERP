# T1.45: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- Every endpoint logs at `INFO`, a `raise` has an `ERROR` before it, a function of several statements logs, and the models never log ([D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), [TICKET.md](TICKET.md)).
- No secret and no typed value in a log; lazy arguments; the logger is the last constructor argument ([`AGENT.md:371`](../../../AGENT.md#L371)).
- Harness stdout is unchanged at the default level, so its tests that parse stdout pass (TICKET.md, criterion 6).
- At most five Python files per folder ([`AGENT.md`](../../../AGENT.md), "File shape").
- AGENT.md is loaded by every session and has a 48,500-byte budget ([`AGENT.md`](../../../AGENT.md)).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | Where the tests live | Base scanner, three scanners in `logs/` | Use `loggers/` | Four scanner files |
| [D2](#d2) | What is a log call | Receiver ending in `logger` | Resolve by type | Other names missed |
| [D3](#d3) | Raise rule strictness | Strict, only `_unsupported` exempt | Exempt a bare raise | More edits |
| [D4](#d4) | Silent-function exemptions | AGENT.md list and a docstring marker | A list in the test | Marker is the ticket's own |
| [D5](#d5) | Helper that builds an exception | Log at the raise site | Log in the helper | Repetition |
| [D6](#d6) | Metering helper | Rename to `_unsupported` | Log at each raise | Misleading name |
| [D7](#d7) | Masker lines | DEBUG per value | One summary | Log volume |
| [D8](#d8) | OpenAPI refusal | Log, do not print | Keep printing | Silent above ERROR |
| [D9](#d9) | No-src log | DEBUG | Keep WARNING | Detail hidden |
| [D10](#d10) | Release refusal | Log and print | Log only | Two lines |
| [D11](#d11) | AGENT.md budget | Condense | Raise budget | 3 bytes headroom |

## <a id="d1"></a>D1: How the three rules are enforced

**Chosen:** One base `LogScanner` and three scanners, in a new folder `tests/conventions/logs/` · **Where:** [`log_scanner.py:14`](../../../tests/conventions/logs/log_scanner.py#L14) · **Source:** PLAN.md, read from the diff

| Option | For | Against |
| --- | --- | --- |
| ✅ A base scanner plus one scanner per rule | The file walking, log-call and data-holder detection are written once ([`log_scanner.py:74-116`](../../../tests/conventions/logs/log_scanner.py#L74-L116)). AGENT.md allows one class per file and wants classes with a shared method name to share a base (`breaches`) | Three sub-folders and four scanner files to read |
| Put the tests in `tests/conventions/loggers/` | The folder exists | PLAN.md records it already holds 4 of 5 Python files, and `tests/conventions/` holds 5 of 5, so AGENT.md's five-file limit blocks it |

**Trade-off:** A new folder, `logs/`, next to `loggers/`.

**Revisit when:** A rule of the logging family needs a different kind of scan (for example a runtime check).

## <a id="d2"></a>D2: What counts as a log call

**Chosen:** A call `<receiver>.<level>(...)` whose receiver ends with `logger` · **Where:** [`log_scanner.py:81-92`](../../../tests/conventions/logs/log_scanner.py#L81-L92) · **Source:** PLAN.md assumption

| Option | For | Against |
| --- | --- | --- |
| ✅ Name-based detection | Matches `logger` and `self.logger`, the names AGENT.md Logging prescribes | A logger under another name is not seen |
| Resolve the logger by type | Would find any name | Not chosen in PLAN.md, and no reason is recorded; open point |

**Trade-off:** A class must call its logger `logger`, which AGENT.md already requires.

**Revisit when:** A logger is passed under another name.

## <a id="d3"></a>D3: How strict the raise rule is

**Chosen:** A bare `raise` also needs an earlier `ERROR` in its statement list; `raise self._unsupported(...)` is exempt · **Where:** [`raise_log_scanner.py:32-66`](../../../tests/conventions/logs/raise_logs/raise_log_scanner.py#L32-L66) · **Source:** PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ Strictest reading of "ERROR just before each raise" | Matches AGENT.md and D576 literally. The unsupported helper already logs at ERROR (service-and-repository-layers page) | Forced the move of the `ERROR` line from helpers to raise sites, and a helper rename in metering (D6) |
| Exempt a bare `raise` | Fewer changes | Reads the rule loosely; PLAN.md chose the strict reading |

**Trade-off:** More edits across the repositories, in return for a rule with no gap.

**Revisit when:** The rule changes to allow a helper that logs at `ERROR`, see the follow-up on the metering helper.

## <a id="d4"></a>D4: Which functions are exempt from the silent-function rule

**Chosen:** `__init__`, abstract and overload functions, data holders, one-statement bodies, and a `Runs for every event` note in the docstring · **Where:** [`silent_function_scanner.py:41-49`](../../../tests/conventions/logs/silent_functions/silent_function_scanner.py#L41-L49) · **Source:** PLAN.md, reviewer assumptions

| Option | For | Against |
| --- | --- | --- |
| ✅ The list of AGENT.md Logging, with a docstring marker for per-event code | Visible to a reviewer, in line with the rule that a reason belongs in `Notes:` | The specifications give no marker, so this one is the ticket's own |
| A separate exemption list in the test | Would keep the source clean | A list of names drifts from the code; not recorded as considered, so open point |

**Trade-off:** The marker lives in the source, so each exemption is visible where it applies.

**Revisit when:** D576 names a marker for per-event code.

## <a id="d5"></a>D5: Where the ERROR line goes when a helper only builds an exception

**Chosen:** Helpers return the exception and the `ERROR` log is written at the raise site · **Where:** e.g. [`user_ticket.py:145-153`](../../../backend/devops/src/erp_devops/storage/user_ticket/user_ticket.py#L145-L153) · **Source:** read from the diff, review note

| Option | For | Against |
| --- | --- | --- |
| ✅ Log at the raise site | The raise scanner can see the `ERROR` in the same block. Secrets are named by key and errors by `type(error).__name__` (AGENT.md Logging) | More lines at each raise site |
| Keep the log inside the helper | One place per error | The scanner cannot see it, and only `_unsupported` is exempt |

**Trade-off:** A little repetition for a rule a test can check.

**Revisit when:** The scanner learns to follow helpers that log at `ERROR`.

## <a id="d6"></a>D6: Metering helper name

**Chosen:** Rename `_unavailable` to `_unsupported` · **Where:** [`metering_server.py:57`](../../../backend/shared/metering/src/erp_metering/storage/metering_servers/metering_server.py#L57) · **Source:** review note, follow-up

| Option | For | Against |
| --- | --- | --- |
| ✅ Borrow `_unsupported` | Its raises are exempt with no scanner change | The helper returns `SEMeteringServerUnavailableError`, so the name misleads |
| Keep `_unavailable` and log at each raise | Honest name | More edits; the review accepted the rename and listed it as a follow-up |

**Trade-off:** A misleading name for a passing test.

**Revisit when:** Follow-up: restore `_unavailable` and teach the scanner about helpers that log at `ERROR`.

## <a id="d7"></a>D7: One DEBUG line per masked value

**Chosen:** `_mask_text` and `_mask_node` log at every value · **Where:** [`masker.py:101`](../../../backend/devops/src/erp_devops/service/masker/masker.py#L101) and [`:133`](../../../backend/devops/src/erp_devops/service/masker/masker.py#L133) · **Source:** read from the diff, review follow-up

| Option | For | Against |
| --- | --- | --- |
| ✅ A DEBUG line in each helper | Passes the silent-function rule with no marker | DEBUG is written by default (root level DEBUG), so masking a large copy writes one line per value |
| Mark the helpers `Runs for every event` and log one summary in the public method | Far fewer lines | Not done in this ticket; the review made it a follow-up |

**Trade-off:** Log volume on a hot path.

**Revisit when:** A copy is masked at scale, or the log file grows noticeably.

## <a id="d8"></a>D8: The OpenAPI export refusal (K29)

**Chosen:** The command logs the error type at `DEBUG` and returns 2. The exporter's `ERROR` line is the only stderr line · **Where:** [`export_openapi_command.py:76`](../../../.github/scripts/erp_ci/api/commands/export_openapi_command.py#L76) · **Source:** K29

| Option | For | Against |
| --- | --- | --- |
| ✅ Log, do not print | One stderr line. The command relies on the exporter logging before it raises | If `ERP_HARNESS_LOG_LEVEL` is above `ERROR`, the command exits 2 in silence. The `DEBUG` line shows the type, not the message |
| Keep printing and drop the exporter's `ERROR` log | The refusal always shows | The exporter would break the raise rule |
| Print only when the exporter did not log | Always one line | Couples the command to what the exporter logged |

**Trade-off:** A silent exit at a high log level, for one line instead of two.

**Revisit when:** Follow-up: print when the logger would drop the line.

## <a id="d9"></a>D9: The no-src log of the exporter (K29)

**Chosen:** Lower the `no src folder` log from `WARNING` to `DEBUG` · **Where:** [`openapi_exporter.py:66`](../../../.github/scripts/erp_ci/api/openapi_exporter.py#L66) · **Source:** K29

| Option | For | Against |
| --- | --- | --- |
| ✅ `DEBUG` | The package-count `ERROR` that follows ([`openapi_exporter.py:90-93`](../../../.github/scripts/erp_ci/api/openapi_exporter.py#L90-L93)) already reports the failure, so there is one stderr line | The detail is hidden by default |
| Keep `WARNING` | The detail shows | Two stderr lines for one failure |

**Trade-off:** One line of detail.

**Revisit when:** The package-count error stops saying why.

## <a id="d10"></a>D10: Release with no test report prints twice

**Chosen:** Add the `ERROR` log and keep the printed refusal; the test expects both lines · **Where:** [`release_writer.py:104`](../../../.github/scripts/erp_ci/releases/release_writer.py#L104), [`test_ci_command.py:60-64`](../../../tests/ci/commands/test_ci_command.py#L60-L64) · **Source:** read from the diff

| Option | For | Against |
| --- | --- | --- |
| ✅ Log and print | The raise rule is met with no change to the command; stdout is unchanged (AC6) | Two stderr lines that say the same |
| Log only, as the OpenAPI export does | One line | Would change what the command prints, which this ticket was to leave alone; recorded as a follow-up |

**Trade-off:** Duplicate stderr text.

**Revisit when:** Follow-up: keep one line.

## <a id="d11"></a>D11: AGENT.md READMEs section condensed

**Chosen:** Shorten it to stay under the always-loaded budget · **Where:** [`AGENT.md:457-465`](../../../AGENT.md#L457-L465) · **Source:** review note

| Option | For | Against |
| --- | --- | --- |
| ✅ Condense | The Logging rule fits in 48,497 of 48,500 bytes | Two facts dropped from the README rule, outside the ticket's scope |
| Raise the budget or free it elsewhere | Loses nothing | Needs a decision; not taken in this ticket |

**Trade-off:** 3 bytes of headroom and a weaker README rule.

**Revisit when:** Follow-up: restore the sentence and free budget elsewhere.

## 📝 Assumptions behind the choices

- The exempt kinds are those of D576 and AGENT.md Logging plus models and tests: supports [D4](#d4).
- "More than one statement" means the body without its docstring: supports [D4](#d4).
- `__init__` and `__main__` blocks are exempt: supports [D4](#d4).
- Ten silent harness functions get one `DEBUG` line each: supports [D5](#d5).
- The no-src `WARNING` lowered to `DEBUG`: supports [D9](#d9).
