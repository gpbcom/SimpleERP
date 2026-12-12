# Graph Report - infra

## Corpus Check
- 90 files · ~8,316 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 345 nodes · 389 edges · 25 communities (23 shown, 2 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- interval
- devops
- backoffice/values.yaml
- database
- devops/values.yaml
- egressProxy
- devops-database
- platform/values.yaml
- containers
- runner-scale-set.yaml
- platform-laptop
- helm/values.yaml
- helm/Chart.yaml
- secrets
- runners/Chart.yaml
- backoffice/Chart.yaml
- devops/Chart.yaml
- platform/Chart.yaml
- install.sh script
- flags
- measure-memory.sh
- depends_on
- depends_on
- volumes
- create-users.sh

## God Nodes (most connected - your core abstractions)
1. `database` - 12 edges
2. `devops` - 11 edges
3. `test` - 10 edges
4. `interval` - 10 edges
5. `timeout` - 10 edges
6. `retries` - 10 edges
7. `start_period` - 10 edges
8. `services` - 9 edges
9. `devops-console` - 9 edges
10. `postgres` - 8 edges

## Surprising Connections (you probably didn't know these)
- `install.sh script` --calls--> `check-machine.sh script`  [EXTRACTED]
  compose/install.sh → compose/check-machine.sh

## Import Cycles
- None detected.

## Communities (25 total, 2 thin omitted)

### Community 0 - "interval"
Cohesion: 0.11
Nodes (38): healthcheck, image, healthcheck, image, ports, profiles, restart, ports (+30 more)

### Community 1 - "devops"
Cohesion: 0.08
Nodes (26): context, dockerfile, devops, devops-database, build, condition, build, depends_on (+18 more)

### Community 2 - "backoffice/values.yaml"
Cohesion: 0.08
Nodes (25): affinity, clusterDomain, containerPort, enabled, env, global, image, image (+17 more)

### Community 3 - "database"
Cohesion: 0.08
Nodes (26): drop, database, host, image, name, peers, podSecurityContext, port (+18 more)

### Community 4 - "devops/values.yaml"
Cohesion: 0.08
Nodes (24): affinity, containerPort, enabled, env, global, image, image, name (+16 more)

### Community 5 - "egressProxy"
Cohesion: 0.09
Nodes (24): aiGateway, host, port, clusterDomain, controllerNamespace, dns, namespace, podLabels (+16 more)

### Community 6 - "devops-database"
Cohesion: 0.10
Nodes (23): environment, image, profiles, restart, secrets, volumes, secrets, DATABASE_LOADER_USER (+15 more)

### Community 7 - "platform/values.yaml"
Cohesion: 0.09
Nodes (22): affinity, containerPort, enabled, env, global, image, image, name (+14 more)

### Community 8 - "containers"
Cohesion: 0.12
Nodes (17): command, env, image, name, securityContext, name, value, simpleerp.io/role (+9 more)

### Community 9 - "runner-scale-set.yaml"
Cohesion: 0.13
Nodes (14): controllerServiceAccount, name, namespace, githubConfigSecret, githubConfigUrl, url, url, maxRunners (+6 more)

### Community 10 - "platform-laptop"
Cohesion: 0.15
Nodes (13): aliases, postgres, default, depends_on, depends_on, image, networks, ports (+5 more)

### Community 11 - "helm/values.yaml"
Cohesion: 0.17
Nodes (11): backoffice, enabled, devops, enabled, global, image, prefix, pullPolicy (+3 more)

### Community 12 - "helm/Chart.yaml"
Cohesion: 0.18
Nodes (10): apiVersion, appVersion, dependencies, condition, name, version, description, name (+2 more)

### Community 13 - "secrets"
Cohesion: 0.22
Nodes (9): file, file, file, file, secrets, devops-loader-password, devops-owner-password, devops-service-password (+1 more)

### Community 14 - "runners/Chart.yaml"
Cohesion: 0.22
Nodes (8): annotations, simpleerp.io/arc-chart-version, apiVersion, appVersion, description, name, type, version

### Community 15 - "backoffice/Chart.yaml"
Cohesion: 0.29
Nodes (6): apiVersion, appVersion, description, name, type, version

### Community 16 - "devops/Chart.yaml"
Cohesion: 0.29
Nodes (6): apiVersion, appVersion, description, name, type, version

### Community 17 - "platform/Chart.yaml"
Cohesion: 0.29
Nodes (6): apiVersion, appVersion, description, name, type, version

### Community 18 - "install.sh script"
Cohesion: 0.50
Nodes (3): check-machine.sh script, install.sh script, usage()

### Community 19 - "flags"
Cohesion: 0.40
Nodes (4): flags, logLevel, watchSingleNamespace, replicaCount

### Community 21 - "depends_on"
Cohesion: 0.67
Nodes (3): depends_on, platform, condition

### Community 22 - "depends_on"
Cohesion: 0.67
Nodes (3): depends_on, platform-laptop, condition

### Community 23 - "volumes"
Cohesion: 0.67
Nodes (3): volumes, devops-database, postgres-data

## Knowledge Gaps
- **2 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `services` connect `interval` to `devops`, `platform-laptop`, `devops-database`?**
  _High betweenness centrality (0.078) - this node is a cross-community bridge._
- **Should `interval` be split into smaller, more focused modules?**
  _Cohesion score 0.10526315789473684 - nodes in this community are weakly interconnected._
- **Why does `devops` connect `devops` to `interval`, `devops-database`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._
- **Should `devops` be split into smaller, more focused modules?**
  _Cohesion score 0.08307692307692308 - nodes in this community are weakly interconnected._
- **Why does `devops-database` connect `devops-database` to `interval`?**
  _High betweenness centrality (0.021) - this node is a cross-community bridge._
- **Should `backoffice/values.yaml` be split into smaller, more focused modules?**
  _Cohesion score 0.07692307692307693 - nodes in this community are weakly interconnected._
- **Should `database` be split into smaller, more focused modules?**
  _Cohesion score 0.07692307692307693 - nodes in this community are weakly interconnected._