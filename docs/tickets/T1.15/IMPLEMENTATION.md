# T1.15: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- Agents never merge or deploy, and the pull request is a draft with its evidence ([BR-F25-05](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), [BR-F25-29](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-29-a-draft-pull-request-carries-its-evidence-and-screenshots.md)).
- One checkpoint per run, resumed from where it stopped ([BR-F25-30](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), [E-F25-23](../../specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md), [UC-F25-37](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md)).
- The scripts run with the runner's plain `python3`, as `automerge.yml` runs `close_done.py`: standard library only ([PLAN.md](PLAN.md)).
- AGENT.md: one class per file, no module-level code, no `Any`, no nested function, tests without mocks. The three scripts are in the TKT-33 backlog at [`pyproject.toml:75-77`](../../../pyproject.toml#L75-L77).
- A specification gap gets the most conservative option, recorded as an assumption (TKT-8).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | Who may write a checkpoint | Comment author must equal an explicit `app-login` | Guess the login, or `performed_via_github_app` | Caller passes one more value |
| [D2](#d2) | Where the checkpoint lives | One issue comment per run | Git ref or Actions artifact | Depends on the comment API |
| [D3](#d3) | How tests run the scripts | Subprocess, real git, stand-in `gh` | Import the functions, mock subprocess | Slower, needs `jq` |
| [D4](#d4) | Failure signalling in scripts | Built-in exceptions mapped to exit codes | Custom exception classes | Overloaded built-ins |
| [D5](#d5) | Refusals | Collect every reason, then exit 1 | Fail at the first | A little more code |
| [D6](#d6) | Skipping drafts in automerge | `(.isDraft \| not)` in the jq filter | A separate step or a search qualifier | Missing key counts as not draft |
| [D7](#d7) | Body rendering | Single-pass split, checks in one fenced block | Chained replace, Markdown table | More code than `str.replace` |
| [D8](#d8) | Resume ancestry check | `merge-base --is-ancestor` on remote-tracking refs | `branch -r --contains` | Two git calls per commit |
| [D9](#d9) | Shell wiring of the actions | Unquoted script path, split inputs in bash | Quoted path, a separate step | Path with a space would break |
| [D10](#d10) | Script shape | Single class in `.github/scripts/`, listed in the backlog | Thin command over `erp_ci` | Conversion owed |

## <a id="d1"></a>D1: Who may write a checkpoint

**Chosen:** the comment author's login (`.user.login`) must equal `AGENT_APP_LOGIN`, an explicit required `app-login` input · **Where:** [`.github/scripts/run_checkpoint.py:379-410`](../../../.github/scripts/run_checkpoint.py#L379-L410) · **Source:** FIX-K07+K02, FIX-K07+K09+K02+K04, review round 3

| Option | For | Against |
| --- | --- | --- |
| ✅ Explicit `app-login`, refuse without it | Strict match, no extra call. A wrong default can no longer hide every real checkpoint. The actions stay decoupled from how the token is minted. | The caller must pass one more value, and nothing passes it yet. |
| `performed_via_github_app` non-null | No login to configure. | Admits any other App. |
| Derive the login from the `app-slug` output of `create-github-app-token` inside the actions | Nothing for the caller to pass. | Couples the actions to how the token is minted. |
| A `--author` CLI option | Visible on the command line. | Same burden as an input, plus an option to keep. |
| Keep a `github-actions[bot]` fallback | Works with no configuration. | Real App comments carry another login, so they were ignored and a second checkpoint started (the blocking finding). |

**Trade-off:** one more required input for a script that never guesses who writes checkpoints (UC-F25-37). A planted comment is ignored rather than refused, so it cannot block a run.

**Revisit when:** the caller workflow is wired (follow-up): then pass `<app-slug>[bot]` from `create-github-app-token`.

## <a id="d2"></a>D2: Where the checkpoint lives

**Chosen:** one comment per run on the ticket's issue, starting with `<!-- agent-run-checkpoint run=<run> -->`, edited in place · **Where:** [`.github/scripts/run_checkpoint.py:56`](../../../.github/scripts/run_checkpoint.py#L56) · **Source:** [PLAN.md](PLAN.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ Issue comment | Apart from every tracked file and any commit. The API can read it for T1.34. The roadmap row says the checkpoint is kept on GitHub. | Its author must be checked (D1). |
| Git ref | Lives in the repository. | Plan notes it lives in the repository, so it is a git write. |
| Actions artifact | Easy to upload. | Plan notes artifacts expire. |

**Trade-off:** the specifications settle no storage form, so this is an assumption recorded in the plan.

**Revisit when:** E-F25-23's service-held storage is built, which the specification marks "to check when building".

## <a id="d3"></a>D3: How the tests run the scripts

**Chosen:** each script runs as a subprocess, in a real temporary git repository or bare remote, against a stand-in `gh` that applies the real `jq` filter · **Where:** [`tests/ci/draft_pull_request/helpers.py`](../../../tests/ci/draft_pull_request/helpers.py), [`tests/ci/run_checkpoint/helpers.py`](../../../tests/ci/run_checkpoint/helpers.py), [`tests/ci/resume_run/helpers.py`](../../../tests/ci/resume_run/helpers.py) · **Source:** K01, K02, K03

| Option | For | Against |
| --- | --- | --- |
| ✅ Subprocess, real git, stand-in `gh` | Tests the pinned CLI contract and the exact documented calls and filter. Collects before the script exists. Mock-free, as AGENT.md asks. | Slower per test, needs `jq`, gives less precise failure messages. |
| Import the functions | Precise failures. | Tests would fail at collection before the scripts exist. |
| Mock `subprocess` in process | Fast. | Forbidden by AGENT.md. |
| Hard-code the list call's output | Simple. | Does not test the filter. |

**Trade-off:** speed and `jq` on the machine for tests that pin the contract. Related choices in the same files: sentinels `verified` and `HEAD` resolved at run time so worlds are built before the checkout exists; scenarios run through `run_scenario` with `match`, which avoids module-level data; a plain dict of shas because a second class would break the one-class rule; local worker branches deleted after push, so the script must use remote-tracking refs; and a "no git write" proof comparing status, HEAD, refs, reflog and object count rather than a `git` shim.

**Revisit when:** the harness converts these scripts to `erp_ci` classes (D10), which can then be tested by import.

## <a id="d4"></a>D4: Failure signalling in the scripts

**Chosen:** `ValueError` for a refusal or a broken checkpoint, `RuntimeError` for an unreadable one, mapped to exit codes in `main` and `run` · **Where:** [`.github/scripts/run_checkpoint.py:565`](../../../.github/scripts/run_checkpoint.py#L565), [`.github/scripts/resume_run.py:182-213`](../../../.github/scripts/resume_run.py#L182-L213) · **Source:** K07, K08

| Option | For | Against |
| --- | --- | --- |
| ✅ Built-in exceptions | One class per file, no models layer needed, runs standalone. Exit 3 stays distinct from the refusal code 1. | Built-ins are overloaded. |
| Custom exception classes | Precise names. | An `SE` exception file per class, outside the brief. |
| Return code tuples from every helper | No exceptions. | Carries codes through every helper. |

**Trade-off:** clarity of names for a script with no models layer.

**Revisit when:** the scripts become `erp_ci` classes, where exceptions have a home.

## <a id="d5"></a>D5: Refusals

**Chosen:** collect every reason, print them all, exit 1 · **Where:** [`.github/scripts/draft_pull_request.py:513-543`](../../../.github/scripts/draft_pull_request.py#L513-L543), [`.github/scripts/resume_run.py:182-213`](../../../.github/scripts/resume_run.py#L182-L213) · **Source:** K06, K08

| Option | For | Against |
| --- | --- | --- |
| ✅ Collect all | One run shows everything to fix. UC-F25-37 flows 4e and 4f ask to name each missing commit. In the draft script, `gh` is not called when a local check failed. | Slightly more code. |
| Fail at the first | Simpler. | Several runs to find every problem. |

**Trade-off:** more code for a complete message. **Revisit when:** a check becomes costly enough to want an early stop.

## <a id="d6"></a>D6: Skipping drafts in automerge

**Chosen:** `(.isDraft | not)` in the existing jq `select`, with `isDraft` added to `--json` · **Where:** [`.github/workflows/automerge.yml:52-53`](../../../.github/workflows/automerge.yml#L52-L53) · **Source:** K10, K05

| Option | For | Against |
| --- | --- | --- |
| ✅ jq filter | Keeps the single query, and counts a pull request without the `isDraft` key as not a draft, as the older test scenarios need. | A missing key is read as non-draft. |
| Separate shell step | Explicit. | A second step for one condition. |
| `gh pr list --search '-is:draft'` | Server side. | Depends on the stand-in `gh`. |

**Trade-off:** the test sets `isDraft` only for a draft scenario, so existing scenarios are unchanged ([`tests/ci/release/helpers.py:93`](../../../tests/ci/release/helpers.py#L93)), and a test reads the `--json` fields ([`tests/ci/release/test_automerge.py:136`](../../../tests/ci/release/test_automerge.py#L136)). **Revisit when:** GitHub always returns `isDraft`.

## <a id="d7"></a>D7: Rendering the body

**Chosen:** single-pass substitution with `re.split`, and the checks in one fenced code block, fence longer than any backtick run · **Where:** [`.github/scripts/draft_pull_request.py:274-336`](../../../.github/scripts/draft_pull_request.py#L274-L336) · **Source:** K06

| Option | For | Against |
| --- | --- | --- |
| ✅ `re.split`, fenced block | A value holding double braces is never substituted again. No lambda or nested function. Commands stay verbatim. | More code than `str.replace`. |
| `re.sub` with a lambda | Short. | A lambda is a nested function. |
| Chained `str.replace` | Shortest. | Values holding braces get re-substituted. |
| Markdown table, bullet list | Readable. | A table alters the pipes and backticks of commands. |

**Trade-off:** a few lines for verbatim evidence. **Revisit when:** maintainers reorder the template and need richer layout (BR-F25-29, configurable).

## <a id="d8"></a>D8: Resume ancestry check

**Chosen:** `rev-parse --verify`, then `merge-base --is-ancestor` against `refs/remotes/<remote>/<branch>`, with the stage taken from a `STAGES` dict · **Where:** [`.github/scripts/resume_run.py:54`](../../../.github/scripts/resume_run.py#L54), [`.github/scripts/resume_run.py:113-138`](../../../.github/scripts/resume_run.py#L113-L138) · **Source:** K08

| Option | For | Against |
| --- | --- | --- |
| ✅ `merge-base --is-ancestor` | Read-only and exact. A deleted and a rewritten branch give the same message, as the spec asks. | Two git calls per commit. |
| `git branch -r --contains` | One call. | Not chosen: the worker gave no further reason. Open point. |
| `git cat-file -e` plus a log walk | Exact. | More code. |

For the stage map, a `ClassVar` dict beat `match/case` and a YAML catalogue, because the script runs alone with the standard library. **Trade-off:** one extra call per commit. **Revisit when:** a run has so many worker branches that the calls matter.

## <a id="d9"></a>D9: Shell wiring of the actions and the workflow

**Chosen:** the script path is unquoted (`python3 $GITHUB_ACTION_PATH/../../scripts/...`), screenshots are split in a bash loop, the draft script's stdout goes straight to `$GITHUB_OUTPUT`, and `run-resume` renames `_` to `-` while copying outputs · **Where:** [`.github/actions/run-checkpoint/action.yml:70`](../../../.github/actions/run-checkpoint/action.yml#L70), [`.github/workflows/agent-draft-pull-request.yml:99-112`](../../../.github/workflows/agent-draft-pull-request.yml#L99-L112), [`.github/actions/run-resume/action.yml:56-58`](../../../.github/actions/run-resume/action.yml#L56-L58) · **Source:** K09, K04

| Option | For | Against |
| --- | --- | --- |
| ✅ Unquoted path | The K04 tests look for the literal `run_checkpoint.py mark`, which a closing quote breaks. Runner paths hold no spaces. | Breaks if a path ever holds a space. |
| Quote the path | Safer. | Breaks those tests. |
| Whole screenshots input as one argument | Simple. | The script takes one `--screenshot` per path. |
| Rename keys in `resume_run.py` | No loop. | Out of scope for K09. |

**Trade-off:** the unquoted path is accepted for the tests' literal match. **Revisit when:** the tests stop matching on literal text. The static tests (one class per file, step order by index, not by position) tolerate extra steps but do not run the scripts, which D3 covers.

## <a id="d10"></a>D10: Script shape

**Chosen:** one class per script in `.github/scripts/`, constants moved into the class as `ClassVar`, and the three files listed in the backlog · **Where:** [`pyproject.toml:75-77`](../../../pyproject.toml#L75-L77), [`.github/scripts/run_checkpoint.py:43`](../../../.github/scripts/run_checkpoint.py#L43) · **Source:** K07, read from the diff

| Option | For | Against |
| --- | --- | --- |
| ✅ Single class, backlog line | Smallest change that removes the module-level assignments the convention scan flags. No change in behaviour. | Not yet the `erp_ci` shape of TKT-33. |
| Class in `erp_ci` with a thin command file | The TKT-33 shape. | Needs files outside the brief. |

**Trade-off:** a wordier annotation (`Dict[str, object]`) and a conversion owed. **Revisit when:** the harness change that converts the backlog (follow-up).

## 📝 Assumptions behind the choices

- The App login is passed as an explicit `app-login` input rather than worked out inside the script: supports [D1](#d1).
