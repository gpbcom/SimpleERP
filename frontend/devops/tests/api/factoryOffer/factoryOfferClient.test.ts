import { afterEach, beforeEach, describe, expect, it } from 'vitest'

import { createFactoryOfferClient } from '../../../src/api/factoryOffer/factoryOfferClient'
import { OWN_REQUEST, startStandInRequests, type StandInRequests } from '../shared/standInRequests'

const OFFER = `/v1/request-statuses/${OWN_REQUEST}/factory-offer`

describe('createFactoryOfferClient', () => {
  let stand: StandInRequests

  beforeEach(async () => {
    stand = await startStandInRequests()
  })

  afterEach(async () => {
    await stand.close()
  })

  function aClient(): ReturnType<typeof createFactoryOfferClient> {
    return createFactoryOfferClient({ baseUrl: stand.url })
  }

  it('reads the offer of a request, with no choice yet', async () => {
    const offer = await aClient().getOffer(OWN_REQUEST)
    expect(stand.calls[0]).toMatchObject({ method: 'GET', path: OFFER })
    expect(offer).toEqual({
      request: OWN_REQUEST,
      text: 'We can build it in the Feature Factory.',
      offeredAt: '2026-12-02T10:00:00Z',
      factoryLink: 'https://factory.example/o/41',
      choice: null,
      chosenAt: null,
    })
  })

  it('sends the choice and reads the offer chosen', async () => {
    const offer = await aClient().choose(OWN_REQUEST, 'accepted')
    expect(stand.calls[0]).toMatchObject({ method: 'POST', path: `${OFFER}/choice`, body: { choice: 'accepted' } })
    expect(offer).toMatchObject({ request: OWN_REQUEST, choice: 'accepted', chosenAt: '2026-12-03T10:00:00Z' })
  })

  it('rejects a second choice with the 409 problem error', async () => {
    const client = aClient()
    await client.choose(OWN_REQUEST, 'declined')
    await expect(client.choose(OWN_REQUEST, 'accepted')).rejects.toMatchObject({
      name: 'ApiProblemError',
      code: 'SE-DEVOPS-OFFER-CHOSEN',
      status: 409,
    })
  })

  it('makes the maintainer offer and resolves the number of notices written', async () => {
    await expect(aClient().makeOffer(OWN_REQUEST)).resolves.toBe(2)
    expect(stand.calls[0]).toMatchObject({ method: 'POST', path: OFFER })
  })

  describe('retrying', () => {
    it('retries once after a network failure', async () => {
      stand.dropNext()
      await aClient().getOffer(OWN_REQUEST)
      expect(stand.calls).toHaveLength(2)
    })

    it('retries once after a 5xx', async () => {
      stand.refuseNext(500, 'SE-DEVOPS-DOWN')
      await aClient().getOffer(OWN_REQUEST)
      expect(stand.calls).toHaveLength(2)
    })

    it('never retries a 4xx', async () => {
      stand.refuseNext(404, 'SE-DEVOPS-READ-NOT-FOUND')
      await expect(aClient().getOffer(OWN_REQUEST)).rejects.toMatchObject({ name: 'ApiProblemError', status: 404 })
      expect(stand.calls).toHaveLength(1)
    })
  })
})
