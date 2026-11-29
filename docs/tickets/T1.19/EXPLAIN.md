# T1.19: Spec checks on an agent's spec pull request

**Status:** ✅ Done · **Ticket:** [TICKET.md](TICKET.md) · **Choices and trade-offs:** [IMPLEMENTATION.md](IMPLEMENTATION.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🔭 What it does

- Every same-repository `feature/specs-*` pull request that changes `docs/specs/**` is checked, first by deterministic tools (spec IDs, links with anchors, template sections), then by an AI checker.
- The new statements of the diff are listed with their sources and their "(Proposed)" marker. A value with no source and no marker, such as "48 hours", is found without a model.
- The E-F25-13 report keeps an AI contradiction only against a decision that is `✅ decided`, never passes without the AI checker, and is kept as one pull-request comment and an artifact.
- A pass marks the pull request ready for review. Otherwise it goes back to draft and the agent revises on the same branch.
- The existing ID resolver is reused through a child process, not rewritten.

## ⚙️ How it works

1. **Trigger:** the workflow runs on pull requests that touch `docs/specs/**`, with `contents: read` at workflow level, in [`.github/workflows/spec-checks.yml:5-12`](../../../.github/workflows/spec-checks.yml#L5-L12).
2. **Tools job:** it runs only for a head branch in this repository starting with `feature/specs-`, in [`.github/workflows/spec-checks.yml:15-16`](../../../.github/workflows/spec-checks.yml#L15-L16). It runs the two command files, then uploads `tools.json` and `statements.json`, in [`.github/workflows/spec-checks.yml:25-44`](../../../.github/workflows/spec-checks.yml#L25-L44).
3. **Command files:** [`.github/scripts/spec_checks/tool_checks.py`](../../../.github/scripts/spec_checks/tool_checks.py), [`.github/scripts/spec_checks/new_statements.py`](../../../.github/scripts/spec_checks/new_statements.py) and [`.github/scripts/spec_checks/report.py`](../../../.github/scripts/spec_checks/report.py) only run a command class. The tool checks command is [`tool_checks_command.py:42`](../../../.github/scripts/erp_ci/spec_checks/tool_checks/commands/tool_checks_command.py#L42), the statements one is [`new_statements_command.py:42`](../../../.github/scripts/erp_ci/spec_checks/new_statements/commands/new_statements_command.py#L42).
4. **Resolver as a child process:** `SpecIdsClient` runs the harness's `spec_ids.py` through a `ProcessRunner`, in [`spec_ids_client.py:61`](../../../.github/scripts/erp_ci/spec_checks/spec_ids/spec_ids_client.py#L61). It offers `resolve_ids` ([`spec_ids_client.py:150`](../../../.github/scripts/erp_ci/spec_checks/spec_ids/spec_ids_client.py#L150)) and `citations` ([`spec_ids_client.py:167`](../../../.github/scripts/erp_ci/spec_checks/spec_ids/spec_ids_client.py#L167)). On the harness side, `--root`, `--json` and `--scan` are read in [`spec_ids_command.py:72`](../../../.claude/scripts/erp_harness/specs/commands/spec_ids_command.py#L72), and `SpecIdScanner.scan` lists each file's ID and citations in [`spec_id_scanner.py:64`](../../../.claude/scripts/erp_harness/specs/spec_id_scanner.py#L64).
5. **Tool checks:** `ToolChecks.run` lists the changed pages through git, makes one `citations` call, then runs the three checkers page by page and sets `passed` when a check has no finding, in [`tool_checks.py:107-128`](../../../.github/scripts/erp_ci/spec_checks/tool_checks/tool_checks.py#L107-L128). The ID check is [`id_checker.py`](../../../.github/scripts/erp_ci/spec_checks/tool_checks/id_checker.py), the link and anchor check is [`link_checker.py`](../../../.github/scripts/erp_ci/spec_checks/tool_checks/link_checker.py) (its patterns at [`link_checker.py:30-35`](../../../.github/scripts/erp_ci/spec_checks/tool_checks/link_checker.py#L30-L35)), and the template kind comes from the file's `spec_id` in [`template_checker.py:55-64`](../../../.github/scripts/erp_ci/spec_checks/tool_checks/template_checker.py#L55-L64).
6. **New statements:** `StatementReader` reads the added lines of the diff, skips headings, navigation, fences and the status line, and groups each statement with its paragraph, in [`statement_reader.py:248`](../../../.github/scripts/erp_ci/spec_checks/new_statements/statement_reader.py#L248). `NewStatements.run` asks for the citations of the head pages, then `UnsourcedValues.evaluate` finds sources, the marker and values ([`unsourced_values.py:137`](../../../.github/scripts/erp_ci/spec_checks/new_statements/unsourced_values.py#L137)). A statement with a value, no source and no marker goes to `unsourced`, in [`new_statements.py:57-79`](../../../.github/scripts/erp_ci/spec_checks/new_statements/new_statements.py#L57-L79).
7. **AI checker:** the next job calls the reusable `agent.yml` with a prompt that compares new statements with decided decisions and writes `findings.json`, in [`.github/workflows/spec-checks.yml:46-73`](../../../.github/workflows/spec-checks.yml#L46-L73).
8. **Report:** the report job downloads both artifacts (the AI one may be missing) and runs the report command, in [`.github/workflows/spec-checks.yml:95-122`](../../../.github/workflows/spec-checks.yml#L95-L122). `SpecCheckReport.build` merges the findings and sets the result: `passed` only when nothing is listed and the AI checker ran, in [`report.py:73-101`](../../../.github/scripts/erp_ci/spec_checks/report/report.py#L73-L101).
9. **Guard against invented findings (D482):** `AiFindings.contradictions` keeps a contradiction only when it points at a new statement and its decision resolves to a page whose `**Status:**` is decided ([`ai_findings.py:125-156`](../../../.github/scripts/erp_ci/spec_checks/report/ai_findings.py#L125-L156), with the status test at [`ai_findings.py:45-68`](../../../.github/scripts/erp_ci/spec_checks/report/ai_findings.py#L45-L68)). Others go to `ignored`.
10. **Comment, ready or back to the agent:** one comment starting with the marker is created or updated, in [`.github/workflows/spec-checks.yml:129-140`](../../../.github/workflows/spec-checks.yml#L129-L140). Then `gh pr ready` on a pass, `gh pr ready --undo` otherwise, and the job fails on "back to the agent", in [`.github/workflows/spec-checks.yml:141-157`](../../../.github/workflows/spec-checks.yml#L141-L157).
11. **Revise loop:** when the result is "back to the agent" and something is listed, the agent runs again on the same branch and its push starts the checks again, in [`.github/workflows/spec-checks.yml:158-183`](../../../.github/workflows/spec-checks.yml#L158-L183).

```mermaid
flowchart LR
  PR[Spec pull request] --> T[tools job: tool_checks, new_statements]
  T --> A[AI checker via agent.yml]
  T --> R[report job]
  A --> R
  R -->|passed| Ready[gh pr ready]
  R -->|back to the agent| D[gh pr ready --undo]
  D --> V[revise job, same branch]
  V --> PR
  T -.child process.-> S[spec_ids.py --scan]
```

## 🧱 Files and lines changed

<!-- changes -->
| File | Change | Lines in the new version | Added | Removed |
| --- | --- | --- | --- | --- |
| [`.claude/scripts/erp_harness/specs/commands/spec_ids_command.py`](../../../.claude/scripts/erp_harness/specs/commands/spec_ids_command.py) | Modified | [4-5](../../../.claude/scripts/erp_harness/specs/commands/spec_ids_command.py#L4), [8](../../../.claude/scripts/erp_harness/specs/commands/spec_ids_command.py#L8), [13](../../../.claude/scripts/erp_harness/specs/commands/spec_ids_command.py#L13), [27-35](../../../.claude/scripts/erp_harness/specs/commands/spec_ids_command.py#L27), [38-41](../../../.claude/scripts/erp_harness/specs/commands/spec_ids_command.py#L38), [46-47](../../../.claude/scripts/erp_harness/specs/commands/spec_ids_command.py#L46), [50-57](../../../.claude/scripts/erp_harness/specs/commands/spec_ids_command.py#L50), [68-150](../../../.claude/scripts/erp_harness/specs/commands/spec_ids_command.py#L68), [156](../../../.claude/scripts/erp_harness/specs/commands/spec_ids_command.py#L156), [159](../../../.claude/scripts/erp_harness/specs/commands/spec_ids_command.py#L159), [162](../../../.claude/scripts/erp_harness/specs/commands/spec_ids_command.py#L162), [164-183](../../../.claude/scripts/erp_harness/specs/commands/spec_ids_command.py#L164), [185](../../../.claude/scripts/erp_harness/specs/commands/spec_ids_command.py#L185), [187](../../../.claude/scripts/erp_harness/specs/commands/spec_ids_command.py#L187), [189](../../../.claude/scripts/erp_harness/specs/commands/spec_ids_command.py#L189) | +136 | −11 |
| [`.claude/scripts/erp_harness/specs/models/__init__.py`](../../../.claude/scripts/erp_harness/specs/models/__init__.py) | Added | ➖ | +0 | −0 |
| [`.claude/scripts/erp_harness/specs/models/spec_id_citation.py`](../../../.claude/scripts/erp_harness/specs/models/spec_id_citation.py) | Added | [1-22](../../../.claude/scripts/erp_harness/specs/models/spec_id_citation.py#L1) | +22 | −0 |
| [`.claude/scripts/erp_harness/specs/models/spec_id_file.py`](../../../.claude/scripts/erp_harness/specs/models/spec_id_file.py) | Added | [1-21](../../../.claude/scripts/erp_harness/specs/models/spec_id_file.py#L1) | +21 | −0 |
| [`.claude/scripts/erp_harness/specs/spec_id_scanner.py`](../../../.claude/scripts/erp_harness/specs/spec_id_scanner.py) | Added | [1-93](../../../.claude/scripts/erp_harness/specs/spec_id_scanner.py#L1) | +93 | −0 |
| [`.github/scripts/erp_ci/spec_checks/new_statements/__init__.py`](../../../.github/scripts/erp_ci/spec_checks/new_statements/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/spec_checks/new_statements/commands/__init__.py`](../../../.github/scripts/erp_ci/spec_checks/new_statements/commands/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/spec_checks/new_statements/commands/new_statements_command.py`](../../../.github/scripts/erp_ci/spec_checks/new_statements/commands/new_statements_command.py) | Added | [1-66](../../../.github/scripts/erp_ci/spec_checks/new_statements/commands/new_statements_command.py#L1) | +66 | −0 |
| [`.github/scripts/erp_ci/spec_checks/new_statements/new_statements.py`](../../../.github/scripts/erp_ci/spec_checks/new_statements/new_statements.py) | Added | [1-79](../../../.github/scripts/erp_ci/spec_checks/new_statements/new_statements.py#L1) | +79 | −0 |
| [`.github/scripts/erp_ci/spec_checks/new_statements/statement_reader.py`](../../../.github/scripts/erp_ci/spec_checks/new_statements/statement_reader.py) | Added | [1-264](../../../.github/scripts/erp_ci/spec_checks/new_statements/statement_reader.py#L1) | +264 | −0 |
| [`.github/scripts/erp_ci/spec_checks/new_statements/unsourced_values.py`](../../../.github/scripts/erp_ci/spec_checks/new_statements/unsourced_values.py) | Added | [1-173](../../../.github/scripts/erp_ci/spec_checks/new_statements/unsourced_values.py#L1) | +173 | −0 |
| [`.github/scripts/erp_ci/spec_checks/report/__init__.py`](../../../.github/scripts/erp_ci/spec_checks/report/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/spec_checks/report/ai_findings.py`](../../../.github/scripts/erp_ci/spec_checks/report/ai_findings.py) | Added | [1-156](../../../.github/scripts/erp_ci/spec_checks/report/ai_findings.py#L1) | +156 | −0 |
| [`.github/scripts/erp_ci/spec_checks/report/commands/__init__.py`](../../../.github/scripts/erp_ci/spec_checks/report/commands/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/spec_checks/report/commands/report_command.py`](../../../.github/scripts/erp_ci/spec_checks/report/commands/report_command.py) | Added | [1-117](../../../.github/scripts/erp_ci/spec_checks/report/commands/report_command.py#L1) | +117 | −0 |
| [`.github/scripts/erp_ci/spec_checks/report/report.py`](../../../.github/scripts/erp_ci/spec_checks/report/report.py) | Added | [1-113](../../../.github/scripts/erp_ci/spec_checks/report/report.py#L1) | +113 | −0 |
| [`.github/scripts/erp_ci/spec_checks/report/report_comment.py`](../../../.github/scripts/erp_ci/spec_checks/report/report_comment.py) | Added | [1-120](../../../.github/scripts/erp_ci/spec_checks/report/report_comment.py#L1) | +120 | −0 |
| [`.github/scripts/erp_ci/spec_checks/spec_ids/__init__.py`](../../../.github/scripts/erp_ci/spec_checks/spec_ids/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/spec_checks/spec_ids/models/__init__.py`](../../../.github/scripts/erp_ci/spec_checks/spec_ids/models/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/spec_checks/spec_ids/models/exceptions/__init__.py`](../../../.github/scripts/erp_ci/spec_checks/spec_ids/models/exceptions/__init__.py) | Added | [1-5](../../../.github/scripts/erp_ci/spec_checks/spec_ids/models/exceptions/__init__.py#L1) | +5 | −0 |
| [`.github/scripts/erp_ci/spec_checks/spec_ids/models/exceptions/se_spec_ids_failed.py`](../../../.github/scripts/erp_ci/spec_checks/spec_ids/models/exceptions/se_spec_ids_failed.py) | Added | [1-7](../../../.github/scripts/erp_ci/spec_checks/spec_ids/models/exceptions/se_spec_ids_failed.py#L1) | +7 | −0 |
| [`.github/scripts/erp_ci/spec_checks/spec_ids/models/spec_id_citation.py`](../../../.github/scripts/erp_ci/spec_checks/spec_ids/models/spec_id_citation.py) | Added | [1-22](../../../.github/scripts/erp_ci/spec_checks/spec_ids/models/spec_id_citation.py#L1) | +22 | −0 |
| [`.github/scripts/erp_ci/spec_checks/spec_ids/models/spec_id_file.py`](../../../.github/scripts/erp_ci/spec_checks/spec_ids/models/spec_id_file.py) | Added | [1-21](../../../.github/scripts/erp_ci/spec_checks/spec_ids/models/spec_id_file.py#L1) | +21 | −0 |
| [`.github/scripts/erp_ci/spec_checks/spec_ids/spec_ids_client.py`](../../../.github/scripts/erp_ci/spec_checks/spec_ids/spec_ids_client.py) | Added | [1-186](../../../.github/scripts/erp_ci/spec_checks/spec_ids/spec_ids_client.py#L1) | +186 | −0 |
| [`.github/scripts/erp_ci/spec_checks/tool_checks/__init__.py`](../../../.github/scripts/erp_ci/spec_checks/tool_checks/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/spec_checks/tool_checks/commands/__init__.py`](../../../.github/scripts/erp_ci/spec_checks/tool_checks/commands/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/spec_checks/tool_checks/commands/tool_checks_command.py`](../../../.github/scripts/erp_ci/spec_checks/tool_checks/commands/tool_checks_command.py) | Added | [1-66](../../../.github/scripts/erp_ci/spec_checks/tool_checks/commands/tool_checks_command.py#L1) | +66 | −0 |
| [`.github/scripts/erp_ci/spec_checks/tool_checks/id_checker.py`](../../../.github/scripts/erp_ci/spec_checks/tool_checks/id_checker.py) | Added | [1-50](../../../.github/scripts/erp_ci/spec_checks/tool_checks/id_checker.py#L1) | +50 | −0 |
| [`.github/scripts/erp_ci/spec_checks/tool_checks/link_checker.py`](../../../.github/scripts/erp_ci/spec_checks/tool_checks/link_checker.py) | Added | [1-112](../../../.github/scripts/erp_ci/spec_checks/tool_checks/link_checker.py#L1) | +112 | −0 |
| [`.github/scripts/erp_ci/spec_checks/tool_checks/template_checker.py`](../../../.github/scripts/erp_ci/spec_checks/tool_checks/template_checker.py) | Added | [1-103](../../../.github/scripts/erp_ci/spec_checks/tool_checks/template_checker.py#L1) | +103 | −0 |
| [`.github/scripts/erp_ci/spec_checks/tool_checks/tool_checks.py`](../../../.github/scripts/erp_ci/spec_checks/tool_checks/tool_checks.py) | Added | [1-128](../../../.github/scripts/erp_ci/spec_checks/tool_checks/tool_checks.py#L1) | +128 | −0 |
| [`.github/scripts/spec_checks/new_statements.py`](../../../.github/scripts/spec_checks/new_statements.py) | Added | [1-11](../../../.github/scripts/spec_checks/new_statements.py#L1) | +11 | −0 |
| [`.github/scripts/spec_checks/report.py`](../../../.github/scripts/spec_checks/report.py) | Added | [1-11](../../../.github/scripts/spec_checks/report.py#L1) | +11 | −0 |
| [`.github/scripts/spec_checks/tool_checks.py`](../../../.github/scripts/spec_checks/tool_checks.py) | Added | [1-11](../../../.github/scripts/spec_checks/tool_checks.py#L1) | +11 | −0 |
| [`.github/workflows/spec-checks.yml`](../../../.github/workflows/spec-checks.yml) | Added | [1-183](../../../.github/workflows/spec-checks.yml#L1) | +183 | −0 |
| [`docs/technical/delivery/ci-cd-and-stages.md`](../../../docs/technical/delivery/ci-cd-and-stages.md) | Modified | [131-138](../../../docs/technical/delivery/ci-cd-and-stages.md#L131) | +8 | −0 |
| [`tests/ci/spec_checks/new_statements/helpers.py`](../../../tests/ci/spec_checks/new_statements/helpers.py) | Added | [1-80](../../../tests/ci/spec_checks/new_statements/helpers.py#L1) | +80 | −0 |
| [`tests/ci/spec_checks/new_statements/test_new_statements.py`](../../../tests/ci/spec_checks/new_statements/test_new_statements.py) | Added | [1-116](../../../tests/ci/spec_checks/new_statements/test_new_statements.py#L1) | +116 | −0 |
| [`tests/ci/spec_checks/new_statements/test_resolver_reuse.py`](../../../tests/ci/spec_checks/new_statements/test_resolver_reuse.py) | Added | [1-33](../../../tests/ci/spec_checks/new_statements/test_resolver_reuse.py#L1) | +33 | −0 |
| [`tests/ci/spec_checks/new_statements/test_unsourced_values.py`](../../../tests/ci/spec_checks/new_statements/test_unsourced_values.py) | Added | [1-89](../../../tests/ci/spec_checks/new_statements/test_unsourced_values.py#L1) | +89 | −0 |
| [`tests/ci/spec_checks/report/helpers.py`](../../../tests/ci/spec_checks/report/helpers.py) | Added | [1-116](../../../tests/ci/spec_checks/report/helpers.py#L1) | +116 | −0 |
| [`tests/ci/spec_checks/report/test_ai_findings.py`](../../../tests/ci/spec_checks/report/test_ai_findings.py) | Added | [1-80](../../../tests/ci/spec_checks/report/test_ai_findings.py#L1) | +80 | −0 |
| [`tests/ci/spec_checks/report/test_report_comment.py`](../../../tests/ci/spec_checks/report/test_report_comment.py) | Added | [1-54](../../../tests/ci/spec_checks/report/test_report_comment.py#L1) | +54 | −0 |
| [`tests/ci/spec_checks/report/test_report_resolver_reuse.py`](../../../tests/ci/spec_checks/report/test_report_resolver_reuse.py) | Added | [1-45](../../../tests/ci/spec_checks/report/test_report_resolver_reuse.py#L1) | +45 | −0 |
| [`tests/ci/spec_checks/report/test_report_result.py`](../../../tests/ci/spec_checks/report/test_report_result.py) | Added | [1-90](../../../tests/ci/spec_checks/report/test_report_result.py#L1) | +90 | −0 |
| [`tests/ci/spec_checks/spec_ids/test_spec_ids_client.py`](../../../tests/ci/spec_checks/spec_ids/test_spec_ids_client.py) | Added | [1-79](../../../tests/ci/spec_checks/spec_ids/test_spec_ids_client.py#L1) | +79 | −0 |
| [`tests/ci/spec_checks/tool_checks/helpers.py`](../../../tests/ci/spec_checks/tool_checks/helpers.py) | Added | [1-86](../../../tests/ci/spec_checks/tool_checks/helpers.py#L1) | +86 | −0 |
| [`tests/ci/spec_checks/tool_checks/test_id_check.py`](../../../tests/ci/spec_checks/tool_checks/test_id_check.py) | Added | [1-28](../../../tests/ci/spec_checks/tool_checks/test_id_check.py#L1) | +28 | −0 |
| [`tests/ci/spec_checks/tool_checks/test_link_check.py`](../../../tests/ci/spec_checks/tool_checks/test_link_check.py) | Added | [1-35](../../../tests/ci/spec_checks/tool_checks/test_link_check.py#L1) | +35 | −0 |
| [`tests/ci/spec_checks/tool_checks/test_template_check.py`](../../../tests/ci/spec_checks/tool_checks/test_template_check.py) | Added | [1-33](../../../tests/ci/spec_checks/tool_checks/test_template_check.py#L1) | +33 | −0 |
| [`tests/ci/spec_checks/tool_checks/test_tool_checks_resolver_reuse.py`](../../../tests/ci/spec_checks/tool_checks/test_tool_checks_resolver_reuse.py) | Added | [1-48](../../../tests/ci/spec_checks/tool_checks/test_tool_checks_resolver_reuse.py#L1) | +48 | −0 |
| [`tests/ci/workflows/spec_checks/test_spec_checks_workflow.py`](../../../tests/ci/workflows/spec_checks/test_spec_checks_workflow.py) | Added | [1-148](../../../tests/ci/workflows/spec_checks/test_spec_checks_workflow.py#L1) | +148 | −0 |
| [`tests/ci/workflows/test_workflow_security.py`](../../../tests/ci/workflows/test_workflow_security.py) | Modified | [35](../../../tests/ci/workflows/test_workflow_security.py#L35) | +1 | −0 |
| [`tests/harness/specs/commands/test_spec_ids_command.py`](../../../tests/harness/specs/commands/test_spec_ids_command.py) | Added | [1-204](../../../tests/harness/specs/commands/test_spec_ids_command.py#L1) | +204 | −0 |
| [`tests/harness/specs/test_spec_id_scanner.py`](../../../tests/harness/specs/test_spec_id_scanner.py) | Added | [1-65](../../../tests/harness/specs/test_spec_id_scanner.py#L1) | +65 | −0 |
| **55 files** | | | **+3714** | **−11** |
<!-- /changes -->

- [`.claude/scripts/erp_harness/specs/commands/spec_ids_command.py`](../../../.claude/scripts/erp_harness/specs/commands/spec_ids_command.py), [`spec_id_scanner.py`](../../../.claude/scripts/erp_harness/specs/spec_id_scanner.py) and the new [`models/`](../../../.claude/scripts/erp_harness/specs/models/spec_id_file.py): `spec_ids.py` gains `--root`, `--json` and `--scan`, so a child process can resolve and scan another repository.
- [`.github/scripts/erp_ci/spec_checks/spec_ids/`](../../../.github/scripts/erp_ci/spec_checks/spec_ids/spec_ids_client.py): the one client of the resolver, its two holders and `SESpecIdsFailed`.
- [`.github/scripts/erp_ci/spec_checks/tool_checks/`](../../../.github/scripts/erp_ci/spec_checks/tool_checks/tool_checks.py): the orchestration, the three checkers and the command.
- [`.github/scripts/erp_ci/spec_checks/new_statements/`](../../../.github/scripts/erp_ci/spec_checks/new_statements/new_statements.py): the diff reader, the value detector and the command.
- [`.github/scripts/erp_ci/spec_checks/report/`](../../../.github/scripts/erp_ci/spec_checks/report/report.py): the report, the AI guard ([`ai_findings.py`](../../../.github/scripts/erp_ci/spec_checks/report/ai_findings.py)), the comment writer ([`report_comment.py`](../../../.github/scripts/erp_ci/spec_checks/report/report_comment.py)) and the command.
- [`.github/scripts/spec_checks/`](../../../.github/scripts/spec_checks/tool_checks.py): three thin command files (TKT-33).
- [`.github/workflows/spec-checks.yml`](../../../.github/workflows/spec-checks.yml): the four jobs described above.
- [`docs/technical/delivery/ci-cd-and-stages.md`](../../../docs/technical/delivery/ci-cd-and-stages.md), lines [`131-138`](../../../docs/technical/delivery/ci-cd-and-stages.md#L131-L138): documents the workflow.
- [`tests/ci/workflows/test_workflow_security.py:35`](../../../tests/ci/workflows/test_workflow_security.py#L35): adds `spec-checks.yml` to the expected workflows.
- [`tests/ci/spec_checks/`](../../../tests/ci/spec_checks/tool_checks/helpers.py), [`tests/ci/workflows/spec_checks/test_spec_checks_workflow.py`](../../../tests/ci/workflows/spec_checks/test_spec_checks_workflow.py), [`tests/harness/specs/test_spec_id_scanner.py`](../../../tests/harness/specs/test_spec_id_scanner.py) and [`tests/harness/specs/commands/test_spec_ids_command.py`](../../../tests/harness/specs/commands/test_spec_ids_command.py): tests written first for each part, with real git fixtures and no mocks.

## 🧪 How to test it

```bash
uv run pytest tests/ci/spec_checks -n 2
uv run pytest tests/ci/workflows/spec_checks -n 2
uv run pytest tests/harness/specs -n 2
uv run pytest tests/conventions -n 2
python3 .claude/scripts/tickets/ticket_tree.py docs --ticket T1.19
```

## 🔗 Evidence

- [pytest](tests-evidences/pytest.txt): 4466 passed, 4 skipped.
- [ruff check](tests-evidences/ruff-check.txt), [ruff format](tests-evidences/ruff-format.txt) (53 files already formatted) and [mypy](tests-evidences/mypy.txt).
- [On develop](tests-evidences/onto-develop.txt): the checks ran on the ticket's changes merged onto `origin/develop`.
- [Folder limits](tests-evidences/structure-with-open-tickets.txt), [ticket references](tests-evidences/ticket-refs.txt) and [plan view](tests-evidences/plan-view.txt).

## 📝 Assumptions accepted

- K05: A git failure raises `SECiError` in `ToolChecks` and the command turns it into exit 2, as `NewStatementsCommand` does. Accepted: it matches the plan's interface.
- K05: A page the `spec_ids` scan does not return gets no ID citations and no template check. Accepted: the scan answers for every file or exits 2, so the fallback cannot hide a finding.
- K05 decisions (split classes, own link and anchor regexes, template kind from the scan's `spec_id`, rewritten reuse test): sound.
- The AI checker finds contradictions, and unsourced values are found deterministically (UC-F25-23).
- The maintainer is asked by `gh pr ready`, and back to the agent is `gh pr ready --undo` plus the revise job, as the conservative reading (see the T1.18 follow-up).
- Without AI findings the result is never passed: it fails closed, as D482 requires.
- No README task and no Playwright task: TKT-29 leaves out `.github/`, `.claude/` and `docs/`, and TICKET.md says "No screen".

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| [`.github/workflows/spec-checks.yml`](../../../.github/workflows/spec-checks.yml) and [`tests/ci/workflows/spec_checks/test_spec_checks_workflow.py`](../../../tests/ci/workflows/spec_checks/test_spec_checks_workflow.py) | The tools job checks out the merge ref, while `StatementReader` reads `git show <head>:<page>`. If develop changed the same page, lines and columns stop matching. Check out the pull request's head SHA as `ref` in the tools job and assert it in the test. Owner K08. |
| [`.github/workflows/spec-checks.yml`](../../../.github/workflows/spec-checks.yml), [`report_comment.py`](../../../.github/scripts/erp_ci/spec_checks/report/report_comment.py) and [`test_report_comment.py`](../../../tests/ci/spec_checks/report/test_report_comment.py) | `AiFindings` keeps a contradiction only when its (page, line) matches a new statement exactly, and the prompt never fixes that format. A contradiction reported one line off is ignored, and ignored findings appear only in the JSON artifact. Pin the format in the prompt (or hand over `statements.json`) and list `ai_checker.ignored` in the comment. Owners K07 and K08. |
| [`spec_ids_client.py`](../../../.github/scripts/erp_ci/spec_checks/spec_ids/spec_ids_client.py), [`ai_findings.py`](../../../.github/scripts/erp_ci/spec_checks/report/ai_findings.py) and [`test_ai_findings.py`](../../../tests/ci/spec_checks/report/test_ai_findings.py) | The AI's `decision` strings go into the argv of `spec_ids.py --json`. A value such as `--root` is read as an option. It fails closed (exit 2), but a prompt-injected checker can break the job. Drop decisions starting with `-` and send them to `ignored`. Owners K07 and K12. |
| [`.github/workflows/spec-checks.yml`](../../../.github/workflows/spec-checks.yml) | The tools and report jobs run the pull request's own scripts, so a revise run that writes outside `docs/specs/` could weaken its checks. Only `contents: read` is granted. Run the scripts from a base-ref checkout. Owner K08. |
| `erp_ci/spec_checks/__init__.py` (not yet created) | Every other erp_ci package has an `__init__.py`, and this one is missing: add the empty file. Owner K05. |
| [`report_command.py`](../../../.github/scripts/erp_ci/spec_checks/report/commands/report_command.py) | `handle()` logs nothing on success and nothing at ERROR before exit 2 on a resolver failure. Add an INFO line with the result and an ERROR line. Owner K07. |
| [`report_comment.py`](../../../.github/scripts/erp_ci/spec_checks/report/report_comment.py) and [`test_report_comment.py`](../../../tests/ci/spec_checks/report/test_report_comment.py) | The AI's `statement` and `reason` go into the comment as raw Markdown (`@mentions`, links, HTML). Escape or quote them. Owner K07. |
| [`link_checker.py`](../../../.github/scripts/erp_ci/spec_checks/tool_checks/link_checker.py) and [`test_link_check.py`](../../../tests/ci/spec_checks/tool_checks/test_link_check.py) | Links inside code spans and fenced blocks are checked too, so a Markdown example is reported as broken. Skip them, as `StatementReader` does. Owner K05. |
| T1.18's spec pull request opener (`erp_ci/specs/`) | T1.18 opens the spec pull request as non-draft, so `gh pr ready` is not really the moment the maintainer is asked. Open it as a draft in T1.18. Outside T1.19's files. |
| [`.github/workflows/spec-checks.yml`](../../../.github/workflows/spec-checks.yml) | Nothing caps the revise rounds (up to 15 USD each: 5 for the checker, 10 for the reviser). Raise a question in `docs/specs/07-questions/` rather than inventing a limit. Owner K08. |
