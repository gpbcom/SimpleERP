<script setup lang="ts">
export interface KpiItem {
  id: string
  label: string
  value: string | number
}

defineProps<{ label: string; items: KpiItem[]; busy?: boolean }>()
</script>

<template>
  <section
    class="kpi-strip"
    :aria-label="label"
    :aria-busy="busy ? 'true' : undefined"
  >
    <div
      v-for="item in items"
      :key="item.id"
      class="kpi-strip__item"
    >
      <span class="kpi-strip__value">{{ item.value }}</span>{{ ' ' }}<span class="kpi-strip__label">{{ item.label }}</span>{{ ' ' }}
    </div>
    <slot />
  </section>
</template>

<style scoped>
.kpi-strip { display: flex; flex-wrap: wrap; gap: var(--space-4); padding: var(--space-3) var(--space-4); background: var(--color-surface-alt); border: 1px solid var(--color-border); border-radius: var(--radius-panel); }
.kpi-strip__item { display: flex; align-items: baseline; gap: var(--space-2); }
.kpi-strip__value { font-size: 1.5rem; font-weight: 700; font-variant-numeric: tabular-nums; }
.kpi-strip__label { color: var(--color-text-muted); }
</style>
