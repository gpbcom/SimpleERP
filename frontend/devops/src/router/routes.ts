import type { RouteRecordRaw } from 'vue-router'

import { intakeRoutes } from '@/views/intake/intakeRoutes'
import { userTicketRoutes } from '@/views/intake/userTicketRoutes'
import { listRoutes } from '@/views/lists/listRoutes'

export const routes: RouteRecordRaw[] = [
  { path: '/', redirect: '/requests' },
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
]
