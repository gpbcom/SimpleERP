import type { Page, Route } from '@playwright/test'

import { textOf } from '../fixtures/texts'
import { test, expect } from '../fixtures/test'

// S-F25-15 Shipped, route /shipped/:request (UC-F25-15). The devops v1 API of T1.26 is stood in with page.route:
//   GET /v1/me                                  { roles }
//   GET /v1/request-statuses/notices            a ListPage of notices
//   PUT /v1/request-statuses/{request}/rating   { rating } -> 200 { request, company, rating, rated_at }, or a problem
// Texts come from src/locales (textOf), under the keys shipped.* and connection.lost.

const REQUEST = 313
const ROUTE = `/shipped/${REQUEST}`
const ME_PATTERN = '**/v1/me'
const NOTICES_PATTERN = '**/v1/request-statuses/notices*'
const RATING_PATTERN = /\/v1\/request-statuses\/\d+\/rating$/
const NOTICE_TEXT = 'Split invoices are in version 3.5. Open an invoice, then Split.'
const RELEASE = '3.5'
const PHONE = { width: 390, height: 844 }
const DESKTOP = { width: 1280, height: 800 }
const LOAD_BUDGET_MS = 1000
const SLOW_MS = 300

type Role = 'owner' | 'administrator' | 'employee'
type Status = 'received' | 'planned' | 'shipped'
type Reader = 'reporter' | 'voter'

interface Options {
  roles?: Role[]
  status?: Status
  reader?: Reader
  delayMs?: number
  fail?: boolean
  refuseRating?: boolean
}

interface Calls {
  rating: string[]
  writes: string[]
  notices: number
}

function aNotice(reader: Reader, status: Status): object {
  return {
    request: REQUEST,
    company: 'own-company',
    reporter: reader === 'reporter' ? 'reporter-7f3a' : null,
    channel: 'app',
    kind: 'shipped',
    status,
    release: RELEASE,
    reason: null,
    text: NOTICE_TEXT,
    ai_disclosed: true,
    factory_link: null,
    created_at: '2026-12-01T09:00:00Z',
  }
}

function aProblem(status: number, code: string): object {
  return {
    type: 'about:blank',
    title: `errors.${code.toLowerCase()}.title`,
    status,
    detail: `errors.${code.toLowerCase()}.why`,
    code,
    action: `errors.${code.toLowerCase()}.action`,
    reference: code,
  }
}

function json(route: Route, status: number, body: object): Promise<void> {
  const media = status >= 400 ? 'application/problem+json' : 'application/json'
  return route.fulfill({ status, body: JSON.stringify(body), contentType: media })
}

async function standIn(page: Page, options: Options = {}): Promise<Calls> {
  const { roles = ['owner'], status = 'shipped', reader = 'reporter', delayMs = 0, fail = false } = options
  const calls: Calls = { rating: [], writes: [], notices: 0 }
  await page.route(ME_PATTERN, (route) => json(route, 200, { roles }))
  await page.route(NOTICES_PATTERN, async (route) => {
    calls.notices += 1
    await new Promise((resolve) => setTimeout(resolve, delayMs))
    await (fail
      ? json(route, 503, aProblem(503, 'DEVOPS-REQUEST-01'))
      : json(route, 200, { items: [aNotice(reader, status)], next_cursor: null, total: 1, facets: {} }))
  })
  await page.route(RATING_PATTERN, async (route) => {
    const request = route.request()
    calls.rating.push(`${request.method()} ${request.postData() ?? ''}`)
    if (options.refuseRating) return json(route, 404, aProblem(404, 'DEVOPS-REQUEST-02'))
    const sent = JSON.parse(request.postData() ?? '{}') as { rating?: number }
    return json(route, 200, {
      request: REQUEST,
      company: 'own-company',
      rating: sent.rating ?? 0,
      rated_at: '2026-12-02T10:00:00Z',
    })
  })
  page.on('request', (request) => {
    if (request.method() !== 'GET' && !RATING_PATTERN.test(request.url())) {
      calls.writes.push(`${request.method()} ${request.url()}`)
    }
  })
  return calls
}

function noticeOf(page: Page): ReturnType<Page['locator']> {
  return page.locator(`[data-notice="${REQUEST}"]`)
}

