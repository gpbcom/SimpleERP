import { defineStore } from 'pinia'

import { createTriagesClient, type TriagesClient } from '../../api/triages/triagesClient'
import type { Severity, Triage, TriageQuery, TriageState, TriageView } from '../../api/triages/triagesTypes'

/** The facets a filter chip can narrow the Triages list by (S-F25-L11). */
export type TriageFacet = 'ticket' | 'severity' | 'state'

/** The loading status of the list. */
export type TriageListStatus = 'idle' | 'loading' | 'ready' | 'error'

/** A ticket as a person or the service names it: the reference, or its number. */
export type TriageTicket = string | number

/** The inline change of one cell: a severity or a priority. */
export type TriageCellChange = { severity: Severity } | { priority: string | number }

/** The facet and the value of one filter chip. */
export interface TriageChip {
  facet: TriageFacet
  value: string
}

/** The counts of the KPI strip. */
export interface TriageKpi {
  count: number
  needsAttention: number
}

const PAGE_SIZE = 50
const FACETS: TriageFacet[] = ['ticket', 'severity', 'state']

/** The transitions a state allows (E-F25-11): the service stays the judge, this only offers them. */
const TRANSITIONS: Record<TriageState, TriageState[]> = {
  triaged: ['acknowledged'],
  acknowledged: ['resolved'],
  late: ['resolved'],
  resolved: [],
}

/**
 * The store of the Triages list (S-F25-L11): a saved view, filter chips, a sort, 50 rows a page read from the
 * service, a selection for the bulk Change state, and the inline edit of severity and priority (BR-F25-14).
 * It computes no target time and no Late state: it shows what the service returns.
 */
export const useTriageListStore = defineStore('triageList', {
  state: () => ({
    view: 'all' as TriageView,
    filters: [] as TriageChip[],
    sort: '' as string,
    order: 'asc' as 'asc' | 'desc',
    rows: [] as Triage[],
    total: 0,
    facets: {} as Record<string, Record<string, number>>,
    kpi: { count: 0, needsAttention: 0 } as TriageKpi,
    nextCursor: null as string | null,
    selection: new Set<TriageTicket>(),
    status: 'idle' as TriageListStatus,
    error: null as Error | null,
    readOnly: false,
    client: null as TriagesClient | null,
  }),
  getters: {
    /**
     * The transitions every ticket of a set allows, in the order of the first one.
     * A ticket the list does not hold, or a resolved one, allows none.
     */
    allowedTransitions:
      (state) =>
      (tickets: TriageTicket[]): TriageState[] => {
        let allowed: TriageState[] | null = null
        for (const ticket of tickets) {
          const row = state.rows.find((candidate) => String(candidate.ticket) === String(ticket))
          const next = row === undefined ? [] : TRANSITIONS[row.state]
          allowed = allowed === null ? [...next] : allowed.filter((target) => next.includes(target))
        }
        return allowed ?? []
      },
  },
  actions: {
    /** Give the store the client to use, instead of the default one. */
    init(client: TriagesClient): void {
      this.client = client
    },
    /** The client in use: the given one, or the default one. */
    useClient(): TriagesClient {
      if (this.client === null) {
        this.client = createTriagesClient()
      }
      return this.client
    },
    /** Build the query of the current view, chips, sort and order. */
    buildQuery(cursor?: string): TriageQuery {
      const query: TriageQuery = { view: this.view, limit: PAGE_SIZE }
      for (const facet of FACETS) {
        const values = this.filters.filter((chip) => chip.facet === facet).map((chip) => chip.value)
        if (values.length > 0) {
          query[facet] = values.join(',')
        }
      }
      if (this.sort !== '') {
        query.sort = this.sort
        query.order = this.order
      }
      if (cursor !== undefined) {
        query.cursor = cursor
      }
      return query
    },
    /** Read the first page and replace the rows. Rejects with the error, after the error status. */
    async load(): Promise<void> {
      this.status = 'loading'
      this.error = null
      try {
        const page = await this.useClient().listTriages(this.buildQuery())
        this.rows = page.items
        this.total = page.total
        this.facets = page.facets
        this.kpi = { count: page.total, needsAttention: page.lateCount }
        this.nextCursor = page.nextCursor
        this.readOnly = page.readOnly
        this.selection = new Set()
        this.status = 'ready'
      } catch (error) {
        this.error = error instanceof Error ? error : new Error(String(error))
        this.status = 'error'
        throw error
      }
    },
    /** Read the next page by its cursor and append its rows. Does nothing on the last page. */
    async loadMore(): Promise<void> {
      if (this.nextCursor === null) {
        return
      }
      try {
        const page = await this.useClient().listTriages(this.buildQuery(this.nextCursor))
        this.rows = [...this.rows, ...page.items]
        this.nextCursor = page.nextCursor
      } catch (error) {
        this.error = error instanceof Error ? error : new Error(String(error))
        this.status = 'error'
        throw error
      }
    },
    /** Pick a saved view. The caller loads again. */
    setView(view: TriageView): void {
      this.view = view
    },
    /** Add a chip of a facet, once. */
    addFilter(facet: TriageFacet, value: string): void {
      if (!this.filters.some((chip) => chip.facet === facet && chip.value === value)) {
        this.filters = [...this.filters, { facet, value }]
      }
    },
    /** Remove the chip of a facet and a value. */
    removeFilter(facet: TriageFacet, value: string): void {
      this.filters = this.filters.filter((chip) => chip.facet !== facet || chip.value !== value)
    },
    /** Forget every chip. */
    clearFilters(): void {
      this.filters = []
    },
    /** Sort by a column. The same column again flips the order. */
    setSort(sort: string, order?: 'asc' | 'desc'): void {
      if (order !== undefined) {
        this.order = order
      } else if (this.sort === sort) {
        this.order = this.order === 'asc' ? 'desc' : 'asc'
      } else {
        this.order = 'asc'
      }
      this.sort = sort
    },
    /** Select a ticket, or unselect it when it is already selected. */
    toggleSelection(ticket: TriageTicket): void {
      const next = new Set(this.selection)
      if (!next.delete(ticket)) {
        next.add(ticket)
      }
      this.selection = next
    },
    /** Replace the row of a ticket with the one the service answered. */
    replaceRow(row: Triage): void {
      this.rows = this.rows.map((candidate) => (String(candidate.ticket) === String(row.ticket) ? row : candidate))
    },
    /** Change the state of the selection. Refused when the transition is not allowed to every selected ticket. */
    async changeState(state: TriageState): Promise<void> {
      const tickets = Array.from(this.selection)
      if (this.readOnly || tickets.length === 0 || !this.allowedTransitions(tickets).includes(state)) {
        throw new Error(`The state ${state} is not allowed for the selection.`)
      }
      const client = this.useClient()
      for (const ticket of tickets) {
        this.replaceRow(await client.updateTriage(String(ticket), { state }))
      }
      this.selection = new Set()
    },
    /** Change the severity or the priority of a row. Refused offline, read only, or on a resolved row. */
    async updateCell(ticket: TriageTicket, change: TriageCellChange): Promise<void> {
      const row = this.rows.find((candidate) => String(candidate.ticket) === String(ticket))
      if (row === undefined || row.state === 'resolved' || this.readOnly) {
        throw new Error('The state of this triage locks it.')
      }
      if (!navigator.onLine) {
        throw new Error('A cell cannot be edited while offline.')
      }
      this.replaceRow(await this.useClient().updateTriage(String(ticket), change as { severity: string }))
    },
  },
})
