<script setup lang="ts">
import type { DraftPullRequest } from './draftPullRequestTypes'
import { useDraftText } from './useDraftText'

defineProps<{ draft: DraftPullRequest; asking: boolean; comment: string; busy: boolean; sent: boolean }>()
defineEmits<{ ask: []; submit: []; 'update:comment': [value: string] }>()
const t = useDraftText()
</script>

<template>
  <footer class="draft-actions">
    <div class="draft-actions__row">
      <a
        class="draft-actions__button draft-actions__button--primary"
        :href="draft.url"
      >{{ t('actions.openInGitHub') }}</a>
      <RouterLink
        class="draft-actions__link"
        :to="`/agent-team/verifications/${encodeURIComponent(draft.verification_id)}`"
      >
        {{ t('actions.openTheVerification') }}
      </RouterLink>
      <button
        v-if="!asking"
        type="button"
        class="draft-actions__button"
        @click="$emit('ask')"
      >
        {{ t('actions.askForChanges') }}
      </button>
    </div>
    <p
      v-if="sent"
      role="status"
    >
      {{ t('states.changesSent') }}
    </p>
    <form
      v-if="asking"
      class="draft-actions__form"
      @submit.prevent="$emit('submit')"
    >
      <label>
        {{ t('fields.comment') }}
        <textarea
          :value="comment"
          rows="4"
          @input="$emit('update:comment', ($event.target as HTMLTextAreaElement).value)"
        />
      </label>
      <button
        type="submit"
        class="draft-actions__button draft-actions__button--primary"
        :disabled="busy"
      >
        {{ t('actions.askForChanges') }}
      </button>
    </form>
  </footer>
</template>

<style scoped>
.draft-actions { display: flex; flex-direction: column; gap: var(--space-3); }
.draft-actions__row { display: flex; flex-wrap: wrap; align-items: center; gap: var(--space-3); }
.draft-actions__button { display: inline-flex; align-items: center; min-height: var(--field-height); padding: 0 var(--space-4); border: 1px solid var(--color-border); border-radius: var(--radius-field); background: none; color: inherit; font: inherit; cursor: pointer; text-decoration: none; }
.draft-actions__button--primary { background: var(--color-primary); border-color: var(--color-primary); color: var(--color-surface); }
.draft-actions__form { display: flex; flex-direction: column; gap: var(--space-3); max-width: 40rem; }
.draft-actions__form label { display: flex; flex-direction: column; gap: var(--space-1); font-weight: 500; }
.draft-actions__form textarea { font: inherit; padding: var(--space-2); border: 1px solid var(--color-border); border-radius: var(--radius-field); }
</style>
