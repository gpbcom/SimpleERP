import type { Page } from '@playwright/test'
import { expect, test } from '../fixtures/test'
import { INVALID_REQUEST, SEND_FAILED, standInIntake, storedRequest } from '../fixtures/intakeApi'

// S-F25-02 Request a feature, in every state of its screen page and mock-ups (D120), against the real image.
// Contract with the view: a heading "Request a feature"; a textbox "Describe your need"; a textbox "Example"; a
// button "Send" that is disabled until the need is typed; a status "Received" after the send; placeholder rows
// `data-testid="placeholder-row"`.

const NEED = 'Let us split one invoice across two customers (insurer and tenant).'
const EXAMPLE = '70 % insurer, 30 % tenant.'
const PHONE = { width: 390, height: 844 }

function need(page: Page) {
  return page.getByRole('textbox', { name: 'Describe your need' })
}

function example(page: Page) {
  return page.getByRole('textbox', { name: 'Example' })
}

function send(page: Page) {
  return page.getByRole('button', { name: 'Send' })
}

function received(page: Page) {
  return page.getByRole('status').filter({ hasText: /received/i })
}

async function openAndType(page: Page): Promise<void> {
  await page.goto('/request-a-feature')
  await need(page).fill(NEED)
  await example(page).fill(EXAMPLE)
}

