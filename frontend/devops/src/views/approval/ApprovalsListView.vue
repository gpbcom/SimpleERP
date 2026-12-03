<script setup lang="ts">
import type { RouteLocationRaw } from 'vue-router'

import type { WorkListColumn, WorkListKpi, WorkListRow } from '@/work/workListTypes'
import WorkListView from '@/work/WorkListView.vue'

const columns: WorkListColumn[] = [
  { key: 'ticket', labelKey: 'approval.approvalsList.columns.ticket', format: 'link' },
  { key: 'state', labelKey: 'approval.approvalsList.columns.state', format: 'badge' },
]
const facets: string[] = ['state']
const kpis: WorkListKpi[] = [{ labelKey: 'approval.approvalsList.kpis.total' }]

function openRoute(row: WorkListRow): RouteLocationRaw {
  return { path: '/approvals/review', query: { ticket: String(row.ticket) } }
}
</script>

<template>
  <WorkListView
    screen-id="s-f25-l08"
    resource="approvals"
    title-key="approval.approvalsList.title"
    :columns="columns"
    :facets="facets"
    :kpis="kpis"
    :open-route="openRoute"
  />
</template>
