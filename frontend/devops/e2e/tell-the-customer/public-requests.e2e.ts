import type { Locator, Page } from '@playwright/test'
import { textOf } from '../fixtures/texts'
import { test, expect } from '../fixtures/test'

// S-F25-24 Public requests (U13 owner, U07 administrator), route /public-requests, FL-F25-05 step 5.
// Devops API (T1.26, v1) stood in with page.route:
//   GET    /v1/request-votes/public       the declined requests, anonymised ({ items, next_cursor, total, facets })
//   POST   /v1/request-votes              { request_id } -> 201 { request_id, state: 'counted', voted_at }
//   DELETE /v1/request-votes/{request_id} -> 204
//   GET    /v1/me                         { roles }
// Texts come from src/locales (textOf), under the keys publicRequests.* and connection.lost.

const ROUTE = '/public-requests'
const PHONE = { width: 390, height: 844 }
const THRESHOLD = 25
const FIRST_PAGE_MS = 1000
const COLUMNS = ['request', 'status', 'votes']
const COMPANY = 'Acme Bâtiment'
const PERSON = 'Marie Durand'

type Role = 'owner' | 'administrator' | 'employee'

interface PublicRow {
  request: number
  title: string
  reason: string
  votes: number
  voted: boolean
  declined_at: string
  status: string
  company?: string
  person?: string
}

interface StandIn {
  writes: string[]
  rows: PublicRow[]
}

interface Options {
  rows?: PublicRow[]
  roles?: Role[]
  gate?: Promise<void>
  refuseVote?: boolean
}

function aRow(overrides: Partial<PublicRow> = {}): PublicRow {
  return {
    request: 101,
    title: 'Export payslips to Silae',
    reason: 'custom need',
    votes: 26,
    voted: false,
    declined_at: '2026-11-20T09:00:00Z',
    status: 'declined',
    ...overrides,
  }
}

function twoRows(): PublicRow[] {
  return [
    aRow({ voted: true }),
    aRow({ request: 102, title: 'Kanban for purchases', reason: 'not planned', votes: 9 }),
  ]
}

async function standIn(page: Page, options: Options = {}): Promise<StandIn> {
  const stand: StandIn = { writes: [], rows: options.rows ?? twoRows() }
  await page.route('**/v1/me', (route) =>
    route.fulfill({ status: 200, contentType: 'application/json', json: { roles: options.roles ?? ['owner'] } }),
  )
  await page.route(
    (url) => url.pathname === '/v1/request-votes/public',
    async (route) => {
      if (options.gate) await options.gate
      await route.fulfill({
        status: 200,
        contentType: 'application/json',
        json: { items: stand.rows, next_cursor: null, total: stand.rows.length, facets: {} },
      })
    },
  )
  await page.route(
    (url) => url.pathname.startsWith('/v1/request-votes') && url.pathname !== '/v1/request-votes/public',
    async (route) => {
      const request = route.request()
      stand.writes.push(`${request.method()} ${new URL(request.url()).pathname}`)
      if (request.method() === 'POST') {
        if (options.refuseVote) {
          await route.fulfill({
            status: 409,
            contentType: 'application/problem+json',
            json: {
              type: 'about:blank',
              title: 'Your company has already voted',
              status: 409,
              detail: 'A company votes once on a request.',
              code: 'DEVOPS-VOTE-01',
              action: 'Withdraw your vote first.',
              reference: 'DEVOPS-VOTE-01',
            },
          })
          return
        }
        const id = (request.postDataJSON() as { request_id: number }).request_id
        const row = stand.rows.find((found) => found.request === id)
        if (row) {
          row.votes += 1
          row.voted = true
          if (row.votes > THRESHOLD) row.status = 'studied'
        }
        await route.fulfill({
          status: 201,
          contentType: 'application/json',
          json: { request_id: id, state: 'counted', voted_at: '2026-12-09T10:00:00Z' },
        })
        return
      }
      const id = Number(new URL(request.url()).pathname.split('/').pop())
      const row = stand.rows.find((found) => found.request === id)
      if (row) {
        row.votes -= 1
        row.voted = false
      }
      await route.fulfill({ status: 204 })
    },
  )
  return stand
}

