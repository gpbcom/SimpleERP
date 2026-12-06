import type { Page, Request } from '@playwright/test'
import { test, expect } from '../fixtures/test'
import { PHONE, expectState, goOffline, isEnglish, problem } from '../fixtures/work'
import { asPersona } from '../agent-team/support/agentTeam'

// S-F25-17 Agent rights: route /agent-rights, U48 (hosting engineer) edits and U47 (maintainer) reads (AC3).
// The devops service is stood in with page.route: GET and POST /v1/agent-rights, GET /v1/audit.

const SCREEN = 's-f25-17'
const ROUTE = '/agent-rights'
const RIGHTS_API = '/v1/agent-rights'
const AUDIT_API = '/v1/audit'
const REPOSITORY = 'gpbcom/SimpleERP'
const PERMISSIONS = [
  'contents',
  'deploy',
  'issues',
  'masked-copy-read',
  'merge',
  'pull_requests',
  'remove-approval-label',
  'set-ready',
]
const RUN_ID_PARAM = "run_id"
const KINDS = ['run-recorded', 'read', 'write', 'right-changed', 'right-refused']
const REFUSED_TEXT = 'Refused: agents never merge, deploy, set Ready or remove the approval label.'

interface Right {
  repository: string
  permission: string
  granted: boolean
  changed_by: string
  changed_at: string
}

interface Entry {
  entry_id: string
  at: string
  kind: string
  decision: string
  repository: string | null
  request: number | null
  run_id: string | null
  subject: string | null
  actor: string | null
}

interface Stub {
  rights?: Right[]
  entries?: Entry[]
  total?: number
  delayMs?: number
  failTimes?: number
  postStatus?: number
}

interface Seen {
  rights: URL[]
  audits: URL[]
  posts: unknown[]
}

function right(permission: string, granted: boolean): Right {
  return {
    repository: REPOSITORY,
    permission,
    granted,
    changed_by: 'hosting-engineer',
    changed_at: '2026-12-01T09:00:00Z',
  }
}

function entry(index: number, kind: string, runId: string | null = null): Entry {
  return {
    entry_id: `aud-${kind}-${index}`,
    at: '2026-12-01T10:00:00Z',
    kind,
    decision: kind === 'right-refused' ? 'refused' : 'allowed',
    repository: REPOSITORY,
    request: 300 + index,
    run_id: runId,
    subject: 'contents',
    actor: 'hosting-engineer',
  }
}

function entries(count: number, kind: string, runId: string | null = null): Entry[] {
  return Array.from({ length: count }, (_, index) => entry(index, kind, runId))
}

function grants(): Right[] {
  return PERMISSIONS.map((permission) => right(permission, permission === 'contents' || permission === 'issues'))
}

async function serve(page: Page, stub: Stub = {}): Promise<Seen> {
  const seen: Seen = { rights: [], audits: [], posts: [] }
  let failures = 0
  await page.route(
    (url) => url.pathname === RIGHTS_API,
    async (route) => {
      const request: Request = route.request()
      if (request.method() === 'POST') {
        const body = request.postDataJSON() as { permission: string; action: string; repository: string; actor: string }
        seen.posts.push(body)
        if ((stub.postStatus ?? 200) >= 400 || body.permission === 'merge') {
          const status = stub.postStatus ?? 403
          await route.fulfill({
            status,
            contentType: 'application/problem+json',
            body: JSON.stringify(problem(status, 'SE-AGENT-RIGHT-REFUSED')),
          })
          return
        }
        await route.fulfill({
          status: 200,
          contentType: 'application/json',
          json: right(body.permission, body.action === 'grant'),
        })
        return
      }
      seen.rights.push(new URL(request.url()))
      if (stub.delayMs) await new Promise((resolve) => setTimeout(resolve, stub.delayMs))
      if (failures < (stub.failTimes ?? 0)) {
        failures += 1
        await route.fulfill({
          status: 503,
          contentType: 'application/problem+json',
          body: JSON.stringify(problem(503, 'WORK-UNAVAILABLE-01')),
        })
        return
      }
      await route.fulfill({ status: 200, contentType: 'application/json', json: stub.rights ?? grants() })
    },
  )
  await page.route(
    (url) => url.pathname === AUDIT_API,
    async (route) => {
      const url = new URL(route.request().url())
      seen.audits.push(url)
      const kind = url.searchParams.get('kind')
      const runId = url.searchParams.get(RUN_ID_PARAM)
      const offset = Number(url.searchParams.get('offset') ?? '0')
      let list = stub.entries ?? entries(3, 'run-recorded')
      if (kind) list = entries(4, kind)
      if (runId) list = entries(1, 'run-recorded', runId)
      const total = kind ? list.length : (stub.total ?? list.length)
      await route.fulfill({
        status: 200,
        contentType: 'application/json',
        json: { entries: list, total, offset, limit: 50 },
      })
    },
  )
  return seen
}

