import type { Page } from '@playwright/test'
import { test, expect } from '../../fixtures/test'
import { asPersona, hold, PHONE, record, refuse, serve } from '../support/agentTeam'
import { screenTexts, sharedTexts, text } from '../support/texts'
import {
  aHandoff,
  aHandoffIn,
  aPayload,
  aRefusedForAMissingCommit,
  aRefusedForAnotherRolesFile,
  ALL_STATES,
  CLEAR_BLOCKER_PATH,
  CONTRACT_ROUTE,
  COST_SO_FAR,
  FIRST_COMMIT,
  HANDOFF_PATH,
  HANDOFF_ROUTE,
  MISSING_COMMIT,
  OTHER_ROLE_FILE,
  SECOND_COMMIT,
  STARTING_COMMIT,
  STOP_RUN_PATH,
  TURNS,
} from './worker-handoff.data'
import type { Handoff, HandoffState } from './worker-handoff.data'

// S-F25-32 Worker handoff for U47: route /agent-team/handoffs/:handoffId, API served with page.route (K05 helpers).

const SHORT = 7
const DECISION = 'Raise the budget by two turns'
const READ_ONLY_STATES: HandoffState[] = ['Accepted', 'Integrated']
const FIELD_KEYS = ['worktree', 'branch', 'startingCommit', 'commits', 'changedFiles', 'checks', 'blockers']

function screen(key: string): string {
  return text(screenTexts('workerHandoff'), `agentTeam.workerHandoff.${key}`)
}

function badgeOf(state: HandoffState): string {
  return screen(`badges.${state.toLowerCase()}`)
}

async function open(page: Page, item: Handoff | null): Promise<void> {
  await asPersona(page, 'U47')
  await serve(page, HANDOFF_PATH, aPayload(item))
  await page.goto(HANDOFF_ROUTE)
}

async function expectHandoffShown(page: Page, item: Handoff): Promise<void> {
  await expect(page.getByText(badgeOf(item.state), { exact: true }).first()).toBeVisible()
  await expect(page.getByText(item.role).first()).toBeVisible()
  await expect(page.getByText(item.worktree).first()).toBeVisible()
  await expect(page.getByText(item.branch, { exact: true }).first()).toBeVisible()
  await expect(page.getByText(item.starting_commit.slice(0, SHORT)).first()).toBeVisible()
  for (const commit of item.commits) {
    await expect(page.getByText(commit.id.slice(0, SHORT)).first()).toBeVisible()
    await expect(page.getByText(commit.message).first()).toBeVisible()
  }
  for (const file of item.changed_files) await expect(page.getByText(file).first()).toBeVisible()
  for (const check of item.checks) {
    const row = page.getByRole('row').filter({ hasText: check.command })
    await expect(row).toContainText(check.name)
    await expect(row).toContainText(String(check.exit_code))
  }
}

async function expectNoEnabledAction(page: Page): Promise<void> {
  for (const key of ['actions.clearTheBlocker', 'actions.stopTheRun']) {
    await expect(page.getByRole('button', { name: screen(key), disabled: false })).toHaveCount(0)
  }
}

