<script setup lang="ts">
import { onScopeDispose, ref } from 'vue'

const props = defineProps<{ label: string; value?: number; delayMs?: number }>()

const visible = ref(props.delayMs === undefined)
if (props.delayMs !== undefined) {
  const timer = setTimeout(() => {
    visible.value = true
  }, props.delayMs)
  onScopeDispose(() => clearTimeout(timer))
}
</script>

<template>
  <div
    v-if="visible"
    class="load-progress"
    role="progressbar"
    :aria-label="label"
    aria-valuemin="0"
    aria-valuemax="100"
    :aria-valuenow="value"
  >
    <div
      class="load-progress__bar"
      :class="{ 'load-progress__bar--indeterminate': value === undefined }"
      :style="value === undefined ? undefined : { width: `${value}%` }"
    />
  </div>
</template>

<style scoped>
.load-progress { height: 4px; overflow: hidden; border-radius: var(--radius-badge); background: var(--color-border); }
.load-progress__bar { height: 100%; background: var(--color-primary); }
.load-progress__bar--indeterminate { width: 40%; animation: slide 1.2s linear infinite; }
@keyframes slide { from { margin-left: -40%; } to { margin-left: 100%; } }
@media (prefers-reduced-motion: reduce) { .load-progress__bar--indeterminate { animation: none; width: 100%; } }
</style>
