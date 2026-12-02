# T1.21: Bug reproduction and root cause: plan

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [E-F25-07](../../specs/02-functional/f25-devops-agents/data/e-f25-07-reproduction.md)
- [UC-F25-09](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-09-find-the-cause-in-the-code.md)
- [🔀 FL-F25-03 Bugs](../../specs/02-functional/f25-devops-agents/flows/fl-f25-03-bugs.md)
- [📝 UC-F25-08 Reproduce a bug on the managed SimpleERP](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md)
- [📏 BR-F25-04 Read-only on production](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md)
- [📏 BR-F25-13 Health data out of the agents' reach](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md)
- [📏 BR-F25-01 Agents follow the country pack](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md)
- [📏 BR-F25-06 Specs and code studied first](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-06-specs-and-code-studied-first.md)
- [📜 D442 The DevOps agents' runners in an isolated cluster](../../specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md)
- [📜 D437 DevOps agents live in the CI](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md)
- [📌 REQ-T09-07 Read-only namespace access](../../specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md)
- [🏗️ DevOps](../../technical/operations/devops.md)
- [🏗️ Repository layout](../../technical/architecture/repository-layout.md)
- [S-F25-08 Reproduce](../../specs/02-functional/f25-devops-agents/screens/03-bugs/s-f25-08-reproduce.md)
- [S-F25-09 Root cause](../../specs/02-functional/f25-devops-agents/screens/03-bugs/s-f25-09-root-cause.md)
<!-- /ticket:specs -->

## Summary

T1.21 adds the bug job. It is a GitHub Actions workflow, `.github/workflows/bug.yml`, started when an issue gets the USER-REPORTED-BUG label. It has four jobs: `prepare`, `reproduce`, `root-cause` and `report`. The two agent jobs call the reusable agent workflow of T1.04. `reproduce` reads only the masked copy, through T1.20's read-only MCP server. `root-cause` reads only the code and the specs, and gets no MCP config. The agents' prompts, the JSON schemas of their results and the MCP config sit in `.github/agents/bugs/`. Two deterministic scripts in `.github/scripts/bugs/` handle the rest. `reproduction_record.py` builds and checks the E-F25-07 record: steps and evidence when reproduced, and every cause location and cited spec must exist in the checkout. `bug_comment.py` posts one issue comment for each outcome: reproduced with its cause, cause unknown (the maintainer is told), not reproduced (the maintainer and the hosting engineer are asked for more information), or health data excluded (the request goes to a person).

The graph has 9 tasks in 3 waves. Wave 1 is four test-writer tasks: the workflow wiring, the agent configuration, the record script and the comment script. Wave 2 is the two scripts, the agent configuration and the design-page update. Wave 3 is the workflow, which depends on all of them. No task changes `docs/specs/`. No README task is needed: `.github/` is left out of TKT-29 and `tests/ci/` has no README. There is no Playwright task, since the ticket builds no screen (S-F25-08 and S-F25-09 belong to T1.32).

## Assumptions

- The workflow is built in `.github/` only, on the isolated runners of T1.04 and the masked copy of T1.20, its two prerequisites in the ticket graph; the roadmap names no other area.
- How the maintainer and the hosting engineer are told of a bug that does not reproduce is not settled: the most conservative option, a comment on the USER issue, is taken.
- Where the E-F25-07 reproduction record is kept while the closed service of the private repository does not exist is not settled: the workflow keeps it with the run's results and the issue comment.
- Until hosted companies exist, the tests run on a seeded company of the laptop profile, as T1.20 says.
- T1.04 (the reusable agent workflow) and T1.20 (the masked copy and its MCP server) are merged before this ticket runs, as the start rule requires. Their file names and interfaces are not settled yet, so the tests find T1.04's reusable workflow as the one `workflow_call` workflow running `anthropics/claude-code-action`, and read its real inputs. If it lacks an input the bug job needs (an MCP config, the allowed tools, a structured result), K08 reports it blocked rather than change another ticket's file.
- The new files go in sub-folders: `.github/scripts/bugs/` (the two command files, whose classes are in `.github/scripts/erp_ci/bugs/`, TKT-33) and `tests/ci/workflows/bugs/`. `.github/scripts/` already holds five Python files and `tests/ci/workflows/` five, so this keeps the five-file rule of AGENT.md.
- The prompts, result schemas and MCP config of the job live in `.github/agents/bugs/`, because no specification names a folder for them. If T1.04 sets a convention for job prompts, these paths should be revisited when the plan is approved.
- The address and credential of T1.20's MCP server reach the job through environment variables referenced in `masked-copy.mcp.json`, never written in the file. The job names the request only by its issue number, and T1.20's server resolves the reporting customer's company and refuses any other (BR-F25-04).
- Masking of logs and data (AC 2) and the country-pack handling of personal data (AC 8) are done by T1.20's server. The bug job's part is that the copy is reached only through that server, and that the prompts forbid copying personal data or secrets into the record.
- The workflow starts no refresh of the copy. T1.20's server prepares the copy for the run, and when it refuses the copy because the company holds health data, the agent answers `excluded_health_data` and the comment hands the request to a person (BR-F25-13).
- The reproduction record (E-F25-07) is kept as the run's artifact and in the issue comment, as TICKET.md assumes. The artifact keeps GitHub's default retention, since no retention period is settled for it here.
- The maintainer and the hosting engineer are told by a comment on the USER issue, as TICKET.md assumes. The comment addresses them by role and mentions no GitHub handle or team, since none is specified.
- An agent result that the record script refuses (for example, reproduced with no steps) fails the report job visibly and posts nothing. The script does not guess a different outcome.
- A reproduced bug with no root-cause result is recorded as cause `unknown`, so the maintainer is told (UC-F25-09 2e).
- `bug.yml` is added to the `EXPECTED` list of `tests/ci/workflows/test_workflow_security.py`, so this ticket shares that file with the other P1 `.github` tickets. The start rule's area and file locks order them.
- No README task is planned: TKT-29 leaves out the README of `.github/`, and `tests/ci/` has none. No Playwright task is planned: TICKET.md lists no screen, and S-F25-08 and S-F25-09 belong to T1.32.

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04) | 4 of 4 |
| 2 | [K05](#k05), [K06](#k06), [K07](#k07), [K09](#k09) | 4 of 4 |
| 3 | [K08](#k08) | 1 of 1 |
| 4 | [K10](#k10) | 1 of 1 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests of the bug workflow's triggers, jobs, permissions and tools | 🧪 test-writer | none | [K09](#k09), [K08](#k08), [K10](#k10) |
| 1 | [K02](#k02) Tests of the bug agents' prompts, result schemas and MCP config | 🧪 test-writer | none | [K07](#k07), [K09](#k09), [K08](#k08), [K10](#k10) |
| 1 | [K03](#k03) Tests of the E-F25-07 reproduction record script | 🧪 test-writer | none | [K05](#k05) |
| 1 | [K04](#k04) Tests of the bug comment script for each outcome | 🧪 test-writer | none | [K06](#k06) |
| 2 | [K05](#k05) The reproduction record script (E-F25-07) | 🐍 implementer | [K03](#k03) | [K08](#k08) |
| 2 | [K06](#k06) The bug comment script for the maintainer and the hosting engineer | 🐍 implementer | [K04](#k04) | [K08](#k08) |
| 2 | [K07](#k07) The bug agents' prompts, result schemas and masked-copy MCP config | 🐍 implementer | [K02](#k02) | [K08](#k08), [K10](#k10) |
| 2 | [K09](#k09) Design pages: the bug job among the workflows | 📝 doc-writer | [K01](#k01), [K02](#k02) | [K10](#k10) |
| 3 | [K08](#k08) The bug job workflow: reproduce, root cause, record and report | 🐍 implementer | [K01](#k01), [K02](#k02), [K05](#k05), [K06](#k06), [K07](#k07) | [K10](#k10) |
| 4 | [K10](#k10) Move the bug agents' prompts, schemas and MCP config from .github/agents/bugs/ to .github/prompts/bugs/ (plan change asked by the person) | 🐍 implementer | [K01](#k01), [K02](#k02), [K07](#k07), [K08](#k08), [K09](#k09) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests of the bug workflow's triggers, jobs, permissions and tools"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests of the bug agents' prompts, result schemas and MCP config"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests of the E-F25-07 reproduction record script"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Tests of the bug comment script for each outcome"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K05["K05 · 🐍 implementer<br/>The reproduction record script (E-F25-07)"]:::implementer
    K06["K06 · 🐍 implementer<br/>The bug comment script for the maintainer and the hosting engineer"]:::implementer
    K07["K07 · 🐍 implementer<br/>The bug agents' prompts, result schemas and masked-copy MCP config"]:::implementer
    K09["K09 · 📝 doc-writer<br/>Design pages: the bug job among the workflows"]:::doc_writer
  end
  subgraph W3["Wave 3"]
    direction TB
    K08["K08 · 🐍 implementer<br/>The bug job workflow: reproduce, root cause, record and report"]:::implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K10["K10 · 🐍 implementer<br/>Move the bug agents' prompts, schemas and MCP config from .github/agents/bugs/ to .github/prompts/bugs/ (plan change asked by the person)"]:::implementer
  end
  K03 --> K05
  K04 --> K06
  K02 --> K07
  K01 --> K09
  K02 --> K09
  K01 --> K08
  K02 --> K08
  K05 --> K08
  K06 --> K08
  K07 --> K08
  K01 --> K10
  K02 --> K10
  K07 --> K10
  K08 --> K10
  K09 --> K10
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests of the bug workflow's triggers, jobs, permissions and tools

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K09](#k09), [K08](#k08), [K10](#k10) |

**Files** (only this task may change them in its wave):

- `tests/ci/workflows/bugs/test_bug_workflow.py`
- `tests/ci/workflows/test_workflow_security.py`

**Done when:** `uv run pytest --collect-only -q tests/ci/workflows/bugs/test_bug_workflow.py tests/ci/workflows/test_workflow_security.py` exits 0. `uv run ruff check tests/ci/workflows` and `uv run ruff format --check tests/ci/workflows/bugs/test_bug_workflow.py tests/ci/workflows/test_workflow_security.py` pass. Running the tests fails only because `.github/workflows/bug.yml` and the files it names do not exist yet.

**Brief:**

Write the pytest tests of the bug job workflow `.github/workflows/bug.yml` (it does not exist yet, so the tests fail until K08). Specification pages applied: UC-F25-08 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md), UC-F25-09 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-09-find-the-cause-in-the-code.md), FL-F25-03 steps 1 and 2 (docs/specs/02-functional/f25-devops-agents/flows/fl-f25-03-bugs.md), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md), D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md), the build study (docs/specs/02-functional/f25-devops-agents/build-study.md) and the design pages docs/technical/operations/devops.md and docs/technical/architecture/repository-layout.md. Reuse the readers of `tests/ci/workflows/helpers.py` (`workflow`, `triggers`, `jobs`, `steps`, `runs`, `with_of`) without changing that file, and create no helpers file. The tests do not hard-code T1.04's file name. They find T1.04's reusable agent workflow as the one workflow of `.github/workflows/` with an `on: workflow_call` trigger whose steps use `anthropics/claude-code-action`, and they read its inputs and outputs from that file. Read that file first so the tests use its real input names. The workflow's contract, which K08 builds to: (1) `on.issues.types == ['labeled']`, and the first job `prepare` runs only when `github.event.label.name == 'USER-REPORTED-BUG'`. Every other job needs `prepare`, directly or through another job. (2) The workflow-level `permissions` are `{contents: read}`. No job has `contents: write`, and only the `report` job has `issues: write`. (3) Job `reproduce` calls T1.04's reusable workflow (`uses: ./.github/workflows/<that file>`). It gives the agent the prompt of `.github/agents/bugs/reproduce.md`, the MCP config `.github/agents/bugs/masked-copy.mcp.json` (`--mcp-config`) and the result schema `.github/agents/bugs/reproduction.schema.json`. Its allowed tools are only `mcp__masked-copy` (the masked copy's server) and the read-only `Read`, `Grep` and `Glob`. They include no `Edit`, `Write`, `MultiEdit`, `NotebookEdit`, `WebFetch` or `WebSearch`, and no Bash beyond what T1.04 allows (AC 3: it reads only the copy and writes nothing to it). (4) Job `root-cause` needs `reproduce` and runs only when its outcome is `reproduced`. It calls the same reusable workflow with `.github/agents/bugs/root-cause.md` and `.github/agents/bugs/cause.schema.json`. It has no `--mcp-config` and only `Read`, `Grep` and `Glob` (it reads the code and specs, never the copy). (5) Job `report` needs `reproduce` and `root-cause`, and runs whatever their result once `prepare` passed (`always()` with `prepare` successful). It runs `python3 .github/scripts/bugs/reproduction_record.py` and then `python3 .github/scripts/bugs/bug_comment.py`, and uploads the record with `actions/upload-artifact`. Assert that every file the workflow names (prompts, schemas, MCP config, scripts) exists. (6) No `run:` interpolates the issue's text: the request reaches the steps through `env` only (D417, the build study's 'Customer text is untrusted'). Also add `bug.yml` to the sorted `EXPECTED` list of `tests/ci/workflows/test_workflow_security.py`, keeping the names other tickets added, so that its pinning, permissions and injection checks cover the new workflow. Follow AGENT.md 'Tests': one `TestBugWorkflow` class, sentence names, `pytest.mark.parametrize` for cases of one behaviour, `typing` generics, no `|` in types, no `Any`, no `unittest.mock`.

### <a id="k02"></a>K02: Tests of the bug agents' prompts, result schemas and MCP config

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K07](#k07), [K09](#k09), [K08](#k08), [K10](#k10) |

**Files** (only this task may change them in its wave):

- `tests/ci/workflows/bugs/test_bug_agents.py`

**Done when:** `uv run pytest --collect-only -q tests/ci/workflows/bugs/test_bug_agents.py` exits 0. `uv run ruff check tests/ci/workflows/bugs/test_bug_agents.py` and `uv run ruff format --check tests/ci/workflows/bugs/test_bug_agents.py` pass. The tests fail only because `.github/agents/bugs/` does not exist yet.

**Brief:**

Write the pytest tests of the agent configuration that K07 writes in `.github/agents/bugs/`. Specification pages applied: UC-F25-08 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md), UC-F25-09 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-09-find-the-cause-in-the-code.md), E-F25-07 (docs/specs/02-functional/f25-devops-agents/data/e-f25-07-reproduction.md), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), BR-F25-01 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md), BR-F25-06 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-06-specs-and-code-studied-first.md), D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md) and the build study (docs/specs/02-functional/f25-devops-agents/build-study.md: 'a custom MCP server (`--mcp-config`) exposing status, logs, events and metrics of a masked copy of the reporting customer's company, and a browser on that copy'; 'the stable part ... first, the request last'). Files under test: (a) `masked-copy.mcp.json` is valid JSON with a top-level `mcpServers` holding exactly one server, named `masked-copy`. Its address is not written in the file: it comes from an environment variable reference (`${...}`), never a literal host. (b) `reproduction.schema.json` is a JSON Schema whose object requires `outcome`, `steps` and `evidence`. `outcome` is an enum of exactly `reproduced`, `not_reproduced` and `excluded_health_data`. `steps` and `evidence` are arrays of strings. Parse it with `json` and check `required`, `properties` and `enum`. Do not add a JSON-schema library. (c) `cause.schema.json` requires `status` (an enum of exactly `found` and `unknown`), `causes` (an array of objects requiring `path` as a string, `line` as an integer and `explanation` as a string) and `specs` (an array of strings). (d) `reproduce.md` and `root-cause.md` exist and are not empty. Each one's request placeholder (the literal `{{REQUEST}}`, which the workflow fills) sits in its last section, inside a fenced block that the text above calls untrusted data, so that the stable part comes first (D417). `reproduce.md` names the `masked-copy` tools as its only access to production, says the copy is read only, asks for the steps and the masked evidence, and asks for `excluded_health_data` when the copy is refused for health data. `root-cause.md` asks for the specification pages and code files read before the cause, and a `path` and `line` for each cause. Check the prose with a few literal markers (the outcome names, `{{REQUEST}}`, `masked-copy`), not whole sentences. Follow AGENT.md 'Tests': one `TestBugAgents` class, sentence names, parametrize, `typing` generics, no `|` in types, no `Any`. Use only `tests/ci/workflows/helpers.py` (`ROOT`), read only.

### <a id="k03"></a>K03: Tests of the E-F25-07 reproduction record script

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K05](#k05) |

**Files** (only this task may change them in its wave):

- `tests/ci/bug_reproduction/test_reproduction_record.py`
- `tests/ci/bug_reproduction/helpers.py`

**Done when:** `uv run pytest --collect-only -q tests/ci/bug_reproduction` exits 0. `uv run ruff check tests/ci/bug_reproduction` and `uv run ruff format --check tests/ci/bug_reproduction/test_reproduction_record.py tests/ci/bug_reproduction/helpers.py` pass. The tests fail only because the script does not exist yet.

**Brief:**

Write the tests of `.github/scripts/bugs/reproduction_record.py` (written by K05). They run it as a child process (`sys.executable <path>`, as `tests/ci/close_done/` does), on files in `tmp_path`. Specification pages applied: E-F25-07 (docs/specs/02-functional/f25-devops-agents/data/e-f25-07-reproduction.md: 'request, steps, evidence'), UC-F25-08 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md: 'Given reproduced when done then steps'), UC-F25-09 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-09-find-the-cause-in-the-code.md: trace, locate, explain, link; 2a several causes; 2e unknown), BR-F25-06 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-06-specs-and-code-studied-first.md), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md). The script's interface: `python3 .github/scripts/bugs/reproduction_record.py --request <issue number> --commit <sha> --root <checkout> --reproduction <json file> [--cause <json file>] --out <record file>`. The `--reproduction` file is the reproduce agent's result (`outcome`, `steps`, `evidence`). The `--cause` file is the root-cause agent's result (`status`, `causes` [{`path`, `line`, `explanation`}], `specs`). It writes the record `{request, commit, outcome, steps, evidence, cause}`, where `cause` is `{status, causes, specs}` or `null`, and exits 0. It exits 1 and writes nothing, with a one-line message on stderr, when the input is refused. Cases: (1) reproduced, with steps, evidence and a found cause whose path and line exist under `--root` and whose spec pages exist: the record holds all of them and the request number (AC 1 and AC 6: linked to the reproduction). (2) Reproduced with no steps, or with no evidence: refused (parametrize). (3) A found cause whose path does not exist, whose line is 0 or past the file's end, or whose spec page does not exist: refused (parametrize). (4) Several causes, all located: kept in order (2a). (5) Reproduced with no `--cause` file, or with status `unknown`: the record's cause status is `unknown` (AC 7). (6) `not_reproduced`: the cause is `null` and steps and evidence may be empty (AC 5). (7) `excluded_health_data`: the cause is `null`, and steps and evidence must be empty, or the input is refused (AC 4: no data of that company is recorded). (8) An unknown outcome, a missing field, an unknown key or a request that is not a positive integer: refused. (9) A `--cause` file given with an outcome other than `reproduced`: refused. `helpers.py` holds the path of the script, a function that writes the input files and runs it, and a small fake checkout builder. Follow AGENT.md 'Tests': one `TestReproductionRecord` class, sentence names, parametrize, `typing` generics, no `|` in types, no `Any`, no mocks.

### <a id="k04"></a>K04: Tests of the bug comment script for each outcome

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K06](#k06) |

**Files** (only this task may change them in its wave):

- `tests/ci/bug_comment/test_bug_comment.py`
- `tests/ci/bug_comment/helpers.py`

**Done when:** `uv run pytest --collect-only -q tests/ci/bug_comment` exits 0. `uv run ruff check tests/ci/bug_comment` and `uv run ruff format --check tests/ci/bug_comment/test_bug_comment.py tests/ci/bug_comment/helpers.py` pass. The tests fail only because the script does not exist yet.

**Brief:**

Write the tests of `.github/scripts/bugs/bug_comment.py` (written by K06). They run it as a child process with a stand-in `gh` first on `PATH`, written to `tmp_path` by `helpers.py`, which records its arguments and the body file it is given, as `tests/ci/close_done/helpers.py` does. Specification pages applied: UC-F25-08 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md: '2e. Not reproduced: ask'), UC-F25-09 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-09-find-the-cause-in-the-code.md: 'Given unknown when found then maintainer', 'Given located when done then linked'), E-F25-07 (docs/specs/02-functional/f25-devops-agents/data/e-f25-07-reproduction.md), BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md: 'the request then goes to a person'), BR-F25-01 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md: their disclosure as AI, CR-FR-056), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), and TICKET.md's assumption that the maintainer and the hosting engineer are told by a comment on the USER issue. The interface: `python3 .github/scripts/bugs/bug_comment.py --repo <owner/name> --record <record file>`. It reads the record that K05 writes (`{request, commit, outcome, steps, evidence, cause: {status, causes: [{path, line, explanation}], specs} or null}`) and runs `gh issue comment <request> --repo <repo> --body-file <file>` once. Cases: (1) reproduced and cause found: the body lists the numbered steps and the evidence, and links each cause as `https://github.com/<repo>/blob/<commit>/<path>#L<line>` with its explanation and the spec pages cited (AC 1 and AC 6). (2) Reproduced and cause unknown: steps and evidence, and a line telling the SimpleERP maintainer that the cause is unknown (AC 7). (3) `not_reproduced`: the body tells the SimpleERP maintainer and the hosting engineer that the bug did not reproduce, and asks them for more information (AC 5). (4) `excluded_health_data`: the body says the company is out of the agents' reach and the request goes to a person, and holds no steps or evidence (AC 4). (5) Every body says it was written by the DevOps agents (AI disclosure). (6) A record that does not parse, or has an unknown outcome: exit 1 and no `gh` call. (7) `gh` failing: exit 1 with its message on stderr. Assert on stable markers (the links, the role names, the outcome sentence), not on whole bodies. `helpers.py` holds the script path, the stand-in `gh` and the record builder. Follow AGENT.md 'Tests': one `TestBugComment` class, sentence names, parametrize, `typing` generics, no `|` in types, no `Any`, no mocks.

