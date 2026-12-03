import { readdirSync, readFileSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'
import { test } from '@playwright/test'

// Reads the catalogues of src/locales/<entity>/<name>.<language>.json, merged, the language being the Playwright project's locale.

type Tree = { [key: string]: string | Tree }

const LOCALES = join(dirname(fileURLToPath(import.meta.url)), '..', '..', 'src', 'locales')
const FALLBACK = 'en'
const catalogues = new Map<string, Tree>()

function merge(into: Tree, from: Tree): void {
  for (const [key, value] of Object.entries(from)) {
    const current = into[key]
    if (typeof value === 'object' && typeof current === 'object') merge(current, value)
    else into[key] = value
  }
}

function load(language: string): Tree {
  const cached = catalogues.get(language)
  if (cached) return cached
  const tree: Tree = {}
  const files = readdirSync(LOCALES, { withFileTypes: true })
    .filter((entry) => entry.isDirectory() && entry.name !== 'agentTeam')
    .flatMap((entry) =>
      readdirSync(join(LOCALES, entry.name))
        .filter((file) => file.endsWith(`.${language}.json`))
        .map((file) => join(LOCALES, entry.name, file)),
    )
    .sort()
  for (const path of files) {
    merge(tree, JSON.parse(readFileSync(path, 'utf-8')) as Tree)
  }
  catalogues.set(language, tree)
  return tree
}

function languageOfProject(): string {
  let locale: string | undefined
  try {
    locale = test.info().project.use.locale
  } catch {
    locale = undefined
  }
  const language = (locale ?? FALLBACK).split('-')[0].toLowerCase()
  return language === 'fr' ? 'fr' : FALLBACK
}

export function textOf(key: string, values: Record<string, string | number> = {}): string {
  let node: string | Tree | undefined = load(languageOfProject())
  for (const part of key.split('.')) {
    node = typeof node === 'object' ? node[part] : undefined
  }
  if (typeof node !== 'string') throw new Error(`No text for the key ${key}`)
  return node.replace(/\{(\w+)\}/g, (whole, name: string) => (name in values ? String(values[name]) : whole))
}
