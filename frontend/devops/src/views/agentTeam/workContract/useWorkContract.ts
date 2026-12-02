import { ApiProblemError } from '@simpleerp/api-client'
import { computed, ref, type ComputedRef, type Ref } from 'vue'

import { reviseContract, stopContractRun } from '@/api/agentTeam/agentTeamActions'
import { fetchContract } from '@/api/agentTeam/agentTeamClient'
import {
  useAgentTeamRefusals,
  useScreenState,
  type Loaded,
  type ScreenStateName,
} from '@/views/agentTeam/shared/useScreenState'

import { FINAL_STATES, type ContractContext, type ContractRecord } from './contractTypes'

const PROBLEM_URL = '/v1/agent-team/contracts/'

export interface WorkContractScreen {
  state: Ref<ScreenStateName>
  item: Ref<ContractRecord | null>
  context: Ref<ContractContext | null>
  reason: Ref<string>
  actionFailed: Ref<boolean>
  final: ComputedRef<boolean>
  reload: () => Promise<void>
  revise: (comment: string) => Promise<void>
  stop: () => Promise<void>
}

/** Read the Architect's reason of a refused read, which the API client does not keep (D122); empty when none. */
async function readReason(contractId: string): Promise<string> {
  try {
    const response = await fetch(`${window.location.origin}${PROBLEM_URL}${encodeURIComponent(contractId)}`)
    const body: unknown = await response.json()
    const values = (body as { values?: { reason?: unknown } }).values
    return typeof values?.reason === 'string' ? values.reason : ''
  } catch {
    return ''
  }
}

/** Load one work contract, name the state of its screen, and run its revise and stop actions. */
export function useWorkContract(contractId: string): WorkContractScreen {
  const refusals = useAgentTeamRefusals()
  const reason = ref('')
  const actionFailed = ref(false)
  let latest: ContractRecord | null = null

  async function load(): Promise<Loaded<ContractRecord, ContractContext>> {
    reason.value = ''
    try {
      const read = (await fetchContract(contractId)) as unknown as Loaded<ContractRecord, ContractContext>
      latest = read.item
      return read
    } catch (error) {
      reason.value = await readReason(contractId)
      throw error
    }
  }

  const screen = useScreenState<ContractRecord, ContractContext>(load, () =>
    FINAL_STATES.includes(latest?.state ?? 'draft'),
  )
  const final = computed(() => FINAL_STATES.includes(screen.item.value?.state ?? 'draft'))

  async function act(action: () => Promise<unknown>): Promise<void> {
    actionFailed.value = false
    try {
      await action()
    } catch (error) {
      if (error instanceof ApiProblemError) refusals.show({ code: error.code, status: error.status })
      else refusals.show({ code: 'SE-UNEXPECTED', status: 0 })
      actionFailed.value = true
      return
    }
    await screen.reload()
  }

  return {
    ...screen,
    reason,
    actionFailed,
    final,
    revise: (comment) => act(() => reviseContract(contractId, { comment })),
    stop: () => act(() => stopContractRun(contractId)),
  }
}
