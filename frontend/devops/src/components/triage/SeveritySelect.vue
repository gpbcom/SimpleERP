<script setup lang="ts">
import { inject } from 'vue'

import type { Severity } from '@/api/triages/triagesTypes'
import { i18nKey } from '@/i18n/createDevopsI18n'

const SEVERITIES: Severity[] = ['critical', 'high', 'normal', 'low']

defineProps<{ modelValue: Severity; label: string; disabled?: boolean }>()
const emit = defineEmits<{ (event: 'change', severity: Severity): void }>()

const i18n = inject(i18nKey)
const t = (key: string): string => (i18n ? i18n.t(key) : key)

function onChange(event: Event): void {
  emit('change', (event.target as HTMLSelectElement).value as Severity)
}
</script>

<template>
  <select
    class="severity-select"
    :aria-label="label"
    :value="modelValue"
    :disabled="disabled"
    @change="onChange"
  >
    <option
      v-for="severity in SEVERITIES"
      :key="severity"
      :value="severity"
    >
      {{ t(`triage.severity.${severity}`) }}
    </option>
  </select>
</template>

<style scoped>
.severity-select { padding: var(--space-1) var(--space-2); border: 1px solid var(--color-border-strong); border-radius: var(--radius-field); background: var(--color-surface); color: var(--color-text); font: inherit; }
.severity-select:disabled { color: var(--color-text-muted); background: var(--color-surface-alt); }
</style>
