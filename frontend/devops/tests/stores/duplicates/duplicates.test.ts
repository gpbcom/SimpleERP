// @vitest-environment jsdom
import { createPinia, setActivePinia } from 'pinia'
import { afterEach, beforeEach, describe, expect, it } from 'vitest'

import { createDuplicatesClient } from '../../../src/api/duplicates/duplicatesClient'
import { useDuplicatesStore } from '../../../src/stores/duplicates/duplicates'
import { startStandInDevops } from '../../api/shared/standInDevops'

type StandIn = Awaited<ReturnType<typeof startStandInDevops>>

const ANSWER = {
  request_id: 'R-7',
  title: 'The invoice total is wrong',
  read_only: false,
  candidates: [
    {
      ticket: '313',
      title: 'Invoice total off by one cent',
      similarity: 0.93,
      state: 'active',
      linked: false,
      unsure: false,
    },
    { ticket: '314', title: 'Totals rounding', similarity: 0.61, state: 'active', linked: false, unsure: true },
  ],
}

const REJECTION = {
  status: 400,
  body: { code: 'SE-DEVOPS-0001', title: 'Bad request' },
  contentType: 'application/problem+json',
}

function setNavigatorOnline(value: boolean): void {
  Object.defineProperty(window.navigator, 'onLine', { configurable: true, value })
}

