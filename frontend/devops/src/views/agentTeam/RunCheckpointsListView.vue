<script setup lang="ts">
import { computed, onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'

import type { RunCheckpoint } from '@/api/agentTeam/agentTeamTypes'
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

import {
  ACTION_ROLES,
  DEFAULT_VIEWS,
  hasCause,
  SAVED_VIEWS,
  STATE_TONES,
  stateKey,
  stateOf,
} from './runCheckpoints/runCheckpointsTypes'
import { useRunCheckpointsList } from './runCheckpoints/useRunCheckpointsList'
import { useRunCheckpointsText } from './runCheckpoints/useRunCheckpointsText'

const { t, locale } = useRunCheckpointsText()
const { load, facets, kpis, chart } = useRunCheckpointsList()
const router = useRouter()
const currentRoles = useCurrentRolesStore()
const bulk = locale === 'fr' ? listFr.bulk : listEn.bulk
const ready = ref(false)

const COLUMN_FIELDS = [
  ['run', 'run'],
  ['repository', 'repository'],
  ['stage', 'stage'],
  ['stopCause', 'stop_cause'],
  ['savedAt', 'saved_at'],
  ['state', 'state'],
] as const

const columns = computed<AgentTeamColumn[]>(() =>
  COLUMN_FIELDS.map(([key, field]) => ({ labelKey: `column.${key}`, label: t(`column.${key}`), field, sortable: true })),
)

const defaultView = computed(
  () => currentRoles.roles.map((role) => DEFAULT_VIEWS[role]).find((id) => id !== undefined) ?? 'all',
)

// The list opens on its first saved view, so the persona's default comes first.
const savedViews = computed<AgentTeamView[]>(() => {
  const views = SAVED_VIEWS.map(([id, key]) => ({ id, label: t(`view.${key}`) }))
  return [
    ...views.filter((view) => view.id === defaultView.value),
    ...views.filter((view) => view.id !== defaultView.value),
  ]
})

const actions = computed<AgentTeamAction<RunCheckpoint>[]>(() => [
  { id: 'create', label: t('create'), roles: ACTION_ROLES },
  { id: 'changeState', label: bulk.changeState, roles: ACTION_ROLES },
  { id: 'tag', label: bulk.tag, roles: ACTION_ROLES },
  { id: 'export', label: bulk.export, roles: ACTION_ROLES },
  { id: 'delete', label: bulk.delete, roles: ACTION_ROLES },
])

function openHref(): string {
  return router.resolve({ name: 'agentTeamRunResume' }).href
}

function savedAt(value: unknown): string {
  const date = new Date(String(value))
  if (Number.isNaN(date.getTime())) return String(value)
  const text = date.toLocaleString(locale === 'fr' ? 'fr-FR' : 'en-GB', {
    day: '2-digit',
    month: '2-digit',
    year: 'numeric',
    hour: '2-digit',
    minute: '2-digit',
    hour12: false,
    timeZone: 'UTC',
  })
  return text.replace(',', '')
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
    row-key="run"
    :title="t('title')"
    :empty-label="t('empty')"
    :open-href="openHref"
  >
    <template #header>
      <h1>{{ t('title') }}</h1>
    </template>
    <template #chart>
      <p class="run-checkpoints__chart-title">
        {{ t('chart') }}
      </p>
      <CountChart
        :label="t('chart')"
        :items="chart"
      />
    </template>
    <template #cell-stop_cause="{ value }">
      {{ hasCause(value) ? value : t('none') }}
    </template>
    <template #cell-saved_at="{ value }">
      {{ savedAt(value) }}
    </template>
    <template #cell-state="{ value }">
      <StateBadge
        :label="t(stateKey(value))"
        :tone="STATE_TONES[stateOf(value)] ?? 'neutral'"
      />
    </template>
  </AgentTeamList>
</template>

<style scoped>
.run-checkpoints__chart-title { margin: 0 0 var(--space-2); font-size: 0.875rem; color: var(--color-text-muted); }
</style>
