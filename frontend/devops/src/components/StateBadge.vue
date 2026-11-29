<script setup lang="ts">
withDefaults(defineProps<{ label: string; tone?: 'neutral' | 'success' | 'warning' | 'error' }>(), {
  tone: 'neutral',
})
</script>

<template>
  <span :class="['state-badge', `state-badge--${tone}`]">{{ label }}</span>
</template>

<style scoped>
.state-badge { display: inline-block; padding: 2px var(--space-2); border-radius: var(--radius-badge); border: 1px solid currentcolor; font-size: 0.8125rem; font-weight: 600; }
.state-badge--neutral { color: var(--color-text-muted); }
.state-badge--success { color: var(--color-success); }
.state-badge--warning { color: var(--color-warning); }
.state-badge--error { color: var(--color-error); }
</style>
