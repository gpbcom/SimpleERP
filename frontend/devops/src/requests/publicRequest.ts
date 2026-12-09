import type { PublicRequest, RequestState } from './requestTypes'

/** Keep only the title, status, reason and vote count of a public row, so no company or person name leaks (BR-F25-17). */
export function toPublicRequest(raw: Record<string, unknown>): PublicRequest {
  const reason = raw.reason
  return {
    title: String(raw.title ?? ''),
    status: raw.status as RequestState,
    reason: typeof reason === 'string' && reason !== '' ? reason : null,
    votes: Number(raw.votes ?? 0),
  }
}
