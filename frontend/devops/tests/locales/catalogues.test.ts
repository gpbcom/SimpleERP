import { existsSync, readFileSync, readdirSync, statSync } from 'node:fs'
import { dirname, join, relative } from 'node:path'
import { fileURLToPath } from 'node:url'

import { describe, expect, it } from 'vitest'

const LOCALES = join(dirname(fileURLToPath(import.meta.url)), '..', '..', 'src', 'locales')

function jsonFiles(folder: string): string[] {
  if (!existsSync(folder)) {
    return []
  }
  return readdirSync(folder).flatMap((name) => {
    const path = join(folder, name)
    if (statSync(path).isDirectory()) {
      return jsonFiles(path)
    }
    return name.endsWith('.json') ? [path] : []
  })
}

function flatten(value: unknown, prefix = ''): Record<string, unknown> {
  if (value !== null && typeof value === 'object' && !Array.isArray(value)) {
    return Object.entries(value).reduce<Record<string, unknown>>(
      (all, [key, inner]) => ({ ...all, ...flatten(inner, prefix ? `${prefix}.${key}` : key) }),
      {},
    )
  }
  return { [prefix]: value }
}

function read(path: string): Record<string, unknown> {
  return flatten(JSON.parse(readFileSync(path, 'utf-8')))
}

const english = jsonFiles(join(LOCALES, 'en')).map((path) => relative(join(LOCALES, 'en'), path))

describe('the locale catalogues', () => {
  it('has at least one English catalogue', () => {
    expect(english.length).toBeGreaterThan(0)
  })

  it.each(english)('%s has a French twin', (file) => {
    expect(existsSync(join(LOCALES, 'fr', file))).toBe(true)
  })

  it.each(english)('%s has the same keys in English and French', (file) => {
    const twin = join(LOCALES, 'fr', file)
    expect(existsSync(twin)).toBe(true)
    expect(Object.keys(read(twin)).sort()).toEqual(Object.keys(read(join(LOCALES, 'en', file))).sort())
  })

  it.each(english)('%s has no empty value in either language', (file) => {
    const twin = join(LOCALES, 'fr', file)
    expect(existsSync(twin)).toBe(true)
    const values = [...Object.values(read(join(LOCALES, 'en', file))), ...Object.values(read(twin))]
    values.forEach((value) => {
      expect(typeof value === 'string' && value.trim() !== '').toBe(true)
    })
  })

  it('has no French catalogue without an English one', () => {
    const french = jsonFiles(join(LOCALES, 'fr')).map((path) => relative(join(LOCALES, 'fr'), path))
    expect(french.filter((file) => !english.includes(file))).toEqual([])
  })
})