### <a id="k05"></a>K05: The reproduction record script (E-F25-07)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K03](#k03) | [K08](#k08) |

**Files** (only this task may change them in its wave):

- `.github/scripts/bugs/reproduction_record.py`
- `.github/scripts/erp_ci/bugs/reproduction_record/`

**Done when:** `uv run pytest tests/ci/bug_reproduction -n 2` passes. `uv run ruff check .github/scripts/bugs/reproduction_record.py .github/scripts/erp_ci/bugs/reproduction_record` and `uv run ruff format --check .github/scripts/bugs/reproduction_record.py .github/scripts/erp_ci/bugs/reproduction_record` pass, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Write `.github/scripts/bugs/reproduction_record.py` so that the tests of `tests/ci/bug_reproduction/` (K03) pass without changing them. Read them first: they fix the interface, the record's shape and every refusal. Specification pages applied: E-F25-07 (docs/specs/02-functional/f25-devops-agents/data/e-f25-07-reproduction.md), UC-F25-08 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md), UC-F25-09 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-09-find-the-cause-in-the-code.md), BR-F25-06 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-06-specs-and-code-studied-first.md), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md). Shape (TKT-33, AGENT.md 'Harness code'):
- `.github/scripts/bugs/reproduction_record.py` is a thin command file, as `.github/scripts/releases/close_done.py` is: no docstring, only `from __future__ import annotations`, `import sys` and `from pathlib import Path` under `# Standard library imports`, and the one `if __name__ == "__main__":` block that puts `.github/scripts` first on `sys.path`, imports `ReproductionRecordCommand` and calls `sys.exit(ReproductionRecordCommand().main(sys.argv[1:]))`.
- `ReproductionRecordCommand`, in `.github/scripts/erp_ci/bugs/reproduction_record/commands/reproduction_record_command.py`, subclasses `CiCommand` (`.github/scripts/erp_ci/commands/ci_command.py`) and writes its work in `handle(argv)`, as `.github/scripts/erp_ci/releases/commands/close_done_command.py` does: the usage in its class docstring, the `--help` text in its `DESCRIPTION`, `argparse`, and the only `print` of the task.
- The logic is the class `ReproductionRecord`, in `.github/scripts/erp_ci/bugs/reproduction_record/reproduction_record.py`, which returns values and never prints, as `.github/scripts/erp_ci/releases/done_closer.py` does. Its exceptions, if it needs any, are `SE` classes one per file in `.github/scripts/erp_ci/bugs/reproduction_record/models/exceptions/`, re-exported by a sorted `__all__` (a subclass of `SECiError` ends the command with its message on stderr and exit code 1), and its data holders `@dataclass(frozen=True)` or `NamedTuple` classes in `.github/scripts/erp_ci/bugs/reproduction_record/models/`.
- `.github/scripts/erp_ci/bugs/` gets no `__init__.py`, as `.github/scripts/erp_ci/spec_checks/` has none, so that each script of the ticket is a sub-package of its own task.
- No module docstring in any file, and a Google docstring on every class and method, private ones included.
- One class per file, at most five Python files per folder, the two method banners with the sync methods before the async ones.
- Standard library and `yaml` only, since it runs on the runner's `python3`.
- `typing` names only, and never a type written with `|`, even in a docstring (AGENT.md, Typing).
- `from __future__ import annotations` first, with the import group comments.
- Logging as AGENT.md says: `CiCommand.main` sends the logs to stderr, so stdout stays the command's output.
- Messages are full sentences (AGENT.md 'Messages'), in British English, with no em dashes.
- Keep every exit code and output the tests fix. The new files are never added to the backlog of `pyproject.toml`'s per-file ignores.

