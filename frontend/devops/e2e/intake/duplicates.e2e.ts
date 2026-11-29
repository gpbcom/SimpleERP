import {
  aDuplicates,
  aProblem,
  aReadOnlyDuplicates,
  anUnsureDuplicates,
  PHONE_VIEWPORT,
  REQUEST_ID,
  SCREEN_ROUTE,
  standInDuplicatesApi,
} from '../fixtures/duplicatesApi'
import { test, expect } from '../fixtures/test'
import { textOf } from '../fixtures/texts'

// S-F25-04 Duplicates, route /requests/:requestId/duplicates, in every state of the screen page.
// The API is stood in with page.route (fixtures/duplicatesApi.ts).

const GET = `GET /v1/requests/${REQUEST_ID}/duplicates`
const FILE = `POST /v1/requests/${REQUEST_ID}/file`
const LINK_313 = `POST /v1/requests/${REQUEST_ID}/duplicates/313/link`
const LINK_309 = `POST /v1/requests/${REQUEST_ID}/duplicates/309/link`
const FIRST_TITLE = 'Invoices fail to send'

function similarity(value: number): RegExp {
  return new RegExp(`${Math.round(value * 100)}\\s?%|${value.toFixed(2)}`)
}

test.describe('S-F25-04 Duplicates', () => {
  test('Normal lists each candidate with its ticket, title, similarity and the badge Active', async ({ page }) => {
    await standInDuplicatesApi(page)
    await page.goto(SCREEN_ROUTE)
    await expect(page.getByRole('heading', { name: textOf('duplicates.title') })).toBeVisible()
    const first = page.getByRole('row').filter({ hasText: FIRST_TITLE })
    await expect(first).toBeVisible()
    await expect(first).toContainText('#313')
    await expect(first).toContainText(similarity(0.92))
    await expect(first.getByText(textOf('userFeature.state.active'), { exact: true })).toBeVisible()
    const second = page.getByRole('row').filter({ hasText: 'Emails of invoices are not delivered' })
    await expect(second).toContainText('#309')
    await expect(second).toContainText(similarity(0.71))
    await expect(first.getByRole('button', { name: textOf('duplicates.link') })).toBeEnabled()
    await expect(first.getByRole('button', { name: textOf('duplicates.file') })).toBeEnabled()
  })

  test('Empty says No duplicate and File as new files the request', async ({ page }) => {
    const api = await standInDuplicatesApi(page)
    api.respondEmpty()
    await page.goto(SCREEN_ROUTE)
    await expect(page.getByText(textOf('duplicates.empty'))).toBeVisible()
    await page.getByRole('button', { name: textOf('duplicates.file') }).click()
    await expect.poll(() => api.count(FILE)).toBe(1)
  })

  test('Loading shows placeholder rows at once, then the rows', async ({ page }) => {
    const api = await standInDuplicatesApi(page)
    api.respondLate(aDuplicates(), 600)
    await page.goto(SCREEN_ROUTE)
    await expect(page.getByRole('heading', { name: textOf('duplicates.title') })).toBeVisible()
    await expect(page.getByRole('table')).toHaveAttribute('aria-busy', 'true')
    await expect(page.getByRole('row').filter({ hasText: FIRST_TITLE })).toBeVisible()
    await expect(page.getByRole('table')).not.toHaveAttribute('aria-busy', 'true')
  })

  test('Loading longer than a second shows a progress line saying what loads', async ({ page }) => {
    const api = await standInDuplicatesApi(page)
    api.respondLate(aDuplicates(), 1500)
    await page.goto(SCREEN_ROUTE)
    await expect(page.getByRole('status').filter({ hasText: textOf('duplicates.loading') })).toBeVisible()
    await expect(page.getByRole('row').filter({ hasText: FIRST_TITLE })).toBeVisible()
  })

  test('Error shows the D122 banner after one retry and the page keeps what it showed', async ({ page }) => {
    const api = await standInDuplicatesApi(page)
    api.failLinkTimes(2, aProblem(), 503)
    await page.goto(SCREEN_ROUTE)
    const row = page.getByRole('row').filter({ hasText: FIRST_TITLE })
    await row.getByRole('button', { name: textOf('duplicates.link') }).click()
    await expect(page.getByRole('alert')).toContainText('DEVOPS-REQUEST-02')
    expect(api.count(LINK_313)).toBe(2)
    await expect(row).toBeVisible()
    await expect(row).toContainText(similarity(0.92))
  })

  test('Error on the first read shows the D122 banner after one retry', async ({ page }) => {
    const api = await standInDuplicatesApi(page)
    api.respondProblem(aProblem(), 503)
    await page.goto(SCREEN_ROUTE)
    await expect(page.getByRole('alert')).toContainText('DEVOPS-REQUEST-02')
    expect(api.count(GET)).toBe(2)
  })

  test('Read-only disables the actions of a linked candidate', async ({ page }) => {
    await standInDuplicatesApi(page, aReadOnlyDuplicates())
    await page.goto(SCREEN_ROUTE)
    const linkedRow = page.getByRole('row').filter({ hasText: '#313' })
    await expect(linkedRow.getByText(textOf('duplicates.linked'))).toBeVisible()
    await expect(linkedRow.getByRole('button', { name: textOf('duplicates.link') })).toBeDisabled()
    await expect(linkedRow.getByRole('button', { name: textOf('duplicates.file') })).toBeDisabled()
  })

  test('Read-only answer leaves no action enabled', async ({ page }) => {
    await standInDuplicatesApi(page, aReadOnlyDuplicates())
    await page.goto(SCREEN_ROUTE)
    await expect(page.getByRole('row').filter({ hasText: '#309' })).toBeVisible()
    const actions = new RegExp(`${textOf('duplicates.link')}|${textOf('duplicates.file')}`)
    const buttons = page.getByRole('button', { name: actions })
    expect(await buttons.count()).toBeGreaterThan(0)
    for (const button of await buttons.all()) {
      await expect(button).toBeDisabled()
    }
  })

  test('Offline shows the banner, keeps the rows and disables every action', async ({ page, context }) => {
    const api = await standInDuplicatesApi(page)
    await page.setViewportSize(PHONE_VIEWPORT)
    await page.goto(SCREEN_ROUTE)
    const row = page.getByRole('row').filter({ hasText: FIRST_TITLE })
    await expect(row).toBeVisible()
    const before = api.calls.length
    await context.setOffline(true)
    await expect(page.getByText(textOf('connection.lost'))).toBeVisible()
    await expect(row).toBeVisible()
    const actions = new RegExp(`${textOf('duplicates.link')}|${textOf('duplicates.file')}`)
    const buttons = page.getByRole('button', { name: actions })
    expect(await buttons.count()).toBeGreaterThan(0)
    for (const button of await buttons.all()) {
      await expect(button).toBeDisabled()
    }
    expect(api.calls.length).toBe(before)
  })

  test('Link as a voice sends the link call, shows Linked and files nothing', async ({ page }) => {
    const api = await standInDuplicatesApi(page)
    await page.goto(SCREEN_ROUTE)
    const row = page.getByRole('row').filter({ hasText: '#313' })
    await row.getByRole('button', { name: textOf('duplicates.link') }).click()
    await expect.poll(() => api.count(LINK_313)).toBe(1)
    await expect(row.getByText(textOf('duplicates.linked'))).toBeVisible()
    expect(api.count(LINK_309)).toBe(0)
    expect(api.count(FILE)).toBe(0)
  })

  test('An unsure candidate shows the unsure notice and both actions for the maintainer', async ({ page }) => {
    await standInDuplicatesApi(page, anUnsureDuplicates())
    await page.goto(SCREEN_ROUTE)
    const row = page.getByRole('row').filter({ hasText: '#305' })
    await expect(row.getByText(textOf('duplicates.unsure'))).toBeVisible()
    await expect(row.getByRole('button', { name: textOf('duplicates.link') })).toBeEnabled()
    await expect(row.getByRole('button', { name: textOf('duplicates.file') })).toBeEnabled()
  })
})
