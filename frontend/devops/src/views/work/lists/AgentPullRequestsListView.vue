<script setup lang="ts">
import type { RouteLocationRaw } from 'vue-router'

import type { WorkListColumn, WorkListKpi, WorkListRow } from '@/work/workListTypes'
import WorkListView from '@/work/WorkListView.vue'

const COLUMNS: WorkListColumn[] = [
  { key: 'repository', labelKey: 'work.agentPullRequests.columns.repository', format: 'link' },
  { key: 'state', labelKey: 'work.agentPullRequests.columns.state', format: 'badge' },
  { key: 'kind', labelKey: 'work.agentPullRequests.columns.kind', format: 'link' },
]
const FACETS = ['kind', 'state']
const KPIS: WorkListKpi[] = [
  { labelKey: 'work.agentPullRequests.kpis.count' },
  { labelKey: 'work.agentPullRequests.kpis.attention', facet: { field: 'state', value: 'open' } },
]

function openRoute(row: WorkListRow): RouteLocationRaw {
  return `/agent-pull-requests/${row.id}`
}
</script>

<template>
  <WorkListView
    screen-id="s-f25-l05"
    resource="agent-pull-requests"
    title-key="work.agentPullRequests.title"
    :columns="COLUMNS"
    :facets="FACETS"
    :kpis="KPIS"
    :open-route="openRoute"
  />
</template>