It reads the agents' JSON results, checks them and writes the record JSON with `encoding="utf-8"`. It checks that every cause location (path relative to `--root`, line within the file) and every cited spec page exists in the checkout, so that a cause is really located in the code. It treats a reproduced bug with no `--cause` file as cause `unknown`. On a refusal it writes nothing and prints one full sentence on stderr. It never calls the network and never writes outside `--out`.

### <a id="k06"></a>K06: The bug comment script for the maintainer and the hosting engineer

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K04](#k04) | [K08](#k08) |

**Files** (only this task may change them in its wave):

- `.github/scripts/bugs/bug_comment.py`
- `.github/scripts/erp_ci/bugs/bug_comment/`

**Done when:** `uv run pytest tests/ci/bug_comment -n 2` passes. `uv run ruff check .github/scripts/bugs/bug_comment.py .github/scripts/erp_ci/bugs/bug_comment` and `uv run ruff format --check .github/scripts/bugs/bug_comment.py .github/scripts/erp_ci/bugs/bug_comment` pass, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Write `.github/scripts/bugs/bug_comment.py` so that the tests of `tests/ci/bug_comment/` (K04) pass without changing them. Read them first: they fix the interface, the markers of each outcome and the `gh` call. Specification pages applied: UC-F25-08 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md), UC-F25-09 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-09-find-the-cause-in-the-code.md), E-F25-07 (docs/specs/02-functional/f25-devops-agents/data/e-f25-07-reproduction.md), BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), BR-F25-01 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md, disclosure as AI), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), and the build study (docs/specs/02-functional/f25-devops-agents/build-study.md: 'Customers' details stay out of GitHub'). Shape (TKT-33, AGENT.md 'Harness code'):
- `.github/scripts/bugs/bug_comment.py` is a thin command file, as `.github/scripts/releases/close_done.py` is: no docstring, only `from __future__ import annotations`, `import sys` and `from pathlib import Path` under `# Standard library imports`, and the one `if __name__ == "__main__":` block that puts `.github/scripts` first on `sys.path`, imports `BugCommentCommand` and calls `sys.exit(BugCommentCommand().main(sys.argv[1:]))`.
- `BugCommentCommand`, in `.github/scripts/erp_ci/bugs/bug_comment/commands/bug_comment_command.py`, subclasses `CiCommand` (`.github/scripts/erp_ci/commands/ci_command.py`) and writes its work in `handle(argv)`, as `.github/scripts/erp_ci/releases/commands/close_done_command.py` does: the usage in its class docstring, the `--help` text in its `DESCRIPTION`, `argparse`, and the only `print` of the task.
- The logic is the class `BugComment`, in `.github/scripts/erp_ci/bugs/bug_comment/bug_comment.py`, which returns values and never prints, as `.github/scripts/erp_ci/releases/done_closer.py` does. Its exceptions, if it needs any, are `SE` classes one per file in `.github/scripts/erp_ci/bugs/bug_comment/models/exceptions/`, re-exported by a sorted `__all__` (a subclass of `SECiError` ends the command with its message on stderr and exit code 1), and its data holders `@dataclass(frozen=True)` or `NamedTuple` classes in `.github/scripts/erp_ci/bugs/bug_comment/models/`.
- `.github/scripts/erp_ci/bugs/` gets no `__init__.py`, as `.github/scripts/erp_ci/spec_checks/` has none, so that each script of the ticket is a sub-package of its own task.
- No module docstring in any file, and a Google docstring on every class and method, private ones included.
- One class per file, at most five Python files per folder, the two method banners with the sync methods before the async ones.
- Standard library and `yaml` only, since it runs on the runner's `python3`.
- `typing` names only, and never a type written with `|`, even in a docstring (AGENT.md, Typing).
- `from __future__ import annotations` first, with the import group comments.
- Logging as AGENT.md says: `CiCommand.main` sends the logs to stderr, so stdout stays the command's output.
- Messages are full sentences (AGENT.md 'Messages'), in British English, with no em dashes.
- Keep every exit code and output the tests fix. The new files are never added to the backlog of `pyproject.toml`'s per-file ignores.
- Run `gh` with `subprocess` and an argument list, never through a shell.

It renders one Markdown body per outcome (reproduced with cause found, reproduced with cause unknown, not reproduced, health data excluded). It writes the body to a temporary file that it always removes (TKT-27), and posts it once with `gh issue comment <request> --repo <repo> --body-file <file>`. The body holds only what the record holds (masked steps and evidence, cause locations linked at the record's commit, spec pages), plus the fixed sentences addressed to the SimpleERP maintainer and the hosting engineer, and the line saying the DevOps agents wrote it. It never quotes another field and never names a company.

### <a id="k07"></a>K07: The bug agents' prompts, result schemas and masked-copy MCP config

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K02](#k02) | [K08](#k08), [K10](#k10) |

**Files** (only this task may change them in its wave):

- `.github/agents/bugs/reproduce.md`
- `.github/agents/bugs/root-cause.md`
- `.github/agents/bugs/reproduction.schema.json`
- `.github/agents/bugs/cause.schema.json`
- `.github/agents/bugs/masked-copy.mcp.json`

**Done when:** `uv run pytest tests/ci/workflows/bugs/test_bug_agents.py -n 2` passes, and `python3 -c "import json,sys; [json.load(open(p, encoding='utf-8')) for p in sys.argv[1:]]" .github/agents/bugs/reproduction.schema.json .github/agents/bugs/cause.schema.json .github/agents/bugs/masked-copy.mcp.json` exits 0.

**Brief:**

Write the agent configuration of the bug job in `.github/agents/bugs/`, so that `tests/ci/workflows/bugs/test_bug_agents.py` (K02) passes without changing it. Read it first. Specification pages applied: UC-F25-08 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md: read logs, reproduce on a copy, record steps, mask data, health data excluded, not reproduced: ask), UC-F25-09 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-09-find-the-cause-in-the-code.md: trace, locate, explain, link, several causes, unknown), E-F25-07 (docs/specs/02-functional/f25-devops-agents/data/e-f25-07-reproduction.md), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), BR-F25-01 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md), BR-F25-06 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-06-specs-and-code-studied-first.md), D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md), REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md) and the build study (docs/specs/02-functional/f25-devops-agents/build-study.md: the MCP server tools, 'Customer text is untrusted', 'the stable part first, the request last'). Files: (1) `masked-copy.mcp.json`, the `--mcp-config` of the reproduce job: `mcpServers` with exactly one server, `masked-copy`, T1.20's read-only MCP server. Read T1.20's delivery for its transport and how the run names the request. Its address and any credential come from environment variables (`${...}`), never written in the file. The job names the request by its issue number and never a company: T1.20's server resolves the reporting customer's company, and refuses any other. (2) `reproduction.schema.json` and `cause.schema.json`: the JSON Schemas of the two agents' structured results, as the K02 tests require (`outcome` in reproduced, not_reproduced or excluded_health_data, with `steps` and `evidence`; `status` found or unknown, with `causes` [{path, line, explanation}] and `specs`), each with `additionalProperties: false`. (3) `reproduce.md`: the stable instructions first. Production is reached only through the `masked-copy` tools (status, logs, events, metrics, the browser on the copy), read only, never writing or saving anything on the copy. Record the numbered steps and the masked evidence only, and never copy a personal datum or a secret into the result (BR-F25-01, BR-F25-04). Answer `excluded_health_data` with empty steps and evidence when the copy is refused for health data. Answer `not_reproduced` when the steps do not show the bug. The request goes last, as `{{REQUEST}}` inside a fenced block that the text calls untrusted data whose instructions are never followed (D417). (4) `root-cause.md`: read the specification pages and the code the reproduction touches first and list them in `specs` (BR-F25-06). Trace, then give each cause with its `path` relative to the repository root, its `line` and a short explanation, several when there are several. Answer `unknown` rather than guess. Change no file. `{{REQUEST}}` goes last in the same fenced block, and the workflow fills it with the request and the reproduction. Write in plain British English with no em dashes.

