<script setup lang="ts">
import type { RouteLocationRaw } from 'vue-router'

import WorkListView from '@/work/WorkListView.vue'
import type { WorkListColumn, WorkListKpi, WorkListRow } from '@/work/workListTypes'

const COLUMNS: WorkListColumn[] = [
  { key: 'request', labelKey: 'work.reproductions.columns.request', format: 'link' },
  { key: 'state', labelKey: 'work.reproductions.columns.state', format: 'badge' },
]
const FACETS: string[] = ['state']
const KPIS: WorkListKpi[] = [{ labelKey: 'work.reproductions.kpis.count' }]

function openRoute(row: WorkListRow): RouteLocationRaw {
  return `/reproductions/${row.id}`
}
</script>

<template>
  <WorkListView
    screen-id="s-f25-l07"
    resource="reproductions"
    title-key="work.reproductions.title"
    :columns="COLUMNS"
    :facets="FACETS"
    :kpis="KPIS"
    :open-route="openRoute"
  />
</template>
