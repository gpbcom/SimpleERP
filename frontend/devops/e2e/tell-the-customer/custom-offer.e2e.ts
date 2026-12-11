import type { Page, Route } from '@playwright/test'

import { textOf } from '../fixtures/texts'
import { test, expect } from '../fixtures/test'

// Stand-in of the devops API for S-F25-16 Custom offer (UC-F25-16, BR-F25-10, BR-F25-17, E-F25-01), route /custom-offer/:request:
//   GET  /v1/request-statuses/{request}/factory-offer          the offer, or a 404 problem
//   POST /v1/request-statuses/{request}/factory-offer/choice   { choice } -> 201 the offer, or a 409 problem when already chosen
//   POST /v1/request-statuses/{request}/factory-offer          (maintainer) -> 201 the notices written, or a 409 problem
//   GET  /v1/me                                                { roles }
// Texts come from src/locales (textOf), under the keys customOffer.* and connection.lost.

const REQUEST = 412
const ROUTE = `/custom-offer/${REQUEST}`
const OFFER_PATH = `/v1/request-statuses/${REQUEST}/factory-offer`
const CHOICE_PATH = `${OFFER_PATH}/choice`
const PHONE = { width: 390, height: 844 }
const LOAD_BUDGET_MS = 1000
const OFFER_TEXT = 'Your need is specific to your company, so the feature factory can build it for you.'

type Role = 'owner' | 'administrator' | 'maintainer'
type Choice = 'accepted' | 'declined'

interface OfferWire {
  request: number
  text: string
  offered_at: string
  factory_link: string
  choice: Choice | null
  chosen_at: string | null
}

interface Options {
  roles?: Role[]
  choice?: Choice | null
  notFound?: boolean
  choiceConflict?: boolean
  offerConflict?: boolean
  gate?: Promise<void>
}

interface StandIn {
  writes: { method: string; path: string; body: string }[]
}

function anOffer(choice: Choice | null = null): OfferWire {
  return {
    request: REQUEST,
    text: OFFER_TEXT,
    offered_at: '2026-12-01T09:30:00Z',
    factory_link: 'https://factory.simpleerp.example/offers/412',
    choice,
    chosen_at: choice ? '2026-12-02T10:00:00Z' : null,
  }
}

function aProblem(status: number, code: string): object {
  return {
    type: 'about:blank',
    title: `errors.${code.toLowerCase()}.title`,
    status,
    detail: `errors.${code.toLowerCase()}.why`,
    code,
    action: `errors.${code.toLowerCase()}.action`,
    reference: code,
  }
}

async function standIn(page: Page, options: Options = {}): Promise<StandIn> {
  const stand: StandIn = { writes: [] }
  let choice: Choice | null = options.choice ?? null
  await page.route('**/v1/me', (route) =>
    route.fulfill({ status: 200, contentType: 'application/json', json: { roles: options.roles ?? ['owner'] } }),
  )
  await page.route(
    (url) => url.pathname === CHOICE_PATH,
    async (route: Route) => {
      const request = route.request()
      stand.writes.push({ method: request.method(), path: CHOICE_PATH, body: request.postData() ?? '' })
      if (options.choiceConflict) {
        return route.fulfill({
          status: 409,
          contentType: 'application/problem+json',
          json: aProblem(409, 'DEVOPS-OFFER-02'),
        })
      }
      choice = (request.postDataJSON() as { choice: Choice }).choice
      return route.fulfill({ status: 201, contentType: 'application/json', json: anOffer(choice) })
    },
  )
  await page.route(
    (url) => url.pathname === OFFER_PATH,
    async (route: Route) => {
      const request = route.request()
      if (request.method() === 'GET') {
        if (options.gate) await options.gate
        if (options.notFound) {
          return route.fulfill({
            status: 404,
            contentType: 'application/problem+json',
            json: aProblem(404, 'DEVOPS-OFFER-01'),
          })
        }
        return route.fulfill({ status: 200, contentType: 'application/json', json: anOffer(choice) })
      }
      stand.writes.push({ method: request.method(), path: OFFER_PATH, body: request.postData() ?? '' })
      if (options.offerConflict) {
        return route.fulfill({
          status: 409,
          contentType: 'application/problem+json',
          json: aProblem(409, 'DEVOPS-OFFER-03'),
        })
      }
      return route.fulfill({ status: 201, contentType: 'application/json', json: [{ company: 1 }] })
    },
  )
  return stand
}

async function open(page: Page, options: Options = {}): Promise<StandIn> {
  const stand = await standIn(page, options)
  await page.goto(ROUTE)
  await expect(page.getByRole('heading', { level: 1, name: textOf('customOffer.title') })).toBeVisible()
  return stand
}

function accept(page: Page): ReturnType<Page['getByRole']> {
  return page.getByRole('button', { name: textOf('customOffer.accept'), exact: true })
}

function decline(page: Page): ReturnType<Page['getByRole']> {
  return page.getByRole('button', { name: textOf('customOffer.decline'), exact: true })
}

