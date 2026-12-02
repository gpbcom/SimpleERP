<script setup lang="ts">
import { ref } from 'vue'

import { useRunResumeText } from './useRunResumeText'

defineProps<{ can: Record<'rerun' | 'open' | 'abandon' | 'move', boolean>; busy: boolean }>()
const emit = defineEmits<{
  (event: 'rerun'): void
  (event: 'open'): void
  (event: 'abandon'): void
  (event: 'move', position: number): void
}>()
const t = useRunResumeText()
const moving = ref(false)
const confirming = ref(false)
const position = ref(1)

function submitMove(): void {
  emit('move', position.value)
  moving.value = false
}

function confirmAbandon(): void {
  emit('abandon')
  confirming.value = false
}
</script>

<template>
  <nav
    class="run-actions"
    :aria-label="t('actions.label')"
  >
    <button
      v-if="can.rerun"
      type="button"
      :disabled="busy"
      @click="emit('rerun')"
    >
      {{ t('actions.rerunFromTheCheckpoint') }}
    </button>
    <button
      v-if="can.open"
      type="button"
      :disabled="busy"
      @click="emit('open')"
    >
      {{ t('actions.openTheCheckpoint') }}
    </button>
    <button
      v-if="can.abandon"
      type="button"
      :disabled="busy"
      @click="confirming = true"
    >
      {{ t('actions.abandon') }}
    </button>
    <button
      v-if="can.move"
      type="button"
      :disabled="busy"
      @click="moving = true"
    >
      {{ t('actions.moveInTheQueue') }}
    </button>
    <form
      v-if="moving && can.move"
      class="run-actions__form"
      @submit.prevent="submitMove"
    >
      <label>
        {{ t('actions.position') }}
        <input
          v-model.number="position"
          type="number"
          min="1"
          required
        >
      </label>
      <button
        type="submit"
        :disabled="busy"
      >
        {{ t('actions.savePosition') }}
      </button>
    </form>
    <span
      v-if="confirming && can.abandon"
      class="run-actions__form"
    >
      {{ t('actions.confirmQuestion') }}
      <button
        type="button"
        :disabled="busy"
        @click="confirmAbandon"
      >
        {{ t('actions.confirmStop') }}
      </button>
      <button
        type="button"
        @click="confirming = false"
      >
        {{ t('actions.keep') }}
      </button>
    </span>
  </nav>
</template>

<style scoped>
.run-actions, .run-actions__form { display: flex; flex-wrap: wrap; align-items: center; gap: var(--space-3); }
button { min-height: var(--field-height); padding: 0 var(--space-4); border: 1px solid var(--color-border); border-radius: var(--radius-field); background: none; color: inherit; font: inherit; cursor: pointer; }
button:disabled { opacity: 0.5; cursor: not-allowed; }
input { min-height: var(--field-height); width: 6rem; padding: 0 var(--space-2); border: 1px solid var(--color-border); border-radius: var(--radius-field); background: var(--color-surface); color: inherit; font: inherit; }
</style>
