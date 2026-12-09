/** The choice of the owner on a Feature Factory offer (UC-F25-16). */
export type OfferChoice = 'accepted' | 'declined'

/** The Feature Factory offer made on a request. It carries no price: F19's priced offer is P11. */
export interface FactoryOffer {
  request: number
  text: string
  offeredAt: string
  factoryLink: string | null
  choice: OfferChoice | null
  chosenAt: string | null
}

/** The factory offer as the API sends it. */
export interface FactoryOfferWire {
  request: number
  text: string
  offered_at: string
  factory_link?: string | null
  choice?: OfferChoice | null
  chosen_at?: string | null
}

/** The options of the factory offer client. */
export interface FactoryOfferClientOptions {
  /** Where the devops service is served. Defaults to the origin of the page. */
  baseUrl?: string
  /** The fetch to use. Defaults to the global one. */
  fetch?: typeof fetch
}