test.describe('S-F25-16 Custom offer', () => {
  test('Normal: the offer text shows with the AI disclosure and no price', async ({ page }) => {
    await open(page)
    await expect(page.getByText(OFFER_TEXT)).toBeVisible()
    await expect(page.getByText(textOf('customOffer.aiDisclosed'))).toBeVisible()
    await expect(page.getByText(textOf('customOffer.noPrice'))).toBeVisible()
    await expect(page.getByText(/\d\s?(EUR|USD|€|\$)/)).toHaveCount(0)
    await expect(accept(page)).toBeEnabled()
    await expect(decline(page)).toBeEnabled()
  })

  test('Accepted: the owner accepts, the choice is sent and recorded for the feature factory', async ({ page }) => {
    const stand = await open(page)
    await accept(page).click()
    await expect(page.getByText(textOf('customOffer.accepted'))).toBeVisible()
    expect(stand.writes).toHaveLength(1)
    expect(stand.writes[0].method).toBe('POST')
    expect(stand.writes[0].path).toBe(CHOICE_PATH)
    expect(JSON.parse(stand.writes[0].body)).toEqual({ choice: 'accepted' })
    await expect(accept(page)).toHaveCount(0)
    await expect(decline(page)).toHaveCount(0)
  })

  test('Declined: the owner declines, the request stays public as a vote with a link to the public requests', async ({
    page,
  }) => {
    const stand = await open(page)
    await decline(page).click()
    await expect(page.getByText(textOf('customOffer.declined'))).toBeVisible()
    expect(stand.writes).toHaveLength(1)
    expect(stand.writes[0].path).toBe(CHOICE_PATH)
    expect(JSON.parse(stand.writes[0].body)).toEqual({ choice: 'declined' })
    const link = page.getByRole('link', { name: textOf('customOffer.publicLink') })
    await expect(link).toBeVisible()
    await expect(link).toHaveAttribute('href', '/public-requests')
  })

  test('Second choice: refused with the D122 pattern', async ({ page }) => {
    await open(page, { choiceConflict: true })
    await accept(page).click()
    const alert = page.getByRole('alert')
    await expect(alert).toBeVisible()
    await expect(alert).toContainText('DEVOPS-OFFER-02')
    await expect(alert.getByRole('button')).toBeVisible()
  })

  test('Entity state E-F25-01 Active shows for the owner', async ({ page }) => {
    await open(page, { roles: ['owner'] })
    await expect(page.getByText(textOf('customOffer.active'), { exact: true })).toBeVisible()
  })

  test('Entity state E-F25-01 Active shows for the maintainer', async ({ page }) => {
    await open(page, { roles: ['maintainer'] })
    await expect(page.getByText(textOf('customOffer.active'), { exact: true })).toBeVisible()
  })

  test('U47: the maintainer offers the feature factory and sees no accept or decline', async ({ page }) => {
    const stand = await open(page, { roles: ['maintainer'] })
    await expect(accept(page)).toHaveCount(0)
    await expect(decline(page)).toHaveCount(0)
    await page.getByRole('button', { name: textOf('customOffer.makeOffer') }).click()
    await expect.poll(() => stand.writes.length).toBe(1)
    expect(stand.writes[0].method).toBe('POST')
    expect(stand.writes[0].path).toBe(OFFER_PATH)
  })

  test('U47: several companies needing the request is refused with the D122 pattern', async ({ page }) => {
    await open(page, { roles: ['maintainer'], offerConflict: true })
    await page.getByRole('button', { name: textOf('customOffer.makeOffer') }).click()
    const alert = page.getByRole('alert')
    await expect(alert).toBeVisible()
    await expect(alert).toContainText('DEVOPS-OFFER-03')
    await expect(alert.getByRole('button')).toBeVisible()
  })

  test('Read-only: the administrator reads the offer with no accept or decline', async ({ page }) => {
    const stand = await open(page, { roles: ['administrator'] })
    await expect(page.getByText(OFFER_TEXT)).toBeVisible()
    await expect(page.getByText(textOf('customOffer.readOnly'))).toBeVisible()
    await expect(accept(page)).toHaveCount(0)
    await expect(decline(page)).toHaveCount(0)
    expect(stand.writes).toHaveLength(0)
  })

  test('Empty never shows: the screen holds the offer and never says there is none', async ({ page }) => {
    await open(page)
    await expect(page.getByText(OFFER_TEXT)).toBeVisible()
    await expect(page.getByText(textOf('customOffer.none'))).toHaveCount(0)
  })

  test('A request with no offer says there is none and offers no action', async ({ page }) => {
    await open(page, { notFound: true })
    await expect(page.getByText(textOf('customOffer.none'))).toBeVisible()
    await expect(accept(page)).toHaveCount(0)
  })

  test('Loading: the frame and placeholders show at once, then the data within 1 second', async ({ page }) => {
    let release: () => void = () => undefined
    const gate = new Promise<void>((resolve) => {
      release = resolve
    })
    await standIn(page, { gate })
    await page.goto(ROUTE)
    await expect(page.getByRole('heading', { level: 1, name: textOf('customOffer.title') })).toBeVisible()
    await expect(page.locator('[data-placeholder-row]').first()).toBeVisible()
    release()
    await expect(page.getByText(OFFER_TEXT)).toBeVisible({ timeout: LOAD_BUDGET_MS })
    await expect(page.locator('[data-placeholder-row]')).toHaveCount(0)
  })

  test('Error: a refused choice shows the D122 pattern with its code and a button', async ({ page }) => {
    await open(page, { choiceConflict: true })
    await decline(page).click()
    const alert = page.getByRole('alert')
    await expect(alert).toContainText('DEVOPS-OFFER-02')
    await expect(alert.getByRole('button')).toBeVisible()
  })

  test('Offline on a phone: the banner shows, every action is disabled and nothing is queued', async ({
    page,
    context,
  }) => {
    await page.setViewportSize(PHONE)
    const stand = await open(page)
    await context.setOffline(true)
    await expect(page.getByRole('status').filter({ hasText: textOf('connection.lost') })).toBeVisible()
    const buttons = page.locator('main button')
    const count = await buttons.count()
    for (let index = 0; index < count; index += 1) {
      await expect(buttons.nth(index)).toBeDisabled()
    }
    expect(stand.writes).toHaveLength(0)
    await context.setOffline(false)
  })
})
