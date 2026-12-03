/** The state of the spec checks of a waiting ticket (E-F25-05). */
export type SpecChecksState = 'run' | 'passed' | 'failed'

/** A ticket waiting for the approval of a maintainer (UC-F25-12). */
export interface WaitingTicket {
  id: string
  issue: string
  title: string
  family: string
  approval: { id: string; state: 'active' }
  specChecks: { state: SpecChecksState; reportId: string } | null
  approvalLabel: boolean
  boardStatus: 'Backlog' | 'Ready'
  declined: boolean
  vote: { id: string; url: string } | null
}

/** The queue of the tickets waiting for an approval. */
export interface ApprovalQueue {
  items: WaitingTicket[]
}
