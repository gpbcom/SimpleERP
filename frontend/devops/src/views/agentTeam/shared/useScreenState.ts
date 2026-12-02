import { ApiProblemError } from '@simpleerp/api-client'
import { defineStore } from 'pinia'
import { getCurrentScope, inject, onScopeDispose, ref, type Ref } from 'vue'

import { i18nKey } from '../../../i18n/createDevopsI18n'
import en from '../../../locales/agentTeam/shared.en.json'
import fr from '../../../locales/agentTeam/shared.fr.json'

export type ScreenStateName = 'loading' | 'normal' | 'empty' | 'readOnly' | 'error' | 'offline'

export interface Loaded<Item, Context> {
  item: Item | null
  context: Context
}

export interface Refusal {
  code: string
  status: number
}

export interface ScreenState<Item, Context> {
  state: Ref<ScreenStateName>
  item: Ref<Item | null>
  context: Ref<Context | null>
  reload: () => Promise<void>
}

/** The flat texts of the shared catalogue; the nested `notAllowed` group is read by the app shell. */
export type SharedKey = Exclude<keyof typeof en, 'notAllowed'>

/** The refusals of the agent-team screens, for the app's error outlet (D122). */
export const useAgentTeamRefusals = defineStore('agentTeamRefusals', () => {
  const refusals = ref<Refusal[]>([])
  function show(refusal: Refusal): void {
    refusals.value.push(refusal)
  }
  function clear(): void {
    refusals.value = []
  }
  return { refusals, show, clear }
})

/** Translate a key of the shared texts, in the language of the installed i18n (English without it). */
export function useSharedText(): (key: SharedKey) => string {
  const locale = inject(i18nKey, null)?.locale ?? 'en'
  const messages: Partial<Record<SharedKey, string>> = locale === 'fr' ? fr : en
  return (key) => messages[key] ?? en[key]
}

/** Load a screen and name its state: loading, normal, empty, read only, error or offline (D38, D122). */
export function useScreenState<Item, Context>(
  load: () => Promise<Loaded<Item, Context>>,
  readOnly: () => boolean,
): ScreenState<Item, Context> {
  const refusals = useAgentTeamRefusals()
  const state = ref<ScreenStateName>('loading') as Ref<ScreenStateName>
  const item = ref(null) as Ref<Item | null>
  const context = ref(null) as Ref<Context | null>

  async function reload(): Promise<void> {
    if (!navigator.onLine) {
      state.value = 'offline'
      return
    }
    state.value = 'loading'
    try {
      const loaded = await load()
      item.value = loaded.item
      context.value = loaded.context
      if (loaded.item === null) state.value = 'empty'
      else state.value = readOnly() ? 'readOnly' : 'normal'
    } catch (error) {
      if (error instanceof ApiProblemError) refusals.show({ code: error.code, status: error.status })
      else refusals.show({ code: 'SE-UNEXPECTED', status: 0 })
      state.value = 'error'
    }
  }

  const onOnline = (): void => {
    void reload()
  }
  const onOffline = (): void => {
    state.value = 'offline'
  }
  window.addEventListener('online', onOnline)
  window.addEventListener('offline', onOffline)
  if (getCurrentScope()) {
    onScopeDispose(() => {
      window.removeEventListener('online', onOnline)
      window.removeEventListener('offline', onOffline)
    })
  }
  void reload()

  return { state, item, context, reload }
}
