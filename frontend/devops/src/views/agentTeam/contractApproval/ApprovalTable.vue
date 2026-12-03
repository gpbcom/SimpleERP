<script setup lang="ts">
import { computed } from 'vue'

import DataTable, { type DataTableColumn } from '@/components/shared/DataTable.vue'
import CommitId from '@/views/agentTeam/shared/CommitId.vue'

import type { ApprovalContract } from './contractApprovalTypes'
import { useContractApprovalText } from './useContractApprovalText'

const props = defineProps<{ contracts: ApprovalContract[]; selectedId: string | null }>()
const emit = defineEmits<{ (event: 'select', id: string): void }>()
const t = useContractApprovalText()

const columns = computed<DataTableColumn[]>(() =>
  ['ticket', 'title', 'version', 'start', 'roles', 'flags', 'costSoFar'].map((key) => ({
    key,
    label: t(`columns.${key}`),
  })),
)

const rows = computed(() => props.contracts.map((contract) => ({ ...contract })))

function roleCount(contract: ApprovalContract): number {
  return new Set(contract.tasks.map((task) => task.role)).size
}

function flags(contract: ApprovalContract): string {
  const overlaps = contract.gaps_and_overlaps.filter((flag) => flag.kind === 'overlap').length
  const gaps = contract.gaps_and_overlaps.length - overlaps
  const named = [
    ...(overlaps > 0 ? [t('flags.overlap', { count: String(overlaps) })] : []),
    ...(gaps > 0 ? [t('flags.gap', { count: String(gaps) })] : []),
  ]
  return named.length > 0 ? named.join(', ') : t('flags.none')
}

function cost(contract: ApprovalContract): string {
  return `${contract.cost_so_far.amount} ${contract.cost_so_far.currency}`
}

function of(row: Record<string, unknown>): ApprovalContract {
  return row as unknown as ApprovalContract
}
</script>

<template>
  <DataTable
    :label="t('title')"
    :columns="columns"
    :rows="rows"
    row-key="id"
  >
    <template #cell-ticket="{ row }">
      <RouterLink :to="{ name: 'agentTeamWorkContract', params: { contractId: of(row).id } }">
        {{ of(row).ticket }}
      </RouterLink>
    </template>
    <template #cell-title="{ row }">
      <button
        type="button"
        class="approval-table__pick"
        :aria-pressed="of(row).id === props.selectedId"
        @click="emit('select', of(row).id)"
      >
        {{ of(row).title }}
      </button>
    </template>
    <template #cell-start="{ row }">
      <CommitId :commit="of(row).starting_commit" />
    </template>
    <template #cell-roles="{ row }">
      {{ roleCount(of(row)) }}
    </template>
    <template #cell-flags="{ row }">
      {{ flags(of(row)) }}
    </template>
    <template #cell-costSoFar="{ row }">
      {{ cost(of(row)) }}
    </template>
  </DataTable>
</template>

<style scoped>
.approval-table__pick { background: none; border: 0; color: var(--color-primary); cursor: pointer; font: inherit; padding: 0; text-decoration: underline; }
.approval-table__pick[aria-pressed='true'] { font-weight: 700; }
</style>
