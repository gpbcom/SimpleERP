# T1.03: Approval label guard

**Status:** ✅ Done · **Ticket:** [TICKET.md](TICKET.md) · **Choices and trade-offs:** [IMPLEMENTATION.md](IMPLEMENTATION.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🔭 What it does

- A workflow reports and reverts any removal of the label `needs-maintainer-approval` made by someone who is not a maintainer, the agents' and the intake's Apps included.
- While the label is on an issue, the only status its board card may have is 📥 Backlog: a card moved out of it is moved back and reported, whoever moved it.
- A maintainer's removal of the label stands, and the card may then go to Ready.
- The tests cover the label event and the project-status event, against a stand-in `gh`.

## ⚙️ How it works

1. **Triggers:** the workflow starts on `issues` `labeled` and `unlabeled`, on a `repository_dispatch` of type `projects_v2_item`, on an hourly schedule and by hand, in [`.github/workflows/approval-guard.yml:9-16`](../../../.github/workflows/approval-guard.yml#L9-L16). The sweep is `23 * * * *` at [`.github/workflows/approval-guard.yml:15`](../../../.github/workflows/approval-guard.yml#L15).
2. **One job, filtered:** the guard job skips a label event of any other label, in [`.github/workflows/approval-guard.yml:27`](../../../.github/workflows/approval-guard.yml#L27). It may only read contents and write issues ([`:30-32`](../../../.github/workflows/approval-guard.yml#L30-L32)).
3. **Tokens and call:** the step passes `GH_TOKEN` (the repository) and `PROJECT_TOKEN` (the board) and runs the script with the event name and payload, in [`.github/workflows/approval-guard.yml:37-43`](../../../.github/workflows/approval-guard.yml#L37-L43).
4. **Entry point:** `main` reads the event file and builds the guard, in [`.github/scripts/approval_guard.py:359-369`](../../../.github/scripts/approval_guard.py#L359-L369). `guard` routes the event name with a `match`: `issues` to the label handler, `repository_dispatch` to the status handler, `schedule` and `workflow_dispatch` to the sweep ([`.github/scripts/approval_guard.py:335-356`](../../../.github/scripts/approval_guard.py#L335-L356)).
5. **Label event:** `_on_label` ignores any other label ([`:247-253`](../../../.github/scripts/approval_guard.py#L247-L253)). On `unlabeled`, a maintainer is let through ([`:256-259`](../../../.github/scripts/approval_guard.py#L256-L259)). Otherwise it reads the issue's labels and cards in one query, and reverts only what is still wrong, so a second run writes nothing ([`:260-265`](../../../.github/scripts/approval_guard.py#L260-L265)). On `labeled`, it moves back a card already outside Backlog ([`:266-272`](../../../.github/scripts/approval_guard.py#L266-L272)).
6. **Who is a maintainer:** `_is_maintainer` accepts only a `User` whose collaborator role is `admin` or `maintain`; a Bot never is, and a 404 means not a maintainer ([`.github/scripts/approval_guard.py:181-189`](../../../.github/scripts/approval_guard.py#L181-L189)).
7. **Status event:** `_on_status` reads the card through its node id, and acts only on an open issue of this repository that holds the label and sits outside Backlog ([`.github/scripts/approval_guard.py:274-295`](../../../.github/scripts/approval_guard.py#L274-L295)).
8. **Sweep:** `_sweep` pages through the open labelled issues ([`:297-315`](../../../.github/scripts/approval_guard.py#L297-L315)) and checks each one's cards ([`:317-329`](../../../.github/scripts/approval_guard.py#L317-L329)).
9. **Revert and report:** `_revert` puts the label back, comments one report that cites BR-F25-07 and D441, then moves each card back ([`.github/scripts/approval_guard.py:230-240`](../../../.github/scripts/approval_guard.py#L230-L240)). The board, its status field and the Backlog option are read once and cached ([`:204-221`](../../../.github/scripts/approval_guard.py#L204-L221)); the move is a GraphQL mutation ([`:223-228`](../../../.github/scripts/approval_guard.py#L223-L228)). The comment is also printed and appended to the step summary ([`:196-202`](../../../.github/scripts/approval_guard.py#L196-L202)).
10. **No board token:** an empty `PROJECT_TOKEN` skips the board calls, still puts the label back, prints an error naming the token and exits 1 ([`.github/scripts/approval_guard.py:242-245`](../../../.github/scripts/approval_guard.py#L242-L245)).

```mermaid
flowchart TD
    A[issues labeled/unlabeled] --> G[guard]
    B[repository_dispatch projects_v2_item] --> G
    C[schedule hourly / manual] --> G
    G -->|issues| L[_on_label]
    G -->|dispatch| S[_on_status]
    G -->|schedule| W[_sweep]
    L --> M{maintainer?}
    M -->|yes| N[leave it]
    M -->|no| R[_revert]
    S --> R
    W --> R
    R --> P[put label back]
    R --> K[comment the report]
    R --> V[move card to Backlog]
```

## 🧱 Files and lines changed

<!-- changes -->
| File | Change | Lines in the new version | Added | Removed |
| --- | --- | --- | --- | --- |
| [`.github/scripts/approval_guard.py`](../../../.github/scripts/approval_guard.py) | Added | [1-373](../../../.github/scripts/approval_guard.py#L1) | +373 | −0 |
| [`.github/workflows/approval-guard.yml`](../../../.github/workflows/approval-guard.yml) | Added | [1-43](../../../.github/workflows/approval-guard.yml#L1) | +43 | −0 |
| [`docs/technical/delivery/development-process.md`](../../../docs/technical/delivery/development-process.md) | Modified | [19-30](../../../docs/technical/delivery/development-process.md#L19) | +12 | −1 |
| [`tests/ci/approval_guard/guarding.py`](../../../tests/ci/approval_guard/guarding.py) | Added | [1-54](../../../tests/ci/approval_guard/guarding.py#L1) | +54 | −0 |
| [`tests/ci/approval_guard/helpers.py`](../../../tests/ci/approval_guard/helpers.py) | Added | [1-202](../../../tests/ci/approval_guard/helpers.py#L1) | +202 | −0 |
| [`tests/ci/approval_guard/test_approval_guard_workflow.py`](../../../tests/ci/approval_guard/test_approval_guard_workflow.py) | Added | [1-66](../../../tests/ci/approval_guard/test_approval_guard_workflow.py#L1) | +66 | −0 |
| [`tests/ci/approval_guard/test_label_event.py`](../../../tests/ci/approval_guard/test_label_event.py) | Added | [1-96](../../../tests/ci/approval_guard/test_label_event.py#L1) | +96 | −0 |
| [`tests/ci/approval_guard/test_status_event.py`](../../../tests/ci/approval_guard/test_status_event.py) | Added | [1-92](../../../tests/ci/approval_guard/test_status_event.py#L1) | +92 | −0 |
| [`tests/ci/workflows/test_workflow_security.py`](../../../tests/ci/workflows/test_workflow_security.py) | Modified | [23](../../../tests/ci/workflows/test_workflow_security.py#L23) | +1 | −0 |
| **9 files** | | | **+939** | **−1** |
<!-- /changes -->

- [`.github/scripts/approval_guard.py`](../../../.github/scripts/approval_guard.py), lines [`39-356`](../../../.github/scripts/approval_guard.py#L39-L356): the `ApprovalGuard` class with its queries (lines [`63-95`](../../../.github/scripts/approval_guard.py#L63-L95)), its handlers and its sweep. It talks to GitHub only through `gh`.
- [`.github/workflows/approval-guard.yml`](../../../.github/workflows/approval-guard.yml), lines [`9-43`](../../../.github/workflows/approval-guard.yml#L9-L43): the triggers, the narrow permissions, the label filter and the call of the script.
- [`docs/technical/delivery/development-process.md`](../../../docs/technical/delivery/development-process.md), lines [`19-30`](../../../docs/technical/delivery/development-process.md#L19-L30): the Tracking bullet now names the workflow, who may remove the label, the three triggers, the hourly sweep and the need for `PROJECT_TOKEN`.
- [`tests/ci/approval_guard/helpers.py`](../../../tests/ci/approval_guard/helpers.py), lines [`26-132`](../../../tests/ci/approval_guard/helpers.py#L26-L132) and builders from [`132`](../../../tests/ci/approval_guard/helpers.py#L132): the stateful stand-in `gh` over a `world.json`, and the builders of boards and events. [`tests/ci/approval_guard/guarding.py`](../../../tests/ci/approval_guard/guarding.py) holds the `Guarding` result with its query methods.
- [`tests/ci/approval_guard/test_label_event.py`](../../../tests/ci/approval_guard/test_label_event.py) and [`tests/ci/approval_guard/test_status_event.py`](../../../tests/ci/approval_guard/test_status_event.py): the label event and the status event, the maintainer cases, the sweep, idempotence and the empty-token cases.
- [`tests/ci/approval_guard/test_approval_guard_workflow.py`](../../../tests/ci/approval_guard/test_approval_guard_workflow.py), lines [`30-34`](../../../tests/ci/approval_guard/test_approval_guard_workflow.py#L30-L34): the workflow's triggers, permissions and environment, and the check that the sweep runs at most hourly.
- [`tests/ci/workflows/test_workflow_security.py`](../../../tests/ci/workflows/test_workflow_security.py), line [`23`](../../../tests/ci/workflows/test_workflow_security.py#L23): the new workflow joins the list the security test covers.

## 🧪 How to test it

```bash
uv run pytest tests/ci/approval_guard -n 2
uv run pytest tests/ci/workflows/test_workflow_security.py -n 2
uv run ruff check .github/scripts/approval_guard.py tests/ci/approval_guard
```

The first shows both events, the maintainer and non-maintainer cases and the workflow's shape. Running the guard live needs the secret `PROJECT_TOKEN` on the repository.

## 🔗 Evidence

- [pytest](tests-evidences/pytest.txt): 2418 passed, 4 skipped.
- [ruff check](tests-evidences/ruff-check.txt) and [ruff format](tests-evidences/ruff-format.txt): clean.
- [mypy](tests-evidences/mypy.txt): clean.
- [Structure with open tickets](tests-evidences/structure-with-open-tickets.txt), [ticket references](tests-evidences/ticket-refs.txt) and [plan view](tests-evidences/plan-view.txt): clean.

## 📝 Assumptions accepted

- The hourly sweep is enough for S05's "within a minute" target. The label events and the forwarded `projects_v2_item` event are native triggers and keep that target. Only a status move that no event reports waits for the sweep, which is a fallback.

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| [`docs/technical/delivery/development-process.md`](../../../docs/technical/delivery/development-process.md) | Nothing in the repository forwards the Projects v2 `projects_v2_item` webhook as a `repository_dispatch`: GitHub Actions has no such trigger, and no forwarder is built or planned in this ticket. Until one exists, the sweep alone catches status moves. Name the ticket of the forwarder or record it as an open point. |
| [`docs/technical/delivery/development-process.md`](../../../docs/technical/delivery/development-process.md) | State which scopes `PROJECT_TOKEN` needs: the queries read the repository's issues as well as the board (repository issues read, project read and write). |
| [`.github/scripts/approval_guard.py`](../../../.github/scripts/approval_guard.py) | [`_revert`](../../../.github/scripts/approval_guard.py#L230-L240) comments "The card was moved back" before calling `_move_back`. If `_board` stops because the Backlog option is missing, the comment is already posted but untrue. Move the cards before reporting, or report a failed move on the issue. |
| [`.github/scripts/approval_guard.py`](../../../.github/scripts/approval_guard.py) | [On a status event](../../../.github/scripts/approval_guard.py#L292-L293) the actor named in the comment comes from `client_payload.sender.login` unchecked, so anyone who may send a `repository_dispatch` can put text, including @mentions, in the bot's comment. Accept only a login that matches GitHub's pattern, else write "someone". |
| [`tests/ci/approval_guard/test_approval_guard_workflow.py`](../../../tests/ci/approval_guard/test_approval_guard_workflow.py) | At [line 34](../../../tests/ci/approval_guard/test_approval_guard_workflow.py#L34) the second assertion of `test_the_sweep_runs_at_most_hourly` is always true. `minute.isdigit()` is what enforces the rule: drop the assertion or replace it with a check of the hour field. |
| [`docs/technical/delivery/development-process.md`](../../../docs/technical/delivery/development-process.md) | [Line 27](../../../docs/technical/delivery/development-process.md#L27) is about 240 characters long, while the rest of the bullet wraps near 120. Wrap it. |
| [`docs/tickets/T1.03/PLAN.md`](PLAN.md) | The plan still says the sweep runs every 5 minutes. It is not edited, because it is approved. The change to hourly is recorded as [D1 of IMPLEMENTATION.md](IMPLEMENTATION.md#d1). |
