import type { Page } from '@playwright/test'
import { asPersona } from '../agent-team/support/agentTeam'
import { test, expect } from '../fixtures/test'
import { expectState, goOffline, isEnglish, PHONE, problem, stubWork } from '../fixtures/work'

// S-F25-13 Revisions: route /revisions, reads GET /v1/revisions, sends POST /v1/revisions/{id}/comments.

const ROUTE = '/revisions'
const API = '/v1/revisions'
const ROOT = 's-f25-13'
const REVISION_ID = 'rev-412'
const COMMENT_API = `${API}/${REVISION_ID}/comments`
const PR_URL = 'https://github.com/gpbcom/SimpleERP/pull/412'
const TYPED = 'Please rename the export folder.'
const DESKTOP = { width: 1280, height: 800 }

type PullRequestState = 'in-review' | 'proposed' | 'checked' | 'open' | 'waiting' | 'declined'
type Persona = 'U47' | 'U13'
type Viewport = { name: string; size: { width: number; height: number } }

const VIEWPORTS: Viewport[] = [
  { name: 'desktop', size: DESKTOP },
  { name: 'phone', size: PHONE },
]

function revisionOf(overrides: Record<string, unknown> = {}, state: PullRequestState = 'open'): Record<string, unknown> {
  return {
    id: REVISION_ID,
    pullRequest: { number: 412, repository: 'gpbcom/SimpleERP', url: PR_URL, state },
    comments: [{ id: 'c-1', author: 'maintainer', body: 'Use the period in the file name.', at: '2026-12-01T09:00:00Z' }],
    rounds: [{ round: 1, at: '2026-12-01T10:00:00Z', checksPassed: false }],
    handedOver: false,
    ...overrides,
  }
}

async function open(page: Page, persona: Persona = 'U47', items: unknown[] = [revisionOf()]): Promise<void> {
  await asPersona(page, persona)
  await stubWork(page, API, { body: { items } })
  await page.goto(ROUTE)
}

async function answerComment(page: Page, status: number, body: unknown): Promise<unknown[]> {
  const sent: unknown[] = []
  await page.route(
    (url) => url.pathname === COMMENT_API,
    async (route) => {
      if (route.request().method() !== 'POST') {
        await route.fallback()
        return
      }
      sent.push(route.request().postDataJSON())
      await route.fulfill({
        status,
        contentType: status >= 400 ? 'application/problem+json' : 'application/json',
        body: JSON.stringify(body),
      })
    },
  )
  return sent
}

