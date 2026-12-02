<script setup lang="ts">
withDefaults(defineProps<{ rows?: number }>(), { rows: 5 })
</script>

<template>
  <div
    class="loading-placeholder"
    aria-busy="true"
  >
    <div class="loading-placeholder__heading" />
    <div
      v-for="index in rows"
      :key="index"
      class="loading-placeholder__row"
    />
  </div>
</template>

<style scoped>
.loading-placeholder { display: flex; flex-direction: column; gap: var(--space-2); }
.loading-placeholder__heading { height: 1.5rem; width: 40%; border-radius: var(--radius-field); background: var(--color-surface-alt); animation: pulse 1.2s ease-in-out infinite; }
.loading-placeholder__row { height: var(--row-height); border-radius: var(--radius-field); background: var(--color-surface-alt); animation: pulse 1.2s ease-in-out infinite; }
@keyframes pulse { 50% { opacity: 0.5; } }
@media (prefers-reduced-motion: reduce) { .loading-placeholder__heading, .loading-placeholder__row { animation: none; } }
</style>
