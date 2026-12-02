import type { Page } from '@playwright/test'
import { expect, test } from './test'

// Stub helper of the work screens of T1.32: the console API stood in with page.route.

export type WorkStub = { body?: unknown; status?: number; delayMs?: number; failTimes?: number }

export const PHONE = { width: 390, height: 844 }

export function problem(status: number, code: string): Record<string, unknown> {
  return {
    type: `https://simpleerp.example/problems/${code}`,
    title: 'Request failed',
    status,
    detail: `The request failed with ${code}.`,
    code,
  }
}

export function listOf<T>(
  items: T[],
  facets: Record<string, Record<string, number>> = {},
  total: number = items.length,
): { items: T[]; total: number; facets: Record<string, Record<string, number>> } {
  return { items, total, facets }
}

export async function stubWork(page: Page, pathname: string, stub: WorkStub): Promise<void> {
  let failures = 0
  const failing = (stub.failTimes ?? 0) > 0
  const failureStatus = failing && (stub.status ?? 200) >= 400 ? (stub.status as number) : 503
  const answerStatus = failing && (stub.status ?? 200) >= 400 ? 200 : (stub.status ?? 200)
  await page.route(
    (url) => url.pathname === pathname,
    async (route) => {
      if (stub.delayMs) await new Promise((resolve) => setTimeout(resolve, stub.delayMs))
      if (failures < (stub.failTimes ?? 0)) {
        failures += 1
        await route.fulfill({
          status: failureStatus,
          contentType: 'application/problem+json',
          body: JSON.stringify(problem(failureStatus, 'WORK-UNAVAILABLE-01')),
        })
        return
      }
      await route.fulfill({
        status: answerStatus,
        contentType: 'application/json',
        body: JSON.stringify(stub.body ?? {}),
      })
    },
  )
}

export async function goOffline(page: Page): Promise<void> {
  await page.context().setOffline(true)
}

export async function expectState(page: Page, screenId: string, state: string): Promise<void> {
  await expect(page.getByTestId(screenId)).toHaveAttribute('data-screen-state', state)
}

export function isEnglish(): boolean {
  return (test.info().project.use.locale ?? 'en').startsWith('en')
}
