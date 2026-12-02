<script setup lang="ts">
import type { RouteLocationRaw } from 'vue-router'

import { workClient } from '@/api/work/workClient'
import type { WorkClient } from '@/api/work/workClient'
import type { SpecCheckReport, WorkList, WorkListQuery, WorkResource } from '@/api/work/workTypes'
import type { WorkListColumn, WorkListKpi, WorkListRow } from '@/work/workListTypes'
import WorkListView from '@/work/WorkListView.vue'

const COLUMNS: WorkListColumn[] = [
  { key: 'pullRequest', labelKey: 'work.specCheckReports.columns.pullRequest', format: 'link' },
  { key: 'state', labelKey: 'work.specCheckReports.columns.state', format: 'badge' },
  { key: 'unsourced', labelKey: 'work.specCheckReports.columns.unsourced', format: 'text' },
  { key: 'contradictions', labelKey: 'work.specCheckReports.columns.contradictions', format: 'text' },
  { key: 'toolChecks', labelKey: 'work.specCheckReports.columns.toolChecks', format: 'text' },
  { key: 'result', labelKey: 'work.specCheckReports.columns.result', format: 'text' },
]

const FACETS = ['state', 'pullRequest', 'result']

const KPIS: WorkListKpi[] = [
  { labelKey: 'work.specCheckReports.kpis.total' },
  { labelKey: 'work.specCheckReports.kpis.failed', facet: { field: 'state', value: 'failed' } },
]

/** Show the pull request as its number, the findings as their count and the tool checks as passed over run. */
function present(report: SpecCheckReport): SpecCheckReport {
  const unsourced = report.unsourced ?? []
  const contradictions = report.contradictions ?? []
  const checks = report.toolChecks ?? []
  const passed = checks.filter((check) => check.passed).length
  return {
    ...report,
    pullRequest: Object.assign({}, report.pullRequest, { toString: () => `#${report.pullRequest.number}` }),
    unsourced: Object.assign([...unsourced], { toString: () => String(unsourced.length) }),
    contradictions: Object.assign([...contradictions], { toString: () => String(contradictions.length) }),
    toolChecks: Object.assign([...checks], { toString: () => `${passed}/${checks.length}` }),
  }
}

async function listReports(resource: WorkResource, query: WorkListQuery): Promise<WorkList<SpecCheckReport>> {
  const answer = (await workClient.list(resource, query)) as unknown as WorkList<SpecCheckReport>
  return { ...answer, items: answer.items.map(present) }
}

const client = { list: listReports } as unknown as Pick<WorkClient, 'list'>

function openRoute(row: WorkListRow): RouteLocationRaw {
  const pullRequest = row.pullRequest as { id: string }
  return `/agent-pull-requests/${pullRequest.id}`
}
</script>

<template>
  <WorkListView
    screen-id="s-f25-l13"
    resource="spec-check-reports"
    title-key="work.specCheckReports.title"
    :columns="COLUMNS"
    :facets="FACETS"
    :kpis="KPIS"
    :open-route="openRoute"
    :client="client"
  />
</template>
