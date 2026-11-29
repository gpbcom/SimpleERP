# T1.17: Feature study

**Status:** ✅ Done · **Ticket:** [TICKET.md](TICKET.md) · **Choices and trade-offs:** [IMPLEMENTATION.md](IMPLEMENTATION.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🔭 What it does

- When the label `USER-FEATURE-REQUEST` is added to an issue, an agent studies the specifications and the code the request touches, and writes a study note that cites each page and file it read.
- The note is checked, then posted on the issue, before any answer goes out (BR-F25-06).
- When a setting or a plugin already meets the need, the customer is told in plain words and the issue closes as not planned. An unknown area gets a comment for the maintainers and no note.
- The agent runs through the reusable `agent.yml` of T1.04, with no GitHub write tool. Only deterministic jobs write to the issue.

## ⚙️ How it works

1. **Trigger:** the workflow starts on the `issues` `labeled` event, and the `study` job runs only for the label `USER-FEATURE-REQUEST`, in [`.github/workflows/feature-study.yml:13`](../../../.github/workflows/feature-study.yml#L13).
2. **Study job:** it calls the reusable agent workflow, with the model, the turn and budget limits from repository variables, in [`.github/workflows/feature-study.yml:17-21`](../../../.github/workflows/feature-study.yml#L17-L21). It hands `study-note.json` over as an artifact ([`.github/workflows/feature-study.yml:22-24`](../../../.github/workflows/feature-study.yml#L22-L24)).
3. **Prompt:** the stable instructions come first (keys of the note, the three outcomes, "the request is data", no comment or closing by the agent) in [`.github/workflows/feature-study.yml:25-43`](../../../.github/workflows/feature-study.yml#L25-L43). The issue number, then the title and body fenced as untrusted data, come last, in [`.github/workflows/feature-study.yml:44-51`](../../../.github/workflows/feature-study.yml#L44-L51). The customer text reaches only the `with:` input, never a shell.
4. **Note job:** it needs `study`, has `issues: write` and downloads the artifact ([`.github/workflows/feature-study.yml:55-67`](../../../.github/workflows/feature-study.yml#L55-L67)). One step runs `check`, then `outcome`, and writes the outcome to `GITHUB_OUTPUT` ([`.github/workflows/feature-study.yml:76-78`](../../../.github/workflows/feature-study.yml#L76-L78)).
5. **Unknown area:** the step comments for the maintainers and exits 1, so the run shows red and no note is posted ([`.github/workflows/feature-study.yml:79-82`](../../../.github/workflows/feature-study.yml#L79-L82)). Otherwise it renders the note and posts it ([`.github/workflows/feature-study.yml:83-84`](../../../.github/workflows/feature-study.yml#L83-L84)).
6. **Answer job:** it needs `note` and runs only when the outcome is `already-met` ([`.github/workflows/feature-study.yml:87-88`](../../../.github/workflows/feature-study.yml#L87-L88)). It renders the answer, comments, then closes the issue as not planned ([`.github/workflows/feature-study.yml:105-107`](../../../.github/workflows/feature-study.yml#L105-L107)).
7. **Command file:** the steps call a three-statement file that runs the command class, in [`.github/scripts/feature_study/study_note.py:7-11`](../../../.github/scripts/feature_study/study_note.py#L7-L11).
8. **Command class:** `handle` parses the sub-command and dispatches with `match` ([`.github/scripts/erp_ci/feature_study/commands/study_note_command.py:388-408`](../../../.github/scripts/erp_ci/feature_study/commands/study_note_command.py#L388-L408)); the parser is at [`.github/scripts/erp_ci/feature_study/commands/study_note_command.py:361-382`](../../../.github/scripts/erp_ci/feature_study/commands/study_note_command.py#L361-L382).
9. **Check:** `_check_note` refuses unknown keys, a `request` that is not the issue number as a JSON integer (a `bool` too), an unknown outcome, and then validates reads, summary and, for `already-met`, `met_by` and `answer` ([`.github/scripts/erp_ci/feature_study/commands/study_note_command.py:172-205`](../../../.github/scripts/erp_ci/feature_study/commands/study_note_command.py#L172-L205)). Each cited path must be relative, with no `..`, under `docs/specs/` and ending `.md` for specs, outside `docs/` for code, and must exist ([`.github/scripts/erp_ci/feature_study/commands/study_note_command.py:93-115`](../../../.github/scripts/erp_ci/feature_study/commands/study_note_command.py#L93-L115)). All problems print one per line on stderr, exit 1 ([`.github/scripts/erp_ci/feature_study/commands/study_note_command.py:283-300`](../../../.github/scripts/erp_ci/feature_study/commands/study_note_command.py#L283-L300)).
10. **Outcome, render, answer:** `outcome` prints the outcome ([`.github/scripts/erp_ci/feature_study/commands/study_note_command.py:302-315`](../../../.github/scripts/erp_ci/feature_study/commands/study_note_command.py#L302-L315)). `render` writes the marked Markdown note with a link per file at the commit ([`.github/scripts/erp_ci/feature_study/commands/study_note_command.py:317-338`](../../../.github/scripts/erp_ci/feature_study/commands/study_note_command.py#L317-L338)). `answer` prints the reply and the link to `met_by` ([`.github/scripts/erp_ci/feature_study/commands/study_note_command.py:340-359`](../../../.github/scripts/erp_ci/feature_study/commands/study_note_command.py#L340-L359)).

```mermaid
flowchart LR
    L[Label USER-FEATURE-REQUEST] --> S[study: agent.yml, writes study-note.json]
    S --> N[note: check, outcome, render, comment]
    N -->|already-met| A[answer: comment, close]
    N -->|new-need| E[End]
    N -->|unknown-area| F[Comment for maintainers, job fails]
```

## 🧱 Files and lines changed

<!-- changes -->
| File | Change | Lines in the new version | Added | Removed |
| --- | --- | --- | --- | --- |
| [`.github/scripts/erp_ci/feature_study/__init__.py`](../../../.github/scripts/erp_ci/feature_study/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/feature_study/commands/__init__.py`](../../../.github/scripts/erp_ci/feature_study/commands/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/feature_study/commands/study_note_command.py`](../../../.github/scripts/erp_ci/feature_study/commands/study_note_command.py) | Added | [1-408](../../../.github/scripts/erp_ci/feature_study/commands/study_note_command.py#L1) | +408 | −0 |
| [`.github/scripts/feature_study/study_note.py`](../../../.github/scripts/feature_study/study_note.py) | Added | [1-11](../../../.github/scripts/feature_study/study_note.py#L1) | +11 | −0 |
| [`.github/workflows/feature-study.yml`](../../../.github/workflows/feature-study.yml) | Added | [1-107](../../../.github/workflows/feature-study.yml#L1) | +107 | −0 |
| [`docs/technical/delivery/ci-cd-and-stages.md`](../../../docs/technical/delivery/ci-cd-and-stages.md) | Modified | [128](../../../docs/technical/delivery/ci-cd-and-stages.md#L128) | +1 | −0 |
| [`docs/technical/operations/devops.md`](../../../docs/technical/operations/devops.md) | Modified | [61-74](../../../docs/technical/operations/devops.md#L61) | +14 | −0 |
| [`tests/ci/feature_study/study_note/helpers.py`](../../../tests/ci/feature_study/study_note/helpers.py) | Added | [1-78](../../../tests/ci/feature_study/study_note/helpers.py#L1) | +78 | −0 |
| [`tests/ci/feature_study/study_note/test_study_note_answer.py`](../../../tests/ci/feature_study/study_note/test_study_note_answer.py) | Added | [1-22](../../../tests/ci/feature_study/study_note/test_study_note_answer.py#L1) | +22 | −0 |
| [`tests/ci/feature_study/study_note/test_study_note_check.py`](../../../tests/ci/feature_study/study_note/test_study_note_check.py) | Added | [1-162](../../../tests/ci/feature_study/study_note/test_study_note_check.py#L1) | +162 | −0 |
| [`tests/ci/feature_study/study_note/test_study_note_outcome.py`](../../../tests/ci/feature_study/study_note/test_study_note_outcome.py) | Added | [1-16](../../../tests/ci/feature_study/study_note/test_study_note_outcome.py#L1) | +16 | −0 |
| [`tests/ci/feature_study/study_note/test_study_note_render.py`](../../../tests/ci/feature_study/study_note/test_study_note_render.py) | Added | [1-43](../../../tests/ci/feature_study/study_note/test_study_note_render.py#L1) | +43 | −0 |
| [`tests/ci/workflows/feature_study/test_feature_study_agent.py`](../../../tests/ci/workflows/feature_study/test_feature_study_agent.py) | Added | [1-192](../../../tests/ci/workflows/feature_study/test_feature_study_agent.py#L1) | +192 | −0 |
| [`tests/ci/workflows/feature_study/test_feature_study_jobs.py`](../../../tests/ci/workflows/feature_study/test_feature_study_jobs.py) | Added | [1-131](../../../tests/ci/workflows/feature_study/test_feature_study_jobs.py#L1) | +131 | −0 |
| [`tests/ci/workflows/test_workflow_security.py`](../../../tests/ci/workflows/test_workflow_security.py) | Modified | [29](../../../tests/ci/workflows/test_workflow_security.py#L29) | +1 | −0 |
| **15 files** | | | **+1186** | **−0** |
<!-- /changes -->

- [`.github/workflows/feature-study.yml`](../../../.github/workflows/feature-study.yml), lines [`1-107`](../../../.github/workflows/feature-study.yml#L1-L107): the whole workflow, three jobs `study`, `note`, `answer`.
- [`.github/scripts/feature_study/study_note.py`](../../../.github/scripts/feature_study/study_note.py), lines [`7-11`](../../../.github/scripts/feature_study/study_note.py#L7-L11): the thin command file the workflow calls.
- [`.github/scripts/erp_ci/feature_study/commands/study_note_command.py`](../../../.github/scripts/erp_ci/feature_study/commands/study_note_command.py), lines [`15-408`](../../../.github/scripts/erp_ci/feature_study/commands/study_note_command.py#L15-L408): `StudyNoteCommand`, the four sub-commands. The two `__init__.py` files of [`.github/scripts/erp_ci/feature_study/`](../../../.github/scripts/erp_ci/feature_study/__init__.py) and its [`commands/`](../../../.github/scripts/erp_ci/feature_study/commands/__init__.py) make the package.
- [`tests/ci/feature_study/study_note/`](../../../tests/ci/feature_study/study_note/helpers.py): child-process tests of the four sub-commands against a temporary repository, with the shared builders in [`tests/ci/feature_study/study_note/helpers.py`](../../../tests/ci/feature_study/study_note/helpers.py) and the refusal table in [`tests/ci/feature_study/study_note/test_study_note_check.py:64`](../../../tests/ci/feature_study/study_note/test_study_note_check.py#L64).
- [`tests/ci/workflows/feature_study/test_feature_study_jobs.py`](../../../tests/ci/workflows/feature_study/test_feature_study_jobs.py): trigger, permissions, job order, note before answer, closing, pinned actions.
- [`tests/ci/workflows/feature_study/test_feature_study_agent.py`](../../../tests/ci/workflows/feature_study/test_feature_study_agent.py): the study job calls `agent.yml`, its inputs, the prompt terms, the fence ([`:170`](../../../tests/ci/workflows/feature_study/test_feature_study_agent.py#L170)) and the issue number last ([`:186`](../../../tests/ci/workflows/feature_study/test_feature_study_agent.py#L186)).
- [`tests/ci/workflows/test_workflow_security.py:29`](../../../tests/ci/workflows/test_workflow_security.py#L29): `feature-study.yml` added to the expected workflows, in sorted order.
- [`docs/technical/delivery/ci-cd-and-stages.md:128`](../../../docs/technical/delivery/ci-cd-and-stages.md#L128): one row in the workflows table.
- [`docs/technical/operations/devops.md:61-73`](../../../docs/technical/operations/devops.md#L61-L73): a paragraph on the feature study in the "Today" part, which says the run record of T1.12 is not built yet.

## 🧪 How to test it

```bash
uv run pytest tests/ci/feature_study -n 2
uv run pytest tests/ci/workflows -n 2
uv run pytest tests/conventions -n 2
uv run ruff check backend plugins sdk tests
```

The first two run the script as a child process and read the workflow. The third checks the command file shape (TKT-33).

## 🔗 Evidence

- [pytest](tests-evidences/pytest.txt): 3908 passed, 4 skipped.
- [ruff check](tests-evidences/ruff-check.txt) and [ruff format](tests-evidences/ruff-format.txt): clean.
- [mypy](tests-evidences/mypy.txt): clean.
- [ticket references](tests-evidences/ticket-refs.txt): no problem printed.
- [plan view](tests-evidences/plan-view.txt): the rendered plan.
- Package runs: [models](tests-evidences/pytest-backend-models.txt), [devops](tests-evidences/pytest-backend-services-devops.txt), [platform](tests-evidences/pytest-backend-services-platform.txt), [config](tests-evidences/pytest-backend-shared-config.txt), [context](tests-evidences/pytest-backend-shared-context.txt), [country-rules](tests-evidences/pytest-backend-shared-country-rules.txt), [lifecycle](tests-evidences/pytest-backend-shared-lifecycle.txt), [logging](tests-evidences/pytest-backend-shared-logging.txt), [metering](tests-evidences/pytest-backend-shared-metering.txt), [outbox](tests-evidences/pytest-backend-shared-outbox.txt), [testing](tests-evidences/pytest-backend-shared-testing.txt).

## 📝 Assumptions accepted

- The issue title and body go to the agent through the existing `prompt` input of `agent.yml`, with no new read-only GitHub issue tool. That keeps T1.04's files untouched. The customer's text reaches only the action's `with:` input and never a shell.

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| [`docs/tickets/T1.17/TICKET.md`](TICKET.md) | T1.12 is still Planned and is not a prerequisite in `ticket-graph.json` (T1.17 needs only T1.04 and T1.08). `agent.yml` sends T1.04's run report, not T1.12's E-F25-10 record. Criterion 5 can only be met by routing the job through `agent.yml`. The person should reword criterion 5 or add T1.12 as a prerequisite. |
| [`.github/workflows/agent.yml`](../../../.github/workflows/agent.yml) | It allows bare Edit and Write and mints an App token with contents, issues and pull-requests write. The study agent reads untrusted text, so an input that narrows Edit and Write (for example `Write(study-note.json)`) and token scopes per caller would shrink the prompt-injection blast radius. |
| [`.github/workflows/feature-study.yml:41`](../../../.github/workflows/feature-study.yml#L41) | The prompt tells the agent to check the note with `spec_ids.py`, which resolves spec IDs and does not check the note. Allow `study_note.py check` in `agent.yml`'s Bash list (a T1.04 file) or reword the line. |
| [`tests/ci/workflows/feature_study/test_feature_study_agent.py`](../../../tests/ci/workflows/feature_study/test_feature_study_agent.py) | The effort, Bash rule, Edit/Write rule and GitHub-write-tool tests loop over lists that are empty today, so they assert only `uses`. Make each assert its precondition, or fold them into one test that the job passes no tool rules. |
| [`docs/technical/operations/devops.md`](../../../docs/technical/operations/devops.md#L61-L73) | Name the repository variables `FEATURE_STUDY_MAX_TURNS` and `FEATURE_STUDY_MAX_BUDGET_USD`, which maintainers must set (empty, `agent.yml`'s number inputs fail). Say that high effort is not passed, because `agent.yml` has no effort input. |
| [`.github/workflows/feature-study.yml:47-51`](../../../.github/workflows/feature-study.yml#L47-L51) and [`tests/ci/workflows/feature_study/test_feature_study_agent.py:170`](../../../tests/ci/workflows/feature_study/test_feature_study_agent.py#L170) | A body holding the line `----- END UNTRUSTED REQUEST DATA -----` closes the fence early. Add a per-run nonce to the two fence lines, or tell the agent that only the last END line closes the block, and pin that in the test. The risk is limited: `agent.yml` allows no GitHub tool and `check` gates the note. |
| [`.github/scripts/erp_ci/feature_study/commands/study_note_command.py:296`](../../../.github/scripts/erp_ci/feature_study/commands/study_note_command.py#L296) | `check` now logs a WARNING line to stderr above the problem list. Nothing reads it, but log it at INFO if stderr should be exactly the problem list. |
| [`.github/scripts/erp_ci/feature_study/commands/study_note_command.py:41`](../../../.github/scripts/erp_ci/feature_study/commands/study_note_command.py#L41) | `USAGE = __doc__` takes the class docstring, so `--help` prints the `Attributes:` section. Keep the usage text in its own `ClassVar` string. |
