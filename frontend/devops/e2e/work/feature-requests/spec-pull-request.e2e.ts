import type { Page } from '@playwright/test'
import { test, expect } from '../../fixtures/test'
import { expectState, goOffline, isEnglish, PHONE, problem, stubWork } from '../../fixtures/work'

// S-F25-06 Spec pull request, route /agent-pull-requests/:id, reading GET /v1/agent-pull-requests/:id.

const ID = 'pr-318'
const API = `/v1/agent-pull-requests/${ID}`
const ROUTE = `/agent-pull-requests/${ID}`
const SCREEN = 's-f25-06'
const BRANCH = 'feature/split-invoice-spec'
const STATES = ['in-review', 'proposed', 'checked', 'open', 'waiting', 'declined']

type Change = { change: string; pages: string }
type Check = { name: string; passed: boolean }

function aPullRequest(overrides: Record<string, unknown> = {}): Record<string, unknown> {
  return {
    id: ID,
    state: 'in-review',
    readOnly: false,
    number: 318,
    repository: 'gpbcom/SimpleERP',
    branch: BRANCH,
    kind: 'spec',
    url: 'https://github.com/gpbcom/SimpleERP/pull/318',
    changes: [
      { change: 'New use case', pages: 'UC-F06-21 Split an invoice' },
      { change: 'New rule', pages: 'BR-F06-xx split percentages total 100 %' },
    ],
    checks: [
      { name: 'Spec ids unique', passed: true },
      { name: 'Links resolve', passed: true },
    ],
    tests: [],
    specCheckReport: null,
    ...overrides,
  }
}

async function open(page: Page, overrides: Record<string, unknown> = {}): Promise<void> {
  await stubWork(page, API, { body: aPullRequest(overrides) })
  await page.goto(ROUTE)
}

async function expectContent(page: Page): Promise<void> {
  const data = aPullRequest()
  await expectState(page, SCREEN, 'normal')
  await expect(page.getByText(BRANCH).first()).toBeVisible()
  for (const row of data.changes as Change[]) {
    await expect(page.getByText(row.change).first()).toBeVisible()
    await expect(page.getByText(row.pages).first()).toBeVisible()
  }
  for (const check of data.checks as Check[]) await expect(page.getByText(check.name).first()).toBeVisible()
}

test.describe('S-F25-06 Spec pull request', () => {
  test('normal shows the branch, the changes table and the checks on desktop', async ({ page }) => {
    await open(page)
    await expectContent(page)
  })

  test('normal shows the branch, the changes table and the checks on a phone', async ({ page }) => {
    await page.setViewportSize(PHONE)
    await open(page)
    await expectContent(page)
  })

  for (const state of STATES) {
    test(`the ${state} badge carries the ${state} state`, async ({ page }) => {
      await open(page, { state })
      await expect(page.getByTestId('state-badge')).toHaveAttribute('data-state', state)
    })
  }

  test('a failed check shows the work going back to the agent', async ({ page }) => {
    await open(page, { checks: [{ name: 'Links resolve', passed: false }] })
    await expect(page.getByText('Links resolve').first()).toBeVisible()
    if (isEnglish()) await expect(page.getByText(/back to the agent/i).first()).toBeVisible()
  })

  test('all checks passed shows the work going to review', async ({ page }) => {
    await open(page)
    await expectState(page, SCREEN, 'normal')
    if (isEnglish()) {
      await expect(page.getByText(/all checks passed|to review/i).first()).toBeVisible()
      await expect(page.getByText(/back to the agent/i)).toHaveCount(0)
    }
  })

  test('no button or link merges or deploys', async ({ page }) => {
    await open(page, { state: 'checked' })
    await expectState(page, SCREEN, 'normal')
    const actions = page.getByRole('button').or(page.getByRole('link'))
    await expect(actions.filter({ hasText: /merge|deploy/i })).toHaveCount(0)
  })

  test('a spec check report links to S-F25-23', async ({ page }) => {
    await open(page, { specCheckReport: { id: 'scr-9' } })
    await expect(page.locator('a[href$="/spec-check-reports/scr-9"]').first()).toBeVisible()
  })

  test('no spec check report shows no link to S-F25-23', async ({ page }) => {
    await open(page)
    await expectState(page, SCREEN, 'normal')
    await expect(page.locator('a[href*="/spec-check-reports/"]')).toHaveCount(0)
  })

  test('a 404 shows the empty state', async ({ page }) => {
    await stubWork(page, API, { status: 404, body: problem(404, 'WORK-NOT-FOUND-01') })
    await page.goto(ROUTE)
    await expectState(page, SCREEN, 'empty')
    if (isEnglish()) await expect(page.getByText('No pull request')).toBeVisible()
  })

  test('loading shows placeholders at once and the data within one second of a 300 ms answer', async ({ page }) => {
    await stubWork(page, API, { body: aPullRequest(), delayMs: 300 })
    await page.goto(ROUTE)
    await expectState(page, SCREEN, 'loading')
    await expect(page.getByTestId('placeholder-row').first()).toBeVisible()
    await expectState(page, SCREEN, 'normal')
    await expect(page.getByText(BRANCH).first()).toBeVisible({ timeout: 1000 })
  })

  test('loading shows the progress line when the answer lasts 1500 ms', async ({ page }) => {
    await stubWork(page, API, { body: aPullRequest(), delayMs: 1500 })
    await page.goto(ROUTE)
    await expect(page.getByTestId('loading-progress')).toBeVisible({ timeout: 1400 })
    await expectState(page, SCREEN, 'normal')
  })

  test('two failures show the alert with a Retry button', async ({ page }) => {
    await stubWork(page, API, { body: aPullRequest(), failTimes: 2 })
    await page.goto(ROUTE)
    await expectState(page, SCREEN, 'error')
    await expect(page.getByRole('alert')).toBeVisible()
    await expect(page.getByRole('button', { name: /retry/i })).toBeVisible()
  })

  test('one failure is retried once and shows the data', async ({ page }) => {
    await stubWork(page, API, { body: aPullRequest(), failTimes: 1 })
    await page.goto(ROUTE)
    await expectState(page, SCREEN, 'normal')
    await expect(page.getByRole('alert')).toHaveCount(0)
  })

  test('Retry reloads the pull request after the error', async ({ page }) => {
    await stubWork(page, API, { body: aPullRequest(), failTimes: 2 })
    await page.goto(ROUTE)
    await expectState(page, SCREEN, 'error')
    await page.getByRole('button', { name: /retry/i }).click()
    await expectState(page, SCREEN, 'normal')
  })

  test('read-only shows the banner when the record is read-only', async ({ page }) => {
    await open(page, { readOnly: true })
    await expectState(page, SCREEN, 'read-only')
    const banner = page.getByTestId('read-only-banner')
    await expect(banner).toBeVisible()
    if (isEnglish()) await expect(banner).toContainText('Maintainers comment. Agents write.')
  })

  test('offline on a phone shows the banner, keeps the content and disables the actions', async ({ page }) => {
    await page.setViewportSize(PHONE)
    await open(page)
    await expectState(page, SCREEN, 'normal')
    await goOffline(page)
    await expectState(page, SCREEN, 'offline')
    const banner = page.getByTestId('offline-banner')
    await expect(banner).toBeVisible()
    await expect(banner).toHaveAttribute('role', 'status')
    await expect(page.getByText(BRANCH).first()).toBeVisible()
    for (const button of await page.getByRole('button').all()) await expect(button).toBeDisabled()
  })
})
