// @vitest-environment jsdom
import { existsSync, readFileSync, readdirSync, rmSync, writeFileSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'

import { afterEach, describe, expect, it } from 'vitest'

const FOLDER = join(dirname(fileURLToPath(import.meta.url)), '..', '..', 'src', 'locales', 'agentTeam')
const SCREENS = [
  'workContract',
  'contractApproval',
  'workers',
  'workerHandoff',
  'integration',
  'verification',
  'repairCycles',
  'draftPullRequest',
  'runResume',
  'workContracts',
  'agentRoles',
  'workerHandoffs',
  'verifications',
  'runCheckpoints',
]
const PROBE_EN = join(FOLDER, 'zzprobe.en.json')
const PROBE_FR = join(FOLDER, 'zzprobe.fr.json')

function flatten(value: unknown, prefix = ''): string[] {
  if (value !== null && typeof value === 'object' && !Array.isArray(value)) {
    return Object.entries(value).flatMap(([key, inner]) => flatten(inner, prefix ? `${prefix}.${key}` : key))
  }
  return [prefix]
}

function keysOf(language: string): Record<string, string[]> {
  const files = readdirSync(FOLDER).filter((name) => name.endsWith(`.${language}.json`))
  return Object.fromEntries(
    files.map((name) => [
      name.replace(`.${language}.json`, ''),
      flatten(JSON.parse(readFileSync(join(FOLDER, name), 'utf-8'))).sort(),
    ]),
  )
}

afterEach(() => {
  rmSync(PROBE_EN, { force: true })
  rmSync(PROBE_FR, { force: true })
})

describe('the agent-team catalogues', () => {
  // First test on purpose: the glob of index.ts is read when the module is first loaded, after the probe files exist.
  it('shows a file x.en.json placed in the folder under agentTeam.x', async () => {
    writeFileSync(PROBE_EN, JSON.stringify({ greeting: 'Hello probe' }), 'utf-8')
    writeFileSync(PROBE_FR, JSON.stringify({ greeting: 'Bonjour sonde' }), 'utf-8')
    const { createDevopsI18n: fresh } = await import('../../src/i18n/createDevopsI18n')
    expect(fresh('en').t('agentTeam.zzprobe.greeting')).toBe('Hello probe')
    expect(fresh('fr').t('agentTeam.zzprobe.greeting')).toBe('Bonjour sonde')
  })

  it('has an index in its folder', () => {
    expect(existsSync(join(FOLDER, 'index.ts'))).toBe(true)
  })

  it('holds the same files in English and in French', () => {
    expect(Object.keys(keysOf('en')).sort()).toEqual(Object.keys(keysOf('fr')).sort())
  })

  it('holds the same keys in English and in French, file by file', () => {
    expect(keysOf('en')).toEqual(keysOf('fr'))
  })

  it.each(['en', 'fr'])('has a navigation catalogue in %s', (language) => {
    expect(existsSync(join(FOLDER, `navigation.${language}.json`))).toBe(true)
  })

  it.each(['en', 'fr'])('names the 14 screens in the %s navigation catalogue', (language) => {
    const keys = JSON.parse(readFileSync(join(FOLDER, `navigation.${language}.json`), 'utf-8')) as Record<string, string>
    for (const screen of SCREENS) {
      expect(typeof keys[screen]).toBe('string')
    }
  })

  it.each(['en', 'fr'])('shows the navigation texts under agentTeam.navigation in %s', async (language) => {
    const { createDevopsI18n } = await import('../../src/i18n/createDevopsI18n')
    const t = createDevopsI18n(language).t
    for (const screen of SCREENS) {
      expect(t(`agentTeam.navigation.${screen}`)).not.toBe(`agentTeam.navigation.${screen}`)
    }
  })
})
