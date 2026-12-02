import type { Page } from '@playwright/test'
import { test, expect } from '../../fixtures/test'
import { expectState, goOffline, isEnglish, PHONE, problem, stubWork } from '../../fixtures/work'

// S-F25-11 PRODUCT ticket: route /agent-tickets/:id, reads GET /v1/agent-tickets/:id.

const ID = 'atk-product-1'
const ROUTE = `/agent-tickets/${ID}`
const API = `/v1/agent-tickets/${ID}`
const ROOT = 's-f25-11'
const ISSUE_URL = 'https://github.com/gpbcom/SimpleERP/issues/731'
const PR_URL = 'https://github.com/gpbcom/SimpleERP/pull/412'
const TITLE = 'Refused invoices lose their number'

const TRIAGE = { severity: 'S2', priority: 'P1', targets: ['f08-sales', 'f12-invoicing'] }

function ticketOf(overrides: Record<string, unknown> = {}): Record<string, unknown> {
  return {
    id: ID,
    state: 'active',
    readOnly: false,
    issue: 731,
    title: TITLE,
    family: 'PRODUCT',
    approvalLabel: true,
    boardStatus: 'Backlog',
    links: [
      { label: 'Issue 731', url: ISSUE_URL },
      { label: 'Fix pull request 412', url: PR_URL },
    ],
    triage: null,
    ...overrides,
  }
}

async function open(page: Page, overrides: Record<string, unknown> = {}): Promise<void> {
  await stubWork(page, API, { body: ticketOf(overrides) })
  await page.goto(ROUTE)
}

test.describe('S-F25-11 PRODUCT ticket', () => {
  test('Normal on desktop shows the ticket with its links and its label', async ({ page }) => {
    await open(page)
    await expectState(page, ROOT, 'normal')
    const root = page.getByTestId(ROOT)
    await expect(root.getByText(TITLE).first()).toBeVisible()
    await expect(root.locator(`a[href="${ISSUE_URL}"]`).first()).toBeVisible()
    await expect(root.getByTestId('approval-label')).toHaveAttribute('data-on', 'true')
  })

  test('Normal on a phone shows the ticket with its links and its label', async ({ page }) => {
    await page.setViewportSize(PHONE)
    await open(page)
    await expectState(page, ROOT, 'normal')
    const root = page.getByTestId(ROOT)
    await expect(root.getByText(TITLE).first()).toBeVisible()
    await expect(root.locator(`a[href="${ISSUE_URL}"]`).first()).toBeVisible()
    await expect(root.getByTestId('approval-label')).toHaveAttribute('data-on', 'true')
  })

  test('The fix pull request is linked', async ({ page }) => {
    await open(page)
    await expect(page.getByTestId(ROOT).locator(`a[href="${PR_URL}"]`).first()).toBeVisible()
  })

  test('With the label on the board status shows Backlog even if the API says Ready', async ({ page }) => {
    await open(page, { approvalLabel: true, boardStatus: 'Ready' })
    await expect(page.getByTestId(ROOT).getByTestId('board-status')).toHaveAttribute('data-status', 'Backlog')
  })

  test('With triage done the severity, the priority and the targets show', async ({ page }) => {
    await open(page, { triage: TRIAGE })
    const root = page.getByTestId(ROOT)
    await expect(root.getByText('S2').first()).toBeVisible()
    await expect(root.getByText('P1').first()).toBeVisible()
    await expect(root.getByText('f08-sales').first()).toBeVisible()
    await expect(root.getByText('f12-invoicing').first()).toBeVisible()
  })

  test('With no triage none of its fields show', async ({ page }) => {
    await open(page, { triage: null })
    await expectState(page, ROOT, 'normal')
    const root = page.getByTestId(ROOT)
    await expect(root.getByText('f08-sales')).toHaveCount(0)
    await expect(root.getByText('f12-invoicing')).toHaveCount(0)
  })

  test('The ticket shows the Active badge', async ({ page }) => {
    await open(page)
    await expect(page.getByTestId(ROOT).getByTestId('state-badge')).toHaveAttribute('data-state', 'active')
  })

  test('No control approves in the console', async ({ page }) => {
    await open(page)
    const root = page.getByTestId(ROOT)
    await expect(root.getByRole('button', { name: /approve|ready/i })).toHaveCount(0)
    await expect(root.getByRole('checkbox')).toHaveCount(0)
    await expect(root.getByRole('switch')).toHaveCount(0)
  })

  test('Empty on a 404 says there is no ticket', async ({ page }) => {
    await stubWork(page, API, { status: 404, body: problem(404, 'not-found') })
    await page.goto(ROUTE)
    await expectState(page, ROOT, 'empty')
    if (isEnglish()) {
      await expect(page.getByTestId(ROOT).getByText('No ticket')).toBeVisible()
    }
  })

  test('Loading shows placeholders at once and the data within one second', async ({ page }) => {
    await stubWork(page, API, { body: ticketOf(), delayMs: 300 })
    await page.goto(ROUTE)
    await expectState(page, ROOT, 'loading')
    await expect(page.getByTestId('placeholder-row').first()).toBeVisible()
    await expect(page.getByTestId(ROOT)).toHaveAttribute('data-screen-state', 'normal', { timeout: 1000 })
  })

  test('A load longer than one second shows the progress line', async ({ page }) => {
    await stubWork(page, API, { body: ticketOf(), delayMs: 1500 })
    await page.goto(ROUTE)
    await expect(page.getByTestId('loading-progress')).toBeVisible()
    await expectState(page, ROOT, 'normal')
  })

  test('Error shows the alert with Retry after the one retry fails', async ({ page }) => {
    await stubWork(page, API, { body: ticketOf(), failTimes: 2 })
    await page.goto(ROUTE)
    await expectState(page, ROOT, 'error')
    const alert = page.getByRole('alert')
    await expect(alert).toBeVisible()
    await expect(alert.getByRole('button', { name: /retry/i })).toBeVisible()
  })

  test('A single failure is retried and the data shows', async ({ page }) => {
    await stubWork(page, API, { body: ticketOf(), failTimes: 1 })
    await page.goto(ROUTE)
    await expectState(page, ROOT, 'normal')
  })

  test('Retry reloads the ticket', async ({ page }) => {
    await stubWork(page, API, { body: ticketOf(), failTimes: 2 })
    await page.goto(ROUTE)
    await expectState(page, ROOT, 'error')
    await page.getByRole('alert').getByRole('button', { name: /retry/i }).click()
    await expectState(page, ROOT, 'normal')
  })

  test('Read-only shows the banner saying maintainers approve', async ({ page }) => {
    await open(page, { readOnly: true })
    await expectState(page, ROOT, 'read-only')
    const banner = page.getByTestId('read-only-banner')
    await expect(banner).toBeVisible()
    if (isEnglish()) {
      await expect(banner).toContainText(/maintainers approve/i)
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
    await expect(root.getByText(TITLE).first()).toBeVisible()
    for (const button of await root.getByRole('button').all()) {
      await expect(button).toBeDisabled()
    }
  })
})
