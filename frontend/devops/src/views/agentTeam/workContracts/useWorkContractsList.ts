import { computed, ref, type ComputedRef } from 'vue'

import { fetchContracts } from '@/api/agentTeam/agentTeamClient'
import type { WorkContract } from '@/api/agentTeam/agentTeamTypes'
import type { CountChartItem } from '@/components/shared/CountChart.vue'
import type { KpiItem } from '@/components/shared/KpiStrip.vue'
import type { AgentTeamFacet } from '@/views/agentTeam/shared/list/AgentTeamList.vue'
import type { AgentTeamPage, AgentTeamQuery } from '@/views/agentTeam/shared/list/useAgentTeamList'

import { useWorkContractsText } from './useWorkContractsText'
import { badgeKey, CONTRACT_STATES } from './workContractsTypes'

/** A contract as the list shows it: the gaps and overlaps and the required checks are one text each. */
export type WorkContractRow = Omit<WorkContract, 'gaps_and_overlaps' | 'required_checks'> & {
  gaps_and_overlaps: string
  required_checks: string
}

export interface WorkContractsListModel {
  load: (query: AgentTeamQuery) => Promise<AgentTeamPage<WorkContractRow>>
  facets: ComputedRef<AgentTeamFacet[]>
  kpis: ComputedRef<KpiItem[]>
  chart: ComputedRef<CountChartItem[]>
}

type FacetField = 'ticket' | 'gaps_and_overlaps' | 'state'

/** The read, the facets, the KPI strip and the chart of S-F25-L19, computed from the rows of the last page read. */
export function useWorkContractsList(): WorkContractsListModel {
  const { t } = useWorkContractsText()
  const rows = ref<WorkContractRow[]>([])
  const total = ref(0)
  const known = ref<Record<'ticket' | 'gaps_and_overlaps', string[]>>({ ticket: [], gaps_and_overlaps: [] })

  function gapsText(value: unknown): string {
    if (Array.isArray(value)) {
      if (value.length === 0) return t('gaps.none')
      return t(value.length === 1 ? 'gaps.one' : 'gaps.many', value.length)
    }
    return String(value ?? t('gaps.none'))
  }

  function checksText(value: unknown): string {
    return Array.isArray(value) ? value.join(', ') : String(value ?? '')
  }

  async function load(query: AgentTeamQuery): Promise<AgentTeamPage<WorkContractRow>> {
    const page = await fetchContracts(query)
    const items = page.items.map(
      (row): WorkContractRow => ({
        ...row,
        gaps_and_overlaps: gapsText(row.gaps_and_overlaps),
        required_checks: checksText(row.required_checks),
      }),
    )
    rows.value = items
    total.value = page.total
    known.value.ticket = [...new Set([...known.value.ticket, ...items.map((row) => String(row.ticket))])]
    known.value.gaps_and_overlaps = [
      ...new Set([...known.value.gaps_and_overlaps, ...items.map((row) => row.gaps_and_overlaps)]),
    ]
    return { ...page, items }
  }

  function countOf(field: FacetField, value: string): number {
    return rows.value.filter((row) => String(row[field]) === value).length
  }

  function valueOptions(field: 'ticket' | 'gaps_and_overlaps'): AgentTeamFacet['options'] {
    return known.value[field].map((value) => ({ value, label: value, count: countOf(field, value) }))
  }

  const facets = computed<AgentTeamFacet[]>(() => [
    { id: 'ticket', label: t('facets.ticket'), options: valueOptions('ticket') },
    { id: 'gaps_and_overlaps', label: t('facets.gapsAndOverlaps'), options: valueOptions('gaps_and_overlaps') },
    {
      id: 'state',
      label: t('facets.state'),
      options: CONTRACT_STATES.map((value) => ({ value, label: t(badgeKey(value)), count: countOf('state', value) })),
    },
  ])

  const chart = computed<CountChartItem[]>(() =>
    CONTRACT_STATES.map((state) => ({ label: t(badgeKey(state)), count: countOf('state', state) })),
  )

  const kpis = computed<KpiItem[]>(() => {
    const now = new Date()
    const thisMonth = rows.value.filter((row) => {
      if (row.proposed_on === null) return false
      const proposed = new Date(row.proposed_on)
      return proposed.getUTCFullYear() === now.getUTCFullYear() && proposed.getUTCMonth() === now.getUTCMonth()
    }).length
    return [
      { id: 'count', label: t('kpi.count'), value: `${total.value} ` },
      { id: 'needsAttention', label: t('kpi.needsAttention'), value: `${countOf('state', 'proposed')} ` },
      { id: 'newThisMonth', label: t('kpi.newThisMonth'), value: `${thisMonth} ` },
      {
        id: 'countByState',
        label: t('kpi.countByState'),
        value: chart.value.map((item) => `${item.label} ${item.count}`).join(' · '),
      },
    ]
  })

  return { load, facets, kpis, chart }
}
