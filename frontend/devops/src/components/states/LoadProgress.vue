<script setup lang="ts">
import { onScopeDispose, ref } from 'vue'

const props = withDefaults(defineProps<{ label: string; delayMs?: number }>(), { delayMs: 1000 })

const visible = ref(false)
const timer = setTimeout(() => {
  visible.value = true
}, props.delayMs)
onScopeDispose(() => clearTimeout(timer))
</script>

<template>
  <div
    v-if="visible"
    class="load-progress"
    role="progressbar"
    :aria-label="label"
    aria-valuemin="0"
    aria-valuemax="100"
  >
    <div class="load-progress__bar" />
  </div>
</template>

<style scoped>
.load-progress { height: 4px; overflow: hidden; border-radius: var(--radius-badge); background: var(--color-border); }
.load-progress__bar { width: 40%; height: 100%; background: var(--color-primary); animation: slide 1.2s linear infinite; }
@keyframes slide { from { margin-left: -40%; } to { margin-left: 100%; } }
@media (prefers-reduced-motion: reduce) { .load-progress__bar { animation: none; width: 100%; } }
</style>
