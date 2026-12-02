import { inject } from 'vue'

import { i18nKey } from '../../../i18n/createDevopsI18n'
import en from '../../../locales/agentTeam/integration.en.json'
import fr from '../../../locales/agentTeam/integration.fr.json'

type Catalogue = Record<string, unknown>

export type IntegrationText = (key: string, values?: Record<string, string | number>) => string

/** The language of the installed i18n, English without it. */
export function useIntegrationLocale(): string {
  return inject(i18nKey, null)?.locale ?? 'en'
}

/** Translate a key of the integration texts (`columns.order`), replacing `{name}` with its value. */
export function useIntegrationText(): IntegrationText {
  const messages: Catalogue = useIntegrationLocale() === 'fr' ? fr : en
  return (key, values = {}) => {
    const found = key.split('.').reduce<unknown>((node, part) => {
      return node && typeof node === 'object' ? (node as Catalogue)[part] : undefined
    }, messages)
    if (typeof found !== 'string') return key
    return found.replace(/\{(\w+)\}/g, (placeholder, name: string) => String(values[name] ?? placeholder))
  }
}
