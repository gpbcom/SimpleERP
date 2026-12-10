# Graph Report - infra

## Corpus Check
- 90 files · ~8,382 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 354 nodes · 398 edges · 24 communities (22 shown, 2 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- interval
- devops
- devops/values.yaml
- backoffice/values.yaml
- database
- egressProxy
- platform/values.yaml
- devops-database
- containers
- runner-scale-set.yaml
- helm/values.yaml
- helm/Chart.yaml
- secrets
- runners/Chart.yaml
- backoffice-laptop
- backoffice/Chart.yaml
- devops/Chart.yaml
- platform/Chart.yaml
- install.sh script
- flags
- volumes
- measure-memory.sh
- depends_on
- create-users.sh

## God Nodes (most connected - your core abstractions)
1. `devops` - 12 edges
2. `database` - 12 edges
3. `test` - 10 edges
4. `interval` - 10 edges
5. `timeout` - 10 edges
6. `retries` - 10 edges
7. `start_period` - 10 edges
8. `services` - 9 edges
9. `environment` - 9 edges
10. `devops-console` - 9 edges

## Surprising Connections (you probably didn't know these)
- `install.sh script` --calls--> `check-machine.sh script`  [EXTRACTED]
  compose/install.sh → compose/check-machine.sh

## Import Cycles
- None detected.

## Communities (24 total, 2 thin omitted)

### Community 0 - "interval"
Cohesion: 0.08
Nodes (46): healthcheck, image, healthcheck, ports, profiles, restart, aliases, postgres (+38 more)

### Community 1 - "devops"
Cohesion: 0.06
Nodes (33): context, dockerfile, devops, devops-database, build, condition, build, depends_on (+25 more)

### Community 2 - "devops/values.yaml"
Cohesion: 0.07
Nodes (26): affinity, containerPort, enabled, env, global, image, image, name (+18 more)

### Community 3 - "backoffice/values.yaml"
Cohesion: 0.08
Nodes (25): affinity, clusterDomain, containerPort, enabled, env, global, image, image (+17 more)

### Community 4 - "database"
Cohesion: 0.08
Nodes (26): drop, database, host, image, name, peers, podSecurityContext, port (+18 more)

### Community 5 - "egressProxy"
Cohesion: 0.09
Nodes (24): aiGateway, host, port, clusterDomain, controllerNamespace, dns, namespace, podLabels (+16 more)

### Community 6 - "platform/values.yaml"
Cohesion: 0.09
Nodes (22): affinity, containerPort, enabled, env, global, image, image, name (+14 more)

### Community 7 - "devops-database"
Cohesion: 0.10
Nodes (22): environment, image, profiles, restart, secrets, volumes, secrets, DATABASE_LOADER_USER (+14 more)

### Community 8 - "containers"
Cohesion: 0.12
Nodes (17): command, env, image, name, securityContext, name, value, simpleerp.io/role (+9 more)

### Community 9 - "runner-scale-set.yaml"
Cohesion: 0.13
Nodes (14): controllerServiceAccount, name, namespace, githubConfigSecret, githubConfigUrl, url, url, maxRunners (+6 more)

### Community 10 - "helm/values.yaml"
Cohesion: 0.17
Nodes (11): backoffice, enabled, devops, enabled, global, image, prefix, pullPolicy (+3 more)

### Community 11 - "helm/Chart.yaml"
Cohesion: 0.18
Nodes (10): apiVersion, appVersion, dependencies, condition, name, version, description, name (+2 more)

### Community 12 - "secrets"
Cohesion: 0.22
Nodes (9): file, file, file, file, secrets, devops-loader-password, devops-owner-password, devops-service-password (+1 more)

### Community 13 - "runners/Chart.yaml"
Cohesion: 0.22
Nodes (8): annotations, simpleerp.io/arc-chart-version, apiVersion, appVersion, description, name, type, version

### Community 14 - "backoffice-laptop"
Cohesion: 0.25
Nodes (8): depends_on, image, ports, profiles, restart, platform-laptop, condition, backoffice-laptop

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

### Community 20 - "volumes"
Cohesion: 0.50
Nodes (4): volumes, devops-data, devops-database, postgres-data

### Community 22 - "depends_on"
Cohesion: 0.67
Nodes (3): depends_on, platform, condition

## Knowledge Gaps
- **2 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `services` connect `interval` to `devops`, `backoffice-laptop`, `devops-database`?**
  _High betweenness centrality (0.083) - this node is a cross-community bridge._
- **Should `interval` be split into smaller, more focused modules?**
  _Cohesion score 0.08140610545790934 - nodes in this community are weakly interconnected._
- **Why does `devops` connect `devops` to `interval`, `devops-database`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **Should `devops` be split into smaller, more focused modules?**
  _Cohesion score 0.06439393939393939 - nodes in this community are weakly interconnected._
- **Why does `devops-console` connect `devops` to `interval`?**
  _High betweenness centrality (0.020) - this node is a cross-community bridge._
- **Should `devops/values.yaml` be split into smaller, more focused modules?**
  _Cohesion score 0.07407407407407407 - nodes in this community are weakly interconnected._
- **Should `backoffice/values.yaml` be split into smaller, more focused modules?**
  _Cohesion score 0.07692307692307693 - nodes in this community are weakly interconnected._