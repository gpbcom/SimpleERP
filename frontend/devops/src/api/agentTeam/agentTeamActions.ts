import { send } from './agentTeamClient'
import type { AgentTeamOptions, Detail, RepairDecision } from './agentTeamTypes'

/** What every action answers: the record it changed and its context. */
export type Updated = Detail<Record<string, unknown>>

function post(path: string, options: AgentTeamOptions, body?: unknown): Promise<Updated> {
  return send<Updated>('POST', path, options, body)
}

const id = encodeURIComponent

/** Approve a contract at one version (BR-F25-23). */
export const approveContract = (contractId: string, body: { version: string }, options: AgentTeamOptions = {}) =>
  post(`/contracts/${id(contractId)}/approve`, options, body)

/** Ask a contract to be revised, with a comment. */
export const reviseContract = (contractId: string, body: { comment: string }, options: AgentTeamOptions = {}) =>
  post(`/contracts/${id(contractId)}/revise`, options, body)

/** Refuse a contract, with a comment; the run stops. */
export const refuseContract = (contractId: string, body: { comment: string }, options: AgentTeamOptions = {}) =>
  post(`/contracts/${id(contractId)}/refuse`, options, body)

/** Stop the run of a contract. */
export const stopContractRun = (contractId: string, options: AgentTeamOptions = {}) =>
  post(`/contracts/${id(contractId)}/stop`, options)

/** Move a run to a position of the queue. */
export const moveRun = (runId: string, body: { position: number }, options: AgentTeamOptions = {}) =>
  post(`/runs/${id(runId)}/move`, options, body)

/** Stop a run. */
export const stopRun = (runId: string, options: AgentTeamOptions = {}) => post(`/runs/${id(runId)}/stop`, options)

/** Stop one worker of a run, by its role. */
export const stopWorker = (runId: string, role: string, options: AgentTeamOptions = {}) =>
  post(`/runs/${id(runId)}/workers/${id(role)}/stop`, options)

/** Rerun a run from its checkpoint. */
export const rerunRun = (runId: string, options: AgentTeamOptions = {}) => post(`/runs/${id(runId)}/rerun`, options)

/** Abandon a run. */
export const abandonRun = (runId: string, options: AgentTeamOptions = {}) =>
  post(`/runs/${id(runId)}/abandon`, options)

/** Clear the blocker of a handoff with a decision. */
export const clearBlocker = (handoffId: string, body: { decision: string }, options: AgentTeamOptions = {}) =>
  post(`/handoffs/${id(handoffId)}/clear-blocker`, options, body)

/** Send a verification to repair. */
export const sendToRepair = (verificationId: string, options: AgentTeamOptions = {}) =>
  post(`/verifications/${id(verificationId)}/repair`, options)

/** Send the blockers of a verification to the maintainer. */
export const sendBlockers = (verificationId: string, options: AgentTeamOptions = {}) =>
  post(`/verifications/${id(verificationId)}/send-blockers`, options)

/** Decide the repairs of a run, with a comment. */
export const decideRepairs = (
  runId: string,
  body: { decision: RepairDecision; comment: string },
  options: AgentTeamOptions = {},
) => post(`/runs/${id(runId)}/repairs/decision`, options, body)

/** Follow the draft pull request of a run. */
export const followDraft = (runId: string, options: AgentTeamOptions = {}) =>
  post(`/runs/${id(runId)}/draft/follow`, options)

/** Ask changes on the draft pull request of a run, with a comment. */
export const askDraftChanges = (runId: string, body: { comment: string }, options: AgentTeamOptions = {}) =>
  post(`/runs/${id(runId)}/draft/ask-changes`, options, body)
