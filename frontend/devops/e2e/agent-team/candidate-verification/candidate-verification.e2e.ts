import { test, expect } from '../../fixtures/test'
import { asPersona, hold, PHONE, record, refuse, serve } from '../support/agentTeam'
import { screenTexts, sharedTexts, text } from '../support/texts'
import {
  BLOCKED_CHECK,
  CANDIDATE_COMMIT,
  EVIDENCE_OUTPUT,
  EVIDENCE_URL,
  FINDING,
  NEW_VERIFICATION_ID,
  passed,
  served,
  SIGNAL,
  stateRecord,
  VERIFICATION_ID,
  verification,
} from './candidate-verification.data'
import type { VerificationState } from './candidate-verification.data'

// S-F25-34 Candidate verification, persona U47: route /agent-team/verifications/:verificationId.
// The devops service is stood in with page.route (../support/agentTeam.ts): GET verifications/{id}.

const ROUTE = `/agent-team/verifications/${VERIFICATION_ID}`
const ENDPOINT = `verifications/${VERIFICATION_ID}`
const SHORT = CANDIDATE_COMMIT.slice(0, 7)

const ENTITY_STATES: Array<[string, VerificationState, string]> = [
  ['running', 'Running', 'badges.running'],
  ['checked', 'Checked', 'badges.checked'],
  ['changes requested', 'Changes requested', 'badges.changesRequested'],
  ['blocked', 'Blocked', 'badges.blocked'],
  ['passed', 'Passed', 'badges.passed'],
  ['superseded', 'Superseded', 'badges.superseded'],
]

function words(key: string): string {
  return text(screenTexts('candidateVerification'), `agentTeam.candidateVerification.${key}`)
}

