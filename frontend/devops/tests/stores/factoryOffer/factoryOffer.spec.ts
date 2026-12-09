// @vitest-environment jsdom
import { createPinia, setActivePinia } from 'pinia'
import { afterEach, beforeEach, describe, expect, it } from 'vitest'

import { createFactoryOfferClient } from '../../../src/api/factoryOffer/factoryOfferClient'
import { useFactoryOfferStore } from '../../../src/stores/factoryOffer/factoryOffer'
import { OWN_REQUEST, startStandInRequests, type StandInRequests } from '../../api/shared/standInRequests'

function setOnline(value: boolean): void {
  Object.defineProperty(window.navigator, 'onLine', { configurable: true, value })
  window.dispatchEvent(new Event(value ? 'online' : 'offline'))
}

describe('useFactoryOfferStore', () => {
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

  function aStore(): ReturnType<typeof useFactoryOfferStore> {
    const store = useFactoryOfferStore()
    store.useClient(createFactoryOfferClient({ baseUrl: stand.url }))
    return store
  }

  it('loads the offer of a request', async () => {
    const store = aStore()
    expect(store.phase).toBe('idle')
    await store.load(OWN_REQUEST)
    expect(store.phase).toBe('loaded')
    expect(store.offer).toMatchObject({ request: OWN_REQUEST, choice: null })
  })

  it('is in error when the API refuses', async () => {
    const store = aStore()
    stand.refuseNext(404, 'SE-DEVOPS-READ-NOT-FOUND')
    await store.load(OWN_REQUEST).catch(() => undefined)
    expect(store.phase).toBe('error')
    expect(store.error).toMatchObject({ name: 'ApiProblemError', status: 404 })
  })

  it('records the choice once', async () => {
    const store = aStore()
    await store.load(OWN_REQUEST)
    await store.choose('accepted')
    expect(stand.received('POST', `/v1/request-statuses/${OWN_REQUEST}/factory-offer/choice`)[0].body).toEqual({
      choice: 'accepted',
    })
    expect(store.offer?.choice).toBe('accepted')
  })

  it('keeps the first choice and the error when a second one is refused', async () => {
    const store = aStore()
    await store.load(OWN_REQUEST)
    await store.choose('accepted')
    await store.choose('declined').catch(() => undefined)
    expect(store.error).toMatchObject({ name: 'ApiProblemError', status: 409 })
    expect(store.offer?.choice).toBe('accepted')
  })

  it('makes the maintainer offer', async () => {
    const store = aStore()
    await store.makeOffer(OWN_REQUEST)
    expect(stand.received('POST', `/v1/request-statuses/${OWN_REQUEST}/factory-offer`)).toHaveLength(1)
  })

  describe('offline', () => {
    it('refuses to load and sends nothing', async () => {
      const store = aStore()
      setOnline(false)
      await store.load(OWN_REQUEST).catch(() => undefined)
      expect(store.error).toBeTruthy()
      expect(stand.calls).toHaveLength(0)
    })

    it('refuses the choice, keeps the offer and sends nothing', async () => {
      const store = aStore()
      await store.load(OWN_REQUEST)
      setOnline(false)
      await store.choose('accepted').catch(() => undefined)
      expect(store.error).toBeTruthy()
      expect(store.offer?.choice).toBeNull()
      expect(stand.calls).toHaveLength(1)
    })

    it('refuses the maintainer offer and sends nothing', async () => {
      const store = aStore()
      setOnline(false)
      await store.makeOffer(OWN_REQUEST).catch(() => undefined)
      expect(store.error).toBeTruthy()
      expect(stand.calls).toHaveLength(0)
    })
  })
})
