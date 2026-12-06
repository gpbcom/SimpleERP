import { readFileSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'
import type { Locator, Page } from '@playwright/test'
import { test, expect } from '../../fixtures/test'
import { asPersona, hold, PHONE, refuse, serve } from '../support/agentTeam'
import type { Persona } from '../support/agentTeam'
import { listTexts, screenTexts, text } from '../support/texts'
import {
  buildRole,
  buildRoles,
  CODE_REVIEWER,
  countBy,
  MOCKUP_DIR,
  MOCKUPS,
  OWNER_NAME,
  pageOf,
  ROLES_PAGE_SIZE,
  ROLES_TOTAL,
} from './agent-roles-list.data'
import type { RoleRow } from './agent-roles-list.data'
import { normalRun, workersBody } from '../agent-workers/agent-workers.data'

// S-F25-L20 Agent roles: the aggregated list of E-F25-20, route /agent-team/agent-roles, rows served by GET roles.
// Open > goes to S-F25-31 Agent workers. The owner (personal data) is never a column, a facet or a filter (D488).

const ROUTE = '/agent-team/agent-roles'
const WORKERS = /\/agent-team\/workers(\/.*)?(\?.*)?$/
const REPO_ROOT = join(dirname(fileURLToPath(import.meta.url)), '..', '..', '..', '..', '..')
const PERSONAS: Array<keyof typeof MOCKUPS> = ['U47', 'U48']
const COLUMNS = ['name', 'tools', 'writes', 'maxTurns', 'budget', 'state'] as const
const FACETS = ['name', 'writes', 'state'] as const
const VIEWS = ['all', 'needsAttention', 'recentlyChanged'] as const
const KPIS = ['count', 'needsAttention', 'newThisMonth'] as const
const BULK = ['changeState', 'tag', 'delete', 'export'] as const

function role(path: string, values: Record<string, string> = {}): string {
  return text(screenTexts('agentRoles'), `agentTeam.agentRoles.${path}`, values)
}

function workersText(path: string): string {
  return text(screenTexts('agentWorkers'), `agentTeam.agentWorkers.agentTeam.agentWorkers.${path}`)
}

function shared(path: string, values: Record<string, string> = {}): string {
  return text(listTexts(), `agentTeam.list.${path}`, values)
}

function rowsOf(page: Page): Locator {
  return page
    .getByRole('table')
    .getByRole('row')
    .filter({ has: page.getByRole('cell') })
}

function escaped(value: string): string {
  return value.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')
}

function kpiOf(page: Page): Locator {
  return page.getByRole('region', { name: shared('kpiStrip') })
}

function facetsOf(page: Page): Locator {
  return page.getByRole('region', { name: shared('facets') })
}

function resultCountOf(page: Page): Locator {
  return page.getByRole('status').filter({ hasText: /\d/ })
}

async function open(page: Page, persona: Persona, body: unknown): Promise<void> {
  await asPersona(page, persona)
  await serve(page, 'roles', body)
  await page.goto(ROUTE)
}

function mockupText(file: string): string {
  const html = readFileSync(join(REPO_ROOT, MOCKUP_DIR, file), 'utf-8')
  return html
    .replace(/<(script|style|svg)[\s\S]*?<\/\1>/g, ' ')
    .replace(/<[^>]+>/g, ' ')
    .replace(/&#x27;/g, "'")
    .replace(/\s+/g, ' ')
}

test.describe('S-F25-L20 Agent roles', () => {
  for (const persona of PERSONAS) {
    test.describe(`persona ${persona}`, () => {
      test('Loading shows the KPI strip, the facets and the table as placeholders', async ({ page }) => {
        await asPersona(page, persona)
        const release = await hold(page, 'roles')
        await page.goto(ROUTE)
        await expect(kpiOf(page)).toHaveAttribute('aria-busy', 'true')
        await expect(facetsOf(page)).toHaveAttribute('aria-busy', 'true')
        await expect(page.getByRole('table')).toHaveAttribute('aria-busy', 'true')
        await release(pageOf(buildRoles()))
        await expect(rowsOf(page).first()).toBeVisible()
        await expect(page.getByRole('table')).not.toHaveAttribute('aria-busy', 'true')
      })

      test('Listed shows the first 50 roles, the six columns, the KPI strip and the facet counts', async ({ page }) => {
        const rows = buildRoles()
        await open(page, persona, pageOf(rows, ROLES_TOTAL))
        await expect(page.getByRole('heading', { name: role('title') })).toBeVisible()
        await expect(rowsOf(page)).toHaveCount(ROLES_PAGE_SIZE)
        for (const column of COLUMNS) {
          await expect(page.getByRole('columnheader', { name: role(`columns.${column}`) })).toBeVisible()
        }
        await expect(resultCountOf(page)).toContainText(
          shared('resultCount', {
            count: String(ROLES_PAGE_SIZE),
            total: String(ROLES_TOTAL),
          }),
        )
        const states = countBy(rows.slice(0, ROLES_PAGE_SIZE), 'state')
        for (const state of ['active', 'suspended', 'retired']) {
          await expect(
            facetsOf(page).getByRole('checkbox', {
              name: new RegExp(`${role(`badges.${state}`)}.*${states[state]}`),
            }),
          ).toBeVisible()
        }
      })

      test('Filtered shows the chip with its remove button and the result count', async ({ page }) => {
        await open(page, persona, pageOf(buildRoles()))
        await expect(rowsOf(page).first()).toBeVisible()
        const suspended = Array.from({ length: ROLES_PAGE_SIZE + 10 }, (_, index) =>
          buildRole(index, { state: 'suspended' }),
        )
        await serve(page, 'roles?state=suspended', pageOf(suspended, suspended.length))
        const label = role('badges.suspended')
        await facetsOf(page)
          .getByRole('checkbox', { name: new RegExp(label) })
          .check()
        await expect(
          page.getByRole('button', {
            name: new RegExp(`${shared('remove')}.*${label}`),
          }),
        ).toBeVisible()
        await expect(resultCountOf(page)).toContainText(
          shared('resultCount', {
            count: String(ROLES_PAGE_SIZE),
            total: String(suspended.length),
          }),
        )
        await expect(rowsOf(page).filter({ hasText: role('badges.active') })).toHaveCount(0)
      })

      test('No result says nothing matches and Clear filters brings the rows back', async ({ page }) => {
        await open(page, persona, pageOf(buildRoles()))
        await expect(rowsOf(page).first()).toBeVisible()
        await serve(page, 'roles?state=retired', pageOf([], 0))
        await facetsOf(page)
          .getByRole('checkbox', { name: new RegExp(role('badges.retired')) })
          .check()
        await expect(page.getByText(shared('noResult'))).toBeVisible()
        await page.getByRole('button', { name: shared('clearFilters') }).click()
        await expect(rowsOf(page).first()).toBeVisible()
      })

      test('Empty says there is no agent role yet and offers New agent role', async ({ page }) => {
        await open(page, persona, pageOf([], 0))
        await expect(page.getByText(role('empty'))).toBeVisible()
        await expect(rowsOf(page)).toHaveCount(0)
        await expect(page.getByRole('button', { name: role('new') })).toBeVisible()
      })

      test('Selected shows the bulk bar with its four actions', async ({ page }) => {
        const rows = buildRoles(8).filter((row) => row.state !== 'retired')
        await open(page, persona, pageOf(rows))
        const bar = page.getByRole('region', { name: shared('bulkActions') })
        await expect(bar).toBeHidden()
        await rowsOf(page).nth(0).getByRole('checkbox').check()
        await expect(bar).toBeVisible()
        for (const action of BULK) {
          await expect(bar.getByRole('button', { name: shared(`bulk.${action}`) })).toBeVisible()
        }
      })

      test('Error says the query failed and Retry asks again', async ({ page }) => {
        await asPersona(page, persona)
        await refuse(page, 'roles', 'query-failed', {}, { status: 500 })
        await page.goto(ROUTE)
        await expect(page.getByRole('alert')).toBeVisible()
        await serve(page, 'roles', pageOf(buildRoles(8)))
        await page.getByRole('button', { name: shared('retry') }).click()
        await expect(rowsOf(page)).toHaveCount(8)
      })

      test('the columns are exactly the six of the page and the owner is never a column or a facet', async ({
        page,
      }) => {
        await open(page, persona, pageOf(buildRoles(8)))
        await expect(rowsOf(page).first()).toBeVisible()
        await expect(page.getByRole('columnheader').filter({ hasText: /\S/ })).toHaveText(
          COLUMNS.map((column) => new RegExp(role(`columns.${column}`))),
        )
        await expect(page.getByRole('columnheader', { name: /owner/i })).toHaveCount(0)
        await expect(facetsOf(page).getByText(/owner/i)).toHaveCount(0)
        await expect(page.getByRole('table')).not.toContainText(OWNER_NAME)
        await expect(
          page.getByRole('columnheader', {
            name: /purpose|time limit|changed on/i,
          }),
        ).toHaveCount(0)
      })

      test('each facet is offered with its values counted on the visible rows', async ({ page }) => {
        const rows = buildRoles().slice(0, ROLES_PAGE_SIZE)
        await open(page, persona, pageOf(buildRoles()))
        for (const facet of FACETS) {
          await expect(facetsOf(page).getByText(role(`facets.${facet}`), { exact: true })).toBeVisible()
        }
        const names = countBy(rows, 'name')
        for (const [name, count] of Object.entries(names)) {
          await expect(
            facetsOf(page).getByRole('checkbox', {
              name: new RegExp(`${name}.*${count}`),
            }),
          ).toBeVisible()
        }
        const writes = countBy(rows, 'writes')
        await expect(
          facetsOf(page).getByRole('checkbox', {
            name: new RegExp(`${role('writesValues.yes')}.*${writes['yes']}`),
          }),
        ).toBeVisible()
      })

      test('each KPI of the strip is shown and the strip stays after a filter', async ({ page }) => {
        const rows = buildRoles(40)
        const suspendedCount = rows.filter((row) => row.state === 'suspended').length
        await open(page, persona, pageOf(rows))
        for (const kpi of KPIS) {
          await expect(kpiOf(page)).toContainText(role(`kpi.${kpi}`))
        }
        await expect(kpiOf(page)).toContainText(new RegExp(`${rows.length}\\s*${role('kpi.count')}`))
        await expect(kpiOf(page)).toContainText(
          new RegExp(`${suspendedCount}\\s*${escaped(role('kpi.needsAttention'))}`),
        )
        const retired = rows.filter((row) => row.state === 'retired')
        await serve(page, 'roles?state=retired', pageOf(retired))
        await facetsOf(page)
          .getByRole('checkbox', { name: new RegExp(role('badges.retired')) })
          .check()
        await expect(kpiOf(page)).toContainText(new RegExp(`${retired.length}\\s*${role('kpi.count')}`))
        await expect(kpiOf(page)).toContainText(role('kpi.needsAttention'))
      })

      test('each saved view is offered', async ({ page }) => {
        await open(page, persona, pageOf(buildRoles(8)))
        await expect(rowsOf(page).first()).toBeVisible()
        await page.getByRole('button', { name: new RegExp(`^${shared('view', { name: '' })}`) }).click()
        for (const view of VIEWS) {
          await expect(page.getByRole('menuitem', { name: role(`views.${view}`) })).toBeVisible()
        }
      })

      test('the state column shows the badges Active, Suspended and Retired', async ({ page }) => {
        const rows = [buildRole(0), buildRole(3), buildRole(4)]
        await open(page, persona, pageOf(rows))
        for (const [index, state] of ['suspended', 'retired', 'active'].entries()) {
          await expect(rowsOf(page).nth(index)).toContainText(role(`badges.${state}`))
        }
      })

      test('the Code Reviewer is shown read-only, with writes no', async ({ page }) => {
        const writer = buildRole(0, {
          name: 'Backend Engineer',
          writes: 'yes',
          state: 'active',
        })
        await open(page, persona, pageOf([writer, CODE_REVIEWER]))
        const reviewer = rowsOf(page).filter({ hasText: 'Code Reviewer' })
        await expect(reviewer).toContainText(role('writesValues.no'))
        await expect(reviewer).not.toContainText(role('writesValues.yes'))
        await expect(rowsOf(page).filter({ hasText: 'Backend Engineer' })).toContainText(role('writesValues.yes'))
      })

      test('Open > goes to the agent workers', async ({ page }) => {
        await open(page, persona, pageOf(buildRoles(3)))
        await serve(page, 'runs/current/workers', workersBody(normalRun()))
        const link = rowsOf(page)
          .first()
          .getByRole('link', { name: new RegExp(`^${shared('open')}`) })
        await expect(link).toHaveAttribute('href', WORKERS)
        await link.click()
        await expect(page).toHaveURL(WORKERS)
        await expect(page.getByRole('heading', { level: 1, name: workersText('title') })).toBeVisible()
      })

      test('the mock-up of the desktop shows the same texts as the page', async ({ page }) => {
        const mockup = mockupText(MOCKUPS[persona].desktop)
        await open(page, persona, pageOf(buildRoles()))
        await expect(rowsOf(page).first()).toBeVisible()
        const labels = [
          role('title'),
          role('new'),
          ...COLUMNS.map((column) => role(`columns.${column}`)),
          ...FACETS.map((facet) => role(`facets.${facet}`)),
          ...KPIS.map((kpi) => role(`kpi.${kpi}`)),
        ]
        for (const label of labels) {
          expect(mockup.toLowerCase()).toContain(label.toLowerCase())
          await expect(page.getByText(label, { exact: true }).first()).toBeVisible()
        }
      })

      test.describe('on a phone', () => {
        test.use({ viewport: PHONE })

        test('the table scrolls sideways, the facets are a drawer and the KPI strip stays', async ({ page }) => {
          const mockup = mockupText(MOCKUPS[persona].phone)
          expect(mockup).toContain(role('kpi.count'))
          await open(page, persona, pageOf(buildRoles()))
          await expect(rowsOf(page).first()).toBeVisible()
          await expect(kpiOf(page)).toBeVisible()
          for (const column of COLUMNS) {
            await expect(
              page.getByRole('columnheader', {
                name: role(`columns.${column}`),
              }),
            ).toBeAttached()
          }
          await expect(facetsOf(page)).toBeHidden()
          const button = page.getByRole('button', { name: shared('filters') })
          await button.click()
          const drawer = page.getByRole('dialog', { name: shared('facets') })
          await expect(drawer).toBeVisible()
          await page.keyboard.press('Escape')
          await expect(drawer).toBeHidden()
          await expect(button).toBeFocused()
        })
      })
    })
  }

  test('the persona U47 opens on the view All', async ({ page }) => {
    await open(page, 'U47', pageOf(buildRoles(8)))
    await expect(page.getByRole('button', { name: shared('view', { name: role('views.all') }) })).toBeVisible()
  })

  test('the persona U48 opens on the view Needs attention, its workspace default', async ({ page }) => {
    const suspended = buildRoles().filter((row: RoleRow) => row.state === 'suspended')
    await open(page, 'U48', pageOf(suspended))
    await expect(
      page.getByRole('button', { name: shared('view', { name: role('views.needsAttention') }) }),
    ).toBeVisible()
  })
})
