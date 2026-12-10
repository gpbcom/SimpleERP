# Graph Report - helm

## Corpus Check
- 30 files · ~3,901 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 219 nodes · 209 edges · 16 communities (15 shown, 1 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- devops/values.yaml
- backoffice/values.yaml
- egressProxy
- platform/values.yaml
- database
- containers
- runner-scale-set.yaml
- values.yaml
- Chart.yaml
- runners/Chart.yaml
- backoffice/Chart.yaml
- devops/Chart.yaml
- podSecurityContext
- platform/Chart.yaml
- flags
- create-users.sh

## God Nodes (most connected - your core abstractions)
1. `database` - 12 edges
2. `egressProxy` - 7 edges
3. `podSecurityContext` - 6 edges
4. `containers` - 6 edges
5. `securityContext` - 5 edges
6. `dependencies` - 4 edges
7. `image` - 4 edges
8. `image` - 4 edges
9. `users` - 4 edges
10. `image` - 4 edges

## Surprising Connections (you probably didn't know these)
- None detected - all connections are within the same source files.

## Import Cycles
- None detected.

## Communities (16 total, 1 thin omitted)

### Community 0 - "devops/values.yaml"
Cohesion: 0.07
Nodes (26): affinity, containerPort, enabled, env, global, image, image, name (+18 more)

### Community 1 - "backoffice/values.yaml"
Cohesion: 0.08
Nodes (25): affinity, clusterDomain, containerPort, enabled, env, global, image, image (+17 more)

### Community 2 - "egressProxy"
Cohesion: 0.09
Nodes (24): aiGateway, host, port, clusterDomain, controllerNamespace, dns, namespace, podLabels (+16 more)

### Community 3 - "platform/values.yaml"
Cohesion: 0.09
Nodes (22): affinity, containerPort, enabled, env, global, image, image, name (+14 more)

### Community 4 - "database"
Cohesion: 0.11
Nodes (19): drop, database, host, image, name, peers, port, resources (+11 more)

### Community 5 - "containers"
Cohesion: 0.12
Nodes (17): command, env, image, name, securityContext, name, value, simpleerp.io/role (+9 more)

### Community 6 - "runner-scale-set.yaml"
Cohesion: 0.13
Nodes (14): controllerServiceAccount, name, namespace, githubConfigSecret, githubConfigUrl, url, url, maxRunners (+6 more)

### Community 7 - "values.yaml"
Cohesion: 0.17
Nodes (11): backoffice, enabled, devops, enabled, global, image, prefix, pullPolicy (+3 more)

### Community 8 - "Chart.yaml"
Cohesion: 0.18
Nodes (10): apiVersion, appVersion, dependencies, condition, name, version, description, name (+2 more)

### Community 9 - "runners/Chart.yaml"
Cohesion: 0.22
Nodes (8): annotations, simpleerp.io/arc-chart-version, apiVersion, appVersion, description, name, type, version

### Community 10 - "backoffice/Chart.yaml"
Cohesion: 0.29
Nodes (6): apiVersion, appVersion, description, name, type, version

### Community 11 - "devops/Chart.yaml"
Cohesion: 0.29
Nodes (6): apiVersion, appVersion, description, name, type, version

### Community 12 - "podSecurityContext"
Cohesion: 0.29
Nodes (7): podSecurityContext, fsGroup, runAsGroup, runAsNonRoot, runAsUser, seccompProfile, type

### Community 13 - "platform/Chart.yaml"
Cohesion: 0.29
Nodes (6): apiVersion, appVersion, description, name, type, version

### Community 14 - "flags"
Cohesion: 0.40
Nodes (4): flags, logLevel, watchSingleNamespace, replicaCount

## Knowledge Gaps
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `database` connect `database` to `devops/values.yaml`, `podSecurityContext`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **Should `devops/values.yaml` be split into smaller, more focused modules?**
  _Cohesion score 0.07407407407407407 - nodes in this community are weakly interconnected._
- **Why does `podSecurityContext` connect `podSecurityContext` to `database`?**
  _High betweenness centrality (0.012) - this node is a cross-community bridge._
- **Should `backoffice/values.yaml` be split into smaller, more focused modules?**
  _Cohesion score 0.07692307692307693 - nodes in this community are weakly interconnected._
- **Why does `template` connect `containers` to `runner-scale-set.yaml`?**
  _High betweenness centrality (0.012) - this node is a cross-community bridge._
- **Should `egressProxy` be split into smaller, more focused modules?**
  _Cohesion score 0.09 - nodes in this community are weakly interconnected._
- **Should `platform/values.yaml` be split into smaller, more focused modules?**
  _Cohesion score 0.08695652173913043 - nodes in this community are weakly interconnected._