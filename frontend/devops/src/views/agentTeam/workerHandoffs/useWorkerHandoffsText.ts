import { inject } from 'vue'

import { i18nKey } from '@/i18n/createDevopsI18n'
import en from '@/locales/agentTeam/workerHandoffs.en.json'
import fr from '@/locales/agentTeam/workerHandoffs.fr.json'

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

/** Translate a dotted key of the worker handoffs texts, in the language of the installed i18n (English without it). */
export function useWorkerHandoffsText(): { t: (path: string) => string; locale: string } {
  const locale = inject(i18nKey, null)?.locale ?? 'en'
  const catalogue: Catalogue = locale === 'fr' ? fr : en
  return { locale, t: (path) => find(catalogue, path) ?? find(en, path) ?? path }
}
