import { defineStore } from 'pinia'
import { ref } from 'vue'

import { fetchCurrentRoles } from '@/api/session/fetchCurrentRoles'

/** The roles of the signed-in user, loaded once through `GET /v1/me` and kept for the session. */
export const useCurrentRolesStore = defineStore('currentRoles', () => {
  const roles = ref<string[]>([])
  const loaded = ref(false)
  let pending: Promise<void> | null = null

  /** Load the roles once: later and concurrent calls share the first call. A failed call is tried again. */
  function load(): Promise<void> {
    if (loaded.value) return Promise.resolve()
    if (!pending) {
      pending = fetchCurrentRoles()
        .then((found) => {
          roles.value = found
          loaded.value = true
        })
        .catch(() => {
          roles.value = []
        })
        .finally(() => {
          pending = null
        })
    }
    return pending
  }

  return { roles, loaded, load }
})
