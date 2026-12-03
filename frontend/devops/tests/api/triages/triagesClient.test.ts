import { afterEach, describe, expect, it } from 'vitest'

import { createTriagesClient } from '../../../src/api/triages/triagesClient'
import { startStandInDevops, type StandInAnswer, type StandInDevops } from '../shared/standInDevops'

const TRIAGES = '/v1/triages'

const WIRE_ITEM = {
  ticket: 'T-7',
  title: 'Invoice total off',
  severity: 'critical',
  priority: 'p1',
  acknowledge_by: '2026-11-30T10:00:00Z',
  resolve_by: null,
  state: 'triaged',
  flagged: true,
  confirmed: false,
}

const WIRE_PAGE = {
  items: [WIRE_ITEM],
  total: 120,
  late_count: 4,
  critical_count: 2,
  facets: { severity: { critical: 2, minor: 118 } },
  next_cursor: 'c2',
  read_only: false,
}

function problem(status: number, code: string): StandInAnswer {
  return {
    status,
    contentType: 'application/problem+json',
    body: { type: 'about:blank', title: 'Refused', status, detail: 'Why.', code },
  }
}

describe('createTriagesClient', () => {
  let stand: StandInDevops | undefined

  afterEach(async () => {
    await stand?.close()
    stand = undefined
  })

  async function clientFor(handlers: Parameters<typeof startStandInDevops>[0]) {
    stand = await startStandInDevops(handlers)
    return createTriagesClient({ baseUrl: stand.url })
  }

  describe('listing the triages', () => {
    it('reads the triages with a GET on the triages path', async () => {
      const client = await clientFor({ [`GET ${TRIAGES}`]: () => ({ status: 200, body: WIRE_PAGE }) })
      await client.listTriages({})
      expect(stand?.requests[0]).toMatchObject({ method: 'GET', path: TRIAGES })
    })

    it('maps the page to camelCase', async () => {
      const client = await clientFor({ [`GET ${TRIAGES}`]: () => ({ status: 200, body: WIRE_PAGE }) })
      const page = await client.listTriages({})
      expect(page).toEqual({
        items: [
          {
            ticket: 'T-7',
            title: 'Invoice total off',
            severity: 'critical',
            priority: 'p1',
            acknowledgeBy: '2026-11-30T10:00:00Z',
            resolveBy: null,
            state: 'triaged',
            flagged: true,
            confirmed: false,
          },
        ],
        total: 120,
        lateCount: 4,
        criticalCount: 2,
        facets: { severity: { critical: 2, minor: 118 } },
        nextCursor: 'c2',
        readOnly: false,
      })
    })

    it('keeps a missing next cursor as null', async () => {
      const client = await clientFor({
        [`GET ${TRIAGES}`]: () => ({ status: 200, body: { ...WIRE_PAGE, next_cursor: null } }),
      })
      expect((await client.listTriages({})).nextCursor).toBeNull()
    })

    it('asks a page of 50 by default and sends no other parameter', async () => {
      const client = await clientFor({ [`GET ${TRIAGES}`]: () => ({ status: 200, body: WIRE_PAGE }) })
      await client.listTriages({})
      const query = stand?.requests[0].query
      expect(query?.get('limit')).toBe('50')
      expect([...(query?.keys() ?? [])]).toEqual(['limit'])
    })

    it('sends the parameters that are set', async () => {
      const client = await clientFor({ [`GET ${TRIAGES}`]: () => ({ status: 200, body: WIRE_PAGE }) })
      await client.listTriages({
        view: 'late',
        severity: 'critical',
        state: 'triaged',
        ticket: 'T-7',
        sort: 'severity',
        order: 'desc',
        cursor: 'c2',
        limit: 10,
      })
      const query = stand?.requests[0].query
      expect(Object.fromEntries(query ?? [])).toEqual({
        view: 'late',
        severity: 'critical',
        state: 'triaged',
        ticket: 'T-7',
        sort: 'severity',
        order: 'desc',
        cursor: 'c2',
        limit: '10',
      })
    })

    it('leaves out a parameter that is not set', async () => {
      const client = await clientFor({ [`GET ${TRIAGES}`]: () => ({ status: 200, body: WIRE_PAGE }) })
      await client.listTriages({ severity: 'minor' })
      const query = stand?.requests[0].query
      expect(query?.get('severity')).toBe('minor')
      expect(query?.has('cursor')).toBe(false)
      expect(query?.has('view')).toBe(false)
    })
  })

  describe('confirming a triage', () => {
    it('confirms a ticket with a POST on its confirm path', async () => {
      const client = await clientFor({
        [`POST ${TRIAGES}/T-7/confirm`]: () => ({ status: 200, body: { ...WIRE_ITEM, confirmed: true } }),
      })
      await client.confirmTriage('T-7')
      expect(stand?.requests[0]).toMatchObject({ method: 'POST', path: `${TRIAGES}/T-7/confirm` })
    })

    it('maps the confirmed triage to camelCase', async () => {
      const client = await clientFor({
        [`POST ${TRIAGES}/T-7/confirm`]: () => ({ status: 200, body: { ...WIRE_ITEM, confirmed: true } }),
      })
      expect(await client.confirmTriage('T-7')).toMatchObject({
        ticket: 'T-7',
        acknowledgeBy: '2026-11-30T10:00:00Z',
        resolveBy: null,
        confirmed: true,
      })
    })
  })

  describe('updating a triage', () => {
    it('updates a ticket with a PATCH on its path and the change as body', async () => {
      const client = await clientFor({
        [`PATCH ${TRIAGES}/T-7`]: () => ({ status: 200, body: { ...WIRE_ITEM, severity: 'minor' } }),
      })
      const item = await client.updateTriage('T-7', { severity: 'minor', priority: 'p3' })
      expect(item.severity).toBe('minor')
      expect(stand?.requests[0]).toMatchObject({
        method: 'PATCH',
        path: `${TRIAGES}/T-7`,
        body: { severity: 'minor', priority: 'p3' },
      })
    })

    it('sends only the fields of the change', async () => {
      const client = await clientFor({ [`PATCH ${TRIAGES}/T-7`]: () => ({ status: 200, body: WIRE_ITEM }) })
      await client.updateTriage('T-7', { state: 'closed' })
      expect(stand?.requests[0].body).toEqual({ state: 'closed' })
    })
  })

  describe('retrying', () => {
    it.each([500, 502, 503])('retries once a %i then answers', async (status) => {
      let calls = 0
      const client = await clientFor({
        [`GET ${TRIAGES}`]: () => (++calls === 1 ? problem(status, 'DEVOPS-TRIAGE-01') : { status: 200, body: WIRE_PAGE }),
      })
      expect((await client.listTriages({})).total).toBe(120)
      expect(stand?.requests).toHaveLength(2)
    })

    it('retries once a closed connection then answers', async () => {
      let calls = 0
      const client = await clientFor({
        [`GET ${TRIAGES}`]: () => (++calls === 1 ? { status: 0 } : { status: 200, body: WIRE_PAGE }),
      })
      await client.listTriages({})
      expect(stand?.requests).toHaveLength(2)
    })

    it('rejects with the problem after a single retry of a 5xx', async () => {
      const client = await clientFor({ [`GET ${TRIAGES}`]: () => problem(503, 'DEVOPS-TRIAGE-01') })
      await expect(client.listTriages({})).rejects.toMatchObject({
        name: 'ApiProblemError',
        code: 'DEVOPS-TRIAGE-01',
        status: 503,
      })
      expect(stand?.requests).toHaveLength(2)
    })

    it('rejects after a single retry of a closed connection', async () => {
      const client = await clientFor({ [`GET ${TRIAGES}`]: () => ({ status: 0 }) })
      await expect(client.listTriages({})).rejects.toBeInstanceOf(Error)
      expect(stand?.requests).toHaveLength(2)
    })

    it('retries a confirmation that failed with a 5xx', async () => {
      let calls = 0
      const client = await clientFor({
        [`POST ${TRIAGES}/T-7/confirm`]: () =>
          ++calls === 1 ? problem(500, 'DEVOPS-TRIAGE-01') : { status: 200, body: WIRE_ITEM },
      })
      await client.confirmTriage('T-7')
      expect(stand?.requests).toHaveLength(2)
    })

    it.each([400, 404, 409, 422])('never retries a %i and keeps its problem code', async (status) => {
      const client = await clientFor({ [`PATCH ${TRIAGES}/T-7`]: () => problem(status, 'DEVOPS-TRIAGE-02') })
      await expect(client.updateTriage('T-7', { severity: 'minor' })).rejects.toMatchObject({
        name: 'ApiProblemError',
        code: 'DEVOPS-TRIAGE-02',
        status,
      })
      expect(stand?.requests).toHaveLength(1)
    })

    it('rejects an answer that is not a problem as an unexpected response', async () => {
      const client = await clientFor({ [`GET ${TRIAGES}`]: () => ({ status: 404, body: { oops: true } }) })
      await expect(client.listTriages({})).rejects.toMatchObject({ name: 'ApiUnexpectedResponseError' })
      expect(stand?.requests).toHaveLength(1)
    })
  })
})
