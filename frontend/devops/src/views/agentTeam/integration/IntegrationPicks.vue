<script setup lang="ts">
import { computed } from 'vue'

import type { IntegrationResource } from '@/api/agentTeam/agentTeamTypes'
import DataTable from '@/components/shared/DataTable.vue'

import CommitId from '../shared/CommitId.vue'
import StateBadge from '../../../components/shared/StateBadge.vue'
import { useIntegrationText } from './useIntegrationText'

const props = defineProps<{ picks: IntegrationResource['picks'] }>()
const t = useIntegrationText()

const COLUMNS = ['order', 'role', 'commit', 'message', 'result']
const RESULT_KEYS: Record<string, string> = {
  applied: 'applied',
  'conflict-aborted': 'conflictAborted',
  waiting: 'waiting',
}
const RESULT_TONES: Record<string, string> = { applied: 'success', 'conflict-aborted': 'error', waiting: 'neutral' }

const columns = computed(() => COLUMNS.map((key) => ({ key, label: t(`columns.${key}`) })))
const rows = computed(() => props.picks.map((pick) => ({ ...pick })))

function resultLabel(result: string): string {
  return t(`results.${RESULT_KEYS[result] ?? 'waiting'}`)
}
</script>

<template>
  <DataTable
    :label="t('picks')"
    :columns="columns"
    :rows="rows"
    row-key="order"
  >
    <template #cell-commit="{ row }">
      <CommitId :commit="String(row.commit)" />
    </template>
    <template #cell-result="{ row }">
      <StateBadge
        :label="resultLabel(String(row.result))"
        :tone="RESULT_TONES[String(row.result)] ?? 'neutral'"
      />
    </template>
  </DataTable>
</template>
