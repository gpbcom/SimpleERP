# T1.33: Review note

**Verdict:** ✅ Approved · **Branch:** `ticket/T1.33` (round 2, confirm fixes)

## What changed

- Round 2 fixes only the devops console README so it matches the code. The revisions screen lets the maintainer comment, and the owner (U13) only reads it. The governance catalogues are split across `locales/approval/`, `locales/agentRun/` and `locales/agentPullRequest/`. Each screen is one `*View.vue`, and the agent rights view also has an `AgentRightsEditor.vue` component.
- The test evidence was re-run on a fresh check tree (erp-checks-2174880). The devops Playwright suite passed 1830 tests and the backoffice suite 120. Lint shows warnings only, and the typecheck and the Trivy scan were run again.

## Acceptance criteria

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. Playwright covers the five screens and two lists | tests-evidences/playwright-frontend-devops.txt | ✅ Pass |
| 2. A non-maintainer sees no Approve, and the hosting engineer reads only | tests-evidences/playwright-frontend-devops.txt | ✅ Pass |
| 3. The rights screen belongs to the hosting engineer and the quality screen to the maintainer | tests-evidences/playwright-frontend-devops.txt | ✅ Pass |
| 4. An approved ticket is Ready | tests-evidences/playwright-frontend-devops.txt | ✅ Pass |
| 5. A refused ticket becomes a public vote | tests-evidences/playwright-frontend-devops.txt | ✅ Pass |
| 6. A ticket with failing spec checks waits | tests-evidences/playwright-frontend-devops.txt | ✅ Pass |
| 7. A comment leads to a revision, or a hand-over to the maintainer | tests-evidences/playwright-frontend-devops.txt | ✅ Pass |
| 8. Removed rights are applied, a merge right is refused and the audit shows | tests-evidences/playwright-frontend-devops.txt | ✅ Pass |
| 9. Costs show per kind, with budget warnings and the stop | tests-evidences/playwright-frontend-devops.txt | ✅ Pass |
| 10. Quality shows 71 % first-time approval and the spec check pass rate, and says when there are few runs | tests-evidences/playwright-frontend-devops.txt | ✅ Pass |
| 11. Every screen state of the screen page shows | tests-evidences/playwright-frontend-devops.txt | ✅ Pass |

## Look at first

- The owner's read-only access to the revisions now matches the code. Read the guard and `readOnly` line by line in `frontend/devops/src/views/agentPullRequest/RevisionsView.vue`, then the governance section and steps 21-22 of `frontend/devops/README.md`.
- The role gating of approvals, rights and quality is in `frontend/devops/src/views/approval/` and `frontend/devops/src/views/agentRun/`. These are the permission paths. Unchanged since round 1.

## Assumptions accepted

- The services behind the screens (T1.09, T1.23, T1.25) are taken as built. Accepted, because the roadmap graph names them as prerequisites.
- `frontend/devops` follows this repository's layout. Accepted, as the P1 page says.
- The terse use-case criteria are written as given. Accepted under TKT-8.
- The lifecycles are not restated in TICKET.md. Accepted, because they are in the screen pages.

## Follow-ups

- Re-run `readmes.py check --folder frontend --folder frontend/devops` with the next checks run so that `tests-evidences/readmes.txt` is dated after the README fix. It still prints nothing, and the graph digest depends only on code, which did not change.
