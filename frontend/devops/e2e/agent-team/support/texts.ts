import { readFileSync } from 'node:fs'
import { resolve } from 'node:path'

import { test } from '../../fixtures/test'

export type Texts = Record<string, unknown>

type Language = 'fr' | 'en'

function projectLanguage(): Language {
  return test.info().project.use.locale?.startsWith('fr') ? 'fr' : 'en'
}

function loadTexts(name: string): Texts {
  const path = resolve(process.cwd(), 'src', 'locales', 'agentTeam', `${name}.${projectLanguage()}.json`)
  return { agentTeam: { [name]: JSON.parse(readFileSync(path, 'utf-8')) as unknown } }
}

export function screenTexts(screenKey: string): Texts {
  return loadTexts(screenKey)
}

export function sharedTexts(): Texts {
  return loadTexts('shared')
}

export function listTexts(): Texts {
  return loadTexts('list')
}

export function text(texts: Texts, path: string, values: Record<string, string> = {}): string {
  const found = path.split('.').reduce<unknown>((node, part) => {
    return node && typeof node === 'object' ? (node as Texts)[part] : undefined
  }, texts)
  if (typeof found !== 'string') throw new Error(`Missing agent-team text: ${path}`)
  return found.replace(/\{(\w+)\}/g, (placeholder, name: string) => values[name] ?? placeholder)
}
