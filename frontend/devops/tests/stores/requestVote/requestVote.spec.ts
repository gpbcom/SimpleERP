// @vitest-environment jsdom
import { createPinia, setActivePinia } from 'pinia'
import { afterEach, beforeEach, describe, expect, it } from 'vitest'

import { createRequestVoteClient } from '../../../src/api/requestVote/requestVoteClient'
import { useRequestVoteStore } from '../../../src/stores/requestVote/requestVote'
import { DECLINED_REQUEST, startStandInRequests, type StandInRequests } from '../../api/shared/standInRequests'

function setOnline(value: boolean): void {
  Object.defineProperty(window.navigator, 'onLine', { configurable: true, value })
  window.dispatchEvent(new Event(value ? 'online' : 'offline'))
}

describe('useRequestVoteStore', () => {
  let stand: StandInRequests

  beforeEach(async () => {
    setActivePinia(createPinia())
    setOnline(true)
    stand = await startStandInRequests()
  })

  afterEach(async () => {
    setOnline(true)
    await stand.close()
  })

  function aStore(): ReturnType<typeof useRequestVoteStore> {
    const store = useRequestVoteStore()
    store.useClient(createRequestVoteClient({ baseUrl: stand.url }))
    return store
  }

  it('starts idle with no page', () => {
    const store = aStore()
    expect([store.publicPhase, store.votesPhase]).toEqual(['idle', 'idle'])
    expect([store.publicPage, store.votesPage]).toEqual([null, null])
  })

  describe('the public requests', () => {
    it('loads the public requests', async () => {
      const store = aStore()
      await store.loadPublic()
      expect(store.publicPhase).toBe('loaded')
      expect(store.publicPage?.items).toHaveLength(1)
    })

    it.each(['Acme SAS', 'Jane Doe', 'jane@acme.example'])('keeps no %s in the public rows', async (secret) => {
      const store = aStore()
      await store.loadPublic()
      expect(JSON.stringify(store.publicPage)).not.toContain(secret)
    })

    it('is empty when no request is public', async () => {
      stand.publicRequests.length = 0
      const store = aStore()
      await store.loadPublic()
      expect(store.publicPhase).toBe('empty')
    })
  })

  describe('voting', () => {
    it('adds one to the vote count of the row when the company votes', async () => {
      const store = aStore()
      await store.loadPublic()
      await store.vote(DECLINED_REQUEST)
      expect(stand.voted.has(DECLINED_REQUEST)).toBe(true)
      expect(store.publicPage?.items[0].votes).toBe(4)
    })

    it('takes one off the vote count of the row when the company withdraws', async () => {
      const store = aStore()
      await store.loadPublic()
      await store.vote(DECLINED_REQUEST)
      await store.withdraw(DECLINED_REQUEST)
      expect(stand.voted.has(DECLINED_REQUEST)).toBe(false)
      expect(store.publicPage?.items[0].votes).toBe(3)
    })

    it('keeps a refused second vote as the error and the count as it was', async () => {
      const store = aStore()
      await store.loadPublic()
      await store.vote(DECLINED_REQUEST)
      await store.vote(DECLINED_REQUEST).catch(() => undefined)
      expect(store.error).toMatchObject({ name: 'ApiProblemError', code: 'SE-DEVOPS-VOTE-DUPLICATE', status: 409 })
      expect(store.publicPage?.items[0].votes).toBe(4)
    })
  })

  describe('the votes of the company', () => {
    it('loads the votes page with newThisMonth', async () => {
      const store = aStore()
      await store.loadVotes()
      expect(store.votesPhase).toBe('loaded')
      expect(store.votesPage?.items.map((row) => row.request)).toEqual([DECLINED_REQUEST])
      expect(store.votesPage?.newThisMonth).toBe(2)
    })

    it('sends the query of the load', async () => {
      const store = aStore()
      await store.loadVotes({ view: 'open-counted', state: 'counted' })
      expect(stand.calls[0].query.get('view')).toBe('open-counted')
      expect(stand.calls[0].query.get('state')).toBe('counted')
    })

    it('is in error when the API refuses', async () => {
      const store = aStore()
      stand.refuseNext(403, 'SE-DEVOPS-RIGHT-MISSING')
      await store.loadVotes().catch(() => undefined)
      expect(store.votesPhase).toBe('error')
      expect(store.error).toMatchObject({ status: 403 })
    })
  })
})