test.describe('S-F25-02 Request a feature', () => {
  test('normal, administrator on desktop: the need and its example are ready to send', async ({ page }) => {
    await standInIntake(page)
    await page.goto('/request-a-feature')
    await expect(page.getByRole('heading', { level: 1, name: 'Request a feature' })).toBeVisible()
    await expect(send(page)).toBeDisabled()
    await need(page).fill(NEED)
    await example(page).fill(EXAMPLE)
    await expect(need(page)).toHaveValue(NEED)
    await expect(example(page)).toHaveValue(EXAMPLE)
    await expect(send(page)).toBeEnabled()
  })

  test.describe('owner on a phone', () => {
    test.use({ viewport: PHONE })

    test('normal, owner on phone: the need and its example are ready to send', async ({ page }) => {
      await standInIntake(page)
      await openAndType(page)
      await expect(page.getByRole('heading', { level: 1, name: 'Request a feature' })).toBeVisible()
      await expect(send(page)).toBeEnabled()
    })

    test('offline, owner on phone: the banner shows, the form stays filled, Send is disabled and nothing is sent', async ({ page, context }) => {
      const intake = await standInIntake(page)
      await openAndType(page)
      await context.setOffline(true)
      const banner = page.getByRole('status').filter({ hasText: /Offline/ })
      await expect(banner).toBeVisible()
      await expect(banner).toContainText('Sending needs the network')
      await expect(need(page)).toHaveValue(NEED)
      await expect(example(page)).toHaveValue(EXAMPLE)
      await expect(send(page)).toBeDisabled()
      await context.setOffline(false)
      await expect(banner).toHaveCount(0)
      await expect(send(page)).toBeEnabled()
      expect(intake.attempts).toBe(0)
    })

    test('entity state E-F25-01 Active, owner on phone: the badge says Active and that no other state follows', async ({ page }) => {
      await standInIntake(page)
      await page.goto('/request-a-feature')
      await expect(page.getByRole('main').getByText('Bug or feature request')).toBeVisible()
      await expect(page.getByText('Active', { exact: true })).toBeVisible()
      await expect(page.getByText('No other state')).toBeVisible()
    })
  })

  test('empty: the screen is never empty, the form shows with its need empty', async ({ page }) => {
    await standInIntake(page)
    await page.goto('/request-a-feature')
    await expect(need(page)).toBeVisible()
    await expect(need(page)).toHaveValue('')
    await expect(example(page)).toHaveValue('')
  })

  test('loading: the title and placeholder rows show at once, then the request replaces them within 1 second', async ({ page }) => {
    await standInIntake(page, { readDelayMs: 300, stored: { kind: 'feature' } })
    await page.goto('/request-a-feature/REQ-0043')
    await expect(page.getByRole('heading', { level: 1, name: 'Request a feature' })).toBeVisible()
    await expect(page.getByTestId('placeholder-row').first()).toBeVisible()
    await expect(need(page)).toHaveValue(NEED, { timeout: 1000 })
    await expect(page.getByTestId('placeholder-row')).toHaveCount(0)
  })

  test('loading, slow: a progress line says that the request is loading when the answer is late', async ({ page }) => {
    await standInIntake(page, { readDelayMs: 2500, stored: { kind: 'feature' } })
    await page.goto('/request-a-feature/REQ-0043')
    await expect(page.getByTestId('placeholder-row').first()).toBeVisible()
    await expect(page.getByRole('status').filter({ hasText: /loading the request/i })).toBeVisible({ timeout: 2000 })
    await expect(need(page)).toHaveValue(NEED, { timeout: 5000 })
    await expect(page.getByRole('status').filter({ hasText: /loading the request/i })).toHaveCount(0)
  })

  test('error D122: a send that keeps failing shows a title, why, an action and a support reference, and keeps what was typed', async ({ page }) => {
    const intake = await standInIntake(page, { alwaysFail: SEND_FAILED })
    await openAndType(page)
    await send(page).click()
    const dialog = page.getByRole('alertdialog')
    await expect(dialog).toBeVisible({ timeout: 15000 })
    await expect(dialog.getByRole('heading')).toBeVisible()
    await expect(dialog.getByRole('button', { name: 'Try again' })).toBeVisible()
    await expect(dialog).toContainText('DEVOPS-INTAKE-01')
    await expect(dialog).not.toContainText('errors.devops_intake_01')
    expect(intake.attempts).toBeGreaterThanOrEqual(2)
    await expect(need(page)).toHaveValue(NEED)
    await expect(example(page)).toHaveValue(EXAMPLE)
  })

  test('error: a refused request keeps what was typed and offers to correct it', async ({ page }) => {
    await standInIntake(page, { alwaysFail: INVALID_REQUEST })
    await openAndType(page)
    await send(page).click()
    const dialog = page.getByRole('alertdialog')
    await expect(dialog).toContainText('It cannot be saved as it is.')
    await dialog.getByRole('button', { name: 'Correct it' }).click()
    await expect(dialog).toHaveCount(0)
    await expect(need(page)).toHaveValue(NEED)
  })

  test('a failed send is retried by the client before any message shows, then the need is received', async ({ page }) => {
    const intake = await standInIntake(page, { failFirst: 1 })
    await openAndType(page)
    await send(page).click()
    await expect(received(page)).toBeVisible({ timeout: 15000 })
    await expect(page.getByRole('alertdialog')).toHaveCount(0)
    expect(intake.attempts).toBe(2)
    expect(intake.posts).toHaveLength(1)
  })

  test('read-only: a sent request shows its need and its example and cannot be edited', async ({ page }) => {
    await standInIntake(page, { stored: { kind: 'feature' } })
    await page.goto('/request-a-feature/REQ-0043')
    await expect(page.getByText(/Read only/)).toBeVisible()
    await expect(need(page)).toHaveValue(NEED)
    await expect(example(page)).toHaveValue(EXAMPLE)
    await expect(need(page)).not.toBeEditable()
    await expect(example(page)).not.toBeEditable()
    await expect(send(page)).toBeDisabled()
  })

  test('entity state E-F25-01 Active, administrator on desktop: the badge says Active and that no other state follows', async ({ page }) => {
    await standInIntake(page)
    await page.goto('/request-a-feature')
    await expect(page.getByRole('main').getByText('Bug or feature request')).toBeVisible()
    await expect(page.getByText('Active', { exact: true })).toBeVisible()
    await expect(page.getByText('No other state')).toBeVisible()
    await expect(page.getByText('Every new bug or feature request starts as Active.')).toBeVisible()
  })

  test('entity state E-F25-01 Active, owner on desktop: the badge says Active and the fields are editable', async ({ page }) => {
    await standInIntake(page)
    await page.goto('/request-a-feature')
    await expect(page.getByText('Active', { exact: true })).toBeVisible()
    await expect(need(page)).toBeEditable()
  })

  test('a sent need shows the status received, in plain words, with its reference', async ({ page }) => {
    const intake = await standInIntake(page)
    await openAndType(page)
    await send(page).click()
    await expect(received(page)).toBeVisible()
    await expect(page.getByText('REQ-101')).toBeVisible()
    expect(intake.posts).toHaveLength(1)
    expect(intake.posts[0].request.kind).toBe('feature')
    expect(intake.posts[0].request.text).toBe(NEED)
    expect(intake.posts[0].examples).toEqual([EXAMPLE])
    expect(intake.posts[0].request.company).not.toBe('')
    expect(intake.posts[0].request.reporter).not.toBe('')
  })

  test('a sent need is read back from the service as a request of the feature kind', async ({ page }) => {
    const intake = await standInIntake(page, { stored: storedRequest('feature') })
    await page.goto('/request-a-feature/REQ-0043')
    await expect(need(page)).toHaveValue(NEED)
    expect(intake.reads).toEqual(['REQ-0043'])
  })
})