test.describe('S-F25-15 Shipped', () => {
  test.beforeEach(async ({ page }) => {
    await page.setViewportSize(DESKTOP)
  })

  test('Normal: the reporter reads the shipped notice with its release and the AI disclosure', async ({ page }) => {
    await standIn(page, { reader: 'reporter' })
    await page.goto(ROUTE)
    await expect(page.getByRole('heading', { name: textOf('shipped.title') })).toBeVisible()
    const notice = noticeOf(page)
    await expect(notice).toContainText(NOTICE_TEXT)
    await expect(notice).toContainText(textOf('shipped.release', { release: RELEASE }))
    await expect(notice).toContainText(textOf('shipped.aiDisclosed'))
  })

  test('Normal: a voter reads the same shipped notice and has nothing to rate (UC-F25-15 2a)', async ({ page }) => {
    await standIn(page, { reader: 'voter' })
    await page.goto(ROUTE)
    const notice = noticeOf(page)
    await expect(notice).toContainText(NOTICE_TEXT)
    await expect(notice).toContainText(textOf('shipped.release', { release: RELEASE }))
    await expect(page.getByRole('radiogroup')).toHaveCount(0)
  })

  test('Normal: an administrator reads the notice and sees no Rate action', async ({ page }) => {
    await standIn(page, { roles: ['administrator'], reader: 'reporter' })
    await page.goto(ROUTE)
    await expect(noticeOf(page)).toContainText(NOTICE_TEXT)
    await expect(page.getByRole('radiogroup')).toHaveCount(0)
    await expect(page.getByRole('button', { name: textOf('shipped.rating.save') })).toHaveCount(0)
  })

  for (const rating of [1, 2, 3, 4, 5]) {
    test(`Rating: the owner rates ${rating}, the PUT carries it and the rating shows as saved`, async ({ page }) => {
      const calls = await standIn(page)
      await page.goto(ROUTE)
      const group = page.getByRole('radiogroup', { name: textOf('shipped.rating.label') })
      await expect(group).toBeVisible()
      await group.getByRole('radio', { name: String(rating), exact: true }).check()
      await page.getByRole('button', { name: textOf('shipped.rating.save') }).click()
      await expect(page.getByText(textOf('shipped.rating.saved'))).toBeVisible()
      expect(calls.rating).toEqual([`PUT ${JSON.stringify({ rating })}`])
    })
  }

  test('Rating: a 404 problem answer shows the D122 pattern and no saved text', async ({ page }) => {
    await standIn(page, { refuseRating: true })
    await page.goto(ROUTE)
    await page
      .getByRole('radiogroup', { name: textOf('shipped.rating.label') })
      .getByRole('radio', { name: '3', exact: true })
      .check()
    await page.getByRole('button', { name: textOf('shipped.rating.save') }).click()
    await expect(page.getByRole('alert')).toContainText('DEVOPS-REQUEST-02')
    await expect(page.getByText(textOf('shipped.rating.saved'))).toHaveCount(0)
  })

  for (const status of ['planned', 'received', 'shipped'] as const) {
    test(`Entity state: E-F25-09 ${status} reads its badge from the notice status`, async ({ page }) => {
      await standIn(page, { status })
      await page.goto(ROUTE)
      await expect(noticeOf(page).getByText(textOf(`shipped.status.${status}`), { exact: true })).toBeVisible()
    })
  }

  test('Empty: the screen is never empty, it opens from a shipped request', async ({ page }) => {
    await standIn(page)
    await page.goto(ROUTE)
    await expect(noticeOf(page)).toBeVisible()
    await expect(page.getByText(textOf('shipped.notFound'))).toHaveCount(0)
  })

  test('Loading: placeholder rows show at once and the notice replaces them within one second', async ({ page }) => {
    await standIn(page, { delayMs: SLOW_MS })
    const start = Date.now()
    await page.goto(ROUTE)
    await expect(page.getByRole('heading', { name: textOf('shipped.title') })).toBeVisible()
    await expect(page.locator('[data-placeholder-row]').first()).toBeVisible()
    await expect(noticeOf(page)).toBeVisible()
    expect(Date.now() - start).toBeLessThan(LOAD_BUDGET_MS + SLOW_MS)
    await expect(page.locator('[data-placeholder-row]')).toHaveCount(0)
  })

  test('Error: a problem answer shows the D122 pattern with its code and a button', async ({ page }) => {
    await standIn(page, { fail: true })
    await page.goto(ROUTE)
    const alert = page.getByRole('alert')
    await expect(alert).toBeVisible()
    await expect(alert).toContainText('DEVOPS-REQUEST-01')
    await expect(alert.getByRole('button')).toBeVisible()
  })

  test('Read-only: the notice has no field to edit and only the rating can be sent', async ({ page }) => {
    const calls = await standIn(page)
    await page.goto(ROUTE)
    await expect(noticeOf(page)).toBeVisible()
    await expect(page.getByText(textOf('shipped.readOnly'))).toBeVisible()
    await expect(page.getByRole('textbox')).toHaveCount(0)
    await expect(page.getByRole('combobox')).toHaveCount(0)
    expect(calls.rating).toHaveLength(0)
    expect(calls.writes).toHaveLength(0)
  })

  test('Offline: on a phone the notice stays readable, a banner shows, the rating is disabled and nothing is queued', async ({
    page,
    context,
  }) => {
    await page.setViewportSize(PHONE)
    const calls = await standIn(page)
    await page.goto(ROUTE)
    await expect(noticeOf(page)).toBeVisible()
    const before = calls.notices
    await context.setOffline(true)
    await expect(page.getByRole('status').filter({ hasText: textOf('connection.lost') })).toBeVisible()
    await expect(noticeOf(page)).toContainText(NOTICE_TEXT)
    await expect(page.getByRole('button', { name: textOf('shipped.rating.save') })).toBeDisabled()
    expect(calls.notices).toBe(before)
    expect(calls.rating).toHaveLength(0)
    expect(calls.writes).toHaveLength(0)
    await context.setOffline(false)
  })
})
