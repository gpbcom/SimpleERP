<script setup lang="ts">
import { computed, ref } from 'vue'
import { useRoute } from 'vue-router'

import { sendBlockers, sendToRepair } from '@/api/agentTeam/agentTeamActions'
import { fetchVerification } from '@/api/agentTeam/agentTeamClient'
import EmptyState from '@/components/EmptyState.vue'
import ErrorMessage from '@/components/ErrorMessage.vue'

import { badgeKey, MAX_CYCLES, type VerificationRecord } from './candidateVerification/candidateVerificationTypes'
import { useCandidateVerificationText } from './candidateVerification/useCandidateVerificationText'
import VerificationActions from './candidateVerification/VerificationActions.vue'
import VerificationChecks from './candidateVerification/VerificationChecks.vue'
import VerificationHeader from './candidateVerification/VerificationHeader.vue'
import VerificationVerdict from './candidateVerification/VerificationVerdict.vue'
import DesktopOnlyNotice from './shared/DesktopOnlyNotice.vue'
import LoadingPlaceholder from './shared/LoadingPlaceholder.vue'
import OfflineNotice from './shared/OfflineNotice.vue'
import { useScreenState } from './shared/useScreenState'

const route = useRoute()
const t = useCandidateVerificationText()
const verificationId = String(route.params.verificationId)
const busy = ref(false)
const failed = ref(false)
const loadedState = ref('')

const screen = useScreenState<VerificationRecord, object>(
  async () => {
    const answer = await fetchVerification(verificationId)
    const item = answer.item as unknown as VerificationRecord | null
    loadedState.value = badgeKey(item?.state ?? '')
    return { item, context: answer.context as unknown as object }
  },
  () => loadedState.value === 'passed' || loadedState.value === 'superseded',
)

const state = computed(() => badgeKey(screen.item.value?.state ?? ''))
const cyclesLeft = computed(() => (screen.item.value?.cycle ?? MAX_CYCLES) < MAX_CYCLES)
const canRepair = computed(
  () => state.value === 'changesrequested' && screen.item.value?.verdict === 'CHANGES_REQUESTED' && cyclesLeft.value,
)
const canSendBlockers = computed(
  () => state.value === 'blocked' || (state.value === 'changesrequested' && !cyclesLeft.value),
)

async function act(call: () => Promise<unknown>): Promise<void> {
  busy.value = true
  failed.value = false
  try {
    await call()
  } catch {
    failed.value = true
    busy.value = false
    return
  }
  busy.value = false
  await screen.reload()
}
</script>

<template>
  <OfflineNotice :reload="() => void screen.reload()">
    <DesktopOnlyNotice>
      <section class="candidate-verification">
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
          :message="t('empty.why')"
        />

        <template v-else-if="screen.item.value && screen.state.value !== 'offline'">
          <VerificationHeader :item="screen.item.value" />
          <VerificationChecks :checks="screen.item.value.checks" />
          <VerificationVerdict :item="screen.item.value" />
          <VerificationActions
            :item="screen.item.value"
            :can-repair="canRepair"
            :can-send-blockers="canSendBlockers"
            :busy="busy"
            :failed="failed"
            @repair="act(() => sendToRepair(verificationId))"
            @send-blockers="act(() => sendBlockers(verificationId))"
          />
        </template>
      </section>
    </DesktopOnlyNotice>
  </OfflineNotice>
</template>

<style scoped>
.candidate-verification { display: flex; flex-direction: column; gap: var(--space-4); padding: var(--space-4); }
</style>
