# Graph Report - infra

## Corpus Check
- 55 files · ~4,156 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 138 nodes · 140 edges · 14 communities (13 shown, 1 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- platform/values.yaml
- backoffice/values.yaml
- backoffice
- helm/Chart.yaml
- image
- postgres
- healthcheck
- platform
- backoffice/Chart.yaml
- platform/Chart.yaml
- services
- install.sh script
- image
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
9. `dependencies` - 4 edges
10. `image` - 4 edges

## Surprising Connections (you probably didn't know these)
- `install.sh script` --calls--> `check-machine.sh script`  [EXTRACTED]
  compose/install.sh → compose/check-machine.sh

## Import Cycles
- None detected.

## Communities (14 total, 1 thin omitted)

### Community 0 - "platform/values.yaml"
Cohesion: 0.09
Nodes (22): affinity, containerPort, enabled, env, global, image, image, name (+14 more)

### Community 1 - "backoffice/values.yaml"
Cohesion: 0.10
Nodes (20): affinity, clusterDomain, containerPort, enabled, env, image, name, nodeSelector (+12 more)

### Community 2 - "backoffice"
Cohesion: 0.13
Nodes (14): depends_on, image, ports, restart, platform, name, condition, file (+6 more)

### Community 3 - "helm/Chart.yaml"
Cohesion: 0.18
Nodes (10): apiVersion, appVersion, dependencies, condition, name, version, description, name (+2 more)

### Community 4 - "image"
Cohesion: 0.20
Nodes (9): backoffice, enabled, global, image, prefix, pullPolicy, tag, platform (+1 more)

### Community 5 - "postgres"
Cohesion: 0.22
Nodes (9): POSTGRES_DB, POSTGRES_PASSWORD_FILE, POSTGRES_USER, environment, image, restart, secrets, volumes (+1 more)

### Community 6 - "healthcheck"
Cohesion: 0.54
Nodes (8): healthcheck, interval, retries, start_period, test, timeout, healthcheck, healthcheck

### Community 7 - "platform"
Cohesion: 0.29
Nodes (7): postgres, depends_on, image, ports, restart, condition, platform

### Community 8 - "backoffice/Chart.yaml"
Cohesion: 0.29
Nodes (6): apiVersion, appVersion, description, name, type, version

### Community 9 - "platform/Chart.yaml"
Cohesion: 0.29
Nodes (6): apiVersion, appVersion, description, name, type, version

### Community 10 - "services"
Cohesion: 0.33
Nodes (5): ports, ports, services, backoffice, platform

### Community 11 - "install.sh script"
Cohesion: 0.50
Nodes (3): check-machine.sh script, install.sh script, usage()

### Community 12 - "image"
Cohesion: 0.40
Nodes (5): global, image, prefix, pullPolicy, tag

## Knowledge Gaps
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `services` connect `backoffice` to `postgres`, `platform`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **Should `platform/values.yaml` be split into smaller, more focused modules?**
  _Cohesion score 0.08695652173913043 - nodes in this community are weakly interconnected._
- **Why does `postgres` connect `postgres` to `backoffice`, `healthcheck`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._
- **Should `backoffice/values.yaml` be split into smaller, more focused modules?**
  _Cohesion score 0.09523809523809523 - nodes in this community are weakly interconnected._
- **Why does `platform` connect `platform` to `backoffice`, `healthcheck`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **Should `backoffice` be split into smaller, more focused modules?**
  _Cohesion score 0.13333333333333333 - nodes in this community are weakly interconnected._