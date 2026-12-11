import type { Page, Route } from '@playwright/test'

import { textOf } from '../fixtures/texts'
import { test, expect } from '../fixtures/test'

// Stand-in of the devops API for S-F25-14, with the paths of the v1 routers of T1.26:
//   GET  /v1/request-statuses   the requests of the company with their status (a ListPage of RequestStatusItem)
//   POST /v1/request-votes      a vote on a declined request
// The comment of UC-F25-14 has no route in T1.26: the stand-in answers any write under /v1/request-* that is not a vote.

const SCREEN = '/my-requests'
const STATUSES_PATTERN = '**/v1/request-statuses?*'
const STATUSES_BARE_PATTERN = '**/v1/request-statuses'
const WRITES_PATTERN = /\/v1\/request-(statuses|comments)\b.*/
const VOTES_PATTERN = '**/v1/request-votes**'
const PHONE = { width: 390, height: 844 }
const DESKTOP = { width: 1280, height: 800 }
const LOAD_BUDGET_MS = 1000
const SLOW_MS = 600
const FOREIGN_NAMES = ['Globex Corporation', 'Initech Industries', 'Hank Scorpio']
const COMMENT = 'Could the export keep my column order?'

type Kind = 'bug' | 'feature'
type State = 'received' | 'studied' | 'planned' | 'shipped' | 'declined'

interface StatusItem {
  reference: string
  request: number | null
  kind: Kind
  status: State
  release: string | null
  reason: string | null
  changed_at: string
}

function anItem(overrides: Partial<StatusItem> = {}): StatusItem {
  return {
    reference: 'sub-0001',
    request: 313,
    kind: 'feature',
    status: 'received',
    release: null,
    reason: null,
    changed_at: '2026-12-01T09:30:00Z',
    ...overrides,
  }
}

function aPage(items: StatusItem[]): object {
  return { items, next_cursor: null, total: items.length }
}

function aProblem(): object {
  return {
    type: 'about:blank',
    title: 'errors.devops-request-01.title',
    status: 503,
    detail: 'errors.devops-request-01.why',
    code: 'DEVOPS-REQUEST-01',
    action: 'errors.devops-request-01.action',
    reference: 'DEVOPS-REQUEST-01',
  }
}

interface Stand {
  calls: string[]
  writes: string[]
  respondWith(items: StatusItem[]): void
  respondLate(items: StatusItem[], delayMs: number): void
  respondProblem(): void
}

async function standIn(page: Page): Promise<Stand> {
  const calls: string[] = []
  const writes: string[] = []
  let handler = (route: Route): Promise<void> =>
    route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify(aPage([])) })

  const stand: Stand = {
    calls,
    writes,
    respondWith: (items) => {
      handler = (route) =>
        route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify(aPage(items)) })
    },
    respondLate: (items, delayMs) => {
      handler = async (route) => {
        await new Promise((resolve) => setTimeout(resolve, delayMs))
        await route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify(aPage(items)) })
      }
    },
    respondProblem: () => {
      handler = (route) =>
        route.fulfill({ status: 503, contentType: 'application/problem+json', body: JSON.stringify(aProblem()) })
    },
  }

  const read = async (route: Route): Promise<void> => {
    const request = route.request()
    calls.push(`${request.method()} ${new URL(request.url()).pathname}`)
    await handler(route)
  }
  await page.route(STATUSES_PATTERN, read)
  await page.route(STATUSES_BARE_PATTERN, read)
  await page.route(WRITES_PATTERN, async (route) => {
    const request = route.request()
    if (request.method() === 'GET') return route.fallback()
    writes.push(`${request.method()} ${new URL(request.url()).pathname} ${request.postData() ?? ''}`)
    return route.fulfill({ status: 201, contentType: 'application/json', body: JSON.stringify({ comment: COMMENT }) })
  })
  await page.route(VOTES_PATTERN, async (route) => {
    const request = route.request()
    if (request.method() === 'GET') {
      return route.fulfill({
        status: 200,
        contentType: 'application/json',
        body: JSON.stringify({
          items: [{ reference: 'sub-9999', company: FOREIGN_NAMES[0], person: FOREIGN_NAMES[2] }],
          next_cursor: null,
          total: 1,
        }),
      })
    }
    writes.push(`${request.method()} ${new URL(request.url()).pathname}`)
    return route.fulfill({ status: 201, contentType: 'application/json', body: '{}' })
  })
  return stand
}

