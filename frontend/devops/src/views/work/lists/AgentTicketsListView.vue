<script setup lang="ts">
import type { WorkListColumn, WorkListKpi } from '@/work/workListTypes'
import WorkListView from '@/work/WorkListView.vue'

const columns: WorkListColumn[] = [
  { key: 'issue', labelKey: 'work.agentTickets.columns.issue', format: 'link' },
  { key: 'state', labelKey: 'work.agentTickets.columns.state', format: 'badge' },
]

const kpis: WorkListKpi[] = [{ labelKey: 'work.agentTickets.kpis.total' }]

function openRoute(row: { id: string }): { path: string } {
  return { path: `/agent-tickets/${row.id}` }
}
</script>

<template>
  <WorkListView
    screen-id="s-f25-l06"
    resource="agent-tickets"
    title-key="work.agentTickets.title"
    :columns="columns"
    :facets="['state']"
    :kpis="kpis"
    :open-route="openRoute"
  />
</template>
