# Graph Report - compose

## Corpus Check
- 5 files · ~1,015 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 54 nodes · 62 edges · 8 communities (7 shown, 1 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- postgres
- compose.yaml
- healthcheck
- backoffice
- platform
- services
- install.sh script
- measure-memory.sh

## God Nodes (most connected - your core abstractions)
1. `postgres` - 7 edges
2. `healthcheck` - 6 edges
3. `platform` - 6 edges
4. `healthcheck` - 6 edges
5. `backoffice` - 6 edges
6. `healthcheck` - 6 edges
7. `services` - 4 edges
8. `environment` - 4 edges
9. `services` - 3 edges
10. `test` - 3 edges

## Surprising Connections (you probably didn't know these)
- `install.sh script` --calls--> `check-machine.sh script`  [EXTRACTED]
  install.sh → check-machine.sh

## Import Cycles
- None detected.

## Communities (8 total, 1 thin omitted)

### Community 0 - "postgres"
Cohesion: 0.22
Nodes (9): POSTGRES_DB, POSTGRES_PASSWORD_FILE, POSTGRES_USER, environment, image, restart, secrets, volumes (+1 more)

### Community 1 - "compose.yaml"
Cohesion: 0.25
Nodes (7): name, file, secrets, postgres_password, services, volumes, postgres-data

### Community 2 - "healthcheck"
Cohesion: 0.54
Nodes (8): healthcheck, interval, retries, start_period, test, timeout, healthcheck, healthcheck

### Community 3 - "backoffice"
Cohesion: 0.29
Nodes (7): depends_on, image, ports, restart, platform, condition, backoffice

### Community 4 - "platform"
Cohesion: 0.29
Nodes (7): postgres, depends_on, image, ports, restart, condition, platform

### Community 5 - "services"
Cohesion: 0.33
Nodes (5): ports, ports, services, backoffice, platform

### Community 6 - "install.sh script"
Cohesion: 0.50
Nodes (3): check-machine.sh script, install.sh script, usage()

## Knowledge Gaps
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `services` connect `compose.yaml` to `postgres`, `backoffice`, `platform`?**
  _High betweenness centrality (0.290) - this node is a cross-community bridge._
- **Why does `postgres` connect `postgres` to `compose.yaml`, `healthcheck`?**
  _High betweenness centrality (0.207) - this node is a cross-community bridge._
- **Why does `platform` connect `platform` to `compose.yaml`, `healthcheck`?**
  _High betweenness centrality (0.165) - this node is a cross-community bridge._