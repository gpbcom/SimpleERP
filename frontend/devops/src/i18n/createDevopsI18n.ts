import type { App, InjectionKey } from 'vue'

import { agentTeamCatalogue } from '@/locales/agentTeam'

export type Params = Record<string, string | number>
export type Translate = (key: string, params?: Params) => string

export interface DevopsI18n {
  locale: string
  t: Translate
  install: (app: App) => void
}

export const i18nKey: InjectionKey<DevopsI18n> = Symbol('devops-i18n')

const LANGUAGES = ['en', 'fr']
const FALLBACK = 'en'

type Catalogue = Record<string, unknown>

const modules = import.meta.glob<Catalogue>('../locales/*/*.json', { eager: true, import: 'default' })

function flatten(value: unknown, prefix: string, into: Record<string, string>): void {
  if (value !== null && typeof value === 'object') {
    for (const [key, inner] of Object.entries(value)) {
      flatten(inner, prefix ? `${prefix}.${key}` : key, into)
    }
  } else {
    into[prefix] = String(value)
  }
}

function messagesFor(language: string): Record<string, string> {
  const messages: Record<string, string> = {}
  for (const [path, catalogue] of Object.entries(modules)) {
    const match = /\/([^/]+)\/[^/.]+\.([a-z]+)\.json$/.exec(path)
    if (match && match[1] !== 'agentTeam' && match[2] === language) {
      flatten(catalogue, '', messages)
    }
  }
  flatten(agentTeamCatalogue(language), '', messages)
  return messages
}

export function pickLanguage(tag: string): string {
  const short = tag.toLowerCase().split('-')[0] ?? FALLBACK
  return LANGUAGES.includes(short) ? short : FALLBACK
}

export function createDevopsI18n(tag: string = navigator.language): DevopsI18n {
  const locale = pickLanguage(tag)
  const messages = messagesFor(locale)
  const fallback = messagesFor(FALLBACK)
  const t: Translate = (key, params = {}) => {
    const template = messages[key] ?? fallback[key] ?? key
    return template.replace(/\{(\w+)\}/g, (whole, name: string) => String(params[name] ?? whole))
  }
  const i18n: DevopsI18n = {
    locale,
    t,
    install(app: App): void {
      app.provide(i18nKey, i18n)
      app.config.globalProperties.$t = t
    },
  }
  return i18n
}