async function expectOnlyOwnNames(page: Page): Promise<void> {
  const body = page.locator('body')
  for (const name of FOREIGN_NAMES) {
    await expect(body).not.toContainText(name)
  }
}

async function expectEveryActionDisabled(page: Page): Promise<void> {
  const controls = page.locator('main button, main [role="button"], main textarea, main input')
  const count = await controls.count()
  for (let index = 0; index < count; index += 1) {
    await expect(controls.nth(index)).toBeDisabled()
  }
}

function rowOf(page: Page, reference: string): ReturnType<Page['locator']> {
  return page.locator(`[data-reference="${reference}"]`)
}

test.describe('S-F25-14 My requests', () => {
  let stand: Stand

  test.beforeEach(async ({ page }) => {
    await page.setViewportSize(DESKTOP)
    stand = await standIn(page)
  })

  test('Normal: each request shows its status in plain words', async ({ page }) => {
    stand.respondWith([
      anItem({ reference: 'sub-0001', status: 'received' }),
      anItem({ reference: 'sub-0002', request: 314, status: 'studied' }),
      anItem({ reference: 'sub-0003', request: 315, status: 'planned', release: '2027.1' }),
      anItem({ reference: 'sub-0004', request: 316, status: 'shipped', release: '2026.12' }),
      anItem({ reference: 'sub-0005', request: 317, status: 'declined', reason: 'Out of scope for the product.' }),
    ])
    await page.goto(SCREEN)
    await expect(page.getByRole('heading', { name: textOf('myRequests.title') })).toBeVisible()
    for (const [reference, state] of [
      ['sub-0001', 'received'],
      ['sub-0002', 'studied'],
      ['sub-0003', 'planned'],
      ['sub-0004', 'shipped'],
      ['sub-0005', 'declined'],
    ]) {
      await expect(rowOf(page, reference)).toContainText(textOf(`myRequests.status.${state}`))
    }
    await expectOnlyOwnNames(page)
  })

  test('E-F25-09 Planned: the badge reads Planned and the release is shown', async ({ page }) => {
    stand.respondWith([anItem({ status: 'planned', release: '2027.1' })])
    await page.goto(SCREEN)
    const row = rowOf(page, 'sub-0001')
    await expect(row.getByText(textOf('myRequests.status.planned'), { exact: true })).toBeVisible()
    await expect(row).toContainText(textOf('myRequests.release', { release: '2027.1' }))
  })

  test('E-F25-09 Received: the badge reads Received', async ({ page }) => {
    stand.respondWith([anItem({ status: 'received' })])
    await page.goto(SCREEN)
    await expect(rowOf(page, 'sub-0001').getByText(textOf('myRequests.status.received'), { exact: true })).toBeVisible()
  })

  test('E-F25-09 Shipped: the badge reads Shipped, the release is shown and the row is read-only', async ({ page }) => {
    stand.respondWith([anItem({ status: 'shipped', release: '2026.12' })])
    await page.goto(SCREEN)
    const row = rowOf(page, 'sub-0001')
    await expect(row.getByText(textOf('myRequests.status.shipped'), { exact: true })).toBeVisible()
    await expect(row).toContainText(textOf('myRequests.release', { release: '2026.12' }))
    await expect(row.getByRole('textbox')).toHaveCount(0)
  })

  test('E-F25-01 Active: a new request shows the badge Active', async ({ page }) => {
    stand.respondWith([anItem({ request: null, status: 'received' })])
    await page.goto(SCREEN)
    await expect(rowOf(page, 'sub-0001').getByText(textOf('myRequests.active'), { exact: true })).toBeVisible()
  })

  test('E-F25-09 Planned on a phone: the release stays visible', async ({ page }) => {
    await page.setViewportSize(PHONE)
    stand.respondWith([anItem({ status: 'planned', release: '2027.1' })])
    await page.goto(SCREEN)
    await expect(rowOf(page, 'sub-0001')).toContainText(textOf('myRequests.release', { release: '2027.1' }))
  })

  test('Declined: the reason and the vote are shown', async ({ page }) => {
    stand.respondWith([anItem({ status: 'declined', reason: 'Out of scope for the product.' })])
    await page.goto(SCREEN)
    const row = rowOf(page, 'sub-0001')
    await expect(row).toContainText(textOf('myRequests.status.declined'))
    await expect(row).toContainText('Out of scope for the product.')
    await expect(row.getByRole('button', { name: textOf('myRequests.vote') })).toBeVisible()
    await expectOnlyOwnNames(page)
  })

  test('Comment: a comment sent is added to the request', async ({ page }) => {
    stand.respondWith([anItem({ status: 'studied' })])
    await page.goto(SCREEN)
    const row = rowOf(page, 'sub-0001')
    await row.getByRole('textbox', { name: textOf('myRequests.comment.label') }).fill(COMMENT)
    await row.getByRole('button', { name: textOf('myRequests.comment.send') }).click()
    await expect(row).toContainText(COMMENT)
    expect(stand.writes.some((write) => write.startsWith('POST ') && write.includes(COMMENT))).toBe(true)
  })

  test('Empty: the screen says No request yet', async ({ page }) => {
    stand.respondWith([])
    await page.goto(SCREEN)
    await expect(page.getByText(textOf('myRequests.empty.title'))).toBeVisible()
  })

  test('Loading: the frame and titles show at once with placeholder rows, then the data within one second', async ({
    page,
  }) => {
    stand.respondLate([anItem({ status: 'received' })], SLOW_MS)
    const start = Date.now()
    await page.goto(SCREEN)
    await expect(page.getByRole('heading', { name: textOf('myRequests.title') })).toBeVisible()
    await expect(page.locator('[data-placeholder-row]').first()).toBeVisible()
    await expect(rowOf(page, 'sub-0001')).toBeVisible()
    expect(Date.now() - start).toBeLessThan(LOAD_BUDGET_MS + SLOW_MS)
    await expect(page.locator('[data-placeholder-row]')).toHaveCount(0)
  })

  test('Error: the D122 pattern shows with its action and reference, and what was typed stays', async ({ page }) => {
    stand.respondWith([anItem({ status: 'studied' })])
    await page.goto(SCREEN)
    const row = rowOf(page, 'sub-0001')
    const box = row.getByRole('textbox', { name: textOf('myRequests.comment.label') })
    await box.fill(COMMENT)
    stand.respondProblem()
    await page.getByRole('button', { name: textOf('myRequests.refresh') }).click()
    const alert = page.getByRole('alert')
    await expect(alert).toBeVisible()
    await expect(alert).toContainText('DEVOPS-REQUEST-01')
    await expect(alert.getByRole('button')).toBeVisible()
    await expect(box).toHaveValue(COMMENT)
  })

  test('Read-only: only the company requests show and nothing can be changed', async ({ page }) => {
    stand.respondWith([anItem({ status: 'shipped', release: '2026.12' })])
    await page.goto(SCREEN)
    await expect(page.getByText(textOf('myRequests.readOnly'))).toBeVisible()
    await expect(rowOf(page, 'sub-0001')).toBeVisible()
    await expect(page.getByRole('textbox')).toHaveCount(0)
    await expectEveryActionDisabled(page)
    await expectOnlyOwnNames(page)
    expect(stand.calls.every((call) => call.startsWith('GET '))).toBe(true)
  })

  test('Offline: the statuses stay readable, a banner says the connection is lost and the actions are disabled', async ({
    page,
    context,
  }) => {
    await page.setViewportSize(PHONE)
    stand.respondWith([anItem({ status: 'planned', release: '2027.1' })])
    await page.goto(SCREEN)
    await expect(rowOf(page, 'sub-0001')).toBeVisible()
    const before = stand.calls.length
    await context.setOffline(true)
    await expect(page.getByText(textOf('myRequests.offline.banner'))).toBeVisible()
    await expect(rowOf(page, 'sub-0001')).toContainText(textOf('myRequests.status.planned'))
    await expectEveryActionDisabled(page)
    expect(stand.calls.length).toBe(before)
    expect(stand.writes).toHaveLength(0)
    await context.setOffline(false)
  })
})
