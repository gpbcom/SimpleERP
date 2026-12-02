import { inject } from 'vue'

import { i18nKey } from '../../../i18n/createDevopsI18n'
import en from '../../../locales/agentTeam/repairCycles.en.json'
import fr from '../../../locales/agentTeam/repairCycles.fr.json'

type Catalogue = Record<string, unknown>

export type RepairCyclesText = (key: string, values?: Record<string, string | number>) => string

/** Translate a key of the repair cycles texts (`columns.cycle`), replacing `{name}` with its value. */
export function useRepairCyclesText(): RepairCyclesText {
  const messages: Catalogue = (inject(i18nKey, null)?.locale ?? 'en') === 'fr' ? fr : en
  return (key, values = {}) => {
    const found = key.split('.').reduce<unknown>((node, part) => {
      return node && typeof node === 'object' ? (node as Catalogue)[part] : undefined
    }, messages)
    if (typeof found !== 'string') return key
    return found.replace(/\{(\w+)\}/g, (placeholder, name: string) => String(values[name] ?? placeholder))
  }
}
