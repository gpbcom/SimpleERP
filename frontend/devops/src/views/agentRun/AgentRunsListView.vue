<script setup lang="ts">
import type { RouteLocationRaw } from 'vue-router'

import type { WorkListColumn, WorkListKpi, WorkListRow } from '@/work/workListTypes'
import WorkListView from '@/work/WorkListView.vue'

const columns: WorkListColumn[] = [
  { key: 'request', labelKey: 'agentRun.agentRuns.columns.request', format: 'link' },
  { key: 'state', labelKey: 'agentRun.agentRuns.columns.state', format: 'badge' },
  { key: 'cost', labelKey: 'agentRun.agentRuns.columns.cost', format: 'amount' },
]
const facets: string[] = ['state']
const kpis: WorkListKpi[] = [
  { labelKey: 'agentRun.agentRuns.kpis.total' },
  { labelKey: 'agentRun.agentRuns.kpis.cost', sum: 'cost' },
]

function openRoute(row: WorkListRow): RouteLocationRaw {
  return { path: '/agent-rights', query: { run: row.id } }
}
</script>

<template>
  <WorkListView
    screen-id="s-f25-l10"
    resource="agent-runs"
    title-key="agentRun.agentRuns.title"
    :columns="columns"
    :facets="facets"
    :kpis="kpis"
    :open-route="openRoute"
  />
</template>