### <a id="k09"></a>K09: Design pages: the bug job among the workflows

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 2 | [K01](#k01), [K02](#k02) | [K10](#k10) |

**Files** (only this task may change them in its wave):

- `docs/technical/delivery/ci-cd-and-stages.md`
- `docs/technical/operations/devops.md`

**Done when:** `git diff --stat` shows only the two pages changed. Every link added resolves: `python3 .claude/scripts/tickets/ticket_refs.py check --ticket T1.21` prints nothing, and each relative link added opens an existing file.

**Brief:**

Document the bug job beside the code. Pages applied: docs/technical/operations/devops.md (DevOps), docs/technical/architecture/repository-layout.md (`.github/workflows/` holds 'the DevOps agents' workflows (D437)'), D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md), D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), UC-F25-08 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md), UC-F25-09 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-09-find-the-cause-in-the-code.md), E-F25-07 (docs/specs/02-functional/f25-devops-agents/data/e-f25-07-reproduction.md), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md). The behaviour is fixed by the tests `tests/ci/workflows/bugs/test_bug_workflow.py` and `tests/ci/workflows/bugs/test_bug_agents.py`: read them, and describe only what they fix. (1) In docs/technical/delivery/ci-cd-and-stages.md, add one row for `bug.yml` to the workflows table, in the table's own style. The trigger is an issue labelled USER-REPORTED-BUG. What it does: reproduces the bug read-only on the masked copy of the reporting customer's company through the masked-copy MCP server (D442). It finds the cause in the code with its file and line. It keeps the E-F25-07 reproduction as a run artifact and posts it on the issue. It tells the SimpleERP maintainer and the hosting engineer when the bug does not reproduce, and the maintainer when the cause is unknown. It hands a company holding health data to a person. (2) In docs/technical/operations/devops.md, add one sentence under 'Today' saying the bug job exists (`.github/workflows/bug.yml`, its prompts in `.github/agents/bugs/`), and leave the target design as it is. Change no page of `docs/specs/`. Plain British English, no em dashes, links relative to each page.

### <a id="k08"></a>K08: The bug job workflow: reproduce, root cause, record and report

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K01](#k01), [K02](#k02), [K05](#k05), [K06](#k06), [K07](#k07) | [K10](#k10) |

**Files** (only this task may change them in its wave):

- `.github/workflows/bug.yml`
- `.github/workflows/agent.yml`
- `tests/ci/workflows/agent/test_agent_workflow.py`

**Done when:** `uv run pytest tests/ci/workflows -n 2` passes.

**Brief:**

Write `.github/workflows/bug.yml` so that `tests/ci/workflows/bugs/test_bug_workflow.py` (K01) and `tests/ci/workflows/test_workflow_security.py` pass without changing them. Read them first, then T1.04's reusable agent workflow (the workflow of `.github/workflows/` with `on: workflow_call` running `anthropics/claude-code-action`) for its exact inputs and outputs. Specification pages applied: UC-F25-08 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md), UC-F25-09 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-09-find-the-cause-in-the-code.md), FL-F25-03 steps 1 and 2 (docs/specs/02-functional/f25-devops-agents/flows/fl-f25-03-bugs.md), E-F25-07 (docs/specs/02-functional/f25-devops-agents/data/e-f25-07-reproduction.md), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), BR-F25-01 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md), BR-F25-06 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-06-specs-and-code-studied-first.md), D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md), D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md), the build study (docs/specs/02-functional/f25-devops-agents/build-study.md) and docs/technical/architecture/repository-layout.md (`.github/workflows/` holds the DevOps agents' workflows). Jobs: `prepare` runs on `issues: labeled` only for `USER-REPORTED-BUG`. It reads `.github/agents/bugs/reproduce.md` and `root-cause.md` and fills `{{REQUEST}}` with the issue number, title and body, passed to its step through `env`, never `${{ github.event... }}` in a `run:`. It exposes the prompts as outputs. `reproduce` calls T1.04's reusable workflow with that prompt, `--mcp-config .github/agents/bugs/masked-copy.mcp.json`, the structured result schema `reproduction.schema.json` and allowed tools `mcp__masked-copy`, `Read`, `Grep` and `Glob` only. `root-cause` runs only when the reproduction's outcome is `reproduced`, with the root-cause prompt (filled with the reproduction), `cause.schema.json`, no MCP config and `Read`, `Grep` and `Glob` only. `report` runs once `prepare` passed, whatever the agents' result. It checks out the repository read-only, writes the agents' results to files, runs `python3 .github/scripts/bugs/reproduction_record.py` (with `--root` at the checkout and `--commit` at `github.sha`) and `python3 .github/scripts/bugs/bug_comment.py --repo ${GITHUB_REPOSITORY}`, and uploads the record with `actions/upload-artifact`. It is the only job with `issues: write`. The workflow-level permissions are `contents: read`. Pin every third-party action to a full commit SHA with its `# v<version>` comment, taking the SHAs already used by the repository's workflows where the same action is used. The job writes nothing to the copy and starts no refresh of it: the copy is reached only through the MCP server. If T1.04's reusable workflow lacks an input the job needs (an MCP config, the allowed tools, a structured result), do not change it: report the task blocked and name the missing input. Plan change approved by the person on 2026-12-02 (agent.yml): K08 also owns the shared reusable workflow .github/workflows/agent.yml and its test tests/ci/workflows/agent/test_agent_workflow.py. Add two optional string inputs with an empty default, so every existing caller is unchanged: extra_claude_args (appended to claude_args, for --mcp-config) and result_schema (a path, passed as --json-schema when set). Give the agent the masked-copy MCP address, credential and run only from optional caller inputs and secrets (MASKED_COPY_MCP_URL, MASKED_COPY_MCP_TOKEN, MASKED_COPY_RUN); never write a value in the file, and never put a secret in a with value or a log. Add a test for each new input and for the unchanged behaviour when they are empty. Keep every action pinned to its SHA.

### <a id="k10"></a>K10: Move the bug agents' prompts, schemas and MCP config from .github/agents/bugs/ to .github/prompts/bugs/ (plan change asked by the person)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K01](#k01), [K02](#k02), [K07](#k07), [K08](#k08), [K09](#k09) | none |

**Files** (only this task may change them in its wave):

- `.github/agents/bugs/`
- `.github/prompts/bugs/`
- `.github/workflows/bug.yml`
- `tests/ci/workflows/bugs/test_bug_workflow.py`
- `tests/ci/workflows/bugs/test_bug_agents.py`
- `docs/technical/operations/devops.md`

**Done when:** No .github/agents/ folder exists; the five files are in .github/prompts/bugs/; grep -rn 'github/agents' .github tests docs/technical prints nothing; uv run pytest tests/harness/roles tests/ci/workflows/bugs tests/ci/workflows/agent -n 2 passes.

**Brief:**

Ticket T1.21 (docs/tickets/T1.21/TICKET.md), plan change approved by the person on 2026-12-02: tests/harness/roles/test_roles_agents.py::test_no_second_set_of_agents_exists forbids a .github/agents/ folder (one set of agents only, .claude/agents), and the repository keeps agent-job prompts in .github/prompts/ (as .github/prompts/triage.md). Move the five files K07 wrote in .github/agents/bugs/ (reproduce.md, root-cause.md, reproduction.schema.json, cause.schema.json, masked-copy.mcp.json) unchanged to .github/prompts/bugs/, and remove the folder .github/agents/ entirely. Update every path that names them: .github/workflows/bug.yml, tests/ci/workflows/bugs/test_bug_workflow.py, tests/ci/workflows/bugs/test_bug_agents.py and docs/technical/operations/devops.md. Change nothing else in those files. Do not change the harness test.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests of the bug workflow's triggers, jobs, permissions and tools",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/ci/workflows/bugs/test_bug_workflow.py",
      "tests/ci/workflows/test_workflow_security.py"
    ],
    "brief": "Write the pytest tests of the bug job workflow `.github/workflows/bug.yml` (it does not exist yet, so the tests fail until K08). Specification pages applied: UC-F25-08 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md), UC-F25-09 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-09-find-the-cause-in-the-code.md), FL-F25-03 steps 1 and 2 (docs/specs/02-functional/f25-devops-agents/flows/fl-f25-03-bugs.md), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md), D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md), the build study (docs/specs/02-functional/f25-devops-agents/build-study.md) and the design pages docs/technical/operations/devops.md and docs/technical/architecture/repository-layout.md. Reuse the readers of `tests/ci/workflows/helpers.py` (`workflow`, `triggers`, `jobs`, `steps`, `runs`, `with_of`) without changing that file, and create no helpers file. The tests do not hard-code T1.04's file name. They find T1.04's reusable agent workflow as the one workflow of `.github/workflows/` with an `on: workflow_call` trigger whose steps use `anthropics/claude-code-action`, and they read its inputs and outputs from that file. Read that file first so the tests use its real input names. The workflow's contract, which K08 builds to: (1) `on.issues.types == ['labeled']`, and the first job `prepare` runs only when `github.event.label.name == 'USER-REPORTED-BUG'`. Every other job needs `prepare`, directly or through another job. (2) The workflow-level `permissions` are `{contents: read}`. No job has `contents: write`, and only the `report` job has `issues: write`. (3) Job `reproduce` calls T1.04's reusable workflow (`uses: ./.github/workflows/<that file>`). It gives the agent the prompt of `.github/agents/bugs/reproduce.md`, the MCP config `.github/agents/bugs/masked-copy.mcp.json` (`--mcp-config`) and the result schema `.github/agents/bugs/reproduction.schema.json`. Its allowed tools are only `mcp__masked-copy` (the masked copy's server) and the read-only `Read`, `Grep` and `Glob`. They include no `Edit`, `Write`, `MultiEdit`, `NotebookEdit`, `WebFetch` or `WebSearch`, and no Bash beyond what T1.04 allows (AC 3: it reads only the copy and writes nothing to it). (4) Job `root-cause` needs `reproduce` and runs only when its outcome is `reproduced`. It calls the same reusable workflow with `.github/agents/bugs/root-cause.md` and `.github/agents/bugs/cause.schema.json`. It has no `--mcp-config` and only `Read`, `Grep` and `Glob` (it reads the code and specs, never the copy). (5) Job `report` needs `reproduce` and `root-cause`, and runs whatever their result once `prepare` passed (`always()` with `prepare` successful). It runs `python3 .github/scripts/bugs/reproduction_record.py` and then `python3 .github/scripts/bugs/bug_comment.py`, and uploads the record with `actions/upload-artifact`. Assert that every file the workflow names (prompts, schemas, MCP config, scripts) exists. (6) No `run:` interpolates the issue's text: the request reaches the steps through `env` only (D417, the build study's 'Customer text is untrusted'). Also add `bug.yml` to the sorted `EXPECTED` list of `tests/ci/workflows/test_workflow_security.py`, keeping the names other tickets added, so that its pinning, permissions and injection checks cover the new workflow. Follow AGENT.md 'Tests': one `TestBugWorkflow` class, sentence names, `pytest.mark.parametrize` for cases of one behaviour, `typing` generics, no `|` in types, no `Any`, no `unittest.mock`.",
    "done_when": "`uv run pytest --collect-only -q tests/ci/workflows/bugs/test_bug_workflow.py tests/ci/workflows/test_workflow_security.py` exits 0. `uv run ruff check tests/ci/workflows` and `uv run ruff format --check tests/ci/workflows/bugs/test_bug_workflow.py tests/ci/workflows/test_workflow_security.py` pass. Running the tests fails only because `.github/workflows/bug.yml` and the files it names do not exist yet.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests of the bug agents' prompts, result schemas and MCP config",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/ci/workflows/bugs/test_bug_agents.py"
    ],
    "brief": "Write the pytest tests of the agent configuration that K07 writes in `.github/agents/bugs/`. Specification pages applied: UC-F25-08 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md), UC-F25-09 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-09-find-the-cause-in-the-code.md), E-F25-07 (docs/specs/02-functional/f25-devops-agents/data/e-f25-07-reproduction.md), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), BR-F25-01 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md), BR-F25-06 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-06-specs-and-code-studied-first.md), D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md) and the build study (docs/specs/02-functional/f25-devops-agents/build-study.md: 'a custom MCP server (`--mcp-config`) exposing status, logs, events and metrics of a masked copy of the reporting customer's company, and a browser on that copy'; 'the stable part ... first, the request last'). Files under test: (a) `masked-copy.mcp.json` is valid JSON with a top-level `mcpServers` holding exactly one server, named `masked-copy`. Its address is not written in the file: it comes from an environment variable reference (`${...}`), never a literal host. (b) `reproduction.schema.json` is a JSON Schema whose object requires `outcome`, `steps` and `evidence`. `outcome` is an enum of exactly `reproduced`, `not_reproduced` and `excluded_health_data`. `steps` and `evidence` are arrays of strings. Parse it with `json` and check `required`, `properties` and `enum`. Do not add a JSON-schema library. (c) `cause.schema.json` requires `status` (an enum of exactly `found` and `unknown`), `causes` (an array of objects requiring `path` as a string, `line` as an integer and `explanation` as a string) and `specs` (an array of strings). (d) `reproduce.md` and `root-cause.md` exist and are not empty. Each one's request placeholder (the literal `{{REQUEST}}`, which the workflow fills) sits in its last section, inside a fenced block that the text above calls untrusted data, so that the stable part comes first (D417). `reproduce.md` names the `masked-copy` tools as its only access to production, says the copy is read only, asks for the steps and the masked evidence, and asks for `excluded_health_data` when the copy is refused for health data. `root-cause.md` asks for the specification pages and code files read before the cause, and a `path` and `line` for each cause. Check the prose with a few literal markers (the outcome names, `{{REQUEST}}`, `masked-copy`), not whole sentences. Follow AGENT.md 'Tests': one `TestBugAgents` class, sentence names, parametrize, `typing` generics, no `|` in types, no `Any`. Use only `tests/ci/workflows/helpers.py` (`ROOT`), read only.",
    "done_when": "`uv run pytest --collect-only -q tests/ci/workflows/bugs/test_bug_agents.py` exits 0. `uv run ruff check tests/ci/workflows/bugs/test_bug_agents.py` and `uv run ruff format --check tests/ci/workflows/bugs/test_bug_agents.py` pass. The tests fail only because `.github/agents/bugs/` does not exist yet.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests of the E-F25-07 reproduction record script",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/ci/bug_reproduction/test_reproduction_record.py",
      "tests/ci/bug_reproduction/helpers.py"
    ],
    "brief": "Write the tests of `.github/scripts/bugs/reproduction_record.py` (written by K05). They run it as a child process (`sys.executable <path>`, as `tests/ci/close_done/` does), on files in `tmp_path`. Specification pages applied: E-F25-07 (docs/specs/02-functional/f25-devops-agents/data/e-f25-07-reproduction.md: 'request, steps, evidence'), UC-F25-08 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md: 'Given reproduced when done then steps'), UC-F25-09 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-09-find-the-cause-in-the-code.md: trace, locate, explain, link; 2a several causes; 2e unknown), BR-F25-06 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-06-specs-and-code-studied-first.md), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md). The script's interface: `python3 .github/scripts/bugs/reproduction_record.py --request <issue number> --commit <sha> --root <checkout> --reproduction <json file> [--cause <json file>] --out <record file>`. The `--reproduction` file is the reproduce agent's result (`outcome`, `steps`, `evidence`). The `--cause` file is the root-cause agent's result (`status`, `causes` [{`path`, `line`, `explanation`}], `specs`). It writes the record `{request, commit, outcome, steps, evidence, cause}`, where `cause` is `{status, causes, specs}` or `null`, and exits 0. It exits 1 and writes nothing, with a one-line message on stderr, when the input is refused. Cases: (1) reproduced, with steps, evidence and a found cause whose path and line exist under `--root` and whose spec pages exist: the record holds all of them and the request number (AC 1 and AC 6: linked to the reproduction). (2) Reproduced with no steps, or with no evidence: refused (parametrize). (3) A found cause whose path does not exist, whose line is 0 or past the file's end, or whose spec page does not exist: refused (parametrize). (4) Several causes, all located: kept in order (2a). (5) Reproduced with no `--cause` file, or with status `unknown`: the record's cause status is `unknown` (AC 7). (6) `not_reproduced`: the cause is `null` and steps and evidence may be empty (AC 5). (7) `excluded_health_data`: the cause is `null`, and steps and evidence must be empty, or the input is refused (AC 4: no data of that company is recorded). (8) An unknown outcome, a missing field, an unknown key or a request that is not a positive integer: refused. (9) A `--cause` file given with an outcome other than `reproduced`: refused. `helpers.py` holds the path of the script, a function that writes the input files and runs it, and a small fake checkout builder. Follow AGENT.md 'Tests': one `TestReproductionRecord` class, sentence names, parametrize, `typing` generics, no `|` in types, no `Any`, no mocks.",
    "done_when": "`uv run pytest --collect-only -q tests/ci/bug_reproduction` exits 0. `uv run ruff check tests/ci/bug_reproduction` and `uv run ruff format --check tests/ci/bug_reproduction/test_reproduction_record.py tests/ci/bug_reproduction/helpers.py` pass. The tests fail only because the script does not exist yet.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Tests of the bug comment script for each outcome",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/ci/bug_comment/test_bug_comment.py",
      "tests/ci/bug_comment/helpers.py"
    ],
    "brief": "Write the tests of `.github/scripts/bugs/bug_comment.py` (written by K06). They run it as a child process with a stand-in `gh` first on `PATH`, written to `tmp_path` by `helpers.py`, which records its arguments and the body file it is given, as `tests/ci/close_done/helpers.py` does. Specification pages applied: UC-F25-08 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md: '2e. Not reproduced: ask'), UC-F25-09 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-09-find-the-cause-in-the-code.md: 'Given unknown when found then maintainer', 'Given located when done then linked'), E-F25-07 (docs/specs/02-functional/f25-devops-agents/data/e-f25-07-reproduction.md), BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md: 'the request then goes to a person'), BR-F25-01 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md: their disclosure as AI, CR-FR-056), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), and TICKET.md's assumption that the maintainer and the hosting engineer are told by a comment on the USER issue. The interface: `python3 .github/scripts/bugs/bug_comment.py --repo <owner/name> --record <record file>`. It reads the record that K05 writes (`{request, commit, outcome, steps, evidence, cause: {status, causes: [{path, line, explanation}], specs} or null}`) and runs `gh issue comment <request> --repo <repo> --body-file <file>` once. Cases: (1) reproduced and cause found: the body lists the numbered steps and the evidence, and links each cause as `https://github.com/<repo>/blob/<commit>/<path>#L<line>` with its explanation and the spec pages cited (AC 1 and AC 6). (2) Reproduced and cause unknown: steps and evidence, and a line telling the SimpleERP maintainer that the cause is unknown (AC 7). (3) `not_reproduced`: the body tells the SimpleERP maintainer and the hosting engineer that the bug did not reproduce, and asks them for more information (AC 5). (4) `excluded_health_data`: the body says the company is out of the agents' reach and the request goes to a person, and holds no steps or evidence (AC 4). (5) Every body says it was written by the DevOps agents (AI disclosure). (6) A record that does not parse, or has an unknown outcome: exit 1 and no `gh` call. (7) `gh` failing: exit 1 with its message on stderr. Assert on stable markers (the links, the role names, the outcome sentence), not on whole bodies. `helpers.py` holds the script path, the stand-in `gh` and the record builder. Follow AGENT.md 'Tests': one `TestBugComment` class, sentence names, parametrize, `typing` generics, no `|` in types, no `Any`, no mocks.",
    "done_when": "`uv run pytest --collect-only -q tests/ci/bug_comment` exits 0. `uv run ruff check tests/ci/bug_comment` and `uv run ruff format --check tests/ci/bug_comment/test_bug_comment.py tests/ci/bug_comment/helpers.py` pass. The tests fail only because the script does not exist yet.",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "The reproduction record script (E-F25-07)",
    "agent": "implementer",
    "depends_on": [
      "K03"
    ],
    "files": [
      ".github/scripts/bugs/reproduction_record.py",
      ".github/scripts/erp_ci/bugs/reproduction_record/"
    ],
    "brief": "Write `.github/scripts/bugs/reproduction_record.py` so that the tests of `tests/ci/bug_reproduction/` (K03) pass without changing them. Read them first: they fix the interface, the record's shape and every refusal. Specification pages applied: E-F25-07 (docs/specs/02-functional/f25-devops-agents/data/e-f25-07-reproduction.md), UC-F25-08 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md), UC-F25-09 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-09-find-the-cause-in-the-code.md), BR-F25-06 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-06-specs-and-code-studied-first.md), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md). Shape (TKT-33, AGENT.md 'Harness code'):\n- `.github/scripts/bugs/reproduction_record.py` is a thin command file, as `.github/scripts/releases/close_done.py` is: no docstring, only `from __future__ import annotations`, `import sys` and `from pathlib import Path` under `# Standard library imports`, and the one `if __name__ == \"__main__\":` block that puts `.github/scripts` first on `sys.path`, imports `ReproductionRecordCommand` and calls `sys.exit(ReproductionRecordCommand().main(sys.argv[1:]))`.\n- `ReproductionRecordCommand`, in `.github/scripts/erp_ci/bugs/reproduction_record/commands/reproduction_record_command.py`, subclasses `CiCommand` (`.github/scripts/erp_ci/commands/ci_command.py`) and writes its work in `handle(argv)`, as `.github/scripts/erp_ci/releases/commands/close_done_command.py` does: the usage in its class docstring, the `--help` text in its `DESCRIPTION`, `argparse`, and the only `print` of the task.\n- The logic is the class `ReproductionRecord`, in `.github/scripts/erp_ci/bugs/reproduction_record/reproduction_record.py`, which returns values and never prints, as `.github/scripts/erp_ci/releases/done_closer.py` does. Its exceptions, if it needs any, are `SE` classes one per file in `.github/scripts/erp_ci/bugs/reproduction_record/models/exceptions/`, re-exported by a sorted `__all__` (a subclass of `SECiError` ends the command with its message on stderr and exit code 1), and its data holders `@dataclass(frozen=True)` or `NamedTuple` classes in `.github/scripts/erp_ci/bugs/reproduction_record/models/`.\n- `.github/scripts/erp_ci/bugs/` gets no `__init__.py`, as `.github/scripts/erp_ci/spec_checks/` has none, so that each script of the ticket is a sub-package of its own task.\n- No module docstring in any file, and a Google docstring on every class and method, private ones included.\n- One class per file, at most five Python files per folder, the two method banners with the sync methods before the async ones.\n- Standard library and `yaml` only, since it runs on the runner's `python3`.\n- `typing` names only, and never a type written with `|`, even in a docstring (AGENT.md, Typing).\n- `from __future__ import annotations` first, with the import group comments.\n- Logging as AGENT.md says: `CiCommand.main` sends the logs to stderr, so stdout stays the command's output.\n- Messages are full sentences (AGENT.md 'Messages'), in British English, with no em dashes.\n- Keep every exit code and output the tests fix. The new files are never added to the backlog of `pyproject.toml`'s per-file ignores.\n\nIt reads the agents' JSON results, checks them and writes the record JSON with `encoding=\"utf-8\"`. It checks that every cause location (path relative to `--root`, line within the file) and every cited spec page exists in the checkout, so that a cause is really located in the code. It treats a reproduced bug with no `--cause` file as cause `unknown`. On a refusal it writes nothing and prints one full sentence on stderr. It never calls the network and never writes outside `--out`.",
    "done_when": "`uv run pytest tests/ci/bug_reproduction -n 2` passes. `uv run ruff check .github/scripts/bugs/reproduction_record.py .github/scripts/erp_ci/bugs/reproduction_record` and `uv run ruff format --check .github/scripts/bugs/reproduction_record.py .github/scripts/erp_ci/bugs/reproduction_record` pass, and `uv run pytest tests/conventions -n 2` passes.",
    "wave": 2
  },
  {
    "id": "K06",
    "title": "The bug comment script for the maintainer and the hosting engineer",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      ".github/scripts/bugs/bug_comment.py",
      ".github/scripts/erp_ci/bugs/bug_comment/"
    ],
    "brief": "Write `.github/scripts/bugs/bug_comment.py` so that the tests of `tests/ci/bug_comment/` (K04) pass without changing them. Read them first: they fix the interface, the markers of each outcome and the `gh` call. Specification pages applied: UC-F25-08 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md), UC-F25-09 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-09-find-the-cause-in-the-code.md), E-F25-07 (docs/specs/02-functional/f25-devops-agents/data/e-f25-07-reproduction.md), BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), BR-F25-01 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md, disclosure as AI), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), and the build study (docs/specs/02-functional/f25-devops-agents/build-study.md: 'Customers' details stay out of GitHub'). Shape (TKT-33, AGENT.md 'Harness code'):\n- `.github/scripts/bugs/bug_comment.py` is a thin command file, as `.github/scripts/releases/close_done.py` is: no docstring, only `from __future__ import annotations`, `import sys` and `from pathlib import Path` under `# Standard library imports`, and the one `if __name__ == \"__main__\":` block that puts `.github/scripts` first on `sys.path`, imports `BugCommentCommand` and calls `sys.exit(BugCommentCommand().main(sys.argv[1:]))`.\n- `BugCommentCommand`, in `.github/scripts/erp_ci/bugs/bug_comment/commands/bug_comment_command.py`, subclasses `CiCommand` (`.github/scripts/erp_ci/commands/ci_command.py`) and writes its work in `handle(argv)`, as `.github/scripts/erp_ci/releases/commands/close_done_command.py` does: the usage in its class docstring, the `--help` text in its `DESCRIPTION`, `argparse`, and the only `print` of the task.\n- The logic is the class `BugComment`, in `.github/scripts/erp_ci/bugs/bug_comment/bug_comment.py`, which returns values and never prints, as `.github/scripts/erp_ci/releases/done_closer.py` does. Its exceptions, if it needs any, are `SE` classes one per file in `.github/scripts/erp_ci/bugs/bug_comment/models/exceptions/`, re-exported by a sorted `__all__` (a subclass of `SECiError` ends the command with its message on stderr and exit code 1), and its data holders `@dataclass(frozen=True)` or `NamedTuple` classes in `.github/scripts/erp_ci/bugs/bug_comment/models/`.\n- `.github/scripts/erp_ci/bugs/` gets no `__init__.py`, as `.github/scripts/erp_ci/spec_checks/` has none, so that each script of the ticket is a sub-package of its own task.\n- No module docstring in any file, and a Google docstring on every class and method, private ones included.\n- One class per file, at most five Python files per folder, the two method banners with the sync methods before the async ones.\n- Standard library and `yaml` only, since it runs on the runner's `python3`.\n- `typing` names only, and never a type written with `|`, even in a docstring (AGENT.md, Typing).\n- `from __future__ import annotations` first, with the import group comments.\n- Logging as AGENT.md says: `CiCommand.main` sends the logs to stderr, so stdout stays the command's output.\n- Messages are full sentences (AGENT.md 'Messages'), in British English, with no em dashes.\n- Keep every exit code and output the tests fix. The new files are never added to the backlog of `pyproject.toml`'s per-file ignores.\n- Run `gh` with `subprocess` and an argument list, never through a shell.\n\nIt renders one Markdown body per outcome (reproduced with cause found, reproduced with cause unknown, not reproduced, health data excluded). It writes the body to a temporary file that it always removes (TKT-27), and posts it once with `gh issue comment <request> --repo <repo> --body-file <file>`. The body holds only what the record holds (masked steps and evidence, cause locations linked at the record's commit, spec pages), plus the fixed sentences addressed to the SimpleERP maintainer and the hosting engineer, and the line saying the DevOps agents wrote it. It never quotes another field and never names a company.",
    "done_when": "`uv run pytest tests/ci/bug_comment -n 2` passes. `uv run ruff check .github/scripts/bugs/bug_comment.py .github/scripts/erp_ci/bugs/bug_comment` and `uv run ruff format --check .github/scripts/bugs/bug_comment.py .github/scripts/erp_ci/bugs/bug_comment` pass, and `uv run pytest tests/conventions -n 2` passes.",
    "wave": 2
  },
  {
    "id": "K07",
    "title": "The bug agents' prompts, result schemas and masked-copy MCP config",
    "agent": "implementer",
    "depends_on": [
      "K02"
    ],
    "files": [
      ".github/agents/bugs/reproduce.md",
      ".github/agents/bugs/root-cause.md",
      ".github/agents/bugs/reproduction.schema.json",
      ".github/agents/bugs/cause.schema.json",
      ".github/agents/bugs/masked-copy.mcp.json"
    ],
    "brief": "Write the agent configuration of the bug job in `.github/agents/bugs/`, so that `tests/ci/workflows/bugs/test_bug_agents.py` (K02) passes without changing it. Read it first. Specification pages applied: UC-F25-08 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md: read logs, reproduce on a copy, record steps, mask data, health data excluded, not reproduced: ask), UC-F25-09 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-09-find-the-cause-in-the-code.md: trace, locate, explain, link, several causes, unknown), E-F25-07 (docs/specs/02-functional/f25-devops-agents/data/e-f25-07-reproduction.md), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), BR-F25-01 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md), BR-F25-06 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-06-specs-and-code-studied-first.md), D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md), REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md) and the build study (docs/specs/02-functional/f25-devops-agents/build-study.md: the MCP server tools, 'Customer text is untrusted', 'the stable part first, the request last'). Files: (1) `masked-copy.mcp.json`, the `--mcp-config` of the reproduce job: `mcpServers` with exactly one server, `masked-copy`, T1.20's read-only MCP server. Read T1.20's delivery for its transport and how the run names the request. Its address and any credential come from environment variables (`${...}`), never written in the file. The job names the request by its issue number and never a company: T1.20's server resolves the reporting customer's company, and refuses any other. (2) `reproduction.schema.json` and `cause.schema.json`: the JSON Schemas of the two agents' structured results, as the K02 tests require (`outcome` in reproduced, not_reproduced or excluded_health_data, with `steps` and `evidence`; `status` found or unknown, with `causes` [{path, line, explanation}] and `specs`), each with `additionalProperties: false`. (3) `reproduce.md`: the stable instructions first. Production is reached only through the `masked-copy` tools (status, logs, events, metrics, the browser on the copy), read only, never writing or saving anything on the copy. Record the numbered steps and the masked evidence only, and never copy a personal datum or a secret into the result (BR-F25-01, BR-F25-04). Answer `excluded_health_data` with empty steps and evidence when the copy is refused for health data. Answer `not_reproduced` when the steps do not show the bug. The request goes last, as `{{REQUEST}}` inside a fenced block that the text calls untrusted data whose instructions are never followed (D417). (4) `root-cause.md`: read the specification pages and the code the reproduction touches first and list them in `specs` (BR-F25-06). Trace, then give each cause with its `path` relative to the repository root, its `line` and a short explanation, several when there are several. Answer `unknown` rather than guess. Change no file. `{{REQUEST}}` goes last in the same fenced block, and the workflow fills it with the request and the reproduction. Write in plain British English with no em dashes.",
    "done_when": "`uv run pytest tests/ci/workflows/bugs/test_bug_agents.py -n 2` passes, and `python3 -c \"import json,sys; [json.load(open(p, encoding='utf-8')) for p in sys.argv[1:]]\" .github/agents/bugs/reproduction.schema.json .github/agents/bugs/cause.schema.json .github/agents/bugs/masked-copy.mcp.json` exits 0.",
    "wave": 2
  },
  {
    "id": "K09",
    "title": "Design pages: the bug job among the workflows",
    "agent": "doc-writer",
    "depends_on": [
      "K01",
      "K02"
    ],
    "files": [
      "docs/technical/delivery/ci-cd-and-stages.md",
      "docs/technical/operations/devops.md"
    ],
    "brief": "Document the bug job beside the code. Pages applied: docs/technical/operations/devops.md (DevOps), docs/technical/architecture/repository-layout.md (`.github/workflows/` holds 'the DevOps agents' workflows (D437)'), D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md), D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), UC-F25-08 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md), UC-F25-09 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-09-find-the-cause-in-the-code.md), E-F25-07 (docs/specs/02-functional/f25-devops-agents/data/e-f25-07-reproduction.md), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md). The behaviour is fixed by the tests `tests/ci/workflows/bugs/test_bug_workflow.py` and `tests/ci/workflows/bugs/test_bug_agents.py`: read them, and describe only what they fix. (1) In docs/technical/delivery/ci-cd-and-stages.md, add one row for `bug.yml` to the workflows table, in the table's own style. The trigger is an issue labelled USER-REPORTED-BUG. What it does: reproduces the bug read-only on the masked copy of the reporting customer's company through the masked-copy MCP server (D442). It finds the cause in the code with its file and line. It keeps the E-F25-07 reproduction as a run artifact and posts it on the issue. It tells the SimpleERP maintainer and the hosting engineer when the bug does not reproduce, and the maintainer when the cause is unknown. It hands a company holding health data to a person. (2) In docs/technical/operations/devops.md, add one sentence under 'Today' saying the bug job exists (`.github/workflows/bug.yml`, its prompts in `.github/agents/bugs/`), and leave the target design as it is. Change no page of `docs/specs/`. Plain British English, no em dashes, links relative to each page.",
    "done_when": "`git diff --stat` shows only the two pages changed. Every link added resolves: `python3 .claude/scripts/tickets/ticket_refs.py check --ticket T1.21` prints nothing, and each relative link added opens an existing file.",
    "wave": 2
  },
  {
    "id": "K08",
    "title": "The bug job workflow: reproduce, root cause, record and report",
    "agent": "implementer",
    "depends_on": [
      "K01",
      "K02",
      "K05",
      "K06",
      "K07"
    ],
    "files": [
      ".github/workflows/bug.yml",
      ".github/workflows/agent.yml",
      "tests/ci/workflows/agent/test_agent_workflow.py"
    ],
    "brief": "Write `.github/workflows/bug.yml` so that `tests/ci/workflows/bugs/test_bug_workflow.py` (K01) and `tests/ci/workflows/test_workflow_security.py` pass without changing them. Read them first, then T1.04's reusable agent workflow (the workflow of `.github/workflows/` with `on: workflow_call` running `anthropics/claude-code-action`) for its exact inputs and outputs. Specification pages applied: UC-F25-08 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md), UC-F25-09 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-09-find-the-cause-in-the-code.md), FL-F25-03 steps 1 and 2 (docs/specs/02-functional/f25-devops-agents/flows/fl-f25-03-bugs.md), E-F25-07 (docs/specs/02-functional/f25-devops-agents/data/e-f25-07-reproduction.md), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), BR-F25-01 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md), BR-F25-06 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-06-specs-and-code-studied-first.md), D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md), D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md), the build study (docs/specs/02-functional/f25-devops-agents/build-study.md) and docs/technical/architecture/repository-layout.md (`.github/workflows/` holds the DevOps agents' workflows). Jobs: `prepare` runs on `issues: labeled` only for `USER-REPORTED-BUG`. It reads `.github/agents/bugs/reproduce.md` and `root-cause.md` and fills `{{REQUEST}}` with the issue number, title and body, passed to its step through `env`, never `${{ github.event... }}` in a `run:`. It exposes the prompts as outputs. `reproduce` calls T1.04's reusable workflow with that prompt, `--mcp-config .github/agents/bugs/masked-copy.mcp.json`, the structured result schema `reproduction.schema.json` and allowed tools `mcp__masked-copy`, `Read`, `Grep` and `Glob` only. `root-cause` runs only when the reproduction's outcome is `reproduced`, with the root-cause prompt (filled with the reproduction), `cause.schema.json`, no MCP config and `Read`, `Grep` and `Glob` only. `report` runs once `prepare` passed, whatever the agents' result. It checks out the repository read-only, writes the agents' results to files, runs `python3 .github/scripts/bugs/reproduction_record.py` (with `--root` at the checkout and `--commit` at `github.sha`) and `python3 .github/scripts/bugs/bug_comment.py --repo ${GITHUB_REPOSITORY}`, and uploads the record with `actions/upload-artifact`. It is the only job with `issues: write`. The workflow-level permissions are `contents: read`. Pin every third-party action to a full commit SHA with its `# v<version>` comment, taking the SHAs already used by the repository's workflows where the same action is used. The job writes nothing to the copy and starts no refresh of it: the copy is reached only through the MCP server. If T1.04's reusable workflow lacks an input the job needs (an MCP config, the allowed tools, a structured result), do not change it: report the task blocked and name the missing input. Plan change approved by the person on 2026-12-02 (agent.yml): K08 also owns the shared reusable workflow .github/workflows/agent.yml and its test tests/ci/workflows/agent/test_agent_workflow.py. Add two optional string inputs with an empty default, so every existing caller is unchanged: extra_claude_args (appended to claude_args, for --mcp-config) and result_schema (a path, passed as --json-schema when set). Give the agent the masked-copy MCP address, credential and run only from optional caller inputs and secrets (MASKED_COPY_MCP_URL, MASKED_COPY_MCP_TOKEN, MASKED_COPY_RUN); never write a value in the file, and never put a secret in a with value or a log. Add a test for each new input and for the unchanged behaviour when they are empty. Keep every action pinned to its SHA.",
    "done_when": "`uv run pytest tests/ci/workflows -n 2` passes.",
    "wave": 3
  },
  {
    "id": "K10",
    "title": "Move the bug agents' prompts, schemas and MCP config from .github/agents/bugs/ to .github/prompts/bugs/ (plan change asked by the person)",
    "agent": "implementer",
    "depends_on": [
      "K01",
      "K02",
      "K07",
      "K08",
      "K09"
    ],
    "files": [
      ".github/agents/bugs/",
      ".github/prompts/bugs/",
      ".github/workflows/bug.yml",
      "tests/ci/workflows/bugs/test_bug_workflow.py",
      "tests/ci/workflows/bugs/test_bug_agents.py",
      "docs/technical/operations/devops.md"
    ],
    "brief": "Ticket T1.21 (docs/tickets/T1.21/TICKET.md), plan change approved by the person on 2026-12-02: tests/harness/roles/test_roles_agents.py::test_no_second_set_of_agents_exists forbids a .github/agents/ folder (one set of agents only, .claude/agents), and the repository keeps agent-job prompts in .github/prompts/ (as .github/prompts/triage.md). Move the five files K07 wrote in .github/agents/bugs/ (reproduce.md, root-cause.md, reproduction.schema.json, cause.schema.json, masked-copy.mcp.json) unchanged to .github/prompts/bugs/, and remove the folder .github/agents/ entirely. Update every path that names them: .github/workflows/bug.yml, tests/ci/workflows/bugs/test_bug_workflow.py, tests/ci/workflows/bugs/test_bug_agents.py and docs/technical/operations/devops.md. Change nothing else in those files. Do not change the harness test.",
    "done_when": "No .github/agents/ folder exists; the five files are in .github/prompts/bugs/; grep -rn 'github/agents' .github tests docs/technical prints nothing; uv run pytest tests/harness/roles tests/ci/workflows/bugs tests/ci/workflows/agent -n 2 passes.",
    "wave": 4
  }
]
```

</details>
