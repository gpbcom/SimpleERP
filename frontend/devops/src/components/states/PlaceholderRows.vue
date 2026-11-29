<script setup lang="ts">
withDefaults(defineProps<{ rows?: number; columns: number }>(), { rows: 5 })
</script>

<template>
  <tbody aria-busy="true">
    <tr
      v-for="row in rows"
      :key="row"
      class="placeholder-rows__row"
      aria-hidden="true"
    >
      <td
        v-for="column in columns"
        :key="column"
      >
        <span class="placeholder-rows__cell" />
      </td>
    </tr>
  </tbody>
</template>

<style scoped>
.placeholder-rows__row { height: var(--row-height); }
.placeholder-rows__cell { display: block; height: var(--space-3); border-radius: var(--radius-field); background: var(--color-surface-alt); animation: pulse 1.2s ease-in-out infinite; }
@keyframes pulse { 50% { opacity: 0.5; } }
@media (prefers-reduced-motion: reduce) { .placeholder-rows__cell { animation: none; } }
</style>
