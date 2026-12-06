import { test, expect } from '../../fixtures/test'
import { asPersona, hold, PHONE, record, refuse, serve } from '../support/agentTeam'
import { screenTexts, sharedTexts, text } from '../support/texts'
import {
  BLOCKER,
  body,
  DECISION_PATH,
  FIRST_REPAIRS,
  REPAIRS_PATH,
  repairCycles,
  REJECTED_REPAIR,
  ROUTE,
} from './repair-cycles.data'

// S-F25-35 Repair cycles, persona U47, route /agent-team/runs/:runId/repairs (FL-F25-08 step 7).
// The devops data is served at the browser with page.route (support/agentTeam.ts).

const t = (path: string, values?: Record<string, string>): string =>
  text(screenTexts('repairCycles'), `agentTeam.repairCycles.${path}`, values)
const shared = (path: string): string => text(sharedTexts(), `agentTeam.shared.${path}`)

const DECISIONS: Array<[string, string]> = [
  ['change-contract', 'actions.changeTheContract'],
  ['ask-changes', 'actions.askForChangesByHand'],
  ['take-over', 'actions.takeOver'],
  ['decline', 'actions.declineTheRun'],
]

test.describe('S-F25-35 Repair cycles', () => {
  test.beforeEach(async ({ page }) => {
    await asPersona(page, 'U47')
  })

  test('Normal lists each cycle with its finding, role, new commit and result', async ({ page }) => {
    await serve(page, REPAIRS_PATH, body(repairCycles({ cycles_used: 1, repairs: FIRST_REPAIRS, blockers: [] })))
    await page.goto(ROUTE)
    await expect(page.getByText(t('fields.cycleOf', { used: '1', max: '2' }))).toBeVisible()
    for (const column of ['cycle', 'finding', 'role', 'newCommit', 'result']) {
      await expect(page.getByRole('columnheader', { name: t(`columns.${column}`) })).toBeVisible()
    }
    await expect(page.getByText('export line 42, net pay rounded down')).toBeVisible()
    await expect(page.getByText('backend engineer').first()).toBeVisible()
    await expect(page.getByText('4b7d0a3').first()).toBeVisible()
  })

  test('Empty says no repair yet because the first candidate passed or is being verified', async ({ page }) => {
    await serve(page, REPAIRS_PATH, body(null))
    await page.goto(ROUTE)
    await expect(page.getByText(t('states.empty'))).toBeVisible()
    await expect(page.getByText(t('states.emptyWhy'))).toBeVisible()
  })

  test('Loading shows the headings and the table as placeholders until the values follow', async ({ page }) => {
    const release = await hold(page, REPAIRS_PATH)
    await page.goto(ROUTE)
    await expect(page.getByText(shared('loading')).first()).toBeVisible()
    await release(body(repairCycles()))
    await expect(page.getByText('totals differ on a part-time payslip')).toBeVisible()
    await expect(page.getByText(shared('loading'))).toHaveCount(0)
  })

  test('Error shows a refused handoff with the weakened test and the finding kept open', async ({ page }) => {
    await serve(page, REPAIRS_PATH, body(repairCycles()))
    await refuse(
      page,
      DECISION_PATH,
      'handoff-refused',
      { test: 'the weakened test', finding: 'totals differ on a part-time payslip' },
      { method: 'POST' },
    )
    await page.goto(ROUTE)
    await page.getByRole('button', { name: t('actions.takeOver') }).click()
    const alert = page.getByRole('alert')
    await expect(alert).toBeVisible()
    await expect(page.getByText('totals differ on a part-time payslip')).toBeVisible()
    await expect(page.getByText(BLOCKER)).toBeVisible()
  })

  test('Read-only shows the cycles and the decision and offers no action', async ({ page }) => {
    await serve(page, REPAIRS_PATH, body(repairCycles({ decision: 'take-over' })))
    await page.goto(ROUTE)
    await expect(page.getByText(t('states.readOnly'))).toBeVisible()
    await expect(page.getByText('totals differ on a part-time payslip')).toBeVisible()
    for (const [, key] of DECISIONS) {
      await expect(page.getByRole('button', { name: t(key) })).toHaveCount(0)
    }
  })

  test('Offline says it is not available offline and reloads when the network is back', async ({ page, context }) => {
    await page.setViewportSize(PHONE)
    await serve(page, REPAIRS_PATH, body(repairCycles()))
    await page.goto(ROUTE)
    await expect(page.getByText(shared('desktopOnly')).first()).toBeVisible()
    await context.setOffline(true)
    await page.evaluate(() => window.dispatchEvent(new Event('offline')))
    await expect(page.getByText(shared('offline')).first()).toBeVisible()
    await expect(page.getByText(shared('offlineWhy')).first()).toBeVisible()
    await context.setOffline(false)
    await page.evaluate(() => window.dispatchEvent(new Event('online')))
    await expect(page.getByText(shared('offline'), { exact: true })).toHaveCount(0)
    await expect(page.getByText(shared('desktopOnly')).first()).toBeVisible()
  })

  test('On a phone the screen asks to continue on a larger screen', async ({ page }) => {
    await page.setViewportSize(PHONE)
    await serve(page, REPAIRS_PATH, body(repairCycles()))
    await page.goto(ROUTE)
    await expect(page.getByText(shared('desktopOnly')).first()).toBeVisible()
  })

  test('With two cycles used and a further rejection no third cycle is offered and the four decisions are listed', async ({
    page,
  }) => {
    await serve(page, REPAIRS_PATH, body(repairCycles({ repairs: [...FIRST_REPAIRS, REJECTED_REPAIR] })))
    await page.goto(ROUTE)
    await expect(page.getByText(t('fields.cycleOf', { used: '2', max: '2' }))).toBeVisible()
    await expect(page.getByText(t('fields.cycleOf', { used: '3', max: '2' }))).toHaveCount(0)
    await expect(page.getByText(BLOCKER)).toBeVisible()
    for (const [, key] of DECISIONS) {
      await expect(page.getByRole('button', { name: t(key) })).toBeVisible()
    }
    await expect(page.getByRole('button', { name: /third|cycle 3/i })).toHaveCount(0)
  })

  for (const [decision, key] of DECISIONS) {
    test(`Choosing ${decision} posts that decision to the run`, async ({ page }) => {
      await serve(page, REPAIRS_PATH, body(repairCycles()))
      await serve(page, DECISION_PATH, body(repairCycles({ decision })), { method: 'POST' })
      const posted = await record(page, DECISION_PATH, 'POST')
      await page.goto(ROUTE)
      await page.getByRole('button', { name: t(key) }).click()
      await expect.poll(() => posted.length).toBe(1)
      expect(posted[0]).toMatchObject({ decision })
    })
  }

  test('Changing the contract goes to the contract approval', async ({ page }) => {
    await serve(page, REPAIRS_PATH, body(repairCycles()))
    await serve(page, DECISION_PATH, body(repairCycles({ decision: 'change-contract' })), { method: 'POST' })
    await page.goto(ROUTE)
    await page.getByRole('button', { name: t('actions.changeTheContract') }).click()
    await expect(page).toHaveURL(/\/agent-team\/approvals/)
  })
})
