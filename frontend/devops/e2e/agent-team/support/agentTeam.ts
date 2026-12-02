import type { Page, Route } from '@playwright/test'

export type Persona = 'U47' | 'U48' | 'U13'

type Method = 'GET' | 'POST'

interface Options {
  method?: Method
  status?: number
}

export const PHONE = { width: 390, height: 844 } as const

const ROLES: Record<Persona, string[]> = {
  U47: ['maintainer'],
  U48: ['hosting_engineer'],
  U13: ['owner'],
}

const BASE = '/v1/agent-team/'
const served = new WeakMap<Page, Map<string, unknown>>()

function memory(page: Page): Map<string, unknown> {
  const existing = served.get(page)
  if (existing) return existing
  const created = new Map<string, unknown>()
  served.set(page, created)
  return created
}

function matcher(path: string): (url: URL) => boolean {
  const [pathname, query = ''] = path.split('?')
  const wanted = new URLSearchParams(query)
  return (url) => {
    if (!url.pathname.endsWith(`${BASE}${pathname}`)) return false
    for (const [key, value] of wanted) {
      if (url.searchParams.get(key) !== value) return false
    }
    return true
  }
}

async function intercept(
  page: Page,
  path: string,
  method: Method,
  answer: (route: Route) => Promise<void>,
): Promise<void> {
  const matches = matcher(path)
  await page.route(
    (url) => matches(url),
    async (route) => {
      if (route.request().method() !== method) {
        await route.fallback()
        return
      }
      await answer(route)
    },
  )
}

export async function asPersona(page: Page, persona: Persona): Promise<void> {
  await page.route('**/v1/me', async (route) => {
    await route.fulfill({ status: 200, contentType: 'application/json', json: { roles: ROLES[persona] } })
  })
}

export async function serve(page: Page, path: string, body: unknown, options: Options = {}): Promise<void> {
  const method = options.method ?? 'GET'
  memory(page).set(path, body)
  await intercept(page, path, method, async (route) => {
    await route.fulfill({ status: options.status ?? 200, contentType: 'application/json', json: body })
  })
}

export async function hold(page: Page, path: string): Promise<(body: unknown) => Promise<void>> {
  let release: (body: unknown) => void = () => undefined
  const gate = new Promise<unknown>((resolve) => {
    release = resolve
  })
  await intercept(page, path, 'GET', async (route) => {
    const body = await gate
    await route.fulfill({ status: 200, contentType: 'application/json', json: body })
  })
  return async (body: unknown): Promise<void> => {
    memory(page).set(path, body)
    release(body)
    await Promise.resolve()
  }
}

export async function refuse(
  page: Page,
  path: string,
  code: string,
  values: Record<string, string> = {},
  options: Options = {},
): Promise<void> {
  const method = options.method ?? 'GET'
  const status = options.status ?? 409
  await intercept(page, path, method, async (route) => {
    await route.fulfill({
      status,
      contentType: 'application/problem+json',
      body: JSON.stringify({ code, values, status }),
    })
  })
}

export async function record(page: Page, path: string, method: Method = 'POST'): Promise<unknown[]> {
  const bodies: unknown[] = []
  await intercept(page, path, method, async (route) => {
    bodies.push(route.request().postDataJSON() ?? null)
    const body = memory(page).get(path) ?? {}
    await route.fulfill({ status: 200, contentType: 'application/json', json: body })
  })
  return bodies
}
