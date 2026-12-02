<script setup lang="ts">
import { useWorkersText, type WorkersItem } from './types'

defineProps<{ item: WorkersItem }>()

const t = useWorkersText()
</script>

<template>
  <p class="workers-budget">
    <span>{{ t('budget', { spent: item.run_budget.spent, total: item.run_budget.total, currency: item.run_budget.currency }) }}</span>
    <span>{{ t('time', { elapsed: item.time.elapsed_min, limit: item.time.limit_min }) }}</span>
  </p>
</template>

<style scoped>
.workers-budget { display: flex; gap: var(--space-4); margin: 0; }
</style>
