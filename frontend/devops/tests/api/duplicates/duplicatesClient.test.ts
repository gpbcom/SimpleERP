import { afterEach, describe, expect, it } from 'vitest'

import { createDuplicatesClient } from '../../../src/api/duplicates/duplicatesClient'
import { startStandInDevops, type StandInAnswer, type StandInDevops } from '../shared/standInDevops'

const DUPLICATES = '/v1/requests/R-1/duplicates'

const WIRE_PAGE = {
  request_id: 'R-1',
  title: 'The invoice total is wrong',
  read_only: true,
  candidates: [
    { ticket: 'T-7', title: 'Invoice total off', similarity: 0.92, state: 'open', linked: true, unsure: false },
    { ticket: 'T-9', title: 'Totals', similarity: 0.51, state: 'closed', linked: false, unsure: true },
  ],
}

function problem(status: number, code: string): StandInAnswer {
  return {
    status,
    contentType: 'application/problem+json',
    body: { type: 'about:blank', title: 'Refused', status, detail: 'Why.', code },
  }
}

describe('createDuplicatesClient', () => {
  let stand: StandInDevops | undefined

  afterEach(async () => {
    await stand?.close()
    stand = undefined
  })

  async function clientFor(handlers: Parameters<typeof startStandInDevops>[0]) {
    stand = await startStandInDevops(handlers)
    return createDuplicatesClient({ baseUrl: stand.url })
  }

  describe('reading the candidates', () => {
    it('reads the duplicates of a request with a GET on its path', async () => {
      const client = await clientFor({ [`GET ${DUPLICATES}`]: () => ({ status: 200, body: WIRE_PAGE }) })
      await client.fetchDuplicates('R-1')
      expect(stand?.requests).toHaveLength(1)
      expect(stand?.requests[0]).toMatchObject({ method: 'GET', path: DUPLICATES })
    })

    it('maps the page to camelCase', async () => {
      const client = await clientFor({ [`GET ${DUPLICATES}`]: () => ({ status: 200, body: WIRE_PAGE }) })
      const page = await client.fetchDuplicates('R-1')
      expect(page).toEqual({
        requestId: 'R-1',
        title: 'The invoice total is wrong',
        readOnly: true,
        candidates: [
          { ticket: 'T-7', title: 'Invoice total off', similarity: 0.92, state: 'open', linked: true, unsure: false },
          { ticket: 'T-9', title: 'Totals', similarity: 0.51, state: 'closed', linked: false, unsure: true },
        ],
      })
    })

    it('answers no candidates for a request with none', async () => {
      const client = await clientFor({
        [`GET ${DUPLICATES}`]: () => ({ status: 200, body: { ...WIRE_PAGE, candidates: [] } }),
      })
      expect((await client.fetchDuplicates('R-1')).candidates).toEqual([])
    })
  })

  describe('linking a duplicate', () => {
    it('links a ticket with a POST on its link path', async () => {
      const client = await clientFor({
        [`POST ${DUPLICATES}/T-7/link`]: () => ({ status: 200, body: { ticket: 'T-7' } }),
      })
      const answer = await client.linkDuplicate('R-1', 'T-7')
      expect(answer).toEqual({ ticket: 'T-7' })
      expect(stand?.requests[0]).toMatchObject({ method: 'POST', path: `${DUPLICATES}/T-7/link` })
    })
  })

  describe('filing the request as new', () => {
    it('files the request with a POST on its file path', async () => {
      const client = await clientFor({
        'POST /v1/requests/R-1/file': () => ({ status: 200, body: { ticket: 'T-12' } }),
      })
      const answer = await client.fileRequest('R-1')
      expect(answer).toEqual({ ticket: 'T-12' })
      expect(stand?.requests[0]).toMatchObject({ method: 'POST', path: '/v1/requests/R-1/file' })
    })
  })

  describe('retrying', () => {
    it.each([500, 502, 503])('retries once a %i then answers', async (status) => {
      let calls = 0
      const client = await clientFor({
        [`GET ${DUPLICATES}`]: () =>
          ++calls === 1 ? problem(status, 'DEVOPS-DUPLICATES-01') : { status: 200, body: WIRE_PAGE },
      })
      const page = await client.fetchDuplicates('R-1')
      expect(page.requestId).toBe('R-1')
      expect(stand?.requests).toHaveLength(2)
    })

    it('retries once a closed connection then answers', async () => {
      let calls = 0
      const client = await clientFor({
        [`GET ${DUPLICATES}`]: () => (++calls === 1 ? { status: 0 } : { status: 200, body: WIRE_PAGE }),
      })
      await client.fetchDuplicates('R-1')
      expect(stand?.requests).toHaveLength(2)
    })

    it('rejects with the problem after a single retry of a 5xx', async () => {
      const client = await clientFor({ [`GET ${DUPLICATES}`]: () => problem(503, 'DEVOPS-DUPLICATES-01') })
      await expect(client.fetchDuplicates('R-1')).rejects.toMatchObject({
        name: 'ApiProblemError',
        code: 'DEVOPS-DUPLICATES-01',
        status: 503,
      })
      expect(stand?.requests).toHaveLength(2)
    })

    it('rejects after a single retry of a closed connection', async () => {
      const client = await clientFor({ [`GET ${DUPLICATES}`]: () => ({ status: 0 }) })
      await expect(client.fetchDuplicates('R-1')).rejects.toBeInstanceOf(Error)
      expect(stand?.requests).toHaveLength(2)
    })

    it('retries a link that failed with a 5xx', async () => {
      let calls = 0
      const client = await clientFor({
        [`POST ${DUPLICATES}/T-7/link`]: () =>
          ++calls === 1 ? problem(500, 'DEVOPS-DUPLICATES-01') : { status: 200, body: { ticket: 'T-7' } },
      })
      expect(await client.linkDuplicate('R-1', 'T-7')).toEqual({ ticket: 'T-7' })
      expect(stand?.requests).toHaveLength(2)
    })

    it.each([400, 404, 409, 422])('never retries a %i and keeps its problem code', async (status) => {
      const client = await clientFor({ [`GET ${DUPLICATES}`]: () => problem(status, 'DEVOPS-REQUEST-01') })
      await expect(client.fetchDuplicates('R-1')).rejects.toMatchObject({
        name: 'ApiProblemError',
        code: 'DEVOPS-REQUEST-01',
        status,
      })
      expect(stand?.requests).toHaveLength(1)
    })

    it('rejects an answer that is not a problem as an unexpected response', async () => {
      const client = await clientFor({ [`GET ${DUPLICATES}`]: () => ({ status: 404, body: { oops: true } }) })
      await expect(client.fetchDuplicates('R-1')).rejects.toMatchObject({ name: 'ApiUnexpectedResponseError' })
      expect(stand?.requests).toHaveLength(1)
    })
  })
})
