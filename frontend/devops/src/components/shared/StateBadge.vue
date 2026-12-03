<script setup lang="ts">
import { computed } from 'vue'

const props = withDefaults(defineProps<{ label: string; tone?: string; state?: string }>(), {
  tone: undefined,
  state: undefined,
})
const STATE_TONES: Record<string, string> = {
  recorded: 'neutral',
  reproduced: 'success',
  ready: 'success',
  backlog: 'warning',
}
const resolvedTone = computed(
  () => props.tone ?? (props.state === undefined ? 'neutral' : (STATE_TONES[props.state] ?? 'neutral')),
)
</script>

<template>
  <span
    v-if="state !== undefined"
    :class="['state-badge', 'state-badge--compact', `state-badge--${resolvedTone}`]"
    data-testid="state-badge"
    :data-state="state"
  >{{ label }}</span>
  <span
    v-else
    :class="['state-badge', `state-badge--${resolvedTone}`]"
  >{{ label }}</span>
</template>

<style scoped>
.state-badge { display: inline-block; padding: 2px var(--space-2); border-radius: var(--radius-badge); border: 1px solid currentcolor; font-size: 0.8125rem; font-weight: 600; }
.state-badge--compact { display: inline-flex; align-items: center; gap: var(--space-1); padding: var(--space-1) var(--space-2); font-size: 0.75rem; }
.state-badge--neutral { color: var(--color-text-muted); }
.state-badge--success { color: var(--color-success); }
.state-badge--warning { color: var(--color-warning); }
.state-badge--error { color: var(--color-error); }
</style>
