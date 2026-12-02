<script setup lang="ts">
import type { RouteLocationRaw } from 'vue-router'

import type { WorkListColumn, WorkListKpi, WorkListRow } from '@/work/workListTypes'
import WorkListView from '@/work/WorkListView.vue'

const columns: WorkListColumn[] = [
  { key: 'request', labelKey: 'work.studyNotes.columns.request', format: 'link' },
  { key: 'state', labelKey: 'work.studyNotes.columns.state', format: 'badge' },
]
const facets: string[] = ['state']
const kpis: WorkListKpi[] = [{ labelKey: 'work.studyNotes.kpis.total' }]

function openRoute(row: WorkListRow): RouteLocationRaw {
  return `/study-notes/${row.id}`
}
</script>

<template>
  <WorkListView
    screen-id="s-f25-l04"
    resource="study-notes"
    title-key="work.studyNotes.title"
    :columns="columns"
    :facets="facets"
    :kpis="kpis"
    :open-route="openRoute"
  />
</template>
