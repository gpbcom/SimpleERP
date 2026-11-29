I approve T1.09. Both blocking findings from the earlier review are fixed, and the fixes add no new blocking defect.

# T1.09: Review note

**Verdict:** ✅ Approved (confirm fixes, round 1) · **Branch:** `feature/tickets`

The earlier review had two blocking findings. Both are resolved: the read API now serves the fields the console reads, and every image folder has its own image name. The fixes add no blocking defect. Three follow-ups are left.

## What changed

- **The read contract matches the console.** A request now carries three more fields:
  - `state`: `Active`, the E-F25-01 lifecycle state.
  - `examples`: the examples the customer gave, empty for a private request.
  - `case_state`: the E-F25-12 security case state, `reported` for a private request and null for a public one.
- **The State filter of the list works.** The facets and filters of `GET /v1/intake/requests` are now `state`, `company` and `kind`, so the State column, facet and filter of S-F25-L01 work against the real service.
- **BR-F25-12 is enforced in two places.**
  - The model refuses a private request that holds a text, an issue or an example.
  - The model refuses a `case_state` that does not match the request's kind: private requests must say `reported`, public ones must have none.
  - The reader also blanks the text, the issue and the examples of a security report.
- **The console has its own image name.** `frontend/devops` builds the image `devops-console` and `backend/services/devops` keeps `devops`. In CI, the SBOM artifacts and the image pushes no longer collide, and `compose.e2e.yaml` runs the console's own image.

## Acceptance criteria

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. Every screen and list, in each of its states, is covered by Playwright against its images (D120) | tests-evidences/playwright-frontend-devops.txt (182 passed) | ✅ Pass |
| 2. A bug sent from S-F25-01 is received (UC-F25-01, BR-F25-09) | report-a-bug.e2e.ts "a sent bug shows the status received…" | ✅ Pass |
| 3. A security issue, when sent, is private (BR-F25-12) | test_request_routes.py `test_a_security_report_is_read_with_exactly_the_keys_of_the_console`; report-a-bug.e2e.ts | ✅ Pass |
| 4. A screenshot is masked before it is sent | maskPixels.test.ts; report-a-bug.e2e.ts | ✅ Pass |
| 5. A need sent from S-F25-02 is received, and its example is shown | request-a-feature.e2e.ts; test_request_routes.py (exact keys, `examples`) | ✅ Pass |
| 6. A filed bug shows one USER feature and one ticket on S-F25-03 (BR-F25-02) | user-ticket.e2e.ts "Criterion 6…"; test_user_ticket_routes.py | ✅ Pass |
| 7. The first page of each list shows within 1 second (D408) | lists/*.e2e.ts "the first row shows within 1000 ms…" | ✅ Pass (console side only) |

The other checks are green: pytest devops (1269 passed), the repository's tests (3516 passed, 4 skipped), lint, typecheck, mypy, ruff, docker build and trivy for both images, and compose up.

## Look at first

- **Privacy of a security report (BR-F25-12):**
  - `backend/services/devops/src/erp_devops/models/reads/items/request_item.py`, `validate_private_holds_no_details`
  - `backend/services/devops/src/erp_devops/service/reads/request_reader.py`, `_item`
- **Image names:** `.github/scripts/erp_ci/changes/change_discovery.py` (`IMAGE_NAMES`, `image_name`) and `compose.e2e.yaml` (`devops-console`).
- **Still open from round 1, not blocking:**
  - Requests are still read with no identity and no scoping to the caller's company. That waits for T02 (P2) and must be read before any deployment.

## Assumptions accepted

- `state` is always `Active` for now: the intake store has no later state for a request.
- `case_state` starts at `reported` for a private request, which is where an E-F25-12 case starts. No triage of security cases exists yet.
- The console's image is `devops-console`, the same as its compose service. No published image changes, since the console has never been published.

## Follow-ups

- Add a test that every image name of the real layout is unique (`detect_changes.py --all`), not only the devops pair. Read the test helper's `IMAGE_NAMES` from `ChangeDiscovery` instead of keeping a copy.
- Make `state` and `case_state` `StrEnum`s in `models/reads/enums/`, as `RequestState` and `RequestKind` already are.
- Name the console's image `<repo>-devops-console` in any README or workflow comment that gives image names.
- Carried from round 1:
  - **Identity and company scoping (T02):** fill the company and reporter from the signed-in user, and scope the request reads to the caller's company.
  - **GitHub reads:** cache the installation token, and search both labels at once.
  - **Measurement:** time the 1-second first page on the service side.
  - **S-F25-L01:** open each row in the screen of its `kind`.
  - **Paging:** send the opaque `next_cursor` instead of a plain offset.
  - **Read errors:** log at ERROR before `SEReadNotFoundError` and give the read errors their own catalogue codes.
  - **README:** the devops README still says the screens "come with T1.09".
