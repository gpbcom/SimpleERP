import {
  Activity,
  BarChart3,
  Bot,
  BookOpen,
  Bug,
  CheckCircle,
  ClipboardList,
  Coins,
  FileCheck,
  FileSearch,
  FileText,
  FlaskConical,
  Flag,
  Gauge,
  GitPullRequest,
  GitPullRequestArrow,
  Inbox,
  KeyRound,
  Library,
  Lightbulb,
  ListChecks,
  MessageSquare,
  PlayCircle,
  ShieldCheck,
  ThumbsUp,
  Ticket,
  Users,
  Vote,
} from 'lucide-vue-next'
import type { Component } from 'vue'

export interface NavigationItem {
  id: string
  labelKey: string
  to: string
  icon: Component
  roles?: string[]
}

export const navigationItems: NavigationItem[] = [
  { id: 'requests', labelKey: 'lists.requests.title', to: '/requests', icon: ListChecks },
  { id: 'user-features', labelKey: 'lists.user-features.title', to: '/user-features', icon: Users },
  { id: 'user-tickets', labelKey: 'lists.user-tickets.title', to: '/user-tickets', icon: Ticket },
  { id: 'report-a-bug', labelKey: 'intake.bug.title', to: '/report-a-bug', icon: Bug },
  { id: 'request-a-feature', labelKey: 'intake.feature.title', to: '/request-a-feature', icon: Lightbulb },
  { id: 'triage-board', labelKey: 'triageBoard.title', to: '/triage', icon: Gauge },
  { id: 'triages', labelKey: 'triages.title', to: '/triages', icon: ClipboardList },
  { id: 'agent-team-run-resume', labelKey: 'agentTeam.navigation.runResume', to: '/agent-team/runs', icon: PlayCircle, roles: ['hosting-engineer', 'maintainer', 'owner'] },
  { id: 'agent-team-contract-approval', labelKey: 'agentTeam.navigation.contractApproval', to: '/agent-team/approvals', icon: FileCheck, roles: ['maintainer'] },
  { id: 'agent-team-work-contracts', labelKey: 'agentTeam.navigation.workContracts', to: '/agent-team/work-contracts', icon: FileText, roles: ['maintainer'] },
  { id: 'agent-team-agent-roles', labelKey: 'agentTeam.navigation.agentRoles', to: '/agent-team/agent-roles', icon: Bot, roles: ['maintainer', 'hosting-engineer'] },
  { id: 'agent-team-worker-handoffs', labelKey: 'agentTeam.navigation.workerHandoffs', to: '/agent-team/worker-handoffs', icon: GitPullRequest, roles: ['maintainer'] },
  { id: 'agent-team-verifications', labelKey: 'agentTeam.navigation.verifications', to: '/agent-team/verifications', icon: ShieldCheck, roles: ['maintainer'] },
  { id: 'agent-team-run-checkpoints', labelKey: 'agentTeam.navigation.runCheckpoints', to: '/agent-team/run-checkpoints', icon: Flag, roles: ['hosting-engineer', 'maintainer', 'owner'] },
  { id: 'work-study-notes', labelKey: 'nav.work.studyNotes', to: '/study-notes', icon: BookOpen },
  { id: 'work-agent-pull-requests', labelKey: 'nav.work.agentPullRequests', to: '/agent-pull-requests', icon: GitPullRequestArrow },
  { id: 'work-agent-tickets', labelKey: 'nav.work.agentTickets', to: '/agent-tickets', icon: Ticket },
  { id: 'work-reproductions', labelKey: 'nav.work.reproductions', to: '/reproductions', icon: FlaskConical },
  { id: 'work-spec-check-reports', labelKey: 'nav.work.specCheckReports', to: '/spec-check-reports', icon: FileSearch },
  { id: 'work-specs-features', labelKey: 'nav.work.specsFeatures', to: '/specs-features', icon: Library },
  { id: 'approvals', labelKey: 'approval.approvalsList.title', to: '/approvals', icon: CheckCircle, roles: ['maintainer'] },
  { id: 'revisions', labelKey: 'agentPullRequest.revisions.title', to: '/revisions', icon: MessageSquare, roles: ['maintainer', 'owner'] },
  { id: 'agent-rights', labelKey: 'agentRun.agentRights.title', to: '/agent-rights', icon: KeyRound, roles: ['hosting-engineer', 'maintainer'] },
  { id: 'agent-costs', labelKey: 'agentRun.agentCosts.title', to: '/agent-costs', icon: Coins, roles: ['hosting-engineer', 'maintainer', 'owner'] },
  { id: 'agent-quality', labelKey: 'approval.agentQuality.title', to: '/agent-quality', icon: BarChart3, roles: ['maintainer'] },
  { id: 'agent-runs', labelKey: 'agentRun.agentRuns.title', to: '/agent-runs', icon: Activity, roles: ['maintainer', 'hosting-engineer'] },
  { id: 'my-requests', labelKey: 'nav.myRequests', to: '/my-requests', icon: Inbox },
  { id: 'public-requests', labelKey: 'nav.publicRequests', to: '/public-requests', icon: ThumbsUp },
  { id: 'requests-assistant', labelKey: 'nav.requestsAssistant', to: '/requests-assistant', icon: Bot },
  { id: 'request-status', labelKey: 'nav.requestStatus', to: '/request-status', icon: ListChecks },
  { id: 'votes', labelKey: 'nav.votes', to: '/votes', icon: Vote },
]
