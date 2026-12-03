import { afterEach, beforeEach, describe, expect, it } from 'vitest'

import { createIntakeClient } from '../../../src/api/intake/intakeClient'
import { IntakeError } from '../../../src/api/intake/intakeError'
import { StandInIntake } from '../shared/standInIntake'

const REQUESTS = '/v1/intake/requests'

const BUG = {
  submissionId: 'sub-0001',
  company: 'Acme',
  reporter: 'Ada',
  text: 'The invoice total is wrong.',
}

const FEATURE = {
  submissionId: 'sub-0002',
  company: 'Acme',
  reporter: 'Ada',
  text: 'Let me export the ledger.',
}

const PAGE = { items: [{ reference: 'R-1' }], next_cursor: null, total: 1, facets: {} }

describe('createIntakeClient', () => {
  let server: StandInIntake

  beforeEach(async () => {
    server = await StandInIntake.start()
  })

  afterEach(async () => {
    await server.close()
  })

  function client(retries?: number) {
    return createIntakeClient({ baseUrl: server.url, retries, retryDelayMs: 0 })
  }

  function sentBody(index = 0) {
    return JSON.parse(server.received('POST', REQUESTS)[index].body.toString('utf-8'))
  }

  describe('sending', () => {
    it('returns the status received for a sent bug', async () => {
      server.script('POST', REQUESTS, server.json(201, { reference: 'R-1', status: 'received' }))
      const answer = await client().sendBugReport(BUG)
      expect(answer).toMatchObject({ reference: 'R-1', status: 'received' })
      expect(sentBody().request).toMatchObject({
        kind: 'bug',
        text: BUG.text,
        company: 'Acme',
        reporter: 'Ada',
      })
    })

    it('returns the status received for a sent feature request', async () => {
      server.script('POST', REQUESTS, server.json(201, { reference: 'R-2', status: 'received' }))
      const answer = await client().sendFeatureRequest(FEATURE)
      expect(answer).toMatchObject({ reference: 'R-2', status: 'received' })
      expect(sentBody().request.kind).toBe('feature')
    })

    it('returns a security report as private with no public issue link', async () => {
      server.script(
        'POST',
        REQUESTS,
        server.json(201, { reference: 'R-3', status: 'received', private: true, issue: null }),
      )
      const answer = await client().sendBugReport({ ...BUG, security: true })
      expect(answer).toMatchObject({ reference: 'R-3', private: true })
      expect(answer.issue ?? null).toBeNull()
      expect(sentBody().security).toBe(true)
    })

    it('sends the screenshot Blob given, unchanged', async () => {
      const png = new Uint8Array([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a, 1, 2, 3, 4, 250, 251])
      server.script('POST', REQUESTS, server.json(201, { reference: 'R-4', status: 'received' }))
      await client().sendBugReport({
        ...BUG,
        screenshot: { image: new Blob([png], { type: 'image/png' }), regions: [] },
      })
      expect(Buffer.from(sentBody().screenshot.png_base64, 'base64')).toEqual(Buffer.from(png))
    })
  })

  describe('retrying', () => {
    it.each([502, 503, 504])('retries a %i with the same body then answers', async (status) => {
      server.script(
        'POST',
        REQUESTS,
        server.problem(status, 'DEVOPS-INTAKE-01'),
        server.json(201, { reference: 'R-5', status: 'received' }),
      )
      const answer = await client().sendBugReport(BUG)
      expect(answer.reference).toBe('R-5')
      const calls = server.received('POST', REQUESTS)
      expect(calls).toHaveLength(2)
      expect(calls[1].body.equals(calls[0].body)).toBe(true)
    })

    it('retries a network failure then answers', async () => {
      server.script('POST', REQUESTS, server.drop(), server.json(201, { reference: 'R-6', status: 'received' }))
      const answer = await client().sendBugReport(BUG)
      expect(answer.reference).toBe('R-6')
      expect(server.received('POST', REQUESTS)).toHaveLength(2)
    })

    it('raises unavailable after two retries by default', async () => {
      server.script('POST', REQUESTS, server.problem(503, 'DEVOPS-INTAKE-01'))
      const error = await client()
        .sendBugReport(BUG)
        .catch((caught: unknown) => caught)
      expect(error).toBeInstanceOf(IntakeError)
      expect((error as IntakeError).kind).toBe('unavailable')
      expect(server.received('POST', REQUESTS)).toHaveLength(3)
    })

    it('raises unavailable after the number of retries asked', async () => {
      server.script('POST', REQUESTS, server.drop())
      const error = await client(1)
        .sendBugReport(BUG)
        .catch((caught: unknown) => caught)
      expect((error as IntakeError).kind).toBe('unavailable')
      expect(server.received('POST', REQUESTS)).toHaveLength(2)
    })

    it('never retries when retries is zero', async () => {
      server.script('POST', REQUESTS, server.problem(504, 'DEVOPS-INTAKE-01'))
      await expect(client(0).sendBugReport(BUG)).rejects.toBeInstanceOf(IntakeError)
      expect(server.received('POST', REQUESTS)).toHaveLength(1)
    })

    it.each([400, 404, 422])('never retries a %i and raises refused with its problem', async (status) => {
      server.script('POST', REQUESTS, server.problem(status, 'DEVOPS-REQUEST-01'))
      const error = await client()
        .sendBugReport(BUG)
        .catch((caught: unknown) => caught)
      expect(error).toBeInstanceOf(IntakeError)
      expect((error as IntakeError).kind).toBe('refused')
      expect(JSON.stringify((error as IntakeError).problem)).toContain('DEVOPS-REQUEST-01')
      expect(server.received('POST', REQUESTS)).toHaveLength(1)
    })
  })

  describe('reading', () => {
    it('asks a page of 50 by default and returns the items and the total', async () => {
      server.script('GET', REQUESTS, server.json(200, { ...PAGE, total: 120, next_cursor: 'c2' }))
      const page = await client().listRequests({})
      expect(page.items).toHaveLength(1)
      expect(page.total).toBe(120)
      expect(server.received('GET', REQUESTS)[0].query.get('limit')).toBe('50')
    })

    it('passes the cursor, the limit and the filters of a query', async () => {
      server.script('GET', REQUESTS, server.json(200, PAGE))
      await client().listRequests({ cursor: 'c2', limit: 10, kind: 'bug' })
      const query = server.received('GET', REQUESTS)[0].query
      expect(query.get('cursor')).toBe('c2')
      expect(query.get('limit')).toBe('10')
      expect(query.get('kind')).toBe('bug')
    })

    it.each([
      ['listUserFeatures', '/v1/intake/user-features'],
      ['listUserTickets', '/v1/intake/user-tickets'],
    ] as const)('%s reads a page of 50 from its path', async (method, path) => {
      server.script('GET', path, server.json(200, PAGE))
      const page = await client()[method]({})
      expect(page.total).toBe(1)
      expect(server.received('GET', path)[0].query.get('limit')).toBe('50')
    })

    it('reads one request by its reference', async () => {
      server.script('GET', `${REQUESTS}/R-1`, server.json(200, { reference: 'R-1', status: 'received' }))
      const item = await client().getRequest('R-1')
      expect(item).toMatchObject({ reference: 'R-1' })
    })

    it('reads the draft of the next USER ticket', async () => {
      server.script('GET', '/v1/intake/user-tickets/draft', server.json(200, { reference: 'R-1' }))
      await client().getUserTicketDraft()
      expect(server.received('GET', '/v1/intake/user-tickets/draft')).toHaveLength(1)
    })

    it('reads one USER ticket by its issue number', async () => {
      server.script('GET', '/v1/intake/user-tickets/42', server.json(200, { issue: 42 }))
      const ticket = await client().getUserTicket(42)
      expect(ticket).toMatchObject({ issue: 42 })
    })

    it('raises refused for an unknown request without retrying', async () => {
      server.script('GET', `${REQUESTS}/nope`, server.problem(404, 'DEVOPS-NOT-FOUND-01'))
      const error = await client()
        .getRequest('nope')
        .catch((caught: unknown) => caught)
      expect((error as IntakeError).kind).toBe('refused')
      expect(server.received('GET', `${REQUESTS}/nope`)).toHaveLength(1)
    })

    it('lists a security report as private with no issue and no text', async () => {
      const item = { reference: 'R-9', private: true, issue: null }
      server.script('GET', REQUESTS, server.json(200, { ...PAGE, items: [item] }))
      const page = await client().listRequests({})
      expect(page.items[0]).toMatchObject({ private: true, issue: null })
      expect(page.items[0]).not.toHaveProperty('text')
    })
  })
})
