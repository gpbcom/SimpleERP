import { defineStore } from 'pinia'
import { ref } from 'vue'

import { createFactoryOfferClient, type FactoryOfferClient } from '@/api/factoryOffer/factoryOfferClient'
import type { FactoryOffer, OfferChoice } from '@/api/factoryOffer/factoryOfferTypes'
import { useConnection } from '@/composables/connection/useConnection'

/** The loading phase of the offer. */
export type FactoryOfferPhase = 'idle' | 'loading' | 'loaded' | 'error'

/**
 * The store of the Custom offer screen (S-F25-16): the offer made on a request, the owner's one choice and the
 * maintainer's offer (UC-F25-16, BR-F25-10). The screen is online only: every action is refused offline, sends
 * nothing and queues nothing.
 */
export const useFactoryOfferStore = defineStore('factoryOffer', () => {
  const phase = ref<FactoryOfferPhase>('idle')
  const offer = ref<FactoryOffer | null>(null)
  const error = ref<unknown>(null)
  const connection = useConnection()
  let client: FactoryOfferClient | null = null

  /** Give the store the client to use, instead of the default one. */
  function useClient(given: FactoryOfferClient): void {
    client = given
  }

  function api(): FactoryOfferClient {
    client ??= createFactoryOfferClient()
    return client
  }

  function refuse(message: string): never {
    const refusal = new Error(message)
    error.value = refusal
    throw refusal
  }

  /** Read the offer of a request. The offer is kept on a refusal. */
  async function load(request: number): Promise<void> {
    error.value = null
    if (!connection.online.value) {
      phase.value = 'error'
      refuse('The factory offer needs a connection.')
    }
    phase.value = 'loading'
    try {
      offer.value = await api().getOffer(request)
      phase.value = 'loaded'
    } catch (failure) {
      error.value = failure
      phase.value = 'error'
      throw failure
    }
  }

  /** Record the owner's choice, once. A refused second choice keeps the first one and sets `error`. */
  async function choose(choice: OfferChoice): Promise<void> {
    error.value = null
    if (!connection.online.value) refuse('The factory offer needs a connection.')
    if (!offer.value) refuse('There is no offer to choose on.')
    try {
      offer.value = await api().choose(offer.value.request, choice)
    } catch (failure) {
      error.value = failure
      throw failure
    }
  }

  /** Make the offer, as the maintainer, and resolve the number of notices written. */
  async function makeOffer(request: number): Promise<number> {
    error.value = null
    if (!connection.online.value) refuse('The factory offer needs a connection.')
    try {
      return await api().makeOffer(request)
    } catch (failure) {
      error.value = failure
      throw failure
    }
  }

  return { phase, offer, error, useClient, load, choose, makeOffer }
})
