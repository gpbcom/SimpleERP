<script setup lang="ts">
import { inject, nextTick, onBeforeUnmount, onMounted, ref } from 'vue'

import type { FacetGroup } from '@/components/shared/FacetPanel.vue'
import { i18nKey } from '@/i18n/createDevopsI18n'

const props = defineProps<{ groups: FacetGroup[]; selected: Record<string, string[]>; busy: boolean }>()

const emit = defineEmits<{ (event: 'update:selected', value: Record<string, string[]>): void }>()

const i18n = inject(i18nKey)
if (!i18n) throw new Error('The i18n plugin is not installed.')
const { t } = i18n

const phone = ref(false)
const open = ref(false)
const button = ref<HTMLButtonElement | null>(null)
const closeButton = ref<HTMLButtonElement | null>(null)
let query: MediaQueryList | null = null

function onQuery(event: { matches: boolean }): void {
  phone.value = event.matches
  if (!event.matches) open.value = false
}

function isChecked(group: FacetGroup, value: string): boolean {
  return (props.selected[group.id] ?? []).includes(value)
}

function toggle(group: FacetGroup, value: string, checked: boolean): void {
  const current = new Set(props.selected[group.id] ?? [])
  if (checked) current.add(value)
  else current.delete(value)
  emit('update:selected', { ...props.selected, [group.id]: [...current] })
}

async function show(): Promise<void> {
  open.value = true
  await nextTick()
  closeButton.value?.focus()
}

async function close(): Promise<void> {
  open.value = false
  await nextTick()
  button.value?.focus()
}

function onKey(event: KeyboardEvent): void {
  if (event.key === 'Escape' && phone.value && open.value) void close()
}

onMounted(() => {
  document.addEventListener('keydown', onKey)
  if (typeof window.matchMedia !== 'function') return
  query = window.matchMedia('(max-width: 640px)')
  onQuery(query)
  query.addEventListener('change', onQuery)
})

onBeforeUnmount(() => {
  document.removeEventListener('keydown', onKey)
  query?.removeEventListener('change', onQuery)
})
</script>

<template>
  <div class="triage-facets">
    <button
      v-if="phone"
      ref="button"
      type="button"
      aria-haspopup="dialog"
      :aria-expanded="open"
      @click="show"
    >
      {{ t('triages.filters') }}
    </button>
    <component
      :is="phone ? 'div' : 'section'"
      v-if="!phone || open"
      class="triage-facets__panel"
      :class="{ 'triage-facets__panel--drawer': phone }"
      :role="phone ? 'dialog' : 'region'"
      :aria-modal="phone ? 'true' : undefined"
      :aria-label="phone ? t('triages.filters') : t('lists.facets')"
      :aria-busy="busy ? 'true' : undefined"
    >
      <button
        v-if="phone"
        ref="closeButton"
        type="button"
        class="triage-facets__close"
        @click="close"
      >
        {{ t('triages.closeFilters') }}
      </button>
      <fieldset
        v-for="group in groups"
        :key="group.id"
      >
        <legend>{{ group.label }}</legend>
        <label
          v-for="option in group.options"
          :key="option.value"
        >
          <input
            type="checkbox"
            :checked="isChecked(group, option.value)"
            @change="toggle(group, option.value, ($event.target as HTMLInputElement).checked)"
          >
          {{ option.label }} <span class="triage-facets__count">{{ option.count }}</span>
        </label>
      </fieldset>
    </component>
  </div>
</template>

<style scoped>
.triage-facets__panel { display: flex; flex-direction: column; gap: var(--space-4); }
.triage-facets__panel--drawer { position: fixed; inset: 0 0 0 auto; width: min(320px, 90vw); padding: var(--space-4); background: var(--color-surface); box-shadow: var(--elevation-2); z-index: 20; overflow-y: auto; }
fieldset { border: 0; margin: 0; padding: 0; display: flex; flex-direction: column; gap: var(--space-2); }
legend { font-weight: 600; margin-bottom: var(--space-2); }
label { display: flex; align-items: center; gap: var(--space-2); }
.triage-facets__count { margin-left: auto; font-variant-numeric: tabular-nums; color: var(--color-text-muted); }
.triage-facets__close { align-self: flex-end; }
</style>
