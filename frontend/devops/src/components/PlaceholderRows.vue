<script setup lang="ts">
withDefaults(defineProps<{ count?: number }>(), { count: 5 })
</script>

<template>
  <div
    class="placeholder-rows"
    aria-hidden="true"
  >
    <div
      v-for="index in count"
      :key="index"
      class="placeholder-rows__row"
      data-testid="placeholder-row"
    />
  </div>
</template>

<style scoped>
.placeholder-rows { display: flex; flex-direction: column; gap: var(--space-2); }
.placeholder-rows__row { height: var(--row-height); border-radius: var(--radius-field); background: var(--color-surface-alt); animation: pulse 1.2s ease-in-out infinite; }
@keyframes pulse { 50% { opacity: 0.5; } }
@media (prefers-reduced-motion: reduce) { .placeholder-rows__row { animation: none; } }
</style>
