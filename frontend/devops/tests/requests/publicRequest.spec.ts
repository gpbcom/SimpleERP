import { describe, expect, it } from 'vitest'

import { toPublicRequest } from '../../src/requests/publicRequest'

const RAW = {
  title: 'Export payslips to Silae',
  status: 'declined',
  reason: 'custom need',
  votes: 26,
  company: 'Acme SAS',
  person: 'Jane Doe',
  email: 'jane@acme.example',
  reporter: 'jane',
  company_id: 'c-1',
}

describe('toPublicRequest', () => {
  it('keeps the title, the status, the reason and the vote count', () => {
    const row = toPublicRequest(RAW) as unknown as Record<string, unknown>
    expect(row.title).toBe('Export payslips to Silae')
    expect(row.status).toBe('declined')
    expect(row.reason).toBe('custom need')
    expect(row.votes).toBe(26)
  })

  it('drops every other field the server sent', () => {
    const row = toPublicRequest(RAW) as unknown as Record<string, unknown>
    expect(Object.keys(row).sort()).toEqual(['reason', 'status', 'title', 'votes'])
  })

  it.each(['Acme SAS', 'Jane Doe', 'jane@acme.example', 'jane', 'c-1'])('never carries %s', (secret) => {
    expect(JSON.stringify(toPublicRequest(RAW))).not.toContain(secret)
  })
})
