import type { RouteRecordRaw } from 'vue-router'

/** The routes of S-F25-03: the draft of the next waiting request, and one filed ticket read only. */
export const userTicketRoutes: RouteRecordRaw[] = [
  { path: '/user-ticket', name: 'user-ticket', component: () => import('./UserTicketView.vue') },
  { path: '/user-ticket/:id(\\d+)', name: 'user-ticket-filed', component: () => import('./UserTicketView.vue') },
]