test.describe('S-F25-32 Worker handoff', () => {
  test('Normal: an accepted handoff shows its commits, files, checks and exit codes', async ({ page }) => {
    const item = aHandoff()
    await open(page, item)
    await expectHandoffShown(page, item)
    for (const key of FIELD_KEYS) {
      await expect(page.getByText(screen(`fields.${key}`), { exact: false }).first()).toBeVisible()
    }
    await expect(page.getByText(screen('actions.openTheContract')).first()).toBeVisible()
  })

  test('Empty: with no handoff yet the worker is still working, with its turns and cost', async ({ page }) => {
    await open(page, null)
    await expect(page.getByText(screen('empty.title'))).toBeVisible()
    await expect(page.getByText(String(TURNS)).first()).toBeVisible()
    await expect(page.getByText(COST_SO_FAR).first()).toBeVisible()
  })

  test('Loading: the headings and the table are placeholders until the values arrive', async ({ page }) => {
    await asPersona(page, 'U47')
    const release = await hold(page, HANDOFF_PATH)
    await page.goto(HANDOFF_ROUTE)
    await expect(page.locator('[aria-busy="true"]').first()).toBeVisible()
    await expect(page.getByText(aHandoff().branch, { exact: true })).toHaveCount(0)
    await release(aPayload(aHandoff()))
    await expect(page.getByText(aHandoff().branch, { exact: true }).first()).toBeVisible()
    await expect(page.locator('[aria-busy="true"]')).toHaveCount(0)
  })

  test('Error: a refused call shows the error message with its action', async ({ page }) => {
    await asPersona(page, 'U47')
    await refuse(page, HANDOFF_PATH, 'DEVOPS-HANDOFF-01', { handoff: aHandoff().worktree }, { status: 409 })
    await page.goto(HANDOFF_ROUTE)
    const banner = page.getByRole('alert').first()
    await expect(banner).toBeVisible()
    await expect(banner.getByRole('button').first()).toBeVisible()
  })

  for (const state of READ_ONLY_STATES) {
    test(`Read-only: an ${state.toLowerCase()} handoff shows its values and nothing editable`, async ({ page }) => {
      const item = aHandoffIn(state)
      await open(page, item)
      await expectHandoffShown(page, item)
      await expectNoEnabledAction(page)
      await expect(page.getByRole('textbox')).toHaveCount(0)
    })
  }

  test('Offline: the phone says the screen is not available offline', async ({ page }) => {
    await page.setViewportSize(PHONE)
    await open(page, aHandoff())
    const shared = sharedTexts()
    await expect(page.getByText(text(shared, 'agentTeam.shared.desktopOnly'))).toBeVisible()
    await page.context().setOffline(true)
    await page.evaluate(() => window.dispatchEvent(new Event('offline')))
    await expect(page.getByText(text(shared, 'agentTeam.shared.offline')).first()).toBeVisible()
    await expect(page.getByText(text(shared, 'agentTeam.shared.offlineWhy')).first()).toBeVisible()
    await page.context().setOffline(false)
    await page.evaluate(() => window.dispatchEvent(new Event('online')))
    await expect(page.getByText(text(shared, 'agentTeam.shared.offline'))).toHaveCount(0)
  })

  test('At the phone width the screen asks to continue on a larger screen', async ({ page }) => {
    await page.setViewportSize(PHONE)
    await open(page, aHandoff())
    await expect(page.getByText(text(sharedTexts(), 'agentTeam.shared.desktopOnly'))).toBeVisible()
    await expect(page.getByRole('button', { name: screen('actions.stopTheRun') })).toHaveCount(0)
  })

  for (const state of ALL_STATES) {
    test(`Entity state: a ${state.toLowerCase()} handoff shows the badge ${state}`, async ({ page }) => {
      const item = aHandoffIn(state)
      await open(page, item)
      await expectHandoffShown(page, item)
      if (state === 'Refused') await expect(page.getByText(item.reason ?? '')).toBeVisible()
      if (state === 'Blocked') await expect(page.getByText(item.blockers[0])).toBeVisible()
      if (state === 'Integrated' || state === 'Abandoned') await expectNoEnabledAction(page)
    })
  }

  test('A refused handoff listing 2 commits while its branch holds 3 names the missing commit in its reason', async ({
    page,
  }) => {
    const item = aRefusedForAMissingCommit()
    expect(item.commits.map((commit) => commit.id)).toEqual([FIRST_COMMIT, SECOND_COMMIT])
    expect(item.branch_commits).toEqual([FIRST_COMMIT, SECOND_COMMIT, MISSING_COMMIT])
    expect(item.starting_commit).toBe(STARTING_COMMIT)
    await open(page, item)
    await expect(page.getByText(badgeOf('Refused'), { exact: true }).first()).toBeVisible()
    await expect(page.getByText(screen('fields.reason')).first()).toBeVisible()
    await expect(page.getByText(item.reason ?? '')).toBeVisible()
    await expect(page.getByText(MISSING_COMMIT.slice(0, SHORT)).first()).toBeVisible()
  })

  test('A changed file of another role is named in the refusal', async ({ page }) => {
    const item = aRefusedForAnotherRolesFile()
    await open(page, item)
    await expect(page.getByText(badgeOf('Refused'), { exact: true }).first()).toBeVisible()
    await expect(page.getByText(item.reason ?? '')).toBeVisible()
    await expect(page.getByText(OTHER_ROLE_FILE).first()).toBeVisible()
  })

  test('Clear the blocker posts the decision, on a blocked handoff', async ({ page }) => {
    const posted = await record(page, CLEAR_BLOCKER_PATH)
    await open(page, aHandoffIn('Blocked'))
    await page.getByRole('button', { name: screen('actions.clearTheBlocker') }).click()
    await page.getByRole('textbox').first().fill(DECISION)
    await page.getByRole('button', { name: screen('actions.clearTheBlocker') }).last().click()
    await expect.poll(() => posted.length).toBe(1)
    expect(posted[0]).toMatchObject({ decision: DECISION })
  })

  for (const state of ALL_STATES.filter((candidate) => candidate !== 'Blocked')) {
    test(`Clear the blocker is not offered on a ${state.toLowerCase()} handoff`, async ({ page }) => {
      await open(page, aHandoffIn(state))
      await expect(page.getByRole('button', { name: screen('actions.clearTheBlocker'), disabled: false })).toHaveCount(0)
    })
  }

  test('Stop the run posts to the stop of its run', async ({ page }) => {
    const posted = await record(page, STOP_RUN_PATH)
    await open(page, aHandoffIn('Blocked'))
    await page.getByRole('button', { name: screen('actions.stopTheRun') }).click()
    await page.getByRole('button', { name: screen('actions.stopTheRun') }).last().click()
    await expect.poll(() => posted.length).toBe(1)
  })

  test('Open the contract goes to the contract of the handoff', async ({ page }) => {
    await open(page, aHandoff())
    await page
      .getByRole('link', { name: screen('actions.openTheContract') })
      .or(page.getByRole('button', { name: screen('actions.openTheContract') }))
      .click()
    await expect(page).toHaveURL(new RegExp(`${CONTRACT_ROUTE}$`))
  })

  test('Open the branch points to the branch of the worker', async ({ page }) => {
    const item = aHandoff()
    await open(page, item)
    await expect(page.getByRole('link', { name: screen('actions.openTheBranch') })).toHaveAttribute(
      'href',
      item.branch_url,
    )
  })
})