test.describe('S-F25-34 Candidate verification', () => {
  test.beforeEach(async ({ page }) => {
    await asPersona(page, 'U47')
  })

  test('Normal shows the commit, the cycle, each check, the signals, the verdict and the findings', async ({ page }) => {
    await serve(page, ENDPOINT, served(verification()))
    await page.goto(ROUTE)
    await expect(page.getByText(SHORT).first()).toBeVisible()
    const table = page.getByRole('table')
    await expect(table).toContainText('Build')
    await expect(table).toContainText('build the images')
    await expect(table).toContainText('Acceptance 3 of 4')
    await expect(table).toContainText('e2e report')
    await expect(page.getByText(SIGNAL)).toBeVisible()
    await expect(page.getByText(/CHANGES_REQUESTED/).first()).toContainText(SHORT)
    await expect(page.getByText(FINDING.consequence)).toBeVisible()
    await expect(page.getByText(FINDING.correction)).toBeVisible()
    await expect(page.getByText(words('fields.verdict')).first()).toBeVisible()
  })

  test('Empty says no candidate commit exists yet and offers no check or action', async ({ page }) => {
    await serve(page, ENDPOINT, served(null))
    await page.goto(ROUTE)
    await expect(page.getByRole('table')).toHaveCount(0)
    await expect(page.getByRole('button', { name: words('actions.sendToRepair') })).toHaveCount(0)
    await expect(page.getByRole('button', { name: words('actions.openEvidence') })).toHaveCount(0)
    await expect(page.getByText(SHORT)).toHaveCount(0)
  })

  test('Loading shows the table as placeholders until the values arrive', async ({ page }) => {
    const release = await hold(page, ENDPOINT)
    await page.goto(ROUTE)
    await expect(page.locator('[aria-busy="true"]').first()).toBeVisible()
    await release(served(verification()))
    await expect(page.getByRole('table')).toContainText('Build')
    await expect(page.locator('[aria-busy="true"]')).toHaveCount(0)
  })

  test('Error follows D122 and shows the problem the service refused with', async ({ page }) => {
    await refuse(page, ENDPOINT, 'verification_unavailable', {}, { method: 'GET' })
    await page.goto(ROUTE)
    await expect(page.getByRole('alert')).toBeVisible()
    await expect(page.getByRole('table')).toHaveCount(0)
  })

  test('A Blocked check names what could not run and why', async ({ page }) => {
    await serve(page, ENDPOINT, served(stateRecord('Blocked')))
    await page.goto(ROUTE)
    const row = page.getByRole('row').filter({ hasText: BLOCKED_CHECK.name })
    await expect(row).toContainText(BLOCKED_CHECK.command)
    await expect(row).toContainText(BLOCKED_CHECK.evidence.label)
  })

  test('Read-only shows the values and the evidence with no action for a Passed verification', async ({ page }) => {
    await serve(page, ENDPOINT, served(passed()))
    await page.goto(ROUTE)
    await expect(page.getByRole('table')).toContainText('build.log')
    await expect(page.getByRole('button', { name: words('actions.sendToRepair') })).toHaveCount(0)
    await expect(page.getByRole('button', { name: words('actions.sendTheBlockersToTheMaintainer') })).toHaveCount(0)
  })

  test('Offline says the screen is not available offline and reloads it when the network is back', async ({
    page,
    context,
  }) => {
    await page.setViewportSize(PHONE)
    await serve(page, ENDPOINT, served(verification()))
    await page.goto(ROUTE)
    const shared = sharedTexts()
    await expect(page.getByText(text(shared, 'agentTeam.shared.desktopOnly')).first()).toBeVisible()
    await context.setOffline(true)
    await expect(page.getByText(text(shared, 'agentTeam.shared.offline')).first()).toBeVisible()
    await context.setOffline(false)
    await expect(page.getByText(text(shared, 'agentTeam.shared.offline')).first()).toBeHidden()
    await expect(page.getByText(text(shared, 'agentTeam.shared.desktopOnly')).first()).toBeVisible()
  })

  for (const [name, state, badge] of ENTITY_STATES) {
    test(`The ${name} verification shows its badge ${state}`, async ({ page }) => {
      await serve(page, ENDPOINT, served(stateRecord(state)))
      await page.goto(ROUTE)
      await expect(page.getByText(words(badge), { exact: true }).first()).toBeVisible()
      await expect(page.getByText(SHORT).first()).toBeVisible()
    })
  }

  test('At PHONE the screen asks to continue on a larger screen', async ({ page }) => {
    await page.setViewportSize(PHONE)
    await serve(page, ENDPOINT, served(verification()))
    await page.goto(ROUTE)
    await expect(page.getByRole('status').or(page.getByRole('alert')).first()).toBeVisible()
    await expect(page.getByRole('table')).toHaveCount(0)
  })

  test('A Passed verification names its exact commit and Copy full puts the 40 characters on the clipboard', async ({
    page,
    context,
  }) => {
    await context.grantPermissions(['clipboard-read', 'clipboard-write'])
    await serve(page, ENDPOINT, served(passed()))
    await page.goto(ROUTE)
    await expect(page.getByText(/PASS/).filter({ hasText: SHORT }).first()).toBeVisible()
    await expect(page.getByText(SHORT).first()).toBeVisible()
    await expect(page.locator(`[aria-label*="${CANDIDATE_COMMIT}"]`).first()).toBeAttached()
    await page.getByRole('button', { name: text(sharedTexts(), 'agentTeam.shared.copyFull') }).click()
    expect(await page.evaluate(() => navigator.clipboard.readText())).toBe(CANDIDATE_COMMIT)
  })

  test('A Superseded verification is read-only, offers no action and links to the verification of the new commit', async ({
    page,
  }) => {
    await serve(page, ENDPOINT, served(stateRecord('Superseded')))
    await page.goto(ROUTE)
    await expect(page.getByRole('button', { name: words('actions.sendToRepair') })).toHaveCount(0)
    await expect(page.getByRole('button', { name: words('actions.sendTheBlockersToTheMaintainer') })).toHaveCount(0)
    await expect(page.locator(`a[href$="/agent-team/verifications/${NEW_VERIFICATION_ID}"]`)).toBeVisible()
  })

  test('Send to repair appears after CHANGES_REQUESTED and posts to the repair endpoint', async ({ page }) => {
    await serve(page, ENDPOINT, served(verification()))
    await serve(page, `${ENDPOINT}/repair`, {}, { method: 'POST' })
    const posted = await record(page, `${ENDPOINT}/repair`)
    await page.goto(ROUTE)
    await page.getByRole('button', { name: words('actions.sendToRepair') }).click()
    await expect.poll(() => posted.length).toBe(1)
  })

  test('Send to repair is absent before a verdict', async ({ page }) => {
    await serve(page, ENDPOINT, served(stateRecord('Running')))
    await page.goto(ROUTE)
    await expect(page.getByRole('button', { name: words('actions.sendToRepair') })).toHaveCount(0)
  })

  test('Send the blockers to the maintainer appears when Blocked and posts send-blockers', async ({ page }) => {
    await serve(page, ENDPOINT, served(stateRecord('Blocked')))
    await serve(page, `${ENDPOINT}/send-blockers`, {}, { method: 'POST' })
    const posted = await record(page, `${ENDPOINT}/send-blockers`)
    await page.goto(ROUTE)
    await page.getByRole('button', { name: words('actions.sendTheBlockersToTheMaintainer') }).click()
    await expect.poll(() => posted.length).toBe(1)
  })

  test('Send the blockers to the maintainer appears when no repair cycle is left', async ({ page }) => {
    await serve(page, ENDPOINT, served(verification({ cycle: 2 })))
    await page.goto(ROUTE)
    await expect(page.getByRole('button', { name: words('actions.sendTheBlockersToTheMaintainer') })).toBeVisible()
  })

  test('Open evidence shows the raw output of the check', async ({ page }) => {
    await page.route(`**${EVIDENCE_URL}`, (route) => route.fulfill({ contentType: 'text/plain', body: EVIDENCE_OUTPUT }))
    await serve(page, ENDPOINT, served(verification()))
    await page.goto(ROUTE)
    await page
      .getByRole('row')
      .filter({ hasText: 'Acceptance 3 of 4' })
      .getByRole('button', { name: words('actions.openEvidence') })
      .click()
    await expect(page.getByText(EVIDENCE_OUTPUT)).toBeVisible()
  })
})
