import { ApiProblemError } from '@simpleerp/api-client'
import { computed, ref, type ComputedRef, type Ref } from 'vue'

import { approveContract, refuseContract, reviseContract } from '@/api/agentTeam/agentTeamActions'
import { fetchApprovals, type ValuedProblemError } from '@/api/agentTeam/agentTeamClient'
import { useScreenState, type ScreenStateName } from '@/views/agentTeam/shared/useScreenState'

import { LOCKED_STATES, type ApprovalContract, type Failure } from './contractApprovalTypes'
import { useContractApprovalText } from './useContractApprovalText'

export interface ContractApprovalScreen {
  state: Ref<ScreenStateName>
  contracts: ComputedRef<ApprovalContract[]>
  selected: ComputedRef<ApprovalContract | null>
  locked: ComputedRef<boolean>
  comment: Ref<string>
  failure: Ref<Failure | null>
  busy: Ref<boolean>
  reload: () => Promise<void>
  select: (id: string) => void
  approve: () => Promise<void>
  revise: () => Promise<void>
  refuse: () => Promise<void>
}

/** Load the contracts waiting for approval, select one, and run its approve, revise and refuse actions (UC-F25-30). */
export function useContractApproval(): ContractApprovalScreen {
  const t = useContractApprovalText()
  const comment = ref('')
  const failure = ref<Failure | null>(null)
  const busy = ref(false)
  const selectedId = ref<string | null>(null)

  const screen = useScreenState<ApprovalContract[], null>(
    async () => {
      const page = await fetchApprovals({})
      const items = page.items as unknown as ApprovalContract[]
      return { item: items.length > 0 ? items : null, context: null }
    },
    () => false,
  )

  const contracts = computed(() => screen.item.value ?? [])
  const selected = computed(
    () => contracts.value.find((contract) => contract.id === selectedId.value) ?? contracts.value[0] ?? null,
  )
  const locked = computed(() => selected.value === null || LOCKED_STATES.includes(selected.value.state))

  function select(id: string): void {
    selectedId.value = id
    failure.value = null
  }

  /** Name the refusal: the overlap left comes from the problem's values, else from the contract's own record (BR-F25-22). */
  function describe(error: unknown, contract: ApprovalContract): Failure {
    const title = t('states.notDone')
    if (!(error instanceof ApiProblemError)) return { title, why: t('states.notDoneWhy') }
    const values = (error as ValuedProblemError).values ?? {}
    const overlap = contract.gaps_and_overlaps.find((flag) => flag.kind === 'overlap')
    const file = values.file ?? overlap?.path
    const first = values.first_role ?? overlap?.roles?.[0]
    const second = values.second_role ?? overlap?.roles?.[1]
    if (file !== undefined && first !== undefined && second !== undefined) {
      return {
        title,
        why: t('states.overlapLeft', { file: String(file), first: String(first), second: String(second) }),
      }
    }
    return { title, why: t('states.notDoneWhy') }
  }

  async function act(contract: ApprovalContract, action: () => Promise<unknown>): Promise<void> {
    busy.value = true
    failure.value = null
    try {
      await action()
    } catch (error) {
      failure.value = describe(error, contract)
      busy.value = false
      return
    }
    comment.value = ''
    selectedId.value = null
    busy.value = false
    await screen.reload()
  }

  async function withComment(action: (contract: ApprovalContract, text: string) => Promise<unknown>): Promise<void> {
    const contract = selected.value
    if (!contract || locked.value) return
    const text = comment.value.trim()
    if (text === '') {
      failure.value = { title: t('states.commentRequired'), why: t('states.commentRequiredWhy') }
      return
    }
    await act(contract, () => action(contract, text))
  }

  async function approve(): Promise<void> {
    const contract = selected.value
    if (!contract || locked.value) return
    // The record's version is a number (E-F25-19) and the API takes it as such; the client types it as a string.
    await act(contract, () => approveContract(contract.id, { version: contract.version as unknown as string }))
  }

  return {
    state: screen.state,
    contracts,
    selected,
    locked,
    comment,
    failure,
    busy,
    reload: screen.reload,
    select,
    approve,
    revise: () => withComment((contract, text) => reviseContract(contract.id, { comment: text })),
    refuse: () => withComment((contract, text) => refuseContract(contract.id, { comment: text })),
  }
}
