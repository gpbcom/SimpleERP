<script setup lang="ts">
import { RouterLink } from 'vue-router'

import ErrorMessage from '@/components/shared/ErrorMessage.vue'

import type { VerificationRecord } from './candidateVerificationTypes'
import { useCandidateVerificationText } from './useCandidateVerificationText'

defineProps<{
  item: VerificationRecord
  canRepair: boolean
  canSendBlockers: boolean
  busy: boolean
  failed: boolean
}>()
defineEmits<{ (event: 'repair'): void; (event: 'send-blockers'): void }>()
const t = useCandidateVerificationText()
</script>

<template>
  <footer class="verification-actions">
    <ErrorMessage
      v-if="failed"
      :title="t('actionFailed')"
      :why="t('actionFailedWhy')"
    />
    <RouterLink
      v-if="item.superseded_by"
      :to="`/agent-team/verifications/${encodeURIComponent(item.superseded_by.verification_id)}`"
    >
      {{ t('supersededBy', { commit: item.superseded_by.candidate_commit.slice(0, 7) }) }}
    </RouterLink>
    <div
      v-if="canRepair || canSendBlockers"
      class="verification-actions__row"
    >
      <button
        v-if="canRepair"
        type="button"
        :disabled="busy"
        @click="$emit('repair')"
      >
        {{ t('actions.sendToRepair') }}
      </button>
      <button
        v-if="canSendBlockers"
        type="button"
        :disabled="busy"
        @click="$emit('send-blockers')"
      >
        {{ t('actions.sendTheBlockersToTheMaintainer') }}
      </button>
    </div>
  </footer>
</template>

<style scoped>
.verification-actions { display: flex; flex-direction: column; gap: var(--space-3); }
.verification-actions__row { display: flex; flex-wrap: wrap; gap: var(--space-3); }
a { color: var(--color-primary); }
</style>
