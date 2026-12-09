export type RequestState = 'received' | 'studied' | 'planned' | 'shipped' | 'declined'

export type VoteState = 'counted' | 'withdrawn'

export interface PublicRequest {
  title: string
  status: RequestState
  reason: string | null
  votes: number
}
