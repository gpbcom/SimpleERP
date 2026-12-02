<script setup lang="ts">
import { computed, inject, onMounted, ref } from 'vue'
import { useRoute } from 'vue-router'

import { clearBlocker, stopRun } from '@/api/agentTeam/agentTeamActions'
import { fetchHandoff } from '@/api/agentTeam/agentTeamClient'
import EmptyState from '@/components/EmptyState.vue'
import ErrorMessage from '@/components/ErrorMessage.vue'
import { i18nKey } from '@/i18n/createDevopsI18n'
import { useCurrentRolesStore } from '@/stores/currentRoles'

import DesktopOnlyNotice from './shared/DesktopOnlyNotice.vue'
import LoadingPlaceholder from './shared/LoadingPlaceholder.vue'
import OfflineNotice from './shared/OfflineNotice.vue'
import { useScreenState } from './shared/useScreenState'
import HandoffActions from './workerHandoff/HandoffActions.vue'
import HandoffContent from './workerHandoff/HandoffContent.vue'
import type { HandoffContext, HandoffRecord, HandoffStateName } from './workerHandoff/workerHandoffTypes'

const route = useRoute()
const i18n = inject(i18nKey)
const t = (key: string): string => (i18n ? i18n.t(`agentTeam.workerHandoff.${key}`) : key)
const roles = useCurrentRolesStore()
const failed = ref(false)

const handoffId = String(route.params.handoffId)
const loadedState = ref<HandoffStateName | null>(null)
const screen = useScreenState<HandoffRecord, HandoffContext>(
  async () => {
    const answer = await fetchHandoff(handoffId)
    loadedState.value = (answer.item as unknown as HandoffRecord | null)?.state ?? null
    return {
      item: answer.item as unknown as HandoffRecord | null,
      context: answer.context as unknown as HandoffContext,
    }
  },
  () => loadedState.value === 'Accepted' || loadedState.value === 'Integrated',
)

const maintainer = computed(() => roles.roles.includes('maintainer'))
const runId = computed(() => screen.context.value?.run_id ?? '')

async function act(call: () => Promise<unknown>): Promise<void> {
  failed.value = false
  try {
    await call()
  } catch {
    failed.value = true
    return
  }
  await screen.reload()
}

async function onClear(decision: string): Promise<void> {
  await act(() => clearBlocker(handoffId, { decision }))
}

async function onStop(): Promise<void> {
  await act(() => stopRun(runId.value))
}

onMounted(() => {
  void roles.load()
})
</script>

<template>
  <OfflineNotice :reload="() => void screen.reload()">
    <DesktopOnlyNotice>
      <section class="worker-handoff">
        <h1>
          {{ t('title') }}
          <small v-if="runId">{{ t('run') }} {{ runId }}</small>
        </h1>

        <LoadingPlaceholder v-if="screen.state.value === 'loading'" />

        <ErrorMessage
          v-else-if="screen.state.value === 'error'"
          :title="t('errorTitle')"
          :why="t('errorWhy')"
          :action-label="t('retry')"
          @action="screen.reload"
        />

        <EmptyState
          v-else-if="screen.state.value === 'empty'"
          :title="t('empty.title')"
          :message="`${t('empty.turns')}: ${screen.context.value?.turns}. ${t('empty.cost')}: ${screen.context.value?.cost_so_far}`"
        />

        <template v-else-if="screen.item.value && screen.state.value !== 'offline'">
          <HandoffContent :item="screen.item.value" />
          <HandoffActions
            :item="screen.item.value"
            :maintainer="maintainer"
            :failed="failed"
            @clear-blocker="onClear"
            @stop-run="onStop"
          />
        </template>
      </section>
    </DesktopOnlyNotice>
  </OfflineNotice>
</template>

<style scoped>
.worker-handoff { display: flex; flex-direction: column; gap: var(--space-4); }
h1 { margin: 0; }
h1 small { font-size: 0.875rem; font-weight: 400; color: var(--color-text-muted); }
</style>
