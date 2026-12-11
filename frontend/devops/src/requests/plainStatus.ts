export interface PlainStatus {
  key: string
  params: Record<string, string>
}

/** Give the catalogue key and parameters of a request status in plain words (BR-F25-09). */
export function plainStatus(status: string, detail?: string | null): PlainStatus {
  const key = `requests.status.${status}`
  const text = detail?.trim() ?? ''
  if (status === 'declined') {
    if (text === '') {
      throw new Error('A declined request needs its reason.')
    }
    return { key, params: { reason: detail as string } }
  }
  if ((status === 'planned' || status === 'shipped') && text !== '') {
    return { key, params: { release: detail as string } }
  }
  return { key, params: {} }
}
