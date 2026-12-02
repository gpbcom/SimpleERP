export type BoardStatus = 'Backlog' | 'Ready'

export interface BoardStatusInput {
  approvalLabel: boolean
  boardStatus: BoardStatus
}

/** Give the board status to show: Backlog is the only status allowed while the approval label is on (BR-F25-07). */
export function boardStatusOf(input: BoardStatusInput): BoardStatus {
  return input.approvalLabel ? 'Backlog' : input.boardStatus
}
