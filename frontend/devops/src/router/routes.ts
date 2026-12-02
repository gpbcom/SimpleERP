import type { RouteRecordRaw } from 'vue-router'

import { intakeRoutes } from '@/views/intake/intakeRoutes'
import { userTicketRoutes } from '@/views/intake/userTicketRoutes'
import { listRoutes } from '@/views/lists/listRoutes'

export const routes: RouteRecordRaw[] = [
  { path: '/', name: 'home', component: () => import('@/views/lists/BugOrFeatureRequestsView.vue') },
  ...listRoutes,
  ...intakeRoutes,
  ...userTicketRoutes,
  {
    path: '/requests/:requestId/duplicates',
    name: 'duplicates',
    component: () => import('@/views/intake/DuplicatesView.vue'),
    meta: { titleKey: 'duplicates.title' },
  },
  {
    path: '/triage',
    name: 'triage-board',
    component: () => import('@/views/intake/TriageBoardView.vue'),
    meta: { titleKey: 'triageBoard.title' },
  },
  {
    path: '/triages',
    name: 'triages',
    component: () => import('@/views/lists/TriagesListView.vue'),
    meta: { titleKey: 'triages.title' },
  },
  {
    path: '/agent-team/contracts/:contractId',
    name: 'agentTeamWorkContract',
    component: () => import('@/views/agentTeam/WorkContractView.vue'),
    meta: { titleKey: 'agentTeam.navigation.workContract', roles: ['maintainer'] },
  },
  {
    path: '/agent-team/approvals',
    name: 'agentTeamContractApproval',
    component: () => import('@/views/agentTeam/ContractApprovalView.vue'),
    meta: { titleKey: 'agentTeam.navigation.contractApproval', roles: ['maintainer'] },
  },
  {
    path: '/agent-team/workers',
    name: 'agentTeamWorkersOfRole',
    component: () => import('@/views/agentTeam/AgentWorkersView.vue'),
    meta: { titleKey: 'agentTeam.navigation.workers', roles: ['maintainer', 'hosting_engineer'] },
  },
  {
    path: '/agent-team/runs/:runId/workers',
    name: 'agentTeamWorkers',
    component: () => import('@/views/agentTeam/AgentWorkersView.vue'),
    meta: { titleKey: 'agentTeam.navigation.workers', roles: ['maintainer', 'hosting_engineer'] },
  },
  {
    path: '/agent-team/handoffs/:handoffId',
    name: 'agentTeamWorkerHandoff',
    component: () => import('@/views/agentTeam/WorkerHandoffView.vue'),
    meta: { titleKey: 'agentTeam.navigation.workerHandoff', roles: ['maintainer'] },
  },
  {
    path: '/agent-team/runs/:runId/integration',
    name: 'agentTeamIntegration',
    component: () => import('@/views/agentTeam/IntegrationView.vue'),
    meta: { titleKey: 'agentTeam.navigation.integration', roles: ['maintainer'] },
  },
  {
    path: '/agent-team/verifications/:verificationId',
    name: 'agentTeamVerification',
    component: () => import('@/views/agentTeam/CandidateVerificationView.vue'),
    meta: { titleKey: 'agentTeam.navigation.verification', roles: ['maintainer'] },
  },
  {
    path: '/agent-team/runs/:runId/repairs',
    name: 'agentTeamRepairCycles',
    component: () => import('@/views/agentTeam/RepairCyclesView.vue'),
    meta: { titleKey: 'agentTeam.navigation.repairCycles', roles: ['maintainer'] },
  },
  {
    path: '/agent-team/runs/:runId/draft',
    name: 'agentTeamDraftPullRequest',
    component: () => import('@/views/agentTeam/DraftPullRequestView.vue'),
    meta: { titleKey: 'agentTeam.navigation.draftPullRequest', roles: ['maintainer', 'owner'] },
  },
  {
    path: '/agent-team/runs',
    name: 'agentTeamRunResume',
    component: () => import('@/views/agentTeam/RunResumeView.vue'),
    meta: { titleKey: 'agentTeam.navigation.runResume', roles: ['hosting_engineer', 'maintainer', 'owner'] },
  },
  {
    path: '/agent-team/work-contracts',
    name: 'agentTeamWorkContracts',
    component: () => import('@/views/agentTeam/WorkContractsListView.vue'),
    meta: { titleKey: 'agentTeam.navigation.workContracts', roles: ['maintainer'] },
  },
  {
    path: '/agent-team/agent-roles',
    name: 'agentTeamAgentRoles',
    component: () => import('@/views/agentTeam/AgentRolesListView.vue'),
    meta: { titleKey: 'agentTeam.navigation.agentRoles', roles: ['maintainer', 'hosting_engineer'] },
  },
  {
    path: '/agent-team/worker-handoffs',
    name: 'agentTeamWorkerHandoffs',
    component: () => import('@/views/agentTeam/WorkerHandoffsListView.vue'),
    meta: { titleKey: 'agentTeam.navigation.workerHandoffs', roles: ['maintainer'] },
  },
  {
    path: '/agent-team/verifications',
    name: 'agentTeamVerifications',
    component: () => import('@/views/agentTeam/VerificationsListView.vue'),
    meta: { titleKey: 'agentTeam.navigation.verifications', roles: ['maintainer'] },
  },
  {
    path: '/agent-team/run-checkpoints',
    name: 'agentTeamRunCheckpoints',
    component: () => import('@/views/agentTeam/RunCheckpointsListView.vue'),
    meta: { titleKey: 'agentTeam.navigation.runCheckpoints', roles: ['hosting_engineer', 'maintainer', 'owner'] },
  },
]
