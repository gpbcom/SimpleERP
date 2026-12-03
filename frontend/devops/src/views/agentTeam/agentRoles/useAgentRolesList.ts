import { computed, ref, type ComputedRef } from 'vue'

import { fetchRoles } from '@/api/agentTeam/agentTeamClient'
import type { AgentRole } from '@/api/agentTeam/agentTeamTypes'
import type { CountChartItem } from '@/components/shared/CountChart.vue'
import type { KpiItem } from '@/components/shared/KpiStrip.vue'
import type { AgentTeamFacet } from '@/views/agentTeam/shared/list/AgentTeamList.vue'
import type { AgentTeamPage, AgentTeamQuery } from '@/views/agentTeam/shared/list/useAgentTeamList'

import { badgeKey, ROLE_STATES, WRITES_VALUES } from './agentRolesTypes'
import { useAgentRolesText } from './useAgentRolesText'

/** A role as the list shows it: the tools, the writes and the budget are one text each. The owner is never kept. */
export type AgentRoleRow = Omit<AgentRole, 'tools' | 'writes' | 'budget' | 'owner'> & {
  tools: string
  writes: 'yes' | 'no'
  budget: string
}

export interface AgentRolesListModel {
  load: (query: AgentTeamQuery) => Promise<AgentTeamPage<AgentRoleRow>>
  facets: ComputedRef<AgentTeamFacet[]>
  kpis: ComputedRef<KpiItem[]>
  chart: ComputedRef<CountChartItem[]>
}

type FacetField = 'name' | 'writes' | 'state'

function toolsText(value: unknown): string {
  return Array.isArray(value) ? value.join(', ') : String(value ?? '')
}

function writesOf(value: unknown): 'yes' | 'no' {
  return value === true || value === 'yes' ? 'yes' : 'no'
}

function budgetText(value: unknown): string {
  if (typeof value === 'object' && value !== null) {
    const money = value as { amount?: unknown; currency?: unknown }
    return `${String(money.amount ?? '')} ${String(money.currency ?? '')}`.trim()
  }
  return String(value ?? '')
}

/** The read, the facets, the KPI strip and the chart of S-F25-L20, computed from the rows of the last page read. */
export function useAgentRolesList(): AgentRolesListModel {
  const { t } = useAgentRolesText()
  const rows = ref<AgentRoleRow[]>([])
  const total = ref(0)
  const names = ref<string[]>([])

  async function load(query: AgentTeamQuery): Promise<AgentTeamPage<AgentRoleRow>> {
    const page = await fetchRoles(query)
    const items = page.items.map(
      (row): AgentRoleRow => ({
        name: row.name,
        purpose: row.purpose,
        tools: toolsText(row.tools),
        writes: writesOf(row.writes),
        max_turns: row.max_turns,
        time_limit_min: row.time_limit_min,
        budget: budgetText(row.budget),
        changed_on: row.changed_on,
        state: row.state,
      }),
    )
    rows.value = items
    total.value = page.total
    names.value = [...new Set([...names.value, ...items.map((row) => row.name)])]
    return { ...page, items }
  }

  function countOf(field: FacetField, value: string): number {
    return rows.value.filter((row) => String(row[field]) === value).length
  }

  const facets = computed<AgentTeamFacet[]>(() => [
    {
      id: 'name',
      label: t('facets.name'),
      options: names.value.map((value) => ({ value, label: value, count: countOf('name', value) })),
    },
    {
      id: 'writes',
      label: t('facets.writes'),
      options: WRITES_VALUES.map((value) => ({
        value,
        label: t(`writesValues.${value}`),
        count: countOf('writes', value),
      })),
    },
    {
      id: 'state',
      label: t('facets.state'),
      options: ROLE_STATES.map((value) => ({ value, label: t(badgeKey(value)), count: countOf('state', value) })),
    },
  ])

  const chart = computed<CountChartItem[]>(() =>
    ROLE_STATES.map((state) => ({ label: t(badgeKey(state)), count: countOf('state', state) })),
  )

  const kpis = computed<KpiItem[]>(() => {
    const month = new Date().toISOString().slice(0, 7)
    const thisMonth = rows.value.filter((row) => String(row.changed_on).startsWith(month)).length
    return [
      { id: 'count', label: t('kpi.count'), value: `${total.value} ` },
      { id: 'needsAttention', label: t('kpi.needsAttention'), value: `${countOf('state', 'suspended')} ` },
      { id: 'newThisMonth', label: t('kpi.newThisMonth'), value: `${thisMonth} ` },
    ]
  })

  return { load, facets, kpis, chart }
}
