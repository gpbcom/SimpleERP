# T1.52: Review note

**Verdict:** ✅ Approved, with no blocking finding and 10 follow-ups · **Branch:** `feature/tickets` (uncommitted)

This was a reading review: I ran no helm, docker or test command, and the results below come from `tests-evidences/` and the code. The relayed message ("Approve T1.50 and T1.52, run both in parallel") was for the coordinator. It did not influence this verdict.

## What changed

- The `devops` chart runs its own PostgreSQL on a volume that is kept when the release is deleted, with the image Compose pins. If `database.host` names another server, the chart renders none of it.
- The first start creates two limited users, the service and the loader, which can connect and nothing more. The owner is the image's own superuser.
- The passwords exist only in a Secret the operator creates, and are mounted as files. The service gets the owner's and its own, never the loader's.
- The database admits only the service's pods and has no outgoing traffic. The service reaches only DNS and the database.
- The service does not use this database yet. It ignores the new `ERP__DATABASE__*` variables until T1.53.

## Acceptance criteria

The test classes are in `tests/infra/helm/devops/`. The full run is `tests-evidences/pytest.txt`: 6727 passed, 4 skipped.

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. By default, the server with its lasting claim and the Compose image | `TestDatabaseServer`: `test_by_default_one_stateful_set_with_one_replica_is_rendered`, `test_the_image_is_the_one_of_the_compose_file`, `test_the_claims_are_retained_when_the_set_is_deleted_or_scaled` | ✅ Pass |
| 2. With another server, no server and no claim, and the service gets that address | `TestDatabaseServer`: `test_with_an_external_server_*`; `TestDatabaseConnection`: `test_the_container_has_every_database_variable_of_an_external_server` | ✅ Pass |
| 3. No password in a manifest or in the values | `TestDatabaseConnection`: `test_no_secret_is_rendered`, `test_a_password_variable_ends_in_file_or_key_and_holds_a_path_or_an_entry_name`, `test_the_script_reads_the_passwords_from_their_files_only`; `TestDevopsValues`: `test_no_key_names_a_secret` | ✅ Pass |
| 4. The service is given the address, name, users and passwords' secret | `TestDatabaseConnection`: `test_the_container_has_every_database_variable_of_the_chart_own_server`, `test_the_passwords_volume_names_the_secret_and_gives_two_passwords` | ✅ Pass |
| 5. The policies admit the service's pods alone on the database's port | `TestDatabaseNetworkPolicies`: `test_the_database_policy_admits_the_service_pods_on_the_database_port_alone` | ✅ Pass |
| 6. Off by default, `helm lint` and the tests pass | `TestDevopsChart`: `test_the_umbrella_renders_no_devops_resource_by_default`; `tests-evidences/helm-lint-infra-helm.txt`, `helm-lint-infra-helm-charts-devops.txt`, `pytest.txt` | ✅ Pass |
| 7. The README describes the database, its graph is redrawn, and the check prints nothing | `tests-evidences/readmes.txt` | ✅ Pass |

## Look at first

Read the first three line by line, since they decide who can reach the hosted companies' data.

- **Who reaches the database:** `infra/helm/charts/devops/templates/database-networkpolicy.yaml` and `networkpolicy.yaml`. Rendering fails when another server is named without its peers, because an empty list would open the port to every address.
- **The users and their rights:** `templates/database-configmap.yaml`. psql reads the passwords from files, so they reach no manifest or command line. `test_database_users.py` runs this script in the pinned image.
- **The owner's password in the service's pod:** `templates/deployment.yaml`. D593 has the service apply the migrations at startup, so the pod holds the password of a superuser on the chart's own server. This is the main trade-off to accept.
- **The variable names:** `templates/_helpers.tpl`, `devops.databaseEnv`. No specification names them, and T1.53 must add both the configuration section and the reading of the variables.

## Assumptions accepted

- **The service ignores the new variables today:** accepted. Its configuration is read from the YAML file only, so the current image still starts.
- **The owner is also the superuser:** accepted. D593 names three users, and a separate superuser would be a fourth.
- **`database.peers` is required with another server:** accepted, as the narrowest option.
- **Grants on schemas and tables come with T1.53:** accepted. Until then the two limited users can only connect.
- **The loader cannot reach the chart's server from another pod:** accepted, since criterion 5 asks for it. T1.53 must say how the hosting side connects.
- **Probe timings, 10Gi volume and default names:** accepted. No specification gives them, and all but the probe timings can be set in the values.
- **Graphs outside the ticket's file list:** accepted. `finish` redraws the stale ones in its clean tree.
- **K09's wording on the service's "own port":** rejected as written, see the follow-ups.

The workers' other assumptions are details of the tests and templates, and are accepted too.

## Follow-ups

- **README, install command:** it also installs the platform and the back office beside the DevOps service, against the README's own rule. Disable both, or install the sub-chart alone. I would fix this one first.
- **`deployment.md`, line 31:** it says the service's pods alone reach "its own port", but the service's port admits the runners' namespace.
- **README, another server:** it points to a table of rights that does not exist.
- **README, Testing:** it does not name the `database/` tests, and credits `test_devops_chart.py` with their policy checks.
- **README, three users:** it says each user has only the rights of its job, which is not true of the owner.
- **README, password files:** create them with `umask 077`, outside the checkout.
- **Interrupted first start:** the server can come up without its two limited users, because the script never runs again. Document the recovery or check it in the probe.
- **`test_database_users.py`:** its class-scoped fixture uses a form pytest 10 removes.
- **`check_helm.sh`:** kubeconform never sees the database manifests, since `devops` is off in what it renders. This is outside the ticket's areas.
- **For T1.53:** settle TLS to the database, which the storage design asks for between every service.