test.describe('S-F25-13 Revisions', () => {
  for (const { name, size } of VIEWPORTS) {
    test.describe(`on ${name}`, () => {
      test.beforeEach(async ({ page }) => {
        await page.setViewportSize(size)
      })

      test('Normal shows the pull request, its badge, the comments and the rounds', async ({ page }) => {
        await open(page)
        await expectState(page, ROOT, 'normal')
        const revision = page.getByTestId('revision')
        await expect(revision).toHaveAttribute('data-revision', REVISION_ID)
        await expect(revision.locator(`a[href="${PR_URL}"]`).first()).toContainText('412')
        await expect(revision.getByTestId('state-badge')).toHaveAttribute('data-state', 'open')
        await expect(revision.getByTestId('revision-comment')).toHaveCount(1)
        await expect(revision.getByTestId('revision-comment')).toContainText('Use the period in the file name.')
        await expect(revision.getByTestId('revision-round')).toHaveAttribute('data-checks', 'failed')
        await expect(page.getByTestId('comment-input')).toBeVisible()
        await expect(page.getByTestId('send-comment')).toBeDisabled()
      })

      test('Empty says no revision was asked', async ({ page }) => {
        await open(page, 'U47', [])
        await expectState(page, ROOT, 'empty')
        await expect(page.getByTestId('revision')).toHaveCount(0)
        if (isEnglish()) await expect(page.getByTestId(ROOT).getByText('No revision asked')).toBeVisible()
      })

      test('Loading shows placeholders at once and the data within one second', async ({ page }) => {
        await asPersona(page, 'U47')
        await stubWork(page, API, { body: { items: [revisionOf()] }, delayMs: 300 })
        await page.goto(ROUTE)
        await expectState(page, ROOT, 'loading')
        await expect(page.getByTestId('placeholder-row').first()).toBeVisible()
        await expect(page.getByTestId(ROOT)).toHaveAttribute('data-screen-state', 'normal', { timeout: 1000 })
      })

      test('Error shows the alert with Retry, and Retry reloads the revisions', async ({ page }) => {
        await asPersona(page, 'U47')
        await stubWork(page, API, { body: { items: [revisionOf()] }, failTimes: 2 })
        await page.goto(ROUTE)
        await expectState(page, ROOT, 'error')
        const alert = page.getByRole('alert')
        await expect(alert).toBeVisible()
        await expect(alert.getByRole('button', { name: /retry/i })).toBeVisible()
        await alert.getByRole('button', { name: /retry/i }).click()
        await expectState(page, ROOT, 'normal')
      })

      test('Read-only as the owner shows the banner and no comment form', async ({ page }) => {
        await open(page, 'U13')
        await expectState(page, ROOT, 'read-only')
        const banner = page.getByTestId('read-only-banner')
        await expect(banner).toBeVisible()
        if (isEnglish()) await expect(banner).toContainText('Customers read the revisions.')
        await expect(page.getByTestId('revision')).toHaveCount(1)
        await expect(page.getByTestId('comment-input')).toHaveCount(0)
        await expect(page.getByTestId('send-comment')).toHaveCount(0)
      })

      test('Offline shows the banner, keeps the content and disables sending', async ({ page }) => {
        await open(page)
        await expectState(page, ROOT, 'normal')
        await page.getByTestId('comment-input').fill(TYPED)
        await goOffline(page)
        await expectState(page, ROOT, 'offline')
        await expect(page.getByTestId('offline-banner')).toBeVisible()
        await expect(page.getByTestId('revision')).toBeVisible()
        await expect(page.getByTestId('send-comment')).toBeDisabled()
      })
    })
  }

  for (const state of ['in-review', 'proposed', 'checked', 'open', 'waiting', 'declined'] as PullRequestState[]) {
    test(`The ${state} pull request shows its badge`, async ({ page }) => {
      await page.setViewportSize(DESKTOP)
      await open(page, 'U47', [revisionOf({}, state)])
      await expect(page.getByTestId('revision').getByTestId('state-badge')).toHaveAttribute('data-state', state)
    })
  }

  test('A declined revision has no comment form', async ({ page }) => {
    await page.setViewportSize(DESKTOP)
    await open(page, 'U47', [revisionOf({}, 'declined')])
    await expect(page.getByTestId('revision')).toBeVisible()
    await expect(page.getByTestId('comment-input')).toHaveCount(0)
    await expect(page.getByTestId('send-comment')).toHaveCount(0)
  })

  test('A sent comment posts its body and the answer shows a new round with checks passed', async ({ page }) => {
    await page.setViewportSize(DESKTOP)
    const answer = revisionOf({
      comments: [
        { id: 'c-1', author: 'maintainer', body: 'Use the period in the file name.', at: '2026-12-01T09:00:00Z' },
        { id: 'c-2', author: 'maintainer', body: TYPED, at: '2026-12-02T09:00:00Z' },
      ],
      rounds: [
        { round: 1, at: '2026-12-01T10:00:00Z', checksPassed: false },
        { round: 2, at: '2026-12-02T10:00:00Z', checksPassed: true },
      ],
    })
    const sent = await answerComment(page, 200, answer)
    await open(page)
    await page.getByTestId('comment-input').fill(TYPED)
    await expect(page.getByTestId('send-comment')).toBeEnabled()
    await page.getByTestId('send-comment').click()
    await expect(page.getByTestId('revision-round')).toHaveCount(2)
    await expect(page.getByTestId('revision-round').nth(1)).toHaveAttribute('data-checks', 'passed')
    await expect(page.getByTestId('revision-comment')).toHaveCount(2)
    await expect(page.getByTestId('comment-input')).toHaveValue('')
    expect(sent).toEqual([{ body: TYPED }])
  })

  test('A revision handed over shows that the maintainer takes over', async ({ page }) => {
    await page.setViewportSize(DESKTOP)
    await open(page, 'U47', [revisionOf({ handedOver: true })])
    await expect(page.getByTestId('handed-over')).toBeVisible()
    if (isEnglish()) {
      await expect(page.getByTestId('handed-over')).toContainText('The agent cannot revise: the maintainer takes over.')
    }
  })

  test('A round with no checks yet shows as running', async ({ page }) => {
    await page.setViewportSize(DESKTOP)
    await open(page, 'U47', [revisionOf({ rounds: [{ round: 1, at: '2026-12-01T10:00:00Z', checksPassed: null }] })])
    await expect(page.getByTestId('revision-round')).toHaveAttribute('data-checks', 'running')
  })

  test('A refused send shows the action error and keeps the typed comment', async ({ page }) => {
    await page.setViewportSize(DESKTOP)
    await answerComment(page, 409, problem(409, 'DEVOPS-REVISION-HANDED-OVER'))
    await open(page)
    await page.getByTestId('comment-input').fill(TYPED)
    await page.getByTestId('send-comment').click()
    await expect(page.getByTestId('action-error')).toBeVisible()
    await expect(page.getByTestId('comment-input')).toHaveValue(TYPED)
  })

  test('The maintainer reaches Revisions from the menu', async ({ page }) => {
    test.skip(!isEnglish(), 'The menu label is checked in English only.')
    await page.setViewportSize(DESKTOP)
    await asPersona(page, 'U47')
    await stubWork(page, API, { body: { items: [revisionOf()] } })
    await page.goto('/')
    const item = page.getByRole('navigation').getByRole('link', { name: 'Revisions' })
    await expect(item).toBeVisible()
    await item.click()
    await expect(page).toHaveURL(/\/revisions$/)
    await expect(page.getByTestId(ROOT)).toBeVisible()
  })
})
