// @vitest-environment jsdom
import { createMemoryHistory, createRouter, type Router } from 'vue-router'
import { describe, expect, it } from 'vitest'

import { routes } from '../../src/router/routes'

interface Expected {
  name: string
  path: string
  url: string
  view: string
  roles: string[]
}

const MAINTAINER = ['maintainer']
const WITH_ENGINEER = ['maintainer', 'hosting_engineer']
const WITH_OWNER = ['maintainer', 'owner']
const EVERYONE = ['hosting_engineer', 'maintainer', 'owner']

const EXPECTED: Expected[] = [
  { name: 'agentTeamWorkContract', path: '/agent-team/contracts/:contractId', url: '/agent-team/contracts/c1', view: 'WorkContractView', roles: MAINTAINER },
  { name: 'agentTeamContractApproval', path: '/agent-team/approvals', url: '/agent-team/approvals', view: 'ContractApprovalView', roles: MAINTAINER },
  { name: 'agentTeamWorkers', path: '/agent-team/runs/:runId/workers', url: '/agent-team/runs/r1/workers', view: 'AgentWorkersView', roles: WITH_ENGINEER },
  { name: 'agentTeamWorkerHandoff', path: '/agent-team/handoffs/:handoffId', url: '/agent-team/handoffs/h1', view: 'WorkerHandoffView', roles: MAINTAINER },
  { name: 'agentTeamIntegration', path: '/agent-team/runs/:runId/integration', url: '/agent-team/runs/r1/integration', view: 'IntegrationView', roles: MAINTAINER },
  { name: 'agentTeamVerification', path: '/agent-team/verifications/:verificationId', url: '/agent-team/verifications/v1', view: 'CandidateVerificationView', roles: MAINTAINER },
  { name: 'agentTeamRepairCycles', path: '/agent-team/runs/:runId/repairs', url: '/agent-team/runs/r1/repairs', view: 'RepairCyclesView', roles: MAINTAINER },
  { name: 'agentTeamDraftPullRequest', path: '/agent-team/runs/:runId/draft', url: '/agent-team/runs/r1/draft', view: 'DraftPullRequestView', roles: WITH_OWNER },
  { name: 'agentTeamRunResume', path: '/agent-team/runs', url: '/agent-team/runs', view: 'RunResumeView', roles: EVERYONE },
  { name: 'agentTeamWorkContracts', path: '/agent-team/work-contracts', url: '/agent-team/work-contracts', view: 'WorkContractsListView', roles: MAINTAINER },
  { name: 'agentTeamAgentRoles', path: '/agent-team/agent-roles', url: '/agent-team/agent-roles', view: 'AgentRolesListView', roles: WITH_ENGINEER },
  { name: 'agentTeamWorkerHandoffs', path: '/agent-team/worker-handoffs', url: '/agent-team/worker-handoffs', view: 'WorkerHandoffsListView', roles: MAINTAINER },
  { name: 'agentTeamVerifications', path: '/agent-team/verifications', url: '/agent-team/verifications', view: 'VerificationsListView', roles: MAINTAINER },
  { name: 'agentTeamRunCheckpoints', path: '/agent-team/run-checkpoints', url: '/agent-team/run-checkpoints', view: 'RunCheckpointsListView', roles: EVERYONE },
]

function aRouter(): Router {
  return createRouter({ history: createMemoryHistory(), routes })
}

function recordOf(name: string): ReturnType<Router['getRoutes']>[number] | undefined {
  return aRouter()
    .getRoutes()
    .find((route) => route.name === name)
}

describe('the agent-team routes', () => {
  it.each(EXPECTED)('$name has its path', ({ name, path }) => {
    expect(recordOf(name)?.path).toBe(path)
  })

  it.each(EXPECTED)('$name resolves its address to its own name', ({ name, url }) => {
    expect(aRouter().resolve(url).name).toBe(name)
  })

  it.each(EXPECTED)('$name loads its view $view', async ({ name, view }) => {
    const loader = recordOf(name)?.components?.default as () => Promise<{ default: { __file?: string } }>
    const loaded = await loader()
    expect(loaded.default.__file).toMatch(new RegExp(`src/views/agentTeam/[A-Za-z]+/${view}\\.vue$`))
  })

  it.each(EXPECTED)('$name reads the roles $roles', ({ name, roles }) => {
    expect([...(recordOf(name)?.meta.roles as string[])].sort()).toEqual([...roles].sort())
  })

  it.each(EXPECTED)('$name has a title key under agentTeam.navigation', ({ name }) => {
    expect(String(recordOf(name)?.meta.titleKey)).toMatch(/^agentTeam\.navigation\.[A-Za-z0-9]+$/)
  })

  it('registers each of the fourteen pinned agent-team routes exactly once', () => {
    const names = aRouter()
      .getRoutes()
      .map((route) => String(route.name ?? ''))
    const pinned = EXPECTED.map((entry) => entry.name)
    expect(pinned).toHaveLength(14)
    expect(names.filter((name) => pinned.includes(name)).sort()).toEqual([...pinned].sort())
  })
})
