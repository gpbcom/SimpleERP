# Graph Report - helm

## Corpus Check
- 25 files · ~3,020 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 191 nodes · 182 edges · 15 communities
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- egressProxy
- platform/values.yaml
- devops/values.yaml
- backoffice/values.yaml
- containers
- runner-scale-set.yaml
- values.yaml
- Chart.yaml
- runners/Chart.yaml
- backoffice/Chart.yaml
- devops/Chart.yaml
- platform/Chart.yaml
- image
- image
- flags

## God Nodes (most connected - your core abstractions)
1. `egressProxy` - 7 edges
2. `containers` - 6 edges
3. `securityContext` - 5 edges
4. `dependencies` - 4 edges
5. `image` - 4 edges
6. `image` - 4 edges
7. `image` - 4 edges
8. `dns` - 4 edges
9. `image` - 4 edges
10. `tests` - 4 edges

## Surprising Connections (you probably didn't know these)
- None detected - all connections are within the same source files.

## Import Cycles
- None detected.

## Communities (15 total, 0 thin omitted)

### Community 0 - "egressProxy"
Cohesion: 0.09
Nodes (24): aiGateway, host, port, clusterDomain, controllerNamespace, dns, namespace, podLabels (+16 more)

### Community 1 - "platform/values.yaml"
Cohesion: 0.09
Nodes (22): affinity, containerPort, enabled, env, global, image, image, name (+14 more)

### Community 2 - "devops/values.yaml"
Cohesion: 0.09
Nodes (21): affinity, containerPort, enabled, env, image, name, networkPolicy, runnersNamespace (+13 more)

### Community 3 - "backoffice/values.yaml"
Cohesion: 0.10
Nodes (20): affinity, clusterDomain, containerPort, enabled, env, image, name, nodeSelector (+12 more)

### Community 4 - "containers"
Cohesion: 0.12
Nodes (17): command, env, image, name, securityContext, name, value, simpleerp.io/role (+9 more)

### Community 5 - "runner-scale-set.yaml"
Cohesion: 0.13
Nodes (14): controllerServiceAccount, name, namespace, githubConfigSecret, githubConfigUrl, url, url, maxRunners (+6 more)

### Community 6 - "values.yaml"
Cohesion: 0.17
Nodes (11): backoffice, enabled, devops, enabled, global, image, prefix, pullPolicy (+3 more)

### Community 7 - "Chart.yaml"
Cohesion: 0.18
Nodes (10): apiVersion, appVersion, dependencies, condition, name, version, description, name (+2 more)

### Community 8 - "runners/Chart.yaml"
Cohesion: 0.22
Nodes (8): annotations, simpleerp.io/arc-chart-version, apiVersion, appVersion, description, name, type, version

### Community 9 - "backoffice/Chart.yaml"
Cohesion: 0.29
Nodes (6): apiVersion, appVersion, description, name, type, version

### Community 10 - "devops/Chart.yaml"
Cohesion: 0.29
Nodes (6): apiVersion, appVersion, description, name, type, version

### Community 11 - "platform/Chart.yaml"
Cohesion: 0.29
Nodes (6): apiVersion, appVersion, description, name, type, version

### Community 12 - "image"
Cohesion: 0.40
Nodes (5): global, image, prefix, pullPolicy, tag

### Community 13 - "image"
Cohesion: 0.40
Nodes (5): global, image, prefix, pullPolicy, tag

### Community 14 - "flags"
Cohesion: 0.40
Nodes (4): flags, logLevel, watchSingleNamespace, replicaCount

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `template` connect `containers` to `runner-scale-set.yaml`?**
  _High betweenness centrality (0.016) - this node is a cross-community bridge._
- **Should `egressProxy` be split into smaller, more focused modules?**
  _Cohesion score 0.09 - nodes in this community are weakly interconnected._
- **Should `platform/values.yaml` be split into smaller, more focused modules?**
  _Cohesion score 0.08695652173913043 - nodes in this community are weakly interconnected._
- **Should `devops/values.yaml` be split into smaller, more focused modules?**
  _Cohesion score 0.09090909090909091 - nodes in this community are weakly interconnected._
- **Should `backoffice/values.yaml` be split into smaller, more focused modules?**
  _Cohesion score 0.09523809523809523 - nodes in this community are weakly interconnected._
- **Should `containers` be split into smaller, more focused modules?**
  _Cohesion score 0.11764705882352941 - nodes in this community are weakly interconnected._
- **Should `runner-scale-set.yaml` be split into smaller, more focused modules?**
  _Cohesion score 0.13333333333333333 - nodes in this community are weakly interconnected._