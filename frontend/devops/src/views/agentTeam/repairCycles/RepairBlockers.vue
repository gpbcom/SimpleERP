<script setup lang="ts">
import type { RepairDecision } from '@/api/agentTeam/agentTeamTypes'

import { useRepairCyclesText } from './useRepairCyclesText'

defineProps<{ blockers: string[]; canDecide: boolean; busy: boolean }>()
defineEmits<{ (event: 'decide', decision: RepairDecision): void }>()
const t = useRepairCyclesText()

const DECISIONS: Array<[RepairDecision, string]> = [
  ['change-contract', 'actions.changeTheContract'],
  ['ask-changes', 'actions.askForChangesByHand'],
  ['take-over', 'actions.takeOver'],
  ['decline', 'actions.declineTheRun'],
]
</script>

<template>
  <section
    v-if="blockers.length > 0"
    class="repair-blockers"
    :aria-label="t('fields.blockersForMaintainer')"
  >
    <h2>{{ t('fields.blockersForMaintainer') }}</h2>
    <ul>
      <li
        v-for="blocker in blockers"
        :key="blocker"
      >
        {{ blocker }}
      </li>
    </ul>
    <nav
      v-if="canDecide"
      class="repair-blockers__actions"
    >
      <button
        v-for="[decision, key] in DECISIONS"
        :key="decision"
        type="button"
        :disabled="busy"
        @click="$emit('decide', decision)"
      >
        {{ t(key) }}
      </button>
    </nav>
  </section>
</template>

<style scoped>
.repair-blockers { padding: var(--space-4); border: 1px solid var(--color-error); border-radius: var(--radius-panel); }
.repair-blockers__actions { display: flex; flex-wrap: wrap; gap: var(--space-3); }
button { min-height: var(--field-height); padding: 0 var(--space-4); border: 1px solid var(--color-border); border-radius: var(--radius-field); background: none; color: inherit; font: inherit; cursor: pointer; }
h2, ul { margin: 0 0 var(--space-2); }
</style>
