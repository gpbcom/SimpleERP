import type { RouteRecordRaw } from 'vue-router'

import { intakeRoutes } from '@/views/intake/intakeRoutes'
import { userTicketRoutes } from '@/views/userTicket/userTicketRoutes'
import { listRoutes } from '@/views/lists/listRoutes'

export const routes: RouteRecordRaw[] = [
  { path: '/', name: 'home', component: () => import('@/views/bugOrFeatureRequests/BugOrFeatureRequestsView.vue') },
  ...listRoutes,
  ...intakeRoutes,
  ...userTicketRoutes,
  {
    path: '/requests/:requestId/duplicates',
    name: 'duplicates',
    component: () => import('@/views/duplicates/DuplicatesView.vue'),
    meta: { titleKey: 'duplicates.title' },
  },
  {
    path: '/triage',
    name: 'triage-board',
    component: () => import('@/views/triageBoard/TriageBoardView.vue'),
    meta: { titleKey: 'triageBoard.title' },
  },
  {
    path: '/triages',
    name: 'triages',
    component: () => import('@/views/triages/TriagesListView.vue'),
    meta: { titleKey: 'triages.title' },
  },
  {
    path: '/agent-team/contracts/:contractId',
    name: 'agentTeamWorkContract',
    component: () => import('@/views/agentTeam/workContract/WorkContractView.vue'),
    meta: { titleKey: 'agentTeam.navigation.workContract', roles: ['maintainer'] },
  },
  {
    path: '/agent-team/approvals',
    name: 'agentTeamContractApproval',
    component: () => import('@/views/agentTeam/contractApproval/ContractApprovalView.vue'),
    meta: { titleKey: 'agentTeam.navigation.contractApproval', roles: ['maintainer'] },
  },
  {
    path: '/agent-team/workers',
    name: 'agentTeamWorkersOfRole',
    component: () => import('@/views/agentTeam/agentWorkers/AgentWorkersView.vue'),
    meta: { titleKey: 'agentTeam.navigation.workers', roles: ['maintainer', 'hosting_engineer'] },
  },
  {
    path: '/agent-team/runs/:runId/workers',
    name: 'agentTeamWorkers',
    component: () => import('@/views/agentTeam/agentWorkers/AgentWorkersView.vue'),
    meta: { titleKey: 'agentTeam.navigation.workers', roles: ['maintainer', 'hosting_engineer'] },
  },
  {
    path: '/agent-team/handoffs/:handoffId',
    name: 'agentTeamWorkerHandoff',
    component: () => import('@/views/agentTeam/workerHandoff/WorkerHandoffView.vue'),
    meta: { titleKey: 'agentTeam.navigation.workerHandoff', roles: ['maintainer'] },
  },
  {
    path: '/agent-team/runs/:runId/integration',
    name: 'agentTeamIntegration',
    component: () => import('@/views/agentTeam/integration/IntegrationView.vue'),
    meta: { titleKey: 'agentTeam.navigation.integration', roles: ['maintainer'] },
  },
  {
    path: '/agent-team/verifications/:verificationId',
    name: 'agentTeamVerification',
    component: () => import('@/views/agentTeam/candidateVerification/CandidateVerificationView.vue'),
    meta: { titleKey: 'agentTeam.navigation.verification', roles: ['maintainer'] },
  },
  {
    path: '/agent-team/runs/:runId/repairs',
    name: 'agentTeamRepairCycles',
    component: () => import('@/views/agentTeam/repairCycles/RepairCyclesView.vue'),
    meta: { titleKey: 'agentTeam.navigation.repairCycles', roles: ['maintainer'] },
  },
  {
    path: '/agent-team/runs/:runId/draft',
    name: 'agentTeamDraftPullRequest',
    component: () => import('@/views/agentTeam/draftPullRequest/DraftPullRequestView.vue'),
    meta: { titleKey: 'agentTeam.navigation.draftPullRequest', roles: ['maintainer', 'owner'] },
  },
  {
    path: '/agent-team/runs',
    name: 'agentTeamRunResume',
    component: () => import('@/views/agentTeam/runResume/RunResumeView.vue'),
    meta: { titleKey: 'agentTeam.navigation.runResume', roles: ['hosting_engineer', 'maintainer', 'owner'] },
  },
  {
    path: '/agent-team/work-contracts',
    name: 'agentTeamWorkContracts',
    component: () => import('@/views/agentTeam/workContracts/WorkContractsListView.vue'),
    meta: { titleKey: 'agentTeam.navigation.workContracts', roles: ['maintainer'] },
  },
  {
    path: '/agent-team/agent-roles',
    name: 'agentTeamAgentRoles',
    component: () => import('@/views/agentTeam/agentRoles/AgentRolesListView.vue'),
    meta: { titleKey: 'agentTeam.navigation.agentRoles', roles: ['maintainer', 'hosting_engineer'] },
  },
  {
    path: '/agent-team/worker-handoffs',
    name: 'agentTeamWorkerHandoffs',
    component: () => import('@/views/agentTeam/workerHandoffs/WorkerHandoffsListView.vue'),
    meta: { titleKey: 'agentTeam.navigation.workerHandoffs', roles: ['maintainer'] },
  },
  {
    path: '/agent-team/verifications',
    name: 'agentTeamVerifications',
    component: () => import('@/views/agentTeam/verifications/VerificationsListView.vue'),
    meta: { titleKey: 'agentTeam.navigation.verifications', roles: ['maintainer'] },
  },
  {
    path: '/agent-team/run-checkpoints',
    name: 'agentTeamRunCheckpoints',
    component: () => import('@/views/agentTeam/runCheckpoints/RunCheckpointsListView.vue'),
    meta: { titleKey: 'agentTeam.navigation.runCheckpoints', roles: ['hosting_engineer', 'maintainer', 'owner'] },
  },
  {
    path: '/study-notes',
    name: 'work-study-notes',
    component: () => import('@/views/work/lists/StudyNotesListView.vue'),
    meta: { titleKey: 'work.studyNotes.title' },
  },
  {
    path: '/agent-pull-requests',
    name: 'work-agent-pull-requests',
    component: () => import('@/views/work/lists/AgentPullRequestsListView.vue'),
    meta: { titleKey: 'work.agentPullRequests.title' },
  },
  {
    path: '/agent-tickets',
    name: 'work-agent-tickets',
    component: () => import('@/views/work/lists/AgentTicketsListView.vue'),
    meta: { titleKey: 'work.agentTickets.title' },
  },
  {
    path: '/reproductions',
    name: 'work-reproductions',
    component: () => import('@/views/work/lists/ReproductionsListView.vue'),
    meta: { titleKey: 'work.reproductions.title' },
  },
  {
    path: '/spec-check-reports',
    name: 'work-spec-check-reports',
    component: () => import('@/views/work/lists/SpecCheckReportsListView.vue'),
    meta: { titleKey: 'work.specCheckReports.title' },
  },
  {
    path: '/specs-features',
    name: 'work-specs-features',
    component: () => import('@/views/work/lists/SpecsFeaturesListView.vue'),
    meta: { titleKey: 'work.specsFeatures.title' },
  },
  {
    path: '/study-notes/:id',
    name: 'workStudy',
    component: () => import('@/views/work/featureRequests/StudyView.vue'),
    meta: { titleKey: 'work.study.title' },
  },
  {
    path: '/agent-pull-requests/:id',
    name: 'workSpecPullRequest',
    component: () => import('@/views/work/featureRequests/SpecPullRequestView.vue'),
    meta: { titleKey: 'work.specPullRequest.title' },
  },
  {
    path: '/agent-pull-requests/:id/fix',
    name: 'workFixPullRequest',
    component: () => import('@/views/work/bugs/FixPullRequestView.vue'),
    meta: { titleKey: 'work.fixPullRequest.title' },
  },
  {
    path: '/spec-check-reports/:id',
    name: 'workSpecChecks',
    component: () => import('@/views/work/featureRequests/SpecChecksView.vue'),
    meta: { titleKey: 'work.specChecks.title' },
  },
  {
    path: '/specs-features/:id',
    name: 'workSpecsFeature',
    component: () => import('@/views/work/featureRequests/SpecsFeatureView.vue'),
    meta: { titleKey: 'work.specsFeature.title' },
  },
  {
    path: '/agent-tickets/:id',
    name: 'workProductTicket',
    component: () => import('@/views/work/bugs/ProductTicketView.vue'),
    meta: { titleKey: 'work.productTicket.title' },
  },
  {
    path: '/reproductions/:id',
    name: 'workReproduce',
    component: () => import('@/views/work/bugs/ReproduceView.vue'),
    meta: { titleKey: 'work.reproduce.title' },
  },
  {
    path: '/reproductions/:id/root-cause',
    name: 'workRootCause',
    component: () => import('@/views/work/bugs/RootCauseView.vue'),
    meta: { titleKey: 'work.rootCause.title' },
  },
]
