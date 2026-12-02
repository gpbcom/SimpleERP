import type { Page } from '@playwright/test'
import { test, expect } from '../../fixtures/test'
import { expectState, goOffline, isEnglish, PHONE, problem, stubWork } from '../../fixtures/work'

// S-F25-10 Fix pull request: route /agent-pull-requests/:id/fix, reads GET /v1/agent-pull-requests/:id.

const ID = 'apr-fix-1'
const ROUTE = `/agent-pull-requests/${ID}/fix`
const API = `/v1/agent-pull-requests/${ID}`
const ROOT = 's-f25-10'
const PR_URL = 'https://github.com/gpbcom/SimpleERP/pull/412'

type FixState = 'in-review' | 'proposed' | 'checked' | 'open' | 'waiting' | 'declined'
type Outcome = 'failed' | 'passed'
type FixTest = { name: string; beforeFix: Outcome; afterFix: Outcome | null }

const REPRODUCING: FixTest = {
  name: 'test_a_refused_invoice_keeps_its_number',
  beforeFix: 'failed',
  afterFix: 'passed',
}
const NOT_REPRODUCED: FixTest = {
  name: 'test_a_late_payment_is_flagged',
  beforeFix: 'passed',
  afterFix: 'passed',
}

function fixOf(overrides: Record<string, unknown> = {}): Record<string, unknown> {
  return {
    id: ID,
    state: 'proposed',
    readOnly: false,
    number: 412,
    repository: 'gpbcom/SimpleERP',
    branch: 'fix/invoice-number-gap',
    kind: 'fix',
    url: PR_URL,
    changes: [{ change: 'Keep the number of a refused invoice', pages: 'f08-sales/br-f08-12' }],
    checks: [
      { name: 'ruff', passed: true },
      { name: 'pytest', passed: true },
    ],
    tests: [REPRODUCING],
    specCheckReport: null,
    ...overrides,
  }
}

async function open(page: Page, overrides: Record<string, unknown> = {}): Promise<void> {
  await stubWork(page, API, { body: fixOf(overrides) })
  await page.goto(ROUTE)
}

