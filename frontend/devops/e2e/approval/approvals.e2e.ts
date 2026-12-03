import type { Locator, Page } from '@playwright/test'
import { test, expect } from '../fixtures/test'
import { expectState, goOffline, isEnglish, PHONE, problem, stubWork } from '../fixtures/work'
import { asPersona } from '../agent-team/support/agentTeam'

// S-F25-12 Approvals: route /approvals/review, reads GET /v1/approvals/waiting,
// answers POST /v1/approvals/{ticketId}/approve and /refuse (UC-F25-12, BR-F25-07, BR-F25-16, BR-F25-17).

const ROOT = 's-f25-12'
const ROUTE = '/approvals/review'
const WAITING = '/v1/approvals/waiting'
const APPROVE = '/v1/approvals/atk-1/approve'
const REFUSE = '/v1/approvals/atk-1/refuse'
const VOTE_URL = 'https://github.com/gpbcom/SimpleERP/issues/731'

type Persona = 'U47' | 'U48'
type Checks = { state: 'run' | 'passed' | 'failed'; reportId: string } | null

function ticketOf(overrides: Record<string, unknown> = {}): Record<string, unknown> {
  return {
    id: 'atk-1',
    issue: '#731',
    title: 'Refused invoices lose their number',
    family: 'PRODUCT',
    approval: { id: 'apv-1', state: 'active' },
    specChecks: { state: 'passed', reportId: 'rep-1' },
    approvalLabel: false,
    boardStatus: 'Backlog',
    declined: false,
    vote: null,
    ...overrides,
  }
}

async function open(
  page: Page,
  persona: Persona = 'U47',
  items: Array<Record<string, unknown>> = [ticketOf()],
  query = '',
): Promise<void> {
  await asPersona(page, persona)
  await stubWork(page, WAITING, { body: { items } })
  await page.goto(`${ROUTE}${query}`)
}

function screenOf(page: Page): Locator {
  return page.getByTestId(ROOT)
}

function rowOf(page: Page): Locator {
  return screenOf(page).getByTestId('waiting-ticket').first()
}

