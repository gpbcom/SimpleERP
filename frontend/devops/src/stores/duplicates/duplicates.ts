import { defineStore } from 'pinia'
import { computed, ref } from 'vue'

import { createDuplicatesClient } from '../../api/duplicates/duplicatesClient'
import type { DuplicatesClient } from '../../api/duplicates/duplicatesClient'
import type { DuplicateCandidate } from '../../api/duplicates/duplicatesTypes'

/** The status of the Duplicates screen (S-F25-04). */
export type DuplicatesStatus = 'idle' | 'loading' | 'ready' | 'error'

/**
 * The store of the Duplicates screen (S-F25-04, UC-F25-04, BR-F25-03).
 *
 * It loads the candidate duplicates of a request, links the request to one of them as a voice or file, or files it as
 * a new ticket. A request that is linked is never filed. An error keeps the candidates already shown. A call made
 * while offline is refused and never queued.
 */
export const useDuplicatesStore = defineStore('duplicates', () => {
  let client: DuplicatesClient | null = null

  const status = ref<DuplicatesStatus>('idle')
  const request = ref<string | null>(null)
  const candidates = ref<DuplicateCandidate[]>([])
  const readOnly = ref(false)
  const error = ref<unknown>(null)
  const filedTicket = ref<string | null>(null)

  /** Whether the request is linked to one of the candidates. */
  const linkedTicket = computed(() => candidates.value.some((candidate) => candidate.linked))

  /** Whether the request has no candidate to show. */
  const isEmpty = computed(() => candidates.value.length === 0)

  /** Give the store the client to use, instead of the default one. */
  function init(given: DuplicatesClient): void {
    client = given
  }

  function useClient(): DuplicatesClient {
    client ??= createDuplicatesClient()
    return client
  }

  function refuseOffline(): void {
    if (typeof navigator !== 'undefined' && !navigator.onLine) {
      throw new Error('The request cannot be changed while offline.')
    }
  }

  /** Whether the link and file actions are enabled: online, writable and not linked. */
  function actionsEnabled(online: boolean): boolean {
    return online && !readOnly.value && !linkedTicket.value
  }

  /** Load the candidate duplicates of a request. */
  async function load(requestId: string): Promise<void> {
    status.value = 'loading'
    error.value = null
    request.value = requestId
    try {
      const answer = await useClient().fetchDuplicates(requestId)
      candidates.value = answer.candidates
      readOnly.value = answer.readOnly
      status.value = 'ready'
    } catch (caught) {
      error.value = caught
      status.value = 'error'
      throw caught
    }
  }

  /** Link the request to a ticket as a voice or file. The request is never filed afterwards. */
  async function link(ticket: string | number): Promise<void> {
    refuseOffline()
    if (request.value === null || readOnly.value || linkedTicket.value) {
      throw new Error('The request cannot be linked.')
    }
    error.value = null
    try {
      await useClient().linkDuplicate(request.value, String(ticket))
      candidates.value = candidates.value.map((candidate) =>
        String(candidate.ticket) === String(ticket) ? { ...candidate, linked: true } : candidate,
      )
      status.value = 'ready'
    } catch (caught) {
      error.value = caught
      status.value = 'error'
      throw caught
    }
  }

  /** File the request as a new ticket. It is refused once the request is linked. */
  async function file(): Promise<void> {
    refuseOffline()
    if (request.value === null || readOnly.value || linkedTicket.value) {
      throw new Error('The request cannot be filed.')
    }
    error.value = null
    try {
      const filed = await useClient().fileRequest(request.value)
      filedTicket.value = filed.ticket
      status.value = 'ready'
    } catch (caught) {
      error.value = caught
      status.value = 'error'
      throw caught
    }
  }

  return { status, request, candidates, readOnly, error, filedTicket, isEmpty, init, actionsEnabled, load, link, file }
})
