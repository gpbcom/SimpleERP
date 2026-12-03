<script setup lang="ts">
import CommitId from '../shared/CommitId.vue'
import StateBadge from '../../../components/shared/StateBadge.vue'
import { BADGE_TEXT_KEYS, BADGE_TONES, badgeKey, MAX_CYCLES, type VerificationRecord } from './candidateVerificationTypes'
import { useCandidateVerificationText } from './useCandidateVerificationText'

defineProps<{ item: VerificationRecord }>()
const t = useCandidateVerificationText()
</script>

<template>
  <header class="verification-header">
    <h1>{{ t('title') }}</h1>
    <span>#{{ item.ticket.number }} {{ item.ticket.title }}</span>
    <span>{{ t('fields.cycle', { cycle: item.cycle, max: MAX_CYCLES }) }}</span>
    <span>{{ t('fields.candidateCommit') }} <CommitId :commit="item.candidate_commit" /></span>
    <StateBadge
      :label="t(`badges.${BADGE_TEXT_KEYS[badgeKey(item.state)] ?? 'running'}`)"
      :tone="BADGE_TONES[badgeKey(item.state)] ?? 'neutral'"
    />
  </header>
</template>

<style scoped>
.verification-header { display: flex; flex-wrap: wrap; align-items: center; gap: var(--space-4); }
h1 { margin: 0; }
</style>
