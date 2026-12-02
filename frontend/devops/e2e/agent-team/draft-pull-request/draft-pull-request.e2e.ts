import type { Page } from '@playwright/test'
import { test, expect } from '../../fixtures/test'
import { asPersona, hold, PHONE, record, refuse, serve } from '../support/agentTeam'
import { screenTexts, text } from '../support/texts'
import {
  backendDraft,
  CHANGES_PATH,
  COMMIT,
  DRAFT_PATH,
  DRAFT_ROUTE,
  draftOf,
  envelope,
  FOLLOW_PATH,
  PULL_REQUEST_URL,
  VERIFICATION_ID,
} from './draft-pull-request.data'

// S-F25-36 Draft pull request: route /agent-team/runs/:runId/draft, U47 on desktop, U13 on a phone.
// The devops service is stood in with page.route (../support/agentTeam.ts).

const PROBLEM = 'The payroll firm cannot read the payslip export.'

function t(path: string, values?: Record<string, string>): string {
  return text(screenTexts('draftPullRequest'), `agentTeam.draftPullRequest.${path}`, values)
}

async function openAs(page: Page, persona: 'U47' | 'U13'): Promise<void> {
  await asPersona(page, persona)
  await page.goto(DRAFT_ROUTE)
}

test.describe('S-F25-36 Draft pull request', () => {
  test('Normal shows the draft with its head equal to the verified commit, the body sections and the GitHub CI apart', async ({
    page,
  }) => {
    await serve(page, DRAFT_PATH, envelope(draftOf()))
    await openAs(page, 'U47')
    await expect(page.getByText(t('badges.draft'), { exact: true })).toBeVisible()
    await expect(page.getByText('#57').first()).toBeVisible()
    await expect(page.getByText('Payslip export').first()).toBeVisible()
    for (const section of ['issueAndProblem', 'changes', 'acceptance', 'commands', 'knownLimits', 'howToReview']) {
      await expect(page.getByText(t(`sections.${section}`), { exact: true }).first()).toBeVisible()
    }
    await expect(page.getByText(PROBLEM)).toBeVisible()
    await expect(page.getByText('Start with the export rule, then the screen.')).toBeVisible()
    const ci = page.getByRole('region', { name: t('sections.githubCi') })
    await expect(ci).toContainText('Running, reported apart from the local checks')
    await expect(page.getByRole('link', { name: t('actions.openInGitHub') })).toHaveAttribute('href', PULL_REQUEST_URL)
  })

  test('Empty says that no draft exists yet because the candidate is being verified', async ({ page }) => {
    await serve(page, DRAFT_PATH, envelope(null))
    await openAs(page, 'U47')
    await expect(page.getByText(t('states.empty'))).toBeVisible()
    await expect(page.getByRole('link', { name: t('actions.openInGitHub') })).toHaveCount(0)
  })

  test('Loading shows the headings and the table as placeholders until the values arrive', async ({ page }) => {
    await asPersona(page, 'U47')
    const release = await hold(page, DRAFT_PATH)
    await page.goto(DRAFT_ROUTE)
    await expect(page.locator('[aria-busy="true"]').first()).toBeVisible()
    await expect(page.getByText(PROBLEM)).toHaveCount(0)
    await release(envelope(draftOf()))
    await expect(page.getByText(PROBLEM)).toBeVisible()
    await expect(page.locator('[aria-busy="true"]')).toHaveCount(0)
  })

  test('Error names a head that differs from the verified commit and does not open the draft', async ({ page }) => {
    await refuse(page, DRAFT_PATH, 'draft_head_differs_from_verified_commit', { head: 'a1b2c3d', verified: COMMIT })
    await openAs(page, 'U47')
    const alert = page.getByRole('alert')
    await expect(alert).toBeVisible()
    await expect(alert).toContainText('a1b2c3d')
    await expect(alert).toContainText(COMMIT)
    await expect(page.getByText(PROBLEM)).toHaveCount(0)
    await expect(page.getByRole('link', { name: t('actions.openInGitHub') })).toHaveCount(0)
  })

  test('Error names a missing section of the body and does not open the draft', async ({ page }) => {
    await refuse(page, DRAFT_PATH, 'draft_section_missing', { section: 'known_limits' })
    await openAs(page, 'U47')
    const alert = page.getByRole('alert')
    await expect(alert).toBeVisible()
    await expect(alert).toContainText('known_limits')
    await expect(page.getByRole('button', { name: t('actions.askForChanges') })).toHaveCount(0)
  })

  for (const state of ['merged', 'closed'] as const) {
    test(`Read-only shows a ${state} pull request with its body and results and offers no action`, async ({
      page,
    }) => {
      await serve(page, DRAFT_PATH, envelope(draftOf({ state })))
      await openAs(page, 'U47')
      await expect(page.getByText(PROBLEM)).toBeVisible()
      await expect(page.getByText('Part-time payslips use the old layout until ticket #320.')).toBeVisible()
      await expect(page.getByRole('button', { name: t('actions.askForChanges') })).toHaveCount(0)
      await expect(page.getByRole('link', { name: t('actions.openTheVerification') })).toHaveCount(0)
      await expect(page.getByRole('button', { name: t('actions.follow') })).toHaveCount(0)
    })
  }

  test('Offline on a phone shows the last status read with its date and Follow waits for the network', async ({
    page,
    context,
  }) => {
    await page.setViewportSize(PHONE)
    await serve(page, DRAFT_PATH, envelope(draftOf()))
    await openAs(page, 'U13')
    await expect(page.getByText(draftOf().plain_status)).toBeVisible()
    await context.setOffline(true)
    await page.evaluate(() => window.dispatchEvent(new Event('offline')))
    await expect(page.getByText(t('states.offline'))).toBeVisible()
    await expect(page.getByText(draftOf().plain_status)).toBeVisible()
    await expect(page.getByText(/2026|1 Dec|01\/12/).first()).toBeVisible()
    await expect(page.getByRole('button', { name: t('actions.follow') })).toBeDisabled()
    await context.setOffline(false)
  })

  test('The owner on a phone sees one card in plain words and Follow posts the follow request', async ({ page }) => {
    await page.setViewportSize(PHONE)
    await serve(page, DRAFT_PATH, envelope(draftOf()))
    await serve(page, FOLLOW_PATH, {}, { method: 'POST' })
    const posts = await record(page, FOLLOW_PATH)
    await openAs(page, 'U13')
    await expect(page.getByText('Payslip export').first()).toBeVisible()
    await expect(page.getByText(draftOf().plain_status)).toBeVisible()
    await expect(page.getByText(draftOf().changes)).toBeVisible()
    await expect(page.getByRole('img', { name: 'export screen, desktop' })).toBeVisible()
    await expect(page.getByText(COMMIT)).toHaveCount(0)
    await expect(page.getByText('build 0')).toHaveCount(0)
    await expect(page.getByRole('link', { name: t('actions.openInGitHub') })).toHaveCount(0)
    await page.getByRole('button', { name: t('actions.follow') }).click()
    await expect.poll(() => posts.length).toBe(1)
  })

  test('A FRONTEND ticket shows its specification screenshots', async ({ page }) => {
    await serve(page, DRAFT_PATH, envelope(draftOf()))
    await openAs(page, 'U47')
    await expect(page.getByText(t('sections.specification'), { exact: true })).toBeVisible()
    await expect(page.getByRole('img', { name: 'export screen, desktop' })).toBeVisible()
    await expect(page.getByRole('img', { name: 'export, phone' })).toBeVisible()
  })

  test('A non-FRONTEND ticket shows no specification screenshots section', async ({ page }) => {
    await serve(page, DRAFT_PATH, envelope(backendDraft()))
    await openAs(page, 'U47')
    await expect(page.getByText('Rounding of the net pay').first()).toBeVisible()
    await expect(page.getByText(t('sections.specification'), { exact: true })).toHaveCount(0)
    await expect(page.getByRole('img')).toHaveCount(0)
  })

  test('The head and the verified commit are shown equal', async ({ page }) => {
    await serve(page, DRAFT_PATH, envelope(draftOf()))
    await openAs(page, 'U47')
    await expect(page.getByText(COMMIT).first()).toBeVisible()
    expect(await page.getByText(COMMIT).count()).toBeGreaterThanOrEqual(2)
  })

  test('The screen offers no merge action', async ({ page }) => {
    await serve(page, DRAFT_PATH, envelope(draftOf()))
    await openAs(page, 'U47')
    await expect(page.getByRole('link', { name: t('actions.openInGitHub') })).toBeVisible()
    await expect(page.getByRole('button', { name: /merge/i })).toHaveCount(0)
    await expect(page.getByRole('link', { name: /merge/i })).toHaveCount(0)
  })

  test('Open the verification goes to the verification of the verified commit', async ({ page }) => {
    await serve(page, DRAFT_PATH, envelope(draftOf()))
    await openAs(page, 'U47')
    await page.getByRole('link', { name: t('actions.openTheVerification') }).click()
    await expect(page).toHaveURL(new RegExp(`/agent-team/verifications/${VERIFICATION_ID}$`))
  })

  test('Ask for changes posts the comment', async ({ page }) => {
    await serve(page, DRAFT_PATH, envelope(draftOf()))
    await serve(page, CHANGES_PATH, {}, { method: 'POST' })
    const posts = await record(page, CHANGES_PATH)
    await openAs(page, 'U47')
    await page.getByRole('button', { name: t('actions.askForChanges') }).click()
    await page.getByRole('textbox').fill('Please round the net pay to the cent.')
    await page.getByRole('button', { name: t('actions.askForChanges') }).last().click()
    await expect.poll(() => posts.length).toBe(1)
    expect(JSON.stringify(posts[0])).toContain('Please round the net pay to the cent.')
  })
})
