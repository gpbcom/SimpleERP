<script setup lang="ts">
import type { RepairCycles } from './repairCyclesTypes'
import { useRepairCyclesText } from './useRepairCyclesText'

defineProps<{ item: RepairCycles }>()
const t = useRepairCyclesText()
</script>

<template>
  <header class="repairs-header">
    <h1>{{ t('title') }}</h1>
    <span>#{{ item.ticket.number }} {{ item.ticket.title }}</span>
    <span>{{ t('fields.cycleOf', { used: item.cycles_used, max: item.cycles_max }) }}</span>
    <span>{{ t('fields.blockers') }} {{ item.blockers.length }}</span>
  </header>
</template>

<style scoped>
.repairs-header { display: flex; flex-wrap: wrap; align-items: center; gap: var(--space-4); }
h1 { margin: 0; }
</style>
