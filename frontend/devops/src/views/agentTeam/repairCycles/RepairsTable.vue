<script setup lang="ts">
import { computed } from 'vue'

import DataTable from '@/components/shared/DataTable.vue'

import CommitId from '../shared/CommitId.vue'
import StateBadge from '../../../components/shared/StateBadge.vue'
import type { Repair } from './repairCyclesTypes'
import { useRepairCyclesText } from './useRepairCyclesText'

const props = defineProps<{ repairs: Repair[] }>()
const t = useRepairCyclesText()

const COLUMNS = ['cycle', 'finding', 'role', 'newCommit', 'result']

const columns = computed(() => COLUMNS.map((key) => ({ key, label: t(`columns.${key}`) })))
const rows = computed(() =>
  props.repairs.map((repair, index) => ({
    id: String(index),
    cycle: repair.cycle,
    finding: repair.finding,
    role: repair.role,
    newCommit: repair.new_commit,
    result: repair.result,
  })),
)

function resultLabel(result: unknown): string {
  return t(result === 'Fixed' ? 'results.fixed' : 'results.rejected')
}
</script>

<template>
  <DataTable
    :label="t('title')"
    :columns="columns"
    :rows="rows"
    row-key="id"
  >
    <template #cell-finding="{ row }">
      <span>{{ (row.finding as Repair['finding']).text }}</span>
      <code> {{ (row.finding as Repair['finding']).file }}:{{ (row.finding as Repair['finding']).line }}</code>
    </template>
    <template #cell-newCommit="{ row }">
      <CommitId :commit="String(row.newCommit)" />
    </template>
    <template #cell-result="{ row }">
      <StateBadge
        :label="resultLabel(row.result)"
        :tone="row.result === 'Fixed' ? 'success' : 'error'"
      />
    </template>
  </DataTable>
</template>
