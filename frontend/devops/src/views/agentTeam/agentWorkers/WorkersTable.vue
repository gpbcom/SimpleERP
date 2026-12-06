<script setup lang="ts">
import { computed } from 'vue'

import DataTable, { type DataTableColumn } from '@/components/shared/DataTable.vue'
import StateBadge from '@/components/shared/StateBadge.vue'

import { useWorkersText, type RoleState, type Worker, type WorkerState } from './types'

type Tone = 'neutral' | 'success' | 'warning' | 'error'

const props = defineProps<{ workers: Worker[]; canAct: boolean; busy: boolean }>()
defineEmits<{ (event: 'stop-worker', role: string): void }>()

const t = useWorkersText()
const EMPTY = '-'
const ROLE_BADGES: Record<RoleState, { key: string; tone: Tone }> = {
  Active: { key: 'active', tone: 'success' },
  Suspended: { key: 'suspended', tone: 'warning' },
  Retired: { key: 'retired', tone: 'neutral' },
}
const WORKER_STATES: Record<WorkerState, { key: string; tone: Tone }> = {
  'handed-over': { key: 'handedOver', tone: 'success' },
  working: { key: 'working', tone: 'neutral' },
  waiting: { key: 'waiting', tone: 'neutral' },
  stopped: { key: 'stopped', tone: 'error' },
}

const columns = computed<DataTableColumn[]>(() =>
  ['role', 'branch', 'task', 'tools', 'turns', 'cost', 'state'].map((key) => ({ key, label: t(`columns.${key}`) })),
)
const rows = computed(() => props.workers.map((worker) => ({ ...worker, name: worker.role.name })))

function asWorker(row: Record<string, unknown>): Worker {
  return row as unknown as Worker
}
function turnsOf(worker: Worker): string {
  return worker.turns === null ? EMPTY : `${worker.turns}/${worker.role.max_turns}`
}
function costOf(worker: Worker): string {
  return worker.cost === null ? EMPTY : `${worker.cost.amount} ${worker.cost.currency}`
}
</script>

<template>
  <DataTable
    :label="t('table')"
    :columns="columns"
    :rows="rows"
    row-key="name"
  >
    <template #cell-role="{ row }">
      <strong>{{ asWorker(row).role.name }}</strong>
      <StateBadge
        :label="t(`badges.${ROLE_BADGES[asWorker(row).role.state].key}`)"
        :tone="ROLE_BADGES[asWorker(row).role.state].tone"
      />
      <RouterLink :to="{ name: 'agentTeamAgentRoles' }">
        {{ t('actions.openTheRole') }}
      </RouterLink>
    </template>
    <template #cell-branch="{ row }">
      <template v-if="asWorker(row).branch">
        <code>{{ asWorker(row).branch }}</code>
        <br>
        <small>{{ asWorker(row).worktree }}</small>
      </template>
      <template v-else>
        {{ EMPTY }}
      </template>
    </template>
    <template #cell-task="{ row }">
      {{ asWorker(row).task ?? EMPTY }}
    </template>
    <template #cell-tools="{ row }">
      {{ asWorker(row).role.tools.join(', ') }}
    </template>
    <template #cell-turns="{ row }">
      {{ turnsOf(asWorker(row)) }}
    </template>
    <template #cell-cost="{ row }">
      {{ costOf(asWorker(row)) }}
    </template>
    <template #cell-state="{ row }">
      <StateBadge
        :label="t(`states.${WORKER_STATES[asWorker(row).worker_state].key}`)"
        :tone="WORKER_STATES[asWorker(row).worker_state].tone"
      />
      <button
        v-if="canAct && asWorker(row).worker_state === 'working'"
        type="button"
        :disabled="busy"
        @click="$emit('stop-worker', asWorker(row).role.name)"
      >
        {{ t('actions.stopThisWorker') }}
      </button>
    </template>
  </DataTable>
</template>
