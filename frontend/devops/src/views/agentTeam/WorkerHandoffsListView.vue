<script setup lang="ts">
import { computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'

import type { WorkerHandoff } from '@/api/agentTeam/agentTeamTypes'
import CountChart from '@/components/CountChart.vue'
import listEn from '@/locales/agentTeam/list.en.json'
import listFr from '@/locales/agentTeam/list.fr.json'
import { useCurrentRolesStore } from '@/stores/currentRoles'
import AgentTeamList, {
  type AgentTeamAction,
  type AgentTeamColumn,
  type AgentTeamView,
} from '@/views/agentTeam/shared/list/AgentTeamList.vue'
import StateBadge from '@/views/agentTeam/shared/StateBadge.vue'

import { useWorkerHandoffsList } from './workerHandoffs/useWorkerHandoffsList'
import { useWorkerHandoffsText } from './workerHandoffs/useWorkerHandoffsText'
import { ACTION_ROLES, badgeKey, STATE_TONES } from './workerHandoffs/workerHandoffsTypes'

const SHORT_LENGTH = 7
const CLOSED_STATES: Array<WorkerHandoff['state']> = ['integrated', 'abandoned']
const { t, locale } = useWorkerHandoffsText()
const { load, facets, kpis, chart } = useWorkerHandoffsList()
const router = useRouter()
const currentRoles = useCurrentRolesStore()
const bulk = locale === 'fr' ? listFr.bulk : listEn.bulk

const COLUMN_FIELDS = [
  ['role', 'role'],
  ['branch', 'branch'],
  ['startingCommit', 'starting_commit'],
  ['commits', 'commits'],
  ['blockers', 'blockers'],
  ['state', 'state'],
] as const

const columns = computed<AgentTeamColumn[]>(() =>
  COLUMN_FIELDS.map(([key, field]) => ({ labelKey: `columns.${key}`, label: t(`columns.${key}`), field, sortable: true })),
)

const savedViews = computed<AgentTeamView[]>(() =>
  [
    ['all', 'all'],
    ['needs-attention', 'needsAttention'],
    ['recently-changed', 'recentlyChanged'],
  ].map(([id, key]) => ({ id, label: t(`views.${key}`) })),
)

const actions = computed<AgentTeamAction<WorkerHandoff>[]>(() => [
  { id: 'create', label: t('actions.new'), roles: ACTION_ROLES },
  {
    id: 'changeState',
    label: bulk.changeState,
    roles: ACTION_ROLES,
    allowed: (row) => !CLOSED_STATES.includes(row.state),
  },
  { id: 'tag', label: bulk.tag, roles: ACTION_ROLES },
  { id: 'export', label: bulk.export, roles: ACTION_ROLES },
  { id: 'delete', label: bulk.delete, roles: ACTION_ROLES },
])

function open(row: WorkerHandoff): void {
  void router.push({ name: 'agentTeamWorkerHandoff', params: { handoffId: row.id } })
}

function shortCommit(value: unknown): string {
  return String(value).slice(0, SHORT_LENGTH)
}

function commitsOf(value: unknown): string {
  return Array.isArray(value) ? value.map(shortCommit).join(', ') : t('none')
}

function blockersOf(value: unknown): string {
  return Array.isArray(value) && value.length > 0 ? value.join(', ') : t('none')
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
    @open="open"
  >
    <template #header>
      <h1>{{ t('title') }}</h1>
    </template>
    <template #chart>
      <CountChart
        :label="t('chart.byState')"
        :items="chart"
      />
    </template>
    <template #cell-starting_commit="{ value }">
      {{ shortCommit(value) }}
    </template>
    <template #cell-commits="{ value }">
      {{ commitsOf(value) }}
    </template>
    <template #cell-blockers="{ value }">
      {{ blockersOf(value) }}
    </template>
    <template #cell-state="{ value }">
      <StateBadge
        :label="t(badgeKey(String(value)))"
        :tone="STATE_TONES[value as WorkerHandoff['state']]"
      />
    </template>
  </AgentTeamList>
</template>
