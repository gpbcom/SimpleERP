/** The state of an agent's pull request (E-F25-08). */
export type PullRequestState = 'in-review' | 'proposed' | 'checked' | 'open' | 'waiting' | 'declined'

/** A comment of a maintainer asking for changes. */
export interface RevisionComment {
  id: string
  author: string
  body: string
  at: string
}

/** One revision round of the agent, with the outcome of its checks (null while they run). */
export interface RevisionRound {
  round: number
  at: string
  checksPassed: boolean | null
}

/** A revision asked on an agent's pull request (UC-F25-13). */
export interface Revision {
  id: string
  pullRequest: { number: number; repository: string; url: string; state: PullRequestState }
  comments: RevisionComment[]
  rounds: RevisionRound[]
  handedOver: boolean
}

/** The revisions the console lists. */
export interface RevisionPage {
  items: Revision[]
}
