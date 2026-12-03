import type { RouteRecordRaw } from 'vue-router'

/** The routes of S-F25-01 and S-F25-02: a new form, and a sent record read-only (K16 adds them to the router). */
export const intakeRoutes: RouteRecordRaw[] = [
  { path: '/report-a-bug', name: 'report-a-bug', component: () => import('../reportBug/ReportBugView.vue') },
  {
    path: '/report-a-bug/:id',
    name: 'report-a-bug-sent',
    component: () => import('../reportBug/ReportBugView.vue'),
    props: true,
  },
  { path: '/request-a-feature', name: 'request-a-feature', component: () => import('../requestFeature/RequestFeatureView.vue') },
  {
    path: '/request-a-feature/:id',
    name: 'request-a-feature-sent',
    component: () => import('../requestFeature/RequestFeatureView.vue'),
    props: true,
  },
]