test.describe('S-F25-10 Fix pull request', () => {
  test('Normal on desktop shows the failing test, the fix and the pull request', async ({ page }) => {
    await open(page)
    await expectState(page, ROOT, 'normal')
    const root = page.getByTestId(ROOT)
    await expect(root.getByText(REPRODUCING.name).first()).toBeVisible()
    await expect(root.getByText('fix/invoice-number-gap').first()).toBeVisible()
    await expect(root.getByText('Keep the number of a refused invoice').first()).toBeVisible()
    await expect(root.locator(`a[href="${PR_URL}"]`).first()).toBeVisible()
  })

  test('Normal on a phone shows the failing test, the fix and the pull request', async ({ page }) => {
    await page.setViewportSize(PHONE)
    await open(page)
    await expectState(page, ROOT, 'normal')
    const root = page.getByTestId(ROOT)
    await expect(root.getByText(REPRODUCING.name).first()).toBeVisible()
    await expect(root.getByText('fix/invoice-number-gap').first()).toBeVisible()
    await expect(root.getByText('Keep the number of a refused invoice').first()).toBeVisible()
  })

  test('A test that failed before the fix and passed after shows red then green', async ({ page }) => {
    test.skip(!isEnglish(), 'The words failed and passed are checked in English only.')
    await open(page)
    const row = page.getByTestId(ROOT).getByRole('row').filter({ hasText: REPRODUCING.name })
    await expect(row).toContainText(/failed[\s\S]*passed/i)
  })

  test('An open pull request shows it going to the maintainer for review', async ({ page }) => {
    test.skip(!isEnglish(), 'The review wording is checked in English only.')
    await open(page, { state: 'open' })
    await expect(page.getByTestId(ROOT).getByText(/review/i).first()).toBeVisible()
  })

  test('A test that passed before the fix shows the run stopped as not reproduced and offers no review', async ({
    page,
  }) => {
    test.skip(!isEnglish(), 'The not reproduced wording is checked in English only.')
    await open(page, { state: 'in-review', tests: [NOT_REPRODUCED] })
    const root = page.getByTestId(ROOT)
    await expect(root.getByText(/not reproduced/i).first()).toBeVisible()
    await expect(root.getByRole('link', { name: /review/i })).toHaveCount(0)
    await expect(root.getByRole('button', { name: /review/i })).toHaveCount(0)
  })

  for (const state of ['in-review', 'proposed', 'checked', 'open', 'waiting', 'declined'] as FixState[]) {
    test(`The ${state} pull request shows its badge`, async ({ page }) => {
      await open(page, { state })
      await expect(page.getByTestId(ROOT).getByTestId('state-badge')).toHaveAttribute('data-state', state)
    })
  }

  test('No button or link merges or deploys', async ({ page }) => {
    await open(page, { state: 'open' })
    const root = page.getByTestId(ROOT)
    await expect(root.getByRole('button', { name: /merge|deploy/i })).toHaveCount(0)
    await expect(root.getByRole('link', { name: /merge|deploy/i })).toHaveCount(0)
  })

  test('Empty on a 404 says there is no fix yet', async ({ page }) => {
    await stubWork(page, API, { status: 404, body: problem(404, 'not-found') })
    await page.goto(ROUTE)
    await expectState(page, ROOT, 'empty')
    if (isEnglish()) {
      await expect(page.getByTestId(ROOT).getByText('No fix yet')).toBeVisible()
    }
  })

  test('Loading shows placeholders at once and the data within one second', async ({ page }) => {
    await stubWork(page, API, { body: fixOf(), delayMs: 300 })
    await page.goto(ROUTE)
    await expectState(page, ROOT, 'loading')
    await expect(page.getByTestId('placeholder-row').first()).toBeVisible()
    await expect(page.getByTestId(ROOT)).toHaveAttribute('data-screen-state', 'normal', { timeout: 1000 })
  })

  test('A load longer than one second shows the progress line', async ({ page }) => {
    await stubWork(page, API, { body: fixOf(), delayMs: 1500 })
    await page.goto(ROUTE)
    await expect(page.getByTestId('loading-progress')).toBeVisible()
    await expectState(page, ROOT, 'normal')
  })

  test('Error shows the alert with Retry after the one retry fails', async ({ page }) => {
    await stubWork(page, API, { body: fixOf(), failTimes: 2 })
    await page.goto(ROUTE)
    await expectState(page, ROOT, 'error')
    const alert = page.getByRole('alert')
    await expect(alert).toBeVisible()
    await expect(alert.getByRole('button', { name: /retry/i })).toBeVisible()
  })

  test('A single failure is retried and the data shows', async ({ page }) => {
    await stubWork(page, API, { body: fixOf(), failTimes: 1 })
    await page.goto(ROUTE)
    await expectState(page, ROOT, 'normal')
  })

  test('Retry reloads the fix', async ({ page }) => {
    await stubWork(page, API, { body: fixOf(), failTimes: 2 })
    await page.goto(ROUTE)
    await expectState(page, ROOT, 'error')
    await page.getByRole('alert').getByRole('button', { name: /retry/i }).click()
    await expectState(page, ROOT, 'normal')
  })

  test('Read-only shows the banner saying maintainers merge', async ({ page }) => {
    await open(page, { readOnly: true })
    await expectState(page, ROOT, 'read-only')
    const banner = page.getByTestId('read-only-banner')
    await expect(banner).toBeVisible()
    if (isEnglish()) {
      await expect(banner).toContainText(/maintainers merge/i)
    }
  })

  test('Offline on a phone shows the banner, keeps the content and disables the actions', async ({ page }) => {
    await page.setViewportSize(PHONE)
    await open(page)
    await expectState(page, ROOT, 'normal')
    await goOffline(page)
    await expectState(page, ROOT, 'offline')
    await expect(page.getByTestId('offline-banner')).toBeVisible()
    const root = page.getByTestId(ROOT)
    await expect(root.getByText(REPRODUCING.name).first()).toBeVisible()
    for (const button of await root.getByRole('button').all()) {
      await expect(button).toBeDisabled()
    }
  })
})
