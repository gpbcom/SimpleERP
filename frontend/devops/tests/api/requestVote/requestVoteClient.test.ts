import { afterEach, beforeEach, describe, expect, it } from 'vitest'

import { createRequestVoteClient } from '../../../src/api/requestVote/requestVoteClient'
import { DECLINED_REQUEST, startStandInRequests, type StandInRequests } from '../shared/standInRequests'

const VOTES = '/v1/request-votes'

describe('createRequestVoteClient', () => {
  let stand: StandInRequests

  beforeEach(async () => {
    stand = await startStandInRequests()
  })

  afterEach(async () => {
    await stand.close()
  })

  function aClient(): ReturnType<typeof createRequestVoteClient> {
    return createRequestVoteClient({ baseUrl: stand.url })
  }

  describe('listing the public requests', () => {
    it('reads the public path with the cursor', async () => {
      await aClient().listPublic('p2')
      expect(stand.calls[0]).toMatchObject({ method: 'GET', path: `${VOTES}/public` })
      expect(stand.calls[0].query.get('cursor')).toBe('p2')
    })

    it('keeps the title, the status, the reason and the votes of each request', async () => {
      const page = await aClient().listPublic()
      expect(page.items).toEqual([{ title: 'Export payslips', status: 'declined', reason: 'custom need', votes: 3 }])
      expect([page.total, page.nextCursor]).toEqual([1, null])
    })

    it.each(['Acme SAS', 'Jane Doe', 'jane@acme.example'])('keeps no %s', async (secret) => {
      const page = await aClient().listPublic()
      expect(JSON.stringify(page)).not.toContain(secret)
    })
  })

  describe('listing the votes of the company', () => {
    it('asks for the first page of 50', async () => {
      await aClient().listVotes({})
      expect(stand.calls[0]).toMatchObject({ method: 'GET', path: VOTES })
      expect(stand.calls[0].query.get('limit')).toBe('50')
    })

    it('sends the view and the filters', async () => {
      await aClient().listVotes({ view: 'open-counted', state: 'counted', request: '7', company: 'acme', cursor: 'v2' })
      const query = stand.calls[0].query
      expect([query.get('view'), query.get('state'), query.get('request'), query.get('company'), query.get('cursor')]).toEqual([
        'open-counted',
        'counted',
        '7',
        'acme',
        'v2',
      ])
    })

    it('reads the rows, the facets and the votes new this month', async () => {
      const page = await aClient().listVotes({})
      expect(page.items).toEqual([{ request: DECLINED_REQUEST, state: 'counted', company: 'acme', date: '2026-12-02' }])
      expect(page.facets).toEqual({ state: { counted: 1 } })
      expect(page.newThisMonth).toBe(2)
    })
  })

  describe('voting', () => {
    it('votes with a POST of the request and reads the receipt', async () => {
      const receipt = await aClient().vote(DECLINED_REQUEST)
      expect(stand.calls[0]).toMatchObject({ method: 'POST', path: VOTES, body: { request_id: DECLINED_REQUEST } })
      expect(receipt).toEqual({ request: DECLINED_REQUEST, state: 'counted', votedAt: '2026-12-03T10:00:00Z' })
    })

    it('rejects a second vote with the 409 problem error', async () => {
      const client = aClient()
      await client.vote(DECLINED_REQUEST)
      await expect(client.vote(DECLINED_REQUEST)).rejects.toMatchObject({
        name: 'ApiProblemError',
        code: 'SE-DEVOPS-VOTE-DUPLICATE',
        status: 409,
      })
      expect(stand.received('POST', VOTES)).toHaveLength(2)
    })

    it('withdraws with a DELETE and resolves nothing', async () => {
      const client = aClient()
      await client.vote(DECLINED_REQUEST)
      await expect(client.withdraw(DECLINED_REQUEST)).resolves.toBeUndefined()
      expect(stand.calls[1]).toMatchObject({ method: 'DELETE', path: `${VOTES}/${DECLINED_REQUEST}` })
      expect(stand.voted.has(DECLINED_REQUEST)).toBe(false)
    })
  })

  describe('retrying', () => {
    it('retries once after a network failure', async () => {
      stand.dropNext()
      await aClient().listPublic()
      expect(stand.calls).toHaveLength(2)
    })

    it('retries once after a 5xx', async () => {
      stand.refuseNext(502, 'SE-DEVOPS-DOWN')
      await aClient().listVotes({})
      expect(stand.calls).toHaveLength(2)
    })

    it('never retries a 4xx', async () => {
      stand.refuseNext(403, 'SE-DEVOPS-RIGHT-MISSING')
      await expect(aClient().listPublic()).rejects.toMatchObject({ name: 'ApiProblemError', status: 403 })
      expect(stand.calls).toHaveLength(1)
    })
  })
})
