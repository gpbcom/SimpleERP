import type { Page } from '@playwright/test'
import { test, expect } from '../../fixtures/test'
import { expectState, goOffline, isEnglish, PHONE, problem, stubWork } from '../../fixtures/work'

// S-F25-05 Study, route /study-notes/:id, reading GET /v1/study-notes/:id.

const ID = 'study-313'
const API = `/v1/study-notes/${ID}`
const ROUTE = `/study-notes/${ID}`
const SCREEN = 's-f25-05'

function aNote(overrides: Record<string, unknown> = {}): Record<string, unknown> {
  return {
    id: ID,
    state: 'recorded',
    readOnly: false,
    request: 'Let an invoice be split between two customers',
    specsRead: ['UC-F06-12 Invoice one customer per invoice', 'BR-F06-03 Invoice totals'],
    codeRead: ['backend/sales/src/erp_sales/service/invoices/invoice_service.py'],
    summary: 'The customer is a single field of the invoice, so a split needs a new rule.',
    notices: [],
    ...overrides,
  }
}

async function open(page: Page, overrides: Record<string, unknown> = {}): Promise<void> {
  await stubWork(page, API, { body: aNote(overrides) })
  await page.goto(ROUTE)
}

async function expectContent(page: Page): Promise<void> {
  const note = aNote()
  await expectState(page, SCREEN, 'normal')
  await expect(page.getByText(note.request as string).first()).toBeVisible()
  for (const spec of note.specsRead as string[]) await expect(page.getByText(spec).first()).toBeVisible()
  for (const file of note.codeRead as string[]) await expect(page.getByText(file).first()).toBeVisible()
  await expect(page.getByText(note.summary as string).first()).toBeVisible()
}

test.describe('S-F25-05 Study', () => {
  test('normal shows the request, the pages and files cited and the summary on desktop', async ({ page }) => {
    await open(page)
    await expectContent(page)
  })

  test('normal shows the request, the pages and files cited and the summary on a phone', async ({ page }) => {
    await page.setViewportSize(PHONE)
    await open(page)
    await expectContent(page)
  })

  test('the Recorded badge carries the recorded state', async ({ page }) => {
    await open(page)
    const badge = page.getByTestId('state-badge')
    await expect(badge).toHaveAttribute('data-state', 'recorded')
    if (isEnglish()) await expect(badge).toHaveText(/Recorded/i)
  })

  for (const notice of ['already possible', 'duplicate', 'conflict']) {
    test(`a ${notice} notice is told to the maintainer`, async ({ page }) => {
      const text = `This request looks like a ${notice} case.`
      await open(page, { notices: [text] })
      await expect(page.getByText(text)).toBeVisible()
    })
  }

  test('a 404 shows the empty state', async ({ page }) => {
    await stubWork(page, API, { status: 404, body: problem(404, 'WORK-NOT-FOUND-01') })
    await page.goto(ROUTE)
    await expectState(page, SCREEN, 'empty')
    if (isEnglish()) await expect(page.getByText('No study running')).toBeVisible()
  })

  test('loading shows placeholders at once and the data within one second of a 300 ms answer', async ({ page }) => {
    await stubWork(page, API, { body: aNote(), delayMs: 300 })
    await page.goto(ROUTE)
    await expectState(page, SCREEN, 'loading')
    await expect(page.getByTestId('placeholder-row').first()).toBeVisible()
    await expectState(page, SCREEN, 'normal')
    await expect(page.getByText(aNote().summary as string).first()).toBeVisible({ timeout: 1000 })
  })

  test('loading shows the progress line when the answer lasts 1500 ms', async ({ page }) => {
    await stubWork(page, API, { body: aNote(), delayMs: 1500 })
    await page.goto(ROUTE)
    await expect(page.getByTestId('loading-progress')).toBeVisible({ timeout: 1400 })
    await expectState(page, SCREEN, 'normal')
  })

  test('two failures show the alert with a Retry button', async ({ page }) => {
    await stubWork(page, API, { body: aNote(), failTimes: 2 })
    await page.goto(ROUTE)
    await expectState(page, SCREEN, 'error')
    await expect(page.getByRole('alert')).toBeVisible()
    await expect(page.getByRole('button', { name: /retry/i })).toBeVisible()
  })

  test('one failure is retried once and shows the data', async ({ page }) => {
    await stubWork(page, API, { body: aNote(), failTimes: 1 })
    await page.goto(ROUTE)
    await expectState(page, SCREEN, 'normal')
    await expect(page.getByRole('alert')).toHaveCount(0)
  })

  test('Retry reloads the study after the error', async ({ page }) => {
    await stubWork(page, API, { body: aNote(), failTimes: 2 })
    await page.goto(ROUTE)
    await expectState(page, SCREEN, 'error')
    await page.getByRole('button', { name: /retry/i }).click()
    await expectState(page, SCREEN, 'normal')
    await expect(page.getByText(aNote().summary as string).first()).toBeVisible()
  })

  test('read-only shows the banner when the note is read-only', async ({ page }) => {
    await open(page, { readOnly: true })
    await expectState(page, SCREEN, 'read-only')
    await expect(page.getByTestId('read-only-banner')).toBeVisible()
  })

  test('a writable note shows no read-only banner', async ({ page }) => {
    await open(page)
    await expectState(page, SCREEN, 'normal')
    await expect(page.getByTestId('read-only-banner')).toHaveCount(0)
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
    await expect(page.getByText(aNote().summary as string).first()).toBeVisible()
    for (const button of await page.getByRole('button').all()) await expect(button).toBeDisabled()
  })
})
