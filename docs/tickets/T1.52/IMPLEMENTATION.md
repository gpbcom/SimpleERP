# T1.52: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- The chart runs its own PostgreSQL with the Compose image, or uses another server, with three users and no password in a manifest or in the values ([TICKET.md](TICKET.md), [D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md)).
- The policies admit the service's pods alone on the database's port ([TICKET.md](TICKET.md)).
- The chart never renders a Secret, as an existing test requires ([`tests/infra/helm/devops/database/test_database_connection.py:90`](../../../tests/infra/helm/devops/database/test_database_connection.py#L90)).
- The service reads its secrets as files of `/run/secrets` and applies no environment override yet ([PLAN.md](PLAN.md), assumptions).
- AGENT.md: no module-level code or function, one class per file, at most five Python files per folder ([`AGENT.md`](../../../AGENT.md)).
- A missing tool is no failure for a test ([PLAN.md](PLAN.md), K03).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | Who may reach another server | Fail the rendering without `database.peers` | `required`, which accepts an empty list | The operator must list the peers |
| [D2](#d2) | The owner's rights | Owner is the image's superuser | A separate superuser | The service's pod holds a superuser's password |
| [D3](#d3) | Passwords in the first-start script | psql reads them from files | Shell variables or `-v` on the command line | psql-specific syntax |
| [D4](#d4) | The service's password volume | Owner and service entries only | Mount the whole Secret | One more list to maintain |
| [D5](#d5) | The database's own network policy | Pod selector alone, `egress: []` | Add a `namespaceSelector` | Same namespace only |
| [D6](#d6) | Where the Secret comes from | Operator creates it, chart never renders it | Render a Secret | The operator has one more step |
| [D7](#d7) | The claim and the mount | Selector labels only, `/var/lib/postgresql`, claims retained | Version label, mount `/data` with `PGDATA` | Claims stay after delete |
| [D8](#d8) | Probes | `pg_isready` over 127.0.0.1 | Socket or `tcpSocket` | Timings are the worker's own |
| [D9](#d9) | The service's variables | `merge` of `env` over `databaseEnv`, one range | Two ranges with a skip check | An empty string cannot override |
| [D10](#d10) | Resource names | Built from the chart name, fullname cut to 43 | Hard-coded name, or cut the whole to 52 | One more helper |
| [D11](#d11) | Test helpers | One `DatabaseChart` class, `named()` lookups | `conftest.py` fixtures, copies, positional lookups | `helm` runs on every test |
| [D12](#d12) | The users test | Class-scoped container, skipped without tools | A container per test, or failing | No proof where Docker is missing |
| [D13](#d13) | The documents | A paragraph in `deployment.md`, a Usage section in the README | A new section or table rows | The limits sit in Usage |
| [D14](#d14) | The service on one machine | A profile of the one Compose file, with the chart's script | A Compose file of its own | The variables are written twice, compared by a test |
| [D15](#d15) | The server and the laptop in one file | One profile each, over shared blocks | An address in a variable, or an overlay file | Two services are declared twice, with their ports |

## <a id="d1"></a>D1: Who may reach another server

**Chosen:** an `if` that fails when `database.host` is set without `database.peers` · **Where:** [`networkpolicy.yaml:29-42`](../../../infra/helm/charts/devops/templates/networkpolicy.yaml#L29-L42) · **Source:** K07, plan

| Option | For | Against |
| --- | --- | --- |
| ✅ Explicit `fail` with the message | An empty peer list in a NetworkPolicy means every address, so the failure is safer. The message names `database.peers`, which a test checks | The operator must say where the server is |
| `required` | Shorter | It accepts an empty list |

**Trade-off:** a NetworkPolicy cannot name a host, so another server costs one more value. The plan took the narrowest option because no specification settles it.

**Revisit when:** T1.53 or T2.08 settles how the hosted side connects.

## <a id="d2"></a>D2: The owner's rights

**Chosen:** the owner is `POSTGRES_USER`, so the superuser of the chart's own server · **Where:** [`database-statefulset.yaml:42-43`](../../../infra/helm/charts/devops/templates/database-statefulset.yaml#L42-L43) · **Source:** plan, accepted by the reviewer

| Option | For | Against |
| --- | --- | --- |
| ✅ Owner is the superuser | D593 names three users, and this adds no fourth | The service applies the migrations at startup, so its pod holds a superuser's password |
| A separate superuser | The owner could have fewer rights | A fourth user, which D593 does not name |

**Trade-off:** simplicity against blast radius. The reviewer named this the main one to accept.

**Revisit when:** T1.53 writes the migrations and shows which rights they need.

## <a id="d3"></a>D3: Passwords in the first-start script

**Chosen:** a backquoted `\set ... cat` in psql, used as `:'service_password'`, in a quoted heredoc · **Where:** [`files/create-users.sh:7-12`](../../../infra/helm/charts/devops/files/create-users.sh#L7-L12) · **Source:** K05

| Option | For | Against |
| --- | --- | --- |
| ✅ psql reads the files | The passwords reach no manifest, command line or log | psql-specific syntax |
| Shell variables expanding into the SQL | Plain shell | The password is in the script text |
| `-v password=$(cat ...)` | Short | The password is on a command line |

**Trade-off:** portability of the script is given up, which does not matter since it runs only in this image.

**Revisit when:** the image changes its shell or psql.

## <a id="d4"></a>D4: The service's password volume

**Chosen:** the volume lists the owner and service entries only · **Where:** [`deployment.yaml:73-80`](../../../infra/helm/charts/devops/templates/deployment.yaml#L73-L80) · **Source:** K06

| Option | For | Against |
| --- | --- | --- |
| ✅ Two items | The loader's password never reaches the service, as D593 gives it no route to write source data | The list must follow the Secret's entries |
| The whole Secret | No list | The service would hold the loader's password |

**Trade-off:** one list to maintain for a smaller secret surface.

**Revisit when:** the service needs a third entry.

## <a id="d5"></a>D5: The database's own network policy

**Chosen:** one ingress peer, a `podSelector` of the service's labels, and `egress: []` with both types · **Where:** [`database-networkpolicy.yaml:15-24`](../../../infra/helm/charts/devops/templates/database-networkpolicy.yaml#L15-L24) · **Source:** K07

| Option | For | Against |
| --- | --- | --- |
| ✅ `podSelector` alone | Limits the peer to the same namespace | A loader in another namespace cannot reach the server |
| Add a `namespaceSelector` | Another namespace could connect | Criterion 5 asks for the service's pods alone |

**Trade-off:** the hosting side cannot reach the chart's own server, accepted and left to T1.53.

**Revisit when:** T1.53 says how the loader connects.

## <a id="d6"></a>D6: Where the Secret comes from

**Chosen:** the operator creates `devops-database`, the chart renders no Secret · **Where:** [`values.yaml:59-60`](../../../infra/helm/charts/devops/values.yaml#L59-L60) · **Source:** plan

| Option | For | Against |
| --- | --- | --- |
| ✅ Operator's Secret | No password in a manifest or the values, and the existing test that refuses a rendered Secret passes | The operator creates it before the install |
| Render a Secret from values | One command | A password in the values, against the criterion |

**Trade-off:** one install step. The only secret-like key allowed is `database.secretName`, compared as a full path ([`test_devops_values.py:62`](../../../tests/infra/helm/devops/test_devops_values.py#L62), K02).

**Revisit when:** the platform provides secrets by another route.

## <a id="d7"></a>D7: The claim and the mount

**Chosen:** the claim template has the selector labels only, the mount is `/var/lib/postgresql` with no `PGDATA`, and the claims are retained · **Where:** [`database-statefulset.yaml:97-110`](../../../infra/helm/charts/devops/templates/database-statefulset.yaml#L97-L110) · **Source:** K05, plan

| Option | For | Against |
| --- | --- | --- |
| ✅ Selector labels, `/var/lib/postgresql` | `volumeClaimTemplates` are immutable, so a version label would break every upgrade. The mount follows the PostgreSQL 18 image layout and the Compose file | Retained claims stay after a delete |
| Full labels on the claim | Uniform labels | Breaks later upgrades |
| `/var/lib/postgresql/data` and `PGDATA` | Older layout | Does not follow the Compose file |

**Trade-off:** data survive a release deletion, as the ticket asks, at the cost of manual clean-up.

**Revisit when:** the image's major version changes.

## <a id="d8"></a>D8: Probes

**Chosen:** exec probes `pg_isready -h 127.0.0.1 -p <port>` · **Where:** [`database-statefulset.yaml:52-69`](../../../infra/helm/charts/devops/templates/database-statefulset.yaml#L52-L69) · **Source:** K05

| Option | For | Against |
| --- | --- | --- |
| ✅ `pg_isready` over TCP | The temporary server of the first start listens on the socket only, so it passes only once the real server is up | The timings are the worker's own |
| Over the socket | Simple | It passes during the temporary start |
| `tcpSocket` | No exec | Not described by a worker beyond the alternative |

**Trade-off:** no specification gives timings. Five minutes for the first start is conservative.

**Revisit when:** a measured start time exists.

Open point: a first start that fails midway leaves a ready server without the users (follow-up of the review).

## <a id="d9"></a>D9: The service's variables

**Chosen:** `merge (dict) <env> <databaseEnv>`, then one range · **Where:** [`deployment.yaml:37`](../../../infra/helm/charts/devops/templates/deployment.yaml#L37) · **Source:** K06

| Option | For | Against |
| --- | --- | --- |
| ✅ One merge | `merge` keeps the first value, so the operator's `env` wins and no name is written twice | Sprig's `merge` treats an empty value as unset, so an empty string cannot override |
| Two ranges with a skip check | Explicit | Longer |
| `mergeOverwrite` with the database map first | Also an override | Not the form chosen by the worker |

**Trade-off:** no empty-string override of a database variable, accepted by the reviewer.

**Revisit when:** an operator needs an empty value.

## <a id="d10"></a>D10: Resource names

**Chosen:** `<fullname cut to 43>-database`, and a selector name from `.Chart.Name` plus `-database` · **Where:** [`_helpers.tpl:26`](../../../infra/helm/charts/devops/templates/_helpers.tpl#L26) and [`_helpers.tpl:31`](../../../infra/helm/charts/devops/templates/_helpers.tpl#L31) · **Source:** K04

| Option | For | Against |
| --- | --- | --- |
| ✅ Built names | The suffix is never cut, the total stays within 52, and it follows a rename of the chart | One more helper |
| Hard-code `devops-database` | Plain | Drifts from `devops.selectorLabels` on a rename |
| Trim the whole name to 52 | One step | The suffix could be cut |

**Trade-off:** a little template code.

**Revisit when:** another chart needs the same helper.

## <a id="d11"></a>D11: Test helpers

**Chosen:** one `DatabaseChart` class, used through a `ClassVar` instance, and `named()` lookups by kind and name · **Where:** [`helpers.py:12`](../../../tests/infra/helm/devops/database/helpers.py#L12) and [`test_devops_chart.py:48`](../../../tests/infra/helm/devops/test_devops_chart.py#L48) · **Source:** K01, K02

| Option | For | Against |
| --- | --- | --- |
| ✅ One class | No duplication, imported by full path; `run()` returns the `CompletedProcess` so a test reads stderr | Each test re-runs helm, slower than a cached render |
| Fixtures in `conftest.py` | Cached render | The brief asks for one shared class |
| Copy the render into each test | No import | Duplicates, as the runners' tests do |
| Positional `[0]` lookups | Unchanged | Break once the database adds a Service and a policy |

**Trade-off:** speed for clarity. The folder now holds five Python files, the limit.

**Revisit when:** the folder needs a sixth file, or the run is too slow.

## <a id="d12"></a>D12: The users test

**Chosen:** a class-scoped generator fixture, with `try/finally` for the container and the temporary folders, skipped when helm, docker or the image is missing · **Where:** [`test_database_users.py:56-58`](../../../tests/infra/helm/devops/database/test_database_users.py#L56-L58) and [`:47`](../../../tests/infra/helm/devops/database/test_database_users.py#L47) · **Source:** K03

| Option | For | Against |
| --- | --- | --- |
| ✅ Class-scoped, skip without tools | One container start for 14 tests, teardown even if the start fails, no failure for a missing tool | An instance-method fixture, which pytest 10 removes (follow-up) |
| A container per test | Isolation | Slower |
| Session-scoped | Fewer starts | Not described beyond the alternative |
| Fail without the tools | Strict | The brief says a missing tool is no failure |

**Trade-off:** the helpers `_run` and `_write_readable` became `@classmethod` rather than `@staticmethod`, with an unused `cls`, to pass the convention test. The helpers stay in the file, which imports nothing from its folder.

**Revisit when:** the suite runs where Docker is missing.

## <a id="d13"></a>D13: The documents

**Chosen:** the database in one paragraph after the table of `deployment.md`, and the README's limits in Usage · **Where:** [`deployment.md:26-36`](../../../docs/technical/infrastructure/deployment.md#L26-L36) and [`infra/helm/README.md:223-246`](../../../infra/helm/README.md#L223-L246) · **Source:** K08, K09

| Option | For | Against |
| --- | --- | --- |
| ✅ A paragraph, and Usage | Keeps the section's shape and the steps with their consequences. The README also keeps the database as a StatefulSet with retained claims | A long paragraph |
| A new section or table rows | More room | Changes the page's shape |
| A Deployment with a standalone claim | Simpler template | A StatefulSet gives a stable pod name and its own claim |

**Trade-off:** the README gaps found in review were corrected during the owner's code review.

**Revisit when:** T1.53 and T2.08 change how the database is used.

## <a id="d14"></a>D14: The service on one machine

**Chosen:** the profile `devops` of the one Compose file, with the chart's first-start script · **Where:** [`compose.yaml`](../../../infra/compose/compose.yaml), [`files/create-users.sh`](../../../infra/helm/charts/devops/files/create-users.sh) and [`Dockerfile`](../../../backend/devops/Dockerfile) · **Source:** the owner's code review

| Option | For | Against |
| --- | --- | --- |
| ✅ A profile of `compose.yaml` | One file for every configuration, as the owner asked. The closed service is in no profile of the product (D388) | `ERP_IMAGE_TAG` is required for every profile: Compose reads the whole file before it applies one |
| A separate file, `compose.devops.yaml` | Nothing shared with the product | One more Compose file. Written first, then refused in the code review |
| Only [`compose.e2e.yaml`](../../../compose.e2e.yaml) | Already started by CI | A throwaway stack, with no password and no lasting volume |

**Trade-off:** the variables are written in the chart and in Compose. A test compares the two, so they cannot drift. The script is written once, in the chart. A test builds the image and starts the service and its database, which adds about 30 seconds to the suite once the layers are cached.

**Revisit when:** T1.53 moves the records to the database: the `devops-data` volume and the image's data folder go.

## 📝 Assumptions behind the choices

- The service ignores the `ERP__DATABASE__*` variables today: supports [D9](#d9).
- The owner is also the superuser: supports [D2](#d2).
- `database.peers` is required with another server: supports [D1](#d1).
- Grants on schemas and tables, and the loader's route, come with T1.53: supports [D2](#d2) and [D5](#d5).
- The loader's password is never given to the service: supports [D4](#d4).
- The probe timings, the 10Gi volume and the default names are the worker's own: supports [D7](#d7) and [D8](#d8).
- The database selector name is `devops-database`, not matched by the service's selectors: supports [D10](#d10).
- `create-users.sh` is sourced by the image over the local socket with trust authentication: supports [D3](#d3) and [D12](#d12).

## <a id="d15"></a>D15: The server and the laptop in one file

**Chosen:** one profile each, over shared blocks · **Where:** [`compose.yaml`](../../../infra/compose/compose.yaml) · **Source:** the owner's code review

| Option | For | Against |
| --- | --- | --- |
| ✅ A service per profile, from the shared blocks `x-platform` and `x-backoffice` | The profile alone switches the configuration. Each image and healthcheck is written once | Two services are declared twice, with their ports |
| One service, its address in a variable | No service declared twice | The person must set a variable as well as a profile, and forgetting it opens a laptop to its network |
| The overlay `compose.laptop.yaml` | No change | A second file |

**Trade-off:** a profile chooses services, not settings, so the laptop has its own `platform-laptop` and `backoffice-laptop`. A test checks that they differ from the server's by their ports and wiring only.

**Revisit when:** [`compose.e2e.yaml`](../../../compose.e2e.yaml) joins the file as the profile `e2e`.
