import { defineStore } from 'pinia'

import { createTriagesClient, type TriagesClient } from '../../api/triages/triagesClient'
import type { Severity, Triage } from '../../api/triages/triagesTypes'

/** Where the Triage board stands (S-F25-21). */
export type TriageBoardStatus = 'idle' | 'loading' | 'ready' | 'error'

/** The state of the Triage board store. */
export interface TriageBoardState {
  client: TriagesClient | null
  status: TriageBoardStatus
  rows: Triage[]
  lateCount: number
  criticalCount: number
  readOnly: boolean
  error: Error | null
  /** The text of the last status change, for the aria-live region. */
  lastAnnouncement: string
}

const PAGE_SIZE = 50

function byPriority(rows: Triage[]): Triage[] {
  return [...rows].sort((left, right) =>
    String(left.priority).localeCompare(String(right.priority), 'en', { numeric: true }),
  )
}

function isOnline(): boolean {
  return typeof navigator === 'undefined' ? true : navigator.onLine
}

function toError(error: unknown): Error {
  return error instanceof Error ? error : new Error(String(error))
}

/**
 * The Triage board (S-F25-21, UC-F25-21): the open tickets by priority with the Late and Critical counts, and the two
 * actions Confirm triage and Change severity. The store shows what the devops service answers: it never computes a
 * target time nor the Late state (BR-F25-14). An action is refused offline or when the board is read-only, and is
 * never queued.
 */
export const useTriageBoardStore = defineStore('triageBoard', {
  state: (): TriageBoardState => ({
    client: null,
    status: 'idle',
    rows: [],
    lateCount: 0,
    criticalCount: 0,
    readOnly: false,
    error: null,
    lastAnnouncement: '',
  }),
  actions: {
    /** Give the store the triages client to use instead of the default one. */
    init(client: TriagesClient): void {
      this.client = client
    },

    /** Resolve the client, creating the default one on first use. */
    resolveClient(): TriagesClient {
      if (this.client === null) {
        this.client = createTriagesClient()
      }
      return this.client
    },

    /** Refuse an action offline or on a read-only board, before any call is sent. */
    assertCanAct(): void {
      if (!isOnline()) {
        this.error = new Error('You are offline. Reconnect to change a triage.')
        throw this.error
      }
      if (this.readOnly) {
        this.error = new Error('The triage board is read-only.')
        throw this.error
      }
    },

    /** Replace the row of a ticket with the service's answer, keeping the others. */
    replaceRow(updated: Triage): void {
      this.rows = byPriority(this.rows.map((row) => (row.ticket === updated.ticket ? updated : row)))
    },

    /** Load the first page of the open triages, by priority (D408: 50 rows within one second). */
    async load(): Promise<void> {
      this.status = 'loading'
      this.error = null
      try {
        const page = await this.resolveClient().listTriages({
          view: 'open',
          sort: 'priority',
          order: 'asc',
          limit: PAGE_SIZE,
        })
        this.rows = byPriority(page.items)
        this.lateCount = page.lateCount
        this.criticalCount = page.criticalCount
        this.readOnly = page.readOnly
        this.status = 'ready'
      } catch (error) {
        this.error = toError(error)
        this.status = 'error'
        throw this.error
      }
    },

    /** Confirm the triage of a ticket (Confirm triage). */
    async confirm(ticket: string): Promise<void> {
      this.assertCanAct()
      try {
        const updated = await this.resolveClient().confirmTriage(ticket)
        this.replaceRow(updated)
        this.lastAnnouncement = `Triage of ticket ${updated.ticket} confirmed.`
      } catch (error) {
        this.error = toError(error)
        this.status = 'error'
        throw this.error
      }
    },

    /** Change the severity of a triage (Change severity). The service recomputes the targets. */
    async changeSeverity(ticket: string, severity: Severity): Promise<void> {
      this.assertCanAct()
      try {
        const updated = await this.resolveClient().updateTriage(ticket, { severity })
        this.replaceRow(updated)
        this.lastAnnouncement = `Severity of ticket ${updated.ticket} changed to ${updated.severity}.`
      } catch (error) {
        this.error = toError(error)
        this.status = 'error'
        throw this.error
      }
    },
  },
})
