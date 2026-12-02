import { ApiProblemError, toApiError } from '@simpleerp/api-client'

import type {
  AgentRole,
  AgentRun,
  AgentTeamListQuery,
  AgentTeamOptions,
  Detail,
  DraftResource,
  IntegrationResource,
  ListPage,
  RepairsResource,
  RunCheckpoint,
  Verification,
  WorkContract,
  WorkerHandoff,
  WorkersResource,
} from './agentTeamTypes'

const BASE = '/v1/agent-team'
const PAGE_SIZE = 50

/** Resolve the base URL: the option, else the page's own origin, where the image proxies `/v1/`. */
function resolveBaseUrl(options: AgentTeamOptions): string {
  const origin = options.baseUrl ?? (typeof window === 'undefined' ? '' : window.location.origin)
  return origin.replace(/\/+$/, '')
}

/** The scalar values a problem names (a head, a section), kept beside its code for the alert to show. */
export type ProblemValues = Record<string, string | number | boolean>

/** An `ApiProblemError` that also carries the problem's `values`. */
export type ValuedProblemError = ApiProblemError & { values: ProblemValues }

function scalarValues(parsed: unknown): ProblemValues {
  const found = typeof parsed === 'object' && parsed !== null ? (parsed as Record<string, unknown>).values : null
  const values: ProblemValues = {}
  if (typeof found !== 'object' || found === null || Array.isArray(found)) return values
  for (const [name, value] of Object.entries(found)) {
    if (typeof value === 'string' || typeof value === 'number' || typeof value === 'boolean') values[name] = value
  }
  return values
}

/**
 * Send one call and return its JSON answer. A refusal is thrown as an `ApiProblemError` of its code and status, with
 * the scalar `values` the problem names (a head, a section) and never the rest of its body (D122); a network failure stays the `TypeError` of `fetch`.
 */
export async function send<T>(method: string, path: string, options: AgentTeamOptions, body?: unknown): Promise<T> {
  const headers: Record<string, string> = { accept: 'application/json' }
  if (body !== undefined) headers['content-type'] = 'application/json'
  const response = await fetch(`${resolveBaseUrl(options)}${BASE}${path}`, {
    method,
    headers,
    body: body === undefined ? undefined : JSON.stringify(body),
  })
  if (!response.ok) {
    const parsed: unknown = await response.json().catch(() => null)
    const error = toApiError(response.status, response.headers.get('content-type'), parsed)
    if (error instanceof ApiProblemError) Object.assign(error, { values: scalarValues(parsed) })
    throw error
  }
  return (await response.json()) as T
}

function withQuery(path: string, query: AgentTeamListQuery): string {
  const params = new URLSearchParams()
  for (const [name, value] of Object.entries({ ...query, page_size: query.page_size ?? PAGE_SIZE })) {
    if (value !== undefined && value !== '') params.set(name, String(value))
  }
  return `${path}?${params.toString()}`
}

function list<T>(path: string, query: AgentTeamListQuery, options: AgentTeamOptions): Promise<ListPage<T>> {
  return send('GET', withQuery(path, query), options)
}

function one<T>(path: string, id: string, options: AgentTeamOptions): Promise<Detail<T>> {
  return send('GET', `${path}/${encodeURIComponent(id)}`, options)
}

function ofRun<T>(runId: string, segment: string, options: AgentTeamOptions): Promise<Detail<T>> {
  return send('GET', `/runs/${encodeURIComponent(runId)}/${segment}`, options)
}

/** Read one page of the work contracts. */
export const fetchContracts = (query: AgentTeamListQuery, options: AgentTeamOptions = {}) =>
  list<WorkContract>('/contracts', query, options)

/** Read the contracts waiting for approval: the proposed ones. */
export const fetchApprovals = (query: AgentTeamListQuery, options: AgentTeamOptions = {}) =>
  list<WorkContract>('/contracts', { ...query, state: 'proposed' }, options)

/** Read one page of the agent roles. */
export const fetchRoles = (query: AgentTeamListQuery, options: AgentTeamOptions = {}) =>
  list<AgentRole>('/roles', query, options)

/** Read one page of the runs. */
export const fetchRuns = (query: AgentTeamListQuery, options: AgentTeamOptions = {}) =>
  list<AgentRun>('/runs', query, options)

/** Read one page of the worker handoffs. */
export const fetchHandoffs = (query: AgentTeamListQuery, options: AgentTeamOptions = {}) =>
  list<WorkerHandoff>('/handoffs', query, options)

/** Read one page of the verifications. */
export const fetchVerifications = (query: AgentTeamListQuery, options: AgentTeamOptions = {}) =>
  list<Verification>('/verifications', query, options)

/** Read one page of the run checkpoints. */
export const fetchCheckpoints = (query: AgentTeamListQuery, options: AgentTeamOptions = {}) =>
  list<RunCheckpoint>('/checkpoints', query, options)

/** Read one work contract. */
export const fetchContract = (id: string, options: AgentTeamOptions = {}) =>
  one<WorkContract>('/contracts', id, options)

/** Read one worker handoff. */
export const fetchHandoff = (id: string, options: AgentTeamOptions = {}) =>
  one<WorkerHandoff>('/handoffs', id, options)

/** Read one verification. */
export const fetchVerification = (id: string, options: AgentTeamOptions = {}) =>
  one<Verification>('/verifications', id, options)

/** Read the checkpoint of a run. */
export const fetchCheckpoint = (runId: string, options: AgentTeamOptions = {}) =>
  ofRun<RunCheckpoint>(runId, 'checkpoint', options)

/** Read the workers of a run. */
export const fetchWorkers = (runId: string, options: AgentTeamOptions = {}) =>
  ofRun<WorkersResource>(runId, 'workers', options)

/** Read the integration of a run. */
export const fetchIntegration = (runId: string, options: AgentTeamOptions = {}) =>
  ofRun<IntegrationResource>(runId, 'integration', options)

/** Read the repair cycles of a run. */
export const fetchRepairs = (runId: string, options: AgentTeamOptions = {}) =>
  ofRun<RepairsResource>(runId, 'repairs', options)

/** Read the draft pull request of a run. */
export const fetchDraft = (runId: string, options: AgentTeamOptions = {}) =>
  ofRun<DraftResource>(runId, 'draft', options)
