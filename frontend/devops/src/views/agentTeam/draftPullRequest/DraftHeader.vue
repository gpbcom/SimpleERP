<script setup lang="ts">
import { computed } from 'vue'

import CommitId from '../shared/CommitId.vue'
import StateBadge from '../../../components/shared/StateBadge.vue'
import type { DraftPullRequest } from './draftPullRequestTypes'
import { useDraftText } from './useDraftText'

const props = defineProps<{ draft: DraftPullRequest }>()
const t = useDraftText()
const tone = computed(() => {
  if (props.draft.state === 'merged') return 'success'
  return props.draft.state === 'closed' ? 'error' : 'warning'
})
</script>

<template>
  <header class="draft-header">
    <h1>{{ t('title') }} #{{ draft.number }}</h1>
    <span>#{{ draft.ticket.number }} {{ draft.ticket.title }}</span>
    <StateBadge
      :label="t(`badges.${draft.state}`)"
      :tone="tone"
    />
    <span class="draft-header__commits">
      {{ t('commits.head') }} <CommitId :commit="draft.head_commit" />
      =
      {{ t('commits.verified') }} <CommitId :commit="draft.verified_commit" />
    </span>
  </header>
</template>

<style scoped>
.draft-header { display: flex; flex-wrap: wrap; align-items: center; gap: var(--space-4); }
.draft-header h1 { margin: 0; }
.draft-header__commits { display: inline-flex; align-items: center; gap: var(--space-2); }
</style>
