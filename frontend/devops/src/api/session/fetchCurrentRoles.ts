/** The part of `GET /v1/me` the guard reads: the roles of the signed-in user. */
interface MeAnswer {
  roles?: unknown
}

/**
 * Ask `GET /v1/me` for the roles of the signed-in user, on the page's own origin, where the image proxies `/v1/`.
 * A refusal or an unreadable answer gives no role, which turns the user away from every guarded screen.
 */
export async function fetchCurrentRoles(): Promise<string[]> {
  const origin = typeof window === 'undefined' ? '' : window.location.origin
  const response = await fetch(`${origin.replace(/\/+$/, '')}/v1/me`, { headers: { accept: 'application/json' } })
  if (!response.ok) return []
  const answer = (await response.json().catch(() => null)) as MeAnswer | null
  const roles = answer?.roles
  return Array.isArray(roles) ? roles.filter((role): role is string => typeof role === 'string') : []
}
