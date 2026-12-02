import { inject } from 'vue'

import { i18nKey } from '../../../i18n/createDevopsI18n'
import en from '../../../locales/agentTeam/runResume.en.json'
import fr from '../../../locales/agentTeam/runResume.fr.json'

type Catalogue = Record<string, unknown>

export type RunResumeText = (key: string, values?: Record<string, string | number>) => string

/** Translate a key of the run resume texts (`columns.run`), replacing `{name}` with its value. */
export function useRunResumeText(): RunResumeText {
  const messages: Catalogue = (inject(i18nKey, null)?.locale ?? 'en') === 'fr' ? fr : en
  return (key, values = {}) => {
    const found = key.split('.').reduce<unknown>((node, part) => {
      return node && typeof node === 'object' ? (node as Catalogue)[part] : undefined
    }, messages)
    if (typeof found !== 'string') return key
    return found.replace(/\{(\w+)\}/g, (placeholder, name: string) => String(values[name] ?? placeholder))
  }
}
