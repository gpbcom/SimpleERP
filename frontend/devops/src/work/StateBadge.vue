<script setup lang="ts">
import { computed } from 'vue'

const props = defineProps<{ state: string; label: string }>()
const TONES: Record<string, string> = { recorded: 'neutral', reproduced: 'success', ready: 'success', backlog: 'warning' }
const tone = computed(() => TONES[props.state] ?? 'neutral')
</script>

<template>
  <span
    :class="['work-badge', `work-badge--${tone}`]"
    data-testid="state-badge"
    :data-state="props.state"
  >{{ props.label }}</span>
</template>

<style scoped>
.work-badge { display: inline-flex; align-items: center; gap: var(--space-1); padding: var(--space-1) var(--space-2); border-radius: var(--radius-badge); border: 1px solid currentcolor; font-size: 0.75rem; font-weight: 600; }
.work-badge--neutral { color: var(--color-text-muted); }
.work-badge--success { color: var(--color-success); }
.work-badge--warning { color: var(--color-warning); }
</style>
