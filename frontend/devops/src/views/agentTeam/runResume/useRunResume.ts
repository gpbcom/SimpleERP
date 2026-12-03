import { ApiProblemError } from '@simpleerp/api-client'
import { computed, ref, type ComputedRef, type Ref } from 'vue'

import { abandonRun, moveRun, rerunRun, type Updated } from '@/api/agentTeam/agentTeamActions'
import { fetchCheckpoint, fetchRuns, type ValuedProblemError } from '@/api/agentTeam/agentTeamClient'
import { useCurrentRolesStore } from '@/stores/currentRoles/currentRoles'

import { useAgentTeamRefusals, useScreenState, type ScreenState } from '../shared/useScreenState'
import type { RunFailure, RunRow } from './runResumeTypes'

const LIVE = ['queued', 'active', 'interrupted']

export interface RunResume {
  screen: ScreenState<RunRow[], Record<string, unknown>>
  repository: Ref<string>
  runs: Ref<RunRow[]>
  selected: ComputedRef<RunRow | null>
  checkpoint: Ref<RunRow | null>
  checkpointFailure: Ref<RunFailure | null>
  actionFailure: Ref<RunFailure | null>
  busy: Ref<boolean>
  listCode: ComputedRef<string | undefined>
  counts: ComputedRef<Record<'active' | 'queued' | 'interrupted', number>>
  can: ComputedRef<Record<'rerun' | 'open' | 'abandon' | 'move', boolean>>
  select: (run: number) => Promise<void>
  openCheckpoint: () => Promise<void>
  rerun: () => Promise<void>
  abandon: () => Promise<void>
  move: (position: number) => Promise<void>
  changeRepository: (name: string) => Promise<void>
}

function failureOf(error: unknown): RunFailure {
  if (error instanceof ApiProblemError) {
    return { code: error.code, values: (error as Partial<ValuedProblemError>).values ?? {} }
  }
  return { code: 'SE-UNEXPECTED', values: {} }
}

/** Load the runs of a repository and the checkpoint of the selected one, and run the actions on it (S-F25-37). */
export function useRunResume(): RunResume {
  const refusals = useAgentTeamRefusals()
  const roles = useCurrentRolesStore()
  void roles.load()
  const repository = ref('SimpleERP')
  const runs = ref<RunRow[]>([])
  const selectedRun = ref<number | null>(null)
  const checkpoint = ref<RunRow | null>(null)
  const checkpointFailure = ref<RunFailure | null>(null)
  const actionFailure = ref<RunFailure | null>(null)
  const busy = ref(false)

  async function openRun(run: number): Promise<void> {
    selectedRun.value = run
    checkpoint.value = null
    checkpointFailure.value = null
    try {
      checkpoint.value = (await fetchCheckpoint(String(run))).item as unknown as RunRow
    } catch (error) {
      checkpointFailure.value = failureOf(error)
    }
  }

  const screen = useScreenState<RunRow[], Record<string, unknown>>(
    async () => {
      refusals.clear()
      const page = await fetchRuns({ repository: repository.value })
      runs.value = page.items as unknown as RunRow[]
      const first = runs.value[0]
      if (first) await openRun(first.run)
      return { item: runs.value.length > 0 ? runs.value : null, context: {} }
    },
    () => false,
  )

  const selected = computed(() => runs.value.find((row) => row.run === selectedRun.value) ?? null)
  const listCode = computed(() => refusals.refusals.at(-1)?.code)
  const counts = computed(() => ({
    active: runs.value.filter((row) => row.state === 'active').length,
    queued: runs.value.filter((row) => row.state === 'queued').length,
    interrupted: runs.value.filter((row) => row.state === 'interrupted').length,
  }))
  const can = computed(() => {
    const state = selected.value?.state
    const hosting = roles.roles.includes('hosting_engineer')
    const maintainer = roles.roles.includes('maintainer')
    const live = state !== undefined && LIVE.includes(state)
    return {
      rerun: hosting && state === 'interrupted' && checkpointFailure.value === null,
      open: (hosting || maintainer) && live,
      abandon: maintainer && live,
      move: hosting && (state === 'queued' || state === 'interrupted'),
    }
  })

  function apply(updated: Updated): void {
    const item = updated.item as unknown as RunRow
    runs.value = runs.value.map((row) => (row.run === item.run ? item : row))
    if (item.run === selectedRun.value) {
      checkpoint.value = item
      checkpointFailure.value = null
    }
  }

  async function perform(call: (run: string) => Promise<Updated>): Promise<void> {
    if (!selected.value) return
    busy.value = true
    actionFailure.value = null
    try {
      apply(await call(String(selected.value.run)))
    } catch (error) {
      actionFailure.value = failureOf(error)
    } finally {
      busy.value = false
    }
  }

  async function select(run: number): Promise<void> {
    actionFailure.value = null
    await openRun(run)
  }

  const openCheckpoint = async (): Promise<void> => {
    if (selectedRun.value !== null) await openRun(selectedRun.value)
  }
  const rerun = (): Promise<void> => perform((run) => rerunRun(run))
  const abandon = (): Promise<void> => perform((run) => abandonRun(run))
  const move = (position: number): Promise<void> => perform((run) => moveRun(run, { position }))

  async function changeRepository(name: string): Promise<void> {
    repository.value = name
    await screen.reload()
  }

  return {
    screen,
    repository,
    runs,
    selected,
    checkpoint,
    checkpointFailure,
    actionFailure,
    busy,
    listCode,
    counts,
    can,
    select,
    openCheckpoint,
    rerun,
    abandon,
    move,
    changeRepository,
  }
}
