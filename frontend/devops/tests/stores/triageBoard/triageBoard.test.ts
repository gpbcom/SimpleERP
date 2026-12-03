// @vitest-environment jsdom
import { createPinia, setActivePinia } from 'pinia'
import { afterEach, beforeEach, describe, expect, it } from 'vitest'

import { createTriagesClient } from '../../../src/api/triages/triagesClient'
import { useTriageBoardStore } from '../../../src/stores/triageBoard/triageBoard'
import { startStandInDevops } from '../../api/shared/standInDevops'

type StandIn = Awaited<ReturnType<typeof startStandInDevops>>

const REJECTION = {
  status: 400,
  body: { code: 'SE-DEVOPS-0003', title: 'Bad request' },
  contentType: 'application/problem+json',
}

function aTriage(ticket: number, priority: number, overrides: Record<string, unknown> = {}): Record<string, unknown> {
  return {
    ticket: String(ticket),
    title: `Ticket ${ticket}`,
    severity: 'normal',
    priority,
    acknowledge_by: null,
    resolve_by: null,
    state: 'triaged',
    flagged: false,
    confirmed: false,
    ...overrides,
  }
}

function aPage(items: Array<Record<string, unknown>>): Record<string, unknown> {
  return {
    items,
    total: items.length,
    late_count: 2,
    critical_count: 1,
    facets: {},
    next_cursor: null,
    read_only: false,
  }
}

function setNavigatorOnline(value: boolean): void {
  Object.defineProperty(window.navigator, 'onLine', { configurable: true, value })
}

