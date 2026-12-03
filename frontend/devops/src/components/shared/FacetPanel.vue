<script setup lang="ts">
import { computed, onBeforeUnmount, onMounted, ref } from 'vue'

export interface FacetOption {
  value: string
  label: string
  count: number
}

export interface FacetGroup {
  id: string
  label: string
  options: FacetOption[]
}

const props = defineProps<{
  label: string
  groups: FacetGroup[]
  selected: Record<string, string[]>
  busy?: boolean
}>()

const emit = defineEmits<{ (event: 'update:selected', value: Record<string, string[]>): void }>()

const phone = ref(false)
const open = ref(false)
const button = ref<HTMLButtonElement | null>(null)
let query: MediaQueryList | null = null

const visible = computed(() => !phone.value || open.value)

function onQuery(event: { matches: boolean }): void {
  phone.value = event.matches
  if (!event.matches) open.value = false
}

onMounted(() => {
  if (typeof window.matchMedia !== 'function') return
  query = window.matchMedia('(max-width: 640px)')
  onQuery(query)
  query.addEventListener('change', onQuery)
})

function onDocumentKey(event: KeyboardEvent): void {
  if (event.key === 'Escape' && phone.value && open.value) close()
}

onMounted(() => document.addEventListener('keydown', onDocumentKey))

onBeforeUnmount(() => {
  query?.removeEventListener('change', onQuery)
  document.removeEventListener('keydown', onDocumentKey)
})

function isChecked(group: FacetGroup, option: FacetOption): boolean {
  return (props.selected[group.id] ?? []).includes(option.value)
}

function toggle(group: FacetGroup, option: FacetOption, checked: boolean): void {
  const current = new Set(props.selected[group.id] ?? [])
  if (checked) current.add(option.value)
  else current.delete(option.value)
  emit('update:selected', { ...props.selected, [group.id]: [...current] })
}

function close(): void {
  open.value = false
  button.value?.focus()
}
</script>

<template>
  <button
    v-if="phone"
    ref="button"
    type="button"
    class="facet-button"
    aria-haspopup="dialog"
    :aria-expanded="open"
    @click="open = true"
  >
    {{ label }}
  </button>
  <component
    :is="phone ? 'div' : 'section'"
    v-show="visible"
    class="facet-panel"
    :class="{ 'facet-panel--drawer': phone }"
    :role="phone ? 'dialog' : 'region'"
    :aria-modal="phone ? 'true' : undefined"
    :aria-label="label"
    :aria-busy="busy ? 'true' : undefined"
  >
    <button
      v-if="phone"
      type="button"
      class="facet-close"
      @click="close"
    >
      ×<span class="facet-sr"> {{ label }}</span>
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
          :checked="isChecked(group, option)"
          @change="toggle(group, option, ($event.target as HTMLInputElement).checked)"
        >
        {{ option.label }} <span class="facet-count">{{ option.count }}</span>
      </label>
    </fieldset>
  </component>
</template>

<style scoped>
.facet-panel { display: flex; flex-direction: column; gap: var(--space-4); }
.facet-panel--drawer { position: fixed; inset: 0 0 0 auto; width: min(320px, 90vw); padding: var(--space-4); background: var(--color-surface); box-shadow: var(--elevation-2); z-index: 20; overflow-y: auto; }
fieldset { border: 0; margin: 0; padding: 0; display: flex; flex-direction: column; gap: var(--space-2); }
legend { font-weight: 600; margin-bottom: var(--space-2); }
label { display: flex; align-items: center; gap: var(--space-2); }
.facet-count { margin-left: auto; font-variant-numeric: tabular-nums; color: var(--color-text-muted); }
.facet-sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); }
.facet-close { align-self: flex-end; }
</style>
