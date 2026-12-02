import type { Page } from '@playwright/test'
import { expect, test } from '../fixtures/test'
import {
  INVALID_REQUEST,
  REFUSED_BY_GITHUB,
  SEND_FAILED,
  solidPng,
  standInIntake,
  storedRequest,
  type CaseState,
} from '../fixtures/intakeApi'

// S-F25-01 Report a bug, in every state of its screen page and mock-ups (D120), against the real image.
// Contract with the view: a heading "Report a bug"; a textbox "Describe the bug"; a file input "Add a screenshot";
// a preview `role="img"` named "Screenshot preview" that is a canvas, on which a drag marks an area to hide, listed
// in a list named "Hidden areas"; a checkbox "This is a security problem"; a button "Send" that is disabled until
// the description is typed; a status "Received" after the send; placeholder rows `data-testid="placeholder-row"`.

const BUG_TEXT = 'Sending invoices by email fails since this morning.'
const PNG_SIGNATURE = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a])
const PHONE = { width: 390, height: 844 }

function description(page: Page) {
  return page.getByRole('textbox', { name: 'Describe the bug' })
}

function send(page: Page) {
  return page.getByRole('button', { name: 'Send' })
}

function received(page: Page) {
  return page.getByRole('status').filter({ hasText: /received/i })
}

async function openAndType(page: Page, text: string = BUG_TEXT): Promise<void> {
  await page.goto('/report-a-bug')
  await description(page).fill(text)
}

async function attachAndMask(page: Page, png: Buffer): Promise<void> {
  await page.getByLabel('Add a screenshot').setInputFiles({ name: 'screen.png', mimeType: 'image/png', buffer: png })
  const preview = page.getByRole('img', { name: 'Screenshot preview' })
  await expect(preview).toBeVisible()
  await preview.scrollIntoViewIfNeeded()
  const box = await preview.boundingBox()
  if (!box) throw new Error('The screenshot preview has no box.')
  await page.mouse.move(box.x + box.width * 0.2, box.y + box.height * 0.2)
  await page.mouse.down()
  await page.mouse.move(box.x + box.width * 0.6, box.y + box.height * 0.5, { steps: 5 })
  await page.mouse.up()
}

async function previewPixel(page: Page, x: number, y: number): Promise<number[]> {
  return page.getByRole('img', { name: 'Screenshot preview' }).evaluate((element, point) => {
    const canvas = element as HTMLCanvasElement
    const context = canvas.getContext('2d')
    if (!context) throw new Error('The preview has no 2d context.')
    const data = context.getImageData(Math.floor(point.x * canvas.width), Math.floor(point.y * canvas.height), 1, 1)
    return [data.data[0], data.data[1], data.data[2]]
  }, { x, y })
}

