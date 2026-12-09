import { defineStore } from 'pinia'
import { ref } from 'vue'

import { createRequestVoteClient, type RequestVoteClient } from '../../api/requestVote/requestVoteClient'
import type { PublicRequestPage, RequestVotePage, RequestVoteQuery } from '../../api/requestVote/requestVoteTypes'
import { useConnection } from '../../composables/connection/useConnection'

/** The loading phase of a list of the store. */
export type RequestVotePhase = 'idle' | 'loading' | 'loaded' | 'empty' | 'error'

/**
 * The store of the public declined requests and the Votes list (UC-F25-24, BR-F25-17, S-F25-24, S-F25-L14).
 *
 * The public rows keep no company or person name. A vote or a withdrawal moves the count of its row by one, and a
 * refused second vote is kept in `error`. A page already read stays on error and offline, and a write made offline
 * is refused: it sends nothing and queues nothing.
 */
export const useRequestVoteStore = defineStore('requestVote', () => {
  let client: RequestVoteClient | null = null
  const connection = useConnection()

  const publicPhase = ref<RequestVotePhase>('idle')
  const publicPage = ref<PublicRequestPage | null>(null)
  const votesPhase = ref<RequestVotePhase>('idle')
  const votesPage = ref<RequestVotePage | null>(null)
  const error = ref<unknown>(null)

  /** Give the store the client to use, instead of the default one. */
  function useClient(given: RequestVoteClient): void {
    client = given
  }

  function currentClient(): RequestVoteClient {
    client ??= createRequestVoteClient()
    return client
  }

  /** Read the public declined requests. Rejects with the error, after the error phase. */
  async function loadPublic(): Promise<void> {
    publicPhase.value = 'loading'
    error.value = null
    try {
      const page = await currentClient().listPublic()
      publicPage.value = page
      publicPhase.value = page.items.length === 0 ? 'empty' : 'loaded'
    } catch (caught) {
      error.value = caught
      publicPhase.value = 'error'
      throw caught
    }
  }

  /** Read the votes of the company, for a view, filters and a cursor. Rejects with the error, after the error phase. */
  async function loadVotes(query: RequestVoteQuery = {}): Promise<void> {
    votesPhase.value = 'loading'
    error.value = null
    try {
      const page = await currentClient().listVotes(query)
      votesPage.value = page
      votesPhase.value = page.items.length === 0 ? 'empty' : 'loaded'
    } catch (caught) {
      error.value = caught
      votesPhase.value = 'error'
      throw caught
    }
  }

  function refuseOffline(): void {
    if (!connection.online.value) {
      const refusal = new Error('A vote cannot be changed while offline.')
      error.value = refusal
      throw refusal
    }
  }

  function moveCount(request: number, delta: number, voted: boolean): void {
    const page = publicPage.value
    if (page === null) {
      return
    }
    const single = page.items.length === 1
    page.items = page.items.map((row) => {
      const matches = typeof row.request === 'number' ? row.request === request : single
      return matches ? { ...row, votes: Math.max(0, row.votes + delta), voted } : row
    })
  }

  /** Vote on a declined request. A refused second vote is kept in `error`, with the count as it was. */
  async function vote(request: number): Promise<void> {
    refuseOffline()
    error.value = null
    try {
      await currentClient().vote(request)
    } catch (caught) {
      error.value = caught
      throw caught
    }
    moveCount(request, 1, true)
  }

  /** Withdraw the vote of the company. */
  async function withdraw(request: number): Promise<void> {
    refuseOffline()
    error.value = null
    try {
      await currentClient().withdraw(request)
    } catch (caught) {
      error.value = caught
      throw caught
    }
    moveCount(request, -1, false)
  }

  return { publicPhase, publicPage, votesPhase, votesPage, error, useClient, loadPublic, loadVotes, vote, withdraw }
})
