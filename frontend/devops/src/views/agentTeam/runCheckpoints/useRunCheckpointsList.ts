import { computed, ref, type ComputedRef } from 'vue'

import { fetchCheckpoints } from '@/api/agentTeam/agentTeamClient'
import type { RunCheckpoint } from '@/api/agentTeam/agentTeamTypes'
import type { CountChartItem } from '@/components/shared/CountChart.vue'
import type { KpiItem } from '@/components/shared/KpiStrip.vue'
import type { AgentTeamFacet } from '@/views/agentTeam/shared/list/AgentTeamList.vue'
import type { AgentTeamPage, AgentTeamQuery } from '@/views/agentTeam/shared/list/useAgentTeamList'

import { CHECKPOINT_STATES, hasCause, stateKey, stateOf } from './runCheckpointsTypes'
import { useRunCheckpointsText } from './useRunCheckpointsText'

type ValueField = 'repository' | 'stop_cause'

export interface RunCheckpointsListModel {
  load: (query: AgentTeamQuery) => Promise<AgentTeamPage<RunCheckpoint>>
  facets: ComputedRef<AgentTeamFacet[]>
  kpis: ComputedRef<KpiItem[]>
  chart: ComputedRef<CountChartItem[]>
}

/** The read, the facets, the KPI strip and the chart of S-F25-L23, computed from the rows of the last page read. */
export function useRunCheckpointsList(): RunCheckpointsListModel {
  const { t } = useRunCheckpointsText()
  const rows = ref<RunCheckpoint[]>([])
  const total = ref(0)
  const known = ref<Record<ValueField, string[]>>({ repository: [], stop_cause: [] })

  async function load(query: AgentTeamQuery): Promise<AgentTeamPage<RunCheckpoint>> {
    const page = await fetchCheckpoints(query)
    rows.value = page.items
    total.value = page.total
    for (const field of ['repository', 'stop_cause'] as const) {
      const seen = page.items.map((row) => row[field]).filter((value): value is string => hasCause(value))
      known.value[field] = [...new Set([...known.value[field], ...seen])]
    }
    return page
  }

  function countOf(field: ValueField | 'state', value: string): number {
    return rows.value.filter((row) => (field === 'state' ? stateOf(row.state) : row[field]) === value).length
  }

  function valueOptions(field: ValueField): AgentTeamFacet['options'] {
    return known.value[field].map((value) => ({ value, label: value, count: countOf(field, value) }))
  }

  const facets = computed<AgentTeamFacet[]>(() => [
    { id: 'repository', label: t('facet.repository'), options: valueOptions('repository') },
    { id: 'stop_cause', label: t('facet.stopCause'), options: valueOptions('stop_cause') },
    {
      id: 'state',
      label: t('facet.state'),
      options: CHECKPOINT_STATES.map((value) => ({
        value,
        label: t(stateKey(value)),
        count: countOf('state', value),
      })),
    },
  ])

  const kpis = computed<KpiItem[]>(() => {
    const now = new Date()
    const thisMonth = rows.value.filter((row) => {
      const saved = new Date(row.saved_at)
      return saved.getUTCFullYear() === now.getUTCFullYear() && saved.getUTCMonth() === now.getUTCMonth()
    }).length
    return [
      { id: 'count', label: t('kpi.count'), value: total.value },
      { id: 'needsAttention', label: t('kpi.needsAttention'), value: countOf('state', 'interrupted') },
      { id: 'newThisMonth', label: t('kpi.newThisMonth'), value: thisMonth },
    ]
  })

  const chart = computed<CountChartItem[]>(() =>
    CHECKPOINT_STATES.map((state) => ({ label: t(stateKey(state)), count: countOf('state', state) })),
  )

  return { load, facets, kpis, chart }
}