async function asEngineer(page: Page, stub: Stub = {}, query = ''): Promise<Seen> {
  await asPersona(page, 'U48')
  const seen = await serve(page, stub)
  await page.goto(`${ROUTE}${query}`)
  return seen
}

test.describe('S-F25-17 Agent rights', () => {
  for (const device of ['desktop', 'phone']) {
    test.describe(`on ${device}`, () => {
      test.beforeEach(async ({ page }) => {
        if (device === 'phone') await page.setViewportSize(PHONE)
      })

      test('Normal for U48 shows one row per permission, the toggles enabled and the audit trail', async ({ page }) => {
        const seen = await asEngineer(page)
        await expectState(page, SCREEN, 'normal')
        const rows = page.getByTestId('right-row')
        await expect(rows).toHaveCount(PERMISSIONS.length)
        for (const [index, permission] of PERMISSIONS.entries()) {
          await expect(rows.nth(index)).toHaveAttribute('data-permission', permission)
        }
        await expect(rows.first().getByTestId('right-toggle')).toBeChecked()
        await expect(page.getByTestId('right-row').nth(1).getByTestId('right-toggle')).not.toBeChecked()
        await expect(page.getByTestId('right-toggle').first()).toBeEnabled()
        await expect(page.getByTestId('save-rights')).toBeVisible()
        await expect(page.getByTestId('audit-entry')).toHaveCount(3)
        await expect(page.getByTestId('repository-input')).toHaveValue(REPOSITORY)
        expect(seen.rights.at(-1)?.searchParams.get('repository')).toBe(REPOSITORY)
        expect(seen.audits.at(-1)?.searchParams.get('offset')).toBe('0')
        expect(seen.audits.at(-1)?.searchParams.get('limit')).toBe('50')
      })

      test('Read-only for U47 shows disabled toggles, the banner and no save-rights', async ({ page }) => {
        await asPersona(page, 'U47')
        await serve(page)
        await page.goto(ROUTE)
        await expectState(page, SCREEN, 'read-only')
        await expect(page.getByTestId('read-only-banner')).toBeVisible()
        if (isEnglish()) await expect(page.getByTestId('read-only-banner')).toContainText('Maintainers read the rights.')
        await expect(page.getByTestId('right-row')).toHaveCount(PERMISSIONS.length)
        for (const toggle of await page.getByTestId('right-toggle').all()) await expect(toggle).toBeDisabled()
        await expect(page.getByTestId('save-rights')).toHaveCount(0)
        await expect(page.getByTestId('audit-entry')).toHaveCount(3)
      })

      test('Empty says Default rights and still shows the editor', async ({ page }) => {
        await asEngineer(page, { rights: [] })
        await expectState(page, SCREEN, 'empty')
        if (isEnglish()) await expect(page.getByText('Default rights')).toBeVisible()
        await expect(page.getByTestId('right-row')).toHaveCount(PERMISSIONS.length)
        for (const toggle of await page.getByTestId('right-toggle').all()) await expect(toggle).not.toBeChecked()
        await expect(page.getByTestId('save-rights')).toBeVisible()
      })

      test('Loading shows placeholder rows at once and a progress line when it lasts', async ({ page }) => {
        await asEngineer(page, { delayMs: 1500 })
        await expectState(page, SCREEN, 'loading')
        await expect(page.getByTestId('placeholder-row').first()).toBeVisible()
        await expect(page.getByTestId('loading-progress')).toBeVisible()
        await expectState(page, SCREEN, 'normal')
        await expect(page.getByTestId('placeholder-row')).toHaveCount(0)
      })

      test('Error shows the alert with Retry after one retry, and Retry loads the data', async ({ page }) => {
        const seen = await asEngineer(page, { failTimes: 2 })
        await expectState(page, SCREEN, 'error')
        expect(seen.rights.length).toBe(2)
        await expect(page.getByRole('alert')).toBeVisible()
        await page.getByRole('button', { name: /retry/i }).click()
        await expectState(page, SCREEN, 'normal')
        await expect(page.getByTestId('right-row')).toHaveCount(PERMISSIONS.length)
      })

      test('Offline shows the banner, keeps what is on screen and disables every action', async ({ page }) => {
        await asEngineer(page)
        await expectState(page, SCREEN, 'normal')
        await goOffline(page)
        await expectState(page, SCREEN, 'offline')
        await expect(page.getByTestId('offline-banner')).toBeVisible()
        await expect(page.getByTestId('right-row')).toHaveCount(PERMISSIONS.length)
        await expect(page.getByTestId('save-rights')).toBeDisabled()
        for (const toggle of await page.getByTestId('right-toggle').all()) await expect(toggle).toBeDisabled()
      })
    })
  }

  test('is reached from its menu item', async ({ page }) => {
    await asPersona(page, 'U48')
    await serve(page)
    await page.goto('/')
    await page.getByRole('link', { name: 'Agent rights' }).first().click()
    await expect(page).toHaveURL(new RegExp(`${ROUTE}$`))
    await expectState(page, SCREEN, 'normal')
  })

  test('A removed right POSTs a revoke by the hosting engineer and is applied', async ({ page }) => {
    const seen = await asEngineer(page)
    await expectState(page, SCREEN, 'normal')
    const row = page.locator('[data-testid="right-row"][data-permission="contents"]')
    await row.getByTestId('right-toggle').uncheck()
    await page.getByTestId('save-rights').click()
    await expect.poll(() => seen.posts.length).toBe(1)
    expect(seen.posts[0]).toEqual({
      repository: REPOSITORY,
      permission: 'contents',
      action: 'revoke',
      actor: 'hosting-engineer',
    })
    await expect(row.getByTestId('right-toggle')).not.toBeChecked()
    await expect(row.getByTestId('right-refused')).toHaveCount(0)
  })

  test('A granted right POSTs a grant by the hosting engineer', async ({ page }) => {
    const seen = await asEngineer(page)
    await expectState(page, SCREEN, 'normal')
    const row = page.locator('[data-testid="right-row"][data-permission="deploy"]')
    await row.getByTestId('right-toggle').check()
    await page.getByTestId('save-rights').click()
    await expect.poll(() => seen.posts.length).toBe(1)
    expect(seen.posts[0]).toEqual({
      repository: REPOSITORY,
      permission: 'deploy',
      action: 'grant',
      actor: 'hosting-engineer',
    })
    await expect(row.getByTestId('right-toggle')).toBeChecked()
  })

  test('Asking merge answers 403, shows right-refused and reverts the toggle', async ({ page }) => {
    const seen = await asEngineer(page)
    await expectState(page, SCREEN, 'normal')
    const row = page.locator('[data-testid="right-row"][data-permission="merge"]')
    await row.getByTestId('right-toggle').check()
    await page.getByTestId('save-rights').click()
    await expect.poll(() => seen.posts.length).toBe(1)
    expect(seen.posts[0]).toMatchObject({ permission: 'merge', action: 'grant', actor: 'hosting-engineer' })
    await expect(row.getByTestId('right-refused')).toBeVisible()
    if (isEnglish()) await expect(row.getByTestId('right-refused')).toHaveText(REFUSED_TEXT)
    await expect(row.getByTestId('right-toggle')).not.toBeChecked()
  })

  test('The audit trail shows the kind and the decision of each entry', async ({ page }) => {
    await asEngineer(page, { entries: [entry(1, 'right-refused'), entry(2, 'run-recorded')] })
    const rows = page.getByTestId('audit-entry')
    await expect(rows).toHaveCount(2)
    await expect(rows.first()).toHaveAttribute('data-kind', 'right-refused')
    await expect(rows.first()).toHaveAttribute('data-decision', 'refused')
    await expect(rows.nth(1)).toHaveAttribute('data-kind', 'run-recorded')
    await expect(rows.nth(1)).toHaveAttribute('data-decision', 'allowed')
  })

  test('Choosing the kind read sends kind=read and shows every read entry', async ({ page }) => {
    const seen = await asEngineer(page)
    await expectState(page, SCREEN, 'normal')
    const select = page.getByTestId('audit-kind')
    const options = await select.locator('option').evaluateAll((nodes) => nodes.map((node) => (node as HTMLOptionElement).value))
    for (const kind of KINDS) expect(options).toContain(kind)
    await select.selectOption('read')
    await expect.poll(() => seen.audits.at(-1)?.searchParams.get('kind')).toBe('read')
    const rows = page.getByTestId('audit-entry')
    await expect(rows).toHaveCount(4)
    for (const row of await rows.all()) await expect(row).toHaveAttribute('data-kind', 'read')
  })

  test('audit-next loads the next page of 50', async ({ page }) => {
    const seen = await asEngineer(page, { entries: entries(50, 'write'), total: 120 })
    await expect(page.getByTestId('audit-entry')).toHaveCount(50)
    await page.getByTestId('audit-next').click()
    await expect.poll(() => seen.audits.at(-1)?.searchParams.get('offset')).toBe('50')
    expect(seen.audits.at(-1)?.searchParams.get('limit')).toBe('50')
  })

  test('A run id in the address sends run_id and shows the run as Recorded', async ({ page }) => {
    const seen = await asEngineer(page, {}, '?run=run-7')
    await expectState(page, SCREEN, 'normal')
    expect(seen.audits.at(-1)?.searchParams.get(RUN_ID_PARAM)).toBe('run-7')
    const run = page.getByTestId('agent-run')
    await expect(run).toBeVisible()
    await expect(run).toContainText('run-7')
    await expect(run.getByTestId('state-badge')).toHaveAttribute('data-state', 'recorded')
    if (isEnglish()) await expect(run).toContainText('Recorded')
    await expect(page.getByTestId('audit-entry')).toHaveCount(1)
  })

  test('Without a run id the page shows no agent run', async ({ page }) => {
    await asEngineer(page)
    await expectState(page, SCREEN, 'normal')
    await expect(page.getByTestId('agent-run')).toHaveCount(0)
  })

  test('A run opened as U47 is read, never edited', async ({ page }) => {
    await asPersona(page, 'U47')
    await serve(page)
    await page.goto(`${ROUTE}?run=run-7`)
    await expectState(page, SCREEN, 'read-only')
    await expect(page.getByTestId('agent-run')).toContainText('run-7')
    await expect(page.getByTestId('save-rights')).toHaveCount(0)
  })

  test('A user without the role is sent home', async ({ page }) => {
    await asPersona(page, 'U13')
    await serve(page)
    await page.goto(ROUTE)
    await expect(page).toHaveURL(/notAllowed=1/)
  })
})
