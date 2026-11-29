import { Bug, ClipboardList, Gauge, Lightbulb, ListChecks, Ticket, Users } from 'lucide-vue-next'
import type { Component } from 'vue'

export interface NavigationItem {
  id: string
  labelKey: string
  to: string
  icon: Component
}

export const navigationItems: NavigationItem[] = [
  { id: 'requests', labelKey: 'lists.requests.title', to: '/requests', icon: ListChecks },
  { id: 'user-features', labelKey: 'lists.user-features.title', to: '/user-features', icon: Users },
  { id: 'user-tickets', labelKey: 'lists.user-tickets.title', to: '/user-tickets', icon: Ticket },
  { id: 'report-a-bug', labelKey: 'intake.bug.title', to: '/report-a-bug', icon: Bug },
  { id: 'request-a-feature', labelKey: 'intake.feature.title', to: '/request-a-feature', icon: Lightbulb },
  { id: 'triage-board', labelKey: 'triageBoard.title', to: '/triage', icon: Gauge },
  { id: 'triages', labelKey: 'triages.title', to: '/triages', icon: ClipboardList },
]
