import { computed, ref } from 'vue'

import { askDraftChanges, followDraft } from '@/api/agentTeam/agentTeamActions'
import { fetchDraft, type ValuedProblemError } from '@/api/agentTeam/agentTeamClient'
import { useCurrentRolesStore } from '@/stores/currentRoles/currentRoles'

import { useScreenState, type Loaded } from '../shared/useScreenState'
import type { DraftContext, DraftProblem, DraftPullRequest } from './draftPullRequestTypes'

/** Load the draft of a run, name the problem that refused it, and hold the two actions of the screen. */
export function useDraftPullRequest(runId: string) {
  const roles = useCurrentRolesStore()
  const ready = ref(false)
  const problem = ref<DraftProblem | null>(null)
  const followed = ref(false)
  const asking = ref(false)
  const comment = ref('')
  const busy = ref(false)
  const sent = ref(false)
  let current: DraftPullRequest | null = null

  async function load(): Promise<Loaded<DraftPullRequest, DraftContext>> {
    problem.value = null
    try {
      const detail = (await fetchDraft(runId)) as unknown as Loaded<DraftPullRequest, DraftContext>
      current = detail.item
      return detail
    } catch (error) {
      const valued = error as Partial<ValuedProblemError>
      problem.value = { code: valued.code ?? 'SE-UNEXPECTED', values: valued.values ?? {} }
      throw error
    }
  }

  const screen = useScreenState<DraftPullRequest, DraftContext>(
    load,
    () => current !== null && current.state !== 'draft',
  )
  void roles.load().finally(() => {
    ready.value = true
  })

  const isMaintainer = computed(() => roles.roles.includes('maintainer'))
  const canAct = computed(() => screen.item.value?.state === 'draft')

  async function follow(): Promise<void> {
    busy.value = true
    try {
      await followDraft(runId)
      followed.value = true
    } finally {
      busy.value = false
    }
  }

  async function submitChanges(): Promise<void> {
    const text = comment.value.trim()
    if (text === '') return
    busy.value = true
    try {
      await askDraftChanges(runId, { comment: text })
      sent.value = true
      asking.value = false
      comment.value = ''
    } finally {
      busy.value = false
    }
  }

  return { screen, ready, problem, isMaintainer, canAct, followed, asking, comment, busy, sent, follow, submitChanges }
}
