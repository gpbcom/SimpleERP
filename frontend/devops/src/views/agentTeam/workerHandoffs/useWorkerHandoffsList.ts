import { computed, ref, type ComputedRef } from 'vue'

import { fetchHandoffs } from '@/api/agentTeam/agentTeamClient'
import type { WorkerHandoff } from '@/api/agentTeam/agentTeamTypes'
import type { CountChartItem } from '@/components/shared/CountChart.vue'
import type { KpiItem } from '@/components/shared/KpiStrip.vue'
import type { AgentTeamFacet } from '@/views/agentTeam/shared/list/AgentTeamList.vue'
import type { AgentTeamPage, AgentTeamQuery } from '@/views/agentTeam/shared/list/useAgentTeamList'

import { useWorkerHandoffsText } from './useWorkerHandoffsText'
import { badgeKey, HANDOFF_STATES } from './workerHandoffsTypes'

type ValueField = 'role' | 'contract'

export interface WorkerHandoffsListModel {
  load: (query: AgentTeamQuery) => Promise<AgentTeamPage<WorkerHandoff>>
  facets: ComputedRef<AgentTeamFacet[]>
  kpis: ComputedRef<KpiItem[]>
  chart: ComputedRef<CountChartItem[]>
}

/** The read, the facets, the KPI strip and the chart of S-F25-L21, computed from the rows of the last page read. */
export function useWorkerHandoffsList(): WorkerHandoffsListModel {
  const { t } = useWorkerHandoffsText()
  const rows = ref<WorkerHandoff[]>([])
  const total = ref(0)
  const known = ref<Record<ValueField, string[]>>({ role: [], contract: [] })

  async function load(query: AgentTeamQuery): Promise<AgentTeamPage<WorkerHandoff>> {
    const page = await fetchHandoffs(query)
    rows.value = page.items
    total.value = page.total
    for (const field of ['role', 'contract'] as const) {
      const seen = page.items.map((row) => row[field])
      known.value[field] = [...new Set([...known.value[field], ...seen])]
    }
    return page
  }

  function countOf(field: ValueField | 'state', value: string): number {
    return rows.value.filter((row) => row[field] === value).length
  }

  function valueOptions(field: ValueField): AgentTeamFacet['options'] {
    return known.value[field].map((value) => ({ value, label: value, count: countOf(field, value) }))
  }

  const facets = computed<AgentTeamFacet[]>(() => [
    { id: 'role', label: t('facets.role'), options: valueOptions('role') },
    { id: 'contract', label: t('facets.contract'), options: valueOptions('contract') },
    {
      id: 'state',
      label: t('facets.state'),
      options: HANDOFF_STATES.map((value) => ({
        value,
        label: t(badgeKey(value)),
        count: countOf('state', value),
      })),
    },
  ])

  const kpis = computed<KpiItem[]>(() => {
    const now = new Date()
    const thisMonth = rows.value.filter((row) => {
      const at = new Date(row.handed_over_at)
      return at.getUTCFullYear() === now.getUTCFullYear() && at.getUTCMonth() === now.getUTCMonth()
    }).length
    return [
      { id: 'count', label: t('kpi.count'), value: total.value },
      { id: 'needsAttention', label: t('kpi.needsAttention'), value: countOf('state', 'blocked') },
      { id: 'newThisMonth', label: t('kpi.newThisMonth'), value: thisMonth },
    ]
  })

  const chart = computed<CountChartItem[]>(() =>
    HANDOFF_STATES.map((state) => ({ label: t(badgeKey(state)), count: countOf('state', state) })),
  )

  return { load, facets, kpis, chart }
}
