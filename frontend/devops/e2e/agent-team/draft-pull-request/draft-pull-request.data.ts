// Records of S-F25-36 Draft pull request, served by GET runs/{run_id}/draft as {item, context} (snake_case).

export type DraftState = 'draft' | 'merged' | 'closed'

export type DraftPullRequest = {
  number: number
  url: string
  state: DraftState
  ticket: { number: number; title: string; kind: string }
  head_commit: string
  verified_commit: string
  verification_id: string
  issue_and_problem: string
  changes: string
  acceptance: { passed: number; total: number }
  commands: Array<{ name: string; exit_code: number }>
  evidence_url: string
  specification_screenshots: Array<{ label: string; url: string }>
  known_limits: string
  how_to_review: string
  github_ci: { state: string; summary: string }
  plain_status: string
  status_read_at: string
}

export type DraftEnvelope = { item: DraftPullRequest | null; context: { run_id: string } }

export const RUN_ID = 'run-314'
export const DRAFT_PATH = `runs/${RUN_ID}/draft`
export const FOLLOW_PATH = `runs/${RUN_ID}/draft/follow`
export const CHANGES_PATH = `runs/${RUN_ID}/draft/ask-changes`
export const DRAFT_ROUTE = `/agent-team/runs/${RUN_ID}/draft`
export const COMMIT = '9f2c4e1'
export const VERIFICATION_ID = 'ver-9f2c4e1'
export const PULL_REQUEST_URL = 'https://github.com/gpbcom/SimpleERP/pull/57'

export const SCREENSHOTS = [
  { label: 'export screen, desktop', url: '/e2e-assets/export-desktop.png' },
  { label: 'export, phone', url: '/e2e-assets/export-phone.png' },
]

export function draftOf(overrides: Partial<DraftPullRequest> = {}): DraftPullRequest {
  return {
    number: 57,
    url: PULL_REQUEST_URL,
    state: 'draft',
    ticket: { number: 314, title: 'Payslip export', kind: 'FRONTEND' },
    head_commit: COMMIT,
    verified_commit: COMMIT,
    verification_id: VERIFICATION_ID,
    issue_and_problem: 'The payroll firm cannot read the payslip export.',
    changes: 'New export layout, rounding of the net pay, export screen.',
    acceptance: { passed: 4, total: 4 },
    commands: [
      { name: 'build', exit_code: 0 },
      { name: 'lint', exit_code: 0 },
      { name: 'types', exit_code: 0 },
      { name: 'unit tests', exit_code: 0 },
      { name: 'end to end', exit_code: 0 },
    ],
    evidence_url: '/e2e-assets/evidence.html',
    specification_screenshots: SCREENSHOTS,
    known_limits: 'Part-time payslips use the old layout until ticket #320.',
    how_to_review: 'Start with the export rule, then the screen.',
    github_ci: { state: 'running', summary: 'Running, reported apart from the local checks' },
    plain_status: 'Built, waiting for the maintainers review.',
    status_read_at: '2026-12-01T09:30:00Z',
    ...overrides,
  }
}

export function backendDraft(overrides: Partial<DraftPullRequest> = {}): DraftPullRequest {
  return draftOf({
    ticket: { number: 315, title: 'Rounding of the net pay', kind: 'BACKEND' },
    specification_screenshots: [],
    ...overrides,
  })
}

export function envelope(item: DraftPullRequest | null): DraftEnvelope {
  return { item, context: { run_id: RUN_ID } }
}
