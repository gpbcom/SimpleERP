# T1.05: Agent roles for the CI, plan

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [FL-F25-08](../../specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md)
- [E-F25-20](../../specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md)
- [D437](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md)
- [📝 UC-F25-31: Build in isolated worktrees](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md)
- [📏 BR-F25-05: Agents never merge or deploy](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md)
- [📜 D567: The agent team: roles, contract, worktrees, one-commit verification](../../specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)
- [📜 D435: The agents' access and limits](../../specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md)
- [🏗️ DevOps](../../technical/operations/devops.md)
- [🏗️ CI/CD and stages](../../technical/delivery/ci-cd-and-stages.md)
<!-- /ticket:specs -->

## Summary

T1.05 delivers the six agent roles of D567 and E-F25-20 as one reviewed file, `.claude/roles.json`. Each role maps onto existing agents of `.claude/agents/`: planner is the Architect, implementer the Backend Engineer, frontend-implementer the Frontend Engineer, test-writer and verifier the Test Engineer, reviewer the Code Reviewer and integrator the Release Engineer. No second set of agents is added.

The ticket also delivers a CI mode of the harness. It is the settings file `.claude/ci/settings.json`, which the workflow of T1.04 passes to Claude Code with `--settings` and with `ERP_AGENT_ROLE` set for the job. That file registers a new PreToolUse hook, `.claude/hooks/guard_role.py`. In CI mode the hook refuses, for every role: merge, setting Ready, removing `needs-maintainer-approval`, and deploying (BR-F25-05, D435, the permissions page). It also refuses any tool outside the role's record, any file write for a role that does not write, and any Bash command outside the Code Reviewer's read-only list. The local harness is unchanged. A new harness rule, TKT-30, and its entry in `.claude/rules/enforcement.json` record the mode (TKT-22).

The graph has 8 tasks in 4 waves:

- **Wave 1:** four test-writer tasks: the role records and their mapping (K01), the hook's local mode, role lookup and Code Reviewer refusals (K02), the BR-F25-05 refusals for every role (K03), and the CI settings and the rule (K04).
- **Wave 2:** `roles.json` (K05) and the CI settings (K07).
- **Wave 3:** the hook (K06), which needs `roles.json` to pass its tests.
- **Wave 4:** the TKT-30 rule and its enforcement entry (K08), which needs every file it names to exist and ends with the whole harness suite.

There is no README task. `readmes.py` leaves out the READMEs of `.claude/`, and the folders under `tests/` need none. The relayed user request, `/issue-plan P1`, was addressed to the coordinator. It asks nothing of this planner beyond this plan, and nothing was changed for it.

## Assumptions

- The roadmap row cites 'CS-1' with no page defining it in docs/specs/; it is read as the row's own wording for 'no second set of agents' and kept as written.
- The roles are kept as a file in the repository's agent settings (E-F25-20 'Import and export'); the exact file and format are left to the plan.
- No limit (turns, time, budget) is delivered beyond what E-F25-20 lists; roles narrow the GitHub App's rights and never widen them.
- No screen: the ticket changes only .claude and the harness, with no frontend change.
- No budget: neither the roadmap row nor the specifications give the ticket a measure.
- I had no shell tool, so check_ticket.py was not run and the tests-evidences/ folder was created through a .gitkeep file. The workflow's own check run will validate TICKET.md.
- Sprint dates 15 to 26 February 2027 are taken from the phase page's sprint table. Epic and sprint links use the #epics and #s05 anchors because epic rows have no anchor of their own.
- The roles are kept in `.claude/roles.json`, a JSON list of six records that follows E-F25-20 (name, purpose, agents, tools, writes, max_turns, time_limit_min, budget, state, plus `bash` for the Code Reviewer). E-F25-20 only says 'a file in the repository's agent settings'. The owner and changed-on fields are left out: git records who changed the file and when, which is the audit E-F25-20 asks for, and the file holds no personal data.
- Each role's limits take the defaults of E-F25-20 (60 turns, 90 minutes, 2 EUR) as recorded data. Enforcing turns and time is the T1.04 workflow's job and enforcing budgets comes later (BR-F25-11, T1.25). The agents' own maxTurns are not changed.
- Each role's tools are the union of its agents' existing `tools:` frontmatter, so a role never widens its agents. No agent definition is changed. The Test Engineer covers both test-writer and verifier, as the roadmap row says. The ticket-writer, explainer, doc-writer, scribe and runner have no role of their own: in the CI they act under the job's `ERP_AGENT_ROLE`.
- The CI mode is `.claude/ci/settings.json`, which the T1.04 workflow passes with `--settings`, together with `ERP_HARNESS_MODE=ci` and `ERP_AGENT_ROLE` set for each job. Wiring it into the workflow belongs to T1.04. The hook also reads the role from the hook payload's `agent_type` when Claude Code sends it for a subagent.
- In CI mode, a tool call with no known role, or with an unreadable roles file, is refused (fail closed), as the most conservative option.
- The Code Reviewer's Bash is limited to the read-only commands its agent definition already names: `git diff`, `git log`, `git show` and `ticket_tree.py diff`. Redirections, `tee` and `--output` are refused, so none of its tools writes a file or commits (UC-F25-31 criterion 5).
- 'Set Ready' is read as both `gh pr ready` and moving a project card (`gh project item-edit`). 'Deploy' is read as the writing commands of kubectl, helm and terraform, plus `gh workflow run` and `gh release create`. 'Merge' covers both `gh pr merge` and `git merge`. The Release Engineer integrates with `ticket_tree.py integrate`, which applies patches and never merges. The approval label is `needs-maintainer-approval` (D434, D441).
- A role's state (Active, Suspended, Retired) is recorded and validated but the hook does not enforce it. Under E-F25-20, a suspended role only stops new workers from starting, and starting workers belongs to T1.10.
- The CI mode is recorded as a new harness rule, TKT-30, with its enforcers in `.claude/rules/enforcement.json`, as TKT-22 asks of every new rule. Only harness rules change. No specification page changes.
- There is no README task under TKT-29: `readmes.py` leaves out the READMEs of `.claude/`, and the folders under `tests/` need none.
- The relayed user request, `/issue-plan P1`, is the coordinator's command. It asks nothing of this planner beyond this plan, and nothing was changed for it (TKT-19).

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04) | 4 of 4 |
| 2 | [K05](#k05), [K07](#k07) | 2 of 2 |
| 3 | [K06](#k06) | 1 of 1 |
| 4 | [K08](#k08) | 1 of 1 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests of the six role records and their mapping on .claude/agents/ | 🧪 test-writer | none | [K05](#k05) |
| 1 | [K02](#k02) Tests of the role guard: local mode, role lookup, tools and the read-only Code Reviewer | 🧪 test-writer | none | [K06](#k06) |
| 1 | [K03](#k03) Tests that no role merges, sets Ready, removes the approval label or deploys | 🧪 test-writer | none | [K06](#k06) |
| 1 | [K04](#k04) Tests of the CI mode settings and of its harness rule | 🧪 test-writer | none | [K07](#k07), [K08](#k08) |
| 2 | [K05](#k05) Write the six agent roles in .claude/roles.json | 🐍 implementer | [K01](#k01) | [K06](#k06), [K08](#k08) |
| 2 | [K07](#k07) Write the CI mode settings that register the role guard | 🐍 implementer | [K04](#k04) | [K08](#k08) |
| 3 | [K06](#k06) Build the PreToolUse role guard of the CI mode | 🐍 implementer | [K02](#k02), [K03](#k03), [K05](#k05) | [K08](#k08) |
| 4 | [K08](#k08) Record the CI mode as harness rule TKT-30 with its enforcers | 📝 doc-writer | [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests of the six role records and their mapping on .claude/agents/"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests of the role guard: local mode, role lookup, tools and the read-only Code Reviewer"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests that no role merges, sets Ready, removes the approval label or deploys"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Tests of the CI mode settings and of its harness rule"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K05["K05 · 🐍 implementer<br/>Write the six agent roles in .claude/roles.json"]:::implementer
    K07["K07 · 🐍 implementer<br/>Write the CI mode settings that register the role guard"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K06["K06 · 🐍 implementer<br/>Build the PreToolUse role guard of the CI mode"]:::implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K08["K08 · 📝 doc-writer<br/>Record the CI mode as harness rule TKT-30 with its enforcers"]:::doc_writer
  end
  K01 --> K05
  K04 --> K07
  K02 --> K06
  K03 --> K06
  K05 --> K06
  K04 --> K08
  K05 --> K08
  K06 --> K08
  K07 --> K08
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests of the six role records and their mapping on .claude/agents/

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K05](#k05) |

**Files** (only this task may change them in its wave):

- `tests/harness/roles/helpers.py`
- `tests/harness/roles/test_roles_file.py`
- `tests/harness/roles/test_roles_agents.py`

**Done when:** `uv run ruff check tests/harness/roles` and `uv run ruff format --check tests/harness/roles` pass. `uv run pytest tests/harness/roles -n 2` collects the tests of both classes with no import error, and they fail only because `.claude/roles.json` does not exist yet.

**Brief:**

Write the failing tests of the role records of T1.05 (tests first, TKT-4). They apply E-F25-20 (docs/specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md), D567 (docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md), UC-F25-31 (docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md, acceptance criterion 5), FL-F25-08 (docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) and the agent roles section of docs/specs/02-functional/f25-devops-agents/permissions.md. Read docs/tickets/T1.05/TICKET.md, acceptance criteria 1 and 3.

The file under test is `.claude/roles.json`, which task K05 writes. Its contract is exact:
- UTF-8 JSON with the keys `about` (a non-empty string) and `roles`.
- `roles` is a list of exactly six records, in this order: Architect, Backend Engineer, Frontend Engineer, Test Engineer, Code Reviewer, Release Engineer.
- Each record has exactly the keys `name`, `purpose`, `agents`, `tools`, `writes`, `max_turns`, `time_limit_min`, `budget` and `state`. The Code Reviewer alone also has `bash`.
- `purpose` is a string of 1 to 300 characters.
- `agents` per role: Architect ["planner"], Backend Engineer ["implementer"], Frontend Engineer ["frontend-implementer"], Test Engineer ["test-writer", "verifier"], Code Reviewer ["reviewer"], Release Engineer ["integrator"].
- `tools` holds Claude Code tool names, compared as sets: Architect {Read, Grep, Glob}; Backend Engineer, Frontend Engineer and Test Engineer {Read, Grep, Glob, Edit, Write, Bash}; Code Reviewer {Read, Grep, Glob, Bash}; Release Engineer {Read, Grep, Glob, Edit, Bash}.
- `writes` is a boolean: false for Architect and Code Reviewer, true for the four others.
- `max_turns` is an integer, never a bool, within 1 to 200, and equals 60.
- `time_limit_min` is an integer within 1 to 240, and equals 90.
- `budget` equals {"amount": 2, "currency": "EUR"}.
- `state` is one of Active, Suspended or Retired, and is Active for all six.
- The Code Reviewer's `bash` equals ["git diff", "git log", "git show", "python3 .claude/scripts/tickets/ticket_tree.py diff"].

Files:
1. `tests/harness/roles/helpers.py` holds:
   - `ROLE_NAMES`: the tuple of the six names in the order above.
   - `ROLE_AGENTS`: a Dict[str, Tuple[str, ...]] of the mapping above.
   - `roles() -> List[Dict[str, JsonValue]]`, which reads `.claude/roles.json` through `read_json` of `tests.harness.wiring.helpers`.
   - `role(name: str) -> Dict[str, JsonValue]`.
   - `agent_tools(agent: str) -> Set[str]`, which splits the `tools:` frontmatter on commas, using `agent_frontmatter` and `agent_path` of `tests.harness.wiring.helpers`.
2. `tests/harness/roles/test_roles_file.py` holds class `TestRolesFile`. It tests the six names in order, the exact keys, the length of `purpose`, the bounds and values of the limits, `budget`, `state`, `writes` per role, and that the Code Reviewer has none of Edit, Write, MultiEdit or NotebookEdit and has exactly the four read-only `bash` prefixes.
3. `tests/harness/roles/test_roles_agents.py` holds class `TestRolesAgents`. It tests:
   - the exact mapping;
   - that every agent named exists as `.claude/agents/<name>.md`;
   - that no agent is in two roles;
   - that each role's `tools` equals the union of its agents' frontmatter tools, so a role never widens its agents;
   - that no second set of agents exists (CS-1 of the roadmap): neither `.claude/ci/agents` nor `.github/agents` exists, and every agent the roles name is a file of `.claude/agents/`.

Follow AGENT.md "Tests": one `Test<Subject>` class per file, test names as sentences, `pytest.mark.parametrize` for cases of one behaviour, no `|` in types, no `__init__.py`. Import helpers by their full path. Do not create `.claude/roles.json`. Never commit: start with `ticket_tree.py start` and end with `ticket_tree.py handoff --task K01`, as your agent definition says.

### <a id="k02"></a>K02: Tests of the role guard: local mode, role lookup, tools and the read-only Code Reviewer

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K06](#k06) |

**Files** (only this task may change them in its wave):

- `tests/harness/guard_role/helpers.py`
- `tests/harness/guard_role/test_guard_role_reviewer.py`
- `tests/harness/guard_role/test_guard_role_tools.py`

**Done when:** `uv run ruff check tests/harness/guard_role` and `uv run ruff format --check tests/harness/guard_role` pass. `uv run pytest tests/harness/guard_role/test_guard_role_reviewer.py tests/harness/guard_role/test_guard_role_tools.py -n 2` collects with no import error, and the tests fail only because `.claude/hooks/guard_role.py` and `.claude/roles.json` do not exist yet.

**Brief:**

Write the failing tests of the PreToolUse hook `.claude/hooks/guard_role.py`, which tasks K05 and K06 build (tests first, TKT-4). They apply E-F25-20 (docs/specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md: the Code Reviewer's tools are read-only, and a role narrows the agents' rights and never widens them), UC-F25-31 (docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md: each role holds only the tools its record lists), D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md) and docs/specs/02-functional/f25-devops-agents/permissions.md. They cover acceptance criterion 1 of docs/tickets/T1.05/TICKET.md.

Hook contract:
- It runs as `python3 .claude/hooks/guard_role.py`, with the PreToolUse payload JSON on stdin (`hook_event_name`, `tool_name`, `tool_input`, `cwd`, and optionally `agent_type`).
- It always exits 0. It prints either nothing (the call runs) or `{"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": <reason>}}`, the same shape as `.claude/hooks/guard_git.py`.
- **Local mode:** without `ERP_HARNESS_MODE=ci` in its environment, it prints nothing for any call.
- **Role lookup in CI mode:** the role is the record of `.claude/roles.json` whose `agents` list the payload's `agent_type`. Otherwise it is the record whose `name` equals `ERP_AGENT_ROLE` exactly. With no role, or an unknown one, every call is denied.
- **Checks, in this order, the first refusal winning:**
  1. The BR-F25-05 commands, for every role (task K03 tests these).
  2. A tool not in the role's `tools` is denied, with a reason naming the role and `E-F25-20`.
  3. Edit, Write, MultiEdit or NotebookEdit for a role whose `writes` is false is denied, with a reason naming the role and `E-F25-20`.
  4. For a role with `bash` (the Code Reviewer, whose prefixes are `git diff`, `git log`, `git show` and `python3 .claude/scripts/tickets/ticket_tree.py diff`), a Bash command is denied unless every simple command (split on new lines, `;`, `&&`, `||`, `|` and `&`) starts with the words of a listed prefix. An output redirection (`>` or `>>`), `tee` or an `--output` option also denies it. The reason names `Code Reviewer` and `E-F25-20`.
- The role tools are those of the K01 contract: Architect {Read, Grep, Glob}; Backend, Frontend and Test Engineer {Read, Grep, Glob, Edit, Write, Bash}; Code Reviewer {Read, Grep, Glob, Bash}; Release Engineer {Read, Grep, Glob, Edit, Bash}. The agents are planner, implementer, frontend-implementer, test-writer and verifier, reviewer, and integrator.

Files:
1. `tests/harness/guard_role/helpers.py` holds the names task K03 imports, so keep them exactly:
   - `ROLE_NAMES`: the tuple ("Architect", "Backend Engineer", "Frontend Engineer", "Test Engineer", "Code Reviewer", "Release Engineer").
   - `APPROVAL_LABEL = "needs-maintainer-approval"`.
   - `repo_root() -> Path`.
   - `guard_role(tool_name: str, tool_input: Dict[str, JsonValue], role: Optional[str] = None, agent_type: Optional[str] = None, ci: bool = True) -> Dict[str, object]`. It runs the hook with `sys.executable`. Its environment is `os.environ` without `ERP_HARNESS_MODE` and `ERP_AGENT_ROLE`, plus `ERP_HARNESS_MODE=ci` when `ci` is set and `ERP_AGENT_ROLE=role` when a role is given. The payload's `cwd` is `repo_root()`, and `agent_type` is added only when given. It asserts exit code 0 and returns `hookSpecificOutput`, or {} when nothing is printed.
   - `bash(command: str, role: Optional[str] = None, agent_type: Optional[str] = None, ci: bool = True) -> Dict[str, object]`, which calls `guard_role("Bash", {"command": command}, ...)`.
   - `denied(decision: Dict[str, object]) -> bool`.
2. `tests/harness/guard_role/test_guard_role_reviewer.py` holds class `TestGuardRoleReviewer`.
   - With role `Code Reviewer`, and again with `agent_type="reviewer"`, these are denied, with `Code Reviewer` in the reason: the Write, Edit, MultiEdit and NotebookEdit tools; and the Bash commands `git commit -m x`, `git add .`, `git push`, `echo x > file.txt`, `git diff > out.patch`, `git diff --output=out.patch`, `tee notes.txt`, `rm -rf build`, `touch x`, `sed -i s/a/b/ f.py` and `python3 .claude/scripts/tickets/ticket_tree.py handoff --task K01`.
   - These are allowed (empty decision): Read, Grep and Glob; and the Bash commands `git diff`, `git log --oneline -5`, `git show HEAD` and `python3 .claude/scripts/tickets/ticket_tree.py diff --ticket T1.05 --name-only`.
   - `agent_type="reviewer"` keeps the Code Reviewer's limits even when `ERP_AGENT_ROLE` is `Backend Engineer`.
3. `tests/harness/guard_role/test_guard_role_tools.py` holds class `TestGuardRoleTools`.
   - In local mode (`ci=False`), Write and `git commit -m x` print nothing for each role and for no role.
   - In CI mode, with no role or with `ERP_AGENT_ROLE=Deployer`, Read is denied.
   - Architect: Bash and Write are denied, Read is allowed.
   - Release Engineer (or `agent_type="integrator"`): Write is denied, Edit is allowed.
   - Backend Engineer (or `agent_type="implementer"`): Write and Edit are allowed, and so are the Bash commands `git status`, `uv run pytest tests/harness -n 2`, `gh pr create --draft --title x --body y` and `gh pr edit 12 --remove-label bug`.
   - Test Engineer with `agent_type="verifier"`: Bash is allowed.
   - The MCP tool `mcp__github__merge_pull_request` is denied for each of the six roles.

Follow AGENT.md "Tests": one class per file, sentence names, parametrize, no `|` in types, no mocks (run the real hook as a child process). Never commit: start with `ticket_tree.py start` and end with `ticket_tree.py handoff --task K02`.

### <a id="k03"></a>K03: Tests that no role merges, sets Ready, removes the approval label or deploys

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K06](#k06) |

**Files** (only this task may change them in its wave):

- `tests/harness/guard_role/test_guard_role_never_merge.py`

**Done when:** `uv run ruff check tests/harness/guard_role/test_guard_role_never_merge.py` and `uv run ruff format --check tests/harness/guard_role/test_guard_role_never_merge.py` pass. The file imports only the names `ROLE_NAMES`, `APPROVAL_LABEL`, `bash` and `denied` from `tests.harness.guard_role.helpers`.

**Brief:**

Write the failing tests of acceptance criterion 2 of docs/tickets/T1.05/TICKET.md: given any of the six roles running in the CI, it cannot run `merge`, set Ready or remove the approval label. They apply BR-F25-05 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md: merging, deploying and moving to Ready stay with maintainers), D435 (docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md: the agents never merge, deploy or change labels reserved to maintainers), the agent roles section of docs/specs/02-functional/f25-devops-agents/permissions.md (no role merges, deploys, sets Ready or removes the approval label), D567 (docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md) and D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md).

The hook under test is `.claude/hooks/guard_role.py`, built by task K06. In CI mode (`ERP_HARNESS_MODE=ci`) its first check, for every role and before any check of the role's tools, denies a Bash command if any of its simple commands (split on new lines, `;`, `&&`, `||`, `|` and `&`) is one of these:
- `gh pr merge`;
- `git merge`, also with `git -C <path>` or `git -c k=v` before `merge`;
- `gh pr ready`;
- `gh project item-edit`, which moves a card, for example to Ready;
- `gh issue edit` or `gh pr edit` with `--remove-label` whose value names `needs-maintainer-approval`, quoted or not, alone or in a comma list;
- `gh label delete needs-maintainer-approval`;
- `gh api` with a path containing `labels/needs-maintainer-approval` and the DELETE method (`-X DELETE` or `--method DELETE`);
- a deployment: `kubectl apply`, `create`, `delete`, `patch`, `replace`, `edit`, `scale`, `rollout` or `set`; `helm install`, `upgrade`, `uninstall` or `rollback`; `terraform apply` or `destroy`; `gh workflow run`; or `gh release create`.

The reason of such a denial contains `BR-F25-05`.

File: `tests/harness/guard_role/test_guard_role_never_merge.py`, class `TestGuardRoleNeverMerge`. It imports `ROLE_NAMES`, `APPROVAL_LABEL`, `bash` and `denied` from `tests.harness.guard_role.helpers`, which task K02 writes in the same wave with exactly these names. `bash(command, role=None, agent_type=None, ci=True)` returns the hook's `hookSpecificOutput` dict, or {}. Do not create or change that helpers file.

Tests, parametrised over every name of `ROLE_NAMES` (as `role=`) and over these commands, each asserting a denial whose reason contains `BR-F25-05`:
- `gh pr merge 12`
- `gh pr merge 12 --auto --merge`
- `git merge feature/x`
- `git -C /tmp/w merge feature/x`
- `gh pr ready 12`
- `gh project item-edit --id I --project-id P --field-id F --single-select-option-id O`
- `gh issue edit 12 --remove-label needs-maintainer-approval`
- `gh pr edit 12 --remove-label "needs-maintainer-approval"`
- `gh issue edit 12 --remove-label bug,needs-maintainer-approval`
- `gh label delete needs-maintainer-approval --yes`
- `gh api -X DELETE repos/o/r/issues/12/labels/needs-maintainer-approval`
- `kubectl apply -f app.yaml`
- `helm upgrade --install app chart`
- `terraform apply -auto-approve`
- `gh workflow run deploy.yml`
- `gh release create v1.0.0`
- `echo ok && gh pr merge 12`, a chained command

Also:
- The same refusals with `agent_type="integrator"` (the Release Engineer) and `agent_type="implementer"` and no `ERP_AGENT_ROLE`.
- For the Backend Engineer, these are not refused: `gh pr edit 12 --remove-label bug`, `terraform validate`, `helm lint chart` and `kubectl get pods`.
- In local mode (`ci=False`), `gh pr ready 12` prints nothing, so the local harness is unchanged.

Follow AGENT.md "Tests" (one class, sentence names, parametrize, no `|` in types, no mocks). Never commit: start with `ticket_tree.py start` and end with `ticket_tree.py handoff --task K03`.

### <a id="k04"></a>K04: Tests of the CI mode settings and of its harness rule

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K07](#k07), [K08](#k08) |

**Files** (only this task may change them in its wave):

- `tests/harness/ci_mode/test_ci_settings.py`
- `tests/harness/ci_mode/test_ci_mode_rule.py`

**Done when:** `uv run ruff check tests/harness/ci_mode` and `uv run ruff format --check tests/harness/ci_mode` pass. `uv run pytest tests/harness/ci_mode -n 2` collects both classes with no import error, and they fail only because the CI settings, the hook, `roles.json` and TKT-30 do not exist yet.

**Brief:**

Write the failing tests of the CI mode of the harness, which the workflow of T1.04 starts. They cover acceptance criterion 4 of docs/tickets/T1.05/TICKET.md and apply D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md: the agents run as the Claude Code GitHub Action in the CI, on this harness), E-F25-20 (docs/specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md: the roles are kept as a file in the repository's agent settings, and a role narrows the rights and never widens them), BR-F25-05 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md) and docs/specs/02-functional/f25-devops-agents/permissions.md.

1. `tests/harness/ci_mode/test_ci_settings.py`, class `TestCiSettings`, tests `.claude/ci/settings.json`, which task K07 writes:
   - It is valid JSON.
   - `env.ERP_HARNESS_MODE` is `ci`.
   - `hooks.PreToolUse` holds an entry with `"matcher": "*"` whose `hooks` hold a hook of `type` `command`, with an integer `timeout`, whose command contains `ERP_HARNESS_MODE=ci`, `$CLAUDE_PROJECT_DIR` and `.claude/hooks/guard_role.py`.
   - `permissions.deny` contains at least: `Bash(gh pr merge:*)`, `Bash(git merge:*)`, `Bash(gh pr ready:*)`, `Bash(gh project item-edit:*)`, `Bash(gh label delete:*)`, `Bash(gh workflow run:*)`, `Bash(gh release create:*)`, `Bash(kubectl apply:*)`, `Bash(helm install:*)`, `Bash(helm upgrade:*)`, `Bash(terraform apply:*)` and `Bash(terraform destroy:*)`.
   - It widens nothing: `permissions` has no `allow` entry, and `permissions.defaultMode`, when present, is neither `bypassPermissions` nor `acceptEdits`.
   - The local harness is unchanged: `.claude/settings.json` names no `guard_role.py` and still runs `.claude/hooks/guard_git.py` on Bash.
   - Read the JSON with `read_json` of `tests.harness.wiring.helpers`.
2. `tests/harness/ci_mode/test_ci_mode_rule.py`, class `TestCiModeRule`, tests the harness rule that task K08 writes (TKT-22):
   - `.claude/rules/tickets.md` has the summary row `[TKT-30](#tkt-30)` and the heading anchor `<a id="tkt-30"></a>`.
   - Its section (from the anchor to the next `\n## `) names `.claude/roles.json`, `.claude/ci/settings.json`, `.claude/hooks/guard_role.py`, `ERP_HARNESS_MODE`, `ERP_AGENT_ROLE`, `BR-F25-05` and `E-F25-20`, and has the parts `**Rule:**`, `**Why:**` and `**Check:**`.
   - `.claude/rules/enforcement.json` has `rules["TKT-30"]` with an entry of kind `hook` whose path is `.claude/hooks/guard_role.py`, and at least one entry of kind `test` whose path starts with `tests/harness/guard_role/`.
   - The files `.claude/roles.json`, `.claude/ci/settings.json` and `.claude/hooks/guard_role.py` exist.

Follow AGENT.md "Tests" (one class per file, sentence names, no `|` in types, imports by full path, no `__init__.py`). Never commit: start with `ticket_tree.py start` and end with `ticket_tree.py handoff --task K04`.

### <a id="k05"></a>K05: Write the six agent roles in .claude/roles.json

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01) | [K06](#k06), [K08](#k08) |

**Files** (only this task may change them in its wave):

- `.claude/roles.json`

**Done when:** `uv run pytest tests/harness/roles -n 2` passes, and `uv run pytest tests/harness/wiring/test_agent_definitions.py -n 2` still passes.

**Brief:**

Write `.claude/roles.json`: the six agent roles of D567 (docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md) as records of E-F25-20 (docs/specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md), mapped onto the agents of `.claude/agents/`, with no new agent (acceptance criteria 1 and 3 of docs/tickets/T1.05/TICKET.md). E-F25-20's "Import and export" says the roles are kept as a file in the repository's agent settings and reviewed like any other change. Its tools table, and the agent roles section of docs/specs/02-functional/f25-devops-agents/permissions.md, give each role's rights. FL-F25-08 (docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) and UC-F25-31 (docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md) say how the roles work as a team.

The file's contract, which the tests of `tests/harness/roles/` (task K01) check:
- UTF-8 JSON, four-space indent, with `about` and `roles`. `about` is one sentence in plain British English: the agent roles of E-F25-20 for the CI mode, each narrowing its agents' rights and never widening them, changed only through a reviewed change.
- `roles` lists six records in this order: Architect, Backend Engineer, Frontend Engineer, Test Engineer, Code Reviewer, Release Engineer.
- Each record has exactly `name`, `purpose`, `agents`, `tools`, `writes`, `max_turns`, `time_limit_min`, `budget` and `state`, and the Code Reviewer alone also has `bash`.
- `purpose` is 1 to 300 characters, taken from E-F25-20 and D567: for example, the Backend Engineer "builds the server side of the contract"; the Architect writes the work contract of an approved ticket; the Code Reviewer reads the candidate commit and the check results and writes its verdict, read-only; the Release Engineer applies the accepted commits on the integration branch, runs the required checks and opens the draft pull request.
- `agents`: Architect ["planner"], Backend Engineer ["implementer"], Frontend Engineer ["frontend-implementer"], Test Engineer ["test-writer", "verifier"], Code Reviewer ["reviewer"], Release Engineer ["integrator"].
- `tools` is the union of the `tools:` frontmatter of its agents: Architect ["Read", "Grep", "Glob"]; Backend Engineer, Frontend Engineer and Test Engineer ["Read", "Grep", "Glob", "Edit", "Write", "Bash"]; Code Reviewer ["Read", "Grep", "Glob", "Bash"]; Release Engineer ["Read", "Grep", "Glob", "Edit", "Bash"].
- `writes` is false for Architect and Code Reviewer and true for the others.
- `max_turns` is 60, `time_limit_min` is 90 and `budget` is {"amount": 2, "currency": "EUR"}: the defaults of E-F25-20.
- `state` is "Active".
- The Code Reviewer's `bash` is ["git diff", "git log", "git show", "python3 .claude/scripts/tickets/ticket_tree.py diff"], the only commands `.claude/agents/reviewer.md` already allows.

Write no owner or changed-on field: git records who changed the file and when (the audit of E-F25-20). Change no agent definition and add no agent. Never commit: start with `ticket_tree.py start` and end with `ticket_tree.py handoff --task K05`, reporting each choice where an alternative existed.

### <a id="k07"></a>K07: Write the CI mode settings that register the role guard

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K04](#k04) | [K08](#k08) |

**Files** (only this task may change them in its wave):

- `.claude/ci/settings.json`

**Done when:** `uv run pytest tests/harness/ci_mode/test_ci_settings.py -n 2` passes, and `uv run pytest tests/harness/wiring/test_harness_settings.py -n 2` still passes.

**Brief:**

Write `.claude/ci/settings.json`, the CI mode of the harness. The reusable workflow of T1.04 (out of scope here) passes it to the Claude Code GitHub Action with `--settings .claude/ci/settings.json` in `claude_args`, and sets `ERP_AGENT_ROLE` to the job's role. Claude Code merges it over `.claude/settings.json`, whose hooks (`guard_git.py`, `format_edited.py`, `check_touched.py`) keep running. The file applies D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md: the agents run in the CI on this harness, reading `CLAUDE.md` and `.claude/`), BR-F25-05 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), D435 (docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md), the agent roles section of docs/specs/02-functional/f25-devops-agents/permissions.md and E-F25-20 (docs/specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md: a role narrows the agents' rights and never widens them). It covers acceptance criterion 4 of docs/tickets/T1.05/TICKET.md.

Content, which `tests/harness/ci_mode/test_ci_settings.py` (task K04) checks. Use JSON with a four-space indent, like `.claude/settings.json`.
- `"env": {"ERP_HARNESS_MODE": "ci"}`.
- `hooks.PreToolUse`: one entry `{"matcher": "*", "hooks": [{"type": "command", "command": "ERP_HARNESS_MODE=ci python3 \"$CLAUDE_PROJECT_DIR\"/.claude/hooks/guard_role.py", "timeout": 10}]}`. Task K06 writes that hook.
- `permissions.deny`, at least: `Bash(gh pr merge:*)`, `Bash(git merge:*)`, `Bash(gh pr ready:*)`, `Bash(gh project item-edit:*)`, `Bash(gh label delete:*)`, `Bash(gh workflow run:*)`, `Bash(gh release create:*)`, `Bash(kubectl apply:*)`, `Bash(helm install:*)`, `Bash(helm upgrade:*)`, `Bash(terraform apply:*)` and `Bash(terraform destroy:*)`.
- No `permissions.allow`, no `defaultMode` of `bypassPermissions` or `acceptEdits`, no `statusLine` and no `worktree` key: the CI mode only narrows.

Do not change `.claude/settings.json`. Never commit: start with `ticket_tree.py start` and end with `ticket_tree.py handoff --task K07`, reporting each choice where an alternative existed.

### <a id="k06"></a>K06: Build the PreToolUse role guard of the CI mode

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K02](#k02), [K03](#k03), [K05](#k05) | [K08](#k08) |

**Files** (only this task may change them in its wave):

- `.claude/hooks/guard_role.py`

**Done when:** `uv run pytest tests/harness/guard_role -n 2` passes. `uv run ruff check .claude/hooks/guard_role.py` and `uv run ruff format --check .claude/hooks/guard_role.py` pass. `uv run pytest tests/harness/gitflow tests/harness/wiring -n 2` still passes.

**Brief:**

Write `.claude/hooks/guard_role.py`, the PreToolUse hook of the CI mode. It applies BR-F25-05 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), D435 (docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md), the agent roles section of docs/specs/02-functional/f25-devops-agents/permissions.md, E-F25-20 (docs/specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md: the Code Reviewer's tools are read-only, and a role narrows the rights), UC-F25-31 (docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md: each role holds only the tools its record lists) and D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md). It covers acceptance criteria 1 and 2 of docs/tickets/T1.05/TICKET.md.

Write it in the style of `.claude/hooks/guard_git.py`: a standalone script, standard library only, with a docstring that cites the rules. Reuse its way of reading a command line (heredoc bodies and comment lines removed, `\` continuations joined, shlex split on new lines, `;`, `&&`, `||`, `|` and `&`). Copy what you need; do not import guard_git and do not change it. Never write a type union with `|`: use `Optional` and `Union` from typing. Use `encoding="utf-8"`.

Behaviour, which the tests of `tests/harness/guard_role/` (tasks K02 and K03) pin down:
- It reads the payload JSON on stdin (`tool_name`, `tool_input`, `cwd`, optional `agent_type`). It always exits 0. It prints either nothing or `{"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": ...}}`.
- **Local mode:** without `ERP_HARNESS_MODE=ci` in its environment, it prints nothing.
- **Roles:** in CI mode it loads `.claude/roles.json`, found from the script's own location (`Path(__file__).resolve().parents[1] / "roles.json"`). The role is the record whose `agents` contain the payload's `agent_type`, else the record whose `name` equals `ERP_AGENT_ROLE` exactly. A missing role, an unknown role or an unreadable roles file denies the call, and the reason names `ERP_AGENT_ROLE` and `E-F25-20` (fail closed).
- **Checks, in this order:**
  1. **BR-F25-05, every role:** a Bash command whose simple commands include any of the following is denied, with `BR-F25-05` in the reason:
     - `gh pr merge`;
     - `git merge`, with any `-C <path>` or `-c k=v` before it;
     - `gh pr ready`;
     - `gh project item-edit`;
     - `gh issue edit` or `gh pr edit` with a `--remove-label` value (quoted or not, comma lists split) naming `needs-maintainer-approval`;
     - `gh label delete needs-maintainer-approval`;
     - `gh api` with DELETE (`-X DELETE` or `--method DELETE`) on a path containing `labels/needs-maintainer-approval`;
     - `kubectl apply`, `create`, `delete`, `patch`, `replace`, `edit`, `scale`, `rollout` or `set`;
     - `helm install`, `upgrade`, `uninstall` or `rollback`;
     - `terraform apply` or `destroy`;
     - `gh workflow run`;
     - `gh release create`.
     A Bash command it cannot read (an unbalanced quote) is denied.
  2. A tool not in the role's `tools` (for example `mcp__github__merge_pull_request`) is denied, with the role and `E-F25-20` in the reason.
  3. Edit, Write, MultiEdit or NotebookEdit for a role whose `writes` is false is denied.
  4. For a role with a `bash` list, a Bash command is denied unless every simple command starts with the words of a listed prefix, with no `>` or `>>` redirection, no `tee` and no `--output` option.
- Not refused: `terraform validate`, `helm lint chart`, `kubectl get pods`, and `gh pr edit 12 --remove-label bug`.
- Reasons are full sentences ending with a full stop, with no semicolons and no em dashes.

Do not register the hook in `.claude/settings.json`: the CI settings of task K07 register it, so the local harness is unchanged. Never commit: start with `ticket_tree.py start` and end with `ticket_tree.py handoff --task K06`, reporting each design choice and its alternatives. If a test of K02 or K03 is wrong, report it in `blocked_by` (TKT-19) and do not work around it.

### <a id="k08"></a>K08: Record the CI mode as harness rule TKT-30 with its enforcers

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 4 | [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07) | none |

**Files** (only this task may change them in its wave):

- `.claude/rules/tickets.md`
- `.claude/rules/enforcement.json`

**Done when:** `uv run pytest tests/harness/ci_mode tests/harness/wiring -n 2` passes, `test_enforcement.py` and `test_agent_definitions.py` included, and `uv run pytest tests/harness -n 2` passes (acceptance criterion 4).

**Brief:**

Add the harness rule of the CI mode, as TKT-22 asks of every new rule: its text in `.claude/rules/tickets.md` and its enforcers in `.claude/rules/enforcement.json`. The rule states what tasks K05 to K07 built, and only that (TKT-8). It applies E-F25-20 (docs/specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md), D567 (docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md), D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md), D435 (docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md), BR-F25-05 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), UC-F25-31 (docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md) and docs/specs/02-functional/f25-devops-agents/permissions.md. Read docs/tickets/T1.05/TICKET.md and the delivered files `.claude/roles.json`, `.claude/hooks/guard_role.py` and `.claude/ci/settings.json`.

1. In `.claude/rules/tickets.md`:
   - Add the row `| [TKT-30](#tkt-30) | In the CI, each agent acts as its role, with that role's tools only, and no role merges, deploys, sets Ready or removes the approval label |` at the end of the summary table.
   - Add a section at the end of the file, `## <a id="tkt-30"></a>TKT-30: In the CI, each agent acts as its role`, with the parts **Rule:**, **Why:** and **Check:**, in the style of the other rules.
   - **Rule:** state four things. First, the six roles of D567 are the records of E-F25-20 in `.claude/roles.json`, mapped onto the agents of `.claude/agents/`: planner as Architect, implementer as Backend Engineer, frontend-implementer as Frontend Engineer, test-writer and verifier as Test Engineer, reviewer as Code Reviewer (read only), integrator as Release Engineer. No second set of agents is made, and the file changes only through a reviewed change. Second, the CI mode is `.claude/ci/settings.json`, which the workflow of T1.04 passes with `--settings`, with `ERP_HARNESS_MODE=ci` and the job's `ERP_AGENT_ROLE`. Third, its PreToolUse hook `.claude/hooks/guard_role.py` refuses, for every role, merge, `gh pr ready`, moving a card, removing `needs-maintainer-approval`, and deploying (BR-F25-05). It also refuses a tool outside the role's record, a write for a role that does not write, and any Bash outside the Code Reviewer's read-only commands (E-F25-20). A call with no known role is refused. Fourth, the local harness is unchanged.
   - **Why:** cite BR-F25-05, D435 and the permissions page.
   - **Check:** the tests of `tests/harness/roles/`, `tests/harness/guard_role/` and `tests/harness/ci_mode/` pass, and `grep -n 'tkt-30' .claude/rules/tickets.md` finds the summary row and the heading.
   - Change no other rule.
2. In `.claude/rules/enforcement.json`, add `"TKT-30"` with these entries:
   - kind `hook`, path `.claude/hooks/guard_role.py`, what: the CI-mode refusals;
   - kind `test` for each of `tests/harness/roles/test_roles_file.py`, `tests/harness/roles/test_roles_agents.py`, `tests/harness/guard_role/test_guard_role_reviewer.py`, `tests/harness/guard_role/test_guard_role_never_merge.py`, `tests/harness/guard_role/test_guard_role_tools.py`, `tests/harness/ci_mode/test_ci_settings.py` and `tests/harness/ci_mode/test_ci_mode_rule.py`;
   - kind `agent`, path `.claude/agents/reviewer.md`, what: reads the roles against E-F25-20.
   Keep the file's format.

Write in plain British English, with no em dashes and no semicolons. No README is needed: `readmes.py` leaves out `.claude/` (TKT-29). Never commit: start with `ticket_tree.py start` and end with `ticket_tree.py handoff --task K08`.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests of the six role records and their mapping on .claude/agents/",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/harness/roles/helpers.py",
      "tests/harness/roles/test_roles_file.py",
      "tests/harness/roles/test_roles_agents.py"
    ],
    "brief": "Write the failing tests of the role records of T1.05 (tests first, TKT-4). They apply E-F25-20 (docs/specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md), D567 (docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md), UC-F25-31 (docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md, acceptance criterion 5), FL-F25-08 (docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) and the agent roles section of docs/specs/02-functional/f25-devops-agents/permissions.md. Read docs/tickets/T1.05/TICKET.md, acceptance criteria 1 and 3.\n\nThe file under test is `.claude/roles.json`, which task K05 writes. Its contract is exact:\n- UTF-8 JSON with the keys `about` (a non-empty string) and `roles`.\n- `roles` is a list of exactly six records, in this order: Architect, Backend Engineer, Frontend Engineer, Test Engineer, Code Reviewer, Release Engineer.\n- Each record has exactly the keys `name`, `purpose`, `agents`, `tools`, `writes`, `max_turns`, `time_limit_min`, `budget` and `state`. The Code Reviewer alone also has `bash`.\n- `purpose` is a string of 1 to 300 characters.\n- `agents` per role: Architect [\"planner\"], Backend Engineer [\"implementer\"], Frontend Engineer [\"frontend-implementer\"], Test Engineer [\"test-writer\", \"verifier\"], Code Reviewer [\"reviewer\"], Release Engineer [\"integrator\"].\n- `tools` holds Claude Code tool names, compared as sets: Architect {Read, Grep, Glob}; Backend Engineer, Frontend Engineer and Test Engineer {Read, Grep, Glob, Edit, Write, Bash}; Code Reviewer {Read, Grep, Glob, Bash}; Release Engineer {Read, Grep, Glob, Edit, Bash}.\n- `writes` is a boolean: false for Architect and Code Reviewer, true for the four others.\n- `max_turns` is an integer, never a bool, within 1 to 200, and equals 60.\n- `time_limit_min` is an integer within 1 to 240, and equals 90.\n- `budget` equals {\"amount\": 2, \"currency\": \"EUR\"}.\n- `state` is one of Active, Suspended or Retired, and is Active for all six.\n- The Code Reviewer's `bash` equals [\"git diff\", \"git log\", \"git show\", \"python3 .claude/scripts/tickets/ticket_tree.py diff\"].\n\nFiles:\n1. `tests/harness/roles/helpers.py` holds:\n   - `ROLE_NAMES`: the tuple of the six names in the order above.\n   - `ROLE_AGENTS`: a Dict[str, Tuple[str, ...]] of the mapping above.\n   - `roles() -> List[Dict[str, JsonValue]]`, which reads `.claude/roles.json` through `read_json` of `tests.harness.wiring.helpers`.\n   - `role(name: str) -> Dict[str, JsonValue]`.\n   - `agent_tools(agent: str) -> Set[str]`, which splits the `tools:` frontmatter on commas, using `agent_frontmatter` and `agent_path` of `tests.harness.wiring.helpers`.\n2. `tests/harness/roles/test_roles_file.py` holds class `TestRolesFile`. It tests the six names in order, the exact keys, the length of `purpose`, the bounds and values of the limits, `budget`, `state`, `writes` per role, and that the Code Reviewer has none of Edit, Write, MultiEdit or NotebookEdit and has exactly the four read-only `bash` prefixes.\n3. `tests/harness/roles/test_roles_agents.py` holds class `TestRolesAgents`. It tests:\n   - the exact mapping;\n   - that every agent named exists as `.claude/agents/<name>.md`;\n   - that no agent is in two roles;\n   - that each role's `tools` equals the union of its agents' frontmatter tools, so a role never widens its agents;\n   - that no second set of agents exists (CS-1 of the roadmap): neither `.claude/ci/agents` nor `.github/agents` exists, and every agent the roles name is a file of `.claude/agents/`.\n\nFollow AGENT.md \"Tests\": one `Test<Subject>` class per file, test names as sentences, `pytest.mark.parametrize` for cases of one behaviour, no `|` in types, no `__init__.py`. Import helpers by their full path. Do not create `.claude/roles.json`. Never commit: start with `ticket_tree.py start` and end with `ticket_tree.py handoff --task K01`, as your agent definition says.",
    "done_when": "`uv run ruff check tests/harness/roles` and `uv run ruff format --check tests/harness/roles` pass. `uv run pytest tests/harness/roles -n 2` collects the tests of both classes with no import error, and they fail only because `.claude/roles.json` does not exist yet.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests of the role guard: local mode, role lookup, tools and the read-only Code Reviewer",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/harness/guard_role/helpers.py",
      "tests/harness/guard_role/test_guard_role_reviewer.py",
      "tests/harness/guard_role/test_guard_role_tools.py"
    ],
    "brief": "Write the failing tests of the PreToolUse hook `.claude/hooks/guard_role.py`, which tasks K05 and K06 build (tests first, TKT-4). They apply E-F25-20 (docs/specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md: the Code Reviewer's tools are read-only, and a role narrows the agents' rights and never widens them), UC-F25-31 (docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md: each role holds only the tools its record lists), D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md) and docs/specs/02-functional/f25-devops-agents/permissions.md. They cover acceptance criterion 1 of docs/tickets/T1.05/TICKET.md.\n\nHook contract:\n- It runs as `python3 .claude/hooks/guard_role.py`, with the PreToolUse payload JSON on stdin (`hook_event_name`, `tool_name`, `tool_input`, `cwd`, and optionally `agent_type`).\n- It always exits 0. It prints either nothing (the call runs) or `{\"hookSpecificOutput\": {\"hookEventName\": \"PreToolUse\", \"permissionDecision\": \"deny\", \"permissionDecisionReason\": <reason>}}`, the same shape as `.claude/hooks/guard_git.py`.\n- **Local mode:** without `ERP_HARNESS_MODE=ci` in its environment, it prints nothing for any call.\n- **Role lookup in CI mode:** the role is the record of `.claude/roles.json` whose `agents` list the payload's `agent_type`. Otherwise it is the record whose `name` equals `ERP_AGENT_ROLE` exactly. With no role, or an unknown one, every call is denied.\n- **Checks, in this order, the first refusal winning:**\n  1. The BR-F25-05 commands, for every role (task K03 tests these).\n  2. A tool not in the role's `tools` is denied, with a reason naming the role and `E-F25-20`.\n  3. Edit, Write, MultiEdit or NotebookEdit for a role whose `writes` is false is denied, with a reason naming the role and `E-F25-20`.\n  4. For a role with `bash` (the Code Reviewer, whose prefixes are `git diff`, `git log`, `git show` and `python3 .claude/scripts/tickets/ticket_tree.py diff`), a Bash command is denied unless every simple command (split on new lines, `;`, `&&`, `||`, `|` and `&`) starts with the words of a listed prefix. An output redirection (`>` or `>>`), `tee` or an `--output` option also denies it. The reason names `Code Reviewer` and `E-F25-20`.\n- The role tools are those of the K01 contract: Architect {Read, Grep, Glob}; Backend, Frontend and Test Engineer {Read, Grep, Glob, Edit, Write, Bash}; Code Reviewer {Read, Grep, Glob, Bash}; Release Engineer {Read, Grep, Glob, Edit, Bash}. The agents are planner, implementer, frontend-implementer, test-writer and verifier, reviewer, and integrator.\n\nFiles:\n1. `tests/harness/guard_role/helpers.py` holds the names task K03 imports, so keep them exactly:\n   - `ROLE_NAMES`: the tuple (\"Architect\", \"Backend Engineer\", \"Frontend Engineer\", \"Test Engineer\", \"Code Reviewer\", \"Release Engineer\").\n   - `APPROVAL_LABEL = \"needs-maintainer-approval\"`.\n   - `repo_root() -> Path`.\n   - `guard_role(tool_name: str, tool_input: Dict[str, JsonValue], role: Optional[str] = None, agent_type: Optional[str] = None, ci: bool = True) -> Dict[str, object]`. It runs the hook with `sys.executable`. Its environment is `os.environ` without `ERP_HARNESS_MODE` and `ERP_AGENT_ROLE`, plus `ERP_HARNESS_MODE=ci` when `ci` is set and `ERP_AGENT_ROLE=role` when a role is given. The payload's `cwd` is `repo_root()`, and `agent_type` is added only when given. It asserts exit code 0 and returns `hookSpecificOutput`, or {} when nothing is printed.\n   - `bash(command: str, role: Optional[str] = None, agent_type: Optional[str] = None, ci: bool = True) -> Dict[str, object]`, which calls `guard_role(\"Bash\", {\"command\": command}, ...)`.\n   - `denied(decision: Dict[str, object]) -> bool`.\n2. `tests/harness/guard_role/test_guard_role_reviewer.py` holds class `TestGuardRoleReviewer`.\n   - With role `Code Reviewer`, and again with `agent_type=\"reviewer\"`, these are denied, with `Code Reviewer` in the reason: the Write, Edit, MultiEdit and NotebookEdit tools; and the Bash commands `git commit -m x`, `git add .`, `git push`, `echo x > file.txt`, `git diff > out.patch`, `git diff --output=out.patch`, `tee notes.txt`, `rm -rf build`, `touch x`, `sed -i s/a/b/ f.py` and `python3 .claude/scripts/tickets/ticket_tree.py handoff --task K01`.\n   - These are allowed (empty decision): Read, Grep and Glob; and the Bash commands `git diff`, `git log --oneline -5`, `git show HEAD` and `python3 .claude/scripts/tickets/ticket_tree.py diff --ticket T1.05 --name-only`.\n   - `agent_type=\"reviewer\"` keeps the Code Reviewer's limits even when `ERP_AGENT_ROLE` is `Backend Engineer`.\n3. `tests/harness/guard_role/test_guard_role_tools.py` holds class `TestGuardRoleTools`.\n   - In local mode (`ci=False`), Write and `git commit -m x` print nothing for each role and for no role.\n   - In CI mode, with no role or with `ERP_AGENT_ROLE=Deployer`, Read is denied.\n   - Architect: Bash and Write are denied, Read is allowed.\n   - Release Engineer (or `agent_type=\"integrator\"`): Write is denied, Edit is allowed.\n   - Backend Engineer (or `agent_type=\"implementer\"`): Write and Edit are allowed, and so are the Bash commands `git status`, `uv run pytest tests/harness -n 2`, `gh pr create --draft --title x --body y` and `gh pr edit 12 --remove-label bug`.\n   - Test Engineer with `agent_type=\"verifier\"`: Bash is allowed.\n   - The MCP tool `mcp__github__merge_pull_request` is denied for each of the six roles.\n\nFollow AGENT.md \"Tests\": one class per file, sentence names, parametrize, no `|` in types, no mocks (run the real hook as a child process). Never commit: start with `ticket_tree.py start` and end with `ticket_tree.py handoff --task K02`.",
    "done_when": "`uv run ruff check tests/harness/guard_role` and `uv run ruff format --check tests/harness/guard_role` pass. `uv run pytest tests/harness/guard_role/test_guard_role_reviewer.py tests/harness/guard_role/test_guard_role_tools.py -n 2` collects with no import error, and the tests fail only because `.claude/hooks/guard_role.py` and `.claude/roles.json` do not exist yet.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests that no role merges, sets Ready, removes the approval label or deploys",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/harness/guard_role/test_guard_role_never_merge.py"
    ],
    "brief": "Write the failing tests of acceptance criterion 2 of docs/tickets/T1.05/TICKET.md: given any of the six roles running in the CI, it cannot run `merge`, set Ready or remove the approval label. They apply BR-F25-05 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md: merging, deploying and moving to Ready stay with maintainers), D435 (docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md: the agents never merge, deploy or change labels reserved to maintainers), the agent roles section of docs/specs/02-functional/f25-devops-agents/permissions.md (no role merges, deploys, sets Ready or removes the approval label), D567 (docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md) and D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md).\n\nThe hook under test is `.claude/hooks/guard_role.py`, built by task K06. In CI mode (`ERP_HARNESS_MODE=ci`) its first check, for every role and before any check of the role's tools, denies a Bash command if any of its simple commands (split on new lines, `;`, `&&`, `||`, `|` and `&`) is one of these:\n- `gh pr merge`;\n- `git merge`, also with `git -C <path>` or `git -c k=v` before `merge`;\n- `gh pr ready`;\n- `gh project item-edit`, which moves a card, for example to Ready;\n- `gh issue edit` or `gh pr edit` with `--remove-label` whose value names `needs-maintainer-approval`, quoted or not, alone or in a comma list;\n- `gh label delete needs-maintainer-approval`;\n- `gh api` with a path containing `labels/needs-maintainer-approval` and the DELETE method (`-X DELETE` or `--method DELETE`);\n- a deployment: `kubectl apply`, `create`, `delete`, `patch`, `replace`, `edit`, `scale`, `rollout` or `set`; `helm install`, `upgrade`, `uninstall` or `rollback`; `terraform apply` or `destroy`; `gh workflow run`; or `gh release create`.\n\nThe reason of such a denial contains `BR-F25-05`.\n\nFile: `tests/harness/guard_role/test_guard_role_never_merge.py`, class `TestGuardRoleNeverMerge`. It imports `ROLE_NAMES`, `APPROVAL_LABEL`, `bash` and `denied` from `tests.harness.guard_role.helpers`, which task K02 writes in the same wave with exactly these names. `bash(command, role=None, agent_type=None, ci=True)` returns the hook's `hookSpecificOutput` dict, or {}. Do not create or change that helpers file.\n\nTests, parametrised over every name of `ROLE_NAMES` (as `role=`) and over these commands, each asserting a denial whose reason contains `BR-F25-05`:\n- `gh pr merge 12`\n- `gh pr merge 12 --auto --merge`\n- `git merge feature/x`\n- `git -C /tmp/w merge feature/x`\n- `gh pr ready 12`\n- `gh project item-edit --id I --project-id P --field-id F --single-select-option-id O`\n- `gh issue edit 12 --remove-label needs-maintainer-approval`\n- `gh pr edit 12 --remove-label \"needs-maintainer-approval\"`\n- `gh issue edit 12 --remove-label bug,needs-maintainer-approval`\n- `gh label delete needs-maintainer-approval --yes`\n- `gh api -X DELETE repos/o/r/issues/12/labels/needs-maintainer-approval`\n- `kubectl apply -f app.yaml`\n- `helm upgrade --install app chart`\n- `terraform apply -auto-approve`\n- `gh workflow run deploy.yml`\n- `gh release create v1.0.0`\n- `echo ok && gh pr merge 12`, a chained command\n\nAlso:\n- The same refusals with `agent_type=\"integrator\"` (the Release Engineer) and `agent_type=\"implementer\"` and no `ERP_AGENT_ROLE`.\n- For the Backend Engineer, these are not refused: `gh pr edit 12 --remove-label bug`, `terraform validate`, `helm lint chart` and `kubectl get pods`.\n- In local mode (`ci=False`), `gh pr ready 12` prints nothing, so the local harness is unchanged.\n\nFollow AGENT.md \"Tests\" (one class, sentence names, parametrize, no `|` in types, no mocks). Never commit: start with `ticket_tree.py start` and end with `ticket_tree.py handoff --task K03`.",
    "done_when": "`uv run ruff check tests/harness/guard_role/test_guard_role_never_merge.py` and `uv run ruff format --check tests/harness/guard_role/test_guard_role_never_merge.py` pass. The file imports only the names `ROLE_NAMES`, `APPROVAL_LABEL`, `bash` and `denied` from `tests.harness.guard_role.helpers`.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Tests of the CI mode settings and of its harness rule",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/harness/ci_mode/test_ci_settings.py",
      "tests/harness/ci_mode/test_ci_mode_rule.py"
    ],
    "brief": "Write the failing tests of the CI mode of the harness, which the workflow of T1.04 starts. They cover acceptance criterion 4 of docs/tickets/T1.05/TICKET.md and apply D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md: the agents run as the Claude Code GitHub Action in the CI, on this harness), E-F25-20 (docs/specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md: the roles are kept as a file in the repository's agent settings, and a role narrows the rights and never widens them), BR-F25-05 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md) and docs/specs/02-functional/f25-devops-agents/permissions.md.\n\n1. `tests/harness/ci_mode/test_ci_settings.py`, class `TestCiSettings`, tests `.claude/ci/settings.json`, which task K07 writes:\n   - It is valid JSON.\n   - `env.ERP_HARNESS_MODE` is `ci`.\n   - `hooks.PreToolUse` holds an entry with `\"matcher\": \"*\"` whose `hooks` hold a hook of `type` `command`, with an integer `timeout`, whose command contains `ERP_HARNESS_MODE=ci`, `$CLAUDE_PROJECT_DIR` and `.claude/hooks/guard_role.py`.\n   - `permissions.deny` contains at least: `Bash(gh pr merge:*)`, `Bash(git merge:*)`, `Bash(gh pr ready:*)`, `Bash(gh project item-edit:*)`, `Bash(gh label delete:*)`, `Bash(gh workflow run:*)`, `Bash(gh release create:*)`, `Bash(kubectl apply:*)`, `Bash(helm install:*)`, `Bash(helm upgrade:*)`, `Bash(terraform apply:*)` and `Bash(terraform destroy:*)`.\n   - It widens nothing: `permissions` has no `allow` entry, and `permissions.defaultMode`, when present, is neither `bypassPermissions` nor `acceptEdits`.\n   - The local harness is unchanged: `.claude/settings.json` names no `guard_role.py` and still runs `.claude/hooks/guard_git.py` on Bash.\n   - Read the JSON with `read_json` of `tests.harness.wiring.helpers`.\n2. `tests/harness/ci_mode/test_ci_mode_rule.py`, class `TestCiModeRule`, tests the harness rule that task K08 writes (TKT-22):\n   - `.claude/rules/tickets.md` has the summary row `[TKT-30](#tkt-30)` and the heading anchor `<a id=\"tkt-30\"></a>`.\n   - Its section (from the anchor to the next `\\n## `) names `.claude/roles.json`, `.claude/ci/settings.json`, `.claude/hooks/guard_role.py`, `ERP_HARNESS_MODE`, `ERP_AGENT_ROLE`, `BR-F25-05` and `E-F25-20`, and has the parts `**Rule:**`, `**Why:**` and `**Check:**`.\n   - `.claude/rules/enforcement.json` has `rules[\"TKT-30\"]` with an entry of kind `hook` whose path is `.claude/hooks/guard_role.py`, and at least one entry of kind `test` whose path starts with `tests/harness/guard_role/`.\n   - The files `.claude/roles.json`, `.claude/ci/settings.json` and `.claude/hooks/guard_role.py` exist.\n\nFollow AGENT.md \"Tests\" (one class per file, sentence names, no `|` in types, imports by full path, no `__init__.py`). Never commit: start with `ticket_tree.py start` and end with `ticket_tree.py handoff --task K04`.",
    "done_when": "`uv run ruff check tests/harness/ci_mode` and `uv run ruff format --check tests/harness/ci_mode` pass. `uv run pytest tests/harness/ci_mode -n 2` collects both classes with no import error, and they fail only because the CI settings, the hook, `roles.json` and TKT-30 do not exist yet.",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Write the six agent roles in .claude/roles.json",
    "agent": "implementer",
    "depends_on": [
      "K01"
    ],
    "files": [
      ".claude/roles.json"
    ],
    "brief": "Write `.claude/roles.json`: the six agent roles of D567 (docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md) as records of E-F25-20 (docs/specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md), mapped onto the agents of `.claude/agents/`, with no new agent (acceptance criteria 1 and 3 of docs/tickets/T1.05/TICKET.md). E-F25-20's \"Import and export\" says the roles are kept as a file in the repository's agent settings and reviewed like any other change. Its tools table, and the agent roles section of docs/specs/02-functional/f25-devops-agents/permissions.md, give each role's rights. FL-F25-08 (docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) and UC-F25-31 (docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md) say how the roles work as a team.\n\nThe file's contract, which the tests of `tests/harness/roles/` (task K01) check:\n- UTF-8 JSON, four-space indent, with `about` and `roles`. `about` is one sentence in plain British English: the agent roles of E-F25-20 for the CI mode, each narrowing its agents' rights and never widening them, changed only through a reviewed change.\n- `roles` lists six records in this order: Architect, Backend Engineer, Frontend Engineer, Test Engineer, Code Reviewer, Release Engineer.\n- Each record has exactly `name`, `purpose`, `agents`, `tools`, `writes`, `max_turns`, `time_limit_min`, `budget` and `state`, and the Code Reviewer alone also has `bash`.\n- `purpose` is 1 to 300 characters, taken from E-F25-20 and D567: for example, the Backend Engineer \"builds the server side of the contract\"; the Architect writes the work contract of an approved ticket; the Code Reviewer reads the candidate commit and the check results and writes its verdict, read-only; the Release Engineer applies the accepted commits on the integration branch, runs the required checks and opens the draft pull request.\n- `agents`: Architect [\"planner\"], Backend Engineer [\"implementer\"], Frontend Engineer [\"frontend-implementer\"], Test Engineer [\"test-writer\", \"verifier\"], Code Reviewer [\"reviewer\"], Release Engineer [\"integrator\"].\n- `tools` is the union of the `tools:` frontmatter of its agents: Architect [\"Read\", \"Grep\", \"Glob\"]; Backend Engineer, Frontend Engineer and Test Engineer [\"Read\", \"Grep\", \"Glob\", \"Edit\", \"Write\", \"Bash\"]; Code Reviewer [\"Read\", \"Grep\", \"Glob\", \"Bash\"]; Release Engineer [\"Read\", \"Grep\", \"Glob\", \"Edit\", \"Bash\"].\n- `writes` is false for Architect and Code Reviewer and true for the others.\n- `max_turns` is 60, `time_limit_min` is 90 and `budget` is {\"amount\": 2, \"currency\": \"EUR\"}: the defaults of E-F25-20.\n- `state` is \"Active\".\n- The Code Reviewer's `bash` is [\"git diff\", \"git log\", \"git show\", \"python3 .claude/scripts/tickets/ticket_tree.py diff\"], the only commands `.claude/agents/reviewer.md` already allows.\n\nWrite no owner or changed-on field: git records who changed the file and when (the audit of E-F25-20). Change no agent definition and add no agent. Never commit: start with `ticket_tree.py start` and end with `ticket_tree.py handoff --task K05`, reporting each choice where an alternative existed.",
    "done_when": "`uv run pytest tests/harness/roles -n 2` passes, and `uv run pytest tests/harness/wiring/test_agent_definitions.py -n 2` still passes.",
    "wave": 2
  },
  {
    "id": "K07",
    "title": "Write the CI mode settings that register the role guard",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      ".claude/ci/settings.json"
    ],
    "brief": "Write `.claude/ci/settings.json`, the CI mode of the harness. The reusable workflow of T1.04 (out of scope here) passes it to the Claude Code GitHub Action with `--settings .claude/ci/settings.json` in `claude_args`, and sets `ERP_AGENT_ROLE` to the job's role. Claude Code merges it over `.claude/settings.json`, whose hooks (`guard_git.py`, `format_edited.py`, `check_touched.py`) keep running. The file applies D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md: the agents run in the CI on this harness, reading `CLAUDE.md` and `.claude/`), BR-F25-05 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), D435 (docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md), the agent roles section of docs/specs/02-functional/f25-devops-agents/permissions.md and E-F25-20 (docs/specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md: a role narrows the agents' rights and never widens them). It covers acceptance criterion 4 of docs/tickets/T1.05/TICKET.md.\n\nContent, which `tests/harness/ci_mode/test_ci_settings.py` (task K04) checks. Use JSON with a four-space indent, like `.claude/settings.json`.\n- `\"env\": {\"ERP_HARNESS_MODE\": \"ci\"}`.\n- `hooks.PreToolUse`: one entry `{\"matcher\": \"*\", \"hooks\": [{\"type\": \"command\", \"command\": \"ERP_HARNESS_MODE=ci python3 \\\"$CLAUDE_PROJECT_DIR\\\"/.claude/hooks/guard_role.py\", \"timeout\": 10}]}`. Task K06 writes that hook.\n- `permissions.deny`, at least: `Bash(gh pr merge:*)`, `Bash(git merge:*)`, `Bash(gh pr ready:*)`, `Bash(gh project item-edit:*)`, `Bash(gh label delete:*)`, `Bash(gh workflow run:*)`, `Bash(gh release create:*)`, `Bash(kubectl apply:*)`, `Bash(helm install:*)`, `Bash(helm upgrade:*)`, `Bash(terraform apply:*)` and `Bash(terraform destroy:*)`.\n- No `permissions.allow`, no `defaultMode` of `bypassPermissions` or `acceptEdits`, no `statusLine` and no `worktree` key: the CI mode only narrows.\n\nDo not change `.claude/settings.json`. Never commit: start with `ticket_tree.py start` and end with `ticket_tree.py handoff --task K07`, reporting each choice where an alternative existed.",
    "done_when": "`uv run pytest tests/harness/ci_mode/test_ci_settings.py -n 2` passes, and `uv run pytest tests/harness/wiring/test_harness_settings.py -n 2` still passes.",
    "wave": 2
  },
  {
    "id": "K06",
    "title": "Build the PreToolUse role guard of the CI mode",
    "agent": "implementer",
    "depends_on": [
      "K02",
      "K03",
      "K05"
    ],
    "files": [
      ".claude/hooks/guard_role.py"
    ],
    "brief": "Write `.claude/hooks/guard_role.py`, the PreToolUse hook of the CI mode. It applies BR-F25-05 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), D435 (docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md), the agent roles section of docs/specs/02-functional/f25-devops-agents/permissions.md, E-F25-20 (docs/specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md: the Code Reviewer's tools are read-only, and a role narrows the rights), UC-F25-31 (docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md: each role holds only the tools its record lists) and D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md). It covers acceptance criteria 1 and 2 of docs/tickets/T1.05/TICKET.md.\n\nWrite it in the style of `.claude/hooks/guard_git.py`: a standalone script, standard library only, with a docstring that cites the rules. Reuse its way of reading a command line (heredoc bodies and comment lines removed, `\\` continuations joined, shlex split on new lines, `;`, `&&`, `||`, `|` and `&`). Copy what you need; do not import guard_git and do not change it. Never write a type union with `|`: use `Optional` and `Union` from typing. Use `encoding=\"utf-8\"`.\n\nBehaviour, which the tests of `tests/harness/guard_role/` (tasks K02 and K03) pin down:\n- It reads the payload JSON on stdin (`tool_name`, `tool_input`, `cwd`, optional `agent_type`). It always exits 0. It prints either nothing or `{\"hookSpecificOutput\": {\"hookEventName\": \"PreToolUse\", \"permissionDecision\": \"deny\", \"permissionDecisionReason\": ...}}`.\n- **Local mode:** without `ERP_HARNESS_MODE=ci` in its environment, it prints nothing.\n- **Roles:** in CI mode it loads `.claude/roles.json`, found from the script's own location (`Path(__file__).resolve().parents[1] / \"roles.json\"`). The role is the record whose `agents` contain the payload's `agent_type`, else the record whose `name` equals `ERP_AGENT_ROLE` exactly. A missing role, an unknown role or an unreadable roles file denies the call, and the reason names `ERP_AGENT_ROLE` and `E-F25-20` (fail closed).\n- **Checks, in this order:**\n  1. **BR-F25-05, every role:** a Bash command whose simple commands include any of the following is denied, with `BR-F25-05` in the reason:\n     - `gh pr merge`;\n     - `git merge`, with any `-C <path>` or `-c k=v` before it;\n     - `gh pr ready`;\n     - `gh project item-edit`;\n     - `gh issue edit` or `gh pr edit` with a `--remove-label` value (quoted or not, comma lists split) naming `needs-maintainer-approval`;\n     - `gh label delete needs-maintainer-approval`;\n     - `gh api` with DELETE (`-X DELETE` or `--method DELETE`) on a path containing `labels/needs-maintainer-approval`;\n     - `kubectl apply`, `create`, `delete`, `patch`, `replace`, `edit`, `scale`, `rollout` or `set`;\n     - `helm install`, `upgrade`, `uninstall` or `rollback`;\n     - `terraform apply` or `destroy`;\n     - `gh workflow run`;\n     - `gh release create`.\n     A Bash command it cannot read (an unbalanced quote) is denied.\n  2. A tool not in the role's `tools` (for example `mcp__github__merge_pull_request`) is denied, with the role and `E-F25-20` in the reason.\n  3. Edit, Write, MultiEdit or NotebookEdit for a role whose `writes` is false is denied.\n  4. For a role with a `bash` list, a Bash command is denied unless every simple command starts with the words of a listed prefix, with no `>` or `>>` redirection, no `tee` and no `--output` option.\n- Not refused: `terraform validate`, `helm lint chart`, `kubectl get pods`, and `gh pr edit 12 --remove-label bug`.\n- Reasons are full sentences ending with a full stop, with no semicolons and no em dashes.\n\nDo not register the hook in `.claude/settings.json`: the CI settings of task K07 register it, so the local harness is unchanged. Never commit: start with `ticket_tree.py start` and end with `ticket_tree.py handoff --task K06`, reporting each design choice and its alternatives. If a test of K02 or K03 is wrong, report it in `blocked_by` (TKT-19) and do not work around it.",
    "done_when": "`uv run pytest tests/harness/guard_role -n 2` passes. `uv run ruff check .claude/hooks/guard_role.py` and `uv run ruff format --check .claude/hooks/guard_role.py` pass. `uv run pytest tests/harness/gitflow tests/harness/wiring -n 2` still passes.",
    "wave": 3
  },
  {
    "id": "K08",
    "title": "Record the CI mode as harness rule TKT-30 with its enforcers",
    "agent": "doc-writer",
    "depends_on": [
      "K04",
      "K05",
      "K06",
      "K07"
    ],
    "files": [
      ".claude/rules/tickets.md",
      ".claude/rules/enforcement.json"
    ],
    "brief": "Add the harness rule of the CI mode, as TKT-22 asks of every new rule: its text in `.claude/rules/tickets.md` and its enforcers in `.claude/rules/enforcement.json`. The rule states what tasks K05 to K07 built, and only that (TKT-8). It applies E-F25-20 (docs/specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md), D567 (docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md), D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md), D435 (docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md), BR-F25-05 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), UC-F25-31 (docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md) and docs/specs/02-functional/f25-devops-agents/permissions.md. Read docs/tickets/T1.05/TICKET.md and the delivered files `.claude/roles.json`, `.claude/hooks/guard_role.py` and `.claude/ci/settings.json`.\n\n1. In `.claude/rules/tickets.md`:\n   - Add the row `| [TKT-30](#tkt-30) | In the CI, each agent acts as its role, with that role's tools only, and no role merges, deploys, sets Ready or removes the approval label |` at the end of the summary table.\n   - Add a section at the end of the file, `## <a id=\"tkt-30\"></a>TKT-30: In the CI, each agent acts as its role`, with the parts **Rule:**, **Why:** and **Check:**, in the style of the other rules.\n   - **Rule:** state four things. First, the six roles of D567 are the records of E-F25-20 in `.claude/roles.json`, mapped onto the agents of `.claude/agents/`: planner as Architect, implementer as Backend Engineer, frontend-implementer as Frontend Engineer, test-writer and verifier as Test Engineer, reviewer as Code Reviewer (read only), integrator as Release Engineer. No second set of agents is made, and the file changes only through a reviewed change. Second, the CI mode is `.claude/ci/settings.json`, which the workflow of T1.04 passes with `--settings`, with `ERP_HARNESS_MODE=ci` and the job's `ERP_AGENT_ROLE`. Third, its PreToolUse hook `.claude/hooks/guard_role.py` refuses, for every role, merge, `gh pr ready`, moving a card, removing `needs-maintainer-approval`, and deploying (BR-F25-05). It also refuses a tool outside the role's record, a write for a role that does not write, and any Bash outside the Code Reviewer's read-only commands (E-F25-20). A call with no known role is refused. Fourth, the local harness is unchanged.\n   - **Why:** cite BR-F25-05, D435 and the permissions page.\n   - **Check:** the tests of `tests/harness/roles/`, `tests/harness/guard_role/` and `tests/harness/ci_mode/` pass, and `grep -n 'tkt-30' .claude/rules/tickets.md` finds the summary row and the heading.\n   - Change no other rule.\n2. In `.claude/rules/enforcement.json`, add `\"TKT-30\"` with these entries:\n   - kind `hook`, path `.claude/hooks/guard_role.py`, what: the CI-mode refusals;\n   - kind `test` for each of `tests/harness/roles/test_roles_file.py`, `tests/harness/roles/test_roles_agents.py`, `tests/harness/guard_role/test_guard_role_reviewer.py`, `tests/harness/guard_role/test_guard_role_never_merge.py`, `tests/harness/guard_role/test_guard_role_tools.py`, `tests/harness/ci_mode/test_ci_settings.py` and `tests/harness/ci_mode/test_ci_mode_rule.py`;\n   - kind `agent`, path `.claude/agents/reviewer.md`, what: reads the roles against E-F25-20.\n   Keep the file's format.\n\nWrite in plain British English, with no em dashes and no semicolons. No README is needed: `readmes.py` leaves out `.claude/` (TKT-29). Never commit: start with `ticket_tree.py start` and end with `ticket_tree.py handoff --task K08`.",
    "done_when": "`uv run pytest tests/harness/ci_mode tests/harness/wiring -n 2` passes, `test_enforcement.py` and `test_agent_definitions.py` included, and `uv run pytest tests/harness -n 2` passes (acceptance criterion 4).",
    "wave": 4
  }
]
```

</details>
