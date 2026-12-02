// Records of S-F25-35 Repair cycles, shaped as E-F25-22 Verification in snake_case.

export type Repair = {
  cycle: number
  finding: { file: string; line: number; text: string }
  role: string
  new_commit: string
  result: 'Fixed' | 'Rejected'
}

export type RepairCycles = {
  ticket: { number: number; title: string }
  cycles_used: number
  cycles_max: 2
  repairs: Repair[]
  blockers: string[]
  decision: string | null
}

export type RepairCyclesBody = {
  item: RepairCycles | null
  context: { run: string; ticket: { number: number; title: string } }
}

export const RUN_ID = 'run-314'
export const ROUTE = `/agent-team/runs/${RUN_ID}/repairs`
export const REPAIRS_PATH = `runs/${RUN_ID}/repairs`
export const DECISION_PATH = `runs/${RUN_ID}/repairs/decision`
export const TICKET = { number: 314, title: 'Payslip export' }

export const FIRST_REPAIRS: Repair[] = [
  {
    cycle: 1,
    finding: { file: 'export.py', line: 42, text: 'export line 42, net pay rounded down' },
    role: 'backend engineer',
    new_commit: '4b7d0a3',
    result: 'Fixed',
  },
  {
    cycle: 1,
    finding: { file: 'PayslipScreen.vue', line: 10, text: 'payslip screen: no full-flow test' },
    role: 'test engineer',
    new_commit: '4b7d0a3',
    result: 'Fixed',
  },
]

export const REJECTED_REPAIR: Repair = {
  cycle: 2,
  finding: { file: 'totals.py', line: 7, text: 'totals differ on a part-time payslip' },
  role: 'backend engineer',
  new_commit: 'c81e5f0',
  result: 'Rejected',
}

export const BLOCKER = 'The part-time case is not in the acceptance criteria of the contract.'

export function repairCycles(overrides: Partial<RepairCycles> = {}): RepairCycles {
  return {
    ticket: TICKET,
    cycles_used: 2,
    cycles_max: 2,
    repairs: [...FIRST_REPAIRS, REJECTED_REPAIR],
    blockers: [BLOCKER],
    decision: null,
    ...overrides,
  }
}

export function body(item: RepairCycles | null): RepairCyclesBody {
  return { item, context: { run: RUN_ID, ticket: TICKET } }
}
