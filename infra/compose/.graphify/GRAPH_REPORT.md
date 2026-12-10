# Graph Report - compose

## Corpus Check
- 4 files · ~1,285 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 135 nodes · 189 edges · 12 communities (11 shown, 1 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- interval
- devops
- services
- devops-console
- postgres
- platform
- devops-database
- backoffice-laptop
- secrets
- platform-laptop
- install.sh script
- measure-memory.sh

## God Nodes (most connected - your core abstractions)
1. `devops` - 12 edges
2. `test` - 10 edges
3. `interval` - 10 edges
4. `timeout` - 10 edges
5. `retries` - 10 edges
6. `start_period` - 10 edges
7. `services` - 9 edges
8. `environment` - 9 edges
9. `devops-console` - 9 edges
10. `postgres` - 8 edges

## Surprising Connections (you probably didn't know these)
- `install.sh script` --calls--> `check-machine.sh script`  [EXTRACTED]
  install.sh → check-machine.sh

## Import Cycles
- None detected.

## Communities (12 total, 1 thin omitted)

### Community 0 - "interval"
Cohesion: 0.27
Nodes (18): healthcheck, healthcheck, healthcheck, interval, retries, start_period, test, timeout (+10 more)

### Community 1 - "devops"
Cohesion: 0.11
Nodes (18): devops-database, condition, depends_on, environment, image, ports, profiles, restart (+10 more)

### Community 2 - "services"
Cohesion: 0.13
Nodes (14): depends_on, image, ports, profiles, restart, platform, name, condition (+6 more)

### Community 3 - "devops-console"
Cohesion: 0.14
Nodes (15): context, dockerfile, devops, build, condition, build, depends_on, image (+7 more)

### Community 4 - "postgres"
Cohesion: 0.18
Nodes (13): environment, DATABASE_LOADER_USER, DATABASE_SERVICE_USER, POSTGRES_DB, POSTGRES_PASSWORD_FILE, POSTGRES_USER, environment, image (+5 more)

### Community 5 - "platform"
Cohesion: 0.18
Nodes (11): postgres, depends_on, healthcheck, image, depends_on, ports, profiles, restart (+3 more)

### Community 6 - "devops-database"
Cohesion: 0.22
Nodes (10): healthcheck, image, profiles, restart, secrets, volumes, secrets, source (+2 more)

### Community 7 - "backoffice-laptop"
Cohesion: 0.22
Nodes (9): depends_on, healthcheck, image, ports, profiles, restart, platform-laptop, condition (+1 more)

### Community 8 - "secrets"
Cohesion: 0.22
Nodes (9): file, file, file, file, secrets, devops-loader-password, devops-owner-password, devops-service-password (+1 more)

### Community 9 - "platform-laptop"
Cohesion: 0.25
Nodes (8): aliases, default, image, networks, ports, profiles, restart, platform-laptop

### Community 10 - "install.sh script"
Cohesion: 0.50
Nodes (3): check-machine.sh script, install.sh script, usage()

## Knowledge Gaps
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `services` connect `services` to `devops`, `devops-console`, `postgres`, `platform`, `devops-database`, `backoffice-laptop`, `platform-laptop`?**
  _High betweenness centrality (0.579) - this node is a cross-community bridge._
- **Should `devops` be split into smaller, more focused modules?**
  _Cohesion score 0.1111111111111111 - nodes in this community are weakly interconnected._
- **Why does `devops` connect `devops` to `interval`, `services`, `devops-console`, `devops-database`?**
  _High betweenness centrality (0.279) - this node is a cross-community bridge._
- **Should `services` be split into smaller, more focused modules?**
  _Cohesion score 0.13333333333333333 - nodes in this community are weakly interconnected._
- **Why does `devops-console` connect `devops-console` to `interval`, `services`?**
  _High betweenness centrality (0.136) - this node is a cross-community bridge._
- **Should `devops-console` be split into smaller, more focused modules?**
  _Cohesion score 0.14285714285714285 - nodes in this community are weakly interconnected._