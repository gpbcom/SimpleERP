<script setup lang="ts">
import { computed, onScopeDispose, ref } from 'vue'
import { useRoute } from 'vue-router'

import { stopRun, stopWorker } from '@/api/agentTeam/agentTeamActions'
import { fetchWorkers } from '@/api/agentTeam/agentTeamClient'
import EmptyState from '@/components/EmptyState.vue'
import ErrorMessage from '@/components/ErrorMessage.vue'

import { useWorkersText, type WorkersItem } from './agentWorkers/types'
import WorkerBlockers from './agentWorkers/WorkerBlockers.vue'
import WorkersBudget from './agentWorkers/WorkersBudget.vue'
import WorkersHeader from './agentWorkers/WorkersHeader.vue'
import WorkersTable from './agentWorkers/WorkersTable.vue'
import DesktopOnlyNotice from './shared/DesktopOnlyNotice.vue'
import LoadingPlaceholder from './shared/LoadingPlaceholder.vue'
import { useAgentTeamRefusals, useScreenState, type Loaded } from './shared/useScreenState'

const READ_ONLY_STATES = ['Locked']

const t = useWorkersText()
const route = useRoute()
const refusals = useAgentTeamRefusals()
const runId = computed(() => String(route.params.runId ?? 'current'))
const locked = ref(false)
const acting = ref(false)
const offline = ref(!navigator.onLine)
const onOffline = (): void => {
  offline.value = true
}
const onOnline = (): void => {
  offline.value = false
}
window.addEventListener('offline', onOffline)
window.addEventListener('online', onOnline)
onScopeDispose(() => {
  window.removeEventListener('offline', onOffline)
  window.removeEventListener('online', onOnline)
})

const screen = useScreenState<WorkersItem, Record<string, unknown>>(
  async () => {
    refusals.clear()
    const loaded = (await fetchWorkers(runId.value)) as unknown as Loaded<WorkersItem, Record<string, unknown>>
    locked.value = loaded.item !== null && READ_ONLY_STATES.includes(loaded.item.contract.state)
    return loaded
  },
  () => locked.value,
)

const canAct = computed(() => screen.state.value === 'normal')
const refusal = computed(() => refusals.refusals[refusals.refusals.length - 1])

async function act(call: () => Promise<unknown>): Promise<void> {
  acting.value = true
  try {
    await call()
    await screen.reload()
  } finally {
    acting.value = false
  }
}
function onStopRun(): Promise<void> {
  return act(() => stopRun(runId.value))
}
function onStopWorker(role: string): Promise<void> {
  return act(() => stopWorker(runId.value, role))
}
</script>

<template>
  <section class="agent-workers">
    <div
      v-if="offline || screen.state.value === 'offline'"
      class="agent-workers__offline"
      role="status"
    >
      <strong>{{ t('states.offline') }}</strong>
      <p>{{ t('states.offlineWhy') }}</p>
    </div>
    <DesktopOnlyNotice v-else>
      <LoadingPlaceholder v-if="screen.state.value === 'loading'" />
      <ErrorMessage
        v-else-if="screen.state.value === 'error'"
        :title="t('errors.title')"
        :why="t('errors.why')"
        :action-label="t('errors.retry')"
        :reference="refusal?.code"
        :reference-label="t('errors.reference')"
        @action="screen.reload()"
      />
      <EmptyState
        v-else-if="screen.state.value === 'empty'"
        :title="t('states.empty')"
      />
      <template v-else-if="screen.item.value">
        <WorkersHeader
          :item="screen.item.value"
          :can-act="canAct"
          :busy="acting"
          @stop-run="onStopRun"
        />
        <p
          v-if="screen.state.value === 'readOnly'"
          role="status"
        >
          {{ t('states.readOnly') }}
        </p>
        <WorkersTable
          :workers="screen.item.value.workers"
          :can-act="canAct"
          :busy="acting"
          @stop-worker="onStopWorker"
        />
        <WorkerBlockers :workers="screen.item.value.workers" />
        <WorkersBudget :item="screen.item.value" />
      </template>
    </DesktopOnlyNotice>
  </section>
</template>

<style scoped>
.agent-workers { display: flex; flex-direction: column; gap: var(--space-4); }
.agent-workers__offline { padding: var(--space-4); border: 1px solid var(--color-warning); border-radius: var(--radius-field); }
</style>
