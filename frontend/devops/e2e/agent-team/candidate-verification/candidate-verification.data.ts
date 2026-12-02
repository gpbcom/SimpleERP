// Records of E-F25-22 Verification, in snake_case, as GET verifications/{verification_id} serves them ({item, context}).

export type VerificationState = 'Running' | 'Checked' | 'Changes requested' | 'Blocked' | 'Passed' | 'Superseded'
export type VerificationVerdict = 'PASS' | 'CHANGES_REQUESTED'

export interface VerificationCheck {
  name: string
  command: string
  exit_code: number | null
  evidence: { label: string; url: string }
  result: string
}

export interface VerificationFinding {
  file: string
  line: number
  consequence: string
  correction: string
}

export interface VerificationRecord {
  ticket: { number: number; title: string }
  candidate_commit: string
  cycle: number
  checks: VerificationCheck[]
  signals: string[]
  verdict: VerificationVerdict | null
  findings: VerificationFinding[]
  started_at: string
  state: VerificationState
  superseded_by: { verification_id: string; candidate_commit: string } | null
}

export const VERIFICATION_ID = 'ver-314-1'
export const NEW_VERIFICATION_ID = 'ver-314-2'
export const CANDIDATE_COMMIT = '9f2c4e1a7b3d5860c1e2f4a9b8d7c6e5f4a3b2c1'
export const NEW_COMMIT = '3ab81c0d9e7f6a5b4c3d2e1f0a9b8c7d6e5f4a3b'
export const EVIDENCE_OUTPUT = 'FAILED tests/e2e/payslip.spec.ts: net pay 1999.99 expected 2000.00'
export const EVIDENCE_URL = '/evidence/e2e-report'

const PASSING_CHECKS: VerificationCheck[] = [
  {
    name: 'Build',
    command: 'build the images',
    exit_code: 0,
    evidence: { label: 'build.log', url: '/evidence/build.log' },
    result: 'Passed',
  },
  {
    name: 'Lint and types',
    command: 'lint, type check',
    exit_code: 0,
    evidence: { label: 'lint.log', url: '/evidence/lint.log' },
    result: 'Passed',
  },
  {
    name: 'Unit tests',
    command: 'unit test suite',
    exit_code: 0,
    evidence: { label: 'junit.xml', url: '/evidence/junit.xml' },
    result: 'Passed',
  },
]

export const FAILED_CHECK: VerificationCheck = {
  name: 'Acceptance 3 of 4',
  command: 'end to end, real images',
  exit_code: 1,
  evidence: { label: 'e2e report', url: EVIDENCE_URL },
  result: 'Failed',
}

export const BLOCKED_CHECK: VerificationCheck = {
  name: 'Acceptance 3 of 4',
  command: 'end to end, real images',
  exit_code: null,
  evidence: { label: 'the image registry was unreachable', url: '/evidence/registry.log' },
  result: 'Blocked',
}

export const FINDING: VerificationFinding = {
  file: 'payroll export',
  line: 42,
  consequence: 'net pay rounded down',
  correction: 'round half up as the contract says',
}

export const SIGNAL = 'the payslip screen passed with mocks only; no full-flow test'

export function verification(overrides: Partial<VerificationRecord> = {}): VerificationRecord {
  return {
    ticket: { number: 314, title: 'Payslip export' },
    candidate_commit: CANDIDATE_COMMIT,
    cycle: 1,
    checks: [...PASSING_CHECKS, FAILED_CHECK],
    signals: [SIGNAL],
    verdict: 'CHANGES_REQUESTED',
    findings: [FINDING],
    started_at: '2026-11-16T10:42:00Z',
    state: 'Changes requested',
    superseded_by: null,
    ...overrides,
  }
}

export function passed(): VerificationRecord {
  return verification({
    checks: [...PASSING_CHECKS, { ...FAILED_CHECK, exit_code: 0, result: 'Passed' }],
    signals: [],
    verdict: 'PASS',
    findings: [],
    state: 'Passed',
  })
}

export function stateRecord(state: VerificationState): VerificationRecord {
  switch (state) {
    case 'Running':
      return verification({ checks: PASSING_CHECKS, verdict: null, findings: [], signals: [], state })
    case 'Checked':
      return verification({
        checks: [...PASSING_CHECKS, { ...FAILED_CHECK, exit_code: 0, result: 'Passed' }],
        verdict: null,
        findings: [],
        signals: [],
        state,
      })
    case 'Blocked':
      return verification({ checks: [...PASSING_CHECKS, BLOCKED_CHECK], verdict: null, findings: [], state })
    case 'Passed':
      return passed()
    case 'Superseded':
      return verification({
        state,
        superseded_by: { verification_id: NEW_VERIFICATION_ID, candidate_commit: NEW_COMMIT },
      })
    default:
      return verification({ state })
  }
}

export function served(item: VerificationRecord | null): { item: VerificationRecord | null; context: object } {
  return { item, context: {} }
}