describe('useDuplicatesStore', () => {
  let server: StandIn | undefined

  async function aStoreAnswering(
    handlers: Parameters<typeof startStandInDevops>[0],
  ): Promise<ReturnType<typeof useDuplicatesStore>> {
    server = await startStandInDevops(handlers)
    const store = useDuplicatesStore()
    store.init(createDuplicatesClient({ baseUrl: server.url }))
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

  it('starts idle with nothing shown', () => {
    const store = useDuplicatesStore()
    expect(store.status).toBe('idle')
    expect(store.candidates).toEqual([])
    expect(store.error).toBeNull()
  })

  it('loads the candidates of a request and becomes ready', async () => {
    const store = await aStoreAnswering({
      'GET /v1/requests/R-7/duplicates': () => ({ status: 200, body: ANSWER }),
    })
    await store.load('R-7')
    expect(store.status).toBe('ready')
    expect(store.candidates.map((candidate) => candidate.ticket)).toEqual(['313', '314'])
    expect(store.readOnly).toBe(false)
  })

  it('is loading while the answer is awaited', async () => {
    const store = await aStoreAnswering({
      'GET /v1/requests/R-7/duplicates': () => ({ status: 200, body: ANSWER }),
    })
    const pending = store.load('R-7')
    expect(store.status).toBe('loading')
    await pending
  })

  it('is empty when the request has no candidate', async () => {
    const store = await aStoreAnswering({
      'GET /v1/requests/R-7/duplicates': () => ({ status: 200, body: { ...ANSWER, candidates: [] } }),
    })
    await store.load('R-7')
    expect(store.isEmpty).toBe(true)
  })

  it('is not empty when there are candidates', async () => {
    const store = await aStoreAnswering({
      'GET /v1/requests/R-7/duplicates': () => ({ status: 200, body: ANSWER }),
    })
    await store.load('R-7')
    expect(store.isEmpty).toBe(false)
  })

  it('keeps the read-only flag of the answer', async () => {
    const store = await aStoreAnswering({
      'GET /v1/requests/R-7/duplicates': () => ({ status: 200, body: { ...ANSWER, read_only: true } }),
    })
    await store.load('R-7')
    expect(store.readOnly).toBe(true)
  })

  it('links a candidate and marks it as linked', async () => {
    const store = await aStoreAnswering({
      'GET /v1/requests/R-7/duplicates': () => ({ status: 200, body: ANSWER }),
      'POST /v1/requests/R-7/duplicates/313/link': () => ({ status: 200, body: { ticket: '313' } }),
    })
    await store.load('R-7')
    await store.link('313')
    expect(store.candidates.find((candidate) => candidate.ticket === '313')?.linked).toBe(true)
    expect(server?.requests.some((request) => request.method === 'POST' && request.path.endsWith('/313/link'))).toBe(
      true,
    )
  })

  it('never files the request after a link', async () => {
    const store = await aStoreAnswering({
      'GET /v1/requests/R-7/duplicates': () => ({ status: 200, body: ANSWER }),
      'POST /v1/requests/R-7/duplicates/313/link': () => ({ status: 200, body: { ticket: '313' } }),
      'POST /v1/requests/R-7/file': () => ({ status: 200, body: { ticket: '999' } }),
    })
    await store.load('R-7')
    await store.link('313')
    await store.file().catch(() => undefined)
    expect(server?.requests.some((request) => request.path === '/v1/requests/R-7/file')).toBe(false)
    expect(store.filedTicket).toBeNull()
  })

  it('files the request and keeps the new ticket', async () => {
    const store = await aStoreAnswering({
      'GET /v1/requests/R-7/duplicates': () => ({ status: 200, body: ANSWER }),
      'POST /v1/requests/R-7/file': () => ({ status: 200, body: { ticket: '999' } }),
    })
    await store.load('R-7')
    await store.file()
    expect(store.filedTicket).toBe('999')
  })

  it('goes to the error status when the load is rejected', async () => {
    const store = await aStoreAnswering({ 'GET /v1/requests/R-7/duplicates': () => REJECTION })
    await store.load('R-7').catch(() => undefined)
    expect(store.status).toBe('error')
    expect(store.error).not.toBeNull()
  })

  it('keeps the candidates already shown when a link is rejected', async () => {
    const store = await aStoreAnswering({
      'GET /v1/requests/R-7/duplicates': () => ({ status: 200, body: ANSWER }),
      'POST /v1/requests/R-7/duplicates/313/link': () => REJECTION,
    })
    await store.load('R-7')
    await store.link('313').catch(() => undefined)
    expect(store.status).toBe('error')
    expect(store.candidates).toHaveLength(2)
    expect(store.candidates[0]?.linked).toBe(false)
  })

  it('enables the actions when online, writable and not linked', async () => {
    const store = await aStoreAnswering({
      'GET /v1/requests/R-7/duplicates': () => ({ status: 200, body: ANSWER }),
    })
    await store.load('R-7')
    expect(store.actionsEnabled(true)).toBe(true)
  })

  it('disables the actions when offline', async () => {
    const store = await aStoreAnswering({
      'GET /v1/requests/R-7/duplicates': () => ({ status: 200, body: ANSWER }),
    })
    await store.load('R-7')
    expect(store.actionsEnabled(false)).toBe(false)
  })

  it('disables the actions when read-only', async () => {
    const store = await aStoreAnswering({
      'GET /v1/requests/R-7/duplicates': () => ({ status: 200, body: { ...ANSWER, read_only: true } }),
    })
    await store.load('R-7')
    expect(store.actionsEnabled(true)).toBe(false)
  })

  it('disables the actions once a candidate is linked', async () => {
    const store = await aStoreAnswering({
      'GET /v1/requests/R-7/duplicates': () => ({ status: 200, body: ANSWER }),
      'POST /v1/requests/R-7/duplicates/313/link': () => ({ status: 200, body: { ticket: '313' } }),
    })
    await store.load('R-7')
    await store.link('313')
    expect(store.actionsEnabled(true)).toBe(false)
  })

  it('refuses to link while offline and sends no call', async () => {
    const store = await aStoreAnswering({
      'GET /v1/requests/R-7/duplicates': () => ({ status: 200, body: ANSWER }),
      'POST /v1/requests/R-7/duplicates/313/link': () => ({ status: 200, body: { ticket: '313' } }),
    })
    await store.load('R-7')
    setNavigatorOnline(false)
    await store.link('313').catch(() => undefined)
    expect(server?.requests.filter((request) => request.method === 'POST')).toHaveLength(0)
    expect(store.candidates[0]?.linked).toBe(false)
  })

  it('refuses to file while offline and sends no call', async () => {
    const store = await aStoreAnswering({
      'GET /v1/requests/R-7/duplicates': () => ({ status: 200, body: ANSWER }),
      'POST /v1/requests/R-7/file': () => ({ status: 200, body: { ticket: '999' } }),
    })
    await store.load('R-7')
    setNavigatorOnline(false)
    await store.file().catch(() => undefined)
    expect(server?.requests.filter((request) => request.method === 'POST')).toHaveLength(0)
    expect(store.filedTicket).toBeNull()
  })
})
