// Rows of E-F25-20 Agent role in snake_case, as GET roles serves them: {items, total, page, page_size}.

export type RoleName =
  'Architect' | 'Backend Engineer' | 'Frontend Engineer' | 'Test Engineer' | 'Code Reviewer' | 'Release Engineer'

export type RoleState = 'active' | 'suspended' | 'retired'

export type RoleRow = {
  name: RoleName
  purpose: string
  tools: string
  writes: 'yes' | 'no'
  max_turns: number
  time_limit_min: number
  budget: string
  changed_on: string
  state: RoleState
  owner: string
}

export type RolesBody = {
  items: RoleRow[]
  total: number
  page: number
  page_size: number
}

export const ROLES_PAGE_SIZE = 50
export const ROLES_TOTAL = 149
export const OWNER_NAME = 'Claire P.'

export const MOCKUP_DIR = 'docs/specs/04-ux/mockups/src/f25-devops-agents/lists'
export const MOCKUPS = {
  U47: {
    desktop: 's-f25-l20-agent-roles-u47-simpleerp-maintainer-desktop.html',
    phone: 's-f25-l20-agent-roles-u47-simpleerp-maintainer-phone.html',
  },
  U48: {
    desktop: 's-f25-l20-agent-roles-u48-hosting-engineer-desktop.html',
    phone: 's-f25-l20-agent-roles-u48-hosting-engineer-phone.html',
  },
} as const

const NAMES: RoleName[] = [
  'Backend Engineer',
  'Architect',
  'Frontend Engineer',
  'Test Engineer',
  'Code Reviewer',
  'Release Engineer',
]

const TOOLS: Record<RoleName, string> = {
  Architect: 'read, search, write the work contract',
  'Backend Engineer': 'read, search, edit own files, test commands',
  'Frontend Engineer': 'read, search, edit own files, test commands',
  'Test Engineer': 'read, search, edit own test files, run the tests',
  'Code Reviewer': 'read, search, write its verdict',
  'Release Engineer': 'apply accepted commits, run the required checks, push the integration branch',
}

// States are interleaved so that the first page of 50 rows holds every state: the facet counts and the KPI strip
// are counted on the visible rows (D488, D487), so a page of one state only could not show them.
function stateOf(index: number): RoleState {
  if (index % 10 < 3) return 'suspended'
  if (index % 10 === 3) return 'retired'
  return 'active'
}

export function buildRole(index: number, overrides: Partial<RoleRow> = {}): RoleRow {
  const name = NAMES[index % NAMES.length]
  return {
    name,
    purpose: `Role ${index} of the agent team`,
    tools: TOOLS[name],
    writes: name === 'Code Reviewer' || name === 'Architect' ? 'no' : 'yes',
    max_turns: 10 + ((index * 37) % 190),
    time_limit_min: 10 + ((index * 13) % 230),
    budget: `${10 + (index % 14)}.${(index * 7) % 10}0 EUR`,
    changed_on: `2026-11-${String(1 + (index % 28)).padStart(2, '0')} 09:12`,
    state: stateOf(index),
    owner: OWNER_NAME,
    ...overrides,
  }
}

export function buildRoles(count: number = ROLES_TOTAL): RoleRow[] {
  return Array.from({ length: count }, (_, index) => buildRole(index))
}

export function pageOf(rows: RoleRow[], total: number = rows.length, pageSize: number = ROLES_PAGE_SIZE): RolesBody {
  return {
    items: rows.slice(0, pageSize),
    total,
    page: 1,
    page_size: pageSize,
  }
}

export function countBy(rows: RoleRow[], field: 'state' | 'name' | 'writes'): Record<string, number> {
  const counts: Record<string, number> = {}
  for (const row of rows) counts[row[field]] = (counts[row[field]] ?? 0) + 1
  return counts
}

export const CODE_REVIEWER: RoleRow = buildRole(4, {
  name: 'Code Reviewer',
  writes: 'no',
  state: 'active',
})
