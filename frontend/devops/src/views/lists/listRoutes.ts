import type { RouteRecordRaw } from 'vue-router'

/** The routes of the three aggregated lists S-F25-L01, S-F25-L02 and S-F25-L03, with their views loaded lazily. */
export const listRoutes: RouteRecordRaw[] = [
  { path: '/requests', name: 'requests', component: () => import('../bugOrFeatureRequests/BugOrFeatureRequestsView.vue') },
  { path: '/user-features', name: 'user-features', component: () => import('../userFeatures/UserFeaturesView.vue') },
  { path: '/user-tickets', name: 'user-tickets', component: () => import('../userTickets/UserTicketsView.vue') },
]
