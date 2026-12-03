import type { NavigationGuard } from 'vue-router'

import { useCurrentRolesStore } from '@/stores/currentRoles/currentRoles'

/** Let a route with `meta.roles` open only for a user who holds one of them, else go to `home` with `?notAllowed=1`, which the shell reports. */
export const requireRole: NavigationGuard = async (to) => {
  const required = to.meta.roles as string[] | undefined
  if (!required) return true
  const store = useCurrentRolesStore()
  await store.load()
  return required.some((role) => store.roles.includes(role)) ? true : { name: 'home', query: { notAllowed: '1' } }
}
