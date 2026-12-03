/** One open issue that may duplicate a request (UC-F25-04, BR-F25-03). */
export interface DuplicateCandidate {
  /** The reference of the ticket. */
  ticket: string
  title: string
  /** The similarity to the request, from 0 to 1. */
  similarity: number
  /** The state of the ticket, as the devops service names it. */
  state: string
  /** Whether the request is already linked to this ticket as a voice or file. */
  linked: boolean
  /** Whether the similarity is too low for the agent to be sure. */
  unsure: boolean
}

/** The duplicates of one request, as the Duplicates screen shows them. */
export interface DuplicatesAnswer {
  requestId: string
  title: string
  /** Whether the request can no longer be changed. */
  readOnly: boolean
  candidates: DuplicateCandidate[]
}

/** The ticket a request was linked to, or filed as. */
export interface FiledRequest {
  ticket: string
}

/** The options of the duplicates client. */
export interface DuplicatesClientOptions {
  /** Where the devops service is served. Defaults to the origin of the page. */
  baseUrl?: string
  /** The fetch to use. Defaults to the global one. */
  fetch?: typeof fetch
}

/** The answer of the devops service, in snake case. */
export interface DuplicatesWireAnswer {
  request_id: string
  title: string
  read_only: boolean
  candidates: DuplicateCandidate[]
}
