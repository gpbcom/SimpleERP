// @vitest-environment jsdom
import { createPinia, setActivePinia } from 'pinia'
import { afterEach, beforeEach, describe, expect, it } from 'vitest'

import { createTriagesClient } from '../../../src/api/triages/triagesClient'
import { useTriageListStore } from '../../../src/stores/triageList/triageList'
import { startStandInDevops } from '../../api/shared/standInDevops'

type StandIn = Awaited<ReturnType<typeof startStandInDevops>>

function aTriage(ticket: number, state: string, overrides: Record<string, unknown> = {}): Record<string, unknown> {
  return {
    ticket: String(ticket),
    title: `Ticket ${ticket}`,
    severity: 'normal',
    priority: ticket,
    acknowledge_by: null,
    resolve_by: null,
    state,
    flagged: false,
    confirmed: true,
    ...overrides,
  }
}

function aPage(items: Array<Record<string, unknown>>, nextCursor: string | null = null): Record<string, unknown> {
  return {
    items,
    total: 120,
    late_count: 4,
    critical_count: 1,
    facets: { severity: { normal: items.length }, state: {}, ticket: {} },
    next_cursor: nextCursor,
    read_only: false,
  }
}

const MIXED = [
  aTriage(1, 'triaged'),
  aTriage(2, 'acknowledged'),
  aTriage(3, 'late'),
  aTriage(4, 'resolved'),
  aTriage(5, 'triaged'),
]

function setNavigatorOnline(value: boolean): void {
  Object.defineProperty(window.navigator, 'onLine', { configurable: true, value })
}

