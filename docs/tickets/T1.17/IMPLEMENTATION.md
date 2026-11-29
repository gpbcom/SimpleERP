# T1.17: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- No answer goes out before the study note exists and cites what it read (criterion 1, BR-F25-06 in [TICKET.md](TICKET.md)).
- Bash limited to the check commands, and the job runs through `agent.yml` of T1.04 (criteria 4 and 5, D437).
- The agent reads untrusted customer text, so it holds no GitHub write tool and no shell sees the text ([`.github/workflows/agent.yml`](../../../.github/workflows/agent.yml)).
- The note has the shape of E-F25-04 and unknown area (UC-F25-05 2e) has no stated result, so the conservative option applies (TKT-8).
- Harness Python follows AGENT.md and TKT-33: classes in `erp_ci`, a thin command file, standard library only.
- At most five Python files per folder (AGENT.md, File shape).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | Where the customer text goes to the agent | Issue text in `prompt` input, fenced | A read-only GitHub issue tool in `agent.yml` | A textual fence instead of a structural one. |
| [D2](#d2) | How the note leaves the agent job | Artifact handover | The agent posts the note itself | Two extra jobs and a download step each. |
| [D3](#d3) | Who writes to the issue | Write scope only on note and answer | Keep write rights in the agent job | More jobs to read. |
| [D4](#d4) | One `run` step for the whole note job | One run step in the note job | Separate steps | Less granular log. |
| [D5](#d5) | Unknown area ends the run as a failure | Unknown area fails the job | Post a note with the outcome and end green | A failed run is the signal. |
| [D6](#d6) | Where the issue number comes from in `run` steps | env variables, never an interpolated event | Interpolate the event issue number in the command | A few more lines. |
| [D7](#d7) | Budget and turn limits | Limits from repository variables | A literal budget, as `work-contract.yml` has | A setup step for maintainers. |
| [D8](#d8) | Where the study note script lives and its shape | Command class in erp_ci | One self-contained file with its backlog line (first K04 version) | A big command class. |
| [D9](#d9) | Folder of the script | Own folder for the script | Put the file in `.github/scripts/` | A one-file folder. |
| [D10](#d10) | How errors are reported by `check` | All problems at once | Raise on the first error | A list to carry through every helper. |
| [D11](#d11) | Typing of the raw JSON | object for raw JSON | Pydantic `JsonValue` | More `isinstance` code. |
| [D12](#d12) | Request key of the note | request is an integer | Relax `check` to accept a sentence | A stricter note. |
| [D13](#d13) | Tests run the script as a child process | Child process tests | Import the classes | Slower tests. |
| [D14](#d14) | Test design: refusal table and loose stderr | Refusal table and loose stderr | One test per refusal, or a flat list | Messages are not pinned. |
| [D15](#d15) | Workflow tests read the workflow by text position and parametrize the scopes | Position-based workflow tests | Regexes over the whole script | Coarser check. |
| [D16](#d16) | Reading what `agent.yml` allows | Parse allowed tools from agent.yml | Hard-code the Bash list, as `test_agent_claude_step.py` does | A regex instead of a structured read. |
| [D17](#d17) | Issue number last in the prompt | Order test with rfind | Only require the number absent from `stable_prompt` | Strict about repeated terms. |
| [D18](#d18) | Where the workflow is documented | Docs placement | A row next to the agent rows, or a new subsection | A paragraph at the end. |
| [D19](#d19) | Entry in the security test | Sorted EXPECTED entry | Append at the end | A shared file. |

## <a id="d1"></a>D1: Where the customer text goes to the agent

**Chosen:** Title and body in the `prompt` input, fenced and labelled untrusted, after the issue number · **Where:** [`.github/workflows/feature-study.yml:44-51`](../../../.github/workflows/feature-study.yml#L44-L51) · **Source:** FIX-K05+K03, reviewer assumption

| Option | For | Against |
| --- | --- | --- |
| ✅ The `prompt` input of `agent.yml` | No change to T1.04's file. The text reaches only a `with:` input, never a shell. The test pins the fence and bans the text from every `run` and `env`. | The fence is textual only, so resistance rests on the prompt rule. A body holding the END line closes it early (follow-up). |
| A read-only GitHub issue tool in `agent.yml` | The agent would read the issue itself. | Needs a change to T1.04's file, and a new tool the study job should not hold. |
| An env var read by a `run` step | Simple to read. | The text would pass through a shell step, which the tests forbid. |

**Trade-off:** A textual fence instead of a structural one.

**Revisit when:** a nonce is added to the fence lines, or T1.04 offers a read-only issue tool.

## <a id="d2"></a>D2: How the note leaves the agent job

**Chosen:** The artifact `study-note` with `study-note.json`, downloaded by the `note` and `answer` jobs · **Where:** [`.github/workflows/feature-study.yml:22-24`](../../../.github/workflows/feature-study.yml#L22-L24) · **Source:** K05, plan

| Option | For | Against |
| --- | --- | --- |
| ✅ Artifact of the reusable workflow | The agent job needs no GitHub write tool, so BR-F25-06 (no answer before the note) is enforced by job order, not by the prompt. | Both later jobs download it and depend on the reusable workflow's artifact inputs. |
| The agent posts the note itself | One job fewer. | The agent would hold a GitHub write tool, and the note could not be checked first. The prompt says it never comments or closes. |

**Trade-off:** Two extra jobs and a download step each.

**Revisit when:** T1.04's workflow offers another output channel.

## <a id="d3"></a>D3: Who writes to the issue

**Chosen:** Deterministic `note` and `answer` jobs on `ubuntu-latest` with `GITHUB_TOKEN` and job-level `issues: write` · **Where:** [`.github/workflows/feature-study.yml:55-60`](../../../.github/workflows/feature-study.yml#L55-L60) · **Source:** plan assumption, read from the diff

| Option | For | Against |
| --- | --- | --- |
| ✅ Separate jobs, write scope only on them | A test refuses a write scope on any other job. The note is checked before the first comment. | The specifications do not say where non-agent steps run, so the choice is recorded as an assumption in the plan. |
| Keep write rights in the agent job | Fewer jobs. | The agent reads untrusted text, so it would hold the right to comment and close. |

**Trade-off:** More jobs to read.

**Revisit when:** D442 or a later ticket says where deterministic steps must run.

## <a id="d4"></a>D4: One `run` step for the whole note job

**Chosen:** check, outcome, render and comment in one step, outcome written to `GITHUB_OUTPUT` before the unknown-area branch exits 1 · **Where:** [`.github/workflows/feature-study.yml:75-84`](../../../.github/workflows/feature-study.yml#L75-L84) · **Source:** K05

| Option | For | Against |
| --- | --- | --- |
| ✅ One step | The tests read order on the concatenated `run` text. The output is written before `exit 1`, so downstream jobs still see it. | A failure does not say which sub-step failed except by its output. |
| Separate steps | Each step has a name in the log. | Order is checked by text position, so the tests would have to follow K05's split. |

**Trade-off:** Less granular log.

**Revisit when:** the job grows or needs per-step conditions.

## <a id="d5"></a>D5: Unknown area ends the run as a failure

**Chosen:** Comment for the maintainers, no note posted, `exit 1` · **Where:** [`.github/workflows/feature-study.yml:79-82`](../../../.github/workflows/feature-study.yml#L79-L82) · **Source:** plan assumption (UC-F25-05 2e has no stated result)

| Option | For | Against |
| --- | --- | --- |
| ✅ Stop, tell the maintainers, fail the job | The most conservative option (TKT-8). The run shows red. The `answer` job does not run. | A red run for a case that is not a bug. |
| Post a note with the outcome and end green | No red run. | The specifications give no result for 2e, so it would invent one. |

**Trade-off:** A failed run is the signal.

**Revisit when:** the specification states a result for 2e.

## <a id="d6"></a>D6: Where the issue number comes from in `run` steps

**Chosen:** `env` variable `ISSUE`, quoted in the command · **Where:** [`.github/workflows/feature-study.yml:70-76`](../../../.github/workflows/feature-study.yml#L70-L76) · **Source:** read from the diff, tests

| Option | For | Against |
| --- | --- | --- |
| ✅ `env` then `"$ISSUE"` | No GitHub expression sits in a shell line, and a test checks it for both jobs. | An extra block of env lines. |
| Interpolate the event issue number in the command | Shorter. | An expression in a shell line is an injection route that `test_no_run_step_interpolates_the_event` bans. |

**Trade-off:** A few more lines.

**Revisit when:** never, while the workflow runs shell with the event.

## <a id="d7"></a>D7: Budget and turn limits

**Chosen:** `max_turns` and `max_budget_usd` from repository variables · **Where:** [`.github/workflows/feature-study.yml:20-21`](../../../.github/workflows/feature-study.yml#L20-L21) · **Source:** K05

| Option | For | Against |
| --- | --- | --- |
| ✅ Variables `FEATURE_STUDY_MAX_TURNS` and `FEATURE_STUDY_MAX_BUDGET_USD` | Maintainers change the limits without editing the workflow, as `max_turns` already did. No value is invented (TKT-8). | They must define the variables first. When empty, `agent.yml`'s number inputs fail (follow-up). |
| A literal budget, as `work-contract.yml` has | Always set. | The ticket and its pages give no budget to write. |

**Trade-off:** A setup step for maintainers.

**Revisit when:** a budget is specified for the study.

## <a id="d8"></a>D8: Where the study note script lives and its shape

**Chosen:** `StudyNoteCommand(CiCommand)` in `erp_ci/feature_study/commands/`, behind a three-statement command file · **Where:** [`.github/scripts/erp_ci/feature_study/commands/study_note_command.py:15`](../../../.github/scripts/erp_ci/feature_study/commands/study_note_command.py#L15) · **Source:** FIX-K04+K01

| Option | For | Against |
| --- | --- | --- |
| ✅ Class in `erp_ci` plus a thin command file | Meets TKT-33, so `tests/conventions/` passes and no line is added to the harness backlog of [`pyproject.toml`](../../../pyproject.toml). Behaviour, exit codes and output are unchanged. | One large class. A logger and a few log lines were added, one of them a WARNING on stderr (follow-up). |
| One self-contained file with its backlog line (first K04 version) | Only the file the brief allowed. | `tests/conventions/harness` failed on it until it moved. |
| One class per sub-command | Smaller classes. | A refactor beyond the problem. |

**Trade-off:** A big command class.

**Revisit when:** a sub-command grows or is shared.

## <a id="d9"></a>D9: Folder of the script

**Chosen:** `.github/scripts/feature_study/` and `erp_ci/feature_study/` · **Where:** [`.github/scripts/feature_study/study_note.py:7-11`](../../../.github/scripts/feature_study/study_note.py#L7-L11) · **Source:** plan assumption

| Option | For | Against |
| --- | --- | --- |
| ✅ Own folder | `.github/scripts/` already holds five Python files (AGENT.md, five per folder). The tests also get their own folders under `tests/ci/`. | A new folder for one file. |
| Put the file in `.github/scripts/` | No new folder. | It would be a sixth Python file in the folder. |

**Trade-off:** A one-file folder.

**Revisit when:** more feature study scripts arrive.

## <a id="d10"></a>D10: How errors are reported by `check`

**Chosen:** Collect every problem in `self.problems`, print one per line on stderr, exit 1 · **Where:** [`.github/scripts/erp_ci/feature_study/commands/study_note_command.py:283-300`](../../../.github/scripts/erp_ci/feature_study/commands/study_note_command.py#L283-L300) · **Source:** K04

| Option | For | Against |
| --- | --- | --- |
| ✅ Collect | The contract is one problem per line, so a maintainer sees every error in one run. | More bookkeeping. |
| Raise on the first error | Simpler. | It shows one error per run. |

**Trade-off:** A list to carry through every helper.

**Revisit when:** never expected.

## <a id="d11"></a>D11: Typing of the raw JSON

**Chosen:** Values typed `object`, with an `isinstance` check for each field · **Where:** [`.github/scripts/erp_ci/feature_study/commands/study_note_command.py:117-147`](../../../.github/scripts/erp_ci/feature_study/commands/study_note_command.py#L117-L147) · **Source:** K04

| Option | For | Against |
| --- | --- | --- |
| ✅ `object` | Harness code allows the standard library and `yaml` only (AGENT.md, Harness code). | Manual checks for every field. |
| Pydantic `JsonValue` | The usual raw-input type of AGENT.md. | Pydantic is not allowed in harness code. |
| A dataclass model | Typed fields. | The input is untrusted and may have any shape, so every field would still need a check. |

**Trade-off:** More `isinstance` code.

**Revisit when:** the harness gets a validation helper.

## <a id="d12"></a>D12: Request key of the note

**Chosen:** `request` is the issue number as a JSON integer, and `check` refuses a `bool` · **Where:** [`.github/scripts/erp_ci/feature_study/commands/study_note_command.py:182-184`](../../../.github/scripts/erp_ci/feature_study/commands/study_note_command.py#L182-L184) · **Source:** FIX-K05+K03

| Option | For | Against |
| --- | --- | --- |
| ✅ Integer, pinned in the prompt and in a test | Matches E-F25-04 and the existing check. Round 1 found that `check` refused every real note because the prompt did not say it. | The prompt has to say it, and a test keeps it. |
| Relax `check` to accept a sentence | The agent could write anything. | It changes its owner's files and drifts from E-F25-04. |

**Trade-off:** A stricter note.

**Revisit when:** E-F25-04 changes the type.

## <a id="d13"></a>D13: Tests run the script as a child process

**Chosen:** `sys.executable` with a real temporary repository, asserting exit code, stdout and stderr · **Where:** [`tests/ci/feature_study/study_note/helpers.py:58`](../../../tests/ci/feature_study/study_note/helpers.py#L58) · **Source:** K01

| Option | For | Against |
| --- | --- | --- |
| ✅ Child process | Needs only the command line contract, covers real exit codes and streams. | Fails until the file exists. |
| Import the classes | Faster. | Does not test the command file or the streams. |
| Mock the filesystem | No temporary folder. | AGENT.md prefers real things to mocks. |

**Trade-off:** Slower tests.

**Revisit when:** never expected.

## <a id="d14"></a>D14: Test design: refusal table and loose stderr

**Chosen:** Two stacked `parametrize` (outcome by refusal), and loose stderr checks (the key name or non-empty) · **Where:** [`tests/ci/feature_study/study_note/test_study_note_check.py:64`](../../../tests/ci/feature_study/study_note/test_study_note_check.py#L64) · **Source:** K01

| Option | For | Against |
| --- | --- | --- |
| ✅ Stacked parametrize, loose messages | Each refusal is checked for both outcomes without repeating the table. The wording stays free. | Longer ids, weaker message checks. |
| One test per refusal, or a flat list | Short ids. | Repeats the table for each outcome. |
| Exact message text | Strong check. | Pins the wording of K04. |

**Trade-off:** Messages are not pinned.

**Revisit when:** a message becomes a contract.

## <a id="d15"></a>D15: Workflow tests read the workflow by text position and parametrize the scopes

**Chosen:** `position` with `str.find` on the joined `run` text, parametrized scopes and actions; terms from `ClassVar` lists · **Where:** [`tests/ci/workflows/feature_study/test_feature_study_jobs.py:35`](../../../tests/ci/workflows/feature_study/test_feature_study_jobs.py#L35) · **Source:** K02, K03

| Option | For | Against |
| --- | --- | --- |
| ✅ Position by text, parametrize | Does not depend on how steps are split or named. A failure names its scope, action or term. | It cannot tell which step holds which command. More test ids (36 in the agent file). |
| Regexes over the whole script | One check. | Fragile to wording. |
| Assertions per step by name | Exact. | Tied to K05's step names. |

**Trade-off:** Coarser check.

**Revisit when:** K05 splits the steps and the order needs finer control.

## <a id="d16"></a>D16: Reading what `agent.yml` allows

**Chosen:** Parse its `--allowedTools` list out of the workflow text and compare the study job against it · **Where:** [`tests/ci/workflows/feature_study/test_feature_study_agent.py:100`](../../../tests/ci/workflows/feature_study/test_feature_study_agent.py#L100) · **Source:** K03

| Option | For | Against |
| --- | --- | --- |
| ✅ Parse the real file | The test stays valid when T1.04 adds a check command. | A regex on stringified text. |
| Hard-code the Bash list, as `test_agent_claude_step.py` does | Simple. | Breaks when T1.04 changes the list. |
| Read the `claude_args` step directly | Structured. | Not chosen by K03, no reason recorded. |

**Trade-off:** A regex instead of a structured read.

**Revisit when:** `agent.yml` exposes the list as an input.

## <a id="d17"></a>D17: Issue number last in the prompt

**Chosen:** Check by `rfind` of each instruction term against the position of the number · **Where:** [`tests/ci/workflows/feature_study/test_feature_study_agent.py:186`](../../../tests/ci/workflows/feature_study/test_feature_study_agent.py#L186) · **Source:** K03

| Option | For | Against |
| --- | --- | --- |
| ✅ `rfind` of each term | The only way to assert stable-part-first without fixing K05's wording. | A term repeated after the number fails, which is intended. |
| Only require the number absent from `stable_prompt` | Simple. | Does not check the order inside the prompt. |
| Match the whole prompt text | Exact. | Pins wording. |

**Trade-off:** Strict about repeated terms.

**Revisit when:** the prompt text is stabilised.

## <a id="d18"></a>D18: Where the workflow is documented

**Chosen:** One row at the end of the workflows table, and one paragraph at the end of the Today part of `devops.md`; the run record is stated as not built yet · **Where:** [`docs/technical/delivery/ci-cd-and-stages.md:128`](../../../docs/technical/delivery/ci-cd-and-stages.md#L128) · **Source:** K06, K07

| Option | For | Against |
| --- | --- | --- |
| ✅ A row and a paragraph | Keeps the table's order and the page short. The devops page says what exists, so it does not claim T1.12's record. | Less visible than a subsection; the brief's wording about the record was not followed. |
| A row next to the agent rows, or a new subsection | Easier to find. | Reorders the table or adds structure for one item. |
| Follow the brief and describe the record as in place | Matches the brief. | The record is not built, so it would be false. |

**Trade-off:** A paragraph at the end.

**Revisit when:** the study flow grows.

## <a id="d19"></a>D19: Entry in the security test

**Chosen:** `feature-study.yml` inserted in sorted order in EXPECTED · **Where:** [`tests/ci/workflows/test_workflow_security.py:29`](../../../tests/ci/workflows/test_workflow_security.py#L29) · **Source:** K02

| Option | For | Against |
| --- | --- | --- |
| ✅ Sorted insert | Keeps the list sorted and leaves other names alone. | Other P1 tickets edit the same list, which the file lock of TKT-16 orders. |
| Append at the end | No reordering. | Breaks the sorted order. |

**Trade-off:** A shared file.

**Revisit when:** never.

## 📝 Assumptions behind the choices

- The issue title and body go through the existing `prompt` input of `agent.yml`, with no new read-only GitHub issue tool: supports [D1](#d1).
