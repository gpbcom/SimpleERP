import { inject } from 'vue'

import { i18nKey } from '../../../i18n/createDevopsI18n'
import en from '../../../locales/agentTeam/draftPullRequest.en.json'
import fr from '../../../locales/agentTeam/draftPullRequest.fr.json'

type Tree = { [key: string]: string | Tree }

function find(tree: Tree, path: string): string | undefined {
  let node: string | Tree | undefined = tree
  for (const part of path.split('.')) {
    if (node === undefined || typeof node === 'string') return undefined
    node = node[part]
  }
  return typeof node === 'string' ? node : undefined
}

/** Translate a key of `agentTeam.draftPullRequest` in the language of the installed i18n (English without it). */
export function useDraftText(): (path: string, values?: Record<string, string | number>) => string {
  const locale = inject(i18nKey, null)?.locale ?? 'en'
  const tree = (locale === 'fr' ? fr : en) as Tree
  return (path, values = {}) => {
    const template = find(tree, path) ?? find(en as Tree, path) ?? path
    return template.replace(/\{(\w+)\}/g, (whole, name: string) => String(values[name] ?? whole))
  }
}

/** Format the date of the last status read, in the language of the installed i18n. */
export function useDraftDate(): (iso: string) => string {
  const locale = inject(i18nKey, null)?.locale ?? 'en'
  return (iso) => new Date(iso).toLocaleString(locale, { dateStyle: 'medium', timeStyle: 'short' })
}
