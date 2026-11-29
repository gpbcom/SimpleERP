<script setup lang="ts">
import { computed } from 'vue'

const props = defineProps<{
  id: string
  label: string
  help?: string
  error?: string
  required?: boolean
  requiredMark?: string
}>()

const helpId = computed(() => `${props.id}-help`)
const errorId = computed(() => `${props.id}-error`)
const describedby = computed(() => {
  const ids: string[] = []
  if (props.help) ids.push(helpId.value)
  if (props.error) ids.push(errorId.value)
  return ids.length > 0 ? ids.join(' ') : undefined
})
const invalid = computed(() => Boolean(props.error))
</script>

<template>
  <div
    class="form-field"
    :class="{ 'form-field--invalid': invalid }"
  >
    <label
      class="form-field__label"
      :for="id"
    >{{ label }}<span
      v-if="required && requiredMark"
      class="form-field__required"
    > {{ requiredMark }}</span></label>
    <slot
      :id="id"
      :describedby="describedby"
      :invalid="invalid"
    />
    <p
      v-if="help"
      :id="helpId"
      class="form-field__help"
    >
      {{ help }}
    </p>
    <p
      v-if="error"
      :id="errorId"
      class="form-field__error"
    >
      {{ error }}
    </p>
  </div>
</template>

<style scoped>
.form-field { display: flex; flex-direction: column; gap: var(--space-1); }
.form-field__label { font-weight: 600; color: var(--color-text); }
.form-field__required { color: var(--color-text-muted); font-weight: 400; }
.form-field__help { margin: 0; font-size: 0.875rem; color: var(--color-text-muted); }
.form-field__error { margin: 0; font-size: 0.875rem; color: var(--color-error); }
.form-field--invalid :slotted(input),
.form-field--invalid :slotted(textarea),
.form-field--invalid :slotted(select) { border-color: var(--color-error); }
</style>
