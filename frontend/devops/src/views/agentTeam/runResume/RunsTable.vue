<script setup lang="ts">
import { computed } from 'vue'

import DataTable from '@/components/shared/DataTable.vue'

import StateBadge from '../../../components/shared/StateBadge.vue'
import type { RunRow, RunState } from './runResumeTypes'
import { useRunResumeText } from './useRunResumeText'

const props = defineProps<{ runs: RunRow[]; selected: number | null }>()
const emit = defineEmits<{ (event: 'select', run: number): void }>()
const t = useRunResumeText()

const COLUMNS = ['run', 'ticket', 'state', 'cause', 'lastCheckpoint', 'elapsed', 'cost']
const TONES: Record<RunState, string> = {
  queued: 'neutral',
  active: 'success',
  interrupted: 'warning',
  finished: 'success',
  abandoned: 'neutral',
}
const DASH = '-'

const columns = computed(() => COLUMNS.map((key) => ({ key, label: t(`columns.${key}`) })))
const rows = computed(() =>
  props.runs.map((run) => {
    const waiting = run.state === 'queued'
    return {
      id: String(run.run),
      run: run.run,
      ticket: `#${run.ticket}`,
      state: run.state,
      cause: run.stop_cause ? t(`causes.${run.stop_cause}`) : DASH,
      lastCheckpoint: waiting ? DASH : t(`stages.${run.stage}`),
      elapsed: waiting ? DASH : t('values.minutes', { count: run.metrics.elapsed_min }),
      cost: waiting ? DASH : `${Number(run.metrics.cost.amount).toFixed(2)} ${run.metrics.cost.currency}`,
    }
  }),
)

function pick(event: MouseEvent): void {
  const row = (event.target as HTMLElement).closest('tbody tr')
  const index = row && row.parentElement ? Array.from(row.parentElement.children).indexOf(row) : -1
  const run = props.runs[index]
  if (run) emit('select', run.run)
}
</script>

<template>
  <div @click="pick">
    <DataTable
      :label="t('title')"
      :columns="columns"
      :rows="rows"
      row-key="id"
    >
      <template #cell-run="{ row }">
        <button
          type="button"
          class="runs-table__run"
          :aria-current="row.run === selected ? 'true' : undefined"
        >
          {{ row.run }}
        </button>
      </template>
      <template #cell-state="{ row }">
        <StateBadge
          :label="t(`badges.${row.state as RunState}`)"
          :tone="TONES[row.state as RunState]"
        />
      </template>
    </DataTable>
  </div>
</template>

<style scoped>
.runs-table__run { background: none; border: 0; padding: 0; color: var(--color-primary); font: inherit; font-weight: 600; text-decoration: underline; cursor: pointer; }
.runs-table__run[aria-current='true'] { color: inherit; }
</style>