function rowOf(page: Page, title: string): Locator {
  return page.getByRole('row').filter({ hasText: title })
}

test.describe('S-F25-24 Public requests', () => {
  test('Normal shows the declined requests with their reason and vote count', async ({ page }) => {
    await standIn(page)
    await page.goto(ROUTE)
    await expect(page.getByRole('heading', { level: 1, name: textOf('publicRequests.title') })).toBeVisible()
    for (const column of COLUMNS) {
      await expect(page.getByRole('columnheader', { name: textOf(`publicRequests.column.${column}`) })).toBeVisible()
    }
    const first = rowOf(page, 'Export payslips to Silae')
    await expect(first).toContainText(textOf('publicRequests.status.declined'))
    await expect(first).toContainText('custom need')
    await expect(first).toContainText('26')
    const second = rowOf(page, 'Kanban for purchases')
    await expect(second).toContainText('not planned')
    await expect(second).toContainText('9')
  })

  test('Anonymised: no company or person name appears even when the answer carries one (BR-F25-17)', async ({ page }) => {
    await standIn(page, { rows: [aRow({ company: COMPANY, person: PERSON })] })
    await page.goto(ROUTE)
    await expect(rowOf(page, 'Export payslips to Silae')).toBeVisible()
    const text = (await page.locator('body').innerText()) + (await page.content())
    expect(text).not.toContain(COMPANY)
    expect(text).not.toContain(PERSON)
  })

  test('Vote and withdraw change the count and swap the row action', async ({ page }) => {
    const stand = await standIn(page)
    await page.goto(ROUTE)
    const row = rowOf(page, 'Kanban for purchases')
    await row.getByRole('button', { name: textOf('publicRequests.action.vote') }).click()
    await expect(row).toContainText('10')
    expect(stand.writes).toContain('POST /v1/request-votes')
    await row.getByRole('button', { name: textOf('publicRequests.action.withdraw') }).click()
    await expect(row).toContainText('9')
    await expect(row.getByRole('button', { name: textOf('publicRequests.action.vote') })).toBeVisible()
    expect(stand.writes).toContain('DELETE /v1/request-votes/102')
  })

  test('Studied again: 26 votes against a threshold of 25 read "studied" in plain words', async ({ page }) => {
    await standIn(page, { rows: [aRow({ request: 103, title: 'Gantt view', reason: 'not planned', votes: 25 })] })
    await page.goto(ROUTE)
    const row = rowOf(page, 'Gantt view')
    await row.getByRole('button', { name: textOf('publicRequests.action.vote') }).click()
    await expect(row).toContainText('26')
    await expect(row).toContainText(textOf('publicRequests.status.studied'))
  })

  const STATES: Array<[string, string]> = [
    ['planned', 'Planned'],
    ['received', 'Received'],
    ['declined', 'Declined'],
    ['shipped', 'Shipped'],
  ]
  for (const [status, label] of STATES) {
    test(`Entity state E-F25-09 ${label} shows its badge`, async ({ page }) => {
      await standIn(page, { rows: [aRow({ status })] })
      await page.goto(ROUTE)
      const row = rowOf(page, 'Export payslips to Silae')
      await expect(row.getByText(textOf(`publicRequests.status.${status}`), { exact: true })).toBeVisible()
      if (status === 'shipped') {
        await expect(row.getByRole('button', { name: textOf('publicRequests.action.vote') })).toHaveCount(0)
      }
    })
  }

  test('Entity state E-F25-14 Counted shows the vote badge and Withdraw', async ({ page }) => {
    await standIn(page, { rows: [aRow({ voted: true })] })
    await page.goto(ROUTE)
    const row = rowOf(page, 'Export payslips to Silae')
    await expect(row.getByText(textOf('publicRequests.vote.counted'))).toBeVisible()
    await expect(row.getByRole('button', { name: textOf('publicRequests.action.withdraw') })).toBeVisible()
  })

  test('Entity state E-F25-14 Withdrawn shows the vote badge and Vote', async ({ page }) => {
    await standIn(page, { rows: [aRow({ voted: true })] })
    await page.goto(ROUTE)
    const row = rowOf(page, 'Export payslips to Silae')
    await row.getByRole('button', { name: textOf('publicRequests.action.withdraw') }).click()
    await expect(row.getByText(textOf('publicRequests.vote.withdrawn'))).toBeVisible()
    await expect(row.getByRole('button', { name: textOf('publicRequests.action.vote') })).toBeVisible()
  })

  test('Empty says "No declined request"', async ({ page }) => {
    await standIn(page, { rows: [] })
    await page.goto(ROUTE)
    await expect(page.getByText(textOf('publicRequests.empty'))).toBeVisible()
    await expect(page.getByRole('row').filter({ has: page.getByRole('cell') })).toHaveCount(0)
  })

  test('Loading shows placeholders, then the first page within 1 second (D408)', async ({ page }) => {
    let release: () => void = () => undefined
    const gate = new Promise<void>((resolve) => {
      release = resolve
    })
    await standIn(page, { gate })
    await page.goto(ROUTE)
    await expect(page.getByRole('heading', { level: 1, name: textOf('publicRequests.title') })).toBeVisible()
    await expect(page.getByRole('table')).toHaveAttribute('aria-busy', 'true')
    const started = Date.now()
    release()
    await expect(rowOf(page, 'Export payslips to Silae')).toBeVisible({ timeout: FIRST_PAGE_MS })
    expect(Date.now() - started).toBeLessThan(FIRST_PAGE_MS)
    await expect(page.getByRole('table')).not.toHaveAttribute('aria-busy', 'true')
  })

  test('Error: a second vote of the same company is refused with the D122 pattern', async ({ page }) => {
    await standIn(page, { refuseVote: true })
    await page.goto(ROUTE)
    await rowOf(page, 'Kanban for purchases')
      .getByRole('button', { name: textOf('publicRequests.action.vote') })
      .click()
    const alert = page.getByRole('alert')
    await expect(alert).toContainText(textOf('publicRequests.error.title'))
    await expect(alert).toContainText(textOf('publicRequests.error.why'))
    await expect(alert.getByRole('button')).toBeVisible()
    await expect(alert).toContainText('DEVOPS-VOTE-01')
    await expect(rowOf(page, 'Kanban for purchases')).toContainText('9')
  })

  test('Read-only: an employee reads the list with no Vote or Withdraw', async ({ page }) => {
    const stand = await standIn(page, { roles: ['employee'] })
    await page.goto(ROUTE)
    await expect(rowOf(page, 'Export payslips to Silae')).toBeVisible()
    await expect(page.getByRole('status').filter({ hasText: textOf('publicRequests.readOnly') })).toBeVisible()
    await expect(page.getByRole('button', { name: textOf('publicRequests.action.vote') })).toHaveCount(0)
    await expect(page.getByRole('button', { name: textOf('publicRequests.action.withdraw') })).toHaveCount(0)
    expect(stand.writes).toHaveLength(0)
  })

  test('Offline on a phone: the list stays, voting is disabled and a banner says so', async ({ page, context }) => {
    await page.setViewportSize(PHONE)
    const stand = await standIn(page)
    await page.goto(ROUTE)
    await expect(page.getByText('Kanban for purchases')).toBeVisible()
    await context.setOffline(true)
    await expect(
      page.getByRole('status').or(page.getByRole('alert')).filter({ hasText: textOf('connection.lost') }),
    ).toBeVisible()
    await expect(page.getByText('Kanban for purchases')).toBeVisible()
    await expect(page.getByRole('button', { name: textOf('publicRequests.action.vote'), disabled: false })).toHaveCount(0)
    expect(stand.writes).toHaveLength(0)
    await context.setOffline(false)
  })
})