describe('useTriageBoardStore', () => {
  let server: StandIn | undefined

  async function aStoreAnswering(
    handlers: Parameters<typeof startStandInDevops>[0],
  ): Promise<ReturnType<typeof useTriageBoardStore>> {
    server = await startStandInDevops(handlers)
    const store = useTriageBoardStore()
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

  it('starts idle with no row', () => {
    const store = useTriageBoardStore()
    expect(store.status).toBe('idle')
    expect(store.rows).toEqual([])
  })

  it('asks the open view by priority, ascending, 50 at a time', async () => {
    const store = await aStoreAnswering({ 'GET /v1/triages': () => ({ status: 200, body: aPage([]) }) })
    await store.load()
    const query = server?.requests[0]?.query
    expect(query?.get('view')).toBe('open')
    expect(query?.get('sort')).toBe('priority')
    expect(query?.get('order')).toBe('asc')
    expect(query?.get('limit')).toBe('50')
  })

  it('shows the rows sorted by priority', async () => {
    const store = await aStoreAnswering({
      'GET /v1/triages': () => ({ status: 200, body: aPage([aTriage(3, 3), aTriage(1, 1), aTriage(2, 2)]) }),
    })
    await store.load()
    expect(store.status).toBe('ready')
    expect(store.rows.map((row) => row.ticket)).toEqual(['1', '2', '3'])
  })

  it('takes the late and critical counts from the answer', async () => {
    const store = await aStoreAnswering({ 'GET /v1/triages': () => ({ status: 200, body: aPage([aTriage(1, 1)]) }) })
    await store.load()
    expect(store.lateCount).toBe(2)
    expect(store.criticalCount).toBe(1)
  })

  it('replaces the row with the answer when a triage is confirmed', async () => {
    const store = await aStoreAnswering({
      'GET /v1/triages': () => ({ status: 200, body: aPage([aTriage(1, 1), aTriage(2, 2)]) }),
      'POST /v1/triages/1/confirm': () => ({
        status: 200,
        body: aTriage(1, 1, {
          confirmed: true,
          acknowledge_by: '2026-11-12T13:00:00Z',
          resolve_by: '2026-11-14T09:00:00Z',
        }),
      }),
    })
    await store.load()
    await store.confirm('1')
    const row = store.rows.find((candidate) => candidate.ticket === '1')
    expect(row?.confirmed).toBe(true)
    expect(row?.acknowledgeBy).toBe('2026-11-12T13:00:00Z')
    expect(row?.resolveBy).toBe('2026-11-14T09:00:00Z')
    expect(store.rows).toHaveLength(2)
  })

  it('announces a confirmed triage for the live region', async () => {
    const store = await aStoreAnswering({
      'GET /v1/triages': () => ({ status: 200, body: aPage([aTriage(1, 1)]) }),
      'POST /v1/triages/1/confirm': () => ({ status: 200, body: aTriage(1, 1, { confirmed: true }) }),
    })
    await store.load()
    await store.confirm('1')
    expect(store.lastAnnouncement).toBeTruthy()
  })

  it('sends the new severity and keeps the recomputed targets of the answer', async () => {
    const store = await aStoreAnswering({
      'GET /v1/triages': () => ({ status: 200, body: aPage([aTriage(1, 1)]) }),
      'PATCH /v1/triages/1': () => ({
        status: 200,
        body: aTriage(1, 1, {
          severity: 'critical',
          acknowledge_by: '2026-11-10T09:00:00Z',
          resolve_by: '2026-11-11T09:00:00Z',
        }),
      }),
    })
    await store.load()
    await store.changeSeverity('1', 'critical')
    expect(server?.requests.find((request) => request.method === 'PATCH')?.body).toEqual({ severity: 'critical' })
    const row = store.rows[0]
    expect(row?.severity).toBe('critical')
    expect(row?.acknowledgeBy).toBe('2026-11-10T09:00:00Z')
  })

  it('announces a severity change for the live region', async () => {
    const store = await aStoreAnswering({
      'GET /v1/triages': () => ({ status: 200, body: aPage([aTriage(1, 1)]) }),
      'PATCH /v1/triages/1': () => ({ status: 200, body: aTriage(1, 1, { severity: 'high' }) }),
    })
    await store.load()
    await store.changeSeverity('1', 'high')
    expect(store.lastAnnouncement).toBeTruthy()
  })

  it('goes to the error status when the load is rejected', async () => {
    const store = await aStoreAnswering({ 'GET /v1/triages': () => REJECTION })
    await store.load().catch(() => undefined)
    expect(store.status).toBe('error')
    expect(store.error).not.toBeNull()
  })

  it('keeps the rows shown when a confirmation is rejected', async () => {
    const store = await aStoreAnswering({
      'GET /v1/triages': () => ({ status: 200, body: aPage([aTriage(1, 1)]) }),
      'POST /v1/triages/1/confirm': () => REJECTION,
    })
    await store.load()
    await store.confirm('1').catch(() => undefined)
    expect(store.status).toBe('error')
    expect(store.rows[0]?.confirmed).toBe(false)
  })

  it('refuses to confirm while offline and sends no call', async () => {
    const store = await aStoreAnswering({
      'GET /v1/triages': () => ({ status: 200, body: aPage([aTriage(1, 1)]) }),
      'POST /v1/triages/1/confirm': () => ({ status: 200, body: aTriage(1, 1, { confirmed: true }) }),
    })
    await store.load()
    setNavigatorOnline(false)
    await store.confirm('1').catch(() => undefined)
    expect(server?.requests.filter((request) => request.method !== 'GET')).toHaveLength(0)
    expect(store.rows[0]?.confirmed).toBe(false)
  })

  it('refuses to change a severity while offline and sends no call', async () => {
    const store = await aStoreAnswering({
      'GET /v1/triages': () => ({ status: 200, body: aPage([aTriage(1, 1)]) }),
      'PATCH /v1/triages/1': () => ({ status: 200, body: aTriage(1, 1, { severity: 'high' }) }),
    })
    await store.load()
    setNavigatorOnline(false)
    await store.changeSeverity('1', 'high').catch(() => undefined)
    expect(server?.requests.filter((request) => request.method !== 'GET')).toHaveLength(0)
    expect(store.rows[0]?.severity).toBe('normal')
  })
})
