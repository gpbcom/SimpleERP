import { describe, expect, it } from 'vitest'

import { boardStatusOf } from '../../src/work/boardStatus'

describe('boardStatusOf', () => {
  it.each([
    { approvalLabel: true, boardStatus: 'Backlog', expected: 'Backlog' },
    { approvalLabel: true, boardStatus: 'Ready', expected: 'Backlog' },
    { approvalLabel: false, boardStatus: 'Backlog', expected: 'Backlog' },
    { approvalLabel: false, boardStatus: 'Ready', expected: 'Ready' },
  ] as const)(
    'gives $expected for label $approvalLabel and board status $boardStatus',
    ({ approvalLabel, boardStatus, expected }) => {
      expect(boardStatusOf({ approvalLabel, boardStatus })).toBe(expected)
    },
  )
})
