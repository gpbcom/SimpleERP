export interface Overlap {
  kind: 'overlap' | 'gap'
  path: string
  roles: string[]
}

export interface WorkContract {
  id: string
  ticket: number
  title: string
  version: number
  starting_commit: string
  file_ownership: Record<string, string[]>
  gaps_and_overlaps: Overlap[]
  tasks: { id: string; role: string; depends_on: string[] }[]
  acceptance_criteria: string[]
  required_checks: string[]
  handoff_evidence: string[]
  changes_since_last_version: string
  cost_so_far: { amount: string; currency: string }
  state: 'proposed' | 'approved'
}

export const OVERLAP: Overlap = {
  kind: 'overlap',
  path: 'services/stock/counts/',
  roles: ['Backend Engineer', 'Frontend Engineer'],
}

export function aContract(overrides: Partial<WorkContract> = {}): WorkContract {
  return {
    id: 'c-314',
    ticket: 314,
    title: 'Payslip export file',
    version: 2,
    starting_commit: 'a3f9c21',
    file_ownership: {
      'Backend Engineer': ['services/payroll/export/'],
      'Frontend Engineer': ['apps/payroll/export/'],
    },
    gaps_and_overlaps: [],
    tasks: [
      { id: 'T0', role: 'Backend Engineer', depends_on: [] },
      { id: 'T1', role: 'Frontend Engineer', depends_on: ['T0'] },
      { id: 'T2', role: 'Tester', depends_on: ['T1'] },
      { id: 'T3', role: 'Reviewer', depends_on: ['T1'] },
    ],
    acceptance_criteria: ['The file is named by period', 'The file lists each employee', 'The totals match'],
    required_checks: ['unit', 'lint', 'specs', 'end-to-end'],
    handoff_evidence: ['commits', 'changed files', 'checks with exit codes', 'blockers'],
    changes_since_last_version: 'the file name criterion now has its check',
    cost_so_far: { amount: '0.38', currency: 'EUR' },
    state: 'proposed',
    ...overrides,
  }
}

export function anOverlappingContract(): WorkContract {
  return aContract({
    id: 'c-318',
    ticket: 318,
    title: 'Stock counts on a phone',
    version: 1,
    gaps_and_overlaps: [OVERLAP],
    changes_since_last_version: 'none, first version',
    cost_so_far: { amount: '0.52', currency: 'EUR' },
  })
}

export function aPage(items: WorkContract[]): { items: WorkContract[]; total: number; page: number; page_size: number } {
  return { items, total: items.length, page: 1, page_size: 25 }
}
