// @vitest-environment jsdom
import { createPinia, setActivePinia } from 'pinia'
import { afterEach, beforeEach, describe, expect, it } from 'vitest'

import { createRequestStatusClient } from '../../../src/api/requestStatus/requestStatusClient'
import { useRequestStatusStore } from '../../../src/stores/requestStatus/requestStatus'
import { OWN_REQUEST, startStandInRequests, type StandInRequests } from '../../api/shared/standInRequests'

function setOnline(value: boolean): void {
  Object.defineProperty(window.navigator, 'onLine', { configurable: true, value })
  window.dispatchEvent(new Event(value ? 'online' : 'offline'))
}

describe('useRequestStatusStore', () => {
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

  function aStore(): ReturnType<typeof useRequestStatusStore> {
    const store = useRequestStatusStore()
    store.useClient(createRequestStatusClient({ baseUrl: stand.url }))
    return store
  }

  describe('loading the statuses', () => {
    it('starts idle with no page', () => {
      const store = aStore()
      expect(store.phase).toBe('idle')
      expect(store.page).toBeNull()
    })

    it('is loading while the statuses are read', async () => {
      const store = aStore()
      const loading = store.load()
      expect(store.phase).toBe('loading')
      await loading
    })

    it('is loaded with the page once the statuses are read', async () => {
      const store = aStore()
      await store.load()
      expect(store.phase).toBe('loaded')
      expect(store.page?.items.map((item) => item.request)).toEqual([OWN_REQUEST, 42])
    })

    it('is empty when there is no status', async () => {
      stand.statuses.length = 0
      const store = aStore()
      await store.load()
      expect(store.phase).toBe('empty')
    })

    it('is in error when the API refuses, with the problem kept', async () => {
      const store = aStore()
      stand.refuseNext(403, 'SE-DEVOPS-RIGHT-MISSING')
      await store.load().catch(() => undefined)
      expect(store.phase).toBe('error')
      expect(store.error).toMatchObject({ name: 'ApiProblemError', code: 'SE-DEVOPS-RIGHT-MISSING' })
    })

    it('keeps the last page on error', async () => {
      const store = aStore()
      await store.load()
      stand.refuseNext(403, 'SE-DEVOPS-RIGHT-MISSING')
      await store.load().catch(() => undefined)
      expect(store.phase).toBe('error')
      expect(store.page?.items).toHaveLength(2)
    })

    it('keeps the last page and reads nothing when offline', async () => {
      const store = aStore()
      await store.load()
      setOnline(false)
      await store.load().catch(() => undefined)
      expect(store.page?.items).toHaveLength(2)
      expect(stand.calls).toHaveLength(1)
    })

    it('sends the query of the load', async () => {
      const store = aStore()
      await store.load({ view: 'recently-changed', state: 'planned' })
      expect(stand.calls[0].query.get('view')).toBe('recently-changed')
      expect(stand.calls[0].query.get('state')).toBe('planned')
    })
  })

  describe('reading the notices and the comments', () => {
    it('loads the notices', async () => {
      const store = aStore()
      await store.loadNotices()
      expect(store.notices.map((notice) => notice.kind)).toEqual(['shipped'])
    })

    it('loads the comments of a request', async () => {
      const store = aStore()
      await createRequestStatusClient({ baseUrl: stand.url }).addComment(OWN_REQUEST, 'Earlier.')
      await store.loadComments(OWN_REQUEST)
      expect(store.comments[OWN_REQUEST].map((comment) => comment.text)).toEqual(['Earlier.'])
    })
  })

  describe('commenting', () => {
    it('sends the draft, appends the comment and clears the draft', async () => {
      const store = aStore()
      store.drafts[OWN_REQUEST] = 'Thank you.'
      await store.sendComment(OWN_REQUEST)
      expect(stand.received('POST', `/v1/request-statuses/${OWN_REQUEST}/comments`)[0].body).toEqual({
        text: 'Thank you.',
      })
      expect(store.comments[OWN_REQUEST].map((comment) => comment.text)).toEqual(['Thank you.'])
      expect(store.drafts[OWN_REQUEST]).toBe('')
    })

    it('keeps the draft and sets the error when the API refuses', async () => {
      const store = aStore()
      store.drafts[OWN_REQUEST] = 'Thank you.'
      stand.refuseNext(403, 'SE-DEVOPS-RIGHT-MISSING')
      await store.sendComment(OWN_REQUEST).catch(() => undefined)
      expect(store.drafts[OWN_REQUEST]).toBe('Thank you.')
      expect(store.error).toMatchObject({ name: 'ApiProblemError', status: 403 })
    })

    it('refuses the comment offline, keeps the draft and sends nothing', async () => {
      const store = aStore()
      store.drafts[OWN_REQUEST] = 'Thank you.'
      setOnline(false)
      await store.sendComment(OWN_REQUEST).catch(() => undefined)
      expect(store.drafts[OWN_REQUEST]).toBe('Thank you.')
      expect(store.error).toBeTruthy()
      expect(stand.calls).toHaveLength(0)
    })
  })

  describe('rating', () => {
    it('saves the rating', async () => {
      const store = aStore()
      await store.rate(OWN_REQUEST, 5)
      expect(stand.received('PUT', `/v1/request-statuses/${OWN_REQUEST}/rating`)[0].body).toEqual({ rating: 5 })
      expect(store.ratings[OWN_REQUEST]).toBe(5)
    })

    it('refuses the rating offline and sends nothing', async () => {
      const store = aStore()
      setOnline(false)
      await store.rate(OWN_REQUEST, 5).catch(() => undefined)
      expect(store.error).toBeTruthy()
      expect(store.ratings[OWN_REQUEST]).toBeUndefined()
      expect(stand.calls).toHaveLength(0)
    })
  })
})
