import { defineStore } from 'pinia'
import { ref } from 'vue'

import { createRequestStatusClient, type RequestStatusClient } from '../../api/requestStatus/requestStatusClient'
import type {
  RequestComment,
  RequestNotice,
  RequestStatusPage,
  RequestStatusQuery,
} from '../../api/requestStatus/requestStatusTypes'
import { useConnection } from '../../composables/connection/useConnection'

/** The phases of the Request status list (S-F25-L09, S-F25-14, S-F25-15). */
export type RequestStatusPhase = 'idle' | 'loading' | 'loaded' | 'empty' | 'error'

const PAGE_SIZE = 50

/**
 * The store of the request statuses: the first page of 50 with its view and filters, the notices, the comments and
 * their drafts (UC-F25-14), and the rating (UC-F25-15). Offline, the last page stays readable, writes are refused
 * and nothing is queued (D38).
 */
export const useRequestStatusStore = defineStore('requestStatus', () => {
  const phase = ref<RequestStatusPhase>('idle')
  const page = ref<RequestStatusPage | null>(null)
  const error = ref<unknown>(null)
  const notices = ref<RequestNotice[]>([])
  const comments = ref<Record<number, RequestComment[]>>({})
  const drafts = ref<Record<number, string>>({})
  const ratings = ref<Record<number, number>>({})
  const query = ref<RequestStatusQuery>({})
  let client: RequestStatusClient | null = null
  const connection = useConnection()

  function useClient(next: RequestStatusClient): void {
    client = next
  }

  function theClient(): RequestStatusClient {
    if (client === null) {
      client = createRequestStatusClient()
    }
    return client
  }

  function offline(action: string): Error {
    const refusal = new Error(`${action} is not possible while offline.`)
    error.value = refusal
    return refusal
  }

  /** Read the first page. Offline, keep the last page and read nothing. Rejects with the error. */
  async function load(next: RequestStatusQuery = {}): Promise<void> {
    if (!connection.online.value) {
      throw offline('Reading the statuses')
    }
    query.value = { ...next }
    phase.value = 'loading'
    error.value = null
    try {
      const read = await theClient().listStatuses({ limit: PAGE_SIZE, ...next })
      page.value = read
      phase.value = read.items.length === 0 ? 'empty' : 'loaded'
    } catch (failure) {
      error.value = failure
      phase.value = 'error'
      throw failure
    }
  }

  /** Read the next page by its cursor and append its items. Does nothing on the last page. */
  async function loadMore(): Promise<void> {
    const current = page.value
    if (current === null || current.nextCursor === null) {
      return
    }
    if (!connection.online.value) {
      throw offline('Reading the statuses')
    }
    try {
      const read = await theClient().listStatuses({ limit: PAGE_SIZE, ...query.value, cursor: current.nextCursor })
      page.value = { ...read, items: [...current.items, ...read.items] }
    } catch (failure) {
      error.value = failure
      throw failure
    }
  }

  /** Read the notices. */
  async function loadNotices(): Promise<void> {
    if (!connection.online.value) {
      throw offline('Reading the notices')
    }
    try {
      notices.value = (await theClient().listNotices()).items
    } catch (failure) {
      error.value = failure
      throw failure
    }
  }

  /** Read the comments of a request. */
  async function loadComments(request: number): Promise<void> {
    if (!connection.online.value) {
      throw offline('Reading the comments')
    }
    try {
      comments.value = { ...comments.value, [request]: await theClient().listComments(request) }
    } catch (failure) {
      error.value = failure
      throw failure
    }
  }

  /** Send the draft of a request. On success append the sent text and clear the draft, on error keep it. */
  async function sendComment(request: number): Promise<void> {
    const text = drafts.value[request] ?? ''
    if (!connection.online.value) {
      throw offline('Commenting')
    }
    try {
      const sent = await theClient().addComment(request, text)
      const comment: RequestComment = { request, text, createdAt: sent?.createdAt ?? new Date().toISOString() }
      comments.value = { ...comments.value, [request]: [...(comments.value[request] ?? []), comment] }
      drafts.value = { ...drafts.value, [request]: '' }
      error.value = null
    } catch (failure) {
      error.value = failure
      throw failure
    }
  }

  /** Save the rating of a shipped request. */
  async function rate(request: number, rating: number): Promise<void> {
    if (!connection.online.value) {
      throw offline('Rating')
    }
    try {
      const saved = await theClient().rate(request, rating)
      ratings.value = { ...ratings.value, [request]: saved?.rating ?? rating }
      error.value = null
    } catch (failure) {
      error.value = failure
      throw failure
    }
  }

  return {
    phase,
    page,
    error,
    notices,
    comments,
    drafts,
    ratings,
    useClient,
    load,
    loadMore,
    loadNotices,
    loadComments,
    sendComment,
    rate,
  }
})
