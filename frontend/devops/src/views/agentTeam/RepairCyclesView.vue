<script setup lang="ts">
import { ApiProblemError } from '@simpleerp/api-client'
import { computed, ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'

import { decideRepairs } from '@/api/agentTeam/agentTeamActions'
import { fetchRepairs, type ValuedProblemError } from '@/api/agentTeam/agentTeamClient'
import type { RepairDecision } from '@/api/agentTeam/agentTeamTypes'
import ErrorMessage from '@/components/ErrorMessage.vue'

import RepairBlockers from './repairCycles/RepairBlockers.vue'
import type { HandoffRefusal, RepairCycles } from './repairCycles/repairCyclesTypes'
import RepairsHeader from './repairCycles/RepairsHeader.vue'
import RepairsTable from './repairCycles/RepairsTable.vue'
import { useRepairCyclesText } from './repairCycles/useRepairCyclesText'
import DesktopOnlyNotice from './shared/DesktopOnlyNotice.vue'
import LoadingPlaceholder from './shared/LoadingPlaceholder.vue'
import OfflineNotice from './shared/OfflineNotice.vue'
import { useAgentTeamRefusals, useScreenState, useSharedText } from './shared/useScreenState'

const t = useRepairCyclesText()
const shared = useSharedText()
const route = useRoute()
const router = useRouter()
const refusals = useAgentTeamRefusals()
const runId = String(route.params.runId)
const busy = ref(false)
const decided = ref<string | null>(null)
const decisionFailed = ref(false)
const refusal = ref<HandoffRefusal | null>(null)

const DECISION_KEYS: Record<string, string> = {
  change_contract: 'actions.changeTheContract',
  ask_changes: 'actions.askForChangesByHand',
  take_over: 'actions.takeOver',
  decline: 'actions.declineTheRun',
}

const screen = useScreenState<RepairCycles, Record<string, unknown>>(
  async () => {
    refusals.clear()
    const detail = await fetchRepairs(runId)
    return { item: detail.item as unknown as RepairCycles | null, context: detail.context }
  },
  () => false,
)

const item = computed(() => screen.item.value)
const code = computed(() => refusals.refusals.at(-1)?.code)
const decision = computed(() => decided.value ?? item.value?.decision ?? null)
const readOnly = computed(() => decision.value !== null)
const decisionLabel = computed(() => (decision.value ? t(DECISION_KEYS[decision.value] ?? decision.value) : ''))

async function decide(choice: RepairDecision): Promise<void> {
  busy.value = true
  decisionFailed.value = false
  refusal.value = null
  try {
    await decideRepairs(runId, { decision: choice, comment: '' })
    decided.value = choice
    if (choice === 'change_contract') await router.push({ name: 'agentTeamContractApproval' })
  } catch (error) {
    decisionFailed.value = true
    if (error instanceof ApiProblemError) {
      refusals.show({ code: error.code, status: error.status })
      const values = (error as Partial<ValuedProblemError>).values ?? {}
      if (error.code === 'handoff_refused') {
        refusal.value = { test: String(values.test ?? ''), finding: String(values.finding ?? '') }
      }
    }
  } finally {
    busy.value = false
  }
}
</script>

<template>
  <OfflineNotice :reload="() => undefined">
    <DesktopOnlyNotice>
      <main class="repair-cycles">
        <template v-if="screen.state.value === 'loading'">
          <p class="repair-cycles__sr">
            {{ shared('loading') }}
          </p>
          <LoadingPlaceholder />
        </template>

        <ErrorMessage
          v-else-if="screen.state.value === 'error'"
          :title="t('states.errorTitle')"
          :why="t('states.errorWhy')"
          :reference="code"
          :reference-label="t('states.code')"
        />

        <template v-else-if="screen.state.value === 'empty'">
          <h1>{{ t('title') }}</h1>
          <p>{{ t('states.empty') }}</p>
          <p>{{ t('states.emptyWhy') }}</p>
        </template>

        <template v-else-if="item">
          <RepairsHeader :item="item" />
          <p
            v-if="readOnly"
            role="status"
          >
            {{ t('states.readOnly') }} {{ decisionLabel }}
          </p>
          <RepairsTable :repairs="item.repairs" />
          <ErrorMessage
            v-if="decisionFailed"
            :title="refusal ? t('states.handoffRefused') : t('states.decisionFailed')"
            :why="refusal ? t('states.handoffRefusedWhy', { test: refusal.test }) : undefined"
            :reference="code"
            :reference-label="t('states.code')"
          />
          <RepairBlockers
            :blockers="item.blockers"
            :can-decide="!readOnly"
            :busy="busy"
            @decide="decide"
          />
        </template>
      </main>
    </DesktopOnlyNotice>
  </OfflineNotice>
</template>

<style scoped>
.repair-cycles { display: flex; flex-direction: column; gap: var(--space-4); }
.repair-cycles__sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); }
</style>
