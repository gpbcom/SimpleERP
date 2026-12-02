<script setup lang="ts">
import { computed } from 'vue'

import type { ApprovalContract } from './contractApprovalTypes'
import { useContractApprovalText } from './useContractApprovalText'

const props = defineProps<{ contract: ApprovalContract }>()
const t = useContractApprovalText()

/** The tasks in dependency order: one step per level, `T0 > T1 > T2, T3`. */
const order = computed(() => {
  const level = new Map<string, number>()
  const depth = (id: string, seen: string[]): number => {
    const known = level.get(id)
    if (known !== undefined) return known
    const task = props.contract.tasks.find((candidate) => candidate.id === id)
    if (!task || seen.includes(id)) return 0
    const value = task.depends_on.reduce((top, parent) => Math.max(top, depth(parent, [...seen, id]) + 1), 0)
    level.set(id, value)
    return value
  }
  const steps: string[][] = []
  for (const task of props.contract.tasks) {
    const index = depth(task.id, [])
    steps[index] = [...(steps[index] ?? []), task.id]
  }
  return steps
    .filter((step) => step !== undefined)
    .map((step) => step.join(', '))
    .join(' > ')
})
</script>

<template>
  <section
    class="approval-detail"
    :aria-label="t('detail.title', { ticket: String(contract.ticket) })"
  >
    <h2>{{ t('detail.title', { ticket: String(contract.ticket) }) }}</h2>
    <h3>{{ t('detail.criteria', { count: String(contract.acceptance_criteria.length) }) }}</h3>
    <ul>
      <li
        v-for="criterion in contract.acceptance_criteria"
        :key="criterion"
      >
        {{ criterion }}
      </li>
    </ul>
    <h3>{{ t('detail.order') }}</h3>
    <p>{{ order }}</p>
    <h3>{{ t('detail.checks') }}</h3>
    <ul class="approval-detail__chips">
      <li
        v-for="check in contract.required_checks"
        :key="check"
      >
        <code>{{ check }}</code>
      </li>
    </ul>
    <h3>{{ t('detail.evidence') }}</h3>
    <ul>
      <li
        v-for="item in contract.handoff_evidence"
        :key="item"
      >
        {{ item }}
      </li>
    </ul>
    <h3>{{ t('detail.changes', { version: String(Math.max(contract.version - 1, 1)) }) }}</h3>
    <p>{{ contract.changes_since_last_version }}</p>
  </section>
</template>

<style scoped>
.approval-detail { display: flex; flex-direction: column; gap: var(--space-2); padding: var(--space-4); border: 1px solid var(--color-border); border-radius: var(--radius-panel); }
h2, h3, p { margin: 0; }
h3 { font-size: 0.875rem; color: var(--color-text-muted); }
ul { margin: 0; }
.approval-detail__chips { display: flex; flex-wrap: wrap; gap: var(--space-2); padding: 0; list-style: none; }
.approval-detail__chips li { padding: 2px var(--space-3); border: 1px solid var(--color-border); border-radius: var(--radius-badge); }
</style>
