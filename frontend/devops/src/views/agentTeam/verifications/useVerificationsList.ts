import { computed, ref, type ComputedRef } from 'vue'

import { fetchVerifications } from '@/api/agentTeam/agentTeamClient'
import type { Verification } from '@/api/agentTeam/agentTeamTypes'
import type { CountChartItem } from '@/components/shared/CountChart.vue'
import type { KpiItem } from '@/components/shared/KpiStrip.vue'
import type { AgentTeamFacet } from '@/views/agentTeam/shared/list/AgentTeamList.vue'
import type { AgentTeamPage, AgentTeamQuery } from '@/views/agentTeam/shared/list/useAgentTeamList'

import { useVerificationsText } from './useVerificationsText'
import { badgeKey, VERIFICATION_STATES } from './verificationsTypes'

type FacetField = 'ticket' | 'verdict' | 'state'

export interface VerificationsListModel {
  load: (query: AgentTeamQuery) => Promise<AgentTeamPage<Verification>>
  facets: ComputedRef<AgentTeamFacet[]>
  kpis: ComputedRef<KpiItem[]>
  chart: ComputedRef<CountChartItem[]>
}

/** The read, the facets, the KPI strip and the chart of S-F25-L22, computed from the rows of the last page read. */
export function useVerificationsList(): VerificationsListModel {
  const { t } = useVerificationsText()
  const rows = ref<Verification[]>([])
  const total = ref(0)
  const known = ref<Record<'ticket' | 'verdict', string[]>>({ ticket: [], verdict: [] })

  async function load(query: AgentTeamQuery): Promise<AgentTeamPage<Verification>> {
    const page = await fetchVerifications(query)
    rows.value = page.items
    total.value = page.total
    for (const field of ['ticket', 'verdict'] as const) {
      const seen = page.items.map((row) => row[field]).filter((value): value is string => value !== null)
      known.value[field] = [...new Set([...known.value[field], ...seen])]
    }
    return page
  }

  function countOf(field: FacetField, value: string): number {
    return rows.value.filter((row) => row[field] === value).length
  }

  function valueOptions(field: 'ticket' | 'verdict'): AgentTeamFacet['options'] {
    return known.value[field].map((value) => ({ value, label: value, count: countOf(field, value) }))
  }

  const facets = computed<AgentTeamFacet[]>(() => [
    { id: 'ticket', label: t('facets.ticket'), options: valueOptions('ticket') },
    { id: 'verdict', label: t('facets.verdict'), options: valueOptions('verdict') },
    {
      id: 'state',
      label: t('facets.state'),
      options: VERIFICATION_STATES.map((value) => ({
        value,
        label: t(badgeKey(value)),
        count: countOf('state', value),
      })),
    },
  ])

  const kpis = computed<KpiItem[]>(() => {
    const now = new Date()
    const thisMonth = rows.value.filter((row) => {
      const started = new Date(row.started_at)
      return started.getUTCFullYear() === now.getUTCFullYear() && started.getUTCMonth() === now.getUTCMonth()
    }).length
    return [
      { id: 'count', label: t('kpi.count'), value: total.value },
      { id: 'needsAttention', label: t('kpi.needsAttention'), value: countOf('state', 'Blocked') },
      { id: 'newThisMonth', label: t('kpi.newThisMonth'), value: thisMonth },
    ]
  })

  const chart = computed<CountChartItem[]>(() =>
    VERIFICATION_STATES.map((state) => ({ label: t(badgeKey(state)), count: countOf('state', state) })),
  )

  return { load, facets, kpis, chart }
}
