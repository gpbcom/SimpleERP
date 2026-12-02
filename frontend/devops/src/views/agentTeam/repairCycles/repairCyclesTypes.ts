/** One repair of a cycle, as E-F25-22 Verification records it. */
export interface Repair {
  cycle: number
  finding: { file: string; line: number; text: string }
  role: string
  new_commit: string
  result: 'Fixed' | 'Rejected'
}

/** The repair cycles of one run, with the blockers left for the maintainer. */
export interface RepairCycles {
  ticket: { number: number; title: string }
  cycles_used: number
  cycles_max: number
  repairs: Repair[]
  blockers: string[]
  decision: string | null
}

/** The values a refused handoff names: the weakened test and the finding kept open. */
export interface HandoffRefusal {
  test: string
  finding: string
}