function suite(device: 'desktop' | 'phone'): void {
  test.describe(`S-F25-12 Approvals on a ${device}`, () => {
    if (device === 'phone') {
      test.use({ viewport: PHONE })
    }

    test('Normal shows each waiting ticket with its issue, title and the Approval badge Active', async ({ page }) => {
      await open(page)
      await expectState(page, ROOT, 'normal')
      const row = rowOf(page)
      await expect(row).toHaveAttribute('data-ticket', '#731')
      await expect(row).toContainText('#731')
      await expect(row).toContainText('Refused invoices lose their number')
      await expect(row.getByTestId('state-badge')).toHaveAttribute('data-state', 'active')
      if (isEnglish()) {
        await expect(row.getByTestId('state-badge')).toContainText('Active')
      }
      await expect(row.getByTestId('spec-checks')).toHaveAttribute('data-state', 'passed')
      await expect(row.getByTestId('approve')).toBeEnabled()
      await expect(row.getByTestId('refuse')).toBeEnabled()
    })

    test('The ticket of the route query is marked as current', async ({ page }) => {
      await open(page, 'U47', [ticketOf(), ticketOf({ id: 'atk-2', issue: '#732' })], '?ticket=%23732')
      await expectState(page, ROOT, 'normal')
      await expect(screenOf(page).locator('[data-ticket="#732"]')).toHaveAttribute('aria-current', 'true')
      await expect(screenOf(page).locator('[data-ticket="#731"]')).not.toHaveAttribute('aria-current', 'true')
    })

    test('Empty says there is nothing to approve', async ({ page }) => {
      await open(page, 'U47', [])
      await expectState(page, ROOT, 'empty')
      await expect(screenOf(page).getByTestId('waiting-ticket')).toHaveCount(0)
      if (isEnglish()) {
        await expect(screenOf(page)).toContainText('Nothing to approve')
      }
    })

    test('Loading shows placeholder rows at once and the data within one second', async ({ page }) => {
      await asPersona(page, 'U47')
      await stubWork(page, WAITING, { body: { items: [ticketOf()] }, delayMs: 300 })
      await page.goto(ROUTE)
      await expectState(page, ROOT, 'loading')
      await expect(page.getByTestId('placeholder-row').first()).toBeVisible()
      await expect(screenOf(page)).toHaveAttribute('data-screen-state', 'normal', { timeout: 1000 })
    })

    test('A load longer than one second shows the progress line', async ({ page }) => {
      await asPersona(page, 'U47')
      await stubWork(page, WAITING, { body: { items: [ticketOf()] }, delayMs: 1500 })
      await page.goto(ROUTE)
      await expect(page.getByTestId('loading-progress')).toBeVisible()
      await expectState(page, ROOT, 'normal')
    })

    test('Error shows the alert after the retry fails and Retry reloads the queue', async ({ page }) => {
      await asPersona(page, 'U47')
      await stubWork(page, WAITING, { body: { items: [ticketOf()] }, failTimes: 2 })
      await page.goto(ROUTE)
      await expectState(page, ROOT, 'error')
      const alert = page.getByRole('alert')
      await expect(alert).toBeVisible()
      await alert.getByRole('button', { name: /retry/i }).click()
      await expectState(page, ROOT, 'normal')
      await expect(screenOf(page).getByTestId('waiting-ticket')).toHaveCount(1)
    })

    test('Read-only for a hosting engineer hides Approve and Refuse and shows the banner', async ({ page }) => {
      await open(page, 'U48')
      await expectState(page, ROOT, 'read-only')
      const banner = page.getByTestId('read-only-banner')
      await expect(banner).toBeVisible()
      if (isEnglish()) {
        await expect(banner).toContainText('Hosting engineers read the approvals.')
      }
      await expect(screenOf(page).getByTestId('waiting-ticket')).toHaveCount(1)
      await expect(screenOf(page).getByTestId('approve')).toHaveCount(0)
      await expect(screenOf(page).getByTestId('refuse')).toHaveCount(0)
    })

    test('Offline shows the banner, keeps the content and disables every action', async ({ page }) => {
      await open(page)
      await expectState(page, ROOT, 'normal')
      await goOffline(page)
      await expectState(page, ROOT, 'offline')
      await expect(page.getByTestId('offline-banner')).toBeVisible()
      await expect(rowOf(page)).toContainText('#731')
      for (const button of await screenOf(page).getByRole('button').all()) {
        await expect(button).toBeDisabled()
      }
    })

    test('Approve answers the board status Ready', async ({ page }) => {
      await open(page)
      await stubWork(page, APPROVE, { body: ticketOf({ approvalLabel: true, boardStatus: 'Ready' }) })
      await expectState(page, ROOT, 'normal')
      const request = page.waitForRequest((r) => new URL(r.url()).pathname === APPROVE && r.method() === 'POST')
      await rowOf(page).getByTestId('approve').click()
      expect((await request).postData()).toBeNull()
      await expect(rowOf(page).getByTestId('board-status')).toHaveAttribute('data-status', 'Ready')
    })

    test('Refuse shows the link to the public vote and removes the buttons', async ({ page }) => {
      await open(page)
      await stubWork(page, REFUSE, { body: ticketOf({ declined: true, vote: { id: 'vote-1', url: VOTE_URL } }) })
      await expectState(page, ROOT, 'normal')
      const request = page.waitForRequest((r) => new URL(r.url()).pathname === REFUSE && r.method() === 'POST')
      await rowOf(page).getByTestId('refuse').click()
      await request
      const link = rowOf(page).getByTestId('public-vote')
      await expect(link).toHaveAttribute('href', VOTE_URL)
      if (isEnglish()) {
        await expect(link).toContainText('Public vote')
      }
      await expect(rowOf(page).getByTestId('approve')).toHaveCount(0)
      await expect(rowOf(page).getByTestId('refuse')).toHaveCount(0)
    })

    for (const [name, checks] of [
      ['failing', { state: 'failed', reportId: 'rep-2' }],
      ['running', { state: 'run', reportId: 'rep-3' }],
      ['missing', null],
    ] as Array<[string, Checks]>) {
      test(`Approve is disabled and says it waits when the spec checks are ${name}`, async ({ page }) => {
        await open(page, 'U47', [ticketOf({ specChecks: checks })])
        await expectState(page, ROOT, 'normal')
        const row = rowOf(page)
        await expect(row.getByTestId('spec-checks')).toHaveAttribute('data-state', checks?.state ?? 'none')
        await expect(row.getByTestId('approve')).toBeDisabled()
        await expect(row.getByTestId('checks-waiting')).toBeVisible()
        if (isEnglish()) {
          await expect(row.getByTestId('checks-waiting')).toContainText('Waiting for the spec checks')
        }
      })
    }

    test('A refused action shows the error and keeps the ticket waiting', async ({ page }) => {
      await open(page)
      await stubWork(page, APPROVE, { status: 409, body: problem(409, 'APPROVAL-CHECKS-01') })
      await expectState(page, ROOT, 'normal')
      await rowOf(page).getByTestId('approve').click()
      await expect(screenOf(page).getByTestId('action-error')).toBeVisible()
      await expect(screenOf(page).getByTestId('action-error')).toHaveAttribute('role', 'alert')
      await expect(rowOf(page).getByTestId('approve')).toBeVisible()
      await expect(rowOf(page).getByTestId('board-status')).toHaveCount(0)
    })
  })
}

suite('desktop')
suite('phone')
