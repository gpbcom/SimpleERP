<script setup lang="ts">
import { computed } from 'vue'

import DataTable, { type DataTableColumn } from '@/components/shared/DataTable.vue'
import CommitId from '@/views/agentTeam/shared/CommitId.vue'
import StateBadge from '@/components/shared/StateBadge.vue'

import { STATE_TONES, type ContractRecord } from './contractTypes'
import { useWorkContractText } from './useWorkContractText'

const props = defineProps<{ contract: ContractRecord }>()
const t = useWorkContractText()

const criteriaColumns = computed<DataTableColumn[]>(() => [
  { key: 'number', label: t('fields.number') },
  { key: 'text', label: t('fields.criterion') },
  { key: 'check', label: t('fields.check') },
])

const roleColumns = computed<DataTableColumn[]>(() => [
  { key: 'role', label: t('fields.role') },
  { key: 'paths', label: t('fields.filesOwned') },
  { key: 'tasks', label: t('fields.tasks') },
  { key: 'depends_on', label: t('fields.dependsOn') },
])

const gaps = computed(() => {
  const flagged = props.contract.gaps_and_overlaps.filter((flag) => flag.kind === 'gap').map((flag) => flag.criterion)
  return new Set([
    ...flagged,
    ...props.contract.acceptance_criteria.filter((criterion) => criterion.check === null).map((c) => c.number),
  ])
})

const overlaps = computed(() => props.contract.gaps_and_overlaps.filter((flag) => flag.kind === 'overlap'))

function list(values: string[]): string {
  return values.length > 0 ? values.join(', ') : t('fields.none')
}

function roleNames(roles: string[] | undefined): string {
  return (roles ?? []).join(` ${t('flags.and')} `)
}
</script>

<template>
  <div class="contract">
    <p class="contract__meta">
      <span>{{ t('fields.ticket') }} {{ contract.ticket.number }} {{ contract.ticket.title }}</span>
      <span>
        {{ t('fields.startingCommit') }}
        <CommitId :commit="contract.starting_commit" />
      </span>
      <span>{{ t('fields.version') }} {{ contract.version }}</span>
      <span>
        {{ t('fields.state') }}
        <StateBadge
          :label="t(`badges.${contract.state}`)"
          :tone="STATE_TONES[contract.state]"
        />
      </span>
    </p>

    <section>
      <h2>{{ t('fields.acceptanceCriteria') }}</h2>
      <DataTable
        :label="t('fields.acceptanceCriteria')"
        :columns="criteriaColumns"
        :rows="contract.acceptance_criteria"
        row-key="number"
      >
        <template #cell-text="{ row }">
          <span class="contract__wrap">{{ row.text }}</span>
        </template>
        <template #cell-check="{ row }">
          <span
            v-if="row.check"
            class="contract__wrap"
          >{{ row.check }}</span>
          <strong
            v-else-if="gaps.has(row.number as number)"
            class="contract__flag"
          >! {{ t('flags.gap') }}</strong>
        </template>
      </DataTable>
    </section>

    <section>
      <h2>{{ t('fields.sharedContracts') }}</h2>
      <ul>
        <li
          v-for="shared in contract.shared_contracts"
          :key="shared"
        >
          {{ shared }}
        </li>
      </ul>
    </section>

    <section>
      <h2>{{ t('fields.filesOwned') }}</h2>
      <DataTable
        :label="t('fields.filesOwned')"
        :columns="roleColumns"
        :rows="contract.file_ownership"
        row-key="role"
      >
        <template #cell-paths="{ row }">
          <span
            v-for="path in row.paths as string[]"
            :key="path"
            class="contract__path"
          >{{ path }}</span>
        </template>
        <template #cell-tasks="{ row }">
          {{ list(row.tasks as string[]) }}
        </template>
        <template #cell-depends_on="{ row }">
          {{ list(row.depends_on as string[]) }}
        </template>
      </DataTable>
      <p
        v-for="flag in overlaps"
        :key="flag.path"
        class="contract__overlap"
      >
        <strong class="contract__flag">! {{ t('flags.overlap') }}</strong>
        <code>{{ flag.path }}</code>
        {{ t('flags.ownedBy', { roles: roleNames(flag.roles) }) }}
      </p>
    </section>

    <section>
      <h2>{{ t('fields.requiredChecks') }}</h2>
      <ul class="contract__chips">
        <li
          v-for="check in contract.required_checks"
          :key="check"
        >
          <code>{{ check }}</code>
        </li>
      </ul>
    </section>

    <section>
      <h2>{{ t('fields.handoffEvidence') }}</h2>
      <ul>
        <li
          v-for="item in contract.handoff_evidence"
          :key="item"
        >
          {{ item }}
        </li>
      </ul>
    </section>
  </div>
</template>

<style scoped>
.contract { display: flex; flex-direction: column; gap: var(--space-5); }
.contract__meta { display: flex; flex-wrap: wrap; gap: var(--space-4); align-items: center; margin: 0; }
.contract__wrap { white-space: normal; }
.contract__path { display: block; font-family: monospace; }
.contract__flag { color: var(--color-warning); }
.contract__overlap { margin: var(--space-3) 0 0; padding: var(--space-3); border: 1px solid var(--color-warning); border-radius: var(--radius-field); }
.contract__chips { display: flex; flex-wrap: wrap; gap: var(--space-2); padding: 0; list-style: none; }
.contract__chips li { padding: 2px var(--space-3); border: 1px solid var(--color-border); border-radius: var(--radius-badge); }
h2 { margin: 0 0 var(--space-3); font-size: 1.25rem; }
</style>