test.describe('S-F25-01 Report a bug', () => {
  test('normal: the form shows the title, the description and a Send button that waits for the description', async ({ page }) => {
    await standInIntake(page)
    await page.goto('/report-a-bug')
    await expect(page.getByRole('heading', { level: 1, name: 'Report a bug' })).toBeVisible()
    await expect(description(page)).toBeEditable()
    await expect(send(page)).toBeDisabled()
    await description(page).fill(BUG_TEXT)
    await expect(send(page)).toBeEnabled()
  })

  test('normal, administrator on desktop: a described bug with a masked screenshot is ready to send', async ({ page }) => {
    await standInIntake(page)
    await openAndType(page)
    await attachAndMask(page, solidPng(400, 300, [255, 255, 255]))
    await expect(description(page)).toHaveValue(BUG_TEXT)
    await expect(page.getByText('A masked screenshot is attached.')).toBeVisible()
    await expect(send(page)).toBeEnabled()
  })

  test.describe('owner on a phone', () => {
    test.use({ viewport: PHONE })

    test('normal, owner on phone: a described bug with a masked screenshot is ready to send', async ({ page }) => {
      await standInIntake(page)
      await openAndType(page)
      await attachAndMask(page, solidPng(400, 300, [255, 255, 255]))
      await expect(page.getByRole('heading', { level: 1, name: 'Report a bug' })).toBeVisible()
      await expect(page.getByText('A masked screenshot is attached.')).toBeVisible()
      await expect(send(page)).toBeEnabled()
    })

    test('entity state E-F25-01 Active, owner on phone: the badge says Active and that no other state follows', async ({ page }) => {
      await standInIntake(page)
      await page.goto('/report-a-bug')
      await expect(page.getByRole('main').getByText('Bug or feature request')).toBeVisible()
      await expect(page.getByText('Active', { exact: true })).toBeVisible()
      await expect(page.getByText('No other state')).toBeVisible()
    })
  })

  test('empty: the screen is never empty, the form shows with its description empty', async ({ page }) => {
    await standInIntake(page)
    await page.goto('/report-a-bug')
    await expect(description(page)).toBeVisible()
    await expect(description(page)).toHaveValue('')
    await expect(page.getByLabel('Add a screenshot')).toBeAttached()
  })

  test('loading: the title and placeholder rows show at once, then the report replaces them within 1 second', async ({ page }) => {
    await standInIntake(page, { readDelayMs: 300 })
    await page.goto('/report-a-bug/REQ-0042')
    await expect(page.getByRole('heading', { level: 1, name: 'Report a bug' })).toBeVisible()
    await expect(page.getByTestId('placeholder-row').first()).toBeVisible()
    await expect(page.getByText(BUG_TEXT)).toBeVisible({ timeout: 1000 })
    await expect(page.getByTestId('placeholder-row')).toHaveCount(0)
  })

  test('loading, slow: a progress line says that the report is loading when the answer is late', async ({ page }) => {
    await standInIntake(page, { readDelayMs: 2500 })
    await page.goto('/report-a-bug/REQ-0042')
    await expect(page.getByTestId('placeholder-row').first()).toBeVisible()
    await expect(page.getByRole('status').filter({ hasText: /loading the report/i })).toBeVisible({ timeout: 2000 })
    await expect(page.getByText(BUG_TEXT)).toBeVisible({ timeout: 5000 })
    await expect(page.getByRole('status').filter({ hasText: /loading the report/i })).toHaveCount(0)
  })

  test('error E1: a refused report says it cannot be saved as it is and keeps what was typed', async ({ page }) => {
    await standInIntake(page, { alwaysFail: INVALID_REQUEST })
    await openAndType(page)
    await send(page).click()
    const dialog = page.getByRole('alertdialog')
    await expect(dialog).toContainText('It cannot be saved as it is.')
    await expect(dialog.getByRole('button', { name: 'Cancel' })).toBeVisible()
    await dialog.getByRole('button', { name: 'Correct it' }).click()
    await expect(dialog).toHaveCount(0)
    await expect(description(page)).toHaveValue(BUG_TEXT)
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
    await expect(description(page)).toHaveValue(BUG_TEXT)
  })

  test('error D122: the refusal of the repository host is told in plain words, with its own support reference', async ({ page }) => {
    await standInIntake(page, { alwaysFail: REFUSED_BY_GITHUB })
    await openAndType(page)
    await send(page).click()
    const dialog = page.getByRole('alertdialog')
    await expect(dialog).toContainText('DEVOPS-INTAKE-02', { timeout: 15000 })
    await expect(dialog).not.toContainText('errors.devops_intake_02')
    await expect(description(page)).toHaveValue(BUG_TEXT)
  })

  test('a failed send is retried by the client before any message shows, then the bug is received', async ({ page }) => {
    const intake = await standInIntake(page, { failFirst: 1 })
    await openAndType(page)
    await send(page).click()
    await expect(received(page)).toBeVisible({ timeout: 15000 })
    await expect(page.getByRole('alertdialog')).toHaveCount(0)
    expect(intake.attempts).toBe(2)
    expect(intake.posts).toHaveLength(1)
    expect(intake.posts[0].request.text).toBe(BUG_TEXT)
  })

  test('read-only: a sent report shows its text and cannot be edited', async ({ page }) => {
    await standInIntake(page)
    await page.goto('/report-a-bug/REQ-0042')
    await expect(page.getByText(/Read only/)).toBeVisible()
    await expect(description(page)).toHaveValue(BUG_TEXT)
    await expect(description(page)).not.toBeEditable()
    await expect(send(page)).toBeDisabled()
  })

  test('offline: the banner shows, the form stays filled, Send is disabled and nothing is sent or queued', async ({ page, context }) => {
    const intake = await standInIntake(page)
    await openAndType(page)
    await context.setOffline(true)
    const banner = page.getByRole('status').filter({ hasText: /Offline/ })
    await expect(banner).toBeVisible()
    await expect(banner).toContainText('Sending needs the network')
    await expect(description(page)).toHaveValue(BUG_TEXT)
    await expect(send(page)).toBeDisabled()
    await context.setOffline(false)
    await expect(banner).toHaveCount(0)
    await expect(send(page)).toBeEnabled()
    expect(intake.attempts).toBe(0)
  })

  test('entity state E-F25-01 Active, administrator on desktop: the badge says Active and that no other state follows', async ({ page }) => {
    await standInIntake(page)
    await page.goto('/report-a-bug')
    await expect(page.getByRole('main').getByText('Bug or feature request')).toBeVisible()
    await expect(page.getByText('Active', { exact: true })).toBeVisible()
    await expect(page.getByText('No other state')).toBeVisible()
    await expect(page.getByText('Every new bug or feature request starts as Active.')).toBeVisible()
  })

  test('entity state E-F25-01 Active, owner on desktop: the badge says Active and the fields are editable', async ({ page }) => {
    await standInIntake(page)
    await page.goto('/report-a-bug')
    await expect(page.getByText('Active', { exact: true })).toBeVisible()
    await expect(description(page)).toBeEditable()
  })

  const CASES: { state: CaseState; badge: string; next: string[] }[] = [
    { state: 'reported', badge: 'Reported', next: ['Confirmed', 'Closed'] },
    { state: 'confirmed', badge: 'Confirmed', next: ['Fixed'] },
    { state: 'fixed', badge: 'Fixed', next: ['Disclosed'] },
    { state: 'closed', badge: 'Closed', next: [] },
  ]

  for (const entry of CASES) {
    test(`entity state E-F25-12 ${entry.badge}: the vulnerability case shows its badge and its next states`, async ({ page }) => {
      await standInIntake(page, {
        stored: storedRequest('bug', { reference: 'REQ-0050', private: true, text: null, case_state: entry.state }),
      })
      await page.goto('/report-a-bug/REQ-0050')
      await expect(page.getByText('Vulnerability case')).toBeVisible()
      await expect(page.getByText(entry.badge, { exact: true }).first()).toBeVisible()
      if (entry.next.length > 0) await expect(page.getByText('Next:')).toBeVisible()
      for (const name of entry.next) await expect(page.getByRole('button', { name })).toBeVisible()
      if (entry.state === 'closed') {
        await expect(page.getByText(/Read only: this vulnerability case is Closed/)).toBeVisible()
        await expect(description(page)).not.toBeEditable()
      }
    })
  }

  test('a sent bug shows the status received, in plain words, with its reference', async ({ page }) => {
    const intake = await standInIntake(page)
    await openAndType(page)
    await send(page).click()
    await expect(received(page)).toBeVisible()
    await expect(page.getByText('REQ-101')).toBeVisible()
    expect(intake.posts).toHaveLength(1)
    expect(intake.posts[0].request.kind).toBe('bug')
    expect(intake.posts[0].request.text).toBe(BUG_TEXT)
    expect(intake.posts[0].request.company).not.toBe('')
    expect(intake.posts[0].request.reporter).not.toBe('')
    expect(intake.posts[0].security).toBe(false)
  })

  test('a security problem marked by the customer is sent privately to the maintainers, with no public issue link', async ({ page }) => {
    const intake = await standInIntake(page)
    await openAndType(page, 'Anyone can read the invoices of another company.')
    await page.getByRole('checkbox', { name: 'This is a security problem' }).check()
    await send(page).click()
    await expect(page.getByText('Sent privately to the maintainers')).toBeVisible()
    expect(intake.posts[0].security).toBe(true)
    await expect(page.locator('a[href*="github.com"]')).toHaveCount(0)
    await expect(page.getByRole('main').getByRole('link', { name: /issue/i })).toHaveCount(0)
  })

  test('a report the intake answers as a possible vulnerability is told it was sent privately, with no public issue link', async ({ page }) => {
    const intake = await standInIntake(page)
    await openAndType(page, 'A vulnerability lets anyone download the invoices.')
    await send(page).click()
    await expect(page.getByText('Sent privately to the maintainers')).toBeVisible()
    expect(intake.reads).toContain('REQ-101')
    await expect(page.getByText('A vulnerability lets anyone download the invoices.', { exact: true })).toHaveCount(0)
    await expect(page.locator('a[href*="github.com"]')).toHaveCount(0)
    await expect(page.getByRole('main').getByRole('link', { name: /issue/i })).toHaveCount(0)
  })

  test('a screenshot with a marked area is sent as a different image from the file, and the preview shows the area masked', async ({ page }) => {
    const original = solidPng(400, 300, [255, 255, 255])
    const intake = await standInIntake(page)
    await openAndType(page)
    await attachAndMask(page, original)
    await expect(page.getByRole('list', { name: 'Hidden areas' }).getByRole('listitem')).toHaveCount(1)
    expect(await previewPixel(page, 0.4, 0.35)).toEqual([0, 0, 0])
    expect(await previewPixel(page, 0.9, 0.9)).toEqual([255, 255, 255])
    await send(page).click()
    await expect(received(page)).toBeVisible()
    const shot = intake.posts[0].screenshot
    expect(shot).toBeTruthy()
    const sent = Buffer.from(shot?.png_base64 ?? '', 'base64')
    expect(sent.subarray(0, 8).equals(PNG_SIGNATURE)).toBe(true)
    expect(sent.equals(original)).toBe(false)
    expect(shot?.regions).toHaveLength(1)
    expect(shot?.regions[0].width_px).toBeGreaterThan(0)
    expect(shot?.regions[0].height_px).toBeGreaterThan(0)
  })
})