describe('useTriageListStore', () => {
  let server: StandIn | undefined

  async function aStoreAnswering(
    handlers: Parameters<typeof startStandInDevops>[0],
  ): Promise<ReturnType<typeof useTriageListStore>> {
    server = await startStandInDevops(handlers)
    const store = useTriageListStore()
    store.init(createTriagesClient({ baseUrl: server.url }))
    return store
  }

  beforeEach(() => {
    setActivePinia(createPinia())
    setNavigatorOnline(true)
  })

  afterEach(async () => {
    setNavigatorOnline(true)
    await server?.close()
    server = undefined
  })

  it('starts idle with no row and no selection', () => {
    const store = useTriageListStore()
    expect(store.status).toBe('idle')
    expect(store.rows).toEqual([])
    expect(Array.from(store.selection)).toHaveLength(0)
  })

  it('sends the view, the sort, the order and a limit of 50', async () => {
    const store = await aStoreAnswering({ 'GET /v1/triages': () => ({ status: 200, body: aPage(MIXED) }) })
    store.view = 'needs-attention'
    store.sort = 'severity'
    store.order = 'desc'
    await store.load()
    const query = server?.requests[0]?.query
    expect(query?.get('view')).toBe('needs-attention')
    expect(query?.get('sort')).toBe('severity')
    expect(query?.get('order')).toBe('desc')
    expect(query?.get('limit')).toBe('50')
    expect(store.status).toBe('ready')
  })

  it('sends a filter chip with the load', async () => {
    const store = await aStoreAnswering({ 'GET /v1/triages': () => ({ status: 200, body: aPage(MIXED) }) })
    store.addFilter('severity', 'critical')
    await store.load()
    expect(server?.requests[0]?.query.get('severity')).toBe('critical')
  })

  it('forgets every chip when the filters are cleared', async () => {
    const store = await aStoreAnswering({ 'GET /v1/triages': () => ({ status: 200, body: aPage(MIXED) }) })
    store.addFilter('severity', 'critical')
    store.clearFilters()
    await store.load()
    expect(server?.requests[0]?.query.get('severity')).toBeNull()
  })

  it('reads the count and the needs-attention KPI from the answer', async () => {
    const store = await aStoreAnswering({ 'GET /v1/triages': () => ({ status: 200, body: aPage(MIXED) }) })
    await store.load()
    expect(store.rows).toHaveLength(5)
    expect(store.kpi).toEqual({ count: 120, needsAttention: 4 })
  })

  it('loads the next page with the cursor and appends its rows', async () => {
    let call = 0
    const store = await aStoreAnswering({
      'GET /v1/triages': () => {
        call += 1
        return call === 1
          ? { status: 200, body: aPage([aTriage(1, 'triaged')], 'cursor-2') }
          : { status: 200, body: aPage([aTriage(2, 'triaged')]) }
      },
    })
    await store.load()
    await store.loadMore()
    expect(server?.requests[1]?.query.get('cursor')).toBe('cursor-2')
    expect(store.rows.map((row) => row.ticket)).toEqual(['1', '2'])
  })

  it('sends no second call when there is no next page', async () => {
    const store = await aStoreAnswering({ 'GET /v1/triages': () => ({ status: 200, body: aPage(MIXED) }) })
    await store.load()
    await store.loadMore()
    expect(server?.requests).toHaveLength(1)
  })

  it('selects a row and unselects it on the second toggle', async () => {
    const store = await aStoreAnswering({ 'GET /v1/triages': () => ({ status: 200, body: aPage(MIXED) }) })
    await store.load()
    store.toggleSelection(1)
    expect(Array.from(store.selection)).toEqual([1])
    store.toggleSelection(1)
    expect(Array.from(store.selection)).toEqual([])
  })

  it.each([
    [[1], ['acknowledged']],
    [[2], ['resolved']],
    [[3], ['resolved']],
    [[4], []],
    [[1, 5], ['acknowledged']],
    [[1, 2], []],
    [[2, 3], ['resolved']],
    [[3, 4], []],
  ])('allows for the tickets %j the transitions %j', async (tickets: number[], expected: string[]) => {
    const store = await aStoreAnswering({ 'GET /v1/triages': () => ({ status: 200, body: aPage(MIXED) }) })
    await store.load()
    expect(store.allowedTransitions(tickets)).toEqual(expected)
  })

  it('sends a new severity and replaces the row with the answer', async () => {
    const store = await aStoreAnswering({
      'GET /v1/triages': () => ({ status: 200, body: aPage(MIXED) }),
      'PATCH /v1/triages/1': () => ({ status: 200, body: aTriage(1, 'triaged', { severity: 'high' }) }),
    })
    await store.load()
    await store.updateCell('1', { severity: 'high' })
    expect(server?.requests.find((request) => request.method === 'PATCH')?.body).toEqual({ severity: 'high' })
    expect(store.rows.find((row) => row.ticket === '1')?.severity).toBe('high')
  })

  it('sends a new priority and replaces the row with the answer', async () => {
    const store = await aStoreAnswering({
      'GET /v1/triages': () => ({ status: 200, body: aPage(MIXED) }),
      'PATCH /v1/triages/2': () => ({ status: 200, body: aTriage(2, 'acknowledged', { priority: 9 }) }),
    })
    await store.load()
    await store.updateCell('2', { priority: 9 })
    expect(server?.requests.find((request) => request.method === 'PATCH')?.body).toEqual({ priority: 9 })
    expect(store.rows.find((row) => row.ticket === '2')?.priority).toBe(9)
  })

  it('refuses to edit a resolved row and sends no call', async () => {
    const store = await aStoreAnswering({
      'GET /v1/triages': () => ({ status: 200, body: aPage(MIXED) }),
      'PATCH /v1/triages/4': () => ({ status: 200, body: aTriage(4, 'resolved', { severity: 'low' }) }),
    })
    await store.load()
    await store.updateCell('4', { severity: 'low' }).catch(() => undefined)
    expect(server?.requests.filter((request) => request.method === 'PATCH')).toHaveLength(0)
    expect(store.rows.find((row) => row.ticket === '4')?.severity).toBe('normal')
  })

  it('goes to the error status when the load is rejected', async () => {
    const store = await aStoreAnswering({
      'GET /v1/triages': () => ({
        status: 400,
        body: { code: 'SE-DEVOPS-0005', title: 'Bad request' },
        contentType: 'application/problem+json',
      }),
    })
    await store.load().catch(() => undefined)
    expect(store.status).toBe('error')
    expect(store.error).not.toBeNull()
  })

  it('refuses to edit a cell while offline and sends no call', async () => {
    const store = await aStoreAnswering({
      'GET /v1/triages': () => ({ status: 200, body: aPage(MIXED) }),
      'PATCH /v1/triages/1': () => ({ status: 200, body: aTriage(1, 'triaged', { severity: 'high' }) }),
    })
    await store.load()
    setNavigatorOnline(false)
    await store.updateCell('1', { severity: 'high' }).catch(() => undefined)
    expect(server?.requests.filter((request) => request.method === 'PATCH')).toHaveLength(0)
    expect(store.rows.find((row) => row.ticket === '1')?.severity).toBe('normal')
  })
})
