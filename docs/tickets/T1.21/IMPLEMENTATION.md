# T1.21: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- The reproduction job reads only the masked copy and writes nothing to it; a company holding health data is handed to a person (acceptance criteria 3 and 4 of [TICKET.md](TICKET.md), BR-F25-04, BR-F25-13).
- The issue text is untrusted data: it must never be read as an instruction (the shape of [`.github/prompts/bugs/reproduce.md:32-39`](../../../.github/prompts/bugs/reproduce.md#L32-L39)).
- The agent jobs go through the reusable [`.github/workflows/agent.yml`](../../../.github/workflows/agent.yml) of T1.04, and the server of T1.20 is not changed by this ticket (PLAN.md assumptions).
- Harness Python follows AGENT.md: classes in `erp_ci`, thin command files, one class per file ([`.github/scripts/bugs/bug_comment.py`](../../../.github/scripts/bugs/bug_comment.py)).
- A bug that does not reproduce, or whose cause is unknown, tells a person (acceptance criteria 5 and 7).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | Where the company of the run comes from | Repository variable `MASKED_COPY_COMPANY`, filled by `prepare` | A secret next to `MASKED_COPY_RUN` | A fixed setting, not resolved per issue |
| [D2](#d2) | The status of a found cause | `found` only, the schema value | Accept `found` and `located` | One value, no tolerance |
| [D3](#d3) | How the two scripts are tested together | Full-flow test reusing the record helpers | Copy the checkout builder into `bug_comment` helpers | A test folder depends on another's helpers |
| [D4](#d4) | How the company wiring is tested | One prompt test and one workflow test | Only one of them | Two extra tests |
| [D5](#d5) | How the agents' answers reach the scripts | `--json-schema` structured output through `agent.yml` | The free text result of the agent | `agent.yml` gains inputs |
| [D6](#d6) | Where the request enters the prompts | Through `env`, filled in Python, fenced last | Interpolating the issue text in the script | A small embedded script in the workflow |
| [D7](#d7) | Where prompts, schemas and MCP config live | `.github/prompts/bugs/` | `.github/agents/bugs/` | A plan change |

## <a id="d1"></a>D1: Where the company of the run comes from

**Chosen:** a repository variable read in `prepare` · **Where:** [`.github/workflows/bug.yml:31`](../../../.github/workflows/bug.yml#L31) and [`.github/prompts/bugs/reproduce.md:12-13`](../../../.github/prompts/bugs/reproduce.md#L12-L13) · **Source:** task FIX-K08+K10+K01+K02+K09+K07

| Option | For | Against |
| --- | --- | --- |
| ✅ Variable `vars.MASKED_COPY_COMPANY` | GitHub drops a job output that contains a secret, and `prepare` passes its prompts on as outputs, so a secret would never reach `reproduce`. A company id is not a credential. | A fixed setting, not resolved per issue |
| Secret `MASKED_COPY_COMPANY` next to `MASKED_COPY_RUN` | Same place as the run | The value would be dropped from the output, so the agent would never be told it |
| Resolve the company per issue in the MCP server | Would follow the reporting customer | Changes T1.20's server, outside this task |

**Trade-off:** the run and company are bound to the seeded laptop company until hosted companies exist. T1.20's `CopyReadService` still refuses any other `company_id`, so isolation (BR-F25-04) is held by the server, not the prompt.

**Revisit when:** hosted companies exist and the server can resolve a company per issue.

## <a id="d2"></a>D2: The status of a found cause

**Chosen:** `status == "found"` · **Where:** [`.github/scripts/erp_ci/bugs/bug_comment/bug_comment.py:139`](../../../.github/scripts/erp_ci/bugs/bug_comment/bug_comment.py#L139) · **Source:** task FIX-K04+K06

| Option | For | Against |
| --- | --- | --- |
| ✅ `found` only | The one value of [`.github/prompts/bugs/cause.schema.json`](../../../.github/prompts/bugs/cause.schema.json) and of the record | A different value is posted as unknown |
| Accept `found` and `located` | Tolerant of both | Keeping `located` would hide the mismatch that made every found cause post as unknown |

**Trade-off:** no tolerance, in exchange for one vocabulary across schema, record and comment.

**Revisit when:** the schema's status values change.

## <a id="d3"></a>D3: How the two scripts are tested together

**Chosen:** a full-flow test that runs the record script then the comment script · **Where:** [`tests/ci/bug_comment/test_bug_comment.py:38`](../../../tests/ci/bug_comment/test_bug_comment.py#L38) · **Source:** task FIX-K04+K06

| Option | For | Against |
| --- | --- | --- |
| ✅ Reuse `run_record`, `a_cause` and `a_reproduction` of [`tests/ci/bug_reproduction/helpers.py`](../../../tests/ci/bug_reproduction/helpers.py) | The real record script's helpers, no duplicate fixtures | One test folder depends on another's helpers, and two `COMMIT` constants must stay equal (review follow-up) |
| Copy the checkout builder into [`tests/ci/bug_comment/helpers.py`](../../../tests/ci/bug_comment/helpers.py) | Folders independent | Duplicate fixtures that can drift |

**Trade-off:** coupling between two test folders, to stop the scripts drifting apart unnoticed.

**Revisit when:** a shared `tests/ci/bugs/` folder is made (follow-up).

## <a id="d4"></a>D4: How the company wiring is tested

**Chosen:** one prompt test and one workflow test · **Where:** [`tests/ci/workflows/bugs/test_bug_agents.py:119`](../../../tests/ci/workflows/bugs/test_bug_agents.py#L119) and [`tests/ci/workflows/bugs/test_bug_workflow.py:224`](../../../tests/ci/workflows/bugs/test_bug_workflow.py#L224) · **Source:** task FIX-K08+K10+K01+K02+K09+K07

| Option | For | Against |
| --- | --- | --- |
| ✅ Both tests | The prompt names the company before the request fence, and `prepare` fills it from `vars` through `env` | Two extra tests |
| Test only the workflow | One test | The prompt text could drop the company unnoticed |
| Test only the prompt | One test | The wiring could break unnoticed |

**Trade-off:** two tests for two places that must agree.

**Revisit when:** the company is resolved per issue, which changes both.

## <a id="d5"></a>D5: How the agents' answers reach the scripts

**Chosen:** the result schema is passed to the agent and its structured output is the job result · **Where:** [`.github/workflows/agent.yml:163-176`](../../../.github/workflows/agent.yml#L163-L176) and [`.github/workflows/agent.yml:214-229`](../../../.github/workflows/agent.yml#L214-L229) · **Source:** read from the diff

| Option | For | Against |
| --- | --- | --- |
| ✅ Structured output by schema | The record script gets JSON that has a defined shape ([`.github/prompts/bugs/reproduction.schema.json`](../../../.github/prompts/bugs/reproduction.schema.json)) | Changes the shared `agent.yml`, with new optional inputs |
| Free text result | No change to `agent.yml` | The record script would parse prose |

**Trade-off:** the reusable workflow grows two inputs and three optional secrets, used by this job only. The reason for rejecting free text is not recorded by a worker (open point).

**Revisit when:** another job needs a different result handling.

## <a id="d6"></a>D6: Where the request enters the prompts

**Chosen:** issue number, title and body go through `env` and are filled by a small Python script, in a fenced block last · **Where:** [`.github/workflows/bug.yml:25-49`](../../../.github/workflows/bug.yml#L25-L49) · **Source:** read from the diff

| Option | For | Against |
| --- | --- | --- |
| ✅ `env` then Python | A test forbids interpolating issue text into a `run` (`test_no_run_interpolates_the_issue_text...` in [`tests/ci/workflows/bugs/test_bug_workflow.py:211`](../../../tests/ci/workflows/bugs/test_bug_workflow.py#L211)) | An embedded script |
| The issue body as a workflow expression written inside `run` | Shorter | Script injection from a customer's text, which the test above refuses |

**Trade-off:** more code in the workflow, for an untrusted body that is never code.

**Revisit when:** the prompts are built by a script in `.github/scripts/`.

## <a id="d7"></a>D7: Where prompts, schemas and MCP config live

**Chosen:** `.github/prompts/bugs/` · **Where:** [`.github/prompts/bugs/`](../../../.github/prompts/bugs/reproduce.md) · **Source:** PLAN.md task K10

| Option | For | Against |
| --- | --- | --- |
| ✅ `.github/prompts/bugs/` | Beside the other prompts such as `triage.md` ([`.github/prompts/triage.md`](../../../.github/prompts/triage.md)) | A plan change the person asked for |
| `.github/agents/bugs/` | The first plan | Replaced by the person's request |

**Trade-off:** the plan moved after approval, so the tests and the design pages were updated too.

**Revisit when:** T1.04 sets another convention.

## 📝 Assumptions behind the choices

- Interim: the run and the company are fixed settings bound to the seeded laptop company, not resolved per issue: supports [D1](#d1). PLAN.md line 42 still says T1.20's server resolves the company, so the person approves correcting it or rewords the PROGRESS row (follow-up, owner K10).
