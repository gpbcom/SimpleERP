<script setup lang="ts">
import { computed, onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'

import type { RoleState } from '@/api/agentTeam/agentTeamTypes'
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

import { ACTION_ROLES, ATTENTION_FIRST_ROLES, badgeKey, STATE_TONES } from './agentRoles/agentRolesTypes'
import { useAgentRolesList, type AgentRoleRow } from './agentRoles/useAgentRolesList'
import { useAgentRolesText } from './agentRoles/useAgentRolesText'

const { t, locale } = useAgentRolesText()
const { load, facets, kpis, chart } = useAgentRolesList()
const router = useRouter()
const currentRoles = useCurrentRolesStore()
const bulk = locale === 'fr' ? listFr.bulk : listEn.bulk
const ready = ref(false)

const COLUMN_FIELDS = [
  ['name', 'name'],
  ['tools', 'tools'],
  ['writes', 'writes'],
  ['maxTurns', 'max_turns'],
  ['budget', 'budget'],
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

const attentionFirst = computed(
  () =>
    currentRoles.roles.some((role) => ATTENTION_FIRST_ROLES.includes(role)) && !currentRoles.roles.includes('maintainer'),
)

const savedViews = computed<AgentTeamView[]>(() => {
  const views = VIEW_IDS.map(([key, id]) => ({ id, label: t(`views.${key}`) }))
  return attentionFirst.value ? [...views.slice(1, 2), ...views.slice(0, 1), ...views.slice(2)] : views
})

const actions = computed<AgentTeamAction<AgentRoleRow>[]>(() => [
  { id: 'create', label: t('new'), roles: ACTION_ROLES },
  {
    id: 'changeState',
    label: bulk.changeState,
    roles: ACTION_ROLES,
    allowed: (row) => row.state !== 'retired',
  },
  { id: 'tag', label: bulk.tag, roles: ACTION_ROLES },
  { id: 'export', label: bulk.export, roles: ACTION_ROLES },
  { id: 'delete', label: bulk.delete, roles: ACTION_ROLES },
])

function openHref(row: AgentRoleRow): string {
  return router.resolve({ name: 'agentTeamWorkersOfRole', query: { role: row.name } }).href
}

onMounted(async () => {
  await currentRoles.load()
  ready.value = true
})
</script>

<template>
  <AgentTeamList
    v-if="ready"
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
    <template #cell-writes="{ value }">
      {{ t(`writesValues.${String(value)}`) }}
    </template>
    <template #cell-state="{ value }">
      <StateBadge
        :label="t(badgeKey(String(value)))"
        :tone="STATE_TONES[value as RoleState]"
      />
    </template>
  </AgentTeamList>
</template>
