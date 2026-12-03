<script setup lang="ts">
withDefaults(defineProps<{ count?: number; rows?: number; columns?: number }>(), {
  count: 5,
  rows: 5,
  columns: undefined,
})
</script>

<template>
  <tbody
    v-if="columns !== undefined"
    aria-busy="true"
  >
    <tr
      v-for="row in rows"
      :key="row"
      class="placeholder-rows__line"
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
  <div
    v-else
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
.placeholder-rows__line { height: var(--row-height); }
.placeholder-rows__cell { display: block; height: var(--space-3); border-radius: var(--radius-field); background: var(--color-surface-alt); animation: pulse 1.2s ease-in-out infinite; }
@keyframes pulse { 50% { opacity: 0.5; } }
@media (prefers-reduced-motion: reduce) { .placeholder-rows__row, .placeholder-rows__cell { animation: none; } }
</style>
