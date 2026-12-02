<script setup lang="ts">
import type { RouteLocationRaw } from 'vue-router'

import WorkListView from '@/work/WorkListView.vue'
import type { WorkListColumn, WorkListKpi, WorkListRow } from '@/work/workListTypes'

const COLUMNS: WorkListColumn[] = [
  { key: 'title', labelKey: 'work.specsFeatures.columns.title', format: 'link' },
  { key: 'issue', labelKey: 'work.specsFeatures.columns.issue', format: 'text' },
  { key: 'specPullRequest', labelKey: 'work.specsFeatures.columns.specPullRequest', format: 'text' },
  { key: 'tickets', labelKey: 'work.specsFeatures.columns.tickets', format: 'text' },
  { key: 'approvalLabel', labelKey: 'work.specsFeatures.columns.approvalLabel', format: 'approval-label' },
  { key: 'boardStatus', labelKey: 'work.specsFeatures.columns.boardStatus', format: 'board-status' },
  { key: 'state', labelKey: 'work.specsFeatures.columns.state', format: 'badge' },
]
const FACETS = ['state', 'approvalLabel', 'boardStatus']
const KPIS: WorkListKpi[] = [{ labelKey: 'work.specsFeatures.kpis.count' }]

function openRoute(row: WorkListRow): RouteLocationRaw {
  return `/specs-features/${row.id}`
}
</script>

<template>
  <WorkListView
    screen-id="s-f25-l15"
    resource="specs-features"
    title-key="work.specsFeatures.title"
    :columns="COLUMNS"
    :facets="FACETS"
    :kpis="KPIS"
    :open-route="openRoute"
  />
</template>
