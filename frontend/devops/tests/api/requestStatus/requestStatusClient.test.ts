import { afterEach, beforeEach, describe, expect, it } from 'vitest'

import { createRequestStatusClient } from '../../../src/api/requestStatus/requestStatusClient'
import { OWN_REQUEST, startStandInRequests, type StandInRequests } from '../shared/standInRequests'

const STATUSES = '/v1/request-statuses'

describe('createRequestStatusClient', () => {
  let stand: StandInRequests

  beforeEach(async () => {
    stand = await startStandInRequests()
  })

  afterEach(async () => {
    await stand.close()
  })

  function aClient(): ReturnType<typeof createRequestStatusClient> {
    return createRequestStatusClient({ baseUrl: stand.url })
  }

  describe('listing the statuses', () => {
    it('asks for the first page of 50', async () => {
      await aClient().listStatuses({})
      expect(stand.calls[0]).toMatchObject({ method: 'GET', path: STATUSES })
      expect(stand.calls[0].query.get('limit')).toBe('50')
    })

    it('sends the view, the state, the status and the cursor', async () => {
      await aClient().listStatuses({ view: 'recently-changed', state: 'planned', status: 'planned', cursor: 'c2' })
      const query = stand.calls[0].query
      expect([query.get('view'), query.get('state'), query.get('status'), query.get('cursor')]).toEqual([
        'recently-changed',
        'planned',
        'planned',
        'c2',
      ])
    })

    it('maps the page to camelCase', async () => {
      const page = await aClient().listStatuses({})
      expect(page.total).toBe(2)
      expect(page.nextCursor).toBeNull()
      expect(page.facets).toEqual({ status: { studied: 1, planned: 1 } })
      expect(page.items[0]).toMatchObject({
        reference: 'REQ-41',
        request: OWN_REQUEST,
        kind: 'feature',
        status: 'studied',
        release: null,
        reason: null,
        changedAt: '2026-12-01T10:00:00Z',
      })
    })

    it('gives the state of the status when the API sends none', async () => {
      const page = await aClient().listStatuses({})
      expect(page.items[0].state).toBe('studied')
    })

    it('keeps the state the API sends', async () => {
      const page = await aClient().listStatuses({})
      expect([page.items[1].status, page.items[1].state]).toEqual(['planned', 'studied'])
    })
  })

  describe('reading one status', () => {
    it('reads the status of a request', async () => {
      const status = await aClient().getStatus(42)
      expect(stand.calls[0]).toMatchObject({ method: 'GET', path: `${STATUSES}/42` })
      expect(status).toMatchObject({ request: 42, release: '1.4.0', changedAt: null })
    })

    it('rejects with the problem error of an unknown request', async () => {
      await expect(aClient().getStatus(500)).rejects.toMatchObject({
        name: 'ApiProblemError',
        code: 'SE-DEVOPS-READ-NOT-FOUND',
        status: 404,
      })
    })
  })

  describe('reading the notices', () => {
    it('maps the notice to camelCase', async () => {
      const page = await aClient().listNotices()
      expect(stand.calls[0]).toMatchObject({ method: 'GET', path: `${STATUSES}/notices` })
      expect(page.items[0]).toEqual({
        request: OWN_REQUEST,
        reporter: 'jane',
        kind: 'shipped',
        status: 'shipped',
        release: '1.4.0',
        reason: null,
        text: 'It shipped. An AI wrote this notice.',
        aiDisclosed: true,
        factoryLink: null,
        createdAt: '2026-12-02T10:00:00Z',
      })
      expect(page.nextCursor).toBeNull()
    })

    it('sends the cursor', async () => {
      await aClient().listNotices('n2')
      expect(stand.calls[0].query.get('cursor')).toBe('n2')
    })
  })

  describe('commenting', () => {
    it('adds a comment with a POST of its text', async () => {
      const comment = await aClient().addComment(OWN_REQUEST, 'Thank you.')
      expect(stand.calls[0]).toMatchObject({
        method: 'POST',
        path: `${STATUSES}/${OWN_REQUEST}/comments`,
        body: { text: 'Thank you.' },
      })
      expect(comment).toEqual({ request: OWN_REQUEST, text: 'Thank you.', createdAt: '2026-12-03T10:00:00Z' })
    })

    it('lists the comments added', async () => {
      const client = aClient()
      await client.addComment(OWN_REQUEST, 'First.')
      const comments = await client.listComments(OWN_REQUEST)
      expect(comments.map((comment) => comment.text)).toEqual(['First.'])
      expect(comments[0].createdAt).toBe('2026-12-03T10:00:00Z')
    })
  })

  describe('rating', () => {
    it('sends the rating with a PUT', async () => {
      const rating = await aClient().rate(OWN_REQUEST, 4)
      expect(stand.calls[0]).toMatchObject({
        method: 'PUT',
        path: `${STATUSES}/${OWN_REQUEST}/rating`,
        body: { rating: 4 },
      })
      expect(rating).toEqual({ request: OWN_REQUEST, rating: 4, ratedAt: '2026-12-03T10:00:00Z' })
    })
  })

  describe('retrying', () => {
    it('retries once after a network failure', async () => {
      stand.dropNext()
      await aClient().getStatus(42)
      expect(stand.calls).toHaveLength(2)
    })

    it('retries once after a 5xx', async () => {
      stand.refuseNext(503, 'SE-DEVOPS-DOWN')
      await aClient().getStatus(42)
      expect(stand.calls).toHaveLength(2)
    })

    it('rejects after two network failures', async () => {
      stand.dropNext(2)
      await expect(aClient().getStatus(42)).rejects.toBeInstanceOf(Error)
      expect(stand.calls).toHaveLength(2)
    })

    it('never retries a 4xx', async () => {
      stand.refuseNext(403, 'SE-DEVOPS-RIGHT-MISSING')
      await expect(aClient().getStatus(42)).rejects.toMatchObject({ name: 'ApiProblemError', status: 403 })
      expect(stand.calls).toHaveLength(1)
    })
  })
})
