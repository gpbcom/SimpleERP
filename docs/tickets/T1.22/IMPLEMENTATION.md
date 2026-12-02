# T1.22: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- A reproducing test is committed and seen failing before the fix, and the same test must pass after it (acceptance criteria 1 to 3 of [TICKET.md](TICKET.md), [BR-F25-08](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md)).
- No agent merges, readies or labels a pull request, and the PRODUCT ticket keeps `needs-maintainer-approval` ([BR-F25-05](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), [BR-F25-07](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md), [D441](../../specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md)).
- The agents live in the CI under limited access ([D435](../../specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md), [D437](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md)).
- Harness code follows [`AGENT.md`](../../../AGENT.md): one class per file, no module code, standard library only, commands that only run a command class (TKT-33), and temporary files removed (TKT-27).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | Shape of the workflow | One job per step, artifacts between them | One job running red, fix and green | More jobs and artifact transfers |
| [D2](#d2) | App token in job `red` | Minted after the agent-written tests run, no checkout token | Keep the token at checkout | Token and untrusted code still share a runner |
| [D3](#d3) | Agents' git rights | `extra_allowed_tools` on both agent jobs | Widen `agent.yml`'s default tools | Two copies of the tool list |
| [D4](#d4) | Verdicts and git code | Three classes: `FixTestFirst`, `FixGit`, `FixReporter` | One large class | More files |
| [D5](#d5) | Test run | Runner on the test files only, no shell | Whole suite, or `shell=True` | The runner must accept file paths |
| [D6](#d6) | Exit code 2 | The command catches its own error | Let `SECiError` give exit 1 | Each command catches its base |
| [D7](#d7) | Record format | Standard-library holders, base only for red and red commit only for green | Pydantic, or fixed keys with nulls | `object` typing at the JSON edge |
| [D8](#d8) | Branch existence check | `gh.run` on the ref and read the return code | `gh.output`, which raises on 404 | Reads the return code by hand |
| [D9](#d9) | Pull request and issue bodies | `mkstemp` file with `--body-file`, removed in `finally` | `--body`, or stdin | A temporary file to manage |
| [D10](#d10) | Branch slug | Regex, 40 characters, `fix` fallback | Cut by word, or Unicode normalisation | Accents are dropped |
| [D11](#d11) | PRODUCT ticket without parent | `None` returned, the command exits 2 | Raise an SE exception | A bare return value as signal |
| [D12](#d12) | Comment when not red | `always()` steps in `red` | Fail the job, or a separate job | See follow-ups on the runner |
| [D13](#d13) | Tests of the scripts | Child process, real git repositories, stand-in `gh` | Import the classes, or mock | Slower tests |
| [D14](#d14) | Workflow tests | One test per write scope, discovery of the reusable workflow | Per-job asserts, or a hard-coded file | Fails if a second reusable agent workflow appears |

## <a id="d1"></a>D1: Shape of the workflow

**Chosen:** a job per step ([`.github/workflows/agent-fix.yml:1`](../../../.github/workflows/agent-fix.yml#L1)), `red-run` passed to `green` and `pull-request`, `green-run` to `pull-request` · **Source:** K08

| Option | For | Against |
| --- | --- | --- |
| ✅ One job per step | Each write scope has one holder, which the tests assert ([`test_a_write_scope_is_held_by_its_jobs_only`](../../../tests/ci/workflows/agent_fix/test_agent_fix_workflow.py#L185)); the agent jobs stay in the reusable `agent.yml` | More jobs and artifact transfers |
| One job for red, fix and green | Fewer transfers | The agent steps must be reusable-workflow jobs, and one job would hold every scope |

**Trade-off:** slower and more verbose, for a write scope that is easy to audit.

**Revisit when:** `agent.yml` becomes steps instead of a reusable workflow.

## <a id="d2"></a>D2: App token in job `red`

**Chosen:** the token is minted after the test run and only when the verdict is not red; the checkout keeps no credentials · **Where:** [`.github/workflows/agent-fix.yml:117-125`](../../../.github/workflows/agent-fix.yml#L117-L125) · **Source:** the fix of K08 and K04, from the review

| Option | For | Against |
| --- | --- | --- |
| ✅ Mint in the job after the run | Agent-written tests never see a token; the comment step is unchanged | Same runner as the untrusted tests |
| Checkout with the token | Simpler | Agent-written test code could read the token |
| A separate job | No shared runner | Needs outputs and artifacts for the verdict |

**Trade-off:** the review accepted the shared runner and recorded a follow-up.

**Revisit when:** the runner set is not ephemeral (one job per runner): then move the comment to its own job.

## <a id="d3"></a>D3: Agents' git rights

**Chosen:** `extra_allowed_tools` with git status, diff, add, commit and push, in [`.github/workflows/agent-fix.yml:75`](../../../.github/workflows/agent-fix.yml#L75) and [`:153`](../../../.github/workflows/agent-fix.yml#L153) · **Source:** the review fix

| Option | For | Against |
| --- | --- | --- |
| ✅ Per-caller grant | `agent.yml` stays minimal, as `revisions.yml` and `spec-checks.yml` do | Listed twice here |
| Widen `agent.yml`'s default tools | One list | Every caller would gain git write rights |

**Trade-off:** a repeated string, guarded by [`test_the_agent_jobs_may_commit_and_push_on_the_fix_branch`](../../../tests/ci/workflows/agent_fix/test_agent_fix_workflow.py#L99).

**Revisit when:** most callers need the same rights.

## <a id="d4"></a>D4: Classes of the red and green check

**Chosen:** [`FixTestFirst`](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/fix_test_first.py#L17) for verdicts, [`FixGit`](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/fix_git.py#L13) for git, [`FixReporter`](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/fix_reporter.py#L15) for record, output and summary · **Source:** K05

| Option | For | Against |
| --- | --- | --- |
| ✅ Three classes | One class per file and at most five files per folder ([`AGENT.md`](../../../AGENT.md)); the logic returns values only | More files |
| One large class | One file | Breaks the file-shape rules |

**Trade-off:** more files for rules the tests enforce.

**Revisit when:** a second check needs the same git reads (share `FixGit`).

## <a id="d5"></a>D5: How the tests are run

**Chosen:** `shlex.split` of the runner plus the test files, no shell, stderr merged, last 200 lines kept · **Where:** [`fix_test_first.py:102`](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/fix_test_first.py#L102) · **Source:** K05

| Option | For | Against |
| --- | --- | --- |
| ✅ Test files only | The same files in red and green prove the reproduction exactly | The runner must take paths as last arguments |
| Whole suite | Catches regressions | Far longer, and a failure elsewhere hides the reproduction |
| `shell=True` | Free-form runner | Injection risk with paths from an agent's commit |

**Trade-off:** no regression run here; it is left to the pull request's CI.

**Revisit when:** a runner that cannot take file paths is used.

## <a id="d6"></a>D6: Exit code 2 for usage and refusals

**Chosen:** `SEFixTestFirstError` caught in [`fix_test_first_command.py:107`](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/commands/fix_test_first_command.py#L107); `SEFixRecordsRefused` caught in [`fix_pull_request_command.py:87`](../../../.github/scripts/erp_ci/agent_fix/fix_pull_request/commands/fix_pull_request_command.py#L87) · **Source:** K05, K06

| Option | For | Against |
| --- | --- | --- |
| ✅ The command catches its own error | The tests fix exit code 2; the logic classes carry no exit codes or `print` | Each command has a catch |
| Let `SECiError` reach `CiCommand.main` | No catch | It gives exit 1 |
| Return codes from the logic | No exception | Logic classes would know the process contract |

**Trade-off:** a catch per command.

**Revisit when:** `CiCommand` supports per-exception exit codes.

## <a id="d7"></a>D7: Record format

**Chosen:** one frozen dataclass, `FixRecord` of `fix_test_first` ([`fix_record.py`](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/models/fix_record.py)), written by `fix_test_first` and read back by `fix_pull_request` through `FixRecord.from_dict` ([`fix_pull_request.py`](../../../.github/scripts/erp_ci/agent_fix/fix_pull_request/fix_pull_request.py)), as `Dict[str, object]` at the JSON boundary · **Source:** K05, K06, the person at code review

| Option | For | Against |
| --- | --- | --- |
| ✅ One standard-library holder for both scripts | Harness code allows no Pydantic; one definition of the document, so the writer and the reader cannot drift | `fix_pull_request` imports a model of `fix_test_first` |
| Two holders, one per script | Each script owns its model | Two classes and two parsers for one document (the reviewer's follow-up, removed at code review) |
| Pydantic model | Validation | Not allowed in harness code |

**Trade-off:** `fix_pull_request` depends on the model of `fix_test_first`; a missing `exit_code` reads as `None` and the record is then refused as not red or not green.

**Revisit when:** a third script reads the record, which would move the holder to `erp_ci/agent_fix/models/`.

## <a id="d8"></a>D8: Branch existence check

**Chosen:** `gh.run` on the git/ref API and read the return code ([`_ref_sha`](../../../.github/scripts/erp_ci/agent_fix/fix_pull_request/fix_pull_request.py#L81)) · **Source:** K06

| Option | For | Against |
| --- | --- | --- |
| ✅ `gh.run` | A missing branch is a normal case and needs no caught exception | Return code read by hand |
| `gh.output` | Simpler | Raises on a 404 |
| `gh api` with `git ls-remote` | None given | Not chosen by the worker (reason not recorded) |

**Trade-off:** a little more code for a clear normal path.

**Revisit when:** `GhClient` gets an "exists" helper.

## <a id="d9"></a>D9: Bodies in temporary files

**Chosen:** `tempfile.mkstemp` removed in `finally`, passed with `--body-file`, in [`_with_body_file`](../../../.github/scripts/erp_ci/agent_fix/fix_pull_request/fix_pull_request.py#L172) and [`_with_body`](../../../.github/scripts/erp_ci/agent_fix/product_ticket/product_ticket.py#L147) · **Source:** K06, K07

| Option | For | Against |
| --- | --- | --- |
| ✅ `--body-file` | A long body with paths and commands avoids argument limits; the tests read the argument; `finally` removes it on failure (TKT-27) | A file to manage |
| `--body` | No file | Argument limits |
| stdin, or `TemporaryDirectory` | None recorded beyond the tests reading `--body-file` | Tests need a file |

**Trade-off:** a file, cleaned in all paths.

**Revisit when:** `GhClient` can pipe a body.

## <a id="d10"></a>D10: Branch slug

**Chosen:** regex on the lower-cased title, cut at 40 characters, hyphens trimmed, `fix` as fallback ([`_slug`](../../../.github/scripts/erp_ci/agent_fix/fix_pull_request/fix_pull_request.py#L69)) · **Source:** K06

| Option | For | Against |
| --- | --- | --- |
| ✅ Regex and cut | Simple; matches the test cases | Accented letters are dropped |
| Cut by word | Nicer names | Not chosen by the worker (reason not recorded) |
| Unicode normalisation | Keeps accented letters as base letters | More code; the conservative choice was to drop them |

**Trade-off:** less readable branch names for some titles.

**Revisit when:** titles in other languages produce only the fallback `fix`.

## <a id="d11"></a>D11: PRODUCT ticket with no parent feature

**Chosen:** [`ProductTicket.create`](../../../.github/scripts/erp_ci/agent_fix/product_ticket/product_ticket.py#L208) returns `None`, the command exits 2 · **Source:** K07

| Option | For | Against |
| --- | --- | --- |
| ✅ `None` | `ProductTicket` knows no exit code | A value as signal |
| An SE exception | Typed | `SECiError` gives only exit 1, tests require 2 |

**Trade-off:** simple, but a gh failure also has no message specific to this task (K07 reuses `GhClient` and `SEGhCallFailed`).

**Revisit when:** a second reason for refusal appears.

## <a id="d12"></a>D12: The "no fix proposed" comment

**Chosen:** `always()` steps in `red` for the comment and the upload ([`.github/workflows/agent-fix.yml:126-140`](../../../.github/workflows/agent-fix.yml#L126-L140)), with `if-no-files-found: ignore` · **Source:** K08

| Option | For | Against |
| --- | --- | --- |
| ✅ `always()` steps | A non-red verdict still gets its comment; an early failure does not hide the original error | Same runner (D2) |
| Let `red` fail on a non-red verdict | Simple | No comment, and `fix` is already gated on the verdict |
| A separate comment job | Isolated token | A new token and write holder |

**Trade-off:** accepted, with a follow-up to move it.

**Revisit when:** see D2.

## <a id="d13"></a>D13: How the scripts are tested

**Chosen:** child processes against real git repositories in `tmp_path` ([`helpers.py:70`](../../../tests/ci/fix_test_first/helpers.py#L70)) and a stand-in `gh` script that logs each call and its `--body-file` at call time ([`fix_pull_request/helpers.py:21`](../../../tests/ci/fix_pull_request/helpers.py#L21), [`product_ticket/helpers.py:24`](../../../tests/ci/product_ticket/helpers.py#L24)); `GITHUB_*` variables dropped ([`helpers.py:76`](../../../tests/ci/fix_test_first/helpers.py#L76)); results as plain tuples ([`fix_pull_request/helpers.py:62`](../../../tests/ci/fix_pull_request/helpers.py#L62), [`product_ticket/helpers.py:73`](../../../tests/ci/product_ticket/helpers.py#L73)) · **Source:** K01, K02, K03

| Option | For | Against |
| --- | --- | --- |
| ✅ Child process, real git, stand-in `gh` | Tests the true command contract; [`AGENT.md`](../../../AGENT.md) prefers real things to mocks; the body is captured before the script deletes it | Slower |
| Import the class | Faster | The tests are written first, before the code exists |
| Mock git or subprocess | Fast | `unittest.mock` is not used |
| Result class | More readable | Needs its own file and the briefs allowed two or three |

**Trade-off:** slower and less readable helper results.

**Revisit when:** the suite time is a problem.

## <a id="d14"></a>D14: How the workflow is tested

**Chosen:** discover the reusable workflow by `workflow_call` plus the Claude action, as `test_bug_workflow` does; parametrise the forbidden commands; one test per write scope; an index loop for `needs` ([`test_agent_fix_workflow.py:86`](../../../tests/ci/workflows/agent_fix/test_agent_fix_workflow.py#L86)) · **Source:** K04

| Option | For | Against |
| --- | --- | --- |
| ✅ Discovery, parametrised, per scope | Survives a rename; a failure names the job and command; a scope on the wrong job fails in one assert | Fails if a second reusable agent workflow appears |
| Hard-code `agent.yml` | Simple | Breaks on a rename |
| `zip` or `itertools.pairwise` for `needs` | Shorter | ruff B905 and RUF007 refuse `zip`; `pairwise` named but not chosen |

**Trade-off:** a loop slightly longer than `zip`.

**Revisit when:** a second reusable agent workflow exists.

## 📝 Assumptions behind the choices

None.
