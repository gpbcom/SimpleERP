<script setup lang="ts">
import { computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'

import type { ContractState } from '@/api/agentTeam/agentTeamTypes'
import CountChart from '@/components/CountChart.vue'
import listEn from '@/locales/agentTeam/list.en.json'
import listFr from '@/locales/agentTeam/list.fr.json'
import { useCurrentRolesStore } from '@/stores/currentRoles'
import CommitId from '@/views/agentTeam/shared/CommitId.vue'
import AgentTeamList, {
  type AgentTeamAction,
  type AgentTeamColumn,
  type AgentTeamView,
} from '@/views/agentTeam/shared/list/AgentTeamList.vue'
import StateBadge from '@/views/agentTeam/shared/StateBadge.vue'

import { useWorkContractsList, type WorkContractRow } from './workContracts/useWorkContractsList'
import { useWorkContractsText } from './workContracts/useWorkContractsText'
import { ACTION_ROLES, badgeKey, FINAL_STATES, STATE_TONES } from './workContracts/workContractsTypes'

const { t, locale } = useWorkContractsText()
const { load, facets, kpis, chart } = useWorkContractsList()
const router = useRouter()
const currentRoles = useCurrentRolesStore()
const bulk = locale === 'fr' ? listFr.bulk : listEn.bulk

const COLUMN_FIELDS = [
  ['ticket', 'ticket'],
  ['startingCommit', 'starting_commit'],
  ['version', 'version'],
  ['gapsAndOverlaps', 'gaps_and_overlaps'],
  ['requiredChecks', 'required_checks'],
  ['state', 'state'],
] as const

const VIEW_IDS = [
  ['all', 'all'],
  ['needsAttention', 'needs_attention'],
  ['recentlyChanged', 'recently_changed'],
] as const

const columns = computed<AgentTeamColumn[]>(() =>
  COLUMN_FIELDS.map(([key, field]) => ({ labelKey: `columns.${key}`, label: t(`columns.${key}`), field, sortable: true })),
)

const savedViews = computed<AgentTeamView[]>(() => VIEW_IDS.map(([key, id]) => ({ id, label: t(`views.${key}`) })))

const actions = computed<AgentTeamAction<WorkContractRow>[]>(() => [
  { id: 'create', label: t('actions.new'), roles: ACTION_ROLES },
  {
    id: 'changeState',
    label: bulk.changeState,
    roles: ACTION_ROLES,
    allowed: (row) => !FINAL_STATES.includes(row.state),
  },
  { id: 'tag', label: bulk.tag, roles: ACTION_ROLES },
  { id: 'export', label: bulk.export, roles: ACTION_ROLES },
  { id: 'delete', label: bulk.delete, roles: ACTION_ROLES, allowed: (row) => row.state === 'draft' },
])

function openHref(row: WorkContractRow): string {
  return router.resolve({ name: 'agentTeamWorkContract', params: { contractId: row.id } }).href
}

onMounted(() => {
  void currentRoles.load()
})
</script>

<template>
  <AgentTeamList
    :columns="columns"
    :facets="facets"
    :kpis="kpis"
    :saved-views="savedViews"
    :actions="actions"
    :roles="currentRoles.roles"
    :load="load"
    :title="t('title')"
    :empty-label="t('empty')"
    :open-href="openHref"
  >
    <template #header>
      <h1>{{ t('title') }}</h1>
    </template>
    <template #chart>
      <CountChart
        :label="t('chart')"
        :items="chart"
      />
    </template>
    <template #cell-starting_commit="{ value }">
      <CommitId :commit="String(value)" />
    </template>
    <template #cell-state="{ value }">
      <StateBadge
        :label="t(badgeKey(String(value)))"
        :tone="STATE_TONES[value as ContractState]"
      />
    </template>
  </AgentTeamList>
</template>
