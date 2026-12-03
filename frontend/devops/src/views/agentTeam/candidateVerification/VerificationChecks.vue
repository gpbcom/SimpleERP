<script setup lang="ts">
import { computed, ref } from 'vue'

import DataTable, { type DataTableColumn } from '@/components/shared/DataTable.vue'

import type { VerificationCheckRecord } from './candidateVerificationTypes'
import { useCandidateVerificationText } from './useCandidateVerificationText'

const props = defineProps<{ checks: VerificationCheckRecord[] }>()
const t = useCandidateVerificationText()
const output = ref<string | null>(null)
const unreadable = ref(false)

const columns = computed<DataTableColumn[]>(() => [
  { key: 'name', label: t('columns.check') },
  { key: 'command', label: t('columns.command') },
  { key: 'exit_code', label: t('columns.exitCode') },
  { key: 'evidenceLabel', label: t('columns.evidence') },
  { key: 'result', label: t('columns.result') },
  { key: 'open', label: t('columns.open') },
])
const rows = computed(() =>
  props.checks.map((check) => ({
    key: check.name,
    name: check.name,
    command: check.command,
    exit_code: check.exit_code === null ? t('noExitCode') : check.exit_code,
    evidenceLabel: check.evidence.label,
    evidenceUrl: check.evidence.url,
    result: check.result,
  })),
)

async function openEvidence(url: string): Promise<void> {
  unreadable.value = false
  output.value = null
  try {
    const response = await fetch(url)
    if (!response.ok) throw new Error('refused')
    output.value = await response.text()
  } catch {
    unreadable.value = true
  }
}
</script>

<template>
  <section class="verification-checks">
    <h2>{{ t('fields.requiredChecks') }}</h2>
    <DataTable
      :label="t('fields.requiredChecks')"
      :columns="columns"
      :rows="rows"
      row-key="key"
    >
      <template #cell-open="{ row }">
        <button
          type="button"
          @click="openEvidence(String(row.evidenceUrl))"
        >
          {{ t('actions.openEvidence') }}
        </button>
      </template>
    </DataTable>
    <pre
      v-if="output !== null"
      class="verification-checks__output"
    >{{ output }}</pre>
    <p
      v-if="unreadable"
      role="status"
    >
      {{ t('evidenceUnreadable') }}
    </p>
  </section>
</template>

<style scoped>
.verification-checks { display: flex; flex-direction: column; gap: var(--space-2); }
h2 { margin: 0; font-size: 1rem; }
.verification-checks__output { margin: 0; padding: var(--space-3); overflow-x: auto; border: 1px solid var(--color-border); border-radius: var(--radius-panel); background: var(--color-surface-alt); }
</style>
