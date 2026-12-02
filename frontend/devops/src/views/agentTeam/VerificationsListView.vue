<script setup lang="ts">
import { computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'

import type { Verification } from '@/api/agentTeam/agentTeamTypes'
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

import { useVerificationsList } from './verifications/useVerificationsList'
import { useVerificationsText } from './verifications/useVerificationsText'
import { ACTION_ROLES, badgeKey, STATE_TONES } from './verifications/verificationsTypes'

const { t, locale } = useVerificationsText()
const { load, facets, kpis, chart } = useVerificationsList()
const router = useRouter()
const currentRoles = useCurrentRolesStore()
const bulk = locale === 'fr' ? listFr.bulk : listEn.bulk

const COLUMN_FIELDS = [
  ['ticket', 'ticket'],
  ['candidateCommit', 'candidate_commit'],
  ['cycle', 'cycle'],
  ['verdict', 'verdict'],
  ['startedAt', 'started_at'],
  ['state', 'state'],
] as const

const columns = computed<AgentTeamColumn[]>(() =>
  COLUMN_FIELDS.map(([key, field]) => ({ labelKey: `columns.${key}`, label: t(`columns.${key}`), field, sortable: true })),
)

const savedViews = computed<AgentTeamView[]>(() =>
  ['all', 'needsAttention', 'recentlyChanged'].map((id) => ({ id, label: t(`views.${id}`) })),
)

const actions = computed<AgentTeamAction<Verification>[]>(() => [
  { id: 'create', label: t('actions.new'), roles: ACTION_ROLES },
  { id: 'changeState', label: bulk.changeState, roles: ACTION_ROLES },
  { id: 'tag', label: bulk.tag, roles: ACTION_ROLES },
  { id: 'export', label: bulk.export, roles: ACTION_ROLES },
  { id: 'delete', label: bulk.delete, roles: ACTION_ROLES },
])

function openHref(row: Verification): string {
  return router.resolve({ name: 'agentTeamVerification', params: { verificationId: row.id } }).href
}

function startedAt(value: unknown): string {
  const date = new Date(String(value))
  if (Number.isNaN(date.getTime())) return String(value)
  return date.toLocaleString(locale, { dateStyle: 'medium', timeStyle: 'short', timeZone: 'UTC' })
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
    :empty-label="t('states.empty')"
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
    <template #cell-candidate_commit="{ value }">
      <CommitId :commit="String(value)" />
    </template>
    <template #cell-verdict="{ value }">
      {{ value ?? t('none') }}
    </template>
    <template #cell-started_at="{ value }">
      {{ startedAt(value) }}
    </template>
    <template #cell-state="{ value }">
      <StateBadge
        :label="t(badgeKey(String(value)))"
        :tone="STATE_TONES[value as Verification['state']]"
      />
    </template>
  </AgentTeamList>
</template>
