import { inject } from 'vue'

import { i18nKey } from '@/i18n/createDevopsI18n'
import en from '@/locales/agentTeam/contractApproval.en.json'
import fr from '@/locales/agentTeam/contractApproval.fr.json'

interface Catalogue {
  [key: string]: string | Catalogue
}

function find(root: Catalogue, path: string): string | undefined {
  let node: string | Catalogue | undefined = root
  for (const part of path.split('.')) {
    node = typeof node === 'object' ? node[part] : undefined
  }
  return typeof node === 'string' ? node : undefined
}

/** Translate a dotted key of the contract approval texts, in the language of the installed i18n (English without it). */
export function useContractApprovalText(): (path: string, values?: Record<string, string>) => string {
  const locale = inject(i18nKey, null)?.locale ?? 'en'
  const catalogue: Catalogue = locale === 'fr' ? fr : en

  return (path, values = {}) => {
    const template = find(catalogue, path) ?? find(en, path) ?? path
    return template.replace(/\{(\w+)\}/g, (whole, name: string) => values[name] ?? whole)
  }
}
