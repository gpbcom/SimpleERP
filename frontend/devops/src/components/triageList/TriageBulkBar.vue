<script setup lang="ts">
import { inject, nextTick, ref } from 'vue'

import type { TriageState } from '@/api/triages/triagesTypes'
import { i18nKey } from '@/i18n/createDevopsI18n'

defineProps<{ count: number; allowed: TriageState[] }>()

const emit = defineEmits<{
  (event: 'change-state', state: TriageState): void
  (event: 'clear'): void
}>()

const i18n = inject(i18nKey)
if (!i18n) throw new Error('The i18n plugin is not installed.')
const { t } = i18n

const menuOpen = ref(false)
const button = ref<HTMLButtonElement | null>(null)

function choose(state: TriageState): void {
  menuOpen.value = false
  emit('change-state', state)
}

async function closeMenu(): Promise<void> {
  menuOpen.value = false
  await nextTick()
  button.value?.focus()
}
</script>

<template>
  <section
    class="triage-bulk"
    :aria-label="t('lists.bulk')"
    @keydown.esc="closeMenu"
  >
    <span>{{ t('lists.selected', { count }) }}</span>
    <div class="triage-bulk__change">
      <button
        ref="button"
        type="button"
        aria-haspopup="menu"
        :aria-expanded="menuOpen"
        :disabled="allowed.length === 0"
        @click="menuOpen = !menuOpen"
      >
        {{ t('triages.bulk.changeState') }}
      </button>
      <div
        v-if="menuOpen"
        role="menu"
        class="triage-bulk__menu"
      >
        <button
          v-for="state in allowed"
          :key="state"
          type="button"
          role="menuitem"
          @click="choose(state)"
        >
          {{ t(`triage.state.${state}`) }}
        </button>
      </div>
    </div>
    <button
      type="button"
      @click="emit('clear')"
    >
      {{ t('lists.clearSelection') }}
    </button>
  </section>
</template>

<style scoped>
.triage-bulk { display: flex; align-items: center; gap: var(--space-3); padding: var(--space-2) var(--space-3); background: var(--color-surface-alt); border: 1px solid var(--color-border); border-radius: var(--radius-panel); }
.triage-bulk__change { position: relative; }
.triage-bulk__menu { position: absolute; z-index: 10; display: flex; flex-direction: column; min-width: 10rem; background: var(--color-surface); border: 1px solid var(--color-border); border-radius: var(--radius-panel); box-shadow: var(--elevation-2); }
</style>
