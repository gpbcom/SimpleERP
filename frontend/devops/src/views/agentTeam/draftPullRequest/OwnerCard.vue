<script setup lang="ts">
import type { DraftPullRequest } from './draftPullRequestTypes'
import { useDraftDate, useDraftText } from './useDraftText'

defineProps<{ draft: DraftPullRequest; offline: boolean; followed: boolean; busy: boolean; canFollow: boolean }>()
defineEmits<{ follow: [] }>()
const t = useDraftText()
const formatDate = useDraftDate()
</script>

<template>
  <article class="owner-card">
    <h2>{{ draft.ticket.title }}</h2>
    <p><strong>{{ draft.plain_status }}</strong></p>
    <p>{{ draft.changes }}</p>
    <div
      v-if="draft.ticket.kind === 'FRONTEND'"
      class="owner-card__shots"
    >
      <img
        v-for="shot in draft.specification_screenshots"
        :key="shot.url"
        :src="shot.url"
        :alt="shot.label"
      >
    </div>
    <p class="owner-card__read">
      {{ t('states.lastRead', { date: formatDate(draft.status_read_at) }) }}
    </p>
    <p
      v-if="followed"
      role="status"
    >
      {{ t('states.following') }}
    </p>
    <button
      v-if="canFollow"
      type="button"
      class="owner-card__follow"
      :disabled="offline || busy"
      :title="offline ? t('states.followWaits') : undefined"
      @click="$emit('follow')"
    >
      {{ t('actions.follow') }}
    </button>
  </article>
</template>

<style scoped>
.owner-card { display: flex; flex-direction: column; gap: var(--space-3); padding: var(--space-4); border: 1px solid var(--color-border); border-radius: var(--radius-panel); }
.owner-card h2, .owner-card p { margin: 0; }
.owner-card__follow { min-height: 44px; width: 100%; border: 1px solid var(--color-primary); border-radius: var(--radius-field); background: var(--color-primary); color: var(--color-surface); font: inherit; cursor: pointer; }
.owner-card__follow:disabled { opacity: 0.5; cursor: not-allowed; }
.owner-card__shots { display: flex; flex-direction: column; gap: var(--space-3); }
.owner-card__shots img { max-width: 100%; border-radius: var(--radius-field); }
.owner-card__read { color: var(--color-text-muted); font-size: 0.8125rem; }
</style>
