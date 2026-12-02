<script setup lang="ts">
import { ApiProblemError } from '@simpleerp/api-client'
import { computed, ref } from 'vue'
import { useRoute } from 'vue-router'

import { stopRun } from '@/api/agentTeam/agentTeamActions'
import { fetchIntegration } from '@/api/agentTeam/agentTeamClient'
import type { IntegrationResource } from '@/api/agentTeam/agentTeamTypes'
import ErrorMessage from '@/components/ErrorMessage.vue'

import ConflictPanel from './integration/ConflictPanel.vue'
import IntegrationFooter from './integration/IntegrationFooter.vue'
import IntegrationHeader from './integration/IntegrationHeader.vue'
import IntegrationPicks from './integration/IntegrationPicks.vue'
import { useIntegrationText } from './integration/useIntegrationText'
import DesktopOnlyNotice from './shared/DesktopOnlyNotice.vue'
import LoadingPlaceholder from './shared/LoadingPlaceholder.vue'
import OfflineNotice from './shared/OfflineNotice.vue'
import { useAgentTeamRefusals, useScreenState, useSharedText } from './shared/useScreenState'

interface IntegrationContext {
  roles_waiting?: string[]
}

const t = useIntegrationText()
const shared = useSharedText()
const route = useRoute()
const refusals = useAgentTeamRefusals()
const runId = String(route.params.runId)
const finished = ref(false)
const busy = ref(false)
const stopFailed = ref(false)

const screen = useScreenState<IntegrationResource, IntegrationContext>(
  async () => {
    refusals.clear()
    const detail = await fetchIntegration(runId)
    finished.value = detail.item?.state === 'finished'
    return { item: detail.item, context: detail.context as IntegrationContext }
  },
  () => finished.value,
)

const item = computed(() => screen.item.value)
const code = computed(() => refusals.refusals.at(-1)?.code)
const rolesWaiting = computed(() => screen.context.value?.roles_waiting ?? [])
const canAct = computed(() => screen.state.value === 'normal')

async function stop(): Promise<void> {
  busy.value = true
  stopFailed.value = false
  try {
    await stopRun(runId)
    await screen.reload()
  } catch (error) {
    stopFailed.value = true
    if (error instanceof ApiProblemError) refusals.show({ code: error.code, status: error.status })
  } finally {
    busy.value = false
  }
}
</script>

<template>
  <OfflineNotice :reload="() => undefined">
    <DesktopOnlyNotice>
      <main class="integration">
        <template v-if="screen.state.value === 'loading'">
          <p class="integration__sr">
            {{ shared('loading') }}
          </p>
          <LoadingPlaceholder />
        </template>

        <ErrorMessage
          v-else-if="screen.state.value === 'error'"
          :title="t('states.errorTitle')"
          :why="t('states.errorWhy')"
          :reference="code"
          :reference-label="t('states.code')"
        />

        <template v-else-if="screen.state.value === 'empty'">
          <h1>{{ t('title') }}</h1>
          <p>{{ t('states.empty') }}</p>
          <p>{{ t('states.emptyWhy') }}</p>
          <ul>
            <li
              v-for="role in rolesWaiting"
              :key="role"
            >
              {{ role }}
            </li>
          </ul>
        </template>

        <template v-else-if="item">
          <IntegrationHeader :item="item" />
          <IntegrationPicks :picks="item.picks" />
          <ConflictPanel
            v-if="item.conflict"
            :conflict="item.conflict"
            :can-open="canAct"
          />
          <ErrorMessage
            v-if="stopFailed"
            :title="t('states.stopFailed')"
            :reference="code"
            :reference-label="t('states.code')"
          />
          <IntegrationFooter
            :item="item"
            :can-act="canAct"
            :busy="busy"
            @stop="stop"
          />
        </template>
      </main>
    </DesktopOnlyNotice>
  </OfflineNotice>
</template>

<style scoped>
.integration { display: flex; flex-direction: column; gap: var(--space-4); }
.integration__sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); }
</style>
