# T1.11: Review note

**Verdict:** ✅ Approved · **Branch:** `ticket/T1.11`

## What changed

- The `devops` service models the triage of a USER ticket (E-F25-11): `Triage` with severity, priority rank, `acknowledge_by` and `resolve_by` or `resolve_at_next_release`, a stage (triaged, acknowledged, resolved) and a state (on time, late).
- The targets per severity live in a new `triage_targets` section of `conf/app.yaml`, with the defaults of BR-F25-14. Each level names exactly one resolution, either hours or the next release, and `resolve_at_next_release` defaults from `resolve_within_h` (the person's decision).
- `TriageService` uses an injected `Clock` to count the targets from the moment of triage, gives the time left in seconds, marks a triage Late strictly after a target that still applies (late stays late), and runs only the lifecycle edges of E-F25-11.
- `TriagePrioritiser` ranks tickets from their `Reach`: companies, then users, then votes, with the ticket number breaking a tie. No weights are invented.
- The target models are plain Pydantic, not the AGPL `ConfigSection`, to keep the D388 boundary.

## Acceptance criteria

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. Targets come from configuration with the BR-F25-14 defaults | `test_app_yaml_triage_targets.py` (`test_the_file_writes_the_targets_of_the_business_rule`, `test_a_value_changed_in_the_file_is_the_value_loaded`), `test_targets.py::test_every_severity_has_its_default_target`, `test_a_custom_configuration_changes_the_target` | ✅ Pass |
| 2. Invoices failing for 40 companies: critical, 4 hours and 2 days | `test_targets.py::test_a_critical_triage_gets_the_targets_of_the_specification_example`, `test_triage_prioritiser.py::test_forty_companies_come_before_three_companies_with_many_votes` | ✅ Pass (the severity is the maintainer-confirmed input) |
| 3. A label typo: low, next release | `test_targets.py::test_a_low_triage_has_no_acknowledgement_and_waits_for_the_next_release` | ✅ Pass |
| 4. A target passed: Late and flagged to the maintainers | `test_lateness.py` (`test_a_triage_not_acknowledged_after_its_target_is_late`, `test_flagging_returns_only_the_late_triages_in_input_order`, `test_each_flagged_ticket_is_logged_as_a_warning_with_its_number`) | ✅ Pass |
| 5. With a fixed clock, the time left is the target minus the clock on every run | `test_time_left.py` (`test_the_time_left_is_the_target_minus_the_clock`, `test_two_calls_with_the_same_clock_give_the_same_answer`) | ✅ Pass |
| 6. The Triage model has the six model tests, and ruff, mypy and pytest pass | `models/triage/test_triage.py`, `tests-evidences/ruff-check.txt`, `ruff-format.txt`, `mypy.txt`, `pytest-backend-services-devops.txt` (1643 passed), `pytest.txt` | ✅ Pass |

## Look at first

- The lifecycle and lateness rules: `check`, `acknowledge`, `resolve` and `_seconds_left` in `backend/services/devops/src/erp_devops/service/triage/triage_service.py`. A late triage that was never acknowledged cannot be acknowledged, and a triaged triage that is on time cannot be resolved.
- The derived default of the resolution: the `mode="before"` model validator in `backend/services/devops/src/erp_devops/models/config/triage_targets/triage_target.py`.
- The defaults and their YAML twin: `backend/services/devops/src/erp_devops/models/config/triage_targets/triage_targets_config.py` and `backend/services/devops/conf/app.yaml`.
- Identity, permissions and company data isolation: nothing to read. There is no endpoint, no storage, no company data and no secret, and the logs hold only ticket numbers and target times.

## Assumptions accepted

- Severity is confirmed by the maintainer, not derived from the effect: accepted (UC-F25-21, BR-F25-07).
- The priority is a lexicographic rank with no invented weights: accepted (TKT-8).
- Targets are in whole hours, normal is 5 days then the next release, and low has no acknowledgement target: accepted as the conservative reading of BR-F25-14.
- The next release is a flag that never makes a triage late: accepted (TICKET.md).
- The stage and state are split, with only the E-F25-11 edges allowed: accepted.
- Flagged means Late, returned by `flag_late()` and logged as a WARNING, with no notification channel: accepted, since notifications are out of scope.
- The target models are plain Pydantic, not `ConfigSection`: accepted (D388, and the boundary test passes).
- K17 only redrew the graphs: accepted, since `readmes.py check` passes and the README triage section matches the code apart from the follow-ups below.

## Follow-ups

- `_seconds_left` truncates toward zero, so lateness shows up to one second late. Use `math.floor` and add a test half a second past the target.
- The devops README state diagram leaves out Acknowledged to Late and draws Late as a stage rather than the state.
- "A company may change each of them" should say that the operator sets the targets in `conf/app.yaml`.
- There are two different `FixedClock` test helpers with the same name. Keep one.
